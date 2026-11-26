# Current Research State

> 工作分支：`phase2/integrated-review`  
> 最近更新：2026-11-26  
> **唯一当前状态入口。** 历史过程见 [LOG](LOG.md)，知识与案例见 [RESEARCH_GUIDE](RESEARCH_GUIDE.md)。

## 1. 目标与任务

以 [RESEARCH_TOPIC.md](RESEARCH_TOPIC.md) 为准：面向真实同配属性图的无监督节点级 GCL，研究不同节点的学习条件和作用如何影响最终表示，发展有独立贡献、能改善冻结节点表示分类的完整方法。预训练不使用真实标签、类别数及标签派生监督，保留传统真实节点级负样本；冻结线性分类，测试不参与选方法/参数/检查点。预测、遮蔽重建及 D001 排除方向不重启；图增强非默认创新入口。除此不预设机制、框架、创新位置或节点差异必须消除。

## 2. 当前研究状态

**第一至第四阶段知识建设和综合已完成；第五阶段为开放式方法发展。当前没有选定论文方法，也没有待执行的新实验。** 已完成 [方法构思复盘与仓库指导改进](PHASE5_RESEARCH_WORKFLOW_REVIEW_2026-11-26.md)，现已恢复开放方法探索。最新探索：[开放式核心学习思想探索](PHASE5_OPEN_CORE_IDEAS_SHARED_FEATURES_COMPARATIVE_ENCODING_2026-11-26.md)：保留两个未选定的学习思想，一是节点共同形成并复用可组合的判别特征，二是让真实参照节点参与节点表示形成，而不只是承担损失中的负样本角色。分别以 NCL（视觉无监督冻结线性评价）及 GCFormer（有监督图节点分类）为主要定向依据，不能将已有结果当作本任务验证。尚未确定实现、独立贡献或实验。用户反馈仅描述核心思想不足以有效判断；展示候选前应给出足够具体的学习机制、图节点例子、输入到冻结表示的过程及成熟替代方式，不必先锁定技术细节。两个思想未选定，不默认合并或推进。SIGNA、RELGCL 两个具体候选按用户反馈暂不优先推进；此前 support/query 判别与关系传递仍为普通候选。

- 用户明确质疑并暂停[固定维度分工](PHASE5_TASK_SCOPED_REPRESENTATION_GCL_2026-11-26.md)（D007）：额外身份任务缺必要性，固定前缀缺优于成熟投影头的依据，不继续变体或实验。用户此前对双端判别不感兴趣；其他历史候选去留及原因集中在 [RESEARCH_GUIDE §3](RESEARCH_GUIDE.md#3-构思历史和候选去留)。
- [群体弱袋 v1 实验](PHASE5_GROUP_WEAK_RELATION_EXPERIMENT_REVIEW_2026-11-26.md) 已完成：106次训练、5独立确认编码器，Cora weak_struct83.2113 vs strong83.2694；按预定条件停止具体实现（实验分支 D006），没有待运行的 Photo 扩展。不否定群体筛选、群体关系或其他节点学习方式。
- 研究知识已包含成熟 GCL 完整机制、论文持续改进案例、不同任务/表示/正负关系与节点参与的学习作用，以及历史实验的边界。A/B 只是知识视角。以后不以最新候选、正样本、负样本、表示分工、群体、双编码器或任何实现为默认创新位置。
- 论文索引200个 canonical 记录，阅读进度与证据等级分开。见 [INDEX](../literature/INDEX.csv)、[记录规范](../literature/README.md) 及 [证据修正](PHASE5_RESEARCH_WORKFLOW_REVIEW_2026-11-26.md)。历史复盘核查过8项既有条目。本轮定向核 NCL、GCFormer 原文及相关图领域近邻摘要，恢复历史 CDLG、GRASS、FB-GCL 和实验认识；证据边界见最新探索报告；未审计全部200篇。

## 3. 生效的正式决策

以 [DECISIONS.md](DECISIONS.md) 原文为准。D001 排除传播—对比冲突/传播预对齐/传播依赖校正；普通 GNN 可用。D002 暂停独立方向二、三专题，不关闭相关宽泛方向。D003 按持续发展而非寻找空白判断研究。D004 第三阶段优先探索完成。D005 回到原始节点学习效果主题，A/B 非必做模块；历史具体关系协调候选暂停。D007 暂停固定维度分工。实验分支 [D006](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/7edd8c59ef4b4a4aa8a1349ac2b35970eab33d0d/research/DECISIONS.md) 限于弱袋 v1，不复制为宽泛方向排除。助手建议及未选定候选不自动升级为正式决策。

## 4. 下一步

继续开放方法探索时，按照更新后的 AGENTS 和知识入口，从已有完整 GCL 研究、成熟思想与真实历史实验出发，开放联想并比较不同合理学习方式；在选择设计之前理解原有机制、替代方式及相近失败原因，避免以新机制本身为目的。没有明确有价值的候选不强行提出；有合理依据的假设可以在用户认可后有限验证，不要求事先证明效果。当前无需再做大范围综述或另一次同类复盘，不指定必须继承某篇论文或候选。

未决问题：尚无具有稳定独立分类收益的核心方法；重要近邻的机制或协议按具体研究需要补核；旧 Suitable 多项结果为内部开发/单种子，当前 Cora test 已经开放。未来新方法预先设定开发和未使用的最终评价边界，不能将旧数据的重复评价称作盲测。

## 5. 新对话如何恢复

1. [AGENTS](../AGENTS.md)、本文件、[RESEARCH_TOPIC](RESEARCH_TOPIC.md)、[DECISIONS](DECISIONS.md)。
2. [RESEARCH_GUIDE](RESEARCH_GUIDE.md)：跨阶段知识入口、按实际学习行为组织的历史证据、候选去留。根据本轮任务选择相关综合和原始报告；开放探索应兼顾不同成熟学习方式，而非只读最后几个候选。
3. 具体机制查 [LEARNING_MECHANISM_INDEX](LEARNING_MECHANISM_INDEX.md)，论文查 [INDEX](../literature/INDEX.csv)，证据边界查 [本轮复盘](PHASE5_RESEARCH_WORKFLOW_REVIEW_2026-11-26.md)。按需获取原文/代码。无需每轮从头阅读 LOG 或所有论文。

旧长状态完整保留于 [3f6baa4 快照](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/3f6baa4ce3fa0a45e218b38875c16eae022d33b2/research/STATE.md)；旧报告中对原 STATE §8 的引用仅指历史快照。以后 STATE 只保留当前信息，不累计阶段流水账。
