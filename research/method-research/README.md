# 方法研究报告索引

本目录保存 W005 历史论文比较、方法构思、实现复核和阶段性研究判断。

**当前没有正在推进的具体方法方向，也没有正式方法候选。** 本索引中的报告全部是历史资料；栏目只用于检索，不代表当前兴趣、优先级或默认接续方向。当前状态以 [STATE](../STATE.md) 为准；用户的 GCL 研究问题兴趣见 main 的 [RESEARCH_INTERESTS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/RESEARCH_INTERESTS.md)；六条路线见 [ROUTES](ROUTES.md)，它们是研究范围导航，不是兴趣清单。


- [六条主要研究路线](ROUTES.md)：当前方法探索范围，用于聚焦研究和组织方法构思。
- [B/E 资产综合梳理与路线重组（历史综合报告）](../knowledge/BE_ASSET_REVIEW_AND_ROUTE_REBUILD_2026-12-03.md)：保留跨论文认识；其中旧路线优先级和方法适配前提已被当前研究规则取代。
- [当前研究状态](../STATE.md)：唯一当前状态入口。
- [论文使用记录](PAPER_USAGE.md)：记录实质参与方法研究的论文及其使用情况，帮助跨对话接续。



## 近期已停止或不作为默认接续点的构思（历史记录）

- [节点匹配与边匹配共同训练节点表示](reports/OPEN_METHOD_RESEARCH_NODE_EDGE_MATCHING_2026-12-04.md)：曾作为更换学习对象的探索入口；后续判断其仍停留在局部附加任务层面，不作为当前方向。
- [属性与结构分支的独立节点对比学习及融合](reports/OPEN_METHOD_RESEARCH_ATTRIBUTE_STRUCTURE_SEPARATE_CONTRAST_2026-12-04.md)：用户明确表示不感兴趣，已停止推进。

当前没有选定具体研究方向。历史报告不构成下一轮方法构思的候选清单；后续按 W005 AGENTS 中的实际研究流程，从真实 GCL 问题出发定向使用资料。

## 近期历史比较（非当前研究方向）

- [从完整 GCL 训练目标出发的重新研究](reports/OPEN_METHOD_RESEARCH_COMPLETE_GCL_OBJECTIVE_ORGANIZATION_2026-12-04.md)：曾比较身份匹配、关系分布、负度量学习及候选目标组织；保留为历史研究记录，不作为当前默认研究问题。

## 历史报告索引（按主题整理，以下均非当前研究方向）

### 历史主题一：节点关系与候选集合组织

- [保留全部真实节点的负样本组级竞争](reports/OPEN_METHOD_DEVELOPMENT_GROUPED_NEGATIVE_COMPETITION_2026-12-03.md)：负样本组级竞争的工作原型。
- [负样本学习的论文设计逻辑与方法发展机会](reports/OPEN_METHOD_DEVELOPMENT_NEGATIVE_COMPETITION_ALTERNATIVES_2026-12-03.md)：B/E 论文比较与负样本学习设计差异。
- [节点身份与局部上下文共同参与同一比较过程](reports/OPEN_METHOD_DEVELOPMENT_NODE_CONTEXT_JOINT_CANDIDATE_SPACE_2026-12-03.md)：节点与局部上下文共同进入比较的工作原型。
- [锚点学习进展与负样本暴露](reports/OPEN_METHOD_RESEARCH_ANCHOR_PROGRESS_AND_EXPOSURE_NEED_2026-12-03.md)：锚点差异、候选暴露和相关论文比较。
- [全局调度、锚点级调度与候选整体参与](reports/OPEN_METHOD_RESEARCH_GLOBAL_ANCHOR_CANDIDATE_EXPOSURE_2026-12-03.md)：不同负样本参与组织方式的完整比较。
- [负样本暴露与锚点学习进展](reports/OPEN_METHOD_RESEARCH_NEGATIVE_EXPOSURE_AND_ANCHOR_PROGRESS_2026-12-03.md)：从候选选择转向实际训练暴露的研究认识。
- [候选节点集合上的关系目标](reports/OPEN_METHOD_RESEARCH_CANDIDATE_RELATION_TARGETS_2026-12-03.md)：同一候选集合上的关系目标组织比较。
- [双向交叉候选排序学习](reports/OPEN_METHOD_RESEARCH_BIDIRECTIONAL_CROSS_CANDIDATE_RANKING_2026-12-04.md)：拓扑候选集合内按属性关系排序、属性候选集合内按拓扑关系排序的完整工作性方法；尚未登记正式候选。
- [对比对象、正向关系与负向作用](reports/OPEN_METHOD_RESEARCH_CONTRASTIVE_OBJECTS_AND_SIGNALS_2026-12-03.md)：不同对比对象和训练信号的含义。
- [负样本集合与群体关系对象](reports/OPEN_METHOD_RESEARCH_NEGATIVE_SET_AND_GROUP_RELATION_OBJECTS_2026-12-04.md)：负样本集合与群体内部关系的两种完整构思。
- [群体条件负向贡献一致性（已暂缓优先）](reports/OPEN_METHOD_RESEARCH_GROUP_CONDITIONED_NEGATIVE_MASS_CONSISTENCY_2026-12-04.md)：跨视图群体负向质量一致性，后续复核后暂缓。
- [群体级有符号关系目标（基础形式）](reports/OPEN_METHOD_RESEARCH_GROUP_LEVEL_SIGNED_RELATIONAL_TARGET_2026-12-04.md)：固定粒度的基础形式，后续发展为自适应比较粒度。
- [自适应比较粒度](reports/OPEN_METHOD_RESEARCH_ADAPTIVE_RELATIONAL_GRANULARITY_2026-12-04.md)：局部邻居纯度控制成员级/群体级目标分配；当前贡献边界仍窄，未形成正式候选。

### 历史主题二：群体、成员与局部上下文

- [局部成员作为第三方关系证据](reports/OPEN_METHOD_RESEARCH_CONTEXT_WITNESSED_NODE_RELATIONS_2026-12-04.md)：两种由局部成员参与节点关系判断的完整工作性组织。
- [群体外部关系分布](reports/OPEN_METHOD_RESEARCH_GROUP_EXTERNAL_RELATION_PROFILE_2026-12-04.md)：将群体对外部节点的关系分布作为学习对象的概念方向。
- [群体整体与成员相对差异的联合对比](reports/OPEN_METHOD_RESEARCH_GROUP_MEAN_MEMBER_RESIDUAL_2026-12-04.md)：群体整体信息与成员差异的两种工作性实现。
- [群体成员的集体作用与个体比较角色](reports/OPEN_METHOD_RESEARCH_MEMBER_ROLE_COORDINATION_2026-12-03.md)：跨论文比较成员如何共同参与节点学习。
- [节点与群体对象共同参与节点级比较](reports/OPEN_METHOD_RESEARCH_NODE_GROUP_JOINT_CANDIDATE_COMPARISON_2026-12-04.md)：节点候选与群体候选进入同一比较目标的两种实现。
- [重叠群体关系机制复核](reports/OPEN_METHOD_RESEARCH_OVERLAPPING_GROUP_RELATION_REVIEW_2026-12-04.md)：对重叠群体成员关系思路的复核记录。
- [重叠成员关系双向比较](reports/OPEN_METHOD_RESEARCH_OVERLAPPING_MEMBERSHIP_BIDIRECTIONAL_CONTRAST_2026-12-04.md)：与 TriCL、MGDRL、FOSSIL 等方法的比较及工作性方案。
- [共同群体上下文中的成员相对表示](reports/OPEN_METHOD_RESEARCH_SHARED_CONTEXT_RESIDUAL_SIMILARITY_2026-12-04.md)：共享上下文中的残差表示比较及其边界。
- [群体成员比较与负样本集合比较](reports/OPEN_METHOD_RESEARCH_ROUTE3_ROUTE2_COMPLETE_LEARNING_2026-12-04.md)：路线3与路线2下的两种完整学习构思。
- [上下文角色与候选竞争的开放拓展](reports/OPEN_METHOD_RESEARCH_OPEN_EXPANSION_CONTEXT_ROLES_AND_CANDIDATE_COMPETITION_2026-12-04.md)：从多条路线重新拓展完整学习组织。

### 历史主题三：多深度、多粒度与最终节点表示

- [群体任务与节点任务的深度分工（已复核）](reports/OPEN_METHOD_RESEARCH_DEPTH_ASSIGNED_GROUP_NODE_CONTRAST_2026-12-04.md)：中间层群体任务与最终层节点任务；已有近邻较多，暂不优先。
- [节点关系随 GNN 深度变化](reports/OPEN_METHOD_RESEARCH_DEPTH_TRANSITION_RELATION_PROFILE_2026-12-04.md)：从多深度身份集合转向节点关系随网络深度变化的工作性方向。
- [节点身份级多深度集合对比](reports/OPEN_METHOD_RESEARCH_NODE_DEPTH_IDENTITY_BAG_CONTRAST_2026-12-04.md)：多层身份集合比较的历史构思，后续报告对其进行了反向修订。
- [节点多层表示序列比较](reports/OPEN_METHOD_RESEARCH_NODE_DEPTH_PROFILE_CONTRAST_2026-12-04.md)：将同一节点不同网络层表示作为整体比较对象。
- [多层证据共同决定节点候选竞争](reports/OPEN_METHOD_RESEARCH_NODE_DEPTH_PROFILE_JOINT_COMPETITION_2026-12-04.md)：比较逐层独立目标与多层联合竞争的差异。
- [多粒度任务与最终节点表示](reports/OPEN_METHOD_RESEARCH_ROUTE4_ROUTE5_FINAL_REPRESENTATION_2026-12-04.md)：路线4/5下的整体方法组织认识，尚无明确实现。
- [训练表示与最终节点表示](reports/OPEN_METHOD_RESEARCH_TRAINING_AND_READOUT_REPRESENTATIONS_2026-12-03.md)：训练期辅助表示如何影响最终冻结读出。

### 历史主题四：跨论文认识与阶段复盘

- [增强变化、关系一致性与任务相关不变性](reports/OPEN_METHOD_RESEARCH_AUGMENTATION_AND_RELATIONAL_INVARIANCE_2026-12-03.md)：跨论文比较不同图观察和关系保持要求。
- [节点身份保持与关系背景变化](reports/OPEN_METHOD_RESEARCH_IDENTITY_INVARIANCE_AND_RELATIONAL_CHANGE_2026-12-03.md)：节点身份与关系变化的研究认识。
- [节点区分与特征维度组织](reports/OPEN_METHOD_RESEARCH_NODE_AND_DIMENSION_RELATIONS_2026-12-03.md)：节点间区分与表示维度组织的比较。
- [关系形成、比较角色分配与训练反馈](reports/OPEN_METHOD_RESEARCH_RELATION_FORMATION_AND_FEEDBACK_2026-12-03.md)：不同关系证据如何形成训练要求。
- [节点关系、学习角色与训练参与方式](reports/OPEN_METHOD_RESEARCH_RELATION_ROLE_COMPARISON_2026-12-03.md)：跨论文研究认识。
- [当前研究复盘与组织调整](reports/OPEN_METHOD_RESEARCH_REVIEW_AND_REORGANIZATION_2026-12-03.md)：对早期研究扩张、方法发展不足和后续调整的复盘。


### 历史主题五：训练过程与动态任务参与

- [节点身份学习与局部上下文任务的动态参与](reports/OPEN_METHOD_RESEARCH_DYNAMIC_NODE_CONTEXT_TASK_PARTICIPATION_2026-12-04.md)：所有节点持续进行身份对比，局部邻域对比按节点状态动态参与；当前为工作性方向，任务参与依据和邻域比较目标尚未确定。

### 历史主题六：局部上下文对象与动态参与

- [动态局部上下文对象学习](reports/OPEN_METHOD_RESEARCH_DYNAMIC_EGO_CONTEXT_OBJECT_LEARNING_2026-12-04.md)：将动态参与单位从节点中心改为重叠局部上下文对象，区分中心、成员及整体上下文角色；当前为工作性路线。

## 使用说明

- 报告文件名保留原样，以维持报告之间的相互引用和历史可追溯性。
- 研究报告中的局部结论可能已经被后续报告修订；查看时应结合索引说明和报告日期，不把较早结论当成最终判断。
- 不需要默认加载全部报告。先读当前 STATE，再按当前研究问题选择最相关的少数报告。
