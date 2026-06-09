#!/usr/bin/env python3
"""
LumenWiki Lint 健康检查脚本

检查知识库的结构完整性、链接有效性和内容健康度。

用法:
    python lint.py                           # 完整检查
    python lint.py --wiki-only               # 只检查 wiki 目录
    python lint.py --projects-only           # 只检查项目目录
    python lint.py --output report.md        # 输出到文件
    python lint.py --fix                     # 自动修复可修复的问题
"""

import argparse
import re
from pathlib import Path
from dataclasses import dataclass, field
from typing import List, Set, Dict, Optional
from datetime import datetime


@dataclass
class Issue:
    severity: str  # error, warning, info
    category: str  # dead_link, orphan, missing, anomaly, drift
    message: str
    file_path: Optional[Path] = None
    line_number: Optional[int] = None


@dataclass
class LintReport:
    timestamp: str
    issues: List[Issue] = field(default_factory=list)
    stats: Dict[str, int] = field(default_factory=dict)


def extract_wiki_links(content: str) -> List[tuple]:
    """提取所有 [[wiki-link]] 及其行号"""
    links = []
    for i, line in enumerate(content.split("\n"), 1):
        for match in re.finditer(r"\[\[([^\]]+)\]\]", line):
            links.append((match.group(1), i))
    return links


def resolve_link(base_path: Path, link: str, source_file: Path) -> Optional[Path]:
    """解析 wiki-link 到实际文件路径"""
    # 处理相对路径
    if link.startswith("raw/"):
        return base_path / link
    elif link.startswith("wiki/"):
        return base_path / link
    elif link.startswith("projects/"):
        return base_path / link
    else:
        # 尝试相对于 wiki 目录
        wiki_path = base_path / "wiki" / f"{link}.md"
        if wiki_path.exists():
            return wiki_path
        # 尝试相对于源文件所在目录
        relative_path = source_file.parent / f"{link}.md"
        if relative_path.exists():
            return relative_path
        return base_path / "wiki" / f"{link}.md"


def check_dead_links(base_path: Path, md_files: List[Path]) -> List[Issue]:
    """检查死链：链接指向不存在的文件"""
    issues = []
    for md_file in md_files:
        try:
            content = md_file.read_text(encoding="utf-8")
        except Exception:
            continue

        links = extract_wiki_links(content)
        for link, line_num in links:
            # 跳过纯锚点链接
            if link.startswith("#"):
                continue
            # 跳过外部链接
            if link.startswith("http://") or link.startswith("https://"):
                continue

            target = resolve_link(base_path, link, md_file)
            if target and not target.exists():
                # 检查是否有 .md 后缀
                if not target.name.endswith(".md"):
                    target_with_md = target.with_suffix(".md")
                    if not target_with_md.exists():
                        issues.append(Issue(
                            severity="error",
                            category="dead_link",
                            message=f"死链: [[{link}]] → 目标不存在",
                            file_path=md_file,
                            line_number=line_num,
                        ))
                else:
                    issues.append(Issue(
                        severity="error",
                        category="dead_link",
                        message=f"死链: [[{link}]] → 目标不存在",
                        file_path=md_file,
                        line_number=line_num,
                    ))

    return issues


def check_orphan_pages(
    base_path: Path, md_files: List[Path], all_links: Set[str]
) -> List[Issue]:
    """检查孤立页面：没有入站链接的页面"""
    issues = []
    # 排除的文件（导航页面等）
    excluded = {"index.md", "log.md", "overview.md", "LUMENWIKI.md", "AGENTS.md"}

    for md_file in md_files:
        rel_path = md_file.relative_to(base_path)
        # 跳过排除的文件
        if md_file.name in excluded:
            continue
        # 跳过 projects/ 下的 README.md、timeline.md、draft.md
        if "projects/" in str(rel_path) and md_file.name in {
            "README.md", "timeline.md", "draft.md"
        }:
            continue

        # 检查是否有其他文件链接到此页面
        # 构建可能的链接形式
        stem = md_file.stem
        rel_no_ext = str(rel_path).replace(".md", "")
        wiki_rel = rel_no_ext.replace("wiki/", "", 1)

        found = False
        for link in all_links:
            if (
                link == rel_no_ext
                or link == wiki_rel
                or link == stem
                or link == rel_path.name.replace(".md", "")
            ):
                found = True
                break

        if not found:
            issues.append(Issue(
                severity="warning",
                category="orphan",
                message=f"孤立页面: 无入站链接",
                file_path=md_file,
            ))

    return issues


def check_missing_pages(
    base_path: Path, all_links: Set[str], existing_pages: Set[str]
) -> List[Issue]:
    """检查缺失页面：被引用但尚未创建的页面"""
    issues = []
    # 排除的链接模式
    excluded_prefixes = {"raw/", "http://", "https://", "#"}

    for link in all_links:
        if any(link.startswith(prefix) for prefix in excluded_prefixes):
            continue

        # 检查页面是否存在
        rel_no_ext = link.replace(".md", "")
        if rel_no_ext not in existing_pages:
            # 也检查 wiki/ 前缀
            wiki_rel = f"wiki/{rel_no_ext}".replace("wiki/wiki/", "wiki/")
            if wiki_rel not in existing_pages:
                issues.append(Issue(
                    severity="warning",
                    category="missing",
                    message=f"缺失页面: [[{link}]] 被引用但未创建",
                ))

    return issues


def check_impact_factor_anomalies(wiki_path: Path) -> List[Issue]:
    """检查影响因子异常"""
    issues = []
    sources_dir = wiki_path / "sources"
    if not sources_dir.exists():
        return issues

    for md_file in sources_dir.glob("*.md"):
        try:
            content = md_file.read_text(encoding="utf-8")
        except Exception:
            continue

        # 提取影响因子初始值
        match = re.search(r"impact_factor_initial:\s*(\d+\.?\d*)", content)
        if match:
            value = float(match.group(1))
            if value > 20:
                issues.append(Issue(
                    severity="warning",
                    category="anomaly",
                    message=f"影响因子异常高: {value}（最大建议值 20）",
                    file_path=md_file,
                ))
            elif value < 0:
                issues.append(Issue(
                    severity="error",
                    category="anomaly",
                    message=f"影响因子为负数: {value}",
                    file_path=md_file,
                ))

    return issues


def check_project_drift(base_path: Path) -> List[Issue]:
    """检查项目漂移：项目目标与实验记录的一致性"""
    issues = []
    projects_dir = base_path / "projects"
    if not projects_dir.exists():
        return issues

    for project_dir in projects_dir.iterdir():
        if not project_dir.is_dir() or project_dir.name.startswith("_"):
            continue

        readme_path = project_dir / "README.md"
        experiment_dir = project_dir / "experiment"

        # 检查项目是否有 README
        if not readme_path.exists():
            issues.append(Issue(
                severity="warning",
                category="drift",
                message=f"项目缺少 README.md",
                file_path=project_dir,
            ))

        # 检查项目是否有实验记录
        if experiment_dir.exists():
            experiment_files = list(experiment_dir.glob("*.md"))
            if not experiment_files:
                issues.append(Issue(
                    severity="info",
                    category="drift",
                    message=f"项目目录存在但无实验记录",
                    file_path=project_dir,
                ))

        # 检查 timeline.md 是否存在
        timeline_path = project_dir / "timeline.md"
        if not timeline_path.exists():
            issues.append(Issue(
                severity="info",
                category="drift",
                message=f"项目缺少 timeline.md",
                file_path=project_dir,
            ))

    return issues


def check_index_consistency(wiki_path: Path) -> List[Issue]:
    """检查 index.md 与实际文件的一致性"""
    issues = []
    index_path = wiki_path / "index.md"
    if not index_path.exists():
        issues.append(Issue(
            severity="warning",
            category="missing",
            message="缺少 wiki/index.md",
        ))
        return issues

    try:
        index_content = index_path.read_text(encoding="utf-8")
    except Exception:
        return issues

    # 提取 index.md 中引用的页面
    index_links = re.findall(r"\[\[([^\]]+)\]\]", index_content)
    for link in index_links:
        if link.startswith("raw/") or link.startswith("http"):
            continue
        target = wiki_path.parent / f"{link}.md"
        if not target.exists():
            issues.append(Issue(
                severity="warning",
                category="dead_link",
                message=f"index.md 引用的页面不存在: [[{link}]]",
                file_path=index_path,
            ))

    return issues


def collect_all_md_files(base_path: Path) -> List[Path]:
    """收集所有 markdown 文件"""
    md_files = []
    for md_file in base_path.rglob("*.md"):
        # 跳过隐藏目录
        if any(part.startswith(".") for part in md_file.relative_to(base_path).parts):
            continue
        md_files.append(md_file)
    return md_files


def collect_all_links(md_files: List[Path]) -> Set[str]:
    """收集所有 wiki-links"""
    all_links = set()
    for md_file in md_files:
        try:
            content = md_file.read_text(encoding="utf-8")
            links = extract_wiki_links(content)
            for link, _ in links:
                if not link.startswith(("http://", "https://", "#")):
                    all_links.add(link)
        except Exception:
            continue
    return all_links


def collect_existing_pages(base_path: Path, md_files: List[Path]) -> Set[str]:
    """收集所有已存在的页面标识"""
    pages = set()
    for md_file in md_files:
        rel = md_file.relative_to(base_path)
        # 添加多种可能的标识形式
        no_ext = str(rel).replace(".md", "")
        pages.add(no_ext)
        pages.add(md_file.stem)
        if no_ext.startswith("wiki/"):
            pages.add(no_ext[5:])  # 去掉 wiki/ 前缀
    return pages


def generate_report(report: LintReport, base_path: Path) -> str:
    """生成 Lint 报告"""
    lines = [
        "# Lint 报告",
        "",
        f"> 生成时间: {report.timestamp}",
        "",
        "---",
        "",
    ]

    # 统计
    error_count = sum(1 for i in report.issues if i.severity == "error")
    warning_count = sum(1 for i in report.issues if i.severity == "warning")
    info_count = sum(1 for i in report.issues if i.severity == "info")

    if error_count == 0 and warning_count == 0:
        lines.append("## ✅ 总体健康度: 良好\n")
    elif error_count == 0:
        lines.append("## ⚠️ 总体健康度: 有警告\n")
    else:
        lines.append("## ❌ 总体健康度: 需要修复\n")

    lines.append(f"- 🔴 错误: {error_count}")
    lines.append(f"- 🟡 警告: {warning_count}")
    lines.append(f"- 🔵 提示: {info_count}")
    lines.append("")

    if not report.issues:
        lines.append("未发现问题。知识库状态良好！")
        return "\n".join(lines)

    # 按类别分组
    categories = {
        "dead_link": ("🔗 死链", []),
        "orphan": ("🏝️ 孤立页面", []),
        "missing": ("📭 缺失页面", []),
        "anomaly": ("📊 影响因子异常", []),
        "drift": ("🧭 项目漂移", []),
    }

    for issue in report.issues:
        if issue.category in categories:
            categories[issue.category][1].append(issue)

    lines.append("---\n")

    for cat_key, (cat_name, cat_issues) in categories.items():
        if not cat_issues:
            continue

        lines.append(f"## {cat_name} ({len(cat_issues)})\n")

        for issue in cat_issues:
            severity_icon = {"error": "🔴", "warning": "🟡", "info": "🔵"}.get(
                issue.severity, "⚪"
            )
            file_info = ""
            if issue.file_path:
                try:
                    rel_path = issue.file_path.relative_to(base_path)
                    file_info = f" `{rel_path}`"
                except ValueError:
                    file_info = f" `{issue.file_path}`"
            line_info = f" (行 {issue.line_number})" if issue.line_number else ""

            lines.append(f"- {severity_icon} {issue.message}{file_info}{line_info}")

        lines.append("")

    # 统计信息
    if report.stats:
        lines.append("---\n")
        lines.append("## 📈 知识库统计\n")
        for key, value in report.stats.items():
            lines.append(f"- **{key}**: {value}")
        lines.append("")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(
        description="LumenWiki Lint 健康检查脚本"
    )
    parser.add_argument("--path", default=".", help="LumenWiki 根目录路径")
    parser.add_argument("--wiki-only", action="store_true", help="只检查 wiki 目录")
    parser.add_argument("--projects-only", action="store_true", help="只检查项目目录")
    parser.add_argument("--output", help="输出到文件（默认打印到终端）")
    parser.add_argument(
        "--fix", action="store_true", help="自动修复可修复的问题（暂不支持）"
    )

    args = parser.parse_args()

    base_path = Path(args.path).expanduser().resolve()
    wiki_path = base_path / "wiki"

    if not base_path.exists():
        print(f"错误: 路径不存在 {base_path}")
        return

    print(f"🔍 开始 Lint 检查: {base_path}")
    print()

    report = LintReport(timestamp=datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

    # 收集文件
    if args.wiki_only:
        md_files = [f for f in collect_all_md_files(base_path) if "wiki/" in str(f)]
    elif args.projects_only:
        md_files = [f for f in collect_all_md_files(base_path) if "projects/" in str(f)]
    else:
        md_files = collect_all_md_files(base_path)

    print(f"📄 找到 {len(md_files)} 个 markdown 文件")

    # 收集链接和页面
    all_links = collect_all_links(md_files)
    existing_pages = collect_existing_pages(base_path, md_files)

    print(f"🔗 找到 {len(all_links)} 个 wiki-links")

    # 执行检查
    print()
    print("执行检查...")

    # 1. 死链检查
    dead_links = check_dead_links(base_path, md_files)
    report.issues.extend(dead_links)
    if dead_links:
        print(f"  ❌ 死链: {len(dead_links)}")

    # 2. 孤立页面检查
    orphans = check_orphan_pages(base_path, md_files, all_links)
    report.issues.extend(orphans)
    if orphans:
        print(f"  ⚠️  孤立页面: {len(orphans)}")

    # 3. 缺失页面检查
    missing = check_missing_pages(base_path, all_links, existing_pages)
    report.issues.extend(missing)
    if missing:
        print(f"  📭 缺失页面: {len(missing)}")

    # 4. 影响因子异常检查
    if wiki_path.exists():
        anomalies = check_impact_factor_anomalies(wiki_path)
        report.issues.extend(anomalies)
        if anomalies:
            print(f"  📊 影响因子异常: {len(anomalies)}")

    # 5. 项目漂移检查
    drifts = check_project_drift(base_path)
    report.issues.extend(drifts)
    if drifts:
        print(f"  🧭 项目漂移: {len(drifts)}")

    # 6. Index 一致性检查
    if wiki_path.exists():
        index_issues = check_index_consistency(wiki_path)
        report.issues.extend(index_issues)
        if index_issues:
            print(f"  📋 Index 问题: {len(index_issues)}")

    # 统计信息
    sources_count = len(list((wiki_path / "sources").glob("*.md"))) if (wiki_path / "sources").exists() else 0
    concepts_count = len(list((wiki_path / "concepts").glob("*.md"))) if (wiki_path / "concepts").exists() else 0
    synthesis_count = len(list((wiki_path / "synthesis").glob("*.md"))) if (wiki_path / "synthesis").exists() else 0
    projects_dir = base_path / "projects"
    projects_count = len([d for d in projects_dir.iterdir() if d.is_dir() and not d.name.startswith("_")]) if projects_dir.exists() else 0

    report.stats = {
        "Sources 总数": sources_count,
        "Concepts 总数": concepts_count,
        "Synthesis 总数": synthesis_count,
        "Projects 总数": projects_count,
    }

    # 生成报告
    print()
    report_text = generate_report(report, base_path)

    if args.output:
        output_path = Path(args.output)
        output_path.write_text(report_text, encoding="utf-8")
        print(f"✅ 报告已保存到: {output_path}")
    else:
        print(report_text)

    # 总结
    error_count = sum(1 for i in report.issues if i.severity == "error")
    if error_count > 0:
        print(f"\n❌ 发现 {error_count} 个错误，建议修复后再发布。")
    else:
        print(f"\n✅ 未发现严重错误。")


if __name__ == "__main__":
    main()
