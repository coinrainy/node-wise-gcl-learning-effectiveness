# W005：开放式GCL方法研究

**当前任务：** 基于B/E论文资产持续发展多条完整GCL方法路线，经过深入比较、修订和反向审查，最终逐步收敛。

## 当前研究入口

- [以局部成员作为关系见证者的节点级GCL（最新研究）](research/OPEN_METHOD_RESEARCH_CONTEXT_WITNESSED_NODE_RELATIONS_2026-12-04.md)
- [上下文角色与候选竞争：重新拓展六条路线（前序初步构思）](research/OPEN_METHOD_RESEARCH_OPEN_EXPANSION_CONTEXT_ROLES_AND_CANDIDATE_COMPETITION_2026-12-04.md)
- [深度关系变化画像（前序工作性研究）](research/OPEN_METHOD_RESEARCH_DEPTH_TRANSITION_RELATION_PROFILE_2026-12-04.md)
- [节点身份级多深度集合对比（前序工作性研究）](research/OPEN_METHOD_RESEARCH_NODE_DEPTH_IDENTITY_BAG_CONTRAST_2026-12-04.md)
- [节点多层表示的节点身份级联合竞争（前序数学研究）](research/OPEN_METHOD_RESEARCH_NODE_DEPTH_PROFILE_JOINT_COMPETITION_2026-12-04.md)
- [节点多层表示序列对比（前序工作性研究）](research/OPEN_METHOD_RESEARCH_NODE_DEPTH_PROFILE_CONTRAST_2026-12-04.md)
- [路线3与路线2：完整学习方式探索（前序并行探索）](research/OPEN_METHOD_RESEARCH_ROUTE3_ROUTE2_COMPLETE_LEARNING_2026-12-04.md)

- [共享群体上下文下的成员相对相似度（暂缓具体实现）](research/OPEN_METHOD_RESEARCH_SHARED_CONTEXT_RESIDUAL_SIMILARITY_2026-12-04.md)
- [群体整体与成员相对差异的联合对比学习（前序实现）](research/OPEN_METHOD_RESEARCH_GROUP_MEAN_MEMBER_RESIDUAL_2026-12-04.md)

- [B/E论文资产全面梳理与GCL方法路线重组](research/OPEN_METHOD_RESEARCH_BE_ASSET_REVIEW_AND_ROUTE_REBUILD_2026-12-03.md)
- [方法路线组合：基于B/E全面梳理的路线重组](research/OPEN_METHOD_RESEARCH_ROUTE_PORTFOLIO_2026-12-03.md)
- [群体外部关系分布作为学习对象（前序工作性探索）](research/OPEN_METHOD_RESEARCH_GROUP_EXTERNAL_RELATION_PROFILE_2026-12-04.md)
- [节点与群体候选共同参与节点级对比学习（前序探索）](research/OPEN_METHOD_RESEARCH_NODE_GROUP_JOINT_CANDIDATE_COMPARISON_2026-12-04.md)
- [群体参与节点级学习的机制复核](research/OPEN_METHOD_RESEARCH_OVERLAPPING_GROUP_RELATION_REVIEW_2026-12-04.md)
- [重叠成员关系的双向比较](research/OPEN_METHOD_RESEARCH_OVERLAPPING_MEMBERSHIP_BIDIRECTIONAL_CONTRAST_2026-12-04.md)
- [节点身份与群体任务的深度分工（暂缓优先发展）](research/OPEN_METHOD_RESEARCH_DEPTH_ASSIGNED_GROUP_NODE_CONTRAST_2026-12-04.md)
- [群体组织节点级负向贡献的一致性学习（暂缓优先发展）](research/OPEN_METHOD_RESEARCH_GROUP_CONDITIONED_NEGATIVE_MASS_CONSISTENCY_2026-12-04.md)
- [群体级有符号关系目标（基础形式）](research/OPEN_METHOD_RESEARCH_GROUP_LEVEL_SIGNED_RELATIONAL_TARGET_2026-12-04.md)
- [自适应比较粒度：有符号关系与局部邻居纯度（暂缓优先发展）](research/OPEN_METHOD_RESEARCH_ADAPTIVE_RELATIONAL_GRANULARITY_2026-12-04.md)
- [当前研究状态](research/STATE.md)
- [研究指南](research/RESEARCH_GUIDE.md)
- [分支协作规则](AGENTS.md)
- [项目目标与正式决策](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/RESEARCH_TOPIC.md)

## 当前六条方法路线

1. 关系证据如何决定节点之间的比较方式
2. 真实负样本集合如何共同提供节点区分信号
3. 群体成员如何以不同角色参与节点表示学习
4. 节点、群体和子图等不同粒度如何承担不同学习任务
5. 不同来源的表示如何共同训练并形成最终节点表示
6. 节点关系与负样本参与如何随训练过程变化

当前路线1、2、3持续发展；本轮重点重新审视路线4、5与路线1的交叉；路线6观察与发展。具体投入重点随研究进展调整，不代表其他路线暂停。路线不是模块或公式，一个具体实现失败不意味着路线消失。新论文和跨论文联系可以重塑、分化、合并或产生新路线。

## B/E论文资产

- [B：节点比较关系与负样本学习论文资产（63份）](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/phase2/w005-b-negative-learning/research/w005_methods)
- [E：群体、成员与多粒度关系学习论文资产（68份）](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/phase2/w005-e-group-learning/research/w005_methods)

本轮已逐篇检查131份单篇研究文档；原始论文全文、代码和复现证据因论文而异，具体证据边界见综合报告和各单篇文档。

## 历史方法研究

此前的负样本公式草案、节点—局部上下文共同候选空间和旧主题报告保留为历史资料，不代表当前必须延续的路线。

## 项目边界

遵守main正式项目目标与决策。当前方法设计继续保留传统节点级真实负样本；未经用户明确授权，不修改Suitable、不启动训练。
