# DGI — Deep Graph Infomax

## 文献与实现

- Petar Veličković et al., *Deep Graph Infomax*, ICLR 2019.
- 原文：[OpenReview PDF](https://openreview.net/pdf/67df6b5ffbf0ef252ee5f21442c63f5a1bab1023.pdf)；[arXiv](https://arxiv.org/abs/1809.10341)。
- 作者实现：[PetarV-/DGI](https://github.com/PetarV-/DGI)，已静态核对模型、readout、discriminator、训练与 Logistic Regression 评价代码。
- 证据状态：完整原文及作者代码核心路径已核。

## 完整学习框架

DGI 用 GCN 将节点编码成 patch representation。由于 GCN 聚合邻居，一个节点表示实际概括以该节点为中心的局部结构，而不是单纯的原始属性向量。

随后将全部节点表示通过 mean readout 聚合成一个 graph summary，并经过 sigmoid。训练目标只有一类核心比较：

- 正关系：原图中的节点 patch \(h_i\) 与原图 summary \(s\)；
- 负关系：被 corruption 后的节点 patch \(\tilde h_i\) 与同一个原图 summary \(s\)。

判别器使用双线性打分，目标采用 binary cross-entropy / Jensen–Shannon 形式，区分 joint samples 与 product-of-marginals samples。

### 单图任务中的负样本究竟是什么

原论文明确说明：在 transductive 单图任务中，corruption 保留原始邻接矩阵，只对节点特征矩阵按行随机打乱。也就是说，负 patch 仍由同一张图的节点位置产生，但每个位置接收了其他节点的属性行，再经同一个 GCN 编码。

因此，DGI 的负样本不是“anchor 节点与其他真实节点的干净表示”之间的传统节点实例负样本，而是“原图节点 patch 与特征被打乱后的 patch”之间的真假判别。多图场景可以使用另一张图的 patch 作为负样本，但这不是 Cora 等单图节点分类设置。

## 表示输出与评价

- 预训练只使用图结构、节点属性和 corruption，不使用真实类别标签或类别数。
- 下游取编码器输出的节点 patch 表示，冻结后训练 Logistic Regression。
- 作者原文明确称线性分类器直接训练在学得的表示上。
- 作者实现中的 Logistic Regression 多次随机训练；预训练检查点按无监督目标训练，不需要用测试标签选择编码器。

## 对 W005-F 的意义

DGI 是最清晰的 node-global 任务先例：每个节点都以同一个全图 summary 为正向参照，模型由此学习局部节点表示与全图共同信息之间的联系。

但它只有一个 local-global 判别任务，没有独立的 node-node、node-community 或 subgraph-level 对比目标；其单图负样本来自特征 corruption，不满足项目要求的传统真实节点级负样本保留条件。

应把 DGI 作为任务组织的基础参照，而不是直接合规方法。