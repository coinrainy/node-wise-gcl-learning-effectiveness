# DAENS — Heterogeneous data augmentation in graph contrastive learning for effective negative samples（邻近证据）

Adnan Ali, Jinlong Li, Huanhuan Chen. Computers & Electrical Engineering 118 (2024), 109304, [DOI](https://doi.org/10.1016/j.compeleceng.2024.109304)，[作者代码](https://github.com/mhadnanali/DAENS)。**摘要及引言已核，属于负样本数量/视图生成邻近研究，不是专门假负识别。**

作者提出2D特征mask，并与1D feature mask、edge dropping组成heterogeneous augmentation，目标是减少两视图同质化、改善跨视图负样本质量；摘要称只使用inter-view negatives也能在八个基准提升至多5.84%。它改变候选负池/视图差异，不估计具体节点是否为假负，不属于负样本语义识别。因主要贡献位于增强设计，且项目不以增强为默认创新入口，保留为对负池构成的邻近参照，不作本轮核心方法。完整公式、实现、冻结读出未核。
