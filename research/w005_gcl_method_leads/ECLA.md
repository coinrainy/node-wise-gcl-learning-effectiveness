# ECLA — Enhancing Contrastive Learning on Learnable Graph Augmentation（线索）

Yu Xu, Guixiang Zhu, Huijia Li, Jia Wu, Jie Cao, Darko Vukovic. IEEE Transactions on Big Data, online 2026-06-15, [DOI](https://doi.org/10.1109/TBDATA.2026.3703236)。[作者机构正式记录](https://pureportal.spbu.ru/en/publications/enhancing-contrastive-learning-on-learnable-graph-augmentation%2839f67596-5994-44a3-8877-dd83e8e09b7a%29/export.html)。**正式题录及摘要已核；全文/代码未得，训练标签边界未知。**

## 可核学习意图
ECLA包含可学习边权的图增强模块，联合结构相似与属性相似建模节点关系，再构造正/负样本分布；dual-weight contrastive loss分别增强语义相似节点的正向作用、抑制潜在假负的负向作用，并端到端联合优化增强与表示。摘要称在“severely limited label conditions”下比较节点分类和半监督GNN，但没有说明标签是否参与预训练、是否仅用于下游评价，不能据此认证为无监督。
## 关联与缺口
与Node Similarity的属性/PPR独立双权、FD4GCL属性/结构AND、GRAPE自表达关系、AD-RGCL加权去偏均有直接联系；其新点可能在可学习边增强与双权目标的联合反馈，但无全文不能判断是否只是组合既有机制。需核双权公式、候选池、是否保留传统真实负、训练标签/类别数、结构增强更新及最终冻结线性评价。用户不默认增强为创新主线，故仅作为重要近期线索。未训练。
