# MVGRL — Contrastive Multi-View Representation Learning on Graphs

## 文献与实现

- Kaveh Hassani, Amir Hosein Khasahmadi, *Contrastive Multi-View Representation Learning on Graphs*, ICML 2020.
- 原文：[PMLR](https://proceedings.mlr.press/v119/hassani20a.html)；[arXiv](https://arxiv.org/abs/2006.05582)。
- 作者实现：[kavehhassani/mvgrl](https://github.com/kavehhassani/mvgrl)，已静态核对 node 训练、数据采样、编码器、判别器和下游评价。
- 证据状态：完整原文及作者代码的节点任务核心路径已核。F 分支新建本主文档；B 分支已有 DropMix 报告中的关联讨论，后续复用，不重复计为新发现。

## 完整学习框架

MVGRL 从同一图构造两种拓扑视图：

1. 原始邻接视图；
2. 由 PPR 或 heat diffusion 得到的扩散视图。

两种视图分别输入独立 GNN encoder，分别得到节点表示 \(H_1,H_2\) 和 mean-readout 全局表示 \(s_1,s_2\)。它不是把两个视图的节点表示直接做同身份 node-node InfoNCE，而是建立跨视图的 local-global 比较：

\[
L_{\mathrm{MVGRL}}
=
I(H_1^{(i)};s_2)+I(H_2^{(i)};s_1).
\]

也就是：视图1中的每个节点表示，与视图2的全局摘要比较；反方向再做一次。两项是同一类 local-global 目标的对称方向，不是两种不同粒度任务。

## 负样本与 MI 估计

在多图 graph classification 场景，其他图的摘要可以参与负比较；在单图 transductive node classification 场景，作者使用 corruption 产生 product-of-marginals 样本，公开代码具体通过随机打乱节点特征，再分别经过两个视图的 encoder 得到负节点表示。

因此，node task 的负样本不是传统的其他真实节点干净表示，而是特征打乱后的节点 patch。代码的 node training 路径使用 BCE/JSD 形式；论文实验比较 NCE、JSD、NT-Xent、DV 等 MI estimator，并按数据集报告不同 estimator 的结果。不能把代码中的单一 JSD 路径误写成论文所有实验唯一使用的 estimator。

## 最终节点表示与作者实验

- 预训练不使用真实节点标签。
- 节点分类时，作者实现将两个视图的节点表示相加，作为冻结表示训练 Logistic Regression。
- node 代码对单图按约 2000 个节点的窗口抽取子图批次，再执行局部—全局目标；这是代码实现细节，不是新的负样本机制。
- 论文比较 local-global、global-global、local-local 及 multi-scale 等不同对比对象，并报告 local-global 方案在其测试设置中具有竞争力；这是作者实验，不是对所有图和任务的普遍结论。

## 对 W005-F 的意义

MVGRL 的关键推进在于：全局信息不是简单拼接到节点表示，而是作为跨视图的正向目标，直接参与节点编码器训练。两种拓扑视图的节点表示通过对方视图的全局摘要共同更新。

但它没有在 node task 中保留传统真实节点级负样本，也没有额外的 node-node 任务。因此它是重要的 node-global 任务参照，而不是当前任务约束下的直接合规方法。