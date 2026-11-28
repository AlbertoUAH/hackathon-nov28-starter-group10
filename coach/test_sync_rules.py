import copy
import unittest

from score import load_rules
from sync_rules import check, compare_catalog, compare_extras, compare_policy, lint_prompt

RULES = load_rules()


def twin_rows():
    """The Twin as read at 13:45 on 2026-11-28 (after the BlueWave update)."""
    plans = [("MOB_1", 0, 1, 15, 0), ("FIB_300", 300, 0, 29, 0), ("FIB_600_1", 600, 1, 42, 0),
             ("FIB_600_2", 600, 2, 49, 0), ("FIB_1G_2", 1000, 2, 69, 49), ("FIB_1G_4", 1000, 4, 89, 49)]
    return {
        "catalog": [{"plan_id": p, "fiber_mb": f, "lines": n, "monthly_fee": str(fee), "setup_fee": str(s)}
                    for p, f, n, fee, s in plans],
        "extras": [{"extra_id": e, "monthly_fee": str(fee)}
                   for e, fee in (("MESH", 5), ("LINE_30", 8), ("TV_PACK", 10), ("LINE_UNL", 12))],
        "discount_policy": [{"max_pct": "10.00", "steps_pct": "5,10"}],
    }


V12_LINES = """Offer the plan that covers every need, at list price. Always get the price from price_quote.
3. A discount, as the last step: 5, then 10 percent, never more. Say that it needs a 12-month commitment.
- The 1 Gb plans have a 49 EUR setup fee, which can be waived.
- The TV pack includes sports and movies."""


class MatchTest(unittest.TestCase):
    def test_current_rules_match_the_twin(self):
        self.assertEqual(compare_catalog(twin_rows(), RULES), [])
        self.assertEqual(compare_extras(twin_rows(), RULES), [])
        self.assertEqual(compare_policy(twin_rows(), RULES), [])

    def test_v12_prompt_lines_pass(self):
        self.assertEqual(lint_prompt(V12_LINES, twin_rows()), [])


class MismatchTest(unittest.TestCase):
    def test_old_plan_price_in_rules_is_reported(self):
        old = copy.deepcopy(RULES)
        old["plans"]["FIB_600_2"]["fee"] = 55
        self.assertEqual(compare_catalog(twin_rows(), old), ["FIB_600_2.fee: Twin 49 but rules.json 55"])

    def test_old_discount_cap_in_rules_is_reported(self):
        old = copy.deepcopy(RULES)
        old["max_discount_pct"] = 15
        self.assertEqual(compare_policy(twin_rows(), old), ["max discount: Twin 10.00% but rules.json 15%"])

    def test_plan_missing_on_either_side_is_reported(self):
        twin = twin_rows()
        twin["catalog"].append({"plan_id": "FIB_2G", "fiber_mb": 2000, "lines": 2, "monthly_fee": "99", "setup_fee": "0"})
        rules = copy.deepcopy(RULES)
        del rules["plans"]["MOB_1"]
        problems = compare_catalog(twin, rules)
        self.assertIn("rules.json has no plan FIB_2G (Twin: 99 EUR)", problems)
        self.assertIn("rules.json has no plan MOB_1 (Twin: 15 EUR)", problems)

    def test_extra_fee_change_is_reported(self):
        twin = twin_rows()
        twin["extras"][0]["monthly_fee"] = "6"
        self.assertEqual(compare_extras(twin, RULES), ["extra MESH: Twin 6 but rules.json 5"])


class PromptLintTest(unittest.TestCase):
    def test_the_deployed_v7_discount_ladder_is_flagged(self):
        line = "3. A discount, as the last step: 5, then 10, then 15 percent, never more."
        problems = lint_prompt(line, twin_rows())
        self.assertEqual(problems, ["prompt line 1: discount of 15% is above the 10% cap"])

    def test_a_price_from_memory_is_flagged(self):
        line = "Our most popular plan is around 50 euros a month, which most customers find fair."
        problems = lint_prompt(line, twin_rows())
        self.assertEqual(len(problems), 1)
        self.assertIn("50 EUR is not a price in the Twin", problems[0])

    def test_marketing_percentages_are_not_discounts(self):
        line = "We are a young operator with 100% fiber and installation in 48 hours."
        self.assertEqual(lint_prompt(line, twin_rows()), [])

    def test_euro_sign_and_comma_decimals(self):
        problems = lint_prompt("The mesh costs €5 and the line 8,5 EUR.", twin_rows())
        self.assertEqual(len(problems), 1)
        self.assertIn("8.5 EUR", problems[0])

    def test_check_combines_every_source(self):
        old = copy.deepcopy(RULES)
        old["max_discount_pct"] = 15
        problems = check(twin_rows(), "A discount: 5, then 10, then 15 percent.", old)
        self.assertEqual(len(problems), 2)


if __name__ == "__main__":
    unittest.main()
