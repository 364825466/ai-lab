"""Few-shot 提示：让模型按固定格式做情感分类。"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from shared.llm_client import chat

SYSTEM = """你是情感分类器。只输出一个标签：positive / negative / neutral。"""

FEW_SHOT = [
    {"role": "user", "content": "这部电影太精彩了！"},
    {"role": "assistant", "content": "positive"},
    {"role": "user", "content": "快递太慢了，很失望。"},
    {"role": "assistant", "content": "negative"},
    {"role": "user", "content": "会议改到下午三点。"},
    {"role": "assistant", "content": "neutral"},
]


def main() -> None:
    text = "今天的演示比预期顺利。"
    messages = (
        [{"role": "system", "content": SYSTEM}]
        + FEW_SHOT
        + [{"role": "user", "content": text}]
    )
    print(f"输入: {text}")
    print(f"标签: {chat(messages, temperature=0)}")


if __name__ == "__main__":
    main()
