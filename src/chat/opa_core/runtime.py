from __future__ import annotations

from src.common.logger import get_logger
from src.chat.opa_core.action_registry import ActionRegistry
from src.chat.opa_core.context_store import ContextStore
from src.chat.opa_core.interfaces import Planner
from src.chat.opa_core.models import ActionExecutionResult, ChatMessage, PlanResult

logger = get_logger("opa_runtime")


class OPALoop:
    def __init__(
        self,
        planner: Planner,
        action_registry: ActionRegistry,
        context_store: ContextStore,
    ) -> None:
        self.planner = planner
        self.action_registry = action_registry
        self.context_store = context_store

    async def run_once(self, chat_id: str, style_config: dict | None = None) -> tuple[PlanResult, list[ActionExecutionResult]]:
        messages = self.context_store.get_recent_messages(limit=30)
        runtime_context: dict = {
            "chat_id": chat_id,
            "messages": messages,
            "style_config": style_config or {},
            "should_stop": False,
        }
        plan = await self.planner.plan(
            messages=messages,
            available_actions=self.action_registry.list_actions(),
            context=runtime_context,
        )
        results: list[ActionExecutionResult] = []

        for action in plan.actions:
            if not self.action_registry.has(action.action):
                logger.warning("[OPA] skip unsupported action=%s", action.action)
                continue
            result = await self.action_registry.get(action.action).execute(action, runtime_context)
            results.append(result)
            logger.info("[OPA] action=%s success=%s msg=%s", action.action, result.success, result.message)
            if runtime_context.get("should_stop"):
                break

        return plan, results

    def push_message(self, message: ChatMessage) -> None:
        self.context_store.append_message(message)
