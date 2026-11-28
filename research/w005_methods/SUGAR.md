# SUGAR — Subgraph Neural Network with Reinforcement Pooling and Self-Supervised Mutual Information Mechanism

Qingyun Sun, Jianxin Li, Hao Peng, Jia Wu, Yuanxing Ning, Phillip S. Yu, Lifang He. *The Web Conference 2021 (WWW ’21)*, pp. 2081–2091. [DOI: 10.1145/3442381.3449822](https://doi.org/10.1145/3442381.3449822)；[arXiv:2101.08170](https://arxiv.org/abs/2101.08170)；[作者代码](https://github.com/RingBDStack/SUGAR)。

**证据状态：原论文全文和作者公开代码的主模型、互信息判别、强化学习池化及训练流程已核。** 本文是图级监督模型中带有 self-supervised MI 辅助项的例子，不是无监督节点级 GCL。

## 1. 完整框架

SUGAR 面向多图数据集的 graph classification。每张输入图经过三个层次：

1. **Subgraph sampling and encoding**：按节点度排序，选取若干中心节点，以 BFS 提取固定大小子图；GNN 编码子图内节点，再通过 intra-subgraph attention 聚合为子图表示。
2. **Reinforcement pooling**：根据子图表示的可学习投影分数排序，选取 top-k 子图。池化比例 k 由 Q-learning 调整，而不是固定超参数。
3. **Subgraph sketching**：将选中子图视为 supernodes；若两个子图共享节点数量超过阈值，则在它们之间连边；再用 inter-subgraph attention 建模子图之间的关系。

最终对各子图输出类别分布，并通过求和得到图级预测。

## 2. Local–Global mutual information task

对选中的子图表示做平均 readout，得到图级表示 r。

- Positive：当前图中的子图表示与同一张图的全局表示 r；
- Negative：另一张图的子图表示与当前图的全局表示错配。

判别器使用 bilinear score 和 JSD/BCE 风格的目标，学习子图表示是否来自当前图。作者还设计了 SUGAR-MICorrupt 变体，将特征行打乱的腐化图作为负样本；这与默认跨图错配负样本是两种不同策略。

这是一种**子图—图级**互信息关系，不是节点身份负样本，也不是单图节点级 GCL。

## 3. 为什么不能将 SUGAR 当作无监督方法

尽管 MI 项被称为 self-supervised，它只是整个监督图分类框架中的辅助正则项。论文总损失为：

\[
\mathcal L
=\mathcal L_{\mathrm{Classify}}
+\beta\sum_G\mathcal L^G_{\mathrm{MI}}
+\lambda\|\Theta\|^2.
\]

此外，强化学习池化模块的 reward 直接由图分类准确率变化定义。作者代码还使用图标签选择替代图/MI 负样本。因此：
- 主训练明确使用真实图标签；
- RL pooling 的奖励依赖监督分类准确率；
- 官方代码的 MI 负图选择也使用标签信息；
- 下游任务是图分类，不是冻结节点表示分类。

因此，SUGAR 不符合本项目的无标签预训练要求，也不能计为保留传统节点级真实负样本的直接方法。

## 4. 研究价值与边界

SUGAR 对 F 方向的价值在于，它给出了一个完整的 graph-level subgraph-to-global organization：
- 节点先组成子图；
- 子图之间再形成 sketch graph；
- 子图表示与图级 summary 通过 MI 判别联系；
- 子图选择比例由 RL 根据监督分类反馈动态调整。

但它不提供无监督节点级训练的直接证据。不能将“self-supervised MI module”单独抽出来，就把整个方法认定为无监督；必须连同主损失、负样本构造和训练反馈一起判断。

**缩写边界：** 本文是 2021 WWW 的 SUGAR。其他年份同名的 SUGAR 子图采样/高效训练工作不应自动并入此论文。
