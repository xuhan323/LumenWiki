# 纳滤膜机器学习模型 - 项目计划

> 来源: IMA KB "xh的知识库" > 纳滤膜
> 原始 media_id: note_5f5d16422411a39c7931cfdc7d7e1a07_7424270628056977

## 内容摘要

### 建模目标
建立纳滤膜性质预测的机器学习模型

### 数据集（4个）
1. **基础数据**（纳滤膜数据整理.xlsx）：基本结构信息 + 截流分子量、截留率、通量
2. **EST-data**：文献公开数据，含截留率和通量
3. **JMS-data**：文献公开数据
4. **实验数据**（聚酰胺纳滤膜实验数据.xlxs）：真实实验数据，用于最终验证

### 建模要求
1. 数据清洗，便于追溯
2. SMILES编码：UniMol/ChemBERT等表示学习模型
3. pSMILES编码（膜基底/分离层）：TransPolymer/PolyBERT/PolyCL
4. 算法：XGBoost, LightGBM, CatBoost, TabPFN等主流方案
5. 三目标优化：截流分子量、截留率、通量
6. 环境：conda tsai环境
