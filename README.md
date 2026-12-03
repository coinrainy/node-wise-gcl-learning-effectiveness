# W005：开放式GCL方法研究

**当前任务：** 通过已有GCL研究积累，发展完整、有研究价值的无监督节点级图对比学习方法。

## 当前研究入口

- [当前研究复盘与组织调整](research/OPEN_METHOD_RESEARCH_REVIEW_AND_REORGANIZATION_2026-12-03.md)
- [当前研究状态](research/STATE.md)
- [研究指南](research/RESEARCH_GUIDE.md)
- [分支协作规则](AGENTS.md)
- [项目目标与正式决策](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/RESEARCH_TOPIC.md)

## 当前研究组织

W005采用统一研究过程，不再按三个入口分别开展。B/E/F是论文资产的组织视角，不是方法分类或必须组合的路线。

当前重点是从多篇成熟方法的完整学习过程出发，理解相近学习内容的不同实现、设计动机和取舍，再发展其他合理的完整GCL学习方式。当前尚未形成正式方法候选。

## 当前方法发展探索

- [负样本整体竞争的多种组织方式比较](research/OPEN_METHOD_DEVELOPMENT_NEGATIVE_COMPETITION_ALTERNATIVES_2026-12-03.md)

当前同时比较负样本模式混合、集合联合竞争、有效独立数量竞争和组内困难尾部竞争，尚未选定正式方法。上一轮组内幂平均方案只是其中一个基线，不再作为默认主线。

此前的[节点—局部上下文共同候选空间](research/OPEN_METHOD_DEVELOPMENT_NODE_CONTEXT_JOINT_CANDIDATE_SPACE_2026-12-03.md)已暂时搁置，不作为当前主线。

## 阶段性探索记录

以下报告保留为历史探索资料，供当前研究按需查阅；它们不是九个独立研究方向，也不要求每轮全部重读。

- [节点关系、学习角色与训练参与方式](research/OPEN_METHOD_RESEARCH_RELATION_ROLE_COMPARISON_2026-12-03.md)
- [群体成员的集体作用与个体比较角色](research/OPEN_METHOD_RESEARCH_MEMBER_ROLE_COORDINATION_2026-12-03.md)
- [关系形成、比较角色分配与训练反馈](research/OPEN_METHOD_RESEARCH_RELATION_FORMATION_AND_FEEDBACK_2026-12-03.md)
- [训练表示与最终节点表示的关系](research/OPEN_METHOD_RESEARCH_TRAINING_AND_READOUT_REPRESENTATIONS_2026-12-03.md)
- [对比对象、正向关系与负向作用](research/OPEN_METHOD_RESEARCH_CONTRASTIVE_OBJECTS_AND_SIGNALS_2026-12-03.md)
- [候选节点集合上的关系目标](research/OPEN_METHOD_RESEARCH_CANDIDATE_RELATION_TARGETS_2026-12-03.md)
- [节点区分与特征维度组织](research/OPEN_METHOD_RESEARCH_NODE_AND_DIMENSION_RELATIONS_2026-12-03.md)
- [节点身份保持与关系背景变化](research/OPEN_METHOD_RESEARCH_IDENTITY_INVARIANCE_AND_RELATIONAL_CHANGE_2026-12-03.md)
- [增强变化、关系一致性与任务相关不变性](research/OPEN_METHOD_RESEARCH_AUGMENTATION_AND_RELATIONAL_INVARIANCE_2026-12-03.md)

## 已有论文知识资产

- [B：负样本学习论文资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/phase2/w005-b-negative-learning/research/w005_methods)
- [E：群体、成员与多粒度学习论文资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/phase2/w005-e-group-learning/research/w005_methods)
- [F：学习任务与训练组织论文资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/phase2/w005-f-task-organization/research/w005_methods)
- 阶段1总体GCL研究认识及P001–P202逐篇记录。

## 项目边界

遵守main正式项目任务与决策。当前方法设计继续保留传统节点级真实负样本；未经用户明确授权，不修改Suitable、不启动训练。
