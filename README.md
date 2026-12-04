# W005：开放式GCL方法研究

**当前任务：** 利用已有GCL研究积累，主动发展不同的无监督节点级GCL学习方式，逐步形成有价值、设计合理且训练完整的方法。

## 当前状态

- 六条研究路线并列开放，不设预先优先级。
- B、E是论文资产的组织方式，不代表研究方向优先级，也不要求强制交叉。
- 此前多深度表示、群体关系、负样本集合和上下文关系见证者等具体构思均为历史探索，不是当前默认主线。
- 当前没有正式方法候选；未经授权不启动训练、不修改Suitable。

## 研究指导

- [W005当前状态](research/STATE.md)
- [研究指南](research/RESEARCH_GUIDE.md)
- [分支研究规则](AGENTS.md)
- [六条开放研究路线](research/OPEN_METHOD_RESEARCH_ROUTE_PORTFOLIO_2026-12-03.md)
- [项目目标与正式决策](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/main/research)

## 六条开放研究路线

1. **关系证据与节点比较方式：** 包括假负样本、困难负样本、可靠性、难度和不同关系证据如何影响节点比较角色。
2. **真实负样本集合的共同作用：** 包括挖掘、采样、数量、质量、难度分布、多样性及多个真实负样本如何共同提供区分信号。
3. **群体成员参与方式：** 包括成员逐个比较、聚合、代表作用、软成员关系和不同成员职责。
4. **多粒度学习任务：** 节点、邻域、群体、子图和全局对象如何承担不同任务。
5. **多来源表示学习：** 属性、拓扑、不同观察和不同层次表示如何共同训练并形成最终节点表示。
6. **训练过程中的动态变化：** 节点关系、候选角色、成员作用和任务参与如何随训练变化。

六条路线是研究视角，不是方法模块、固定分类或优先级。具体方法可以独立发展，也可以自然交叉；不要求每轮覆盖全部路线。

## B/E论文资产

- [B：节点比较关系与负样本学习论文资产（63份）](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/phase2/w005-b-negative-learning/research/w005_methods)
- [E：群体、成员与多粒度关系学习论文资产（68份）](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/phase2/w005-e-group-learning/research/w005_methods)
- [B/E论文资产综合梳理与路线重组](research/OPEN_METHOD_RESEARCH_BE_ASSET_REVIEW_AND_ROUTE_REBUILD_2026-12-03.md)

B、E是资料组织方式，不是技术路线边界。根据研究需要调用单篇论文和完整方法比较成果，不重新开展131篇论文综述。

## 历史方法探索

近期多深度表示、群体关系、负样本集合和上下文关系等探索保留在仓库中，详见STATE中的历史探索索引。历史构思可供参考，但不代表必须延续。

## 项目约束

遵守main中的正式项目目标与决策：真实同配属性图、无监督节点级GCL、不使用真实标签/真实类别数/标签派生训练信息、保留传统节点级真实负样本、冻结编码器线性评价、不以预测或遮蔽重建为核心任务，并遵守D001。

未经用户明确授权，不修改Suitable、不启动训练。