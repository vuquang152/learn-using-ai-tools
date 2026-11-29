"""Lesson 04: replay Claude tool calls against a local, read-only ticket store."""

import argparse
import json

from transport import Block, Reply, ScriptedTransport, Transport, completed_text, text_reply


TICKETS = {
    "T-01": {"status": "open", "subject": "Yêu cầu hoàn phí"},
    "T-02": {"status": "resolved", "subject": "Lỗi tải PDF"},
}
TOOLS = [{
    "name": "get_ticket",
    "description": "Look up the status and subject of a sample ticket by ID.",
    "input_schema": {
        "type": "object",
        "properties": {"ticket_id": {"type": "string"}},
        "required": ["ticket_id"],
        "additionalProperties": False,
    },
}]


def execute_tool(call: Block) -> Block:
    arguments = call["input"]
    if call["name"] != "get_ticket":
        result = {"error": "unknown_tool"}
    elif not isinstance(arguments, dict) or arguments.keys() != {"ticket_id"}:
        result = {"error": "invalid_arguments"}
    elif not isinstance(arguments["ticket_id"], str) or not arguments["ticket_id"].strip():
        result = {"error": "invalid_arguments"}
    else:
        ticket_id = arguments["ticket_id"]
        if ticket_id in TICKETS:
            result = {"ticket_id": ticket_id, **TICKETS[ticket_id]}
        else:
            result = {"error": "ticket_not_found", "ticket_id": ticket_id}
    return {
        "type": "tool_result",
        "tool_use_id": call["id"],
        "content": json.dumps(result, ensure_ascii=False),
        "is_error": "error" in result,
    }


def run_lookup(
    transport: Transport, question: str, *, max_rounds: int = 3
) -> tuple[str, list[Block]]:
    if max_rounds < 0:
        raise ValueError("max_rounds cannot be negative")
    history = [{"role": "user", "content": question}]
    trace = []
    for round_number in range(max_rounds + 1):
        reply = transport.send(history, tools=TOOLS)
        if reply.stop_reason != "tool_use":
            return completed_text(reply), trace
        if round_number == max_rounds:
            raise ValueError(f"Tool round limit reached: {max_rounds}")
        calls = [block for block in reply.content if block["type"] == "tool_use"]
        if not calls:
            raise ValueError("stop_reason=tool_use without a tool call")
        results = [execute_tool(call) for call in calls]
        history.append({"role": "assistant", "content": reply.content})
        history.append({"role": "user", "content": results})
        trace.extend(results)
    raise AssertionError("Lookup loop must finish or raise")


def tool_request(ticket_id: str) -> Reply:
    return Reply([
        {"type": "text", "text": "Tôi sẽ tra ticket."},
        {"type": "tool_use", "id": "toolu_demo_01", "name": "get_ticket", "input": {"ticket_id": ticket_id}},
    ], "tool_use")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", nargs="?", choices=["found", "missing"], default="found")
    args = parser.parse_args()
    if args.case == "found":
        ticket_id, final = "T-01", "Ticket T-01 đang mở."
    else:
        ticket_id, final = "T-99", "Không tìm thấy ticket T-99."
    transport = ScriptedTransport([tool_request(ticket_id), text_reply(final)])
    answer, trace = run_lookup(transport, f"Trạng thái ticket {ticket_id} là gì?")
    for result in trace:
        status = "error" if result["is_error"] else "ok"
        print(f"{result['tool_use_id']} {status} {result['content']}")
    print(f"Assistant: {answer}")


if __name__ == "__main__":
    main()
