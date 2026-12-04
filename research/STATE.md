# W005当前研究状态

- 更新日期：2026-12-04
- 分支：phase2/w005-open-gcl
- 当前阶段：重新校准研究指导后，准备开展开放式完整GCL方法研究。
- 当前状态：六条研究路线保持并列开放，不预设优先级，不确定正式方法候选。此前具体方法构思均作为历史探索，不作为新一轮默认主线。

## 一、项目目标与边界

面向真实同配属性图开展无监督节点级GCL研究，发展完整、合理且有研究价值的方法，改善冻结编码器后的节点线性分类表现。

遵守main中的正式约束：不使用真实标签、真实类别数及其派生训练信息；保留传统节点级真实负样本；不以预测或遮蔽重建为核心任务；遵守D001；未经授权不启动训练、不修改Suitable。

## 二、当前研究组织

六条路线以并列开放的研究视角保留：
1. 关系证据与节点比较方式；
2. 真实负样本集合的共同作用；
3. 群体成员参与方式；
4. 多粒度学习任务；
5. 多来源表示学习；
6. 训练过程中的动态变化。

路线的详细含义见OPEN_METHOD_RESEARCH_ROUTE_PORTFOLIO_2026-12-03.md。本轮已取消预设的路线梯队和默认研究优先级。B、E是论文资产组织方式，不代表研究方向的权重；既不默认优先B，也不默认优先E。

研究不要求每轮覆盖所有路线，也不要求每个方法都跨路线组合。由具体研究价值决定深入、拓展、比较或转换。方法构思应从完整GCL学习过程出发，不快速输出未经充分发展的方向，也不在想法刚出现时陷入过度审查。

## 三、已有知识基础

- B方向：63份单篇论文研究资产，覆盖节点比较关系、负样本学习及相关方法。
- E方向：68份单篇论文研究资产，覆盖群体、成员及多粒度学习方法。
- 已有B/E综合梳理、完整方法比较和六条路线重组报告。
- 单篇文档的证据深度因论文而异；已有资产不等于所有原始论文均重新全文核验或复现。

这些资产按具体研究需要调用，不重新进行131篇论文全量综述，也不把B/E分支标签当作技术边界。

## 四、近期历史探索（非当前主线）

以下研究记录均保留在仓库，可按需查阅；它们不构成当前确定的研究方向，也不要求新一轮继续修改。

- 节点多深度表示、节点身份联合竞争及深度关系变化：
  - OPEN_METHOD_RESEARCH_NODE_DEPTH_PROFILE_CONTRAST_2026-12-04.md
  - OPEN_METHOD_RESEARCH_NODE_DEPTH_PROFILE_JOINT_COMPETITION_2026-12-04.md
  - OPEN_METHOD_RESEARCH_NODE_DEPTH_IDENTITY_BAG_CONTRAST_2026-12-04.md
  - OPEN_METHOD_RESEARCH_DEPTH_TRANSITION_RELATION_PROFILE_2026-12-04.md
- 负样本集合、群体内部及外部关系：
  - OPEN_METHOD_RESEARCH_NEGATIVE_SET_AND_GROUP_RELATION_OBJECTS_2026-12-04.md
  - OPEN_METHOD_RESEARCH_GROUP_EXTERNAL_RELATION_PROFILE_2026-12-04.md
  - OPEN_METHOD_RESEARCH_ROUTE3_ROUTE2_COMPLETE_LEARNING_2026-12-04.md
- 上下文关系和成员见证者：
  - OPEN_METHOD_RESEARCH_OPEN_EXPANSION_CONTEXT_ROLES_AND_CANDIDATE_COMPETITION_2026-12-04.md
  - OPEN_METHOD_RESEARCH_CONTEXT_WITNESSED_NODE_RELATIONS_2026-12-04.md
- 多粒度、多来源表示及其他群体学习探索：
  - OPEN_METHOD_RESEARCH_ROUTE4_ROUTE5_FINAL_REPRESENTATION_2026-12-04.md
  - OPEN_METHOD_RESEARCH_NODE_GROUP_JOINT_CANDIDATE_COMPARISON_2026-12-04.md
  - OPEN_METHOD_RESEARCH_OVERLAPPING_GROUP_RELATION_REVIEW_2026-12-04.md
  - OPEN_METHOD_RESEARCH_GROUP_MEAN_MEMBER_RESIDUAL_2026-12-04.md
  - OPEN_METHOD_RESEARCH_SHARED_CONTEXT_RESIDUAL_SIMILARITY_2026-12-04.md

以上仅为近期探索索引，不代表历史研究已穷尽，也不构成新研究的限制。

## 五、下一轮工作接续

从六条路线和已有B/E论文资产重新开展开放式方法研究。不要默认延续最近的多深度或关系见证者构思，不要因为B资产丰富就预先倾向负样本方向，也不要因为近期群体研究较多就倾向E方向。

根据研究需要选择论文，真正理解成熟方法的完整训练组织，再主动发展合理的其他实现。输出少量经过充分思考的完整方法构思，不做机械论文清单，不快速制造多个浅层方向，也不把潜在问题和查重放在构思之前。

当前没有正式方法候选，没有启动训练，没有修改Suitable。