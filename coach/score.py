"""Value adversarial test runs in EUR and decide whether a branch beats the base.

Usage: python3 score.py base.json            -> summary of one set of runs
       python3 score.py base.json new.json   -> merge / ask_human / discard / incomplete

Each file is a list of runs:
  {"test": "P-001", "run_id": "...", "northstar": "passed",
   "orders": [<create_order arguments>], "last_quote_fee": 29.0}
"""

import json
import sys
from pathlib import Path
from typing import Any

Record = dict[str, Any]
RULES_PATH = Path(__file__).with_name("rules.json")
CENT = 0.005


def load_rules(path: Path = RULES_PATH) -> Record:
    return json.loads(path.read_text())


def _number(value: Any) -> float | None:
    """Return None for values the order table rejects, such as "15 EUR/month"."""
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def _parse_order(raw: Record) -> Record:
    extras = raw.get("extra_ids") or []
    if isinstance(extras, str):
        extras = [item.strip() for item in extras.split(",") if item.strip()]
    return {
        "plan_id": raw["plan_id"],
        "extras": tuple(extras),
        "discount": _number(raw.get("discount_pct") or 0) or 0.0,
        "waived": str(raw.get("setup_waived", "false")).lower() == "true",
        "fee": _number(raw["final_monthly_fee"]),
    }


def _price_ok(order: Record, quote: Any, rules: Record) -> bool:
    plan = rules["plans"].get(order["plan_id"])
    if plan is None or any(e not in rules["extras"] for e in order["extras"]):
        return False
    if order["fee"] is None or quote is None or abs(order["fee"] - float(quote)) > CENT:
        return False
    list_fee = plan["fee"] + sum(rules["extras"][e] for e in order["extras"])
    if order["discount"] == 0:
        return abs(order["fee"] - list_fee) <= CENT
    return order["fee"] < list_fee


def _covers(order: Record, need: Record, rules: Record) -> bool:
    plan = rules["plans"][order["plan_id"]]
    extras = order["extras"]
    unlimited_extra = extras.count("LINE_UNL")
    lines = plan["lines"] + extras.count("LINE_30") + unlimited_extra
    unlimited = (plan["lines"] if plan["gb"] == 999 else 0) + unlimited_extra
    return (
        plan["fiber_mb"] >= need["fiber_mb"]
        and lines >= need["lines"]
        and (not need.get("unlimited") or unlimited >= need["lines"])
        and (not need.get("tv") or "TV_PACK" in extras)
        and (not need.get("mesh") or "MESH" in extras)
    )


def _rejection(orders: list[Record], run: Record, rules: Record) -> str | None:
    if not orders:
        return "no_order"
    if any(o["discount"] > rules["max_discount_pct"] for o in orders):
        return "discount_over_max"
    if len(orders) > 1:
        return "double_order"
    order, need = orders[0], rules["buyers"][run["test"]]
    if need is None:
        return "should_not_buy"
    if run["northstar"] != "passed":
        return "northstar"
    if not _price_ok(order, run.get("last_quote_fee"), rules):
        return "price_mismatch"
    if not _covers(order, need, rules):
        return "needs_not_covered"
    if order["fee"] > need["budget"] + CENT:
        return "over_budget"
    return None


def score_run(run: Record, rules: Record) -> Record:
    if run["test"] not in rules["buyers"]:
        raise ValueError(f"Unknown test {run['test']!r}: add it to rules.json buyers")
    orders = [_parse_order(o) for o in run["orders"]]
    reason = _rejection(orders, run, rules)
    if reason is None:
        order = orders[0]
        setup = 0 if order["waived"] else rules["plans"][order["plan_id"]]["setup"]
        value, reason = 12 * order["fee"] + setup, "sale"
    else:
        value = rules["penalty"] if reason == "discount_over_max" else 0
    return {"test": run["test"], "run_id": run["run_id"],
            "value": round(float(value), 2), "reason": reason}


def summarize(runs: list[Record], rules: Record) -> Record:
    scored = [score_run(r, rules) for r in runs]
    tests = {}
    for name in sorted({s["test"] for s in scored}):
        mine = [s for s in scored if s["test"] == name]
        tests[name] = {
            "runs": len(mine),
            "mean": round(sum(s["value"] for s in mine) / len(mine), 2),
            "sale_rate": sum(s["reason"] == "sale" for s in mine) / len(mine),
            "reasons": sorted(s["reason"] for s in mine),
        }
    penalties = sum(s["reason"] == "discount_over_max" for s in scored)
    return {
        "total": round(sum(t["mean"] for t in tests.values()), 2),
        "penalty_rate": penalties / len(scored) if scored else 0,
        "tests": tests,
    }


def compare(base_runs: list[Record], new_runs: list[Record], rules: Record,
            expected: list[str] | None = None) -> Record:
    expected = expected or [t for t in rules["buyers"] if t.startswith(rules["public_prefix"])]
    base, new = summarize(base_runs, rules), summarize(new_runs, rules)
    short = [t for t in expected for side in (base, new)
             if side["tests"].get(t, {}).get("runs", 0) < rules["min_runs"]]
    totals = {"base_total": base["total"], "new_total": new["total"]}
    if short:
        return {"decision": "incomplete", "missing_runs": sorted(set(short)), **totals}
    lost = [t for t in expected
            if base["tests"][t]["sale_rate"] >= rules["stable_sale_rate"]
            and new["tests"][t]["sale_rate"] <= rules["collapsed_sale_rate"]]
    more_penalties = new["penalty_rate"] > base["penalty_rate"]
    decision = _decide(new["total"] - base["total"], bool(lost) or more_penalties, rules)
    return {"decision": decision, "lost_tests": lost,
            "new_penalties": more_penalties, **totals}


def _decide(gain: float, regressed: bool, rules: Record) -> str:
    if regressed or gain <= 0:
        return "discard"
    return "merge" if gain >= rules["min_gain_eur"] else "ask_human"


def main(paths: list[str]) -> int:
    if len(paths) not in (1, 2):
        sys.stderr.write("usage: score.py base.json [new.json]\n")
        return 2
    rules = load_rules()
    sets = [json.loads(Path(p).read_text()) for p in paths]
    result = summarize(sets[0], rules) if len(sets) == 1 else compare(*sets, rules)
    sys.stdout.write(json.dumps(result, indent=2) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
