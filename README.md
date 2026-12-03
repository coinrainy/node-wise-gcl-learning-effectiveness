# W005：开放式GCL方法研究

**当前任务：** 通过已有GCL研究积累，发展完整、有研究价值的无监督节点级图对比学习方法。

## 当前研究入口

- [当前研究复盘与组织调整](research/OPEN_METHOD_RESEARCH_REVIEW_AND_REORGANIZATION_2026-12-03.md)
- [当前研究状态](research/STATE.md)
- [研究指南](research/RESEARCH_GUIDE.md)
- [分支协作规则](AGENTS.md)
- [项目目标与正式决策](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/RESEARCH_TOPIC.md)

## 当前方法研究

- [锚点学习进展与负样本暴露：目标澄清及论文比较](research/OPEN_METHOD_RESEARCH_ANCHOR_PROGRESS_AND_EXPOSURE_NEED_2026-12-03.md)
- [全局调度、锚点级调度与候选节点整体参与：完整训练行为比较](research/OPEN_METHOD_RESEARCH_GLOBAL_ANCHOR_CANDIDATE_EXPOSURE_2026-12-03.md)

本阶段不预设锚点级数量调度为方法主线。当前重点是区分候选关系、当前正负竞争状态和时间上的学习进展，并判断锚点之间的差异是否足以支持不同负样本参与方式。新增比较AdaS（TNNLS 2023），它已覆盖锚点条件的负样本重要性分布，但未覆盖锚点独立的实际参与数量调度。

## 前一轮研究

- [从负样本选择到负样本暴露：完整方法比较与新的设计问题](research/OPEN_METHOD_RESEARCH_NEGATIVE_EXPOSURE_AND_ANCHOR_PROGRESS_2026-12-03.md)

## 历史方法发展探索

- [负样本整体竞争的多种组织方式比较](research/OPEN_METHOD_DEVELOPMENT_NEGATIVE_COMPETITION_ALTERNATIVES_2026-12-03.md)：此前公式草案及其重新评判，保留作历史记录，不作为当前默认主线。
- [节点—局部上下文共同候选空间](research/OPEN_METHOD_DEVELOPMENT_NODE_CONTEXT_JOINT_CANDIDATE_SPACE_2026-12-03.md)：暂时搁置。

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
