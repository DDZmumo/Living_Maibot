from __future__ import annotations

from src.chat.opa_core.interfaces import ActionExecutor


class ActionRegistry:
    def __init__(self) -> None:
        self._executors: dict[str, ActionExecutor] = {}

    def register(self, action_name: str, executor: ActionExecutor) -> None:
        self._executors[action_name] = executor

    def has(self, action_name: str) -> bool:
        return action_name in self._executors

    def get(self, action_name: str) -> ActionExecutor:
        if action_name not in self._executors:
            raise KeyError(f"executor not found for action={action_name}")
        return self._executors[action_name]

    def list_actions(self) -> list[str]:
        return list(self._executors.keys())
