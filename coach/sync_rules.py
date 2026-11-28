"""Check that coach/rules.json and the agent prompt still match the Nimbus Twin.

The 13:45 market update changed the catalog (Fiber 600 + 2 Lines 55 -> 49 EUR) and the discount cap (15 -> 10%).
The deployed prompt still said "15 percent" and rules.json still had 55, and nobody saw it for an hour. This script
makes that check mechanical.

Usage: python3 sync_rules.py TWIN.json PROMPT.md [RULES.json]

TWIN.json holds the `rows` of three query_twin results, copied unchanged:
    {"catalog": [...], "extras": [...], "discount_policy": [...]}
    (SELECT * FROM catalog / extras / discount_policy)
PROMPT.md is the prompt of the deployed branch (get_node_schema, current_values.prompt).
Exit code 0 when everything matches, 1 with one line per problem.
"""

import json
import re
import sys
from pathlib import Path
from typing import Any

from score import RULES_PATH, load_rules

Record = dict[str, Any]
PERCENT = re.compile(r"(\d+(?:\.\d+)?)\s*(?:percent|%)", re.IGNORECASE)
EUROS = re.compile(r"(\d+(?:[.,]\d+)?)\s*(?:euros?|EUR|€)|€\s*(\d+(?:[.,]\d+)?)", re.IGNORECASE)


def _num(value: Any) -> float:
    return float(str(value).replace(",", "."))


def compare_catalog(twin: Record, rules: Record) -> list[str]:
    problems = []
    plans = rules["plans"]
    seen = set()
    for row in twin["catalog"]:
        plan = row["plan_id"]
        seen.add(plan)
        if plan not in plans:
            problems.append(f"rules.json has no plan {plan} (Twin: {row['monthly_fee']} EUR)")
            continue
        for twin_key, rules_key in (("monthly_fee", "fee"), ("setup_fee", "setup"),
                                    ("fiber_mb", "fiber_mb"), ("lines", "lines")):
            if _num(row[twin_key]) != _num(plans[plan][rules_key]):
                problems.append(f"{plan}.{rules_key}: Twin {row[twin_key]} but rules.json {plans[plan][rules_key]}")
    problems += [f"rules.json has plan {plan} that the Twin does not" for plan in plans if plan not in seen]
    return problems


def compare_extras(twin: Record, rules: Record) -> list[str]:
    problems = []
    seen = set()
    for row in twin["extras"]:
        extra = row["extra_id"]
        seen.add(extra)
        if extra not in rules["extras"]:
            problems.append(f"rules.json has no extra {extra}")
        elif _num(row["monthly_fee"]) != _num(rules["extras"][extra]):
            problems.append(f"extra {extra}: Twin {row['monthly_fee']} but rules.json {rules['extras'][extra]}")
    problems += [f"rules.json has extra {extra} that the Twin does not" for extra in rules["extras"] if extra not in seen]
    return problems


def compare_policy(twin: Record, rules: Record) -> list[str]:
    policy = twin["discount_policy"][0]
    if _num(policy["max_pct"]) != _num(rules["max_discount_pct"]):
        return [f"max discount: Twin {policy['max_pct']}% but rules.json {rules['max_discount_pct']}%"]
    return []


def lint_prompt(prompt: str, twin: Record) -> list[str]:
    """Flag discounts above the cap and euro amounts that are not a catalog, setup or extra fee."""
    policy = twin["discount_policy"][0]
    cap = _num(policy["max_pct"])
    valid = {_num(row["monthly_fee"]) for row in twin["catalog"]}
    valid |= {_num(row["setup_fee"]) for row in twin["catalog"]}
    valid |= {_num(row["monthly_fee"]) for row in twin["extras"]}
    problems = []
    for number, line in enumerate(prompt.splitlines(), 1):
        if "discount" in line.lower():
            problems += [f"prompt line {number}: discount of {value:g}% is above the {cap:g}% cap"
                         for value in (_num(match) for match in PERCENT.findall(line)) if value > cap]
        for first, second in EUROS.findall(line):
            amount = _num(first or second)
            if amount not in valid:
                problems.append(f"prompt line {number}: {amount:g} EUR is not a price in the Twin "
                                f"(quote only with price_quote): {line.strip()[:90]}")
    return problems


def check(twin: Record, prompt: str, rules: Record) -> list[str]:
    return (compare_catalog(twin, rules) + compare_extras(twin, rules) + compare_policy(twin, rules)
            + lint_prompt(prompt, twin))


def main(argv: list[str]) -> int:
    if len(argv) not in (3, 4):
        print(__doc__)
        return 2
    twin = json.loads(Path(argv[1]).read_text())
    rules = load_rules(Path(argv[3])) if len(argv) == 4 else load_rules(RULES_PATH)
    problems = check(twin, Path(argv[2]).read_text(), rules)
    for problem in problems:
        print(problem)
    print("in sync" if not problems else f"{len(problems)} problem(s): fix them before measuring anything")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
