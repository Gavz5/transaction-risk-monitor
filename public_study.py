"""Illustrative review signals on real UK retail invoices, not fraud classifications."""
import csv
import json
import hashlib
from collections import Counter, defaultdict
from decimal import Decimal
from pathlib import Path
from monitor import monitor

SOURCE = Path(__file__).with_name("public_retail.csv")
THRESHOLD = Decimal("250")

def run():
    lines = list(csv.DictReader(SOURCE.read_text().splitlines()))
    groups = defaultdict(list)
    for line in lines:
        groups[line["invoice"]].append(line)
    invoice_rows = []
    for inv, rs in sorted(groups.items()):
        total = sum((Decimal(r["quantity"])*Decimal(r["unit_price"]) for r in rs), Decimal(0))
        if inv == lines[-1]["invoice"] or any(r["cancellation"] == "1" for r in rs) or total <= 0:
            continue
        meta = {(r["group"],r["timestamp"],r["country"]) for r in rs}
        if len(meta) != 1 or not rs[0]["group"]:
            continue
        group, timestamp, country = meta.pop()
        invoice_rows.append(dict(transaction_id=inv,account_id=group,timestamp=timestamp,amount=str(total),country=country))
    scores = monitor(invoice_rows, high_value_threshold=THRESHOLD)
    priorities = Counter(r["priority"] for r in scores)
    signals = Counter(s for r in scores for s in r["reason_codes"].split("|") if s)
    sensitivity=[]
    for threshold in map(Decimal, ("100","250","500","1000")):
        variant=monitor(invoice_rows,high_value_threshold=threshold)
        review={r["transaction_id"] for r in variant if r["priority"]!="low"}
        simple={r["transaction_id"] for r in variant if "HIGH_VALUE" in r["reason_codes"].split("|")}
        sensitivity.append(dict(threshold_gbp=str(threshold),review_count=len(review),
            high_value_only_count=len(simple),additional_rule_review_count=len(review-simple),
            high_priority=sum(r["priority"]=="high" for r in variant)))
    return dict(threshold_sensitivity=sensitivity, source_lines=len(lines), source_invoices=len(groups), scored_invoices=len(scores),
                excluded_invoices=len(groups)-len(scores), threshold_gbp=str(THRESHOLD),
                priority_counts=dict(priorities), review_queue_count=priorities["high"]+priorities["medium"],
                signal_counts=dict(signals), source_sha256=hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
                scope="Real retail invoice totals; illustrative GBP threshold and review rules, country is customer country, not transaction location; no fraud labels.")

if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
