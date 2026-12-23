# Transaction Risk Monitor

## Technical review (24 December 2026)

Added a four-threshold queue sensitivity analysis versus a high-value-only rule, plus UTC normalization and input validation. **9 local tests passed.** Read the [technical review](docs/technical_review.md) for verified results, failure cases, reproduction steps and limitations.

## Public-data / public-reference case study (23 December 2026)

The study scores 41 eligible public retail invoices from 500 lines (4 excluded: cancellation, nonpositive total or potentially truncated final invoice). An illustrative £250 high-value threshold is used in GBP; the existing default threshold remains unchanged. It yields 28 review items (3 high, 25 medium), not verified fraud. The group aliases represent source customer groups, not bank accounts; country is residence, not transaction location. The 500-line morning sample cannot support generalisation or meaningful false-positive claims.

Reproduce: `python public_study.py`; verify: `python -m unittest discover -v`. Inspect the [published result](public_results.json) and [runner](public_study.py). 
**Public data attribution:** Daqing Chen (2015), [Online Retail, UCI Machine Learning Repository](https://doi.org/10.24432/C5BW33), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Adapted from the first 500 rows as provided by the [public CSV mirror (pinned blob commit available via its history)](https://github.com/rkharwar-nv/dataset_analysis/blob/main/samples/uci-online-retail-sample.csv), blob SHA `de8181d2977a9ab3b0dc1c48352abb9db4a95075`. Source invoice/customer identifiers replaced with sequential aliases; descriptions and stock codes removed; country names converted to alpha-2 codes; 1 December 2010 UK-local timestamps assumed GMT; quantity and unit price retained. This is a sample obtained via a mirror, not independently compared row-by-row with the original XLSX. The adapted `public_retail.csv` checksum is recorded in the result. No employer, university or confidential records are included. The source-data license applies to the adapted CSV, separately from any code license.



An explainable, rule-based transaction monitoring reference case for financial crime operations. It flags unusual patterns for **human review**, not automated adverse action, and includes a separate public retail invoice experiment alongside the generated fictional demo.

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

See the updated test count above.
