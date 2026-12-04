# W005：开放式GCL方法研究

**当前任务：** 利用已有GCL研究积累，主动发展不同的无监督节点级GCL学习方式，逐步形成有价值、设计合理且训练完整的方法。

## 新对话背景恢复

建议默认读取以下文件：

1. main：AGENTS.md、research/RESEARCH_TOPIC.md、research/DECISIONS.md；
2. W005：AGENTS.md、research/STATE.md、research/OPEN_METHOD_RESEARCH_ROUTE_PORTFOLIO_2026-12-03.md。

README用于导航，不需要作为独立背景材料重复阅读。RESEARCH_GUIDE.md是补充指导，只有需要进一步确认研究方式时再读取。历史具体方法报告不默认加载，按当前研究问题定向调用。

## 当前状态

- 六条研究路线并列开放，不设预先优先级。
- B、E是论文资产的组织方式，不代表研究方向优先级，也不要求强制交叉。
- 没有确定正式方法候选或默认延续的具体方法主线。
- 未经授权不启动训练、不修改Suitable。

## 六条开放研究路线

1. **关系证据与节点比较方式：** 节点对关系及比较角色，包括假负样本、困难负样本、可靠性和不同关系证据。
2. **真实负样本集合的共同作用：** 真实负样本的挖掘、采样、数量、质量、难度分布、多样性及共同区分信号。
3. **群体成员参与方式：** 成员逐个比较、聚合、代表作用、软成员关系和不同成员职责。
4. **多粒度学习任务：** 节点、邻域、群体、子图和全局对象的任务分工与协同。
5. **多来源表示学习：** 属性、拓扑、不同观察和不同网络层表示如何共同训练并形成最终节点表示。
6. **训练过程中的动态变化：** 上述关系、候选角色、成员作用和任务参与如何随训练变化。

路线1侧重节点对关系，路线2侧重多个真实负样本共同作用；路线3侧重群体成员职责，路线4侧重不同粒度任务；路线5侧重表示来源；路线6是贯穿其他路线的动态视角。六条路线不是固定分类、模块或优先级。

## B/E论文资产

- [B：节点比较关系与负样本学习论文资产（63份）](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/phase2/w005-b-negative-learning/research/w005_methods)
- [E：群体、成员与多粒度关系学习论文资产（68份）](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/phase2/w005-e-group-learning/research/w005_methods)
- [B/E论文资产综合梳理与路线重组](research/OPEN_METHOD_RESEARCH_BE_ASSET_REVIEW_AND_ROUTE_REBUILD_2026-12-03.md)

B/E是资料组织方式，不是技术路线边界。根据研究需要调用单篇论文和完整方法比较成果，不重新开展131篇论文综述。

## 研究指导

- [W005研究指南](research/RESEARCH_GUIDE.md)
- [六条路线详细说明](research/OPEN_METHOD_RESEARCH_ROUTE_PORTFOLIO_2026-12-03.md)
- [当前研究状态](research/STATE.md)
- [分支研究规则](AGENTS.md)
- [项目目标与正式决策](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/main/research)

## 历史研究资料

此前的具体方法构思均保留在仓库中，但不属于默认背景恢复内容。只有当前研究需要时才定向查阅。