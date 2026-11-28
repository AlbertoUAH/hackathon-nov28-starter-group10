import unittest

from pool import branch_records, classify, pool
from score import load_rules

RULES = load_rules()


def record(test: str, sale: bool, run_id: str = "r") -> dict:
    order = {"plan_id": "FIB_300", "extra_ids": [], "discount_pct": 0, "setup_waived": False,
             "final_monthly_fee": 29.0}
    return {"test": test, "run_id": run_id, "northstar": "passed",
            "orders": [order] if sale else [], "last_quote_fee": 29.0}


def runs(test: str, sales: int, total: int) -> list[dict]:
    return [record(test, i < sales, f"{test}-{i}") for i in range(total)]


class ClassifyTest(unittest.TestCase):
    def test_always_never_swing(self):
        self.assertEqual(classify(5, 5), "always")
        self.assertEqual(classify(0, 5), "never")
        self.assertEqual(classify(2, 5), "swing")

    def test_too_few_runs_is_unknown(self):
        self.assertEqual(classify(3, 3), "unknown")
        self.assertEqual(classify(0, 1), "unknown")


class PoolTest(unittest.TestCase):
    def test_pools_runs_of_one_buyer_across_versions(self):
        records = runs("P-001", 2, 3) + runs("P-001", 1, 3) + runs("P-002", 0, 4)
        pooled = pool(records, RULES)
        self.assertEqual((pooled["P-001"]["runs"], pooled["P-001"]["sales"]), (6, 3))
        self.assertEqual(pooled["P-001"]["kind"], "swing")
        self.assertEqual(pooled["P-002"]["kind"], "never")
        self.assertEqual(pooled["P-001"]["mean_eur"], 174.0)

    def test_prefix_filters_buyers(self):
        records = runs("P-001", 4, 4) + runs("S-001", 4, 4)
        self.assertEqual(list(pool(records, RULES, "S-")), ["S-001"])

    def test_input_is_not_mutated(self):
        records = runs("P-001", 1, 4)
        before = [dict(r) for r in records]
        pool(records, RULES)
        self.assertEqual(records, before)


class BranchRecordsTest(unittest.TestCase):
    def test_takes_every_commit_of_the_named_branches_only(self):
        groups = {"coach-v7-offer@aaaa1111": runs("P-001", 1, 2), "coach-v7-offer@bbbb2222": runs("P-001", 2, 2),
                  "coach-v11@cccc3333": runs("P-001", 0, 2)}
        self.assertEqual(len(branch_records(groups, ["coach/v7-offer"])), 4)


if __name__ == "__main__":
    unittest.main()
