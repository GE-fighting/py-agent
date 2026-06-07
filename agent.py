from typing import List
from langchain_core.messages import (
    BaseMessage,
    SystemMessage,
    HumanMessage,
    ToolMessage,
)
from config import model
from tools import tools, tool_map

model_with_tools = model.bind_tools(tools)


def run_agent_loop(user_prompt: str):
    message: List[BaseMessage] = [
        SystemMessage(
            "你是一个全能助手，可以调用工具来帮用户查询账单、消费记录以及实时股票价格"
        ),
        HumanMessage(content=user_prompt),
    ]

    print("🚀 Python Agent 启动...")

    turns = 0
    while turns < 5:
        turns += 1
        print(f"-----第{turns}轮思考------")

        response = model_with_tools.invoke(message)
        message.append(response)

        # 判定模型是否需要调用工具
        if response.tool_calls:
            print(f"🤖 模型请求调用 {len(response.tool_calls)} 个工具...")

            for tool_call in response.tool_calls:
                name = tool_call["name"]
                args = tool_call["args"]
                tool_call_id = tool_call["id"]
                print(f"   👉 调用工具: [{name}] | 参数: {args}")
                # 根据模型传出的名字去 tool_map 中定位执行函数
                target_tool = tool_map.get(name)

                if target_tool:
                    try:
                        tool_result = target_tool.invoke(args)
                    except Exception as e:
                        tool_result = f"工具执行出错: {str(e)}"
                else:
                    tool_result = f"未找到工具为{name}"

                print(f"   💡 工具返回: {tool_result}")

                # 将结果包装为 ToolMessage 并塞回上下文
                message.append(
                    ToolMessage(
                        content=tool_result, tool_call_id=tool_call_id, name=name
                    )
                )
        else:
            print("任务完成，模型输出最终答案")
            return str(response.content)

    return "由于达到最大思考轮数限制，Agent 强行终止。"
