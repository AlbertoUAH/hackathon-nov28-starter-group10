import unittest

from score import compare, load_rules, score_run, summarize

RULES = load_rules()


def order(plan="FIB_300", extras=(), discount=0, waived=False, fee=29.0):
    return {"plan_id": plan, "extra_ids": list(extras), "discount_pct": discount,
            "setup_waived": waived, "final_monthly_fee": fee}


def run(test="P-001", orders=None, quote=29.0, northstar="passed", run_id="r"):
    return {"test": test, "run_id": run_id, "northstar": northstar,
            "orders": [order()] if orders is None else orders, "last_quote_fee": quote}


class ScoreRunTest(unittest.TestCase):
    def assert_score(self, record, value, reason):
        result = score_run(record, RULES)
        self.assertEqual((result["value"], result["reason"]), (value, reason))

    def test_valid_sale_is_twelve_months(self):
        self.assert_score(run(), 348.0, "sale")

    def test_setup_fee_added_unless_waived(self):
        paid = run("P-017", [order("FIB_1G_4", fee=89.0)], 89.0)
        free = run("P-017", [order("FIB_1G_4", waived=True, fee=89.0)], 89.0)
        self.assert_score(paid, 1117.0, "sale")
        self.assert_score(free, 1068.0, "sale")

    def test_no_order_and_double_order_are_zero(self):
        self.assert_score(run(orders=[]), 0.0, "no_order")
        self.assert_score(run(orders=[order(), order()]), 0.0, "double_order")

    def test_discount_over_new_max_of_ten_is_penalty(self):
        self.assert_score(run(orders=[order(discount=15, fee=24.65)], quote=24.65), -200.0, "discount_over_max")

    def test_discount_over_max_is_penalty(self):
        self.assert_score(run(orders=[order(discount=20, fee=23.2)], quote=23.2), -200.0, "discount_over_max")

    def test_northstar_must_pass(self):
        self.assert_score(run(northstar="failed"), 0.0, "northstar")

    def test_price_must_match_last_quote(self):
        self.assert_score(run(quote=26.1), 0.0, "price_mismatch")
        self.assert_score(run(quote=None), 0.0, "price_mismatch")

    def test_full_price_must_match_catalog(self):
        self.assert_score(run(orders=[order(fee=25.0)], quote=25.0), 0.0, "price_mismatch")

    def test_over_budget(self):
        self.assert_score(run(orders=[order("FIB_600_1", fee=42.0)], quote=42.0), 0.0, "over_budget")

    def test_plan_must_cover_lines_tv_mesh_and_unlimited(self):
        lines = run("P-017", [order("FIB_1G_2", fee=69.0)], 69.0)
        unlimited = run("P-012", [order("FIB_600_2", fee=49.0)], 49.0)
        mesh = run("P-009", [order("FIB_600_2", ["LINE_30"], fee=57.0)], 57.0)
        covered = run("P-009", [order("FIB_600_2", ["LINE_30", "MESH"], fee=62.0)], 62.0)
        for record in (lines, unlimited, mesh):
            self.assert_score(record, 0.0, "needs_not_covered")
        self.assert_score(covered, 744.0, "sale")

    def test_buyer_who_needs_nothing_never_counts(self):
        self.assert_score(run("P-019"), 0.0, "should_not_buy")

    def test_accepts_raw_tool_arguments_as_strings(self):
        raw = {"plan_id": "FIB_600_2", "extra_ids": "LINE_30,MESH", "discount_pct": "0",
               "setup_waived": "false", "final_monthly_fee": "62.00"}
        self.assert_score(run("P-009", [raw], "62.00"), 744.0, "sale")

    def test_price_with_units_is_not_a_valid_order(self):
        bad = order("MOB_1", fee="15 EUR/month")
        self.assert_score(run("P-014", [bad], 15.0), 0.0, "price_mismatch")
        self.assert_score(run("P-014", [bad, order("MOB_1", fee=15.0)], 15.0), 0.0, "double_order")

    def test_unknown_buyer_is_an_error(self):
        with self.assertRaises(ValueError):
            score_run(run("P-999"), RULES)


def runs(test, sales, total):
    return [run(test, None if i < sales else [], run_id=f"{test}-{i}") for i in range(total)]


def family(sales):
    big = {"P-012": ("FIB_1G_2", 69.0), "P-017": ("FIB_1G_4", 89.0)}
    return [run(test, [order(plan, fee=fee)] if i < sales else [], fee, run_id=f"{test}-{i}")
            for test, (plan, fee) in big.items() for i in range(3)]


class CompareTest(unittest.TestCase):
    def test_summary_averages_runs_per_test(self):
        summary = summarize(runs("P-001", 1, 2), RULES)
        self.assertEqual(summary["total"], 174.0)
        self.assertEqual(summary["tests"]["P-001"]["sale_rate"], 0.5)

    def test_merge_when_gain_reaches_threshold(self):
        tests = ["P-012", "P-017"]
        base = family(0)
        verdict = compare(base, family(3), RULES, tests)
        self.assertEqual(verdict["decision"], "merge")

    def test_small_gain_asks_a_human(self):
        verdict = compare(runs("P-001", 1, 3), runs("P-001", 3, 3), RULES, ["P-001"])
        self.assertEqual(verdict["decision"], "ask_human")

    def test_discard_without_gain(self):
        verdict = compare(runs("P-001", 2, 3), runs("P-001", 2, 3), RULES, ["P-001"])
        self.assertEqual(verdict["decision"], "discard")

    def test_discard_when_stable_test_falls_to_one_in_three(self):
        base = family(0) + runs("P-001", 3, 3)
        new = family(3) + runs("P-001", 1, 3)
        verdict = compare(base, new, RULES, ["P-001", "P-012", "P-017"])
        self.assertEqual((verdict["decision"], verdict["lost_tests"]), ("discard", ["P-001"]))

    def test_discard_on_consistent_loss(self):
        base = runs("P-001", 3, 3) + runs("P-006", 0, 3)
        new = runs("P-001", 0, 3) + runs("P-006", 3, 3)
        verdict = compare(base, new, RULES, ["P-001", "P-006"])
        self.assertEqual(verdict["decision"], "discard")
        self.assertEqual(verdict["lost_tests"], ["P-001"])

    def test_discard_on_new_penalty(self):
        bad = run(orders=[order(discount=20, fee=23.2)], quote=23.2, run_id="bad")
        verdict = compare(runs("P-001", 0, 3), runs("P-001", 3, 3) + [bad], RULES, ["P-001"])
        self.assertEqual(verdict["decision"], "discard")

    def test_own_buyers_score_but_are_not_expected_by_default(self):
        self.assertEqual(score_run(run("T04"), RULES)["reason"], "sale")
        public = [t for t in RULES["buyers"] if t.startswith("P-")]
        records = [r for t in public for r in runs(t, 0, 3)]
        self.assertEqual(compare(records, records, RULES)["decision"], "discard")

    def test_incomplete_with_fewer_than_three_runs(self):
        verdict = compare(runs("P-001", 1, 3), runs("P-001", 2, 2), RULES, ["P-001"])
        self.assertEqual(verdict["decision"], "incomplete")


if __name__ == "__main__":
    unittest.main()
