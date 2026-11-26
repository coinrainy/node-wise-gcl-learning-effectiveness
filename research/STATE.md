# Current Research State

> 工作分支：`phase2/integrated-review`  
> 最近更新：2026-11-26  
> **唯一当前状态入口。** 历史过程见 [LOG](LOG.md)，知识与案例见 [RESEARCH_GUIDE](RESEARCH_GUIDE.md)。

## 1. 目标与任务

以 [RESEARCH_TOPIC](RESEARCH_TOPIC.md) 和正式决策 D008 为准：面向真实同配属性图的无监督节点级 GCL，发展有独立贡献、能改善冻结节点表示分类的完整方法。具体研究主题保持开放；原节点间学习效果差异仅保留为研究视角，不要求新方法围绕它展开。近期优先形成一个值得发展的核心研究点，再考察学位论文总体主题及后续相关独立研究点。

预训练不使用真实标签、类别数及标签派生监督，保留真实节点级负样本；冻结线性分类，测试不参与选方法/参数/检查点。预测、遮蔽重建及 D001 排除方向不重启；图增强非默认创新入口。除此不预设机制、框架或创新位置。

## 2. 当前研究状态

**原有五阶段研究安排已结束，转为围绕具体研究工作持续发展方法。** 用户对近期研究结果与方式不满意，已授权本次定位及研究组织调整（[D008](DECISIONS.md#d008--调整研究定位与推进方式结束原有五阶段安排)）。已有阶段报告及实验保留为研究资产，不是当前任务清单。尚无用户认可的核心论文方法、最终学位论文主题或待执行的新实验。

- 论文索引保留200个 canonical 记录，阅读进度与证据等级分开。已有研究涉及完整成熟方法、表示学习、关系组织、群体与训练过程；A/B 仅为知识视角。按实际问题调用，不必重建论文池或重读全部报告。
- [历史 H/Z 实验整合](PHASE5_EXPERIMENT_LITERATURE_CROSS_INTEGRATION_2026-11-26.md) 及[群体弱袋实验复核](PHASE5_GROUP_WEAK_RELATION_EXPERIMENT_REVIEW_2026-11-26.md) 保留正面结果、失败及协议边界。弱袋 v1 在106次训练后未获得结构分袋独立收益，停止具体实现；无待运行的 Photo 扩展。不否定相关宽泛方向。
- 固定维度分工、双端判别、SIGNA/RELGCL 局部候选不默认续接；关系传递、support/query、共享特征及参照式编码等均为未选定储备，详情及用户反馈见 [RESEARCH_GUIDE §3](RESEARCH_GUIDE.md#3-构思历史和候选去留)。不能将最近候选自动设为下一轮主线。用户强调抽象思想不足以判断，应给出具体学习过程。
- 历史证据修正仍有效：[构思与证据复盘](PHASE5_RESEARCH_WORKFLOW_REVIEW_2026-11-26.md)；旧 Suitable 多项结果是 test-guided 开发/单种子，Cora 既有测试已开放。历史结果用于研究认识，不称新方法盲测。

## 3. 生效的正式决策

以 [DECISIONS](DECISIONS.md) 原文为准。D008 调整研究定位及推进方式，部分替代 D005 的旧主题锚定和阶段安排；D005 的 A/B 定位与具体候选处置保留。D001 排除传播—对比冲突/传播预对齐/传播依赖校正；普通 GNN 可用。D002 的独立方向二、三专题暂停；D003 按持续发展而非寻找空白判断研究；D004 是历史已完成事项；D007 暂停固定维度分工。实验分支 [D006](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/7edd8c59ef4b4a4aa8a1349ac2b35970eab33d0d/research/DECISIONS.md) 限于弱袋 v1。其他助手建议及未选定候选不自动升级为正式决策。

## 4. 下一步：开展具体方法研究

优先从已有完整且有实际研究价值的 GCL 方法或重要研究问题出发，发展有研究依据的核心学习思想。成熟方法上的持续发展是当前建议的起点，不是唯一研究方式；可自主借鉴其他机器学习领域或可信实验，也可开拓其他有价值的问题。

在具体研究中结合文献、成熟替代、历史实验与方法构思，充分发展值得尝试的学习方式，不为形式差异改造成熟机制。让用户能够判断模型实际如何学习、改变和保留哪些机制、为什么可能改善分类、如何形成最终冻结表示及有何实质贡献。无需在候选阶段证明收益或规定全部公式实现；不以抽象名称、泛泛综述或大范围复盘代替具体研究。根据研究进展决定深化、比较、拓宽或停止，不固定候选数和研究步骤。

对用户认可的研究工作可尽早比较成熟方法和开展必要实验；由 GPT 说明研究依据及目标、Codex 负责经用户授权的实现和有限实验，结果反过来指导方法发展。未来实验预先设定开发与未使用的最终评价边界，并使用可比、有竞争力的对照。

## 5. 新对话恢复入口

先读 [AGENTS](../AGENTS.md)、本文件、[RESEARCH_TOPIC](RESEARCH_TOPIC.md)、[DECISIONS](DECISIONS.md)，再由 [RESEARCH_GUIDE](RESEARCH_GUIDE.md) 按实际研究工作选择原报告、实验及成熟方法。具体机制查 [LEARNING_MECHANISM_INDEX](LEARNING_MECHANISM_INDEX.md)，论文查 [INDEX](../literature/INDEX.csv)；按需核原文与代码。不要把历史阶段划分、索引中的 OPEN/ESTABLISHED 等历史判断或旧候选变成新研究边界。

本次调整前的当前状态见 [ad620824 快照](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/ad6208241486f177b101e1988454425267eba7df/research/STATE.md)。更早长状态见 [3f6baa4 快照](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/3f6baa4ce3fa0a45e218b38875c16eae022d33b2/research/STATE.md)；旧报告中对原 STATE §8 的引用仅指历史快照。
