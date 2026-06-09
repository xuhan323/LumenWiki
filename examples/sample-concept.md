# 注意力机制 (Attention Mechanism)

> **示例文件** — 展示 Concept 页的典型结构。包含概念定义、变体分类、关联 Sources 表格和交叉引用。`[[wiki-link]]` 语法兼容 Obsidian。

> 一种让模型在处理序列时动态关注不同位置的技术，是 Transformer 架构的核心组件。

## 定义

注意力机制允许模型在处理每个位置时，**动态地**关注输入序列的不同部分，而不是像 RNN 那样按顺序处理。

## 核心思想

```
Query × Key^T → Softmax → 权重 × Value → 输出
```

## 变体

### 1. 自注意力 (Self-Attention)
- Query、Key、Value 来自同一序列
- 捕捉序列内部的关系
- 例: Transformer 中的多头自注意力

### 2. 交叉注意力 (Cross-Attention)
- Query 来自一个序列，Key/Value 来自另一个序列
- 用于编码器-解码器架构
- 例: 机器翻译中解码器关注编码器输出

### 3. 稀疏注意力 (Sparse Attention)
- 只关注部分位置，降低计算复杂度
- 例: Longformer、BigBird

### 4. 线性注意力 (Linear Attention)
- 将复杂度从 O(n²) 降到 O(n)
- 例: Performer、Linformer

## 相关 Sources

| Sources | 影响因子 | 核心观点 |
|---------|---------|----------|
| [[sources/attention-is-all-you-need]] | 8.5 | 提出 Transformer，完全基于注意力 |
| [[sources/linear-attention]] | 6.0 | 将注意力复杂度降到线性 |

## 相关 Concepts
- [[concepts/transformer-architecture]]
- [[concepts/multi-head-attention]]
- [[concepts/positional-encoding]]

## 应用
- 自然语言处理: 机器翻译、文本生成、问答系统
- 计算机视觉: ViT、DETR
- 多模态: CLIP、DALL-E

## 发展趋势
- 从密集注意力到稀疏/线性注意力（效率提升）
- 与状态空间模型结合（如 Mamba）
- 在超长序列上的应用（如 DNA 序列分析）
