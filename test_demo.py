import unittest
from demo import analyze


class AnalyzeTest(unittest.TestCase):
    def test_equal_item_weight(self):
        self.assertEqual(analyze({"items": {"1": ["a"] * 8, "2": ["b"]}})["preference_delta"], 0)

    def test_all_ties(self):
        self.assertEqual(analyze({"items": {"1": ["tie"], "2": ["tie"]}})["interval_95"], [0, 0])

    def test_reject_single_item(self):
        with self.assertRaises(ValueError):
            analyze({"items": {"1": ["a"]}})
