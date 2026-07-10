---
title: 2025全国高分子学术论文报告会 - SBR组分/序列构效关系（李云琦）
created: 2025-11-24
updated: 2025-11-24
type: source
status: active
reading_status: deep-read
verification_status: unverified
confidence: medium
source_type: talk
tags:
  - SBR
  - Tg-prediction
  - WGAN
  - PENN
  - kNNMTD
  - rubber
  - transfer-learning
  - physics-informed
sources:
  - raw/ima/年会记录/note-11.24-续-聚合物组分序列结构.md
ima_media_id: note_5f5d16422411a39c7931cfdc7d7e1a07_7398565596898732
---

## Summary

李云琦（中科院长春应化所）关于丁苯橡胶(SBR)组分含量和序列结构对性能影响的全方位ML研究，提出了WGAN-CNN-LSTM、PENN等创新模型，并与中石油合作开发昆仑橡胶大模型。

## Key Points

1. 随机森林在组分含量预测中表现最佳，BCUT2D_MRHI与Tg正相关
2. WGAN-GP数据增强提升小样本预测效果
3. WGAN-CNN-LSTM融合局部与长程序列结构
4. PENN物理信息嵌入：Yeh本构方程+神经网络
5. 两阶段迁移学习：模拟→实验（仅需15条实验曲线）
6. 昆仑橡胶大模型入选国资委首批AI战略性场景

## Details

### 技术方法对比
| 方法 | 输入 | 核心创新 |
|------|------|----------|
| 随机森林 | 组分含量+210维RDKit描述符 | 方差阈值+Pearson特征选择 |
| WGAN-CNN-LSTM | K-mer+GloVe序列编码 | WGAN数据增强+CNN-LSTM融合 |
| PENN | 组分+应变条件 | Yeh本构方程嵌入 |
| LSTM-MLP + XGB | 模拟应力应变曲线 | 两阶段迁移微调 |

### PENN核心价值
- 解决了传统神经网络"黑箱化"问题
- 物理约束+数据驱动融合
- 有限样本下保持高精度
- 实现"性能到结构"逆向设计

## Limitations

- 模型仅针对SBR单一体系
- WGAN生成数据的物理真实性待验证
- 迁移学习仅3种SSBR牌号

## Links

- [[raw/ima/年会记录/note-11.24-续-聚合物组分序列结构.md]]

## Sources

- [1] raw/ima/年会记录/note-11.24-续-聚合物组分序列结构.md

## Open Questions

- PENN能否推广到其他聚合物体系？
- 昆仑橡胶大模型的公开状态？
