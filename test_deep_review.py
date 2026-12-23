import unittest
from monitor import monitor
from public_study import run

def row(i,stamp,acct="A",amount="10"):
    return dict(transaction_id=i,account_id=acct,timestamp="2026-01-01T"+stamp,amount=amount,country="GB")

class ReviewTests(unittest.TestCase):
    def test_order_and_simultaneous_events(self):
        rows=[row(str(i),"01:00:00+00:00") for i in range(4)]
        self.assertEqual(monitor(rows),monitor(rows[::-1]))
        self.assertTrue(all(x["score"]==0 for x in monitor(rows)))
    def test_velocity_boundary_account_isolation(self):
        rows=[row("a","00:00:00+00:00"),row("b","00:10:00+00:00"),row("c","00:20:00+00:00"),
            row("d","01:00:00+00:00"),row("e","01:00:00+00:00","B")]
        scores={r["transaction_id"]:r for r in monitor(rows)}
        self.assertIn("VELOCITY",scores["d"]["reason_codes"])
        self.assertEqual(scores["e"]["score"],0)
        rows[3]=row("d","01:00:01+00:00")
        self.assertNotIn("VELOCITY",monitor(rows)[-1]["reason_codes"])
    def test_invalid_inputs(self):
        r=row(None,"01:00:00+00:00")
        with self.assertRaises(ValueError):monitor([r])
        for threshold in (0,-1,"NaN","Infinity"):
            with self.assertRaises(ValueError):monitor([],high_value_threshold=threshold)
    def test_threshold_workload(self):
        r=run()
        self.assertEqual([x["review_count"] for x in r["threshold_sensitivity"]],[33,28,10,6])
        self.assertEqual([x["high_value_only_count"] for x in r["threshold_sensitivity"]],[31,26,7,3])
