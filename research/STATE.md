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

### 本轮独立探索：负向判别贡献驱动的群体成员加权

- 日期：2026-12-02。
- 研究入口：重新从B/E方法资产出发，不延续此前的重叠上下文角色族对比或多上下文节点表示候选。
- 当前问题：群体中的不同成员是否应对群体表示承担相同作用？能否利用群体与其他群体之间的正负比较，判断成员对群体判别的边际贡献？
- 工作性方法：保留标准节点级InfoNCE及全部其他真实节点负样本；另构造局部子图群体，先以均值池化得到临时群体表示，再根据群体级对比损失对成员移除的敏感度计算成员贡献分数，以此形成加权群体表示，并重新执行群体级对比。
- 核心区别：群体成员权重不直接来自节点相似度、模糊成员距离或结构中心性，而是来自该成员对群体正负判别的边际贡献。群体级任务与节点级身份任务共享编码器。
- 初步方法公式、相关论文比较和风险见[研究报告](open_method_exploration/GROUP_MEMBER_CONTRIBUTION_AWARE_CONTRASTIVE_LEARNING_2026-12-02.md)。
- 当前仍是工作性方法假设，不是正式选题或唯一主线。尤其需要核实其是否只是注意力池化的另一种形式、成员贡献是否有利于冻结节点表示，以及重叠子图之间的负向比较是否合理。

### 本轮未继续的前序探索

以下报告继续保留作为研究历史和知识资产，但不构成本轮方法研究的默认起点或边界：

- [重叠上下文关系引导的角色族对比学习](open_method_exploration/OVERLAP_AWARE_ROLE_FAMILY_CONTRASTIVE_2026-12-02.md)：此前形成的角色族关系学习候选，本轮不延续。
- [重叠局部群体中的多上下文节点表示](open_method_exploration/OVERLAPPING_GROUP_MULTI_CONTEXT_REPRESENTATION_2026-12-02.md)：此前的多上下文表示候选，本轮不延续。
- [重叠群体的共同外部负向关系](open_method_exploration/OVERLAPPING_GROUP_EXTERNAL_NEGATIVE_BOUNDARY_2026-12-02.md)：其JS目标存在共同分布退化风险，已暂缓。
- [节点负样本条件分布中的结构关系学习](open_method_exploration/CONDITIONAL_NEGATIVE_DISTRIBUTION_STRUCTURE_2026-12-02.md)：其跳数集合比值实质上是RELGCL-LIST在负样本池中的限制形式，已暂缓。
- [实例身份与结构关系分工的双表征GCL](open_method_exploration/IDENTITY_RELATION_ROLE_SEPARATION_2026-12-02.md)：MTGCL已有相关联合学习先例，双表示头本身不足以构成贡献，已暂缓。

更早的历史候选和报告不自动恢复。其他GCL学习方式继续开放，不要求后续研究必须沿当前工作性假设发展。

### 当前判断

本轮首次将群体成员参与方式与群体级负向判别直接联系起来，形成了可推导、可实现的完整训练过程。其研究价值尚未确立，不能将机制差异直接等同于独立创新。后续应继续核查最接近的节点级和图级先例，并判断该成员贡献信号是否真正改变节点表示学习。

没有修改Suitable，没有启动训练，没有使用真实标签或真实类别数。
