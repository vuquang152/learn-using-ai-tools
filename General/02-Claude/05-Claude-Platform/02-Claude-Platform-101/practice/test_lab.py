import unittest

from lab import EVENTS, SIMULATED_RUNS, lookup_policy, replay_events, score_run, select_context


class PlatformLabTests(unittest.TestCase):
    def test_models_have_comparable_full_case_counts(self):
        self.assertEqual(score_run(SIMULATED_RUNS["A"]["labels"]), 2)
        self.assertEqual(score_run(SIMULATED_RUNS["B"]["labels"]), 3)
        with self.assertRaises(ValueError):
            score_run(["billing"])

    def test_lookup_found_and_missing(self):
        self.assertEqual(lookup_policy("P-REFUND")["policy_id"], "P-REFUND")
        self.assertEqual(lookup_policy("P-MISSING"), {"error": "policy_not_found"})

    def test_context_selects_requested_policy_only(self):
        self.assertEqual([entry["policy_id"] for entry in select_context(["P-REFUND"])], ["P-REFUND"])

    def test_event_replay_retains_tool_and_text(self):
        self.assertEqual(replay_events(EVENTS), (
            ["[tool] lookup_policy", "Cần mã giao dịch."], "idle: end_turn"
        ))

    def test_incomplete_stream_and_pending_action(self):
        self.assertEqual(replay_events(EVENTS[:-1])[1], "stream incomplete")
        waiting = {"type": "session.status_idle", "stop_reason": {"type": "requires_action"}}
        self.assertEqual(replay_events([waiting])[1], "idle: requires_action")

