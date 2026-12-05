# MEDC — Community-Enhanced Contrastive Siamese Networks for Graph Representation Learning

Yafang Li, Wenbo Wang, Guixiang Ma, Baokai Zu. KSEM 2023, LNCS 14117, pp. 300–314. [DOI](https://doi.org/10.1007/978-3-031-40283-8_26) · [Springer正式章节页](https://link.springer.com/chapter/10.1007/978-3-031-40283-8_26) · [OpenReview条目](https://openreview.net/forum?id=LRwog5mxis)。

**证据状态：正式出版摘要与参考文献表已核；章节正文未取得，未找到可确认的作者代码。** 本文是直接相关的普通图节点表示学习候选，但目前不能声称已完整还原其机制。

## 1. 正式来源能够确认什么

Springer摘要确认作者提出MEDC，使用Siamese网络对增强图视图中的节点表示进行对比学习，并加入deep clustering layer。该层学习潜在community structure，再利用群体结构指导positive/negative node sample selection。作者在三个真实数据集上进行实验。

Springer参考文献表还明确列出两条相关工作：
- Jin et al. (2021), *Multi-Scale Contrastive Siamese Networks for Self-Supervised Graph Representation Learning*，即F分支已有完整主文档的[MERIT](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MERIT.md)。
- Zhao et al. (2021), *Graph Debiased Contrastive Learning with Joint Representation Clustering*，即B分支已有主文档的[GDCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GDCL.md)。

这表明MEDC至少处在Siamese节点对比与聚类辅助样本选择两条研究脉络的交汇处；引用关系本身不等于它直接复用了两篇论文的具体损失或代码。

## 2. 不能由摘要补猜的机制

摘要没有给出足够信息确认以下内容：

- deep clustering layer如何产生节点归属：软分配、硬聚类、原型匹配还是其他机制；community是否来自原图结构，还是表示空间中的潜在聚类。
- community数量如何确定，是否依赖真实类别数；是否需要预训练或交替更新聚类分配。
- 正样本、负样本分别如何从成员关系中选择；同群但不是当前节点实例的节点是否从负样本池移除；不同群节点是否全部作为负样本。
- 社区信息是只改变节点正负样本集合，还是另有独立community-level loss。
- Siamese网络是否使用EMA目标网络、stop-gradient和预测头；两种增强视图怎样对应。
- 节点级传统实例负样本是否完整保留，损失分母具体包含哪些节点。
- 三个数据集名称、预训练标签使用情况、冻结节点表示的线性评价协议、作者消融及官方实现。

Springer摘要中关于positive/negative similarity的英文句子存在语义歧义，不能据此确定损失方向或公式。

## 3. 与MERIT、GDCL的关系

**MERIT（F分支）**证明Siamese结构不等于去除传统负样本。其online/target网络除自举式跨网络关系外，还使用跨网络InfoNCE及跨视图对比，其他真实节点进入负样本竞争。不能把MEDC中的Siamese一词解释为negative-free。

**GDCL（B分支）**提供了聚类参与节点负样本组织的完整对照：节点表示聚类用于调整负样本候选，节点级对比目标仍存在，并与聚类目标共同训练。GDCL的类别数依赖、评价和代码边界已记录在B分支，不在此重复建档。

因此，MEDC值得继续核查的不是“是否用了聚类”这一表面差异，而是它究竟怎样把潜在community membership转化为正负节点关系，以及它是否在保留普通节点竞争的同时增加了群体层面的共同学习。正文缺失时，这些仍是待核问题，不应写成论文事实。

## 4. 当前定位

MEDC是**社区引导节点正负样本选择**的直接候选；现有证据尚不能证明它具有独立的多成员集合对比任务，也不能证明其满足本项目的传统节点实例对比中的其他真实节点负样本、无真实类别数和冻结线性评价约束。

后续只在获得新的正文、作者补充材料或可核代码时继续补机制，不重复循环访问同一受限页面。