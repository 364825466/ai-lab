"""最小 RAG：切分样例文档 → 相似度检索 → 带上下文生成答案。"""

from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from shared.config import get_settings
from shared.llm_client import chat, get_openai_client
from shared.paths import SAMPLES_DIR


def split_text(text: str, chunk_size: int = 200, overlap: int = 40) -> list[str]:
    chunks: list[str] = []
    start = 0
    while start < len(text):
        end = min(start + chunk_size, len(text))
        chunks.append(text[start:end])
        if end == len(text):
            break
        start = max(0, end - overlap)
    return chunks


def cosine(a: list[float], b: list[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    return dot / (na * nb)


def embed(texts: list[str]) -> list[list[float]]:
    settings = get_settings()
    client = get_openai_client()
    resp = client.embeddings.create(model=settings.embedding_model, input=texts)
    return [item.embedding for item in resp.data]


def main() -> None:
    doc_path = SAMPLES_DIR / "ai_lab_intro.txt"
    text = doc_path.read_text(encoding="utf-8")
    chunks = split_text(text)
    question = "ai-lab 这个项目是用来做什么的？"

    vectors = embed([question, *chunks])
    q_vec, *chunk_vecs = vectors
    ranked = sorted(
        ((cosine(q_vec, v), c) for v, c in zip(chunk_vecs, chunks)),
        reverse=True,
    )
    top_k = [c for _, c in ranked[:3]]
    context = "\n\n---\n\n".join(top_k)

    answer = chat(
        [
            {
                "role": "system",
                "content": "根据给定上下文回答问题。如果上下文没有相关信息，就说不知道。",
            },
            {
                "role": "user",
                "content": f"上下文:\n{context}\n\n问题: {question}",
            },
        ],
        temperature=0,
    )
    print("问题:", question)
    print("\n检索到的片段数:", len(top_k))
    print("\n答案:\n", answer)


if __name__ == "__main__":
    main()
