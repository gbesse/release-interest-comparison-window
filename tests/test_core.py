import unittest
from release_interest_comparison_window import run
fixture = {'first': {'2026-12-01': 5, '2026-12-02': 1}, 'second': {'2026-12-02': 2, '2026-12-03': 100}}
class DomainTests(unittest.TestCase):
    def test_domain_result(self):
        self.assertEqual(run(fixture), {'common_days': ['2026-12-02'], 'first_only': ['2026-12-01'], 'second_only': ['2026-12-03'], 'first_total': 1, 'second_total': 2, 'observed_delta': 1})
    
    def test_no_shared_days_gives_no_delta(self):
        self.assertIsNone(run({"first":{},"second":{"2026-12-01":0}})["observed_delta"])
