"""Write readable call transcripts from agent logs, for loss diagnosis.

Usage: python3 transcripts.py OUT_DIR TESTS BRANCHES [LOG.jsonl ...]   (default: every subagent log of the project)
  TESTS and BRANCHES are comma separated, e.g. P-003,P-011 coach/v4-facts

One file per branch and test, holding every graded run of that pair.
"""

import json
import sys
from pathlib import Path
from typing import Any

from extract import extract_calls, parse_log, _grade, _newest_runs, _transcripts
from score import load_rules, score_run
from decide import default_logs

Json = dict[str, Any]
SPEAKERS = {"assistant": "PABLO", "user": "CLIENTE"}
ERROR_CHARS = 200


def _tool_line(content: str) -> str | None:
    try:
        body = json.loads(content)
        if "error" in body:
            return f"  <- error {str(body['error'])[:ERROR_CHARS]}"
        for step in body["steps"]:
            if step["node"] == "Compute quote":
                return f"  <- quote {json.dumps(step['output']['rows'][0])}"
    except (json.JSONDecodeError, KeyError, IndexError, TypeError):
        return f"  <- {content[:ERROR_CHARS]}"
    return None


def _lines(message: Json) -> list[str]:
    role, content = message.get("role"), (message.get("content") or "").strip()
    if role == "tool":
        line = _tool_line(content)
        return [line] if line else []
    spoken = [f"{SPEAKERS[role]}: {content}"] if role in SPEAKERS and content else []
    calls = [c.get("function", c) for c in message.get("tool_calls") or []]
    return spoken + [f"  -> {c['name']} {c['arguments']}" for c in calls
                     if not c["name"].startswith("hr_builtin")]


def render(messages: list[Json]) -> str:
    """Dialogue, tool calls, quotes and errors; the catalog dump is left out."""
    return "\n".join(line for message in messages for line in _lines(message))


def _section(test: str, run: Json, messages: list[Json], rules: Json) -> str:
    orders, quote = extract_calls(messages)
    result = score_run({"test": test, "run_id": run["id"], "northstar": _grade(run),
                        "orders": orders, "last_quote_fee": quote}, rules)
    head = f"## run {run['id'][:8]} · {result['reason']} · {result['value']} EUR"
    return f"{head}\n\n{render(messages)}\n"


def main(argv: list[str]) -> int:
    if len(argv) < 3:
        sys.stderr.write("usage: transcripts.py OUT_DIR TESTS BRANCHES [LOG ...]\n")
        return 2
    out_dir, tests, branches = Path(argv[0]), argv[1].split(","), argv[2].split(",")
    logs = argv[3:] or default_logs()
    calls = [c for log in logs for c in parse_log(Path(log).read_text().splitlines())]
    runs = _newest_runs(calls)
    found, rules = _transcripts(calls), load_rules()
    out_dir.mkdir(parents=True, exist_ok=True)
    for branch in branches:
        for test in tests:
            mine = [r for r in runs.values() if r["branch_name"] == branch
                    and rules["scenarios"].get(r["scenario_persistent_id"]) == test
                    and r["audit_status"] == "completed"]
            shown = [_section(test, r, found[r["target_run_id"]], rules)
                     for r in mine if r["target_run_id"] in found]
            if mine:
                name = f"{test}_{branch.replace('/', '-')}.md"
                (out_dir / name).write_text(
                    f"# {test} · {branch} · {len(shown)}/{len(mine)} runs\n\n" + "\n".join(shown))
                sys.stdout.write(f"{name}: {len(shown)}/{len(mine)}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
