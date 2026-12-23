import unittest
from monitor import demo, monitor

class MonitorTests(unittest.TestCase):
    def test_explain_anomaly(self):
        result=monitor(demo())
        high=next(x for x in result if x["transaction_id"]=="TX999")
        self.assertEqual(high["priority"],"high")
        self.assertEqual(high["score"],100)
        self.assertIn("AMOUNT_DEVIATION",high["reason_codes"])
    def test_no_future_leakage(self):
        rows=demo()
        before=monitor(rows[:-2])
        after=monitor(rows)
        for x in before:
            self.assertEqual(x,next(y for y in after if y["transaction_id"]==x["transaction_id"]))
    def test_duplicate_rejected(self):
        rows=demo()
        with self.assertRaises(ValueError):
            monitor(rows+[rows[0]])

if __name__=="__main__":
    unittest.main()
