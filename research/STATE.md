> **ARCHIVED STATE SNAPSHOT:** This file records the state of `phase2/integrated-review` at the time this branch was last active. Its old research stages, candidate directions and next steps are not current instructions. Use [W005 current STATE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/STATE.md).

# Current Research State

> **2026-11-28 整体整合（当前生效）**：从成熟完整 GCL 和已有效学习方式发展方法，不预设 GRACE、H/Z 或其他默认开发底座。共同证据、方法资产及跨 W 协作见 [main 共同研究基础](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/SHARED_METHOD_DEVELOPMENT.md)，已同步 AGENTS。历史状态、建议及候选保留，旧默认底座/旧下一步不自动恢复；本轮未新增实验授权。

W001 已完成25轮及两次实验；本次不新增轮次，不重新打开R21/R24/R25。按共同知识入口恢复研究，利用历史有效完整配方、GraphECL等成熟方法及其他W的实际实验，选择有依据的不同学习方式；GraphECL只是例子，不是指定下一方案。

> 工作分支：`phase2/integrated-review`  
> 最近更新：2026-11-28  
> **唯一当前状态入口。** 历史过程见 [LOG](LOG.md)，知识与案例见 [RESEARCH_GUIDE](RESEARCH_GUIDE.md)。

## 1. 目标与任务

以 [RESEARCH_TOPIC](RESEARCH_TOPIC.md) 和正式决策 D008 为准：面向真实同配属性图的无监督节点级 GCL，发展有独立贡献、能改善冻结节点表示分类的完整方法。具体研究主题保持开放；原节点间学习效果差异仅保留为研究视角，不要求新方法围绕它展开。近期优先形成一个值得发展的核心研究点，再考察学位论文总体主题及后续相关独立研究点。

预训练不使用真实标签、类别数及标签派生监督，保留真实节点级负样本；冻结线性分类，测试不参与选方法/参数/检查点。预测、遮蔽重建及 D001 排除方向不重启；图增强非默认创新入口。除此不预设机制、框架或创新位置。

根据用户确认的 [D011](DECISIONS.md#d011--w001-从成熟完整学习方式发展方法)，W001不再预设GRACE或其他默认方法底座。根据已有完整GCL学习机制、研究目的和实际证据选择合适框架，GRACE及历史H/Z仍为可选开发与比较框架。继承成熟合理机制，重视实际学习行为及最终节点表示；不回头重构旧实验。

## 2. 当前研究状态

**原有五阶段研究安排已结束，转为围绕具体研究工作持续发展方法。** 用户对近期研究结果与方式不满意，已授权研究定位及组织调整（[D008](DECISIONS.md#d008--调整研究定位与推进方式结束原有五阶段安排)），随后授权建立可追踪的持续研究工作机制（[D009](DECISIONS.md#d009--以具体研究工作为单位持续推进与主动纠偏)）。已有阶段报告及实验保留为研究资产，不是当前任务清单。用户已认可群体成员关系辅助节点学习的核心思想，并明确要求W001从纯构思转入GPT与Codex实验协同发展。此前群体竞争任务的 Codex 实验已完成；R24/R25 经 GPT 方法研究后再次进入协同实验研究，第二次实际实验及GPT复核已完成，用户同意调整方法构思方式；本轮完成整体复盘并重新开放成熟完整方法的发展，未正式选定论文方法或学位论文主题。

- 论文索引保留208个 canonical 记录，阅读进度与证据等级分开。已有研究涉及完整成熟方法、表示学习、关系组织、群体与训练过程；A/B 仅为知识视角。按实际问题调用，不必重建论文池或重读全部报告。
- [历史 H/Z 实验整合](PHASE5_EXPERIMENT_LITERATURE_CROSS_INTEGRATION_2026-11-26.md) 及[群体弱袋实验复核](PHASE5_GROUP_WEAK_RELATION_EXPERIMENT_REVIEW_2026-11-26.md) 保留正面结果、失败及协议边界。弱袋 v1 在106次训练后未获得结构分袋独立收益，停止具体实现；无待运行的 Photo 扩展。不否定相关宽泛方向。
- 固定维度分工、双端判别、SIGNA/RELGCL 局部候选不默认续接；关系传递、support/query、共享特征及参照式编码等均为未选定储备，详情及用户反馈见 [RESEARCH_GUIDE §3](RESEARCH_GUIDE.md#3-构思历史和候选去留)。不能将最近候选自动设为下一轮主线。用户强调抽象思想不足以判断，应给出具体学习过程。
- 历史证据修正仍有效：[构思与证据复盘](PHASE5_RESEARCH_WORKFLOW_REVIEW_2026-11-26.md)；旧 Suitable 多项结果是 test-guided 开发/单种子，Cora 既有测试已开放。历史结果用于研究认识，不称新方法盲测。
- [2026-11-26历史审查](REPOSITORY_AUDIT_2026-11-26.md)保留当时知识转用与证据入口问题；[第六轮两仓库整合](W001_CROSS_REPOSITORY_METHOD_IDEAS_2026-11-27.md)已更新实验版本：Suitable在47050415已有NF-N2N、GraphECL、SP-GCL、FB-GCL完整参照，仍缺匹配研究预算、多图多种子的系统比较。最新[Suitable实验现象梳理](https://github.com/coinrainy/Suitable/blob/2c519a1f04bc9b41e054fa1d569b95c4fd30f2c8/reports/experiment_phenomena/README.md)（2c519a1f）进一步核实历史20种子Cora上下文比较同时改变增强、H权重和图消息权重，不能作为纯正目标增益；R6已附证据修正。不能继续笼统称缺少完整方法参照。第六轮对当时63份主题报告分工完整阅读，实验266个目录清点、245份主要结果检索及关键原始结果/代码深读；范围边界见报告。

## 3. 生效的正式决策

以 [DECISIONS](DECISIONS.md) 原文为准。D008 调整研究定位及推进方式，部分替代 D005 的旧主题锚定和阶段安排；D005 的 A/B 定位与具体候选处置保留。D001 排除传播—对比冲突/传播预对齐/传播依赖校正；普通 GNN 可用。D002 的独立方向二、三专题暂停；D003 按持续发展而非寻找空白判断研究；D004 是历史已完成事项；D007 暂停固定维度分工。实验分支 [D006](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/7edd8c59ef4b4a4aa8a1349ac2b35970eab33d0d/research/DECISIONS.md) 限于弱袋 v1。D009 定义持续研究工作与主动纠偏；D011 落实W001整体复盘、取消默认底座及具体实验暂停，长期任务和正式选题权不变。其他助手建议及未选定候选不自动升级为正式决策。

## 4. 当前研究工作：W001 — 发展可具体判断的 GCL 方法候选

> ACTIVE（两次实验结束后的整体复盘完成；从成熟完整方法重新开展构思，未正式选题）。依据 D008、D009、D011。

**最新用户反馈及执行提醒。** 用户指出许多实验中的设计问题本可避免，近期在GRACE上的改法效果远低于预期；同意暂停当前具体候选实验投入、整体复盘及改变方法产生方式。本轮完成[整体复盘与实际研究方式调整](W001_METHOD_DEVELOPMENT_RESET_2026-11-28.md)，取消W001默认GRACE底座，不以另一强基线替换它。负样本、群体成员、多层次表示、不同学习任务的已确认研究兴趣继续开放。不重复综述或再建固定阶段流程，直接从完整成熟方法发展可判断的新学习方式。

| 项目 | 当前记录 |
|---|---|
| 工作目标 | 发展有独立贡献和冻结节点分类潜力的完整无监督GCL方法，供用户选择核心研究点。 |
| 两次实验实际状态 | [R21群体竞争](https://github.com/coinrainy/Suitable/blob/ec862dd43e48c83c28a44675c6e1a1db9b529c0a/reports/w001/report.md)：285训练分支；[R24/R25负集合](https://github.com/coinrainy/Suitable/blob/90178214d6fd5531de994a5447bd0c04b26d1128/reports/w001_negative_set/report.md)：111训练分支（8实际初始化/前缀）。均已结束；396不是独立训练次数。具体实现和新增证据见[第二次GPT核查](W001_NEGATIVE_SET_EXPERIMENT_REVIEW_2026-11-28.md)。 |
| 关键反例及正面线索 | R21局部集中困难负不利、全图随机替换恢复；R24原配方+0.3210pp、适配配方+0.0617pp，实质接近全局key密度；R25 facility不超同池质量/简单多样性，代表首末重叠15.94–35.41%→71.54–76.92%；BMM软权移作硬选择有负面结果；最终输入密度五种子+0.0889但新增两种子不如置换。保留有限正面线索，当前具体实现链不再默认投入。 |
| 整体复盘认识 | 可提前发现的定义/等价/退化与角色读出问题、最小实际检查可暴露的数值和信息源问题、真实效果未知是三类问题。历史研究已反复发现基础配方、目标及读出共同决定效果；同配方Cora10种子仅正目标+0.4746pp等正面证据仍有效（历史测试开发，不外推）。不把改变关系/代理指标当分类收益，也不因局部失败否定方向。 |
| 框架选择 | 已按D011取消W001默认GRACE；不设新的全局强基线。优先从成熟完整学习方式的实际价值出发，保留已有效的架构与学习机制，再发展方法。GRACE/HZ均可选；编码、正负关系、任务组织和学习过程均开放。 |
| 可利用成熟资产 | [复盘§4](W001_METHOD_DEVELOPMENT_RESET_2026-11-28.md#4-完整方法实际资产从它们的学习过程出发)重新核对GraphECL、FB-GCL v3、SP-GCL、NF-N2N原结果；均为历史内部协议，不是等预算公平排名或新实验。GraphECL原文跨模型架构下广义对比消融有明确作者依据；FB-GCL完整结构目标涉及重构，N2N/NF-N2N须区分标签与真实负边界；DCMSL等完整群体/多任务机制开放。优先理解与继承有效学习组织，不把以上名单变成新的固定候选范围。 |
| 下一具体研究 | 建议以GraphECL为一个可实际深入的完整例子，同时发展有价值的不同完整群体、多任务或多来源方法；必要时选择其他更适合的成熟工作。直接从现有完整方法的学习目的及正面依据发展具体方案，采用轻量整体审查及时修订，不默认移回GRACE。不要求一定形成新候选或立即实验。 |
| 研究检查 | 累计25轮实质方法研究；本轮第十次阶段检查及方式调整，检查后0轮，canonical208。不把复盘算R26。 |
| 权限 | 用户同意当前复盘与研究方式调整、暂停本轮具体实现链默认训练；新增D011及替换式AGENTS调整，未关闭宽泛方向、未确定论文方法、未启动训练或授权设备；仅改W001分支，main、W002/W003/W004及Suitable不改。 |

### 本轮之后的下一步（不替代 W001 目标）

直接开展基于成熟完整GCL学习方式的方法发展，而非再次大量文献罗列、仅修正负样本权重或选择全局最强基线。优先理解选中成熟方法的整体机制、实际实验收益及组成作用，并在其基础上进行多角度构思与必要修订，明确最终分类表示如何受益。若有值得投入的完整候选，经轻量审查后交用户判断，允许在授权下较早进行有限实际比较；不为每个尚无根据的候选开实验Goal。用户仍决定方向及投入。

## 5. 新对话恢复入口

先读 [AGENTS](../AGENTS.md)（特别是当前研究方式与协作规则）、本文件（特别是 §4 当前工作锚点）、[RESEARCH_TOPIC](RESEARCH_TOPIC.md)、[DECISIONS](DECISIONS.md)，再由 [RESEARCH_GUIDE](RESEARCH_GUIDE.md) 按实际研究工作选择原报告、实验及成熟方法。具体机制查 [LEARNING_MECHANISM_INDEX](LEARNING_MECHANISM_INDEX.md)，论文查 [INDEX](../literature/INDEX.csv)；按需核原文与代码。不要把历史阶段划分、索引中的 OPEN/ESTABLISHED 等历史判断或旧候选变成新研究边界。

本次调整前的当前状态见 [ad620824 快照](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/ad6208241486f177b101e1988454425267eba7df/research/STATE.md)。更早长状态见 [3f6baa4 快照](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/3f6baa4ce3fa0a45e218b38875c16eae022d33b2/research/STATE.md)；旧报告中对原 STATE §8 的引用仅指历史快照。



