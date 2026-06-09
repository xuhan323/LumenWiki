#!/usr/bin/env python3
"""
LumenWiki 个人影响因子计算工具

用法:
    python impact_factor.py --list                    # 列出所有 Sources 影响因子
    python impact_factor.py --update source-name      # 更新指定 Sources 影响因子
    python impact_factor.py --recalculate             # 重新计算所有影响因子
    python impact_factor.py --top 10                  # 显示影响因子最高的 10 个 Sources
"""

import argparse
import re
from pathlib import Path
from dataclasses import dataclass
from typing import List, Optional


@dataclass
class Source:
    name: str
    path: Path
    impact_factor: float
    citations: int
    venue_type: str
    year: Optional[int] = None


IMPACT_FACTOR_INITIAL = {
    "top_conference": 5.0,   # NeurIPS, ICML, ICLR, etc.
    "journal": 7.5,          # Nature, Science, Cell, etc.
    "preprint": 1.5,         # arXiv
    "blog": 0.5,             # Blog posts, tutorials
    "book": 2.5,             # Books
    "unknown": 1.0,          # Default
}


def parse_frontmatter(content: str) -> dict:
    """解析 markdown 文件的 YAML frontmatter"""
    if not content.startswith("---"):
        return {}
    
    try:
        _, frontmatter, _ = content.split("---", 2)
        data = {}
        for line in frontmatter.strip().split("\n"):
            if ":" in line:
                key, value = line.split(":", 1)
                key = key.strip()
                value = value.strip().strip('"').strip("'")
                
                # 尝试转换为数字
                try:
                    value = float(value)
                except ValueError:
                    pass
                
                data[key] = value
        return data
    except ValueError:
        return {}


def extract_citations(content: str) -> int:
    """从内容中提取被引用次数（通过 [[links]] 计数）"""
    # 简单统计 wiki 链接数量作为引用次数的代理
    links = re.findall(r'\[\[([^\]]+)\]\]', content)
    return len(links)


def calculate_impact_factor(initial: float, citations: int, verified: bool = False, errors: int = 0) -> float:
    """
    计算个人影响因子

    公式: 初始来源权重 + 引用次数 * 0.5 + 验证加成 - 错误惩罚
    """
    impact = initial
    impact += citations * 0.5
    
    if verified:
        impact += 0.5
    
    impact -= errors * 2
    
    # 限制在合理范围
    return max(0, min(20, impact))


def scan_sources(wiki_path: Path) -> List[Source]:
    """扫描所有 Sources 文件"""
    sources = []
    sources_dir = wiki_path / "sources"
    
    if not sources_dir.exists():
        return sources
    
    for md_file in sources_dir.glob("*.md"):
        content = md_file.read_text(encoding="utf-8")
        frontmatter = parse_frontmatter(content)
        
        name = md_file.stem
        initial = frontmatter.get("impact_factor_initial", IMPACT_FACTOR_INITIAL["unknown"])
        venue_type = frontmatter.get("type", "unknown")
        year = frontmatter.get("year")
        citations = extract_citations(content)
        
        # 计算当前影响因子
        impact = calculate_impact_factor(initial, citations)
        
        sources.append(Source(
            name=name,
            path=md_file,
            impact_factor=impact,
            citations=citations,
            venue_type=venue_type,
            year=int(year) if year else None
        ))
    
    return sorted(sources, key=lambda s: s.impact_factor, reverse=True)


def list_sources(sources: List[Source]):
    """列出所有 Sources"""
    print(f"{'排名':<4} {'名称':<40} {'影响因子':<8} {'引用数':<6} {'类型':<15}")
    print("-" * 80)
    
    for i, source in enumerate(sources, 1):
        print(f"{i:<4} {source.name:<40} {source.impact_factor:<8.1f} {source.citations:<6} {source.venue_type:<15}")


def show_top(sources: List[Source], n: int):
    """显示影响因子最高的 n 个 Sources"""
    print(f"🏆 影响因子 TOP {n}")
    print()
    list_sources(sources[:n])


def update_source(source_path: Path, verified: bool = False, errors: int = 0):
    """更新单个 Sources 的影响因子"""
    content = source_path.read_text(encoding="utf-8")
    frontmatter = parse_frontmatter(content)
    
    initial = frontmatter.get("impact_factor_initial", IMPACT_FACTOR_INITIAL["unknown"])
    citations = extract_citations(content)
    
    new_impact = calculate_impact_factor(initial, citations, verified, errors)
    
    print(f"更新: {source_path.name}")
    print(f"  初始值: {initial}")
    print(f"  引用数: {citations}")
    print(f"  验证: {'通过' if verified else '未验证'}")
    print(f"  错误数: {errors}")
    print(f"  新影响因子: {new_impact:.1f}")


def generate_report(wiki_path: Path) -> dict:
    """生成影响因子统计报告"""
    sources = scan_sources(wiki_path)
    
    if not sources:
        return {
            "total": 0,
            "average": 0,
            "highest": 0,
            "lowest": 0,
            "median": 0,
        }
    
    impacts = [s.impact_factor for s in sources]
    
    return {
        "total": len(sources),
        "average": sum(impacts) / len(impacts),
        "highest": max(impacts),
        "lowest": min(impacts),
        "median": sorted(impacts)[len(impacts) // 2],
    }


def main():
    parser = argparse.ArgumentParser(description="LumenWiki 影响因子工具")
    parser.add_argument("--wiki", default=".", help="wiki 目录路径")
    parser.add_argument("--list", action="store_true", help="列出所有 Sources")
    parser.add_argument("--top", type=int, help="显示影响因子最高的 N 个")
    parser.add_argument("--update", help="更新指定 Sources 的影响因子")
    parser.add_argument("--verified", action="store_true", help="标记为已验证")
    parser.add_argument("--errors", type=int, default=0, help="错误数量")
    parser.add_argument("--report", action="store_true", help="生成统计报告")
    
    args = parser.parse_args()
    
    wiki_path = Path(args.wiki).expanduser().resolve()
    
    if not wiki_path.exists():
        print(f"错误: 路径不存在 {wiki_path}")
        return
    
    sources = scan_sources(wiki_path)
    
    if args.list:
        list_sources(sources)
    elif args.top:
        show_top(sources, args.top)
    elif args.update:
        source_path = wiki_path / "sources" / f"{args.update}.md"
        if source_path.exists():
            update_source(source_path, args.verified, args.errors)
        else:
            print(f"错误: 未找到 Sources {args.update}")
    elif args.report:
        report = generate_report(wiki_path)
        print("📊 影响因子统计报告")
        print(f"  Sources 总数: {report['total']}")
        print(f"  平均影响因子: {report['average']:.2f}")
        print(f"  最高影响因子: {report['highest']:.2f}")
        print(f"  最低影响因子: {report['lowest']:.2f}")
        print(f"  中位数影响因子: {report['median']:.2f}")
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
