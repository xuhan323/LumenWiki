---
title: 2025全国高分子学术论文报告会 - 高分子晶体解析与人工晶状体
created: 2025-11-25
updated: 2025-11-25
type: source
status: active
reading_status: deep-read
verification_status: unverified
confidence: medium
source_type: talk
tags:
  - polymer-crystallography
  - genetic-algorithm
  - intraocular-lens
  - MD-simulation
  - glistenings
  - metadynamics
  - free-radical-polymerization
sources:
  - raw/ima/年会记录/note-11.25-年会记录-晶体解析与人工晶状体.md
ima_media_id: note_5f5d16422411a39c7931cfdc7d7e1a07_7398901640342082
---

## Summary

刘欧阳基于遗传算法的高分子晶体结构解析程序开发，以及王衍（华南师范大学）关于人工晶状体"闪烁"现象的分子机制MD模拟研究。

## Key Points

1. 我国缺乏自主高分子晶体结构解析程序
2. 遗传算法解决多参数优化问题（晶胞参数+原子坐标）
3. 人工晶状体"闪烁" = 水分子入侵形成微孔
4. 交联剂工程通过熵-焓平衡设计消除闪烁
5. PEA/PEMA自由基聚合动力学控制链结构

## Details

### 高分子晶体解析难点
- 粉末衍射数据量不足，峰重叠严重
- 需满足：独立衍射峰数 > 3×未知参数数
- 晶胞参数+原子坐标+Debye-Waller因子联合优化
- 需能量计算辅助

### 人工晶状体
- 闪烁机制：水分子入侵→自由能变化→微孔形成
- Meta-MD研究水入侵路径
- BDDA vs EG-DMA交联剂比较
- PEMA链含量更多（动力学优势）

## Limitations

- 遗传算法收敛速度待优化
- 人工晶状体模型与实际产品差异

## Links

- [[raw/ima/年会记录/note-11.25-年会记录-晶体解析与人工晶状体.md]]

## Sources

- [1] Mao, Y. et al., Biomaterials Science, 2022, 10(6), 1515-1522

## Open Questions

- 遗传算法解析程序何时开源？
- 无闪烁材料的实验验证进展？
