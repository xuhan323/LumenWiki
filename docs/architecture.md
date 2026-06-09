# LumenWiki 架构设计文档

## 系统架构

```
┌─────────────────────────────────────────────────────────────┐
│                      用户界面层                               │
│         (Obsidian / VS Code / CLI / Web)                    │
├─────────────────────────────────────────────────────────────┤
│                      Agent 层                                 │
│    Ingest-Agent  Emerge-Agent  Review-Agent  Query-Agent    │
│         ↓              ↓             ↓            ↓         │
├─────────────────────────────────────────────────────────────┤
│                      知识库层                                 │
│  ┌─────────┐  ┌─────────┐  ┌─────────┐  ┌─────────┐       │
│  │   Raw   │→│ Sources │→│ Concepts│→│Synthesis│       │
│  └─────────┘  └─────────┘  └─────────┘  └─────────┘       │
│       ↑                                              ↑      │
│  ┌─────────┐                                  ┌─────────┐  │
│  │Projects │                                  │  Index  │  │
│  │(实验记录)│                                  │(内容索引)│  │
│  └─────────┘                                  └─────────┘  │
├─────────────────────────────────────────────────────────────┤
│                      工具层                                   │
│    init_vault.py  impact_factor.py  kanban.py  lint.py      │
├─────────────────────────────────────────────────────────────┤
│                      存储层                                   │
│              Markdown 文件 + Git 版本控制                    │
└─────────────────────────────────────────────────────────────┘
```

## 数据流

### 1. 文献摄取流

```
Raw (PDF/网页) 
    → Ingest-Agent 阅读
    → 生成 Sources 页
    → 更新/创建 Concepts
    → 更新 Index
    → 记录 Log
```

### 2. 实验升华流

```
Projects/experiment/
    → Emerge-Agent 读取
    → 关联 Concepts + Sources
    → 生成/更新 Synthesis
    → 更新 Timeline
    → 记录 Log
```

### 3. 知识审查流

```
Synthesis (起点)
    → Review-Agent 验证
    → Concepts 审查
    → Sources 审查
    → Raw 抽样验证
    → 更新影响因子
    → 生成报告
    → 记录 Log
```

### 4. 查询回答流

```
用户问题
    → Query-Agent 分析
    → 读取 Index 找相关页
    → 按优先级读取: Synthesis → 高IF Sources → Concepts
    → 综合答案
    → (可选) 归档为 Synthesis
```

## 模块说明

### 知识库模块

| 模块 | 职责 | 文件位置 |
|------|------|----------|
| Raw | 存储原始资料 | `raw/` |
| Sources | 文献摘要与影响因子 | `wiki/sources/` |
| Concepts | 跨文献概念综述 | `wiki/concepts/` |
| Synthesis | 综合洞察 | `wiki/synthesis/` |
| Projects | 实验记录与项目跟踪 | `projects/` |
| Index | 内容索引 | `wiki/index.md` |
| Log | 时间日志 | `wiki/log.md` |

### Agent 模块

| Agent | 职责 | 触发条件 |
|-------|------|----------|
| Ingest-Agent | 摄取文献 | 新文献到达 |
| Emerge-Agent | 升华实验记录 | 每周/阶段结束 |
| Review-Agent | 审查知识质量 | 每月/手动 |
| Query-Agent | 回答问题 | 用户提问 |
| Lint-Agent | 健康检查 | 定期/手动 |

### 工具模块

| 工具 | 功能 | 用法 |
|------|------|------|
| init_vault.py | 初始化知识库 | `python init_vault.py --path ~/LumenWiki` |
| impact_factor.py | 影响因子管理 | `python impact_factor.py --top 10` |
| kanban.py | 看板管理 | `python kanban.py --add "Project"` |

## 设计原则

1. **编译一次，持续更新** — 知识编译后保持最新
2. **LLM 拥有 wiki 层** — 你几乎不写 wiki，LLM 写并维护
3. **来源不可变** — raw 层是事实来源，永远不修改
4. **答案回写** — 好的查询答案归档回 wiki
5. **维护成本趋近于零** — LLM 不厌倦簿记
6. **项目驱动** — 实验记录驱动知识升华
7. **质量闭环** — Review 确保知识可信度
8. **影响因子导向** — 优先使用高可信度知识

## 扩展点

### 1. 搜索增强
- 当前: index.md 文件索引
- 扩展: qmd 混合搜索、向量检索

### 2. 可视化
- 当前: Obsidian 图谱
- 扩展: D3.js 知识网络、影响因子热力图

### 3. 自动化
- 当前: Python 脚本
- 扩展: GitHub Actions、定时任务

### 4. 协作
- 当前: Git 分支
- 扩展: PR 审查、多人协作模式
