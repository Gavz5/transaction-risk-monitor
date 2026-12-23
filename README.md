# Transaction Risk Monitor

An explainable, rule-based transaction monitoring reference case for financial crime operations. It flags unusual patterns for **human review**, not automated adverse action, and uses only generated fictional transactions.

## Business use case
Analysts need to prioritize alerts with clear reasons and avoid treating every transaction as suspicious. This implementation calculates independent signals using a rolling history strictly preceding each transaction.

| Rule | Illustrative signal | Points |
| --- | --- | ---: |
| High value | Amount at least INR 50,000 | 35 |
| Velocity | At least 3 earlier events in prior 60 minutes | 30 |
| New country | Established history of 3+ earlier events; new country | 20 |
| Amount deviation | 5+ earlier events, at least 4x past median | 25 |

Scores >= 60 are high priority, >= 30 medium, otherwise low. These are chosen demonstration thresholds, not regulatory requirements, fraud probabilities or a production model. No protected attributes or real customer identities are used.

## Run
Python 3.10+, no dependencies.
```bash
python monitor.py --demo --out output
python -m unittest discover -v
```
To use a non-sensitive test file: `python monitor.py --input transactions.csv --out output`. Columns: `transaction_id,account_id,timestamp,amount,country`. ISO UTC timestamps, INR amounts; country is a two-letter code. Outputs `transaction_scores.csv`, `review_queue.csv` and `summary.json`.

## Responsible controls
Chronological event processing, consistent ordering, reason codes, no future-data leakage, duplicate transaction rejection, bounded score and no automatic account restrictions. Production deployment would require calibration on representative labelled data, human oversight, data governance and ongoing monitoring.

**Portfolio relevance:** transaction monitoring, financial crime analytics, Python, operational risk and explainability.

## Reproducible demonstration result
Demo result: 9 transactions, 5 analyst-review alerts (1 high, 4 medium), 4 low-priority events.

The three unit tests included in this repository passed locally.
