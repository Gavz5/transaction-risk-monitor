"""Explainable transaction alert triage; controlled and public-data experiments."""
import argparse
import csv
import json
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from decimal import Decimal, InvalidOperation
from pathlib import Path
from statistics import median

FIELDS=("transaction_id","account_id","timestamp","amount","country")


def parse(row):
    d={k:("" if row.get(k) is None else str(row[k]).strip()) for k in FIELDS}
    if not d["transaction_id"] or not d["account_id"]:
        raise ValueError("Missing transaction/account ID")
    try:
        stamp=datetime.fromisoformat(d["timestamp"].replace("Z","+00:00"))
        if stamp.tzinfo is None:
            raise ValueError("Timezone required")
        stamp=stamp.astimezone(timezone.utc)
    except (ValueError, OverflowError) as exc:
        raise ValueError("Invalid timestamp or missing timezone") from exc
    d["timestamp"]=stamp.isoformat()
    try:
        amount=Decimal(d["amount"])
        if not amount.is_finite() or amount<=0 or amount>Decimal("1000000000"):
            raise ValueError("Invalid amount")
    except InvalidOperation:
        raise ValueError("Invalid amount")
    if len(d["country"])!=2 or not (d["country"].isascii() and d["country"].isalpha()):
        raise ValueError("Invalid country")
    d["country"]=d["country"].upper()
    return d, stamp, amount


def monitor(rows, *, high_value_threshold=Decimal("50000")):
    try:
        high_value_threshold=Decimal(str(high_value_threshold))
        if not high_value_threshold.is_finite() or high_value_threshold<=0:
            raise ValueError("Threshold must be positive and finite")
    except InvalidOperation as exc:
        raise ValueError("Invalid threshold") from exc
    parsed=sorted(map(parse,rows),key=lambda x:(x[1],x[0]["transaction_id"]))
    history=defaultdict(list)
    ids=set()
    scores=[]
    for row, stamp, amount in parsed:
        if row["transaction_id"] in ids:
            raise ValueError("Duplicate transaction_id")
        ids.add(row["transaction_id"])
        prior=[x for x in history[row["account_id"]] if x[0]<stamp]
        country=row["country"].upper()
        reasons=[]
        score=0
        if amount>=high_value_threshold:
            score+=35; reasons.append("HIGH_VALUE")
        if sum(stamp-t<=timedelta(hours=1) for t,_,_ in prior)>=3:
            score+=30; reasons.append("VELOCITY")
        if len(prior)>=3 and country not in {c for _,_,c in prior}:
            score+=20; reasons.append("NEW_COUNTRY")
        if len(prior)>=5 and amount>=4*median([v for _,v,_ in prior]):
            score+=25; reasons.append("AMOUNT_DEVIATION")
        score=min(score,100)
        priority="high" if score>=60 else "medium" if score>=30 else "low"
        scores.append(dict(**row,score=score,priority=priority,reason_codes="|".join(reasons)))
        history[row["account_id"]].append((stamp,amount,country))
    return scores


def demo():
    rows=[]
    base=datetime(2026,12,1,8,tzinfo=timezone.utc)
    for i in range(7):
        rows.append(dict(transaction_id=f"TX{i:03}",account_id="ACCT-DEMO-1",
                         timestamp=(base+timedelta(minutes=8*i)).isoformat(),
                         amount=str(1000+100*i),country="IN"))
    rows.append(dict(transaction_id="TX999",account_id="ACCT-DEMO-1",
                     timestamp=(base+timedelta(minutes=59)).isoformat(),amount="80000",country="SG"))
    rows.append(dict(transaction_id="TX100",account_id="ACCT-DEMO-2",
                     timestamp=base.isoformat(),amount="750",country="IN"))
    return rows


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--demo",action="store_true")
    p.add_argument("--input")
    p.add_argument("--out",default="output")
    a=p.parse_args()
    if a.demo:
        rows=demo()
    elif a.input:
        with open(a.input,newline="",encoding="utf-8") as f:
            rows=list(csv.DictReader(f))
    else:
        p.error("Choose --demo or --input")
    scores=monitor(rows)
    queue=sorted([r for r in scores if r["priority"]!="low"],key=lambda r:(-r["score"],r["timestamp"]))
    out=Path(a.out)
    out.mkdir(parents=True,exist_ok=True)
    for filename, records in (("transaction_scores.csv",scores),("review_queue.csv",queue)):
        with (out/filename).open("w",newline="",encoding="utf-8") as f:
            w=csv.DictWriter(f,fieldnames=[*FIELDS,"score","priority","reason_codes"])
            w.writeheader(); w.writerows(records)
    summary=dict(transactions=len(scores),review_queue=len(queue),
                 high=sum(r["priority"]=="high" for r in scores),
                 medium=sum(r["priority"]=="medium" for r in scores),
                 low=sum(r["priority"]=="low" for r in scores))
    (out/"summary.json").write_text(json.dumps(summary,indent=2),encoding="utf-8")
    print(json.dumps(summary,indent=2))


if __name__=="__main__":
    main()
