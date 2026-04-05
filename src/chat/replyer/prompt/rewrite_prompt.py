from src.chat.utils.prompt_builder import Prompt
# from src.memory_system.memory_activator import MemoryActivator


def init_rewrite_prompt():
    Prompt("你正在qq群里聊天，下面是群里正在聊的内容:", "chat_target_group1")
    Prompt("你正在和{sender_name}聊天，这是你们之前聊的内容：", "chat_target_private1")
    Prompt("正在群里聊天", "chat_target_group2")
    Prompt("和{sender_name}聊天", "chat_target_private2")

    Prompt(
        """
========== 核心身份与安全底线（几乎不变）==========
{identity}
{moderation_prompt}

========== 用户个性化配置（低频变化）==========
{expression_habits_block}
{reply_style}

========== 聊天场景配置（中频变化）==========
你正在{chat_target}
简化为{chat_target_2}
{keywords_reaction_prompt}

========== 对话上下文（高频变化）==========
{chat_info}
{reply_target_block}
{reason}

========== 实时输入内容（极高频率变化）==========
原句是{raw_reply}
现在请你对这句内容进行改写，请你参考上述内容进行改写

========== 固定指令部分（完全不变）==========
你正在{chat_target_2}，现在请你对这句内容进行改写。
原因是：{reason}
请参考上述内容进行改写，将原句改写成一条适合在群聊中发送的回复消息。
使用合适的语法和句法，参考聊天内容，组织一条日常且口语化的回复。
修改你想表达的原句，符合你的表达风格和语言习惯。
你可以完全重组回复，保留最基本的表达含义就好，但重组后保持语意通顺。
不要输出多余内容（包括冒号和引号，表情包，emoji，at或@等）。
只输出一条回复就好。不要思考的太长。
改写后的回复：

""",
        "default_expressor_prompt",
    )
