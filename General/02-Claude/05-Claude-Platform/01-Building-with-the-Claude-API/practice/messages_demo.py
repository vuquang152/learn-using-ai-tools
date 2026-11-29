"""Lesson 01: classify a sample ticket and resend its conversation history."""

import argparse
import json
import os

from transport import Message, Reply, ScriptedTransport, Transport, completed_text, text_reply


SYSTEM = (
    "Phân loại ticket hỗ trợ từ nội dung các lượt user. Trả duy nhất một JSON object "
    "với hai trường label và evidence. label là billing, technical hoặc "
    "needs_clarification. evidence là một đoạn trích nguyên văn từ tin nhắn user. "
    "Nếu toàn bộ nội dung chỉ có khoảng trắng, dùng needs_clarification và evidence rỗng."
)
LABELS = {"billing", "technical", "needs_clarification"}
DEMO_TURNS = ["Lỗi khi tải tệp", "Chỉ xảy ra với PDF"]


def parse_classification(text: str) -> dict[str, str]:
    try:
        result = json.loads(text)
    except json.JSONDecodeError as error:
        raise ValueError("Expected a JSON object") from error
    if not isinstance(result, dict) or result.keys() != {"label", "evidence"}:
        raise ValueError("Expected exactly label and evidence")
    if not isinstance(result["label"], str) or result["label"] not in LABELS:
        raise ValueError("Unknown label")
    if not isinstance(result["evidence"], str):
        raise ValueError("evidence must be text")
    return result


def converse(transport: Transport, user_turns: list[str]) -> list[dict[str, str]]:
    history: list[Message] = []
    classifications = []
    for index, text in enumerate(user_turns):
        history.append({"role": "user", "content": text})
        reply = transport.send(history, system=SYSTEM)
        result = parse_classification(completed_text(reply))
        evidence = result["evidence"]
        tickets = user_turns[:index + 1]
        if any(ticket.strip() for ticket in tickets):
            if not evidence.strip() or not any(evidence in ticket for ticket in tickets):
                raise ValueError("Evidence must be a non-empty quote from a user turn")
        elif evidence != "" or result["label"] != "needs_clarification":
            raise ValueError("Empty tickets require needs_clarification and empty evidence")
        classifications.append(result)
        history.append({"role": "assistant", "content": reply.content})
    return classifications


class AnthropicTransport:
    def __init__(self, model: str, *, stream: bool = False):
        from anthropic import Anthropic

        self.client = Anthropic()
        self.model = model
        self.stream = stream

    def send(self, messages, *, system=None, tools=None) -> Reply:
        options = {"model": self.model, "max_tokens": 256, "messages": messages}
        if system is not None:
            options["system"] = system
        if tools is not None:
            options["tools"] = tools
        if self.stream:
            with self.client.messages.stream(**options) as events:
                response = events.get_final_message()
        else:
            response = self.client.messages.create(**options)
        return Reply(
            [block.model_dump(exclude_none=True) for block in response.content],
            response.stop_reason,
        )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true", help="Send two requests to the Claude API")
    parser.add_argument("--stream", action="store_true", help="Collect the live response via streaming")
    args = parser.parse_args()
    if args.stream and not args.live:
        parser.error("--stream requires --live")
    if args.live:
        model = os.environ.get("CLAUDE_MODEL")
        if not model or not os.environ.get("ANTHROPIC_API_KEY"):
            parser.error("--live requires CLAUDE_MODEL and ANTHROPIC_API_KEY")
        try:
            transport = AnthropicTransport(model, stream=args.stream)
        except ModuleNotFoundError as error:
            if error.name != "anthropic":
                raise
            parser.error("--live requires the anthropic package")
    else:
        transport = ScriptedTransport([
            text_reply('{"label":"technical","evidence":"Lỗi khi tải tệp"}'),
            text_reply('{"label":"technical","evidence":"PDF"}'),
        ])
    for index, result in enumerate(converse(transport, DEMO_TURNS), start=1):
        print(f"Turn {index}: {result['label']} | {result['evidence']}")


if __name__ == "__main__":
    main()
