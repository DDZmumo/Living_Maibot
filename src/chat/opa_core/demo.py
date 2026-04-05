from __future__ import annotations

from datetime import datetime

from src.chat.opa_core.action_registry import ActionRegistry
from src.chat.opa_core.context_store import ContextStore
from src.chat.opa_core.executors import CompleteExecutor, NoReplyExecutor, ReplyExecutor, WaitExecutor
from src.chat.opa_core.interfaces import Planner, Replyer
from src.chat.opa_core.models import ChatMessage, PlanAction, PlanResult, ReplyResult
from src.chat.opa_core.runtime import OPALoop


class KeywordPlanner(Planner):
    async def plan(self, messages: list[ChatMessage], available_actions: list[str], context: dict) -> PlanResult:
        if not messages:
            return PlanResult(reasoning_summary="暂无消息", actions=[PlanAction(action="no_reply", reason="empty")])

        latest = messages[-1]
        text = latest.content.strip().lower()
        if "结束" in text or "bye" in text:
            return PlanResult(
                reasoning_summary="检测到结束语义",
                actions=[PlanAction(action="complete", target_message_id=latest.message_id, reason="user finish")],
            )
        if "等" in text:
            return PlanResult(
                reasoning_summary="检测到等待语义",
                actions=[
                    PlanAction(
                        action="wait",
                        target_message_id=latest.message_id,
                        reason="user asks pause",
                        action_data={"wait_seconds": 1},
                    )
                ],
            )
        return PlanResult(
            reasoning_summary="默认回复",
            actions=[PlanAction(action="reply", target_message_id=latest.message_id, reason="default reply")],
        )


class EchoReplyer(Replyer):
    async def generate(self, target_message: ChatMessage, context: dict, planner_reason: str, style_config: dict) -> ReplyResult:
        return ReplyResult(success=True, text=f"收到：{target_message.content}")


def build_demo_loop() -> OPALoop:
    planner = KeywordPlanner()
    replyer = EchoReplyer()

    registry = ActionRegistry()
    registry.register("reply", ReplyExecutor(replyer))
    registry.register("wait", WaitExecutor())
    registry.register("complete", CompleteExecutor())
    registry.register("no_reply", NoReplyExecutor())

    return OPALoop(planner=planner, action_registry=registry, context_store=ContextStore(max_messages=50))


def build_demo_message(text: str, idx: int = 1) -> ChatMessage:
    return ChatMessage(
        message_id=f"m{idx}",
        chat_id="demo-chat",
        sender_id="u1",
        role="user",
        content=text,
        timestamp=datetime.now(),
    )
