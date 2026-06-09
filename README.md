# LumenWiki

> **A project-driven LLM knowledge base system for researchers.**
>
> **科研人员的 LLM 知识库系统 —— 项目驱动的知识编译与操作系统。**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

**[English](#english)** | **[中文](#中文)**

---

## English

LumenWiki is a personal knowledge base system built on [Andrej Karpathy's LLM-Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) concept, tailored for scientific researchers. It transforms knowledge management from static archiving into a **project-driven knowledge operating system** powered by LLMs.

### Core Highlights

- **Four-layer knowledge compilation**: `Raw → Sources → Concepts → Synthesis` — knowledge is progressively distilled and cross-referenced.
- **Personal Impact Factor**: Each source receives a dynamic credibility score; LLMs prioritize high-scoring content during queries.
- **Five commands**: `Ingest`, `Query`, `Emerge`, `Review`, `Lint` — a complete knowledge lifecycle.
- **Project-driven workspaces**: Each research project has its own space with experiment logs, timelines, and drafts.
- **Plain Markdown + Git**: No vendor lock-in, fully local, deployable anywhere.

### Quick Start

```bash
# 1. Clone this repo
git clone https://github.com/xuhan323/lumenwiki.git
cd lumenwiki

# 2. Initialize your knowledge base
python3 skills/init_vault.py --name "MyResearch" --path ~/LumenWiki

# 3. Configure your LLM agent
#    Use schemas/LUMENWIKI.md as your system prompt (e.g. CLAUDE.md)

# 4. Start using
#    Drop a paper into ~/LumenWiki/raw/, then tell your LLM:
#    "Please ingest raw/papers/my-paper.pdf"
```

### Project Structure

```
lumenwiki/
├── schemas/                   # Core configuration
│   ├── LUMENWIKI.md           # Main system protocol (for LLM agents)
│   ├── AGENTS.md              # Multi-agent collaboration config
│   └── prompts/               # Detailed prompts per command
├── skills/                    # Automation scripts (Python)
├── templates/                 # Reusable page templates
├── examples/                  # Sample pages
└── docs/                      # In-depth documentation
    ├── architecture.md        # System architecture
    ├── workflow.md            # Workflow guide
    └── faq.md                 # FAQ
```

### Documentation

| Document | Description |
|----------|-------------|
| [Architecture](docs/architecture.md) | System architecture, data flows, and design principles |
| [Workflow](docs/workflow.md) | Daily research workflow, project lifecycle, collaboration |
| [FAQ](docs/faq.md) | Common questions, troubleshooting, roadmap |
| [Agent Prompts](schemas/prompts/) | Detailed prompt templates for each command |

### Requirements

- Python 3.8+
- A compatible LLM (Claude, GPT-4, Llama 3, etc. with 100k+ context recommended)
- Git (for version control)
- Optional: [Obsidian](https://obsidian.md) for graph view and wiki-link support

### Acknowledgments

- **Andrej Karpathy** — [LLM-Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)
- **Vannevar Bush** — Memex (1945)
- **Niklas Luhmann** — Zettelkasten

### License

[MIT](LICENSE)

---

## 中文

LumenWiki 是基于 [Andrej Karpathy 的 LLM-Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) 理念，专为科研人员深度定制的**个人知识库系统**。它将知识管理从静态存档升级为**项目驱动的知识操作系统**。

### 核心亮点

- **四层知识编译**: `Raw → Sources → Concepts → Synthesis` —— 知识逐层提纯、交叉引用。
- **个人影响因子**: 每篇来源拥有动态可信度评分，LLM 查询时优先读取高分内容。
- **五大命令**: `Ingest`（摄取）、`Query`（查询）、`Emerge`（升华）、`Review`（审查）、`Lint`（健康检查）—— 覆盖知识全生命周期。
- **项目驱动工作空间**: 每个研究项目拥有独立空间，包含实验记录、时间线和草稿。
- **纯 Markdown + Git**: 无厂商锁定，完全本地化，可部署在任何地方。

### 快速开始

```bash
# 1. 克隆仓库
git clone https://github.com/xuhan323/lumenwiki.git
cd lumenwiki

# 2. 初始化知识库
python3 skills/init_vault.py --name "MyResearch" --path ~/LumenWiki

# 3. 配置 LLM Agent
#    将 schemas/LUMENWIKI.md 作为系统提示词（如 CLAUDE.md）

# 4. 开始使用
#    将论文放入 ~/LumenWiki/raw/，然后对 LLM 说：
#    "请摄取 raw/papers/my-paper.pdf"
```

### 项目结构

```
lumenwiki/
├── schemas/                   # 核心配置
│   ├── LUMENWIKI.md           # 主系统协议（给 LLM Agent 的指令）
│   ├── AGENTS.md              # 多 Agent 协作配置
│   └── prompts/               # 各命令的详细提示词
├── skills/                    # 自动化脚本（Python）
├── templates/                 # 可复用页面模板
├── examples/                  # 示例页面
└── docs/                      # 详细文档
    ├── architecture.md        # 系统架构
    ├── workflow.md            # 工作流详解
    └── faq.md                 # 常见问题
```

### 文档导航

| 文档 | 说明 |
|------|------|
| [架构设计](docs/architecture.md) | 系统架构、数据流、设计原则 |
| [工作流](docs/workflow.md) | 日常研究工作流、项目生命周期、多人协作 |
| [常见问题](docs/faq.md) | 常见问题、故障排除、路线图 |
| [Agent 提示词](schemas/prompts/) | 各命令的详细提示词模板 |

### 环境要求

- Python 3.8+
- 兼容的 LLM（推荐 Claude、GPT-4、Llama 3 等，上下文窗口 100k+ tokens）
- Git（用于版本控制）
- 可选：[Obsidian](https://obsidian.md)（图谱视图与 wiki-link 支持）

### 致谢

- **Andrej Karpathy** — [LLM-Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) 核心理念
- **Vannevar Bush** — Memex (1945) 愿景
- **Niklas Luhmann** — Zettelkasten 卡片盒笔记法

### 许可证

[MIT](LICENSE)
