# Current Research State — 项目共同入口

- 更新日期：2026-12-04
- 当前活跃研究：W005，分支 [phase2/w005-open-gcl](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/phase2/w005-open-gcl)。
- 当前任务：利用已有 GCL 研究积累，开放式发展有依据、完整、可实现且值得研究的无监督节点级 GCL 方法。
- 当前没有正式确定的研究问题、方法框架、默认底座或唯一候选。

## 项目目标与正式约束

面向真实同配属性图，发展有独立贡献、改善冻结节点表示分类的完整无监督节点级 GCL。任务定义见 [RESEARCH_TOPIC](RESEARCH_TOPIC.md)，正式决策见 [DECISIONS](DECISIONS.md)。

- 遵守 D001：不主动重开以图传播与对比学习协同为核心的方向。
- 遵守 D002：保留传统节点级真实负样本学习作为方法基础，但不将其误作创新位置，也不固定 InfoNCE、双视图或 GRACE。
- 预训练不使用真实标签、真实类别数或标签派生信息；核心任务不采用预测或遮蔽重建。
- 主要评价冻结编码器后的节点线性分类；不使用测试集选择方法或参数。
- 未经用户明确授权，不修改 Suitable、不启动训练。

## 当前研究基础

- W005-B、W005-E、W005-F 的单篇论文资产和方向内研究成果。
- W005 阶段1通过验收的总体 GCL 研究认识、六项专题、研究问题地图和完整学习过程分析。
- P001–P202 逐篇论文研究问题记录及原始论文证据入口。
- B/E 论文资产综合梳理与路线重组成果。

这些成果用于理解 GCL 方法及其发展，不规定后续必须研究哪个专题或采用哪种方法。

## 当前工作入口

- [W005 当前状态](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/STATE.md)
- [W005 研究规则](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/AGENTS.md)
- [W005 方法研究报告索引](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/method-research/README.md)
- [W005 知识资产导航](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/knowledge/README.md)
- [分支说明](BRANCHES.md)

过去形成的具体方法构思和跨方向报告均作为历史资料按需调用，不构成当前主线。项目目标、正式约束和当前方法研究状态分别由 main 与 W005 的对应文件维护。
