# LumenWiki 工作流详解

## 日常研究工作流

### 早晨：查看看板与计划

```bash
# 查看项目进度
python skills/kanban.py --list

# 查看今日待办（在 Obsidian 中打开）
open projects/project-alpha/draft.md
```

### 上午：阅读文献 → Ingest

```
1. 将新论文放入 raw/papers/
2. 对 LLM 说: "请摄取 raw/papers/new-paper.pdf"
3. LLM 自动:
   - 阅读论文
   - 创建 wiki/sources/new-paper.md
   - 更新相关 Concepts
   - 更新 wiki/index.md
   - 追加 wiki/log.md
```

### 下午：实验 → 记录

```
1. 在 projects/project-alpha/experiment/ 下创建 YYYY-MM-DD.md
2. 记录实验设计、结果、结论
3. 关联相关 Wiki 页面
```

### 周末：Emerge → 升华

```
对 LLM 说: "请对 Project Alpha 执行 Emerge"

LLM 自动:
1. 读取本周实验记录
2. 关联 Concepts 和 Sources
3. 生成/更新 Synthesis 页
4. 更新 timeline.md
5. 追加 log.md
```

### 月末：Review → 审查

```
对 LLM 说: "请执行 Review"

LLM 自动:
1. 从 Synthesis 开始逐层审查
2. 验证 Sources 准确性
3. 更新影响因子
4. 生成审查报告
5. 追加 log.md
```

## 项目生命周期

### 1. 项目启动

```bash
# 创建新项目
python skills/kanban.py --add "Project Gamma" --status pending --next "文献调研"

# 这会创建:
# projects/project-gamma/
# ├── README.md
# ├── experiment/
# ├── timeline.md
# └── draft.md
```

### 2. 项目进行中

```
- 每日: 在 experiment/ 下记录实验
- 随时: 在 draft.md 中记录灵感
- 每周: 执行 Emerge，更新 Synthesis
- 需要时: 摄取相关文献
```

### 3. 项目里程碑

```bash
# 更新进度
python skills/kanban.py --update "Project Gamma" --progress 50 --next "完成实验"
```

### 4. 项目完成

```bash
# 移动项目到已完成
python skills/kanban.py --move "Project Gamma" --to completed

# 最终 Emerge，生成项目总结 Synthesis
```

## 知识库维护工作流

### 每周维护

```
1. Lint 检查: "请执行 Lint"
2. 查看 log.md 了解本周活动
3. 更新看板进度
```

### 每月维护

```
1. Review: "请执行 Review"
2. 检查影响因子分布
   python skills/impact_factor.py --report
3. 清理孤立页面
4. 更新项目状态
```

### 每季度维护

```
1. 深度 Review（包括 Raw 抽样验证）
2. 评估知识库结构是否需要调整
3. 归档已完成项目的实验记录
4. 备份知识库
```

## 协作工作流（多人）

### 分支管理

```bash
# 每个合作者一个分支
git checkout -b researcher-name

# 在自己的分支上工作
# - 摄取文献
# - 记录实验
# - 执行 Emerge

# 定期合并到 main
git checkout main
git merge researcher-name

# Review 时合并
```

### PR 审查

```
1. 创建 PR: "添加 Project Delta 实验记录"
2. Review-Agent 自动检查:
   - 实验记录格式
   - 影响因子计算
   - 交叉引用完整性
3. 人工审查:
   - 实验结论是否合理
   - 是否遗漏重要信息
4. 合并
```

## 典型场景

### 场景 1：开始新研究方向

```
1. 创建新项目: kanban.py --add "New Direction"
2. 文献调研: 批量 Ingest 相关论文
3. 建立 Concepts: 让 LLM 创建核心概念页
4. 记录初步想法: 在 draft.md 中
5. 设计实验: 在 README.md 中明确目标
```

### 场景 2：撰写论文

```
1. Query: "总结我在 X 方向的所有工作"
2. LLM 读取相关 Synthesis 和 Sources
3. 生成论文大纲
4. 逐节撰写，引用 wiki 中的 Sources
5. Review: 确保引用准确
```

### 场景 3：准备组会报告

```
1. Query: "生成 Project Alpha 的进展报告"
2. LLM 读取 experiment/ 和 Synthesis
3. 生成 Markdown 报告
4. 转换为幻灯片（Marp 格式）
```

### 场景 4：复现实验失败

```
1. 查看 experiment/ 下的记录
2. Query: "我之前在 X 实验中的参数设置是什么？"
3. LLM 读取相关实验记录
4. 对比当前设置与历史记录
```
