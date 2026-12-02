# RAG（检索增强生成）

## 学习目标

- 掌握 RAG 流水线：Load → Split → Embed → Store → Retrieve → Generate
- 理解 chunk size / overlap 对检索的影响
- 能用 Chroma / FAISS 做本地向量库
- 能把检索结果拼进 prompt 生成答案

## 清单

- [ ] 阅读 `data/samples/` 中的示例文档
- [ ] 跑通 `examples/01_naive_rag.py`
- [ ] 调整切分参数，观察答案变化
- [ ] 在 `exercises/` 换自己的文档做问答

## 关键概念

- Chunking
- Top-K Retrieval
- Context stuffing
- Hallucination vs Grounded answer
