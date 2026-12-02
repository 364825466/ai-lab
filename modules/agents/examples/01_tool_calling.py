"""最小 Tool Calling：模型决定是否调用 get_weather。"""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from shared.config import get_settings
from shared.llm_client import get_openai_client

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "查询城市当前天气（演示用假数据）",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {"type": "string", "description": "城市名，如 杭州"},
                },
                "required": ["city"],
            },
        },
    }
]


def get_weather(city: str) -> str:
    demo = {"杭州": "晴，24°C", "上海": "多云，22°C", "北京": "阴，18°C"}
    return demo.get(city, f"{city}：暂无数据（演示）")


def main() -> None:
    settings = get_settings()
    client = get_openai_client()
    messages = [{"role": "user", "content": "杭州今天天气怎么样？"}]

    first = client.chat.completions.create(
        model=settings.openai_model,
        messages=messages,
        tools=TOOLS,
    )
    msg = first.choices[0].message
    messages.append(msg)

    if not msg.tool_calls:
        print(msg.content)
        return

    for call in msg.tool_calls:
        args = json.loads(call.function.arguments)
        result = get_weather(**args)
        print(f"[tool] {call.function.name}({args}) -> {result}")
        messages.append(
            {
                "role": "tool",
                "tool_call_id": call.id,
                "content": result,
            }
        )

    final = client.chat.completions.create(
        model=settings.openai_model,
        messages=messages,
    )
    print(final.choices[0].message.content)


if __name__ == "__main__":
    main()
