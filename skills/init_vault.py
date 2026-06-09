#!/usr/bin/env python3
"""
LumenWiki 初始化脚本

用法:
    python init_vault.py --name "MyResearch" --path ~/LumenWiki
    python init_vault.py --path ~/LumenWiki  # 使用默认名称
"""

import argparse
import os
import shutil
from pathlib import Path


def create_directory_structure(base_path: Path):
    """创建 LumenWiki 目录结构"""
    directories = [
        "raw/papers",
        "raw/articles",
        "raw/books",
        "raw/talks",
        "raw/assets",
        "wiki/sources",
        "wiki/concepts",
        "wiki/synthesis",
        "projects",
    ]
    
    for dir_path in directories:
        (base_path / dir_path).mkdir(parents=True, exist_ok=True)
        # 添加 .gitkeep 以便空目录能被 git 追踪
        gitkeep = base_path / dir_path / ".gitkeep"
        gitkeep.touch(exist_ok=True)
    
    print(f"✓ 创建目录结构: {base_path}")


def create_index_md(base_path: Path):
    """创建 wiki/index.md"""
    content = """# LumenWiki 索引

> 本文件由 LLM 自动维护。每次 Ingest、Emerge 或 Review 后更新。

---

## Sources（来源摘要）

> 按个人影响因子降序排列

| 来源 | 影响因子 | 摘要 | 日期 |
|------|---------|------|------|
| *(待添加)* | — | — | — |

---

## Concepts（概念页）

| 概念 | 关联 Sources 数 | 摘要 | 最后更新 |
|------|----------------|------|----------|
| *(待添加)* | — | — | — |

---

## Synthesis（综合页）

| 综合页 | 关联 Concepts 数 | 摘要 | 最后更新 |
|--------|-----------------|------|----------|
| *(待添加)* | — | — | — |

---

## Projects（项目）

| 项目 | 状态 | 进度 | 最近更新 |
|------|------|------|----------|
| *(待添加)* | — | — | — |

---

## 统计

- **Sources 总数**: 0
- **Concepts 总数**: 0
- **Synthesis 总数**: 0
- **Projects 总数**: 0
- **平均影响因子**: —
"""
    
    index_path = base_path / "wiki" / "index.md"
    index_path.write_text(content, encoding="utf-8")
    print(f"✓ 创建: {index_path}")


def create_log_md(base_path: Path):
    """创建 wiki/log.md"""
    from datetime import datetime
    today = datetime.now().strftime("%Y-%m-%d")
    
    content = f"""# LumenWiki 日志

> 按时间顺序的仅追加记录。格式: `## [YYYY-MM-DD] command | description`

---

## [{today}] init | LumenWiki 初始化

- 创建知识库结构
- 建立 Sources → Concepts → Synthesis 层级
- 配置五大命令: Ingest, Query, Emerge, Review, Lint
- 启用个人影响因子系统
- 建立项目工作空间与全局看板

---
"""
    
    log_path = base_path / "wiki" / "log.md"
    log_path.write_text(content, encoding="utf-8")
    print(f"✓ 创建: {log_path}")


def create_overview_md(base_path: Path):
    """创建 wiki/overview.md"""
    content = """# LumenWiki 综合总览

> 本页由 LLM 在 Emerge 或 Review 时更新，反映当前知识库的整体状态与研究洞察。

---

## 当前研究主题

*(待添加)*

## 关键洞察

*(待添加)*

## 活跃项目

*(待添加)*

## 待解决问题

*(待添加)*

## 知识缺口

*(待添加)*
"""
    
    overview_path = base_path / "wiki" / "overview.md"
    overview_path.write_text(content, encoding="utf-8")
    print(f"✓ 创建: {overview_path}")


def create_kanban_md(base_path: Path):
    """创建 projects/_kanban.md"""
    content = """# 项目看板

> 全局项目进度监控。每个项目包含：进度百分比、最近更新日期、下一步行动。

---

## 进行中 🟡

*(待添加)*

## 待开始 ⚪

*(待添加)*

## 已完成 🟢

*(待添加)*

## 暂停/搁置 🔴

*(待添加)*

---

## 快速统计

- 进行中: 0
- 待开始: 0
- 已完成: 0
- 暂停: 0
"""
    
    kanban_path = base_path / "projects" / "_kanban.md"
    kanban_path.write_text(content, encoding="utf-8")
    print(f"✓ 创建: {kanban_path}")


def create_gitignore(base_path: Path):
    """创建 .gitignore"""
    content = """# OS
.DS_Store
Thumbs.db

# Editor
.vscode/
.idea/
*.swp
*.swo

# Obsidian
.obsidian/workspace.json
.obsidian/workspace-mobile.json
.obsidian/cache

# Temporary files
*.tmp
*.temp

# Large files (optional - uncomment if needed)
# raw/**/*.pdf
# raw/**/*.png
# raw/**/*.jpg
"""
    
    gitignore_path = base_path / ".gitignore"
    gitignore_path.write_text(content, encoding="utf-8")
    print(f"✓ 创建: {gitignore_path}")


def copy_schema(base_path: Path, schema_source: Path):
    """复制 LUMENWIKI.md 到知识库根目录"""
    target = base_path / "LUMENWIKI.md"
    if schema_source.exists():
        shutil.copy2(schema_source, target)
        print(f"✓ 复制: {target}")
    else:
        print(f"⚠ 警告: 未找到 schema 文件 {schema_source}")
        print(f"  请手动复制 schemas/LUMENWIKI.md 到 {target}")


def init_git(base_path: Path):
    """初始化 git 仓库"""
    os.chdir(base_path)
    os.system("git init")
    os.system("git add -A")
    os.system('git commit -m "init: LumenWiki knowledge base"')
    print(f"✓ 初始化 git 仓库")


def main():
    # 默认 schema 路径：相对于本脚本所在目录的上级 schemas/LUMENWIKI.md
    default_schema = Path(__file__).resolve().parent.parent / "schemas" / "LUMENWIKI.md"
    
    parser = argparse.ArgumentParser(description="初始化 LumenWiki 知识库")
    parser.add_argument("--name", default="LumenWiki", help="知识库名称")
    parser.add_argument("--path", required=True, help="知识库路径")
    parser.add_argument("--schema", default=str(default_schema), help="schema 文件路径（默认相对于脚本位置）")
    parser.add_argument("--no-git", action="store_true", help="不初始化 git")
    
    args = parser.parse_args()
    
    base_path = Path(args.path).expanduser().resolve()
    schema_source = Path(args.schema).expanduser().resolve()
    
    print(f"🚀 初始化 LumenWiki: {args.name}")
    print(f"📁 路径: {base_path}")
    print()
    
    # 创建目录结构
    create_directory_structure(base_path)
    
    # 创建核心文件
    create_index_md(base_path)
    create_log_md(base_path)
    create_overview_md(base_path)
    create_kanban_md(base_path)
    create_gitignore(base_path)
    
    # 复制 schema
    copy_schema(base_path, schema_source)
    
    # 初始化 git
    if not args.no_git:
        init_git(base_path)
    
    print()
    print(f"✅ LumenWiki '{args.name}' 初始化完成!")
    print()
    print("下一步:")
    print(f"  1. 配置 LLM Agent: 将 {base_path}/LUMENWIKI.md 作为系统提示词")
    print(f"  2. 开始摄取: 将文献放入 {base_path}/raw/")
    print(f"  3. 创建项目: 在 {base_path}/projects/ 下新建文件夹")
    print()


if __name__ == "__main__":
    main()
