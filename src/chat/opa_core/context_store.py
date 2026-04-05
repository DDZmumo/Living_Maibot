from __future__ import annotations

from collections import deque

from src.chat.opa_core.models import ChatMessage


class ContextStore:
    def __init__(self, max_messages: int = 50) -> None:
        self._messages: deque[ChatMessage] = deque(maxlen=max_messages)

    def append_message(self, message: ChatMessage) -> None:
        self._messages.append(message)

    def get_recent_messages(self, limit: int = 20) -> list[ChatMessage]:
        if limit <= 0:
            return []
        return list(self._messages)[-limit:]

    def get_by_id(self, message_id: str) -> ChatMessage | None:
        return next((m for m in self._messages if m.message_id == message_id), None)
