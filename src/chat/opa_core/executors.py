from __future__ import annotations

import asyncio

from src.chat.opa_core.interfaces import ActionExecutor, Replyer
from src.chat.opa_core.models import ActionExecutionResult, ChatMessage, PlanAction


class ReplyExecutor(ActionExecutor):
    def __init__(self, replyer: Replyer) -> None:
        self.replyer = replyer

    async def execute(self, action: PlanAction, runtime_context: dict) -> ActionExecutionResult:
        messages: list[ChatMessage] = runtime_context["messages"]
        target = next((m for m in messages if m.message_id == action.target_message_id), None)
        if target is None:
            return ActionExecutionResult(
                success=False,
                action=action,
                message=f"target message not found: {action.target_message_id}",
            )

        reply_result = await self.replyer.generate(
            target_message=target,
            context=runtime_context,
            planner_reason=action.reason,
            style_config=runtime_context.get("style_config", {}),
        )
        if not reply_result.success:
            return ActionExecutionResult(success=False, action=action, message="reply generation failed")

        return ActionExecutionResult(
            success=True,
            action=action,
            message=reply_result.text,
            side_effect={"reply_text": reply_result.text},
        )


class WaitExecutor(ActionExecutor):
    async def execute(self, action: PlanAction, runtime_context: dict) -> ActionExecutionResult:
        wait_seconds = float(action.action_data.get("wait_seconds", 1.0))
        await asyncio.sleep(max(0.0, wait_seconds))
        return ActionExecutionResult(success=True, action=action, message=f"waited {wait_seconds:.1f}s")


class CompleteExecutor(ActionExecutor):
    async def execute(self, action: PlanAction, runtime_context: dict) -> ActionExecutionResult:
        runtime_context["should_stop"] = True
        return ActionExecutionResult(success=True, action=action, message="loop marked complete")


class NoReplyExecutor(ActionExecutor):
    async def execute(self, action: PlanAction, runtime_context: dict) -> ActionExecutionResult:
        return ActionExecutionResult(success=True, action=action, message="skip reply")
