"""Pool the graded runs of each buyer across versions and classify it.

Usage: python3 pool.py [--prefix P-] BRANCH [BRANCH ...] [-- LOG.jsonl ...]
  BRANCH is a branch name ("coach/v7-offer"); every commit of it is pooled.

Why: one pass of the same prompt swings by about 2000 EUR, so versions are not compared on totals.
A buyer that always sells is a regression guard, one that never sells needs data no prompt can add,
and a buyer that swings is where a rule can change the outcome: contrast its won and lost calls.
"""

import sys
from pathlib import Path
from typing import Any

from decide import default_logs
from extract import build_records, parse_log
from score import load_rules, score_run

Json = dict[str, Any]
MIN_RUNS = 4
KIND_ORDER = {"swing": 0, "never": 1, "always": 2, "unknown": 3}


def classify(sales: int, runs: int, min_runs: int = MIN_RUNS) -> str:
    if runs < min_runs:
        return "unknown"
    if sales == runs:
        return "always"
    return "never" if sales == 0 else "swing"


def branch_records(groups: dict[str, list[Json]], branches: list[str]) -> list[Json]:
    wanted = {b.replace("/", "-") for b in branches}
    return [r for key, recs in groups.items() if key.split("@")[0] in wanted for r in recs]


def pool(records: list[Json], rules: Json, prefix: str = "") -> dict[str, Json]:
    scored = [(r["test"], score_run(r, rules)) for r in records if r["test"].startswith(prefix)]
    tests = sorted({t for t, _ in scored})
    out = {}
    for test in tests:
        mine = [s for t, s in scored if t == test]
        sales = sum(s["reason"] == "sale" for s in mine)
        out[test] = {"runs": len(mine), "sales": sales, "kind": classify(sales, len(mine)),
                     "mean_eur": round(sum(s["value"] for s in mine) / len(mine), 1)}
    return out


def _table(pooled: Json) -> str:
    rows = sorted(pooled.items(), key=lambda kv: (KIND_ORDER[kv[1]["kind"]], -kv[1]["mean_eur"]))
    lines = [f"{t:6} {p['kind']:8} {p['sales']}/{p['runs']}  {p['mean_eur']:8.1f} EUR" for t, p in rows]
    counts = {k: sum(p["kind"] == k for p in pooled.values()) for k in KIND_ORDER}
    return "\n".join(lines + ["", " ".join(f"{k}={n}" for k, n in counts.items())])


def main(argv: list[str]) -> int:
    logs = argv[argv.index("--") + 1:] if "--" in argv else []
    args = argv[:argv.index("--")] if "--" in argv else argv
    prefix = args[args.index("--prefix") + 1] if "--prefix" in args else ""
    branches = [a for i, a in enumerate(args) if a != "--prefix" and (i == 0 or args[i - 1] != "--prefix")]
    if not branches:
        sys.stderr.write("usage: pool.py [--prefix P-] BRANCH [BRANCH ...] [-- LOG ...]\n")
        return 2
    rules = load_rules()
    calls = [c for log in (logs or default_logs()) for c in parse_log(Path(log).read_text().splitlines())]
    groups, _ = build_records(calls, rules["scenarios"])
    sys.stdout.write(_table(pool(branch_records(groups, branches), rules, prefix)) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
