---
title: 2025全国高分子学术论文报告会 - 嵌段共聚物AI辅助研究（李卫华）
created: 2025-11-24
updated: 2025-11-24
type: source
status: active
reading_status: deep-read
verification_status: unverified
confidence: medium
source_type: talk
tags:
  - block-copolymer
  - SCFT
  - phase-separation
  - CNN
  - GAN
  - machine-learning
  - soft-matter
sources:
  - raw/ima/年会记录/note-11.24-年会内容-嵌段共聚物AI.md
ima_media_id: note_5f5d16422411a39c7931cfdc7d7e1a07_7398518448728959
---

## Summary

李卫华（复旦大学）关于AI辅助嵌段共聚物相分离研究的系统报告，涵盖SCFT加速算法、CNN结构识别、GAN新结构搜索，以及多位学者关于软物质动力学ML、ML势函数、语言驱动材料发现的最新进展。

## Key Points

1. SCFT计算通过低频模型初始化从30min加速到2min
2. CNN+FFT低通滤波自动识别23种有序结构
3. GAN发现新型网络结构
4. 蒋滢：香农熵计算快慢动力学区域
5. 江剑：多尺度等变神经网络降低ML势数据需求
6. 于曦：EAG经验增强RAG用于材料发现

## Details

### AI辅助BCP研究路线
- SCFT计算 → 结构识别(CNN) → 结构搜索(GAN) → 设计原则建立
- 链结构/组成 → 自组装结构 → 分相材料性能

### 各方向进展
- 软物质动力学ML：涨落信息→隐藏物理机制
- ML势函数：短程高阶、长程低阶提升效率
- 语言驱动：RAG+LLM，EAG迭代循环

## Limitations

- SCFT仍为平均场近似
- CNN识别依赖训练数据标注
- EAG-RAG本质上仍是RAG技术

## Links

- [[raw/ima/年会记录/note-11.24-年会内容-嵌段共聚物AI.md]]

## Sources

- [1] Qiang & Li, Macromolecules 2020, 53, 9943
- [2] Dong et al., ACS Macro Lett. 2023, 12, 401
- [3] Dong et al., ACS Macro Lett. 2024, 13, 987
- [4] Chen et al., PNAS 2023, 120, e2308698120
- [5] Xu, Dong & Li, Macromolecules 2024, 57, 1869

## Open Questions

- GAN发现的网络结构能否实验合成？
- 语言驱动方法与传统RAG的本质区别？
