import json
import unittest

from transcripts import render


def call(name, args):
    return {"role": "assistant", "content": "",
            "tool_calls": [{"function": {"name": name, "arguments": json.dumps(args)}}]}


class RenderTest(unittest.TestCase):
    def test_keeps_dialogue_calls_and_quotes_but_drops_the_catalog(self):
        quote = {"steps": [{"node": "Compute quote", "output": {"rows": [{"final_monthly_fee": 29}]}}]}
        catalog = {"steps": [{"node": "Read catalog", "output": {"rows": ["huge"]}}]}
        messages = [
            {"role": "assistant", "content": "Hi, this is Pablo."},
            {"role": "user", "content": "How much?"},
            call("get_catalog", {}),
            {"role": "tool", "content": json.dumps(catalog)},
            call("price_quote", {"plan_id": "FIB_300"}),
            {"role": "tool", "content": json.dumps(quote)},
            {"role": "event", "content": "session_closed"},
        ]
        self.assertEqual(render(messages), "\n".join([
            "PABLO: Hi, this is Pablo.",
            "CLIENTE: How much?",
            "  -> get_catalog {}",
            '  -> price_quote {"plan_id": "FIB_300"}',
            '  <- quote {"final_monthly_fee": 29}',
        ]))

    def test_shows_tool_errors(self):
        failed = {"role": "tool", "content": json.dumps({"error": "write failed"})}
        self.assertEqual(render([failed]), "  <- error write failed")


if __name__ == "__main__":
    unittest.main()
