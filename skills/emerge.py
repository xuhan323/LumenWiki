#!/usr/bin/env python3
"""
LumenWiki Emerge 辅助脚本

收集项目实验记录，关联相关 wiki 页面，为 LLM 的 Emerge 流程提供输入。

用法:
    python emerge.py --project project-alpha                        # 收集本周实验记录
    python emerge.py --project project-alpha --since 2026-01-15     # 收集指定日期之后的记录
    python emerge.py --project project-alpha --all                  # 收集所有实验记录
    python emerge.py --project project-alpha --output report.md     # 输出到文件
"""

import argparse
import re
from pathlib import Path
from datetime import datetime, timedelta
from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class ExperimentRecord:
    date: str
    file_path: Path
    title: str
    goals: str
    results: str
    conclusions: str
    wiki_links: List[str] = field(default_factory=list)


def parse_experiment_file(file_path: Path) -> Optional[ExperimentRecord]:
    """解析单个实验记录文件"""
    try:
        content = file_path.read_text(encoding="utf-8")
    except Exception as e:
        print(f"⚠ 无法读取 {file_path}: {e}")
        return None

    # 提取日期（从文件名或标题）
    date = file_path.stem  # 文件名通常是 YYYY-MM-DD.md
    if not re.match(r"\d{4}-\d{2}-\d{2}", date):
        # 尝试从标题提取
        title_match = re.search(r"# (\d{4}-\d{2}-\d{2})", content)
        date = title_match.group(1) if title_match else "unknown"

    # 提取标题
    title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
    title = title_match.group(1).strip() if title_match else file_path.stem

    # 提取各段落
    goals = extract_section(content, "今日目标")
    results = extract_section(content, "结果")
    conclusions = extract_section(content, "结论")

    # 提取 wiki 链接
    wiki_links = re.findall(r"\[\[([^\]]+)\]\]", content)

    return ExperimentRecord(
        date=date,
        file_path=file_path,
        title=title,
        goals=goals,
        results=results,
        conclusions=conclusions,
        wiki_links=wiki_links,
    )


def extract_section(content: str, section_name: str) -> str:
    """提取 markdown 中指定段落的内容"""
    pattern = rf"##\s+{re.escape(section_name)}\s*\n(.*?)(?=\n##|\Z)"
    match = re.search(pattern, content, re.DOTALL)
    return match.group(1).strip() if match else ""


def collect_experiments(
    project_path: Path,
    since: Optional[str] = None,
    collect_all: bool = False,
) -> List[ExperimentRecord]:
    """收集项目实验记录"""
    experiment_dir = project_path / "experiment"
    if not experiment_dir.exists():
        print(f"⚠ 实验目录不存在: {experiment_dir}")
        return []

    records = []
    today = datetime.now().strftime("%Y-%m-%d")

    # 默认收集本周记录
    if not since and not collect_all:
        today_dt = datetime.now()
        week_start = today_dt - timedelta(days=today_dt.weekday())
        since = week_start.strftime("%Y-%m-%d")

    for md_file in sorted(experiment_dir.glob("*.md")):
        if md_file.name.startswith("."):
            continue

        # 日期过滤
        file_date = md_file.stem
        if since and file_date < since:
            continue

        record = parse_experiment_file(md_file)
        if record:
            records.append(record)

    return records


def collect_related_wiki_pages(
    wiki_path: Path, wiki_links: List[str]
) -> dict:
    """收集实验记录中引用的 wiki 页面信息"""
    related = {"sources": [], "concepts": [], "synthesis": [], "other": []}

    for link in wiki_links:
        # 解析链接类型
        if link.startswith("sources/"):
            page_path = wiki_path / f"{link}.md"
            if page_path.exists():
                related["sources"].append(link)
        elif link.startswith("concepts/"):
            page_path = wiki_path / f"{link}.md"
            if page_path.exists():
                related["concepts"].append(link)
        elif link.startswith("synthesis/"):
            page_path = wiki_path / f"{link}.md"
            if page_path.exists():
                related["synthesis"].append(link)
        else:
            related["other"].append(link)

    return related


def generate_report(
    project_name: str,
    project_path: Path,
    wiki_path: Path,
    records: List[ExperimentRecord],
) -> str:
    """生成 Emerge 辅助报告"""
    lines = [
        f"# Emerge 辅助报告 — {project_name}",
        "",
        f"> 生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M')}",
        f"> 实验记录数: {len(records)}",
        "",
        "---",
        "",
    ]

    if not records:
        lines.append("## ⚠ 未找到实验记录\n")
        lines.append("请检查项目路径和日期范围是否正确。")
        return "\n".join(lines)

    # 收集所有 wiki 链接
    all_links = set()
    for record in records:
        all_links.update(record.wiki_links)

    # 关联的 wiki 页面
    related = collect_related_wiki_pages(wiki_path, list(all_links))

    lines.append("## 关联的 Wiki 页面\n")
    if related["sources"]:
        lines.append("### Sources")
        for s in related["sources"]:
            lines.append(f"- [[{s}]]")
        lines.append("")
    if related["concepts"]:
        lines.append("### Concepts")
        for c in related["concepts"]:
            lines.append(f"- [[{c}]]")
        lines.append("")
    if related["synthesis"]:
        lines.append("### Synthesis")
        for s in related["synthesis"]:
            lines.append(f"- [[{s}]]")
        lines.append("")
    if related["other"]:
        lines.append("### 其他")
        for o in related["other"]:
            lines.append(f"- [[{o}]]")
        lines.append("")

    lines.append("---")
    lines.append("")

    # 实验记录摘要
    lines.append("## 实验记录摘要\n")
    for record in records:
        lines.append(f"### {record.date} — {record.title}\n")
        if record.goals:
            lines.append(f"**目标**: {record.goals[:200]}{'...' if len(record.goals) > 200 else ''}\n")
        if record.conclusions:
            lines.append(f"**结论**: {record.conclusions[:300]}{'...' if len(record.conclusions) > 300 else ''}\n")
        lines.append(f"**文件**: `{record.file_path}`\n")
        lines.append("")

    # 时间线条目建议
    lines.append("---\n")
    lines.append("## 建议的时间线条目\n")
    lines.append("以下是基于实验记录自动生成的时间线条目，可直接追加到 `timeline.md`：\n")
    lines.append("```markdown")
    for record in records:
        # 提取结论的第一行作为摘要
        summary = record.conclusions.split("\n")[0] if record.conclusions else record.title
        lines.append(f"## [{record.date}] {record.title}")
        lines.append(f"- 结论: {summary[:100]}")
        lines.append("")
    lines.append("```")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(
        description="LumenWiki Emerge 辅助脚本 — 收集实验记录，关联 wiki 页面"
    )
    parser.add_argument("--path", default=".", help="LumenWiki 根目录路径")
    parser.add_argument("--project", required=True, help="项目名称（如 project-alpha）")
    parser.add_argument("--since", help="起始日期（YYYY-MM-DD），默认为本周起始")
    parser.add_argument("--all", action="store_true", help="收集所有实验记录")
    parser.add_argument("--output", help="输出到文件（默认打印到终端）")

    args = parser.parse_args()

    base_path = Path(args.path).expanduser().resolve()
    project_path = base_path / "projects" / args.project
    wiki_path = base_path / "wiki"

    if not project_path.exists():
        print(f"错误: 项目目录不存在 {project_path}")
        return

    print(f"🔍 收集项目 '{args.project}' 的实验记录...")

    records = collect_experiments(project_path, since=args.since, collect_all=args.all)
    print(f"📄 找到 {len(records)} 条实验记录")

    report = generate_report(args.project, project_path, wiki_path, records)

    if args.output:
        output_path = Path(args.output)
        output_path.write_text(report, encoding="utf-8")
        print(f"✅ 报告已保存到: {output_path}")
    else:
        print()
        print(report)

    # 提示下一步
    print()
    print("下一步:")
    print(f"  1. 将上述报告提供给你的 LLM Agent")
    print(f"  2. 执行: '请对 {args.project} 执行 Emerge'")
    print(f"  3. LLM 将基于这些记录生成/更新 Synthesis 页")


if __name__ == "__main__":
    main()
