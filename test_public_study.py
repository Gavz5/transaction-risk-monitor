import unittest
import json
from pathlib import Path
import public_study

class PublicStudyTests(unittest.TestCase):
    def test_case_invariants(self):
        r=public_study.run()
        self.assertEqual(r["scored_invoices"],41)
        self.assertEqual(r["scored_invoices"]+r["excluded_invoices"],r["source_invoices"])
        self.assertEqual(sum(r["priority_counts"].values()),r["scored_invoices"])
        self.assertEqual(r["review_queue_count"],28)
        self.assertEqual(r["threshold_gbp"],"250")
    def test_published_output_reproducible(self):
        expected=json.loads(Path(__file__).with_name("public_results.json").read_text())
        self.assertEqual(public_study.run(),expected)

if __name__ == "__main__":
    unittest.main()
