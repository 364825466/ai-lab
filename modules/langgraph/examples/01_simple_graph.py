"""最小 LangGraph：起草 → 润色，两节点线性图。"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import TypedDict

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from langgraph.graph import END, START, StateGraph

from shared.llm_client import chat


class State(TypedDict):
    topic: str
    draft: str
    final: str


def draft_node(state: State) -> dict:
    text = chat(
        [
            {
                "role": "user",
                "content": f"用 2 句话介绍：{state['topic']}",
            }
        ],
        temperature=0.7,
    )
    return {"draft": text}


def polish_node(state: State) -> dict:
    text = chat(
        [
            {
                "role": "user",
                "content": f"把下面文字改得更口语、更短：\n{state['draft']}",
            }
        ],
        temperature=0.3,
    )
    return {"final": text}


def main() -> None:
    graph = StateGraph(State)
    graph.add_node("draft", draft_node)
    graph.add_node("polish", polish_node)
    graph.add_edge(START, "draft")
    graph.add_edge("draft", "polish")
    graph.add_edge("polish", END)

    app = graph.compile()
    result = app.invoke({"topic": "什么是 LangGraph", "draft": "", "final": ""})
    print("草稿:\n", result["draft"])
    print("\n润色后:\n", result["final"])


if __name__ == "__main__":
    main()
