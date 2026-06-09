---
title: "Attention Is All You Need"
authors: ["Vaswani, A.", "Shazeer, N.", "Parmar, N.", "Uszkoreit, J.", "Jones, L.", "Gomez, A. N.", "Kaiser, Ł.", "Polosukhin, I."]
year: 2017
venue: "NeurIPS"
doi: "10.48550/arXiv.1706.03762"
type: "top_conference"
impact_factor_initial: 5.0
---

> **示例文件** — 展示 Ingest 命令生成的典型 Sources 页结构。包含 YAML frontmatter 元数据、核心内容提炼、影响因子和个人评价。`[[wiki-link]]` 语法兼容 Obsidian，用于交叉引用。

# Attention Is All You Need

## 核心贡献
- 提出了 Transformer 架构，完全基于注意力机制，无需 RNN 或 CNN
- 引入了多头自注意力（Multi-Head Self-Attention）机制
- 在机器翻译任务上取得了 SOTA 结果，同时训练速度显著提升

## 方法
- **编码器-解码器架构**: 6 层编码器 + 6 层解码器
- **多头自注意力**: 并行计算多个注意力头，捕捉不同子空间的信息
- **位置编码**: 使用正弦/余弦函数注入位置信息
- **残差连接与层归一化**: 稳定深层网络训练

## 关键结果
- WMT 2014 英德翻译: BLEU 28.4 (SOTA)
- WMT 2014 英法翻译: BLEU 41.8 (SOTA)
- 训练时间: 8 个 P100 GPU，12 小时（远快于同期模型）

## 结论
- 注意力机制足以处理序列建模任务
- 并行化能力使 Transformer 在大规模数据上具有显著优势
- 为后续预训练语言模型（BERT、GPT 等）奠定了基础

## 个人评价
- **优点**: 架构简洁优雅，并行化能力强，影响深远
- **缺点**: 对长序列的内存复杂度为 O(n²)，后续工作（如 Linear Attention、State Space Models）试图解决
- **与我研究的相关性**: 高 — 我的项目涉及序列建模，Transformer 是基线模型

## 相关概念
- [[concepts/attention-mechanism]]
- [[concepts/transformer-architecture]]
- [[concepts/positional-encoding]]
- [[concepts/multi-head-attention]]

## 引用来源
- 原始文件: [[raw/papers/attention-is-all-you-need.pdf]]
