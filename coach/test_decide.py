import unittest

from decide import combine, latest_group
from score import load_rules

RULES = load_rules()


class LatestGroupTest(unittest.TestCase):
    def test_picks_the_newest_commit_of_a_branch(self):
        groups = {"coach-v7@01a221d7": [1], "coach-v7@01a221e9": [2], "coach-v70@01a221ff": [3]}
        self.assertEqual(latest_group(groups, "coach/v7"), [2])

    def test_missing_branch_gives_no_runs(self):
        self.assertEqual(latest_group({}, "coach/v7"), [])


def verdict(decision, base, new):
    return {"decision": decision, "base_total": base, "new_total": new}


class CombineTest(unittest.TestCase):
    def test_merge_needs_public_merge_and_no_drop_on_own_buyers(self):
        self.assertEqual(combine(verdict("merge", 100, 2000), verdict("discard", 100, 150), RULES), "merge")
        self.assertEqual(combine(verdict("merge", 100, 2000), verdict("discard", 100, 50), RULES), "ask_human")

    def test_public_discard_or_incomplete_wins(self):
        self.assertEqual(combine(verdict("discard", 100, 50), verdict("merge", 100, 900), RULES), "discard")
        self.assertEqual(combine(verdict("incomplete", 100, 900), verdict("merge", 0, 900), RULES), "incomplete")

    def test_small_public_gain_asks_a_human(self):
        self.assertEqual(combine(verdict("ask_human", 100, 300), verdict("merge", 0, 900), RULES), "ask_human")

    def test_without_own_runs_public_decides(self):
        self.assertEqual(combine(verdict("merge", 100, 2000), None, RULES), "merge")


if __name__ == "__main__":
    unittest.main()
