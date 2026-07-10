---
title: 2025全国高分子学术论文报告会 - Day1 (11.26)
created: 2025-11-26
updated: 2025-11-26
type: source
status: active
reading_status: deep-read
verification_status: unverified
confidence: medium
source_type: talk
tags:
  - polymer
  - machine-learning
  - coarse-graining
  - MolCLIP
  - DiffCG
  - OOD-prediction
  - polyimide
sources:
  - raw/ima/年会记录/note-11.26-高分子年会-day1.md
ima_media_id: note_5f5d16422411a39c7931cfdc7d7e1a07_7399262044304760
---

## Summary

2025年11月26日全国高分子学术论文报告会的两个重量级报告：鲁济豹（中科院深圳先进院）的MolCLIP对比学习模型用于聚合物OOD性能预测，以及吴正浩（西交利物浦）的可微分粗粒化(DiffCG)方法。

## Key Points

1. **MolCLIP**：多尺度时空关联信息对比学习模型，实现聚合物OOD数据准确预测
2. **Takens延时嵌入定理**用于填补分子结构-宏观性质之间的尺度空缺
3. **DiffCG**：可微分粗粒化实现多目标优化+自动微分，提高精度和可迁移性
4. 聚苯乙烯粗粒化模型在400K-600K范围内实现温度可迁移

## Details

### MolCLIP核心创新
- 将Takens延时嵌入定理引入聚合物表示学习
- 低维短时序列包含高维长时序列信息
- 聚酰亚胺Tg预测：Sim MAE=19.91°C, Exp MAE=17.16°C
- OOD预测偏差约20°C，基本实现OOD数据的准确预测

### DiffCG技术路线
- AutoDiff优化 → 多目标优化 → 自动微分CG能量方程
- 可微分轨迹重加权方法
- LAMMPS+JAX框架集成
- 温度依赖势函数：linear和power-law两种形式

## Limitations

- 高分子离群点多，泛化性差
- 机器学习势函数可能难以有效应用于软物质
- 粗粒化缺乏可迁移性仍是难题

## Links

- [[raw/ima/年会记录/note-11.26-高分子年会-day1.md]]
- 相关概念: [[concept-coarse-graining]], [[concept-OOD-prediction]]

## Sources

- [1] raw/ima/年会记录/note-11.26-高分子年会-day1.md — 鲁济豹、吴正浩会议报告笔记
- [2] Wu Z. et al., Journal of Chemical Physics 2023
- [3] Wu Z. et al., JCTC 2024

## Open Questions

- DiffCG能否应用于实际高分子体系（不止聚苯乙烯）？
- MolCLIP对OOD的"基本实现"有多大实用价值？
