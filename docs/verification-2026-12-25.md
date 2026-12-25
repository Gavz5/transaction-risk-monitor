# Verification • 25 December 2026

Tested revision [371a96e](https://github.com/Gavz5/transaction-risk-monitor/tree/371a96ec20118a8748403fa618187612031dafe8). Python 3.12.16, local run. All 9 tests passed. The rerun matched [the saved results](../public_results.json) by JSON value.

At £250, 26 invoices met the amount threshold and the rules flagged 28 overall. These are review signals. The retail data has no verified fraud labels.

## Worked example

Separate teaching example with hypothetical inputs. Copy into Python 3 with assertions enabled. [Reference](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.precision_recall_fscore_support.html)

```python
# Fraud alerts | hypothetical, independently labelled outcomes
def pct(n, d):
    return round(100*n/d, 1) if d else None
def scores(detected, false_alarms, missed, legitimate):
    assert min(detected, false_alarms, missed, legitimate) >= 0
    assert detected + false_alarms + missed + legitimate == 1000
    return pct(detected, detected+false_alarms), pct(detected, detected+missed)
assert scores(80,20,20,880) == (80,80)
assert scores(80,20,40,860) == (80,66.7)
assert scores(0,0,0,1000) == (None,None)
print("Precision and recall (%)", scores(80,20,20,880), scores(80,20,40,860))
```

Observed output

```text
Precision and recall (%) (80.0, 80.0) (80.0, 66.7)
```

## Reproduce the project checks

From the tested revision run `python -m unittest discover -v` and `python public_study.py`. Compare the second command’s JSON with public_results.json. The test count excludes any separate teaching example above. These checks cover the documented scenarios only.

[Technical review](technical_review.md)

```text
test_invalid_inputs (test_deep_review.ReviewTests.test_invalid_inputs) ... ok
test_order_and_simultaneous_events (test_deep_review.ReviewTests.test_order_and_simultaneous_events) ... ok
test_threshold_workload (test_deep_review.ReviewTests.test_threshold_workload) ... ok
test_velocity_boundary_account_isolation (test_deep_review.ReviewTests.test_velocity_boundary_account_isolation) ... ok
test_duplicate_rejected (test_monitor.MonitorTests.test_duplicate_rejected) ... ok
test_explain_anomaly (test_monitor.MonitorTests.test_explain_anomaly) ... ok
test_no_future_leakage (test_monitor.MonitorTests.test_no_future_leakage) ... ok
test_case_invariants (test_public_study.PublicStudyTests.test_case_invariants) ... ok
test_published_output_reproducible (test_public_study.PublicStudyTests.test_published_output_reproducible) ... ok

----------------------------------------------------------------------
Ran 9 tests in 0.010s

OK
```
