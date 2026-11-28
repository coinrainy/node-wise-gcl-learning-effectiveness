# DAENS — Heterogeneous data augmentation in graph contrastive learning for effective negative samples

Adnan Ali, Jinlong Li, Huanhuan Chen. *Computers & Electrical Engineering* 118 Part A (2024), 109304. [DOI](https://doi.org/10.1016/j.compeleceng.2024.109304)，[作者代码](https://github.com/mhadnanali/DAENS)。

本条为历史关联入口。单篇完整方法与作者代码核查已迁入：[DAENS.md](../w005_methods/DAENS.md)。

## 当前可调用认识

- 论文提出1D/2D特征mask与edge dropping结合的异质增强，并报告只使用inter-view negatives的节点分类收益。
- 官方代码的训练函数只使用两增强视图 \(h_1,h_2\) 做双向节点级InfoNCE；同节点跨视图为正，另一视图其他真实节点为负。
- 同视图非对角负项未进入实际训练损失；原图表示 \(z\) 被计算但不进入预训练对比目标；没有额外生成负样本key。
- 官方代码2D mask先随机选择部分特征维度，再对所选节点—特征位置逐元素mask；不是学习到的特征重要性分数。
- 最终读出使用原图GNN表示，但评价代码跨预训练epoch按test F1选择最佳结果，且每次评估重新随机划分，不能作为项目统一评价协议的直接证据。

详见单篇文档的完整机制、代码边界和与ArieL/HiTCo/ProGCL/LAD的比较。本条不再单独计作另一篇研究资产。
