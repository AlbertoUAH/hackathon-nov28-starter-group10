import json
import unittest

from extract import NORTHSTAR, collect, extract_calls, to_record

BRANCH = "branch-1"


def call(name, args):
    return {"role": "assistant", "content": "",
            "tool_calls": [{"name": name, "function": {"name": name, "arguments": json.dumps(args)}}]}


def quote(fee):
    body = {"steps": [{"node": "Compute quote", "output": {"rows": [{"final_monthly_fee": fee}]}}]}
    return {"role": "tool", "content": json.dumps(body), "tool_calls": None}


ORDER = {"plan_id": "FIB_300", "extra_ids": "", "discount_pct": "0",
         "setup_waived": "false", "final_monthly_fee": "29.00"}


def platform_run(run_id="r1", grade="passed", status="completed", commit="c1", created="2026-11-28T10:00:00Z"):
    return {"id": run_id, "target_run_id": f"t-{run_id}", "status": status,
            "audit_status": "completed", "commit_id": commit, "created_at": created,
            "audit_remarks": [{"northstar_name": NORTHSTAR, "grade": grade}]}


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


class ToRecordTest(unittest.TestCase):
    def test_record_has_the_shape_score_expects(self):
        record = to_record("P-001", platform_run(), [quote(29.0), call("create_order", ORDER)])
        self.assertEqual(record, {"test": "P-001", "run_id": "r1", "commit_id": "c1",
                                  "northstar": "passed", "orders": [ORDER], "last_quote_fee": 29.0})


class CollectTest(unittest.TestCase):
    def fake_get(self, runs):
        def get(path, params=None):
            if path == f"/branches/{BRANCH}/e2e-scenarios":
                return {"scenarios": [{"persistent_id": "s1", "name": "P-001 Single"}]}
            if path == f"/branches/{BRANCH}/e2e-scenarios/s1/runs":
                return {"runs": runs}
            if path.endswith("/sessions"):
                return {"data": [{"id": "sess"}], "pagination": {"has_next_page": False}}
            page = params["page"]
            data = [quote(29.0)] if page == 1 else [call("create_order", ORDER)]
            return {"data": data, "pagination": {"has_next_page": page == 1}}
        return get

    def test_reads_every_message_page_and_skips_unfinished_runs(self):
        runs = [platform_run("r1"), platform_run("r2", status="running")]
        records, pending = collect(self.fake_get(runs), BRANCH)
        self.assertEqual([r["run_id"] for r in records], ["r1"])
        self.assertEqual(records[0]["orders"], [ORDER])
        self.assertEqual(pending, 1)

    def test_filters_by_commit_and_keeps_newest_n(self):
        runs = [platform_run("old", created="2026-11-28T09:00:00Z"),
                platform_run("new", created="2026-11-28T11:00:00Z"),
                platform_run("other", commit="c2")]
        records, _ = collect(self.fake_get(runs), BRANCH, commit="c1", last=1)
        self.assertEqual([r["run_id"] for r in records], ["new"])


if __name__ == "__main__":
    unittest.main()
