---
title: 2025全国高分子学术论文报告会 - 林嘉平AI高分子设计专题
created: 2025-11-23
updated: 2025-11-23
type: source
status: active
reading_status: deep-read
verification_status: unverified
confidence: medium
source_type: talk
tags:
  - polymer
  - AI-design
  - epoxy-resin
  - CPI
  - organic-photovoltaics
  - PSI-resin
  - machine-learning
  - high-throughput-screening
sources:
  - raw/ima/年会记录/note-11.23-年会内容.md
ima_media_id: note_5f5d16422411a39c7931cfdc7d7e1a07_7398182652754453
---

## Summary

林嘉平（华东理工大学）关于AI赋能高分子材料设计的完整报告，涵盖环氧树脂、有机光电材料、PSI树脂和CPI的AI设计方法，以及多位其他学者的相关研究。

## Key Points

1. 高分子AI设计进入第四范式，但复杂度远超金属/无机材料
2. 环氧树脂ML预测：R²达0.73-0.84，24万虚拟候选筛选
3. 主动学习进一步优化配方
4. PSI树脂已通过航天院所验证和定型
5. 陆庆华：数据库是卡脖子环节

## Details

### AI高分子设计流程
- 数据库构建（数字化表示是难点）
- AI预訓練模型训练 → 特征工程 → ML建模
- 筛选设计 → 理论与实验验证

### 环氧树脂性能预测
- GCN + 门控机制 + 注意力机制降维
- 高斯过程回归
- 数据库：508种分子，1524条数据
- 模量R²=0.81, MAE=0.49GPa

### 各方向进展
- OPV：强化学习智能体设计
- CPI：生成模型设计（折叠屏应用）
- PSI：已应用于航天八院型号产品

## Limitations

- 数据集规模偏小（508种分子）
- 高分子多级结构使特征提取极为复杂
- 数据库质量"卡脖子"

## Links

- [[raw/ima/年会记录/note-11.23-年会内容.md]]

## Sources

- [1] Chem. Sci. 2023, 14, 10203
- [2] Chem. Mater. 2024, 36, 12034
- [3] Compos. Sci. Technol. 2024, 248, 110455
- [4] ACS Appl. Mater. Interfaces 2020, 12, 27587
- [5] JACS 2024, 146, 24832-24841

## Open Questions

- "AI plus Polymers"平台如何公开可用？
- 24万虚拟候选中有多少通过实验验证？
