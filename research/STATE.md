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
- [本次完整审查](REPOSITORY_AUDIT_2026-11-26.md)：75个文件及200条文献记录的结构基本可用，主要问题是完整方法知识转入构思时被简化、局部试验多而成熟完整方法参照不足、后续更正与用户反馈未回写入口。已修实验导航、关键证据条目和历史报告附注；没有新的实验授权或正式选题。

## 3. 生效的正式决策

以 [DECISIONS](DECISIONS.md) 原文为准。D008 调整研究定位及推进方式，部分替代 D005 的旧主题锚定和阶段安排；D005 的 A/B 定位与具体候选处置保留。D001 排除传播—对比冲突/传播预对齐/传播依赖校正；普通 GNN 可用。D002 的独立方向二、三专题暂停；D003 按持续发展而非寻找空白判断研究；D004 是历史已完成事项；D007 暂停固定维度分工。实验分支 [D006](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/7edd8c59ef4b4a4aa8a1349ac2b35970eab33d0d/research/DECISIONS.md) 限于弱袋 v1。其他助手建议及未选定候选不自动升级为正式决策。

## 4. 下一步：开展具体方法研究

下一轮建议围绕一项完整成熟学习方式，发展到能够具体判断的程度。当前独立建议可先以LCN所代表的同一编码器内部层次学习为临时研究对象；相关任务、梯度路径和最终深层读出已有记录，见[A综合 §3.3](PHASE3_A_SYNTHESIS_2026-11-26.md)。Str-GCL、Node Similarity等按实际问题作为不同成熟参照，不要求组合或全部复现。这是研究投入建议，未获用户选定为方向，不预设LCN存在缺陷或必须新增层间目标；其他有依据的学习思想仍可选。

实际产出应说明原方法怎样学习、哪些作用已有依据，准备保留与发展什么、为什么值得学习、最终冻结表示如何形成，以及最关键的不确定性。若没有足够理由推荐，应明确说明并保留新的认识；不要求用户先选抽象标题再补机制，不靠公式差异或长风险清单替代研究判断。保持开放不意味着每轮清空工作对象；围绕具体疑问完成有结论的研究后，再决定深化、拓宽或停止。

对用户认可的研究工作可尽早比较最相关的完整成熟方法和必要简单参照，不要求先有新方法定稿；由GPT说明依据和目标，Codex执行经授权的有限实验。不要全量复现论文库或重跑已停止候选。未来实验按[实验入口与模板](../experiments/README.md)明确读出、选参指标、独立种子、历史测试暴露及最终评价边界；当前无待自动执行的训练。具体理由见[审查 §4](REPOSITORY_AUDIT_2026-11-26.md#4-下一次研究怎样进行)。

## 5. 新对话恢复入口

先读 [AGENTS](../AGENTS.md)、本文件、[RESEARCH_TOPIC](RESEARCH_TOPIC.md)、[DECISIONS](DECISIONS.md)，再由 [RESEARCH_GUIDE](RESEARCH_GUIDE.md) 按实际研究工作选择原报告、实验及成熟方法。具体机制查 [LEARNING_MECHANISM_INDEX](LEARNING_MECHANISM_INDEX.md)，论文查 [INDEX](../literature/INDEX.csv)；按需核原文与代码。不要把历史阶段划分、索引中的 OPEN/ESTABLISHED 等历史判断或旧候选变成新研究边界。

本次调整前的当前状态见 [ad620824 快照](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/ad6208241486f177b101e1988454425267eba7df/research/STATE.md)。更早长状态见 [3f6baa4 快照](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/3f6baa4ce3fa0a45e218b38875c16eae022d33b2/research/STATE.md)；旧报告中对原 STATE §8 的引用仅指历史快照。
