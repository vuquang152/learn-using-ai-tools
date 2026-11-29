import json
import tempfile
import unittest
from pathlib import Path

from eval_demo import DATA, evaluate, load_jsonl
from messages_demo import DEMO_TURNS, converse, parse_classification
from tools_demo import TOOLS, execute_tool, run_lookup, tool_request
from transport import Reply, ScriptedTransport, text_reply


class MessagesTests(unittest.TestCase):
    def test_resends_assistant_and_user_turns_in_order(self):
        first = text_reply('{"label":"technical","evidence":"Lỗi khi tải tệp"}')
        second = text_reply('{"label":"technical","evidence":"PDF"}')
        transport = ScriptedTransport([first, second])
        self.assertEqual(converse(transport, DEMO_TURNS), [
            {"label": "technical", "evidence": "Lỗi khi tải tệp"},
            {"label": "technical", "evidence": "PDF"},
        ])
        self.assertEqual(transport.requests[0]["messages"], [
            {"role": "user", "content": DEMO_TURNS[0]},
        ])
        self.assertEqual(transport.requests[1]["messages"], [
            {"role": "user", "content": DEMO_TURNS[0]},
            {"role": "assistant", "content": first.content},
            {"role": "user", "content": DEMO_TURNS[1]},
        ])
        self.assertEqual(transport.requests[0]["system"], transport.requests[1]["system"])

    def test_accepts_empty_ticket_needing_clarification(self):
        transport = ScriptedTransport([text_reply('{"label":"needs_clarification","evidence":""}')])
        self.assertEqual(converse(transport, [" \t"])[0]["label"], "needs_clarification")

    def test_rejects_invalid_output_schema(self):
        for response in ('{"label":', '[]', '{"label":[],"evidence":""}',
                         '{"label":"unknown","evidence":""}',
                         '{"label":"billing","evidence":16}'):
            with self.subTest(response=response), self.assertRaises(ValueError):
                parse_classification(response)

    def test_rejects_truncated_response(self):
        transport = ScriptedTransport([Reply([{"type": "text", "text": '{"label":'}], "max_tokens")])
        with self.assertRaisesRegex(ValueError, "max_tokens"):
            converse(transport, ["Muốn hoàn phí"])

    def test_rejects_missing_or_unfounded_evidence(self):
        for evidence in ("", "tính phí sai"):
            response = json.dumps({"label": "billing", "evidence": evidence})
            with self.subTest(evidence=evidence), self.assertRaisesRegex(ValueError, "vidence"):
                converse(ScriptedTransport([text_reply(response)]), ["Muốn hoàn phí"])


class EvalTests(unittest.TestCase):
    def setUp(self):
        self.cases = load_jsonl(DATA / "eval_cases.jsonl")
        self.predictions = load_jsonl(DATA / "mock_predictions.jsonl")

    def test_baseline_distinguishes_three_failure_types(self):
        self.assertEqual(evaluate(self.cases, self.predictions), {
            "E01": "pass", "E02": "pass", "E03": "pass", "E04": "pass",
            "E05": "schema", "E06": "label", "E07": "evidence",
        })

    def test_corrected_predictions_pass(self):
        fixes = {
            "E05": ("billing", "tính phí hai lần"),
            "E06": ("technical", "Tải tài liệu bị lỗi"),
            "E07": ("billing", "hoàn tiền"),
        }
        for case_id, (label, evidence) in fixes.items():
            self.predictions[case_id]["response"] = json.dumps({"label": label, "evidence": evidence})
        self.assertEqual(set(evaluate(self.cases, self.predictions).values()), {"pass"})

    def test_missing_prediction_is_not_silently_dropped(self):
        self.predictions.pop("E03")
        with self.assertRaisesRegex(ValueError, "missing=.*E03"):
            evaluate(self.cases, self.predictions)

    def test_duplicate_ids_are_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "duplicate.jsonl"
            path.write_text('{"id":"E01"}\n{"id":"E01"}\n', encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Duplicate case ID"):
                load_jsonl(path)


class ToolTests(unittest.TestCase):
    def test_preserves_full_assistant_turn_and_correlates_multiple_calls(self):
        expected_turn = tool_request("T-01")
        second_call = tool_request("T-02").content[1]
        second_call["id"] = "toolu_demo_02"
        expected_turn.content.append(second_call)
        transport = ScriptedTransport([expected_turn, text_reply("Tra xong.")])
        answer, trace = run_lookup(transport, "Tra T-01 và T-02")
        self.assertEqual(answer, "Tra xong.")
        self.assertEqual([result["tool_use_id"] for result in trace], ["toolu_demo_01", "toolu_demo_02"])
        self.assertEqual([json.loads(result["content"])["status"] for result in trace], ["open", "resolved"])
        first, second = transport.requests
        self.assertEqual(first["tools"], TOOLS)
        self.assertEqual(second["tools"], TOOLS)
        self.assertEqual(second["messages"], first["messages"] + [
            {"role": "assistant", "content": expected_turn.content},
            {"role": "user", "content": trace},
        ])

    def test_missing_ticket_returns_an_error_to_the_model(self):
        transport = ScriptedTransport([tool_request("T-99"), text_reply("Không tìm thấy.")])
        _, trace = run_lookup(transport, "Tra T-99")
        self.assertTrue(trace[0]["is_error"])
        self.assertEqual(json.loads(trace[0]["content"])["error"], "ticket_not_found")
        self.assertEqual(transport.requests[1]["messages"][-1]["content"], trace)

    def test_unknown_tool_and_wrong_arguments_are_rejected(self):
        for name, arguments, error in (
            ("delete_ticket", {"ticket_id": "T-01"}, "unknown_tool"),
            ("get_ticket", {"ticket_id": 1}, "invalid_arguments"),
            ("get_ticket", {"ticket_id": "T-01", "write": True}, "invalid_arguments"),
            ("get_ticket", {}, "invalid_arguments"),
        ):
            with self.subTest(name=name, arguments=arguments):
                result = execute_tool({"name": name, "input": arguments, "id": "toolu_bad"})
                self.assertTrue(result["is_error"])
                self.assertEqual(result["tool_use_id"], "toolu_bad")
                self.assertEqual(json.loads(result["content"])["error"], error)

    def test_repeated_tool_calls_hit_round_limit(self):
        transport = ScriptedTransport([tool_request("T-01"), tool_request("T-01")])
        with self.assertRaisesRegex(ValueError, "round limit"):
            run_lookup(transport, "Tra T-01", max_rounds=1)
        self.assertEqual(len(transport.requests), 2)

    def test_tool_stop_without_call_is_rejected(self):
        transport = ScriptedTransport([Reply([], "tool_use")])
        with self.assertRaisesRegex(ValueError, "without a tool call"):
            run_lookup(transport, "Tra T-01")
