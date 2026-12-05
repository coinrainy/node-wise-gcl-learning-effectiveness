# GCNSS — Graph Contrastive Learning with Negative Samples Selecting Strategy

Rui Miao et al., Information Sciences 613, 667–681 (2022). [DOI](https://doi.org/10.1016/j.ins.2022.09.024) · [ScienceDirect全文预览](https://www.sciencedirect.com/science/article/pii/S0020025522010684) · [作者代码固定3886bd43](https://github.com/MR9812/GCNSS/tree/3886bd439011b4cc214e34102090264a68bf4652)。**直接节点负样本筛选先例，但明确半监督，违反本项目无标签预训练约束；作为边界资产，不作为可采用合规方法。**

## 实际机制
保留GNN节点分类器，同时用其预测指导负样本选择。每轮先对训练标签节点计算监督交叉熵，再抽取一部分节点参与对比；对这些节点的当前预测取top-k类别，若两个节点的top-k类别集合不重叠则作为负样本（mask=0或1具体按实现）。模型对特征dropout的两个视图进行节点对比，另用带prior debias的负指数质量修正；前50轮对比损失权重0.0001，之后改0.8。最终目标为监督CE+对比损失，验证集选模型。该方式是“监督分类器伪类别/预测集合决定真实负”，而非无监督的自适应负估计。

## 代码证据与排除依据
固定GCN/gcn/train.py 112–170：直接使用labels[idx_train]计算NLL，模型输出类别数由labels.max()+1决定；用y_pre.detach()取top-k预测类别，重叠判断负mask。models.py 65–94计算基于mask的去偏InfoNCE；训练阶段联合监督CE。GAT/APPNP分支也使用真实训练标签、分类器及预测伪标签。此处即便下游也需要标签，预训练阶段已显式使用训练标签，违反“无真实标签/真实类别数/标签派生监督”硬约束。作者性能、半监督收益不当作本项目证据。
研究价值仅是明确一个早期直接节点级负样本选择先例，以及监督伪标签与无监督关系估计的边界；不需要再把其分类器top-k选择机制当作未知方向。
