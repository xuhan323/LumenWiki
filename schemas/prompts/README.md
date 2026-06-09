# Agent 提示词 (Prompt Templates)

本目录包含 LumenWiki 五大命令的详细提示词模板。每个文件定义了 Agent 的角色、任务流程、输出格式和注意事项。

## 文件说明

| 文件 | 对应命令 | 用途 |
|------|----------|------|
| [ingest.md](ingest.md) | Ingest | 摄取新文献，生成 Sources 页，更新索引与影响因子 |
| [query.md](query.md) | Query | 回答用户问题，按影响因子优先级读取知识 |
| [emerge.md](emerge.md) | Emerge | 自下而上，将实验记录升华为 Synthesis |
| [review.md](review.md) | Review | 自上而下，逐层审查知识质量 |
| [lint.md](lint.md) | Lint | 知识库健康检查：死链、矛盾、孤立页面等 |

## 使用方式

这些提示词可以：

1. **直接使用** — 将对应文件的内容作为 LLM 对话的开头指令
2. **组合使用** — 在 `LUMENWIKI.md` 的基础上，按需追加特定命令的提示词
3. **自定义修改** — 根据你的知识库特点调整提示词中的模板和格式要求

## 配置示例

以 Claude 为例，在 `.claude/CLAUDE.md` 中：

```markdown
请遵循 schemas/LUMENWIKI.md 中的系统协议。

当前任务: 摄取文献
请同时参考 schemas/prompts/ingest.md 中的详细流程。
```
