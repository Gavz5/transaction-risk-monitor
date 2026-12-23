# Technical review — 24 December 2026

### Alert workload and sensitivity

A rule score is a review priority, not a probability of fraud. The public case contains 41 eligible invoice totals, not labelled financial crime. Compare the full rule set to a simple high-value-only rule:

| Illustrative threshold (GBP) | Full-rule review queue | High-value-only queue | Additional reviews |
|---|---:|---:|---:|
| 100 | 33 | 31 | 2 |
| 250 | 28 | 26 | 2 |
| 500 | 10 | 7 | 3 |
| 1,000 | 6 | 3 | 3 |

At £250, 3 high and 25 medium out of 41 invoices. Higher amount thresholds reduce the queue in this sample; they do not establish an optimal threshold or show whether added reviews are fraudulent.

Validation now rejects missing IDs, invalid thresholds, non-ASCII country codes and unrepresentable timestamps. Timestamps are normalized to UTC. Tests cover out-of-order input, same-timestamp events (not counted as prior), exact 60-minute boundary, account isolation and workload counts.

### Boundaries

No fraud labels, model precision, false-positive rate, risk probability or claim of actual banking deployment. The source is an attributed UCI public mirror (not compared row-by-row with original workbook), a narrow morning retail sample. Customer country is not transaction location, group aliases are not real bank accounts, and the default synthetic INR threshold differs from the GBP public study. Real use requires validated signals, representative history, capacity and governance review.

### Reproduce and verify

Run `python public_study.py` to reproduce the published JSON and `python -m unittest discover -v` to execute the full suite (9 local tests passed during this review). Before publishing a new result, regenerate the JSON, run the tests, compare against source values, report all relevant benchmarks and failures, and document any data or scope changes. Tests are finite checks, not independent production certification.
