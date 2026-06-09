#!/usr/bin/env python3
"""
LumenWiki 看板管理工具

用法:
    python kanban.py --list                          # 列出所有项目
    python kanban.py --add "Project Name" --status ongoing  # 添加新项目
    python kanban.py --update "Project Name" --progress 60   # 更新进度
    python kanban.py --move "Project Name" --to completed    # 移动项目状态
"""

import argparse
import re
from pathlib import Path
from dataclasses import dataclass
from typing import List, Optional
from datetime import datetime


@dataclass
class Project:
    name: str
    status: str  # ongoing, pending, completed, paused
    progress: int
    last_updated: str
    next_step: str


STATUS_MAP = {
    "ongoing": "进行中 🟡",
    "pending": "待开始 ⚪",
    "completed": "已完成 🟢",
    "paused": "暂停/搁置 🔴",
}

STATUS_EMOJI = {
    "ongoing": "🟡",
    "pending": "⚪",
    "completed": "🟢",
    "paused": "🔴",
}


def parse_kanban(kanban_path: Path) -> List[Project]:
    """解析看板文件"""
    projects = []
    
    if not kanban_path.exists():
        return projects
    
    content = kanban_path.read_text(encoding="utf-8")
    
    # 解析进行中项目（兼容旧格式 `Name — desc` 和当前生成器的 `Name` 格式）
    pattern = r'- \[([ x])\] (.+?)(?: — .+?)?\n\s+- 进度: (\d+)% \| 最近更新: ([\d-]+)\n\s+- 下一步: (.+?)(?=\n|$)'
    for match in re.finditer(pattern, content):
        checked, name, progress, updated, next_step = match.groups()
        status = "completed" if checked == "x" else "ongoing"
        projects.append(Project(
            name=name.strip(),
            status=status,
            progress=int(progress),
            last_updated=updated,
            next_step=next_step.strip()
        ))
    
    return projects


def generate_kanban(projects: List[Project]) -> str:
    """生成看板文件内容"""
    lines = [
        "# 项目看板",
        "",
        "> 全局项目进度监控。每个项目包含：进度百分比、最近更新日期、下一步行动。",
        "",
        "---",
        "",
    ]
    
    # 按状态分组
    status_order = ["ongoing", "pending", "completed", "paused"]
    
    for status in status_order:
        status_projects = [p for p in projects if p.status == status]
        lines.append(f"## {STATUS_MAP[status]}")
        lines.append("")
        
        if status_projects:
            for p in status_projects:
                check = "x" if status == "completed" else " "
                lines.append(f"- [{check}] {p.name}")
                lines.append(f"  - 进度: {p.progress}% | 最近更新: {p.last_updated}")
                lines.append(f"  - 下一步: {p.next_step}")
        else:
            lines.append("*(暂无)*")
        
        lines.append("")
    
    # 统计
    lines.append("---")
    lines.append("")
    lines.append("## 快速统计")
    lines.append("")
    for status in status_order:
        count = len([p for p in projects if p.status == status])
        lines.append(f"- {STATUS_MAP[status]}: {count}")
    
    lines.append("")
    
    return "\n".join(lines)


def add_project(kanban_path: Path, name: str, status: str = "pending", progress: int = 0, next_step: str = ""):
    """添加新项目"""
    projects = parse_kanban(kanban_path)
    
    # 检查是否已存在
    if any(p.name == name for p in projects):
        print(f"⚠ 项目 '{name}' 已存在")
        return
    
    today = datetime.now().strftime("%Y-%m-%d")
    
    projects.append(Project(
        name=name,
        status=status,
        progress=progress,
        last_updated=today,
        next_step=next_step or "待定义"
    ))
    
    kanban_path.write_text(generate_kanban(projects), encoding="utf-8")
    print(f"✓ 添加项目: {name} ({STATUS_MAP[status]})")


def update_project(kanban_path: Path, name: str, progress: Optional[int] = None, next_step: Optional[str] = None):
    """更新项目信息"""
    projects = parse_kanban(kanban_path)
    
    for p in projects:
        if p.name == name:
            if progress is not None:
                p.progress = progress
            if next_step is not None:
                p.next_step = next_step
            p.last_updated = datetime.now().strftime("%Y-%m-%d")
            
            kanban_path.write_text(generate_kanban(projects), encoding="utf-8")
            print(f"✓ 更新项目: {name}")
            print(f"  进度: {p.progress}%")
            print(f"  下一步: {p.next_step}")
            return
    
    print(f"⚠ 未找到项目: {name}")


def move_project(kanban_path: Path, name: str, new_status: str):
    """移动项目到新的状态"""
    projects = parse_kanban(kanban_path)
    
    for p in projects:
        if p.name == name:
            old_status = p.status
            p.status = new_status
            p.last_updated = datetime.now().strftime("%Y-%m-%d")
            
            if new_status == "completed":
                p.progress = 100
            
            kanban_path.write_text(generate_kanban(projects), encoding="utf-8")
            print(f"✓ 移动项目: {name}")
            print(f"  {STATUS_MAP[old_status]} → {STATUS_MAP[new_status]}")
            return
    
    print(f"⚠ 未找到项目: {name}")


def list_projects(kanban_path: Path):
    """列出所有项目"""
    projects = parse_kanban(kanban_path)
    
    if not projects:
        print("暂无项目")
        return
    
    print(f"{'状态':<6} {'名称':<30} {'进度':<6} {'最近更新':<12} {'下一步':<20}")
    print("-" * 80)
    
    for p in projects:
        emoji = STATUS_EMOJI.get(p.status, "⚪")
        print(f"{emoji:<6} {p.name:<30} {p.progress:<6}% {p.last_updated:<12} {p.next_step:<20}")


def create_project_structure(base_path: Path, name: str):
    """创建项目目录结构"""
    project_path = base_path / "projects" / name.lower().replace(" ", "-")
    project_path.mkdir(parents=True, exist_ok=True)
    
    # README.md
    readme = project_path / "README.md"
    readme.write_text(f"""# {name}

## 目标
*(描述项目目标)*

## 背景
*(研究背景与动机)*

## 关键假设
- 假设1
- 假设2

## 方法
*(研究方法概述)*

## 预期成果
*(预期产出)*
""", encoding="utf-8")
    
    # experiment 目录
    (project_path / "experiment").mkdir(exist_ok=True)
    (project_path / "experiment" / ".gitkeep").touch()
    
    # timeline.md
    timeline = project_path / "timeline.md"
    timeline.write_text("""# 项目时间线

> 简短记录实验发展过程，一行一条。

## [YYYY-MM-DD] 项目启动
- 目标: ...
- 初始假设: ...
""", encoding="utf-8")
    
    # draft.md
    draft = project_path / "draft.md"
    draft.write_text("""# 灵感与待办

> 随时记录灵感和预备要做的实验。

## 灵感
- [ ] 想法1: ...

## 待办实验
- [ ] 实验1: ...

## 问题
- 问题1: ...
""", encoding="utf-8")
    
    print(f"✓ 创建项目结构: {project_path}")


def main():
    parser = argparse.ArgumentParser(description="LumenWiki 看板管理工具")
    parser.add_argument("--path", default=".", help="LumenWiki 根目录路径")
    parser.add_argument("--list", action="store_true", help="列出所有项目")
    parser.add_argument("--add", help="添加新项目")
    parser.add_argument("--status", default="pending", choices=["ongoing", "pending", "completed", "paused"], help="项目状态")
    parser.add_argument("--progress", type=int, default=0, help="项目进度 (0-100)")
    parser.add_argument("--next", default="", help="下一步行动")
    parser.add_argument("--update", help="更新指定项目")
    parser.add_argument("--move", help="移动项目到新的状态")
    parser.add_argument("--to", choices=["ongoing", "pending", "completed", "paused"], help="目标状态")
    parser.add_argument("--create-structure", action="store_true", help="创建项目目录结构")
    
    args = parser.parse_args()
    
    base_path = Path(args.path).expanduser().resolve()
    kanban_path = base_path / "projects" / "_kanban.md"
    
    # 确保看板文件存在
    if not kanban_path.exists():
        kanban_path.parent.mkdir(parents=True, exist_ok=True)
        kanban_path.write_text(generate_kanban([]), encoding="utf-8")
    
    if args.list:
        list_projects(kanban_path)
    elif args.add:
        add_project(kanban_path, args.add, args.status, args.progress, args.next)
        if args.create_structure:
            create_project_structure(base_path, args.add)
    elif args.update:
        update_project(kanban_path, args.update, args.progress, args.next or None)
    elif args.move and args.to:
        move_project(kanban_path, args.move, args.to)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
