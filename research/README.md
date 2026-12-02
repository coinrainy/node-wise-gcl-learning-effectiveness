# W005研究资料导航

**当前任务：** 从已有GCL知识出发，开放式发展有依据、完整、可实现且值得研究的方法。

## 新对话恢复

1. 读取main的`AGENTS.md`、`research/RESEARCH_TOPIC.md`和`research/DECISIONS.md`。
2. 读取本分支`STATE.md`。
3. 根据当前研究问题，选择性调用相关论文和资料，不需要默认通读全部文件。

## 主要知识资产

- [B：负样本学习单篇论文资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/phase2/w005-b-negative-learning/research/w005_methods/README.md)
- [E：群体、成员与多粒度学习单篇论文资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/phase2/w005-e-group-learning/research/w005_methods/README.md)
- [F：学习任务与训练组织单篇论文资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/phase2/w005-f-task-organization/research/w005_methods/README.md)
- [阶段1总体GCL研究认识](stage1/final-overall-gcl-understanding-2026-11-29.md)
- [P001–P202逐篇论文记录](paperwise_problem_collection/README.md)

## 使用原则

B/E/F和阶段1成果是开放的知识基础，不是封闭资料范围或固定方法边界。按实际问题选择论文、原文、补充材料和作者代码；不重新遍历全部论文。

单篇论文文档用于核实具体方法事实，阶段1总体认识用于理解论文之间的联系和GCL整体学习方式。两者互相补充，不相互替代。

## 当前记录

- [结构限定局部比较范围、属性决定成员相对顺序](open_method_exploration/STRUCTURE_GUIDED_LOCAL_NEGATIVE_ORDERING_2026-12-03.md)：本轮新的方法组织设想，保留节点身份InfoNCE及完整真实节点负样本，在结构邻域内按属性关系比较负样本之间的相对接近程度。
- [结构关系和属性关系不一致时的节点级GCL学习方式探索](open_method_exploration/STRUCTURE_ATTRIBUTE_RELATION_DISAGREEMENT_2026-12-03.md)：本轮新入口，研究同一节点对仅得到结构支持、仅得到属性支持或同时得到两种支持时，如何安排不同的GCL比较任务。
- [完整GCL方法对照后的群体比较研究](open_method_exploration/FULL_METHOD_REASSESSMENT_AND_PARTIAL_GROUP_COMPARISON_2026-12-03.md)：定向对照B/E/F多篇完整方法，修正跨锚点负向角色判断，并提出部分重叠群体比较及节点—成员集合比较两个新入口。
- [跨锚点负向角色与多个局部比较单元](open_method_exploration/CROSS_ANCHOR_NEGATIVE_ROLES_AND_ADAPTIVE_LOCAL_COMPARISON_UNITS_2026-12-03.md)：前轮探索记录；完整方法复核后，跨锚点角色本身不作为已确认研究空白。
- [群体作为关系上下文的节点级GCL方法探索](open_method_exploration/GROUP_AS_RELATIONAL_CONTEXT_METHOD_EXPLORATION_2026-12-02.md)：本轮开放式方法构思，包含负向角色上下文、共享/特有成员分工、逐节点群体任务参与和表示层次职责等不同学习组织方向。
- [STATE](STATE.md)：当前研究状态。
- [RESEARCH_GUIDE](RESEARCH_GUIDE.md)：简要研究方式。
- [LOG](LOG.md)：必要的项目变更记录。
- [群体上下文条件化的负样本角色学习](open_method_exploration/CONTEXT_CONDITIONED_NEGATIVE_ROLE_LEARNING_2026-12-02.md)：前序工作性方案；尚需证明其群体均值关系判断不同于N2N邻域聚合和已有节点关系估计。
- [判别贡献加权的局部群体对比学习](open_method_exploration/GROUP_MEMBER_CONTRIBUTION_AWARE_CONTRASTIVE_LEARNING_2026-12-02.md)：完整工作性方法设计；根据群体级正负判别贡献动态加权局部群体成员，同时保留完整节点级InfoNCE及全部真实节点负样本。
- [节点级辅助比较任务路由](open_method_exploration/NODE_WISE_AUXILIARY_COMPARISON_ROUTING_2026-12-02.md)：另一项独立探索，研究在始终保留节点身份InfoNCE的前提下，按节点成员相关性分布选择成员级或群体级辅助比较；当前不是默认主线，尚需进一步判断其与NCLA/N2N/CurGL的距离。
- [重叠上下文关系引导的角色族对比学习](open_method_exploration/OVERLAP_AWARE_ROLE_FAMILY_CONTRASTIVE_2026-12-02.md)：前序工作性候选，本轮不延续，保留为历史研究记录。
- [重叠局部群体中的多上下文节点表示](open_method_exploration/OVERLAPPING_GROUP_MULTI_CONTEXT_REPRESENTATION_2026-12-02.md)：早期方法版本，独立角色级InfoNCE未利用不同群体角色之间的成员重叠关系，保留为历史研究记录。
- [重叠群体的共同外部负向关系](open_method_exploration/OVERLAPPING_GROUP_EXTERNAL_NEGATIVE_BOUNDARY_2026-12-02.md)：历史工作性探索；其JS目标只要求群体成员的外部负向分布趋同，不规定共同分布形状，存在任意共同分布退化风险，已暂缓。
- [节点负样本条件分布中的结构关系学习](open_method_exploration/CONDITIONAL_NEGATIVE_DISTRIBUTION_STRUCTURE_2026-12-02.md)：历史工作性探索；后续确认其跳数集合比值会约去InfoNCE负样本公共归一化分母，实质上是RELGCL-LIST在负样本池中的限制形式，已暂缓。
- [实例身份与结构关系分工的双表征GCL](open_method_exploration/IDENTITY_RELATION_ROLE_SEPARATION_2026-12-02.md)：历史工作性探索；经MTGCL定向核查后，双表示头方案暂缓作为默认路线。

未经用户明确授权，不修改Suitable、不启动训练。
