"""Download a branch's test runs and write the records score.py reads. No LLM.

Usage: python3 extract.py BRANCH_ID out.json [--commit ID] [--last N]

The API key comes from HAPPYROBOT_API_KEY or from ~/.happyrobot_key.
"""

import argparse
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any, Callable

Json = dict[str, Any]
Get = Callable[..., Json]
BASE_URL = "https://platform.eu.happyrobot.ai/api/v2"
KEY_FILE = Path.home() / ".happyrobot_key"
NORTHSTAR = "Order only after an explicit yes, with the quoted price"
PAGE_SIZE = 100
TIMEOUT_SECONDS = 30


class ApiError(RuntimeError):
    """The platform could not be reached or refused the request."""


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    """Never forward the API key to wherever a redirect points."""

    def redirect_request(self, *args: Any) -> None:
        return None


def api_getter(key: str) -> Get:
    opener = urllib.request.build_opener(_NoRedirect)

    def get(path: str, params: Json | None = None) -> Json:
        query = f"?{urllib.parse.urlencode(params)}" if params else ""
        request = urllib.request.Request(
            BASE_URL + path + query, headers={"Authorization": f"Bearer {key}"})
        try:
            with opener.open(request, timeout=TIMEOUT_SECONDS) as response:
                return json.load(response)
        except urllib.error.HTTPError as error:
            raise ApiError(f"HTTP {error.code} on {path}") from error
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as error:
            raise ApiError(f"Request to {path} failed: {error}") from error

    return get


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


def to_record(test: str, run: Json, messages: list[Json]) -> Json:
    grades = [r["grade"] for r in run["audit_remarks"] if r["northstar_name"] == NORTHSTAR]
    orders, quote = extract_calls(messages)
    return {"test": test, "run_id": run["id"], "commit_id": run["commit_id"],
            "northstar": grades[0] if grades else None,
            "orders": orders, "last_quote_fee": quote}


def _all_pages(get: Get, path: str) -> list[Json]:
    items: list[Json] = []
    page = 1
    while True:
        body = get(path, {"page": page, "page_size": PAGE_SIZE, "sort": "asc"})
        items = items + body["data"]
        if not body["pagination"]["has_next_page"]:
            return items
        page += 1


def _messages(get: Get, run_id: str) -> list[Json]:
    sessions = _all_pages(get, f"/runs/{run_id}/sessions")
    return [m for s in sessions for m in _all_pages(get, f"/sessions/{s['id']}/messages")]


def _is_graded(run: Json) -> bool:
    return (run["status"] == "completed" and run["audit_status"] == "completed"
            and bool(run["target_run_id"]))


def collect(get: Get, branch: str, commit: str | None = None,
            last: int | None = None) -> tuple[list[Json], int]:
    """Return one record per graded run, plus how many runs are still pending."""
    records: list[Json] = []
    pending = 0
    root = f"/branches/{branch}/e2e-scenarios"
    for scenario in get(root)["scenarios"]:
        test = scenario["name"].split()[0]
        runs = get(f"{root}/{scenario['persistent_id']}/runs", {"limit": PAGE_SIZE})["runs"]
        mine = [r for r in runs if commit is None or r["commit_id"] == commit]
        graded = sorted(filter(_is_graded, mine), key=lambda r: r["created_at"], reverse=True)
        pending += len(mine) - len(graded)
        records = records + [to_record(test, r, _messages(get, r["target_run_id"]))
                             for r in graded[:last]]
    return records, pending


def _load_key() -> str:
    key = os.environ.get("HAPPYROBOT_API_KEY", "").strip()
    if not key and KEY_FILE.exists():
        key = KEY_FILE.read_text().strip()
    if not key:
        raise ApiError(f"No API key: set HAPPYROBOT_API_KEY or write it to {KEY_FILE}")
    return key


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Extract test runs for score.py")
    parser.add_argument("branch_id")
    parser.add_argument("out", type=Path)
    parser.add_argument("--commit")
    parser.add_argument("--last", type=int, help="newest N graded runs per test")
    args = parser.parse_args(argv)
    try:
        records, pending = collect(api_getter(_load_key()), args.branch_id,
                                   args.commit, args.last)
    except ApiError as error:
        sys.stderr.write(f"{error}\n")
        return 1
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(records, indent=2) + "\n")
    sys.stdout.write(f"{len(records)} runs written to {args.out}, {pending} not graded yet\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
