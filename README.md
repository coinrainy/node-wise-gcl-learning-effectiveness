# W005-F：学习任务与训练组织知识资产

<badge color="success">方向内部研究已完成</badge>

F分支整理不同学习要求如何共同形成节点表示，包括比较对象和任务的区别、不同表示来源承担的职责、多个目标怎样影响共享参数、训练过程如何组织，以及哪些表示最终进入冻结节点读出。

多视图不自动等于多任务；多个损失不自动代表独立学习要求；训练中参与的表示也不一定进入最终readout。需要追踪完整训练过程和实际梯度路径。

## 当前状态

- F-R1至R29关联方法研究已完成；
- S3.1统一学习任务地图、84项资产映射及反向检查已完成；
- S3.2学习对象、关系作用位置、训练协调、梯度路径和最终读出的比较与综合已完成；
- S3.3分支内部质量收尾和发展观察入口成熟度审查已完成；
- 当前暂无待执行任务，保持暂停。

## 主要入口

- [F当前STATE](research/STATE.md)：本分支完成情况、主要认识和证据边界。
- [单篇方法与项目资产目录](research/w005_methods/README.md)：84项本地方法/项目资产及证据状态。
- [F去重资产索引](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/W005_F_DEDUPLICATED_ASSET_INDEX_2026-11-29.md)：跨分支去重后的总体导航。
- [F-S3.2完整学习组织综合](research/W005_F_S3_2_R3_INTEGRATED_LEARNING_ORGANIZATION_AND_EVIDENCE_2026-11-29.md)：任务对象、训练协调、梯度路径和最终读出的综合。
- [W005阶段1总体认识](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/W005_STAGE1_FINAL_OVERALL_GCL_UNDERSTANDING_2026-11-29.md)
- [F研究指南](research/RESEARCH_GUIDE.md) · [历史过程LOG](research/LOG.md)

## 继续使用本分支时

项目级研究目标、正式约束和协作规则以[main AGENTS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/AGENTS.md)、[RESEARCH_TOPIC](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/RESEARCH_TOPIC.md)、[SHARED_METHOD_DEVELOPMENT](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/SHARED_METHOD_DEVELOPMENT.md)为准。

W005阶段1的资料隔离已结束。若用户重新启动F方向，应先明确具体研究问题，再按需调用单篇资产、原论文、作者代码及相关历史实验；不自动恢复四个观察入口为固定候选，也不自动启动方法或实验。
