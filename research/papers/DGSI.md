# DGSI — Deep Graph Structural Infomax

## 文献与实现

- Wenting Zhao et al., *Deep Graph Structural Infomax*, AAAI 2023.
- 原文：[AAAI PDF](https://ojs.aaai.org/index.php/AAAI/article/download/25618/25390)。
- 作者代码入口：[wtzhao1631/dgsi](https://github.com/wtzhao1631/dgsi)。当前仓库可见 README，但未获得可核查的训练源代码。
- 证据状态：完整原文；作者代码未取得。

## 完整学习框架

DGSI 以两层 GCN 为基础，输出层与前一层表示相加。总目标分为两大部分：

\[
\zeta_G=\zeta_R+\gamma\zeta_S,
\qquad
\zeta_R=\zeta_g+\alpha\zeta_l.
\]

其中：

1. **Global Representational MI**：节点表示与全图 mean-readout summary 之间的互信息；
2. **Local Representational MI**：节点表示与以该节点为中心的局部邻域 summary 之间的互信息；
3. **Structural MI**：结构关系约束，由边级结构预测和局部邻域结构分布约束组成。

因此，它不只是 DGI 的 global summary 目标，而是同时引入节点—全局、节点—局部邻域和结构约束三种学习作用。

## 各任务的对象与负样本

- Global RMI：正样本是原图节点表示与全图 summary；负样本来自 shuffled/corrupted graph 的节点表示。
- Local RMI：正样本是局部节点表示与其邻域 summary；负样本同样来自 shuffled graph。
- Structural MI：通过节点表示间的内积估计连接强度，使用原始邻接矩阵作为监督信号，并加入局部结构分布与先验之间的 KL 约束。

这里必须区分：RMI 的负样本是 corruption 生成的节点表示，不是传统 InfoNCE 中其他真实节点的干净表示。Structural MI 中的非边关系参与的是边结构预测/重构目标，也不能将其计作传统节点级对比负样本。

## 标签与评价边界

- 作者将方法描述为 self-supervised，训练目标来自节点属性与图结构，不使用真实类别标签作为预训练目标。
- 作者实验先进行自监督表示学习，再将节点表示送入全连接分类器，属于两阶段评价；每类使用 20 个下游训练标签的设置。
- 论文未给出作者可读实现，本轮不能独立确认编码器是否在下游分类阶段完全冻结、分类器是否严格单层线性，以及测试集是否完全隔离于检查点选择。

## 对 W005-F 的意义

DGSI 是从 DGI 单一 global MI 向 local + global + structural 三类目标扩展的直接实例。它说明局部邻域 summary 可以作为独立于全图 summary 的学习对象。

但它的结构预测/重构是总目标的重要组成部分，且没有保留传统真实节点级负样本。因此它是任务组织的邻近参考，不是当前项目可直接采用的合规方法。