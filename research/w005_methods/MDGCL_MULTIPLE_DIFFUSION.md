# MDGCL：Graph Contrastive Learning Framework with Multiple Graph Diffusion Methods

> 注意：本文的 MDGCL 指 **Multiple Graph Diffusion Methods**，与 B 分支的 *Debiased Graph Contrastive Learning with Knowledge of Model Discrepancy* 不是同一篇论文。两者缩写相同，后续引用必须使用完整标题区分。

## 文献身份与证据状态

- 作者：Yuqiang Li、Yi Zhang、Chun Liu（以Springer正式题录为准）。
- 期刊：Neural Processing Letters，2024。
- DOI：<https://doi.org/10.1007/s11063-024-11672-3>
- 原文：出版方全文可读。
- 代码：本轮未找到可确认的官方实现。
- 证据等级：完整原文，方法、损失、评价方式和消融均已核查。

## 1. 完整学习框架

给定原始图，MDGCL 使用两种确定性图扩散分别生成两个视图：

- PPR diffusion；
- Markov diffusion。

随后在两个扩散视图上施加 FeatureDrop 和 EdgeDrop。两个视图分别输入两套参数共享的双层 GCN 编码器，再通过共享投影头得到用于对比学习的表示。

因此，扩散提供的是长距离/全局结构信息，随机特征与边扰动提供视图差异；这两者都发生在视图构造和编码过程中。

## 2. 实际对比任务

MDGCL 保留的是**局部—局部（local-local）节点实例对比**：

- anchor：一个视图中的节点 (v_i)；
- positive：另一个扩散视图中的同一节点 (v_i)；
- negatives：两个视图中除 (v_i) 外的其他真实节点，包括同视图和跨视图节点。

损失采用对称的节点级 InfoNCE。论文没有另设独立的 global-global、node-community 或 subgraph-level 对比损失。

这意味着：PPR/Markov 扩散使节点表示接触到更大范围的结构信息，但训练目标仍然是同一节点跨视图一致性与其他节点区分。

## 3. 全局信息与全局任务的区别

论文明确讨论 local-local 与 local-global 对比方式，并设置了 local-global 变体 MDGCL-G。作者在 Cora、CiteSeer 的对照中报告 local-local 版本优于该变体；Cora 上报告约 3.04 个百分点的差距。

这是作者在特定数据集和实验设置下的结果，不能直接推广成“局部—局部任务普遍优于局部—全局任务”。但它说明至少存在一种成熟组织方式：**不新增全局对比任务，而是先把全局结构扩散进视图，再保留传统节点实例对比。**

## 4. 训练与评价

- 预训练阶段不使用节点类别标签。
- 表示由原图输入训练好的 GCN 编码器得到。
- 下游使用 L2-regularized Logistic Regression 进行节点分类；论文报告 20 次运行的 micro-F1。
- 数据集覆盖 Cora、CiteSeer、PubMed、Amazon Photo、Amazon Computers、DBLP、Coauthor-CS、Coauthor-Physics 等八个图。
- 作者报告 MDGCL 在八个数据集中的五个取得最佳结果，但在 Cora、PubMed、Amazon Computers 等数据集并非最佳。

该评价属于冻结表示后的线性分类范式，与本项目目标较接近；不过其视图构造依赖 FeatureDrop/EdgeDrop，不能把它理解为完全不依赖增强的方案。

## 5. 对 W005-F 的研究价值

**已确认的事实：** MDGCL 将全局信息放进扩散视图，但没有新增全局学习任务；节点级正负样本仍是传统同身份跨视图正样本和其他真实节点负样本。

**研究意义：** 它是区分“全局信息进入表示”与“全局信息形成独立任务”的直接对照方法，也提供了一个满足无监督预训练、真实节点负样本和冻结线性评价的成熟案例。

**限制：** 其性能提升不能单独归因于任务组织，因为扩散、FeatureDrop、EdgeDrop 和编码器共同变化；论文的 local-local/local-global 对照也只覆盖部分数据集。

## R3-6 R7：MVGRL扩散机制的明确借鉴与任务保留（2026-11-30）

Neural Processing Letters正式全文§2.2、§2.3明确引用MVGRL，并说明MVGRL使用PPR diffusion形成增强图；MDGCL在此基础上引入Markov diffusion，和PPR diffusion共同形成两个确定性图观察。

**关系判断：明确机制借鉴/发展，不是MVGRL完整算法继承。**
- MVGRL的主要比较任务是跨视图local-global（节点patch与图summary）互信息判别；
- MDGCL保留local-local节点实例InfoNCE，不新增图摘要、社区或子图级对比任务；
- MDGCL将PPR与Markov diffusion作为确定性图增强，再叠加FeatureDrop/EdgeDrop随机增强；
- 同节点跨扩散视图为正，其他真实节点为负；
- 因而它借鉴MVGRL的PPR扩散观察来源，但把扩散视图放进不同的节点级任务组织中。

论文还以GRACE作为local-local对比基础，并讨论GCA等增强策略；这些引用是基础框架/对照关系，不意味着MDGCL是GRACE或GCA的直接版本扩展。

### 贡献边界

MDGCL的新增贡献主要在确定性多图扩散与随机增强的组合，及在local-local任务中利用扩散矩阵带来的全局结构信息。不能将其称为“增加全局对比任务”，也不能把作者在Cora/CiteSeer上的local-local优于local-global变体推广为所有数据集的普遍结论。没有确认作者官方代码，本轮只依据正式全文；未运行。
