# SUBG-CON — Sub-graph Contrast for Scalable Self-Supervised Graph Representation Learning

## 文献与实现

- Yizhu Jiao et al., *Sub-graph Contrast for Scalable Self-Supervised Graph Representation Learning*, IEEE ICDM 2020.
- 原文：[ICDM PDF](https://par.nsf.gov/servlets/purl/10228177)。
- 作者代码：[yzjiao/Subg-Con](https://github.com/yzjiao/Subg-Con)，已静态核对 subgraph sampler、encoder、loss 和下游分类路径。
- 证据状态：完整原文及作者代码核心路径已核。

## 完整学习框架

SUBG-CON 不把完整图一次性输入 GNN，而是对每个中心节点 \(i\) 采样一个 context subgraph：

1. 通过 Personalized PageRank 计算中心节点与其他节点的相关性；
2. 选择 top-k 重要邻居，形成中心节点的局部子图；
3. GNN 编码该子图，得到子图内节点表示；
4. 从中取出中心节点表示 \(h_i\)，并通过 readout 得到子图摘要 \(s_i\)。

训练目标直接比较中心节点与其局部子图：

- 正样本：\((h_i,s_i)\)，即中心节点与自身 context subgraph；
- 负样本：将 batch 内不同中心节点的 subgraph summaries 打乱，再与不匹配的中心节点表示组成负对；
- 损失：margin triplet/ranking loss，而不是标准 InfoNCE。

作者使用 margin loss 的理由是不同中心节点的 context subgraphs 可能高度重叠，若用 BCE 强制绝对区分真假样本可能伤害表示学习；margin loss 只要求正对相对负对更接近。

## 负样本边界

这里的负对象是真实采样得到的其他中心节点的子图摘要，但负关系是“节点—错误子图”的错配，而不是 anchor 节点与其他真实节点 embedding 之间的传统 node-instance negative pool。

作者代码通过 batch 内随机置换 subgraph summaries 构造交叉错配，分别计算原始中心节点与错配子图、置换中心节点与原始子图的负分数。它保留了其他真实节点作为错配 anchor 的参与，但不等于标准节点级 InfoNCE 负样本。

## 最终节点表示与评价

- 预训练不使用真实节点标签。
- 下游节点分类使用中心节点表示 \(h_i\)，而不是 subgraph summary \(s_i\)。
- 作者代码用 validation accuracy 做分类器/检查点选择，再报告 test；公开实现没有把测试集作为主要选择依据。
- 方法的主要效率来源是按节点采样局部子图，允许多个子图并行训练。

## 对 W005-F 的意义

SUBG-CON 是 node-subgraph 对比的直接代表：全图 summary 被替换为每个中心节点自己的局部 context summary，训练对象从“节点—全图”变成“节点—局部子图”。

它没有设置独立 node-node 对比任务，也没有保留传统节点级 InfoNCE 负样本池。它的 subgraph sampling 是核心输入组织方式，因而更适合作为理解局部结构任务的成熟先例，而不是当前项目默认的增强路线。