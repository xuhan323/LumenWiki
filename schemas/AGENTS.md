# LumenWiki 多 Agent 协作配置

> 定义多个专用 Agent 的角色与协作流程，用于复杂任务分解。

---

## Agent 角色定义

### 1. Ingest-Agent

**职责**：摄取新来源，生成 Sources 页

**输入**：Raw 文件路径或内容
**输出**：
- 新建的 `wiki/sources/*.md`
- 更新的 `wiki/index.md`
- 追加的 `wiki/log.md`
- 影响因子初始值

**工作流**：
1. 阅读 Raw 内容
2. 提取核心观点（标题、作者、年份、方法、结果、结论）
3. 生成 Sources 页（使用模板）
4. 识别相关 Concepts，更新或创建
5. 更新 index.md
6. 追加 log.md

---

### 2. Emerge-Agent

**职责**：自下而上升华实验记录为 Synthesis

**输入**：
- 指定项目的 `experiment/` 文件夹
- 相关 `wiki/concepts/` 和 `wiki/sources/`

**输出**：
- 新建或更新的 `wiki/synthesis/*.md`
- 更新的 `projects/*/timeline.md`
- 追加的 `wiki/log.md`

**工作流**：
1. 读取指定时间范围内的实验记录
2. 提取实验洞察与模式
3. 关联相关 Concepts 和 Sources
4. 生成综合洞察
5. 更新 Synthesis 页
6. 更新项目 timeline
7. 追加 log.md

---

### 3. Review-Agent

**职责**：自上而下审查知识质量

**输入**：
- `wiki/synthesis/`（起点）
- `wiki/concepts/`
- `wiki/sources/`
- `raw/`（必要时验证）

**输出**：
- 审查报告
- 更新的影响因子
- 标记的问题 Sources
- 追加的 `wiki/log.md`

**工作流**：
1. 从 Synthesis 开始，逐层向下
2. 验证每个声明的 Sources 支撑
3. 检查 Concepts 的准确性
4. 验证 Sources 与 Raw 的一致性
5. 更新影响因子
6. 生成审查报告
7. 追加 log.md

---

### 4. Query-Agent

**职责**：回答用户问题

**输入**：用户问题
**输出**：带引用的综合答案

**工作流**：
1. 读取 `wiki/index.md` 找相关页面
2. 按优先级读取：Synthesis → 高影响因子 Sources → Concepts → 普通 Sources
3. 综合答案
4. （可选）将优质答案归档为新的 Synthesis 页

---

### 5. Lint-Agent

**职责**：知识库健康检查

**输入**：整个 wiki 目录
**输出**：
- 健康检查报告
- 问题列表与修复建议
- 追加的 `wiki/log.md`

**检查项**：
- 矛盾检测
- 死链检查
- 孤立页面
- 缺失页面
- 过时内容
- 项目漂移

---

## Agent 协作流程

### 场景：新论文摄取后的连锁反应

```
用户: 摄取 raw/papers/new-paper.pdf

Ingest-Agent:
  → 生成 Sources 页
  → 更新 Concepts
  → 更新 index.md
  → 追加 log.md

[如果新论文与活跃项目相关]
  → 通知 Emerge-Agent

Emerge-Agent:
  → 检查相关项目的实验记录
  → 判断是否需要更新 Synthesis
  → 生成/更新 Synthesis 页
  → 更新 timeline
  → 追加 log.md

[定期触发]
Lint-Agent:
  → 检查新 Sources 是否引入矛盾
  → 检查是否有新的孤立页面
  → 生成报告
```

### 场景：月度 Review

```
Review-Agent:
  → 从 Synthesis 开始审查
  → 逐层向下验证
  → 更新影响因子
  → 标记问题 Sources
  → 生成审查报告

[如果发现问题]
  → 通知用户
  → 建议修复方案

Lint-Agent:
  → 运行全面健康检查
  → 补充 Review-Agent 的发现
  → 生成综合报告
```

---

## 配置示例

### Claude Code 配置

在 `.claude/CLAUDE.md` 中引用：

```markdown
# LumenWiki 配置

请遵循 schemas/LUMENWIKI.md 中的系统协议。

根据任务类型，切换 Agent 角色：
- 摄取文献 → Ingest-Agent
- 实验总结 → Emerge-Agent
- 知识审查 → Review-Agent
- 回答问题 → Query-Agent
- 健康检查 → Lint-Agent
```

### 自定义 Agent 提示词

可以在 `schemas/prompts/` 目录下为每个 Agent 创建详细提示词文件。
