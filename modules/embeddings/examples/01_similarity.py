"""用 embedding + 余弦相似度比较几段文本。"""

from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from shared.config import get_settings
from shared.llm_client import get_openai_client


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
    query = "如何学习 RAG？"
    docs = [
        "RAG 是检索增强生成，把检索结果喂给大模型。",
        "今天天气很好，适合出门散步。",
        "向量数据库常用于语义相似度搜索。",
    ]
    vectors = embed([query, *docs])
    q, *doc_vecs = vectors
    print(f"Query: {query}\n")
    scored = sorted(
        ((cosine(q, v), doc) for v, doc in zip(doc_vecs, docs)),
        reverse=True,
    )
    for score, doc in scored:
        print(f"{score:.4f}  {doc}")


if __name__ == "__main__":
    main()
