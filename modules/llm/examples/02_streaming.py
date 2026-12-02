"""流式输出示例：逐 token 打印。"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from shared.config import get_settings
from shared.llm_client import get_openai_client


def main() -> None:
    settings = get_settings()
    client = get_openai_client()
    stream = client.chat.completions.create(
        model=settings.openai_model,
        messages=[
            {"role": "user", "content": "用一段话解释什么是 Token。"},
        ],
        stream=True,
    )
    for chunk in stream:
        delta = chunk.choices[0].delta.content or ""
        print(delta, end="", flush=True)
    print()


if __name__ == "__main__":
    main()
