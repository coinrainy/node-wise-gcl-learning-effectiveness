# Current Research State — W005

- 更新日期：2026-12-02
- 分支：`phase2/w005-open-gcl`
- 当前任务：理解GCL中已有的不同学习方式，主动探索其他做法，并逐步发展完整的无监督节点级GCL方法。
- 当前没有正式确定的研究问题、方法框架、默认底座或唯一候选。

## 项目目标

面向真实同配属性图开展无监督节点级图对比学习，探索不同的节点表示学习方式，发展具有独立研究贡献、能够改善冻结节点表示分类效果的完整方法。具体任务边界和正式决策以main为准。

## 已有知识基础

1. **B/E/F单篇论文资产**：已整理的不同GCL方法，按当前研究需要选择性查阅。
2. **阶段1总体GCL研究认识**：用于理解GCL研究问题、完整学习过程及不同方法之间的联系。
3. **P001–P202逐篇论文记录**：用于定位论文研究问题和原始证据入口。

以上工作已经完成，不需要重新开展总体综述、专题分类、全量问题整理或覆盖审查。B/E/F是知识资料的组织方式，不是固定研究方向，也不要求每次都组合。

## 当前研究方式

从GCL中已有的不同做法出发，主动探索其他可能的学习方式。可以研究成熟方法的不同设计，也可以联系不同论文中的做法，或从其他领域的成熟思想获得启发。

不预设原方法存在不足，不要求新方法一定优于某篇已有方法，也不预先确定研究入口、候选数量、方法底座或创新位置。

研究过程中根据实际需要理解完整学习方式，逐步发展学习对象、关系、比较目标、训练组织及节点表示形成方式。文献阅读与方法构思自然交替；已有知识足够时直接推进，遇到具体缺口再定向查阅。

## 新对话恢复

读取main的`AGENTS.md`、`research/RESEARCH_TOPIC.md`、`research/DECISIONS.md`，以及本分支的`STATE.md`和`RESEARCH_GUIDE.md`。

不默认恢复旧对话、旧分支、已删除的历史候选或过去的研究路线。不重复已完成的论文综述、问题整理和覆盖审查。

## 研究入口

- [B单篇论文资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/phase2/w005-b-negative-learning/research/w005_methods/README.md)
- [E单篇论文资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/phase2/w005-e-group-learning/research/w005_methods/README.md)
- [F单篇论文资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/phase2/w005-f-task-organization/research/w005_methods/README.md)
- [阶段1总体认识](stage1/final-overall-gcl-understanding-2026-11-29.md)
- [P001–P202论文记录](paperwise_problem_collection/README.md)

## 实验边界

项目监督要求和评价方式以main的RESEARCH_TOPIC为准。未经用户明确授权，不修改Suitable、不启动训练。

## 当前研究进展

### 重叠局部群体中的多上下文节点表示

2026-12-02，本轮主动改变研究对象，不再继续围绕群体成员的外部负向分布进行一致性约束。此前方案的广义Jensen–Shannon目标等价于最小化成员身份与外部候选之间的条件互信息，它只要求成员的外部负向分布趋同，却不规定共同分布的合理形状，可能出现任意共同分布的退化。因此该方案暂缓，不继续局部修补。

当前形成新的工作性方向：**同一节点参与多个重叠局部群体时，如何学习它在不同群体中的成员角色，并将这些角色共同形成单一节点表示？**

初步方法：
1. 对每个节点构造闭一阶邻域群体 \(G_g=\{g\}\cup\mathcal N(g)\)，去重后形成自然重叠的局部成员集合。
2. 对每个节点 \(i\)，收集所有包含它的有效群体。每个群体排除节点自身后，对其他成员表示进行均值池化，形成该节点在该群体中的上下文。
3. 将节点自身表示与每个群体上下文结合，形成成员角色表示 \(p_{i\mid S}\)。
4. 通过节点条件注意力融合多个成员角色，得到单一节点表示 \(z_i\)。
5. 同时开展节点级InfoNCE和成员角色级InfoNCE。前者直接训练最终融合表示；后者让同一节点在同一个局部群体中的角色表示跨视图为正。两项中所有其他真实节点仍作为负样本；同一节点的其他角色不被误当成其他真实节点。

这条方向不要求不同群体成员共享相同的负向分布，也不把成员嵌入直接拉近。群体为同一节点提供多个上下文角色，角色级对比保留这些上下文中的节点身份判别，节点级对比训练最终融合表示。

**贡献边界需要严格控制：**
- Splitter（WWW 2019）已经通过ego-net局部聚类构造persona graph，为节点学习多个局部社区角色嵌入，并以原节点表示正则约束persona。当前方案不构造persona graph或ego-net聚类，而是从重叠闭邻域成员关系直接形成角色表示，并以节点级GCL训练。
- MHGCL-HA已通过多hop视图进行同一节点的多头身份对比；当前方案的角色来自可变数量的重叠局部群体，而不是固定hop传播头。
- MUSE、FOSSIL等已研究自身/上下文表示和融合表示的共同训练。当前方案必须证明“可变数量的局部群体persona + persona级身份对比 + 最终节点级对比”不是已有多视图融合的简单替换。

此前的均值—离散度统计汇总版本已被persona-level设计替代。代数复核发现闭一阶邻域群体上下文均值本质上是一种加权二阶邻域聚合；PNA（NeurIPS 2020）也已将mean、standard deviation等作为成熟邻居聚合器。因此不再把均值/方差汇总本身作为核心贡献。

主要风险包括：persona数量随节点度变化导致计算量增大；局部群体重叠造成角色冗余；注意力融合可能只选择单一角色；persona级损失需要与所有真实节点负样本比较，训练开销可能达到 \(O(MN)\)，其中 \(M=\sum_i|\mathcal C_i|\)；以及该方法可能只是Splitter/MHGCL-HA/MUSE的局部GCL化改造。角色级损失目前以persona跨视图表示为正key、以其他节点融合表示为负key，正负key粒度不同，可能带来相似度尺度不一致；需要继续核查这一设计是否合理。

详细记录：[重叠局部群体中的多上下文节点表示](open_method_exploration/OVERLAPPING_GROUP_MULTI_CONTEXT_REPRESENTATION_2026-12-02.md)。

### 已暂缓的历史探索

- **重叠群体的共同外部负向关系**：保留完整推导，但暂缓。其JS目标等价于最小化成员身份与外部候选的条件互信息，只要求成员分布相同而不规定共同分布形状，存在任意共同分布退化风险。详见[研究报告](open_method_exploration/OVERLAPPING_GROUP_EXTERNAL_NEGATIVE_BOUNDARY_2026-12-02.md)。
- **节点负样本条件分布中的结构关系学习**：跳数集合比值会约去InfoNCE负样本公共归一化分母，实质上是RELGCL-LIST在负样本池中的限制形式，已暂缓。详见[研究报告](open_method_exploration/CONDITIONAL_NEGATIVE_DISTRIBUTION_STRUCTURE_2026-12-02.md)。
- **实例身份与结构关系分工的双表征GCL**：MTGCL已有全局身份InfoNCE与局部结构对比联合训练先例，单纯增加两个表示头贡献边界不足。详见[研究报告](open_method_exploration/IDENTITY_RELATION_ROLE_SEPARATION_2026-12-02.md)。
- 更早的逐候选成员相对权重、成员关系模式分组等保留原始记录，不作为当前默认方案。

### 当前判断

研究重心由负样本分布组织转向节点表示形成。当前多上下文方向值得探索，但仍面临与MUSE、MHGCL-HA、N2N及多局部角色表示方法的贡献边界问题。尤其要验证上下文离散程度是否提供超出均值上下文的有效信息，以及多个重叠群体是否比单一邻域形成更有价值的节点表示。

其他GCL学习方式继续开放。没有修改Suitable，没有启动训练，没有使用真实标签或真实类别数。
