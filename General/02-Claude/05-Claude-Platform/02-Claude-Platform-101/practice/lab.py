"""Offline exercises for Claude Platform 101; no SDK, key, or network required."""

import argparse
from collections.abc import Iterable


CASES = {
    "T-01": "billing",
    "T-02": "technical",
    "T-03": "needs_clarification",
}
SIMULATED_RUNS = {
    "A": {"labels": ["billing", "technical", "technical"], "latency_ms": 90},
    "B": {"labels": ["billing", "technical", "needs_clarification"], "latency_ms": 160},
}
POLICIES = {
    "P-REFUND": "Yêu cầu hoàn phí cần mã giao dịch.",
    "P-UPLOAD": "Với lỗi tải PDF, cần ghi mã lỗi và dung lượng tệp.",
}
EVENTS = [
    {"type": "agent.tool_use", "name": "lookup_policy"},
    {"type": "agent.message", "content": [{"type": "text", "text": "Cần mã giao dịch."}]},
    {"type": "session.status_idle", "stop_reason": {"type": "end_turn"}},
]


def score_run(labels: list[str]) -> int:
    if len(labels) != len(CASES):
        raise ValueError("Each ticket requires one prediction")
    return sum(actual == expected for actual, expected in zip(labels, CASES.values()))


def lookup_policy(policy_id: str) -> dict:
    if policy_id not in POLICIES:
        return {"error": "policy_not_found"}
    return {"policy_id": policy_id, "text": POLICIES[policy_id]}


def select_context(policy_ids: list[str]) -> list[dict]:
    return [lookup_policy(policy_id) for policy_id in policy_ids]


def replay_events(events: Iterable[dict]) -> tuple[list[str], str]:
    lines = []
    for event in events:
        event_type = event["type"]
        if event_type == "agent.tool_use":
            lines.append(f"[tool] {event['name']}")
        elif event_type == "agent.message":
            lines.extend(block["text"] for block in event["content"] if block["type"] == "text")
        elif event_type == "session.status_idle":
            reason = event.get("stop_reason", {}).get("type")
            return lines, f"idle: {reason or 'unknown'}"
    return lines, "stream incomplete"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("demo", choices=["models", "policy", "context", "events"])
    parser.add_argument("--missing", action="store_true", help="Simulate a missing policy or interrupted stream")
    args = parser.parse_args()
    if args.missing and args.demo not in {"policy", "events"}:
        parser.error("--missing applies to policy or events")
    if args.demo == "models":
        for name, run in SIMULATED_RUNS.items():
            print(f"{name}: {score_run(run['labels'])}/{len(CASES)}, {run['latency_ms']} ms (fixture)")
    elif args.demo == "policy":
        print(lookup_policy("P-MISSING" if args.missing else "P-REFUND"))
    elif args.demo == "context":
        selected = select_context(["P-REFUND"])
        print(f"All policies: {len(POLICIES)}; selected: {len(selected)}")
        print(selected[0]["policy_id"])
    else:
        events = EVENTS[:-1] if args.missing else EVENTS
        lines, status = replay_events(events)
        print(*lines, status, sep="\n")


if __name__ == "__main__":
    main()

