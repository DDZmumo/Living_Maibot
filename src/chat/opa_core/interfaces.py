from __future__ import annotations

from abc import ABC, abstractmethod

from src.chat.opa_core.models import ActionExecutionResult, ChatMessage, PlanAction, PlanResult, ReplyResult


class Planner(ABC):
    @abstractmethod
    async def plan(
        self,
        messages: list[ChatMessage],
        available_actions: list[str],
        context: dict,
    ) -> PlanResult:
        raise NotImplementedError


class Replyer(ABC):
    @abstractmethod
    async def generate(
        self,
        target_message: ChatMessage,
        context: dict,
        planner_reason: str,
        style_config: dict,
    ) -> ReplyResult:
        raise NotImplementedError


class ActionExecutor(ABC):
    @abstractmethod
    async def execute(self, action: PlanAction, runtime_context: dict) -> ActionExecutionResult:
        raise NotImplementedError
