from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, Literal

ActionName = Literal["reply", "wait", "complete", "no_reply", "tool_call"]


@dataclass(slots=True)
class ChatMessage:
    message_id: str
    chat_id: str
    sender_id: str
    role: Literal["user", "assistant", "system", "tool"]
    content: str
    timestamp: datetime = field(default_factory=datetime.now)
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass(slots=True)
class PlanAction:
    action: ActionName
    target_message_id: str | None = None
    reason: str = ""
    action_data: dict[str, Any] = field(default_factory=dict)


@dataclass(slots=True)
class PlanResult:
    reasoning_summary: str
    actions: list[PlanAction]
    raw_output: str | None = None


@dataclass(slots=True)
class ReplyResult:
    success: bool
    text: str
    debug_info: dict[str, Any] = field(default_factory=dict)


@dataclass(slots=True)
class ActionExecutionResult:
    success: bool
    action: PlanAction
    message: str = ""
    side_effect: dict[str, Any] = field(default_factory=dict)
