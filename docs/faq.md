# 常见问题 (FAQ)

## 基础知识

### Q: LumenWiki 和 Obsidian/Notion 有什么区别？

**A:** 
- **Obsidian/Notion** 是静态知识管理工具，需要手动整理和关联
- **LumenWiki** 是 LLM 驱动的动态知识库，Agent 自动维护交叉引用、检测矛盾、升华实验记录
- LumenWiki 专为科研人员设计，包含项目驱动的工作空间和影响因子系统

### Q: 我的数据安全吗？

**A:** 
- 所有数据以 Markdown 文件存储在本地
- 可以选择不上传任何内容到云端
- Git 版本控制可以部署在私有仓库
- LLM 调用可以选择本地模型（如 Ollama）

### Q: 需要编程技能吗？

**A:** 
- 基础使用：不需要，通过自然语言与 LLM 交互
- 高级使用：需要基本的 Python 和 Git 知识
- 所有工具脚本都有详细注释

## 使用问题

### Q: 如何开始？

**A:**
```bash
# 1. 克隆仓库
git clone https://github.com/your-username/lumenwiki.git

# 2. 初始化你的知识库
python skills/init_vault.py --path ~/LumenWiki

# 3. 配置 LLM Agent（将 schemas/LUMENWIKI.md 作为系统提示词）

# 4. 开始摄取文献
```

### Q: 一个项目应该多大？

**A:** 
- 建议一个项目对应一个**可交付成果**（一篇论文、一个实验阶段）
- 如果项目太大，可以拆分为子项目
- 如果项目太小，可以合并到相关大项目中

### Q: 实验记录应该多详细？

**A:** 
- **必须包含**: 目标、方法、结果、结论
- **建议包含**: 失败记录、意外发现、参数设置
- **可选**: 详细代码、数据可视化
- 原则是:**足够让未来的你（或 LLM）理解实验**

### Q: 影响因子怎么算？

**A:**
```
个人影响因子 = 初始来源权重 + 引用次数 × 0.5 + 验证加成 - 错误惩罚

初始值:
- 顶会论文: 5.0
- 期刊论文: 7.5
- 预印本: 1.5
- 博客: 0.5
- 书籍: 2.5

动态更新:
- Review 验证通过: +0.5
- 被 Synthesis 引用: +1.0
- 发现错误: -2.0
```

## 技术问题

### Q: 可以用什么 LLM？

**A:** 
- **推荐**: Claude (Anthropic)、GPT-4 (OpenAI)
- **本地**: Llama 3、Mistral（通过 Ollama）
- **注意**: 需要支持长上下文（建议 100k+ tokens）

### Q: 知识库大了会慢吗？

**A:** 
- **< 100 Sources**: index.md 足够，无需额外搜索
- **100-500 Sources**: 建议使用 qmd 混合搜索
- **> 500 Sources**: 考虑向量检索 + 分层索引

### Q: 如何备份？

**A:**
```bash
# Git 备份
git remote add backup git@github.com:your-username/private-lumenwiki.git
git push backup main

# 或者本地备份
cp -r ~/LumenWiki ~/Backups/LumenWiki-$(date +%Y%m%d)
```

## 进阶问题

### Q: 可以多人协作吗？

**A:** 
- 可以，使用 Git 分支管理
- 每个合作者一个分支
- Review 时合并到 main
- 建议定期执行 Review 解决冲突

### Q: 如何集成 Zotero？

**A:** 
```bash
# 导出 Zotero 库为 Markdown
# 使用 Zotero 的 Better BibTeX 插件
# 将导出的文件放入 raw/papers/
# 批量 Ingest
```

### Q: 可以自动化吗？

**A:** 
```bash
# GitHub Actions 示例
# .github/workflows/lint.yml
name: Weekly Lint
on:
  schedule:
    - cron: '0 0 * * 0'  # 每周日
jobs:
  lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Run Lint
        run: python skills/lint.py
```

## 故障排除

### Q: LLM 不遵循 LUMENWIKI.md 的指令？

**A:** 
- 确保 LUMENWIKI.md 被正确加载为系统提示词
- 检查文件路径是否正确
- 尝试在对话开始时明确引用: "请遵循 LUMENWIKI.md 中的规则"

### Q: 实验记录格式混乱？

**A:** 
- 使用模板: `templates/experiment-template.md`
- 让 LLM 在 Emerge 时标准化格式
- 定期 Lint 检查格式问题

### Q: 影响因子计算错误？

**A:** 
```bash
# 手动更新
python skills/impact_factor.py --update source-name --verified

# 查看统计报告
python skills/impact_factor.py --report
```

## 贡献

### Q: 如何贡献代码？

**A:** 
1. Fork 仓库
2. 创建 feature 分支
3. 提交 PR
4. 描述你的改进

### Q: 有路线图吗？

**A:** 
- [ ] Web 界面
- [ ] 多模态支持（图片、音频）
- [ ] 协作功能增强
- [ ] 更多 LLM 提供商支持
- [ ] 移动端支持

## 更多帮助

- 查看 `docs/architecture.md` 了解系统架构
- 查看 `docs/workflow.md` 了解详细工作流
- 提交 Issue 到 GitHub
- 加入社区讨论
