---
title: 银催化剂氧活化MLIP研究-6.26催化组组会
created: 2025-06-26
updated: 2025-06-26
type: source
status: active
reading_status: deep-read
verification_status: unverified
confidence: low
source_type: talk
tags:
  - silver-catalyst
  - MLIP
  - ethylene-epoxidation
  - grand-canonical-MC
  - MD-simulation
  - oxygen-diffusion
  - high-throughput
sources:
  - raw/ima/组会/note-6.26-catalysis-group-meeting.md
ima_media_id: note_5f5d16422411a39c7931cfdc7d7e1a07_7476153728132531
---

## Summary

6.26催化组组会记录，讨论银催化剂在氧气中的表面结构演变、氧扩散机制，以及MLIP在模拟中的应用。涉及多种计算方法的对比、巨正则系综MC/MD混合模拟结果、高通量计算流程搭建等。

## Key Points

1. 14种MLIP模型训练与对比
2. 混合MC/MD方法成功率仅1.7%
3. 表面三层约3万帧达到平衡，深层仍在渗透
4. LLM辅助高通量计算脚本生成
5. 44万金属pass结构数据库

## Limitations

- 纯氧环境，尚未考虑乙烯、氮气、助剂等因素
- MLIP对氧原子团聚现象的预测有偏差
- 模拟时间尺度有限（MC成功率低）
- MD模拟仅6万步，远不够长

## Links

- [[raw/ima/组会/note-6.26-catalysis-group-meeting.md]]

## Open Questions

- 氧扩散何时停止？平衡条件是什么？
- 实验中氧分压如何调控以优化反应？
- 次表层氧对反应活性的影响？
