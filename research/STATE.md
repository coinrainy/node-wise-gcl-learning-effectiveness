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

### 实例身份与结构关系分工的双表征GCL

2026-12-02，基于RELGCL（IJCAI 2025）和LCN（Neurocomputing 2026）的完整学习方式，形成一条新的工作性方法探索。

核心思路是区分两种不同的节点比较要求：

- **实例身份比较**：同一节点跨视图为正，其他所有真实节点均保留为负样本。
- **结构关系比较**：不同跳数的成员集合之间存在集体相对相似关系，可以在另一表示空间中进行比较。

初步训练框架采用共享图编码器和两个不同表示头。身份表示通过标准节点级InfoNCE学习，保留同视图与跨视图的其他真实节点负样本；结构关系表示通过不同跳数成员集合的集体相对相似目标学习。最终将两个表示共同用于冻结线性分类。

这一方向的关键假设是：同一个节点对可以在身份空间中承担负向实例比较角色，同时在结构关系空间中承担群体成员关系角色；不必强迫两种关系由同一个相似度函数表达。

RELGCL已经直接研究不同跳数成员集合的集体相对相似关系，但没有同时保留标准节点身份InfoNCE中的完整真实负样本任务；LCN已经提供跨层身份对比和完整节点负样本，但没有结构成员相对比较。本方向尝试明确分工并保留两类学习要求。

目前仍是工作性方法方向，尚未证明双表示头优于同一表示空间联合优化，也未确定REL GCL的PAIR或LIST目标、跳数范围及最终融合方式。共享编码器仍会接收两个目标的共同梯度，不能声称已完全消除任务冲突。

详细记录：[实例身份与结构关系分工的双表征GCL](open_method_exploration/IDENTITY_RELATION_ROLE_SEPARATION_2026-12-02.md)。

### 当前判断

这条方向是当前新形成的实质方法探索，不是正式研究问题或唯一主线。后续继续检查其与多头、多任务、多粒度GCL的实际差异，并保持其他GCL学习方式开放。

没有修改Suitable，没有启动训练，没有使用真实标签或真实类别数。
