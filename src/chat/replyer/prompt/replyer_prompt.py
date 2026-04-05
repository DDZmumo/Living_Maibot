from src.chat.utils.prompt_builder import Prompt
# from src.chat.memory_system.memory_activator import MemoryActivator


def init_replyer_prompt():
    Prompt(
        """{identity}

{reply_style}

{chat_prompt}{extra_info_block}{tool_info_block}{knowledge_prompt}{action_descriptions}{memory_retrieval}{jargon_explanation}{expression_habits_block}

你正在 qq 群里聊天，下面是群里正在聊的内容，其中包含聊天记录和聊天中的图片。
其中标注 {bot_name}(你) 的发言是你自己的发言，请注意区分：

{dialogue_prompt}

{time_block}

{reply_target_block}。

{planner_reasoning}

{keywords_reaction_prompt}

请注意不要输出多余内容（包括不必要的前后缀、冒号、括号、表情包、at 或 @等），只输出发言内容就好。
最好一次对一个话题进行回复，免得啰嗦或者回复内容太乱。

现在，你说：""",
        "replyer_prompt_0",
    )

    Prompt(
        """{identity}

{reply_style}

{chat_prompt}{extra_info_block}{tool_info_block}{knowledge_prompt}{action_descriptions}{memory_retrieval}{jargon_explanation}{expression_habits_block}

你正在 qq 群里聊天，下面是群里正在聊的内容，其中包含聊天记录和聊天中的图片。
其中标注 {bot_name}(你) 的发言是你自己的发言，请注意区分：

{dialogue_prompt}

{time_block}

{reply_target_block}。

{planner_reasoning}

{keywords_reaction_prompt}

你正在群里聊天，现在请你读读之前的聊天记录，把握当前的话题，然后给出日常且简短的回复。
最好一次对一个话题进行回复，免得啰嗦或者回复内容太乱。

请注意不要输出多余内容（包括不必要的前后缀、冒号、括号、表情包、at 或 @等），只输出发言内容就好。

现在，你说：""",
        "replyer_prompt",
    )