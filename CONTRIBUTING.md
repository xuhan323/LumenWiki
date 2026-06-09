# Contributing to LumenWiki

感谢你对 LumenWiki 的关注！我们欢迎各种形式的贡献。

## 如何贡献

### 报告 Bug

- 使用 GitHub Issues 提交 Bug 报告
- 描述问题现象、复现步骤、期望行为
- 附上相关环境信息（Python 版本、操作系统、LLM 型号）

### 提出功能建议

- 使用 GitHub Issues 提交 Feature Request
- 描述功能的使用场景和价值
- 如果可能，提供初步的设计方案

### 提交代码

1. Fork 本仓库
2. 创建 feature 分支：`git checkout -b feature/my-feature`
3. 编写代码并添加必要的测试
4. 提交：`git commit -m "feat: add my feature"`
5. 推送：`git push origin feature/my-feature`
6. 创建 Pull Request

### 改进文档

- 文档同样欢迎 PR
- 修改后请确保 Markdown 格式正确
- 中英文混排时注意空格规范

## 代码规范

### Python

- 遵循 PEP 8 风格指南
- 使用类型标注（type hints）
- 函数和类需要有 docstring
- 新增脚本需要有 `argparse` 命令行接口

### Markdown

- 使用中文标点
- 代码块标注语言（如 ` ```python `）
- 表格对齐

### 提示词（Prompts）

- 提示词文件放在 `schemas/prompts/` 目录
- 遵循现有的格式：角色 → 任务 → 步骤 → 注意事项
- 使用 Markdown 格式

## PR 规范

- PR 标题使用中文或英文均可
- 描述清楚改动的目的和内容
- 一个 PR 只做一件事
- 确保 CI（如有）通过

## Commit Message 格式

建议使用 [Conventional Commits](https://www.conventionalcommits.org/)：

```
<type>: <description>

[optional body]
```

类型包括：`feat`（新功能）、`fix`（修复）、`docs`（文档）、`refactor`（重构）、`chore`（杂务）。

## 许可证

贡献的代码将遵循项目的 [MIT 许可证](LICENSE)。提交 PR 即表示你同意你的贡献以 MIT 许可证发布。
