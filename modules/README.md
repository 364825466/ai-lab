# Modules 总览

按学习路径顺序学习（见根 `README.md`），前一模块的概念会在后面复用。模块目录只按技术点命名，不带序号。

| 模块 | 依赖前置 | 产出能力 |
|------|----------|----------|
| llm | 无 | 会调 LLM API |
| prompt | llm | 会设计稳定提示词 |
| embeddings | llm | 会算语义相似度 |
| rag | llm、prompt、embeddings | 会做文档问答流水线 |
| langchain | llm、prompt、embeddings、rag | 会用框架组合组件 |
| agents | llm、langchain | 会挂工具做多步任务 |
| langgraph | langchain、agents | 会编排有状态工作流 |
| mcp | agents | 理解标准工具协议 |

每个模块目录约定一致：`README.md` + `examples/` + `exercises/` + `notes.md`。
