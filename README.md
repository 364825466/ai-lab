# AI Lab

个人 AI 技术学习实验场。按模块拆分，从 LLM 基础到 RAG、LangChain、Agent 等逐步深入。

## 学习路径（建议顺序）

| 顺序 | 模块 | 目录 | 学什么 |
|------|------|------|--------|
| 1 | LLM 基础 | `modules/llm/` | API 调用、Token、温度、流式输出 |
| 2 | Prompt Engineering | `modules/prompt/` | 提示词设计、Few-shot、结构化输出 |
| 3 | Embeddings | `modules/embeddings/` | 向量表示、相似度、本地/云端模型 |
| 4 | RAG | `modules/rag/` | 文档切分、检索、增强生成流水线 |
| 5 | LangChain | `modules/langchain/` | Chain、LCEL、Memory、文档工具 |
| 6 | Agents | `modules/agents/` | Tool Calling、ReAct、自主规划 |
| 7 | LangGraph | `modules/langgraph/` | 状态机、多步工作流、循环图 |
| 8 | MCP | `modules/mcp/` | Model Context Protocol 工具协议 |

公共代码放在 `shared/`，示例数据放在 `data/`，笔记与草稿放在 `notebooks/`。

## 快速开始

```bash
# 1. 创建虚拟环境
python3 -m venv .venv
source .venv/bin/activate

# 2. 安装依赖
pip install -r requirements.txt

# 3. 配置 API Key
cp .env.example .env
# 编辑 .env，填入你的 OPENAI_API_KEY / BASE_URL

# 4. 跑一个最小示例
python modules/llm/examples/01_hello_llm.py
```

## 目录结构

> 下面的树是当前仓库的完整结构（已忽略 `.git/`、`.venv/`、`__pycache__/` 等不提交的文件）。
> 新增文件后请同步更新这里，保持“所见即所得”。

```
ai-lab/
├── README.md                  # 本文件：学习路径、快速开始、目录说明
├── requirements.txt           # Python 依赖
├── .env.example               # 环境变量模板（复制为 .env 填真实 Key，.env 不提交）
├── .gitignore                 # 忽略规则：.venv、.env、__pycache__、data/raw 等
│
├── modules/                   # 8 个学习模块，只按技术点命名（不带序号）
│   ├── README.md              # 模块总览与依赖关系
│   │
│   ├── llm/                   # 1 · LLM 基础：API 调用、Token、温度、流式输出
│   │   ├── README.md          #    学习目标与清单
│   │   ├── examples/          #    可直接运行的示例
│   │   │   ├── 01_hello_llm.py
│   │   │   └── 02_streaming.py
│   │   ├── exercises/         #    练习区（自己写，当前仅 .gitkeep 占位）
│   │   └── notes.md           #    个人笔记
│   │
│   ├── prompt/                # 2 · Prompt Engineering：提示词设计、Few-shot、结构化输出
│   │   ├── README.md
│   │   ├── examples/
│   │   │   └── 01_few_shot.py
│   │   ├── exercises/
│   │   └── notes.md
│   │
│   ├── embeddings/            # 3 · Embeddings：向量表示、相似度、本地/云端模型
│   │   ├── README.md
│   │   ├── examples/
│   │   │   └── 01_similarity.py
│   │   ├── exercises/
│   │   └── notes.md
│   │
│   ├── rag/                   # 4 · RAG：文档切分、检索、增强生成流水线
│   │   ├── README.md
│   │   ├── examples/
│   │   │   └── 01_naive_rag.py
│   │   ├── exercises/
│   │   └── notes.md
│   │
│   ├── langchain/             # 5 · LangChain：Chain、LCEL、Memory、文档工具
│   │   ├── README.md
│   │   ├── examples/
│   │   │   └── 01_lcel_chain.py
│   │   ├── exercises/
│   │   └── notes.md
│   │
│   ├── agents/                # 6 · Agents：Tool Calling、ReAct、自主规划
│   │   ├── README.md
│   │   ├── examples/
│   │   │   └── 01_tool_calling.py
│   │   ├── exercises/
│   │   └── notes.md
│   │
│   ├── langgraph/             # 7 · LangGraph：状态机、多步工作流、循环图
│   │   ├── README.md
│   │   ├── examples/
│   │   │   └── 01_simple_graph.py
│   │   ├── exercises/
│   │   └── notes.md
│   │
│   └── mcp/                   # 8 · MCP：Model Context Protocol 工具协议
│       ├── README.md
│       ├── examples/
│       │   └── README.md      #    MCP 实验建议（暂无 .py 示例）
│       ├── exercises/
│       └── notes.md
│
├── shared/                    # 公共代码：所有模块复用，避免重复造轮子
│   ├── __init__.py
│   ├── config.py              # 读 .env：API Key、模型名
│   ├── llm_client.py          # 统一的 OpenAI 兼容客户端 chat()
│   └── paths.py               # 路径常量：DATA_DIR / SAMPLES_DIR / MODULES_DIR
│
├── data/                      # 学习用文档（供 RAG / Embeddings 使用）
│   ├── samples/               # 可提交的小样例
│   │   ├── ai_lab_intro.txt
│   │   └── rag_faq.txt
│   └── raw/                   # 自己放的原始大文件（.gitkeep 占位，内容不提交）
│       └── .gitkeep
│
└── notebooks/                 # Jupyter 实验草稿（不稳定代码先放这，跑顺再沉淀到 examples/）
    └── README.md
```

每个模块内约定一致：

- `README.md` — 学习目标与清单
- `examples/` — 可直接运行的示例脚本（作者写好，读 + 跑 + 改参数）
- `exercises/` — 练习区（自己写，没有标准答案，以模块 `README.md` 清单为准）
- `notes.md` — 个人笔记（踩坑、对比、实验观察）

## 日常上传到 GitHub

每次写完代码后按下面三步上传（在仓库根目录 `ai-lab/` 执行）：

```bash
# 1. 查看改了什么（确认没有误提交 .env、.venv 等）
git status

# 2. 暂存并提交（commit 信息写清楚这次做了什么）
git add -A
git commit -m "feat(llm): 新增多轮对话练习"

# 3. 推送到 GitHub
git push
```

提交信息建议格式：`类型(模块): 一句话说明`，例如 `feat(prompt): 完成结构化输出练习`、`fix(rag): 修复 chunk 切分边界`、`docs: 更新目录结构`。

> 首次推送前需要先建好远程仓库并关联：
> `git remote add origin <你的仓库地址>`，之后就只需要 `git push`。

## 约定

- 密钥只放在 `.env`，不要提交（已在 `.gitignore` 忽略）
- 模块之间尽量通过 `shared/` 复用，少互相硬依赖
- 先跑通 `examples/`，再做 `exercises/`
- 新增/删除文件后，同步更新本文「目录结构」一节
