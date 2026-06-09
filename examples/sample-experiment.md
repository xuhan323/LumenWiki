# 2026-01-20 — 实验记录

> **示例文件** — 展示项目实验记录的典型结构。包含目标、设计、结果、结论和关联 Wiki 链接。文件位于 `projects/{project-name}/experiment/YYYY-MM-DD.md`。

## 今日目标
测试不同序列长度下 Transformer 与 Mamba 的内存占用和准确率

## 实验设计
- **数据集**: 合成 DNA 序列分类
- **序列长度**: 1k, 2k, 4k, 8k, 16k, 32k
- **模型**: 
  - Transformer (6 layers, 8 heads, d=512)
  - Mamba (6 layers, d=512)
  - Hybrid (3 Transformer + 3 Mamba layers)
- **指标**: 准确率、峰值内存占用、训练时间
- **硬件**: NVIDIA A100 40GB

## 结果

### 准确率 (%)

| 序列长度 | Transformer | Mamba | Hybrid |
|----------|-------------|-------|--------|
| 1k       | 92.3        | 90.1  | 92.5   |
| 2k       | 91.8        | 89.8  | 92.1   |
| 4k       | 91.5        | 89.5  | 91.8   |
| 8k       | 90.9        | 89.2  | 91.2   |
| 16k      | OOM         | 88.9  | 90.8   |
| 32k      | OOM         | 88.5  | 90.5   |

### 峰值内存 (GB)

| 序列长度 | Transformer | Mamba | Hybrid |
|----------|-------------|-------|--------|
| 1k       | 4.2         | 3.8   | 4.5    |
| 2k       | 8.5         | 4.1   | 6.2    |
| 4k       | 18.3        | 4.5   | 9.8    |
| 8k       | 35.6        | 5.2   | 16.5   |
| 16k      | OOM         | 6.8   | 28.3   |
| 32k      | OOM         | 9.5   | OOM    |

## 结论
1. Transformer 在 16k 序列长度时 OOM，内存复杂度确为 O(n²)
2. Mamba 内存增长线性，32k 仍可运行
3. Hybrid 在 32k 时 OOM，但 16k 内表现最佳
4. 准确率上 Hybrid > Transformer > Mamba，差距在 1-2%

## 下一步
- [ ] 尝试更高效的 Hybrid 设计，使 32k 可行
- [ ] 在真实 DNA 数据集上验证
- [ ] 探索 Mamba 在金融时序数据上的表现

## 遇到的问题
- Hybrid 模型实现复杂，调试耗时较长
- 32k 序列的数据加载成为瓶颈

## 相关 Wiki
- [[concepts/attention-mechanism]]
- [[concepts/state-space-models]]
- [[concepts/mamba]]
- [[sources/mamba-paper]]

## 附件
- 训练日志: `logs/2026-01-20-training.log`
- 可视化: `assets/2026-01-20-memory-plot.png`
