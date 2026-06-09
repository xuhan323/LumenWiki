# LumenWiki 🔬

> **科研人员的第二大脑 —— 一个项目驱动的 LLM 知识库系统**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

---

## 一句话介绍

LumenWiki 是基于 [Andrej Karpathy 的 LLM-Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) 理念，专为科研人员深度定制的**个人知识库系统**。它将知识管理从静态存档升级为**项目驱动的认知操作系统**。

---

## 核心特性

### 🧠 四层知识编译体系

从原始文献到研究洞察，知识逐层提纯：

```
Raw → Sources → Concepts → Synthesis
```

- **Raw** — 原始文献（论文、文章、数据），不可变
- **Sources** — 每篇文献的提炼页，附带**个人影响因子**
- **Concepts** — 跨文献的概念综述
- **Synthesis** — 跨领域综合洞察

### 📁 项目驱动的工作空间

每个研究项目拥有独立空间：

```
projects/
├── _kanban.md          # 全局项目看板
└── your-project/
    ├── README.md       # 项目目标与背景
    ├── experiment/     # 每日实验记录
    ├── timeline.md     # 实验发展时间线
    └── draft.md        # 灵感与待办
```

### ⚡ 五大命令（Commands）

| 命令 | 方向 | 作用 |
|------|------|------|
| **Ingest** | — | 摄取新文献，生成 Sources，更新索引 |
| **Query** | — | 智能查询，优先读取高价值内容 |
| **Emerge** ⭐ | 自下而上 | 结合实验记录与 wiki 知识，升华生成 Synthesis |
| **Review** ⭐ | 自上而下 | 逐层审查知识质量，更新影响因子 |
| **Lint** | — | 健康检查：矛盾、死链、过时内容 |

### 📊 个人影响因子系统 ⭐

```
个人影响因子 = 初始来源权重 + 引用次数 × 0.5 + 验证加成 - 错误惩罚
```

- 动态评分：验证通过加分，发现错误减分
- 查询优先：LLM 优先读取高影响因子内容，提升效率

---

## 快速开始

### 1. 克隆模板

```bash
git clone https://github.com/your-username/lumenwiki.git
cd lumenwiki
```

### 2. 初始化你的知识库

```bash
# 使用提供的初始化脚本
python3 skills/init_vault.py --name "MyResearch" --path ~/LumenWiki

# 或者手动复制模板
cp -r templates/vault ~/LumenWiki
cp schemas/LUMENWIKI.md ~/LumenWiki/LUMENWIKI.md
```

### 3. 配置你的 LLM Agent

将 `schemas/LUMENWIKI.md` 作为系统提示词（如 Claude Code 的 `CLAUDE.md` 或 Codex 的 `AGENTS.md`）。

### 4. 开始摄取

将论文、文章放入 `~/LumenWiki/raw/` 文件夹，然后：

```
> 请摄取 raw/papers/my-paper.pdf
```

### 5. 记录实验

在 `~/LumenWiki/projects/your-project/experiment/` 下按日期记录：

```markdown
# 2026-01-20 — 实验记录

## 今日目标
测试 GNN 层数对分子性质预测的影响

## 结果
| 层数 | MAE |
|------|-----|
| 2    | 0.45 |
| 4    | 0.38 |

## 结论
6 层达到最佳性能。
```

### 6. 升华与审查

```
> 请对 Project Alpha 执行 Emerge    # 自下而上总结
> 请执行 Review                      # 自上而下审查
```

---

## 为什么科研人员需要 LumenWiki？

| 痛点 | 解决方案 |
|------|----------|
| 读了很多论文但记不住 | Sources 自动提炼，Concepts 建立关联 |
| 实验记录散落在各处 | Projects 统一管理，按日期归档 |
| 做了实验但忘了为什么 | Emerge 自动升华实验为知识 |
| 知识库质量无法保证 | Review 定期审查，影响因子量化可信度 |
| 查询时模型读了一堆无关内容 | Synthesis 优先 + 影响因子排序 |
| 多个项目进度难以跟踪 | 全局看板 + 项目 timeline |
| 灵感随时来随时忘 | draft.md 随时记录 |

---

## 与原始 LLM-Wiki 的区别

| 特性 | LLM-Wiki | LumenWiki |
|------|----------|------------|
| 目标用户 | 通用 | **科研人员** |
| 知识层级 | Raw → Wiki | **Raw → Sources → Concepts → Synthesis** |
| 项目管理 | ❌ | ✅ 项目驱动工作空间 |
| 实验记录 | ❌ | ✅ 每日实验归档 |
| 知识升华 | ❌ | ✅ **Emerge 命令** |
| 质量审查 | Lint | **Lint + Review 命令** |
| 影响因子 | ❌ | ✅ **个人影响因子系统** |
| 查询优化 | 索引 | **索引 + 影响因子优先级** |

---

## 项目结构

```
lumenwiki/               # 本仓库（模板与工具）
├── README.md                  # 本文件
├── LICENSE                    # MIT 许可证
├── schemas/                   # 核心配置文件
│   ├── LUMENWIKI.md          # 主系统协议（给 LLM 的"岗位说明书"）
│   ├── AGENTS.md              # 多 Agent 协作配置
│   └── prompts/               # 各命令的详细提示词
│       ├── ingest.md
│       ├── query.md
│       ├── emerge.md
│       ├── review.md
│       └── lint.md
├── skills/                    # 自动化工具与脚本
│   ├── init_vault.py          # 知识库初始化脚本
│   ├── impact_factor.py       # 影响因子计算工具
│   ├── kanban.py              # 看板管理工具
│   ├── emerge.py              # Emerge 辅助脚本
│   └── lint.py                # Lint 健康检查脚本
├── templates/                 # 可复用的模板文件
│   ├── source-template.md     # Sources 页模板
│   ├── concept-template.md    # Concept 页模板
│   ├── synthesis-template.md  # Synthesis 页模板
│   └── experiment-template.md # 实验记录模板
├── examples/                  # 使用示例
│   ├── sample-source.md
│   ├── sample-concept.md
│   ├── sample-synthesis.md
│   └── sample-experiment.md
└── docs/                      # 文档
    ├── architecture.md        # 架构设计文档
    ├── workflow.md            # 工作流详解
    └── faq.md                 # 常见问题
```

**你的个人知识库**（初始化后生成，不上传到 GitHub）：

```
~/LumenWiki/                  # 你的个人知识库（私有）
├── LUMENWIKI.md              # 系统行为协议（从 schemas/ 复制）
├── raw/                       # 原始资料（只读）
│   ├── papers/
│   ├── articles/
│   └── assets/
├── wiki/                      # LLM 维护的知识库
│   ├── index.md
│   ├── log.md
│   ├── sources/
│   ├── concepts/
│   └── synthesis/
└── projects/                  # 项目工作空间
    ├── _kanban.md
    └── */
```

---

## 技术栈

| 组件 | 推荐 |
|------|------|
| 编辑器 | [Obsidian](https://obsidian.md/)（最佳图谱视图）/ VS Code |
| 版本控制 | Git（本地私有仓库，可选） |
| 搜索 | [qmd](https://github.com/tobi/qmd)（本地混合搜索） |
| 自动化 | Python 脚本（skills/ 目录） |

---

## 致谢

- **Andrej Karpathy** — [LLM-Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) 的核心理念
- **Vannevar Bush** — Memex (1945) 的愿景
- **Niklas Luhmann** — Zettelkasten 卡片盒笔记法

---

## 许可证

[MIT](LICENSE)

---

> **如果 LumenWiki 对你有帮助，请给个 ⭐ Star！**
>
> 欢迎提交 Issue 和 PR，一起打造科研人员的最佳知识库工具。
