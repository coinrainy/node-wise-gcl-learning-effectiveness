# W005阶段1：202篇论文前序关系与贡献覆盖台账对照（R3-6 R5）

日期：2026-11-30  
分支：phase2/w005-open-gcl  
状态：**P021 GALE与P050 Node Similarity的论文自身主要前序关系核查完成。**

## 0. 本轮目标

本轮继续处理R主入口中有完整原文但自身相关工作尚未逐项追溯的论文，核查P021 GALE与P050 Node Similarity的理论来源、直接方法基础及作者明确的贡献定位。

---

## 1. P021 GALE：从节点等价理论和等价性感知GNN发展到自监督图表示学习

### 1.1 前序理论来源

GALE明确从图中的节点等价关系出发，而不是从某一篇节点级InfoNCE方法直接改造。

作者回顾的理论来源包括：
- **Structural equivalence：** Lorrain与White（1971）提出社会网络中的结构等价概念，即节点具有相同连接模式时具有相似角色；
- **Automorphic equivalence：** 图自动同构理论中的节点等价，要求存在保持邻接关系的全局节点置换；
- **属性等价：** 对节点属性相同或足够相近的节点形成等价关系。

这些是GALE所采用的关系概念和理论基础，不是GCL论文之间的算法继承。

### 1.2 前序GNN与表示学习工作

GALE在相关工作中进一步回顾了将automorphic equivalence引入GNN的研究：
- **AE-GNN（Xu et al., NeurIPS 2021）：** automorphic equivalence-aware graph neural network；
- **GRAPE（Xu et al., 2021）：** 使用ego-centered automorphic equivalence区分局部邻域中的节点；
- **Autobahn（Thiede et al., 2021）：** 在子图自动同构群上进行局部等变卷积；
- **Pearce-Crump & Knottenbelt（2024）：** 研究Aut(G)-equivariant neural layers的可学习性与泛化。

GALE明确指出，这些工作主要从结构等价或等变GNN角度处理问题；GALE进一步把结构等价与节点属性等价结合，发展为自监督节点表示学习框架。

### 1.3 GALE相对于GCL的实际新增

GALE将普通节点级GCL理解为一种退化的等价约束：每个节点仅与自身形成单元素等价类。它进一步：
- 以图结构自动同构关系形成结构等价类；
- 以节点属性相似形成属性等价类；
- 对两种分区取交集，形成统一等价关系；
- 以PageRank相似近似自动同构分组，避免精确自动同构计算的高成本；
- 使用等价性损失约束同一等价类内表示接近、不同类表示区分。

因此，GALE的主要前序不是某一个GRACE变体，而是**结构等价理论、automorphic-equivalence-aware GNN及已有GCL身份对比范式**。其贡献是将等价关系从图结构/节点身份约束推进到无监督图表示学习，并把传统GCL纳入更一般的等价性视角。

**关系判断：**
- Structural equivalence/automorphic equivalence → GALE：理论概念来源；
- AE-GNN/GRAPE/Autobahn → GALE：等价性感知图表示的前序研究；
- GRACE等节点实例GCL → GALE：作者用于定位的基础学习范式，GALE将其解释为singleton equivalence特例；
- 目前不支持把GALE称为AE-GNN、GRACE或GCA的直接算法/代码继承。

来源：[GALE正式稿](https://openreview.net/pdf?id=ZAlII9wL5i)、[AE-GNN相关论文](https://arxiv.org/abs/2106.05321)。

---

## 2. P050 Node Similarity：对GRACE/GCA及Graph-MLP的相似度目标扩展

### 2.1 作者明确回顾的前序研究

正式论文Related Work分为：
- **一般对比学习：** instance discrimination、SimCLR、MoCo、BYOL、Barlow Twins，以及去偏负采样、困难负样本挖掘和正样本挖掘；
- **图对比学习：** DGI、GMI、MVGRL、GRACE、GCA、MERIT和BGRL；
- **邻域/MLP学习：** Graph-MLP及其邻居对比学习背景。

这些是作者明确定位的基础研究和方法背景。

### 2.2 Node Similarity实际继承和改变的内容

Node Similarity并不是重新提出一个完整GCL编码器。作者明确把增强目标用于：
- GRACE；
- GCA；
- Graph-MLP。

其目标是以anchor为条件，联合利用图结构相似度和属性相似度，估计anchor与其他节点之间更合理的正负关系权重：
- 正向权重增加有效正样本的多样性；
- 负向权重减轻潜在假负样本的作用；
- 该增强目标可嵌入不同基础编码框架。

因此，最准确的关系判断是：**对GRACE/GCA/Graph-MLP基础框架的目标层扩展**。它保留基础模型的主要编码与对比结构，改变正负节点在目标中的贡献，而不是直接继承DGI、GMI或MVGRL的局部—全局任务。

### 2.3 与其他相似关系方法的边界

Node Similarity在POSREL中已与GALE、WLGCL、GTCA等进行比较：
- GALE以等价类构造节点关系；
- WLGCL结合WL结构与属性视图；
- GTCA以双编码器近邻与拓扑近邻交集构造正关系；
- Node Similarity以anchor条件下的图相似度与特征相似度估计正负贡献。

这些是相近问题下的不同解决方式，不应因都使用节点相似度而排列成一条直接继承链。

来源：[Node Similarity正式预印本](https://arxiv.org/pdf/2208.06743)、[作者正式会议版本题录](https://dl.acm.org/doi/10.1145/3637528.3671898)。

---

## 3. 本轮台账更新

P021 GALE与P050 Node Similarity更新为“主要前序关系已核”：
- P021：结构等价理论、AE-GNN/GRAPE/Autobahn等等价性感知GNN，以及GCL身份对比范式已梳理；
- P050：一般对比学习、DGI/GMI/MVGRL、GRACE/GCA/MERIT/BGRL等前序，以及对GRACE/GCA/Graph-MLP的目标层扩展已梳理。

更新后，明确标记“前序关系仍需逐篇核验”的R主入口由7项减少为5项：
P038、P048、P052、P062、P090。

**这5项仍只是台账中明确标记的子集，不是全部未完成关系数量。**

---

## 4. 下一步

下一批处理P038 IFL-GCL与P048 NeRS的论文自身相关工作和最接近前序方法；P052 PMGCL、P062 WLGCL、P090 GCLPS继续保留正式版/审稿稿/全文受限的证据边界。

本轮没有提出项目方法或实验方案。阶段1保持开放。
