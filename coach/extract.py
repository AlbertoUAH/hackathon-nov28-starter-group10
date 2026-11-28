"""Turn the raw MCP responses in agent logs into the records score.py reads.

Usage: python3 extract.py OUT_DIR LOG.jsonl [LOG.jsonl ...]

The agent only calls the tools; no model transcribes any value. One file is
written per branch and commit, so different agent versions are never mixed.
"""

import json
import re
import sys
from pathlib import Path
from typing import Any, Iterable

from score import load_rules

Json = dict[str, Any]
Call = tuple[str, Json, Json]
NORTHSTAR = "Order only after an explicit yes, with the quoted price"
RUNS_TOOL = "mcp__happyrobot__get_adversarial_test_runs"
VIEW_TOOL = "mcp__happyrobot__view_run"
NO_ORDER_GRADE = "not_applicable"
# A response over the size limit is replaced by a notice naming the file that holds it.
SAVED_NOTICE = re.compile(
    r"(?:Output has been saved to|Full output saved to:) (/\S+/tool-results/[\w.-]+\.(?:txt|json))")


def _quoted_fee(content: str) -> float | None:
    try:
        steps = json.loads(content)["steps"]
        for step in steps:
            if step["node"] == "Compute quote":
                return float(step["output"]["rows"][0]["final_monthly_fee"])
    except (json.JSONDecodeError, KeyError, IndexError, TypeError, ValueError):
        return None
    return None


def _order_args(message: Json) -> list[Json]:
    calls = [c.get("function", c) for c in message.get("tool_calls") or []]
    return [json.loads(c["arguments"]) for c in calls if c.get("name") == "create_order"]


def extract_calls(messages: list[Json]) -> tuple[list[Json], float | None]:
    """Return every create_order and the last quote seen before the first one."""
    orders: list[Json] = []
    quote: float | None = None
    for message in messages:
        if message.get("role") == "tool" and not orders:
            fee = _quoted_fee(message.get("content") or "")
            quote = quote if fee is None else fee
        orders = orders + _order_args(message)
    return orders, quote


def _block_text(content: Any) -> Any:
    if isinstance(content, list):
        return "".join(block.get("text", "") for block in content)
    return content


def _result_json(content: Any) -> Json | None:
    text = _block_text(content)
    saved = SAVED_NOTICE.search(text) if isinstance(text, str) else None
    try:
        if saved:
            path = Path(saved.group(1))
            text = path.read_text()
            if path.suffix == ".json" and text.lstrip().startswith("["):
                text = _block_text(json.loads(text))
        data = json.loads(text)
    except (json.JSONDecodeError, TypeError, OSError):
        return None
    return data if isinstance(data, dict) else None


def parse_log(lines: Iterable[str]) -> list[Call]:
    """Return (tool, input, response) for every call that answered with JSON."""
    uses: dict[str, tuple[str, Json]] = {}
    answers: dict[str, Json] = {}
    for line in lines:
        content = (json.loads(line).get("message") or {}).get("content")
        for block in content if isinstance(content, list) else []:
            if block.get("type") == "tool_use":
                uses[block["id"]] = (block["name"], block["input"])
            elif block.get("type") == "tool_result":
                data = _result_json(block.get("content"))
                if data is not None:
                    answers[block["tool_use_id"]] = data
    return [(*use, answers[key]) for key, use in uses.items() if key in answers]


def _transcripts(calls: list[Call]) -> dict[str, list[Json]]:
    found = {}
    for name, args, data in calls:
        transcript = data.get("transcript")
        if name == VIEW_TOOL and transcript and not transcript.get("truncated"):
            found[args["run_id"]] = transcript["messages"]
    return found


def _grade(run: Json) -> str | None:
    grades = [r["grade"] for r in run["audit_remarks"] if r["northstar_name"] == NORTHSTAR]
    return grades[0] if grades else None


def _newest_runs(calls: list[Call]) -> dict[str, Json]:
    """One state per run: the most recently updated one, whatever order the logs come in."""
    newest: dict[str, Json] = {}
    for name, _, data in calls:
        for run in data.get("runs", {}).get("runs", []) if name == RUNS_TOOL else []:
            seen = newest.get(run["id"])
            if seen is None or run.get("updated_at", "") >= seen.get("updated_at", ""):
                newest = {**newest, run["id"]: run}
    return newest


def missing_transcripts(calls: list[Call], branches: set[str]) -> list[str]:
    """target_run_ids of graded runs with an order verdict but no transcript yet."""
    found = _transcripts(calls)
    return sorted(r["target_run_id"] for r in _newest_runs(calls).values()
                  if r["branch_name"] in branches and r["audit_status"] == "completed"
                  and _grade(r) in ("passed", "failed") and r["target_run_id"] not in found)


def build_records(calls: list[Call],
                  scenarios: dict[str, str]) -> tuple[dict[str, list[Json]], list[str]]:
    """Group scored-ready records by branch@commit and list the runs left out."""
    runs = _newest_runs(calls)
    transcripts = _transcripts(calls)
    groups: dict[str, list[Json]] = {}
    problems: list[str] = []
    for run_id, run in runs.items():
        test = scenarios.get(run["scenario_persistent_id"], "unknown")
        # The grade is written after the conversation ends; "status" can lag behind it.
        if run["audit_status"] != "completed":
            problems = problems + [f"{run_id} {test}: not graded"]
            continue
        grade = _grade(run)
        messages = [] if grade == NO_ORDER_GRADE else transcripts.get(run["target_run_id"])
        if messages is None:
            problems = problems + [f"{run_id} {test}: no transcript"]
            continue
        orders, quote = extract_calls(messages)
        branch = (run["branch_name"] or "unknown").replace("/", "-")
        key = f"{branch}@{run['commit_id'][:8]}"
        record = {"test": test, "run_id": run_id, "northstar": grade,
                  "orders": orders, "last_quote_fee": quote}
        groups = {**groups, key: groups.get(key, []) + [record]}
    return groups, problems


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        sys.stderr.write("usage: extract.py OUT_DIR LOG.jsonl [LOG.jsonl ...]\n")
        return 2
    out_dir, logs = Path(argv[0]), argv[1:]
    try:
        calls = [c for log in logs for c in parse_log(Path(log).read_text().splitlines())]
    except (OSError, json.JSONDecodeError) as error:
        sys.stderr.write(f"Cannot read logs: {error}\n")
        return 1
    groups, problems = build_records(calls, load_rules()["scenarios"])
    out_dir.mkdir(parents=True, exist_ok=True)
    for key, records in sorted(groups.items()):
        (out_dir / f"{key}.json").write_text(json.dumps(records, indent=2) + "\n")
        sys.stdout.write(f"{key}: {len(records)} runs\n")
    sys.stdout.write("".join(f"left out: {p}\n" for p in problems))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
