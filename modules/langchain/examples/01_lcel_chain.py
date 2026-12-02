"""LangChain LCEL 最小链路：Prompt → Model → 字符串输出。"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

from shared.config import get_settings


def main() -> None:
    settings = get_settings()
    if not settings.openai_api_key:
        raise RuntimeError("缺少 OPENAI_API_KEY")

    llm = ChatOpenAI(
        model=settings.openai_model,
        api_key=settings.openai_api_key,
        base_url=settings.openai_base_url,
        temperature=0.3,
    )
    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", "你是 AI 学习教练，回答要短、可执行。"),
            ("human", "请给我一个学习 {topic} 的 3 步计划。"),
        ]
    )
    chain = prompt | llm | StrOutputParser()
    print(chain.invoke({"topic": "RAG"}))


if __name__ == "__main__":
    main()
