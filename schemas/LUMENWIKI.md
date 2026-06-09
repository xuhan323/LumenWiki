# LumenWiki — 科研人员的第二大脑

> **"知识不应是散落的碎片，而应是层层编译、持续生长的有机体。"**
>
> LumenWiki 基于 Andrej Karpathy 的 LLM-Wiki 理念，专为科研人员深度定制。它不仅是一个知识库，更是一个**项目驱动的认知操作系统**。

---

## 核心理念

传统 RAG 每次查询都从原始文档中重新检索，知识没有积累。LumenWiki 让 LLM **增量构建并维护一个持久的、结构化的知识库**——交叉引用已经建立，矛盾已被标记，综合已经反映了你读过的所有内容。

**关键区别：LumenWiki 是一个持久的、复利的产物。**

---

## 知识层级架构

LumenWiki 采用四层知识编译体系，从原始输入到高层综合，知识逐步提纯：

```
┌─────────────────────────────────────────────────────────────┐
│                    SYNTHESIS (综合层)                        │
│     跨领域知识耦合，多概念互相启发，形成研究洞察               │
│     例："神经符号推理在药物发现中的应用前景"                   │
├─────────────────────────────────────────────────────────────┤
│                    CONCEPTS (概念层)                         │
│     单知识领域综述，多个 Sources 的耦合形成的概念              │
│     例："注意力机制"、"图神经网络"、"因果推断"               │
├─────────────────────────────────────────────────────────────┤
│                    SOURCES (源知识层)                        │
│     读取 Raw 后的原始知识页，每篇文献/资料的提炼               │
│     例："Attention Is All You Need — 要点提炼"               │
├─────────────────────────────────────────────────────────────┤
│                    RAW (原始资料层)                          │
│     原始文献，不可变，LLM 只读不写                            │
│     例：论文 PDF、网页剪藏、实验数据、会议记录                │
└─────────────────────────────────────────────────────────────┘
```

### 层级说明

| 层级 | 说明 | 示例 |
|------|------|------|
| **Raw** | 原始文档，不可变 | 论文 PDF、网页文章、实验数据、会议记录 |
| **Sources** | 每个来源的摘要页，包含个人影响因子 | 一篇论文的要点提炼 + 影响因子评分 |
| **Concepts** | 概念页（跨来源的抽象主题） | "Positional Encoding"、"Causal Inference" |
| **Synthesis** | 综合页（跨概念、跨领域的演进论点） | 研究综述、跨领域启发、项目综合报告 |

---

## 目录结构

```
LumenWiki/
├── LUMENWIKI.md              # 本文件 — 系统行为协议与配置
├── raw/                        # Raw Sources — 不可变原始资料
│   ├── papers/                 # 学术论文
│   ├── articles/               # 网页文章、博客
│   ├── books/                  # 书籍章节、读书笔记
│   ├── talks/                  # 演讲、播客笔记
│   └── assets/                 # 图片、图表、数据文件
│
├── wiki/                       # The Wiki — LLM 拥有的 markdown 目录
│   ├── index.md                # 内容索引（按类别组织）
│   ├── log.md                  # 时间日志（仅追加）
│   ├── overview.md             # 综合总览
│   ├── sources/                # 来源摘要页（带影响因子）
│   │   ├── attention-is-all-you-need.md
│   │   └── mamba-paper.md
│   ├── concepts/               # 概念页
│   │   ├── positional-encoding.md
│   │   └── state-space-models.md
│   └── synthesis/              # 综合页
│       └── neural-symbolic-drug-discovery.md
│
├── projects/                   # 项目驱动的工作空间
│   ├── _kanban.md              # 全局项目看板
│   ├── project-alpha/          # 项目 Alpha
│   │   ├── README.md           # 项目简介与目标
│   │   ├── experiment/         # 实验记录（按日期）
│   │   │   ├── 2026-01-15.md
│   │   │   └── 2026-01-20.md
│   │   ├── timeline.md         # 实验发展过程（简短记录）
│   │   └── draft.md            # 灵感与预备要做的实验
│   └── project-beta/           # 项目 Beta
│       ├── README.md
│       ├── experiment/
│       ├── timeline.md
│       └── draft.md
│
└── .git/                       # Git 版本控制（可选，建议私有）
```

---

## 五大命令（Commands）

LumenWiki 在 LLM-Wiki 的 `lint` 基础上，扩展为五大命令，形成完整的知识生命周期管理：

### 1. Ingest（摄取）

```
流程：添加新来源 → LLM 阅读 → 与你讨论要点 → 写 Sources 页 → 更新索引
      → 更新相关 Concepts 页 → 追加 log.md 条目
```

- 逐个或批量摄取来源
- LLM 提取核心观点，生成 Sources 页
- 自动计算并更新**个人影响因子**
- 更新 index.md 和 log.md

### 2. Query（查询）

- 针对 wiki 提问
- LLM 优先阅读 **Synthesis** 层和**高影响因子 Sources**
- 综合带引用的答案
- **好的答案归档回 wiki 作为新 Synthesis 页**

### 3. Emerge（升华） ⭐ 新增

> **自下而上的知识升华**

```
流程：读取本周实验记录 + 相关 wiki 知识 → 综合提炼 → 生成/更新 Synthesis 页
      → 更新项目 timeline → 归档到 log.md
```

- **触发时机**：每周/每阶段实验结束后，或手动调用
- **输入**：
  - 当周所有 `projects/*/experiment/` 记录
  - 相关 Concepts 和 Sources
- **输出**：
  - 新的或更新的 Synthesis 页
  - 项目 timeline.md 更新
  - 实验洞察与下一步建议
- **核心价值**：将碎片化的实验记录升华为结构化知识，避免"做了实验但忘了为什么"

### 4. Review（审查） ⭐ 新增

> **自上而下的知识审查**

```
流程：从 Synthesis 开始 → 逐层向下探索 → 验证 Sources 的准确性
      → 标记问题 → 更新影响因子 → 归档到 log.md
```

- **触发时机**：定期（如每月）或手动调用
- **审查路径**：`Synthesis → Concepts → Sources → Raw`
- **审查内容**：
  - Synthesis 中的结论是否有 Sources 支撑
  - Concepts 是否准确反映 Sources
  - Sources 是否存在错误、遗漏或过时
  - Raw 层是否完整
- **输出**：
  - 问题标记与修正建议
  - 个人影响因子更新（Sources 被验证次数增加）
  - 新的研究问题与待补充来源
- **核心价值**：确保知识库的质量与可信度，防止"以讹传讹"

### 5. Lint（健康检查）

定期让 LLM 检查 wiki 健康：

| 检查项 | 说明 |
|--------|------|
| **矛盾** | 页面之间的矛盾 |
| **过时声明** | 新来源已取代的旧声明 |
| **孤立页面** | 没有入站链接的页面 |
| **缺失页面** | 重要概念被提及但缺少独立页面 |
| **缺失交叉引用** | 应该链接但未链接的页面 |
| **数据缺口** | 可通过网络搜索填补的空白 |
| **项目漂移** | 项目目标与实验记录是否一致 |

---

## 个人影响因子系统 ⭐ 核心创新

### 定义

```
个人影响因子 = 初始来源权重 + 知识库引用次数 × 0.5 + 验证加成 - 错误惩罚
```

### 计算规则

| 来源类型 | 初始来源权重 | 说明 |
|----------|-------------|------|
| 顶会论文 (NeurIPS/ICML/ICLR) | 5.0 | 默认高可信学术来源 |
| 期刊论文 (Nature/Science/Cell) | 7.5 | 默认最高可信学术来源 |
| 预印本 (arXiv) | 1.5 | 需要后续验证 |
| 博客/教程 | 0.5 | 适合启发，不宜单独作为强证据 |
| 书籍 | 2.5 | 适合背景知识与方法论 |

### 动态更新

- **Ingest 时**：初始化影响因子
- **Review 时**：验证通过则增加 0.5
- **被 Synthesis/Concepts 引用时**：增加 1
- **发现错误/过时**：减少 2，标记为待更新

### 查询优先级

LLM 回答问题时，按以下优先级阅读：

1. **Synthesis 页**（最高优先级）
2. **高影响因子 Sources**（> 5）
3. **相关 Concepts**
4. **普通 Sources**
5. **Raw 层**（必要时）

> 这确保模型在有限上下文内优先获取最可靠、最综合的知识。

---

## 项目看板系统 ⭐ 新增

### 全局看板 `projects/_kanban.md`

```markdown
# 项目看板

## 进行中
- [ ] Project Alpha — 图神经网络在分子表示中的应用
  - 进度: 60% | 最近更新: 2026-01-20
  - 下一步: 完成消融实验
- [ ] Project Beta — 因果推断在临床试验中的验证
  - 进度: 30% | 最近更新: 2026-01-18
  - 下一步: 收集数据集

## 待开始
- [ ] Project Gamma — 多模态融合在病理诊断中的探索

## 已完成
- [x] Project Delta — 基线模型搭建
  - 完成日期: 2026-01-10
```

### 项目结构规范

每个项目文件夹包含：

| 文件/文件夹 | 用途 |
|------------|------|
| `README.md` | 项目目标、背景、关键假设 |
| `experiment/` | 按日期的实验记录（`YYYY-MM-DD.md`） |
| `timeline.md` | 实验发展时间线（简短，一行一条） |
| `draft.md` | 灵感、待办实验、临时想法 |

### 实验记录格式

```markdown
# 2026-01-20 — 实验记录

## 今日目标
测试 GNN 层数对分子性质预测的影响

## 实验设计
- 数据集: ZINC
- 模型: GIN, 层数: 2, 4, 6, 8
- 指标: MAE

## 结果
| 层数 | MAE | 训练时间 |
|------|-----|----------|
| 2    | 0.45 | 10min |
| 4    | 0.38 | 15min |
| 6    | 0.36 | 22min |
| 8    | 0.37 | 30min |

## 结论
6 层达到最佳性能，继续增加层数导致过拟合。

## 下一步
- 尝试 dropout 缓解过拟合
- 对比 GCN 与 GIN

## 相关 Wiki
- [[concepts/gnn-over-smoothing]]
- [[sources/zinc-benchmark]]
```

---

## 索引与日志系统

### `wiki/index.md`（内容索引）

- **面向内容**的目录
- 每个页面列出：链接 + 一行摘要 + 影响因子（Sources）
- 按类别组织（Sources、Concepts、Synthesis、Projects）
- LLM 每次摄取时更新
- 查询时 LLM 先读索引找相关页面

### `wiki/log.md`（时间日志）

- **按时间顺序**的仅追加记录
- 记录：Ingest、Query、Emerge、Review、Lint
- 格式约定：`## [2026-04-02] ingest | Article Title`
- 可用简单 unix 工具解析：
  ```bash
  grep "^## \[" log.md | tail -5   # 获取最近5条记录
  ```

---

## 工作流程图

```
                    ┌──────────────┐
                    │  新原始资料    │
                    └──────┬───────┘
                           │
                    ┌──────▼───────┐
                    │   INGEST     │
                    │  初始化影响因子│
                    │  生成 Sources │
                    └──────┬───────┘
                           │
              ┌────────────┼────────────┐
              │            │            │
     ┌────────▼───┐  ┌────▼─────┐  ┌──▼──────────┐
     │ 更新 Sources│  │更新Concepts│  │ 更新索引    │
     │ (新增页面)  │  │(交叉引用)  │  │ 更新日志    │
     └────────┬───┘  └────┬─────┘  └──┬──────────┘
              │            │            │
              └────────────┼────────────┘
                           │
              ┌────────────▼────────────┐
              │      项目实验记录        │
              │  (projects/*/experiment/)│
              └────────────┬────────────┘
                           │
                    ┌──────▼───────┐
                    │   EMERGE     │
                    │  自下而上升华  │
                    │  生成 Synthesis│
                    └──────┬───────┘
                           │
                    ┌──────▼───────┐
                    │   REVIEW     │
                    │  自上而下审查  │
                    │  验证影响因子  │
                    └──────┬───────┘
                           │
                    ┌──────▼───────┐
                    │   QUERY      │
                    │  优先读 Synthesis│
                    │  优先读高影响因子│
                    └──────┬───────┘
                           │
                    ┌──────▼───────┐
                    │ 好的答案写回   │
                    │ wiki 作为新页  │
                    └──────┬───────┘
                           │
                    ┌──────▼───────┐
                    │   LINT       │
                    │  定期健康检查  │
                    │  发现矛盾/孤立 │
                    └──────────────┘
```

---

## 使用示例

### 场景 1：读了一篇新论文

```
用户: 请摄取 raw/papers/mamba-paper.pdf

LumenWiki:
1. 阅读论文，提取要点
2. 创建 wiki/sources/mamba-paper.md（影响因子 = 5）
3. 更新 wiki/concepts/state-space-models.md
4. 更新 wiki/index.md
5. 追加 log.md: "## [2026-01-20] ingest | Mamba: Linear-Time Sequence Modeling"
```

### 场景 2：每周实验总结

```
用户: 请对 Project Alpha 执行 Emerge

LumenWiki:
1. 读取 projects/project-alpha/experiment/ 下本周记录
2. 读取相关 Concepts 和 Sources
3. 生成综合洞察
4. 更新 wiki/synthesis/gnn-molecular-property.md
5. 更新 projects/project-alpha/timeline.md
6. 追加 log.md: "## [2026-01-20] emerge | Project Alpha — GNN 层数实验总结"
```

### 场景 3：月度知识审查

```
用户: 请执行 Review

LumenWiki:
1. 从 Synthesis 层开始，逐层向下审查
2. 验证每个结论的 Sources 支撑
3. 更新 Sources 影响因子（验证通过 +0.5）
4. 标记问题 Sources（影响因子 -2）
5. 生成审查报告
6. 追加 log.md: "## [2026-01-31] review | 月度审查 — 3 个 Sources 待更新"
```

### 场景 4：提问

```
用户: GNN 在分子性质预测中的最新进展是什么？

LumenWiki:
1. 读取 wiki/index.md 找相关页面
2. 优先读取 wiki/synthesis/gnn-molecular-property.md
3. 优先读取高影响因子 Sources（> 5）
4. 综合带引用的答案
```

---

## 为什么 LumenWiki 适合科研人员

| 痛点 | LumenWiki 的解决方案 |
|------|----------------------|
| 读了很多论文但记不住 | Sources 自动提炼，Concepts 建立关联 |
| 实验记录散落在各处 | Projects 文件夹统一管理，experiment/ 按日期归档 |
| 做了实验但忘了为什么 | Emerge 命令自动升华实验记录为知识 |
| 知识库质量无法保证 | Review 命令定期审查，影响因子量化可信度 |
| 查询时模型读了一堆无关内容 | 影响因子 + Synthesis 优先，提升查询效率 |
| 多个项目进度难以跟踪 | 全局看板 + 项目 timeline，一目了然 |
| 灵感随时来随时忘 | draft.md 随时记录，定期整理 |

---

## 扩展建议

### 1. 文献管理集成
- 与 Zotero / Mendeley 同步，自动摄取新文献
- 从 DOI 自动获取元数据和影响因子

### 2. 实验追踪集成
- 与 Weights & Biases / MLflow 同步，自动拉取实验结果
- 实验参数和结果自动写入 experiment/

### 3. 协作模式
- Git 分支管理：每个合作者一个分支，Review 时合并
- PR 式审查：新 Sources 需经过 Review 才能进入主分支

### 4. 可视化
- Obsidian 图谱视图：查看知识网络结构
- 影响因子热力图：直观展示知识库的核心节点
- 项目进度仪表盘：看板 + 甘特图

### 5. 自动化
- GitHub Actions：定时执行 Lint 和 Review
- 邮件/Slack 通知：新论文推荐、审查报告

---

## 技术栈建议

| 组件 | 推荐工具 |
|------|----------|
| 编辑器 | Obsidian（最佳图谱视图）/ VS Code |
| 版本控制 | Git + GitHub |
| 搜索 | qmd（本地混合搜索）/ 自建向量检索 |
| 自动化 | GitHub Actions |
| 可视化 | Obsidian Graph / D3.js |
| 协作 | Git 分支 + PR 审查 |

---

## 致谢

LumenWiki 的设计深受以下思想启发：

- **Andrej Karpathy** 的 [LLM-Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) — 核心理念与架构
- **Vannevar Bush** 的 Memex (1945) — 个人知识存储的愿景
- **Niklas Luhmann** 的 Zettelkasten — 卡片盒笔记法

---

## 许可证

MIT License — 自由使用、修改、分发。

> **欢迎 Star ⭐ 和贡献！** 如果你有任何建议或改进，请提交 Issue 或 PR。
