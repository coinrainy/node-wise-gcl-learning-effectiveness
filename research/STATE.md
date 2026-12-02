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

### 判别贡献加权的局部群体对比学习

- 日期：2026-12-02。
- 状态：完整工作性方法设计；尚未确定为正式研究主线，未开展实验。
- 研究对象：局部群体中不同成员如何参与群体表示学习。
- 方法设计：以每个节点的闭一阶邻域构造重叠局部群体；保留完整标准节点级InfoNCE及所有其他真实节点负样本；增加群体级跨视图对比。
- 成员权重：先以均值池化形成临时群体表示，再利用完整群体级对比目标对群体表示的梯度估计成员贡献，计入群体作为查询以及其他群体正/负候选时的作用；将贡献分数转为群体内部的动态成员权重。相同节点在不同群体中可以有不同权重，两个视图共享同一组群体成员权重。
- 群体负样本：群体之间按成员重叠程度调整负向贡献，降低高度重叠群体作为负样本时的冲突；该调整仅用于群体级任务，不改变节点级负样本池。
- 完整目标：节点级双向InfoNCE与加权群体级双向InfoNCE共同更新共享编码器；最终冻结读出仍使用节点编码器表示，推理时不需要群体计算。
- 完整训练步骤、公式、实现细节和相关方法比较见[研究报告](open_method_exploration/GROUP_MEMBER_CONTRIBUTION_AWARE_CONTRASTIVE_LEARNING_2026-12-02.md)。
- 当前关键贡献假设：群体成员的作用应由其对群体正负判别的贡献决定，而不是统一均值、固定中心性、成员相似度或独立注意力参数。该假设尚未获得实验支持，也不能仅凭机制差异认定独立创新。

进一步数学复核：
- 成员贡献分数对应“从完整群体对比目标中移除该成员后，损失变化”的一阶近似。梯度来自完整群体级目标，因此包含该群体作为查询以及作为其他群体正/负候选时的作用。
- 对固定群体，成员贡献softmax可改写为以负的群体级判别梯度为查询的注意力池化。它不同于单纯的成员—中心相似度或独立学习的注意力打分，但仍需与一般注意力池化进行匹配比较。
- 当前闭一阶邻域 \(S_a=\{a\}\cup\mathcal N(a)\) 将中心节点本身也作为群体成员。中心表示可能因身份信息而获得较高权重，使群体任务部分退化为节点身份对比；后续需要比较闭邻域池化与排除中心后的邻居成员池化。
- 完全相同的群体成员集合仍有非零负向权重，可能造成重复群体互相排斥；一个节点参与多个群体也可能累积较多群体级梯度。成员softmax是群体内部相对权重，不能判断整个群体是否值得参与。此外，群体负向权重按每个锚点的平均值归一化，只能调整不同负群体之间的相对贡献；如果所有负群体都高度重叠且程度相近，归一化后权重仍可能接近1，不能解决整体负群体高度重叠的问题。
- GroupCL（TPAMI 2023）提供图级多子空间attention representor先例；GrePool/GrePool+（Neural Networks 2025）提供基于监督预测贡献进行图池化的先例。当前设计的暂定区别是贡献由无标签局部群体对比目标决定，而非图级预测目标或普通attention，但不能仅凭这一点认定创新。

### 前序探索记录

以下报告保留为历史研究资产，但不构成当前方法必须延续的路线：

- [重叠上下文关系引导的角色族对比学习](open_method_exploration/OVERLAP_AWARE_ROLE_FAMILY_CONTRASTIVE_2026-12-02.md)。
- [重叠局部群体中的多上下文节点表示](open_method_exploration/OVERLAPPING_GROUP_MULTI_CONTEXT_REPRESENTATION_2026-12-02.md)。
- [重叠群体的共同外部负向关系](open_method_exploration/OVERLAPPING_GROUP_EXTERNAL_NEGATIVE_BOUNDARY_2026-12-02.md)：JS目标存在共同分布退化风险，已暂缓。
- [节点负样本条件分布中的结构关系学习](open_method_exploration/CONDITIONAL_NEGATIVE_DISTRIBUTION_STRUCTURE_2026-12-02.md)：跳数集合比值实质上是RELGCL-LIST在负样本池中的限制形式，已暂缓。
- [实例身份与结构关系分工的双表征GCL](open_method_exploration/IDENTITY_RELATION_ROLE_SEPARATION_2026-12-02.md)：双表示头本身不足以构成贡献，已暂缓。

其他GCL学习方式继续开放，不要求后续研究必须沿当前工作性方法发展。

### 当前判断

当前方法已经具体到群体构造、成员贡献计算、群体负向比较、成员加权、联合训练和最终节点读出。接下来需要判断这套学习组织是否真正形成不同于已有群体池化和注意力方法的节点表示学习行为，而不是继续停留在概念或局部公式修改。

没有修改Suitable，没有启动训练，没有使用真实标签或真实类别数。
