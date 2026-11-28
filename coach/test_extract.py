import json
import tempfile
import unittest
from pathlib import Path

from extract import NORTHSTAR, build_records, extract_calls, missing_transcripts, parse_log

RUNS_TOOL = "mcp__happyrobot__get_adversarial_test_runs"
VIEW_TOOL = "mcp__happyrobot__view_run"
SCENARIOS = {"s1": "P-001"}


def call(name, args):
    return {"role": "assistant", "content": "",
            "tool_calls": [{"name": name, "function": {"name": name, "arguments": json.dumps(args)}}]}


def quote(fee):
    body = {"steps": [{"node": "Compute quote", "output": {"rows": [{"final_monthly_fee": fee}]}}]}
    return {"role": "tool", "content": json.dumps(body), "tool_calls": None}


ORDER = {"plan_id": "FIB_300", "extra_ids": "", "discount_pct": "0",
         "setup_waived": "false", "final_monthly_fee": "29.00"}


def platform_run(run_id="r1", grade="passed", status="completed", audit="completed",
                 branch="development-branch", commit="abcdef12-0000"):
    return {"id": run_id, "target_run_id": f"t-{run_id}", "status": status, "audit_status": audit,
            "branch_name": branch, "commit_id": commit, "scenario_persistent_id": "s1",
            "audit_remarks": [{"northstar_name": NORTHSTAR, "grade": grade}]}


def runs_call(*runs):
    return (RUNS_TOOL, {}, {"runs": {"runs": list(runs)}})


def view_call(run_id, messages, truncated=False):
    body = {"transcript": {"truncated": truncated, "messages": messages}}
    return (VIEW_TOOL, {"run_id": f"t-{run_id}"}, body)


class ExtractCallsTest(unittest.TestCase):
    def test_order_arguments_and_last_quote_before_it(self):
        messages = [call("price_quote", {}), quote(31.0), call("price_quote", {}), quote(29.0),
                    call("create_order", ORDER), call("price_quote", {}), quote(10.0)]
        self.assertEqual(extract_calls(messages), ([ORDER], 29.0))

    def test_without_order_keeps_latest_quote(self):
        self.assertEqual(extract_calls([quote(31.0), quote(29.0)]), ([], 29.0))

    def test_ignores_tool_output_that_is_not_json(self):
        noise = {"role": "tool", "content": "boom", "tool_calls": None}
        self.assertEqual(extract_calls([noise]), ([], None))


class ParseLogTest(unittest.TestCase):
    def test_pairs_calls_with_results_and_skips_failed_ones(self):
        lines = [
            {"message": {"content": [
                {"type": "tool_use", "id": "a", "name": VIEW_TOOL, "input": {"run_id": "t-r1"}},
                {"type": "tool_use", "id": "b", "name": RUNS_TOOL, "input": {}}]}},
            {"message": {"content": [
                {"type": "tool_result", "tool_use_id": "b", "content": "Error: too large"},
                {"type": "tool_result", "tool_use_id": "a",
                 "content": [{"type": "text", "text": '{"ok": 1}'}]}]}},
            {"message": {"content": "plain text"}},
        ]
        calls = parse_log([json.dumps(line) for line in lines])
        self.assertEqual(calls, [(VIEW_TOOL, {"run_id": "t-r1"}, {"ok": 1})])


def oversized_log(path, persisted=False):
    notice = (f"Error: result (70,609 characters) exceeds maximum allowed tokens. Output has been saved to {path}.\n"
              "Format: Plain text")
    if persisted:
        notice = f"<persisted-output>\nOutput too large (65.2KB). Full output saved to: {path}\n\nPreview: {{"
    return [json.dumps({"message": {"content": [block]}}) for block in (
        {"type": "tool_use", "id": "a", "name": RUNS_TOOL, "input": {}},
        {"type": "tool_result", "tool_use_id": "a", "content": notice})]


class OversizedResultTest(unittest.TestCase):
    def saved(self, folder_name, file_name="mcp-happyrobot-runs-1.txt"):
        root = tempfile.TemporaryDirectory()
        self.addCleanup(root.cleanup)
        folder = Path(root.name) / folder_name
        folder.mkdir()
        path = folder / file_name
        path.write_text('{"ok": 1}')
        return path

    def test_reads_the_file_a_large_response_was_saved_to(self):
        calls = parse_log(oversized_log(self.saved("tool-results")))
        self.assertEqual(calls, [(RUNS_TOOL, {}, {"ok": 1})])

    def test_reads_the_file_named_by_a_persisted_output_notice(self):
        for name in ("mcp-runs-1.txt", "toolu_01.json"):
            calls = parse_log(oversized_log(self.saved("tool-results", name), persisted=True))
            self.assertEqual(calls, [(RUNS_TOOL, {}, {"ok": 1})])

    def test_reads_a_saved_list_of_content_blocks(self):
        path = self.saved("tool-results", "toolu_02.json")
        path.write_text(json.dumps([{"type": "text", "text": '{"ok": 2}'}]))
        self.assertEqual(parse_log(oversized_log(path, persisted=True)), [(RUNS_TOOL, {}, {"ok": 2})])

    def test_ignores_paths_outside_tool_results(self):
        self.assertEqual(parse_log(oversized_log(self.saved("elsewhere"))), [])


class BuildRecordsTest(unittest.TestCase):
    def test_groups_records_by_branch_and_commit(self):
        calls = [runs_call(platform_run("r1"),
                           platform_run("r2", branch="coach/e1", commit="12345678-9")),
                 view_call("r1", [quote(29.0), call("create_order", ORDER)]),
                 view_call("r2", [quote(29.0)])]
        groups, problems = build_records(calls, SCENARIOS)
        self.assertEqual(sorted(groups), ["coach-e1@12345678", "development-branch@abcdef12"])
        self.assertEqual(groups["development-branch@abcdef12"], [
            {"test": "P-001", "run_id": "r1", "northstar": "passed",
             "orders": [ORDER], "last_quote_fee": 29.0}])
        self.assertEqual(problems, [])

    def test_not_applicable_needs_no_transcript(self):
        groups, problems = build_records(
            [runs_call(platform_run(grade="not_applicable"))], SCENARIOS)
        self.assertEqual(groups["development-branch@abcdef12"][0]["orders"], [])
        self.assertEqual(problems, [])

    def test_reports_ungraded_missing_and_truncated_runs(self):
        calls = [runs_call(platform_run("r1", status="running", audit=None), platform_run("r2"),
                           platform_run("r3", audit=None), platform_run("r4")),
                 view_call("r4", [], truncated=True)]
        groups, problems = build_records(calls, SCENARIOS)
        self.assertEqual(groups, {})
        self.assertEqual(sorted(problems), [
            "r1 P-001: not graded", "r2 P-001: no transcript",
            "r3 P-001: not graded", "r4 P-001: no transcript"])

    def test_graded_run_counts_even_if_status_lags(self):
        calls = [runs_call(platform_run(grade="not_applicable", status="running"))]
        groups, problems = build_records(calls, SCENARIOS)
        self.assertEqual((len(groups["development-branch@abcdef12"]), problems), (1, []))

    def test_newest_state_of_a_run_wins_whatever_the_log_order(self):
        old = {**platform_run(grade="not_applicable", audit=None), "updated_at": "2026-11-28T10:00:00Z"}
        new = {**platform_run(grade="not_applicable"), "updated_at": "2026-11-28T10:05:00Z"}
        for order in ([old, new], [new, old]):
            groups, problems = build_records([runs_call(r) for r in order], SCENARIOS)
            self.assertEqual((len(groups["development-branch@abcdef12"]), problems), (1, []))

    def test_lists_graded_runs_that_still_need_a_transcript(self):
        calls = [runs_call(platform_run("r1"), platform_run("r2"), platform_run("r3", grade="not_applicable"),
                           platform_run("r4", branch="other")),
                 view_call("r1", [quote(29.0)])]
        self.assertEqual(missing_transcripts(calls, {"development-branch"}), ["t-r2"])

    def test_repeated_listings_count_each_run_once(self):
        listing = runs_call(platform_run(grade="not_applicable"))
        groups, _ = build_records([listing, listing], SCENARIOS)
        self.assertEqual(len(groups["development-branch@abcdef12"]), 1)


if __name__ == "__main__":
    unittest.main()
