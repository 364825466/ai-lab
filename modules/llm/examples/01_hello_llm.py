"""最小 LLM 调用示例：发一条消息并打印回复。"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from shared.llm_client import chat


def main() -> None:
    reply = chat(
        [
            {"role": "system", "content": "你是简洁的 AI 学习助手。"},
            {"role": "user", "content": "用三句话介绍什么是大语言模型（LLM）。"},
        ]
    )
    print(reply)


if __name__ == "__main__":
    main()
