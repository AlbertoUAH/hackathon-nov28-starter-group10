"""Score a candidate variant against a base variant and print the verdict.

Usage: python3 decide.py BASE NEW [LOG.jsonl ...]
       python3 decide.py --missing VARIANT   -> target_run_ids still needing view_run
  BASE and NEW are variant names from config.json ("v7", "v10").
  Without logs it reads every subagent log of this project, in any session.

Verdict: the public buyers decide (constitution rule); the own buyers can only
hold a merge back, never force one. No model is involved.
"""

import glob
import json
import os
import sys
from pathlib import Path
from typing import Any

from extract import build_records, missing_transcripts, parse_log
from score import compare, load_rules, summarize

Json = dict[str, Any]
CONFIG = json.loads(Path(__file__).with_name("config.json").read_text())
PROJECT_GLOB = "*hackathon-nov28*"


def default_logs() -> list[str]:
    roots = [os.environ.get("CLAUDE_CONFIG_DIR", "")] + glob.glob(str(Path.home() / ".claude*"))
    return sorted({log for root in roots if root
                   for log in glob.glob(f"{root}/projects/{PROJECT_GLOB}/*/subagents/agent-*.jsonl")})


def latest_group(groups: dict[str, list[Json]], branch: str) -> list[Json]:
    """Runs of the newest commit of a branch (commit ids are time ordered)."""
    keys = [k for k in groups if k.split("@")[0] == branch.replace("/", "-")]
    return groups[max(keys)] if keys else []


def combine(public: Json, own: Json | None, rules: Json) -> str:
    if public["decision"] != "merge" or own is None:
        return public["decision"]
    return "merge" if own["new_total"] >= own["base_total"] else "ask_human"


def _verdict(base: list[Json], new: list[Json], tests: list[str], rules: Json) -> Json | None:
    if not base or not new:
        return None
    return compare(base, new, rules, tests)


def _changes(base: list[Json], new: list[Json], rules: Json) -> list[str]:
    b, n = summarize(base, rules)["tests"], summarize(new, rules)["tests"]
    rate = lambda x: f"{round(x['sale_rate'] * x['runs'])}/{x['runs']}"
    moves = sorted(((n[t]["mean"] - b[t]["mean"], t) for t in n if t in b), reverse=True)
    return [f"{t} {rate(b[t])} -> {rate(n[t])}" for gain, t in moves if abs(gain) >= 100]


def main(argv: list[str]) -> int:
    if len(argv) == 2 and argv[0] == "--missing" and argv[1] in CONFIG["variants"]:
        calls = [c for log in default_logs() for c in parse_log(Path(log).read_text().splitlines())]
        branches = set(CONFIG["variants"][argv[1]].values())
        sys.stdout.write("".join(f"{t}\n" for t in missing_transcripts(calls, branches)))
        return 0
    if len(argv) < 2 or argv[0] not in CONFIG["variants"] or argv[1] not in CONFIG["variants"]:
        sys.stderr.write(f"usage: decide.py BASE NEW [LOG ...]; variants: {list(CONFIG['variants'])}\n")
        return 2
    rules = load_rules()
    logs = argv[2:] or default_logs()
    calls = [c for log in logs for c in parse_log(Path(log).read_text().splitlines())]
    groups, problems = build_records(calls, rules["scenarios"])
    pick = lambda name, kind: latest_group(groups, CONFIG["variants"][name][kind])
    public = [t for t in rules["buyers"] if t.startswith(rules["public_prefix"])]
    own = [t for t in rules["buyers"] if t not in public]
    pub = _verdict(pick(argv[0], "public"), pick(argv[1], "public"), public, rules)
    if pub is None:
        sys.stderr.write("No graded runs for one of the variants on the public buyers\n")
        return 1
    own_v = _verdict(pick(argv[0], "own"), pick(argv[1], "own"), own, rules)
    result = {"decision": combine(pub, own_v, rules), "public": pub, "own": own_v,
              "public_moves": _changes(pick(argv[0], "public"), pick(argv[1], "public"), rules),
              "own_moves": _changes(pick(argv[0], "own"), pick(argv[1], "own"), rules),
              "runs_left_out": len(problems), "logs_read": len(logs)}
    sys.stdout.write(json.dumps(result, indent=2) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
