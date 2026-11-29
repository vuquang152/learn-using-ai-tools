"""A small shared response format for the SDK and the offline exercises."""

from copy import deepcopy
from dataclasses import dataclass
from typing import Any, Protocol


Block = dict[str, Any]
Message = dict[str, Any]


@dataclass
class Reply:
    content: list[Block]
    stop_reason: str | None


class Transport(Protocol):
    def send(
        self,
        messages: list[Message],
        *,
        system: str | None = None,
        tools: list[dict] | None = None,
    ) -> Reply: ...


class ScriptedTransport:
    """Replay replies in order and keep snapshots of the requests for assertions."""

    def __init__(self, replies: list[Reply]):
        self.replies = iter(replies)
        self.requests: list[dict] = []

    def send(self, messages, *, system=None, tools=None) -> Reply:
        self.requests.append(deepcopy({
            "messages": messages,
            "system": system,
            "tools": tools,
        }))
        try:
            return deepcopy(next(self.replies))
        except StopIteration as error:
            raise RuntimeError("No scripted reply for this request") from error


def text_reply(text: str) -> Reply:
    return Reply([{"type": "text", "text": text}], "end_turn")


def completed_text(reply: Reply) -> str:
    if reply.stop_reason != "end_turn":
        raise ValueError(f"Incomplete reply: stop_reason={reply.stop_reason}")
    text = "".join(block["text"] for block in reply.content if block["type"] == "text")
    if not text.strip():
        raise ValueError("Reply contains no text")
    return text
