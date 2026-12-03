# W005：开放式GCL方法研究

**当前任务：** 通过多篇成熟GCL方法的横向比较，持续探索不同的完整无监督节点级图对比学习方式。

## 项目入口

- [项目目标与任务边界](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/RESEARCH_TOPIC.md)
- [正式研究决策](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/DECISIONS.md)
- [共同研究指导](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/AGENTS.md)
- [当前研究状态](research/STATE.md)
- [研究指南](research/RESEARCH_GUIDE.md)

## 当前研究

以多篇成熟方法的完整学习过程为研究对象，围绕相同或相近的学习内容比较它们在学习对象、关系依据、节点比较、训练目标、编码器更新及最终表示方面的不同设计。

不以某一篇论文作为新方法起点，不把B/E/F当作严格方法分类，不预设研究问题、技术路线或创新位置。通过跨论文联系和单篇方法内部的其他实现方式，逐步发展值得研究的完整GCL方法。

阶段性研究记录：

- [节点关系、学习角色与训练参与方式](research/OPEN_METHOD_RESEARCH_RELATION_ROLE_COMPARISON_2026-12-03.md)
- [群体成员的集体作用与个体比较角色](research/OPEN_METHOD_RESEARCH_MEMBER_ROLE_COORDINATION_2026-12-03.md)
- [关系形成、比较角色分配与训练反馈](research/OPEN_METHOD_RESEARCH_RELATION_FORMATION_AND_FEEDBACK_2026-12-03.md)
- [训练表示与最终节点表示的关系](research/OPEN_METHOD_RESEARCH_TRAINING_AND_READOUT_REPRESENTATIONS_2026-12-03.md)
- [对比对象、正向关系与负向作用的不同含义](research/OPEN_METHOD_RESEARCH_CONTRASTIVE_OBJECTS_AND_SIGNALS_2026-12-03.md)
- [同一候选节点集合上的关系目标如何组织](research/OPEN_METHOD_RESEARCH_CANDIDATE_RELATION_TARGETS_2026-12-03.md)
- [节点区分与特征维度组织](research/OPEN_METHOD_RESEARCH_NODE_AND_DIMENSION_RELATIONS_2026-12-03.md)
- [节点身份保持与关系背景变化](research/OPEN_METHOD_RESEARCH_IDENTITY_INVARIANCE_AND_RELATIONAL_CHANGE_2026-12-03.md)
- [增强变化、关系一致性与任务相关不变性](research/OPEN_METHOD_RESEARCH_AUGMENTATION_AND_RELATIONAL_INVARIANCE_2026-12-03.md)

此前三个研究入口目录保留为历史研究资料和不同思考视角，不再作为三个独立对话或必须分别推进的方法路线。

## 已有知识资产

- [B：负样本学习单篇论文资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/phase2/w005-b-negative-learning/research/w005_methods/README.md)
- [E：群体、成员与多粒度学习单篇论文资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/README.md)
- [F：学习任务与训练组织论文资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/README.md)
- [阶段1总体GCL研究认识](research/stage1/final-overall-gcl-understanding-2026-11-29.md)
- [P001–P202逐篇论文记录](research/paperwise_problem_collection/README.md)

这些资产已经建立，按研究需要定向调用，不重新开展全量综述、问题分类和覆盖审查。B/E/F是重要知识来源，不构成方法边界。

## 研究记录与边界

只记录重要研究认识和实质性进展，不记录每轮分析。区分论文事实、作者实现、作者实验、研究者分析和待验证假设。

遵守main正式项目边界。未经用户明确授权，不修改Suitable、不启动训练。
