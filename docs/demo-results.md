# Reproducible demonstration results

These results were computed locally from the repository's fictional demo inputs. They demonstrate the workflow, not real operational performance.

## summary.json

```json
{
  "transactions": 9,
  "review_queue": 5,
  "high": 1,
  "medium": 4,
  "low": 4
}
```

## review_queue.csv

```csv
transaction_id,account_id,timestamp,amount,country,score,priority,reason_codes
TX999,ACCT-DEMO-1,2026-12-01T08:59:00+00:00,80000,SG,100,high,HIGH_VALUE|VELOCITY|NEW_COUNTRY|AMOUNT_DEVIATION
TX003,ACCT-DEMO-1,2026-12-01T08:24:00+00:00,1300,IN,30,medium,VELOCITY
TX004,ACCT-DEMO-1,2026-12-01T08:32:00+00:00,1400,IN,30,medium,VELOCITY
TX005,ACCT-DEMO-1,2026-12-01T08:40:00+00:00,1500,IN,30,medium,VELOCITY
TX006,ACCT-DEMO-1,2026-12-01T08:48:00+00:00,1600,IN,30,medium,VELOCITY
```

## transaction_scores.csv

```csv
transaction_id,account_id,timestamp,amount,country,score,priority,reason_codes
TX000,ACCT-DEMO-1,2026-12-01T08:00:00+00:00,1000,IN,0,low,
TX100,ACCT-DEMO-2,2026-12-01T08:00:00+00:00,750,IN,0,low,
TX001,ACCT-DEMO-1,2026-12-01T08:08:00+00:00,1100,IN,0,low,
TX002,ACCT-DEMO-1,2026-12-01T08:16:00+00:00,1200,IN,0,low,
TX003,ACCT-DEMO-1,2026-12-01T08:24:00+00:00,1300,IN,30,medium,VELOCITY
TX004,ACCT-DEMO-1,2026-12-01T08:32:00+00:00,1400,IN,30,medium,VELOCITY
TX005,ACCT-DEMO-1,2026-12-01T08:40:00+00:00,1500,IN,30,medium,VELOCITY
TX006,ACCT-DEMO-1,2026-12-01T08:48:00+00:00,1600,IN,30,medium,VELOCITY
TX999,ACCT-DEMO-1,2026-12-01T08:59:00+00:00,80000,SG,100,high,HIGH_VALUE|VELOCITY|NEW_COUNTRY|AMOUNT_DEVIATION
```
