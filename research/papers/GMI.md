# GMI / GMI++ — Learning Representations by Graphical Mutual Information Estimation and Maximization

## 文献与实现

- Zhen Peng, Minnan Luo, Wenbing Huang, Jundong Li, Qinghua Zheng, Fuchun Sun, Junzhou Huang, *Learning Representations by Graphical Mutual Information Estimation and Maximization*, IEEE TPAMI 45(1), 2023.
- 原文：[TPAMI PDF](https://static.aminer.cn/upload/pdf/968/1171/1990/61fbb2085aee126c0fa1b9c4_0.pdf)。
- 作者代码：[zpeng27/GMI](https://github.com/zpeng27/GMI)，公开仓库实现 GMI-mean 主路径；未确认其中包含 TPAMI 扩展的完整 GMI++ 代码。
- 证据状态：完整原文及 GMI-mean 作者代码主路径已核；GMI++ 代码缺口保留。

## 与 DGI 的关键区别

DGI 通过节点 patch 与全图 summary 的 MI 建立 local-global 关系。GMI 则不依赖全图 summary，而是直接定义节点表示 \(h_i\) 与该节点 support graph \(G_i\) 之间的 graphical mutual information。

作者将该目标分解为一组局部 MI：

\[
I(h_i;G_i)=\sum_{j\in N_i}w_{ij}I(h_i;x_j).
\]

其中 \(x_j\) 是 support graph 中节点的属性，\(w_{ij}\) 表示邻居对中心节点的贡献。GMI 进一步将这些权重与原图边关系联系起来，增加结构 MI 项；因此它不是简单的 node-global summary 目标，而是节点与其局部 support graph 的细粒度信息学习。

### GMI 与 GMI++ 的发展

- GMI：使用节点表示空间中的相似关系构造 \(w_{ij}\)，并通过额外 MI 项让权重保留局部边关系。
- GMI++：进一步加入随机游走得到的 PPMI 共现关系，使权重同时反映局部连接和更远距离的全局拓扑共现。

这里的“global”主要通过 PPMI 影响节点对权重，不是额外增加一个 DGI 式全图 summary 对比任务。

## 作者实现的实际目标

公开 GMI-mean 代码采用两层 GCN，并包含：
- 节点表示与自身输入特征之间的 MI；
- 节点表示与局部邻域聚合表示之间的 MI；
- 由节点表示内积重构原始邻接矩阵的结构损失。

代码中的负样本通过随机抽取其他节点的特征行近似 product-of-marginals，不是其他节点的干净 embedding 作为传统 InfoNCE 负样本。邻接重构使用边/非边节点对，但这是结构预测目标。

本轮只核实 GMI-mean 代码主路径，不能把它直接等同于 GMI++ 的全部论文公式。

## 评价边界

- 预训练目标不使用真实类别标签。
- 论文进行节点分类等下游任务；公开代码使用 Logistic Regression。
- 代码中的分类器训练过程使用 test set 指标选择训练 epoch，未严格以独立 validation 完成 checkpoint 选择。因此该代码评价不能视为严格 test-isolated 的冻结线性证据。
- 结构重构是完整目标的重要部分，且没有传统节点级 InfoNCE 负样本池。

## 对 W005-F 的意义

GMI 将 DGI 的“节点—全图摘要”转向“节点—support graph”的细粒度关系；GMI++ 再把更远距离的全局共现信息加入局部关系权重。这是一个重要的 node-neighborhood 学习脉络。

但其负样本主要服务于 MI 的边缘分布估计，非标准节点实例负样本；同时结构重构是核心目标之一。因此它是任务对象和局部/全局关系组织的邻近参考，而不是当前项目的直接合规方法。