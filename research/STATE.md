# Current Research State

> 工作分支：`phase2/integrated-review`  
> 最近更新：2026-11-28  
> **唯一当前状态入口。** 历史过程见 [LOG](LOG.md)，知识与案例见 [RESEARCH_GUIDE](RESEARCH_GUIDE.md)。

## 1. 目标与任务

以 [RESEARCH_TOPIC](RESEARCH_TOPIC.md) 和正式决策 D008 为准：面向真实同配属性图的无监督节点级 GCL，发展有独立贡献、能改善冻结节点表示分类的完整方法。具体研究主题保持开放；原节点间学习效果差异仅保留为研究视角，不要求新方法围绕它展开。近期优先形成一个值得发展的核心研究点，再考察学位论文总体主题及后续相关独立研究点。

预训练不使用真实标签、类别数及标签派生监督，保留真实节点级负样本；冻结线性分类，测试不参与选方法/参数/检查点。预测、遮蔽重建及 D001 排除方向不重启；图增强非默认创新入口。除此不预设机制、框架或创新位置。

后续新方法开发默认优先以 GRACE 为起点；具体学习问题更适合其他成熟完整框架时，可按其学习目标选择。W001 已授权的当前工作及既有实验继续按本分支 STATE 和交接记录执行，不因默认底座调整而回头重构历史实验。全局方法开发原则见 [AGENTS §3](../AGENTS.md)，正式记录见 [W003 D010](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w003-open-gcl/research/DECISIONS.md#d010--默认以-grace-作为方法开发底座不强制采用-w001-hz-配方)。

## 2. 当前研究状态

**原有五阶段研究安排已结束，转为围绕具体研究工作持续发展方法。** 用户对近期研究结果与方式不满意，已授权研究定位及组织调整（[D008](DECISIONS.md#d008--调整研究定位与推进方式结束原有五阶段安排)），随后授权建立可追踪的持续研究工作机制（[D009](DECISIONS.md#d009--以具体研究工作为单位持续推进与主动纠偏)）。已有阶段报告及实验保留为研究资产，不是当前任务清单。用户已认可群体成员关系辅助节点学习的核心思想，并明确要求W001从纯构思转入GPT与Codex实验协同发展。Codex实际实验已完成，当前返回GPT进行实验反馈驱动的方法研究，未正式选定论文方法或学位论文主题。

- 论文索引保留208个 canonical 记录，阅读进度与证据等级分开。已有研究涉及完整成熟方法、表示学习、关系组织、群体与训练过程；A/B 仅为知识视角。按实际问题调用，不必重建论文池或重读全部报告。
- [历史 H/Z 实验整合](PHASE5_EXPERIMENT_LITERATURE_CROSS_INTEGRATION_2026-11-26.md) 及[群体弱袋实验复核](PHASE5_GROUP_WEAK_RELATION_EXPERIMENT_REVIEW_2026-11-26.md) 保留正面结果、失败及协议边界。弱袋 v1 在106次训练后未获得结构分袋独立收益，停止具体实现；无待运行的 Photo 扩展。不否定相关宽泛方向。
- 固定维度分工、双端判别、SIGNA/RELGCL 局部候选不默认续接；关系传递、support/query、共享特征及参照式编码等均为未选定储备，详情及用户反馈见 [RESEARCH_GUIDE §3](RESEARCH_GUIDE.md#3-构思历史和候选去留)。不能将最近候选自动设为下一轮主线。用户强调抽象思想不足以判断，应给出具体学习过程。
- 历史证据修正仍有效：[构思与证据复盘](PHASE5_RESEARCH_WORKFLOW_REVIEW_2026-11-26.md)；旧 Suitable 多项结果是 test-guided 开发/单种子，Cora 既有测试已开放。历史结果用于研究认识，不称新方法盲测。
- [2026-11-26历史审查](REPOSITORY_AUDIT_2026-11-26.md)保留当时知识转用与证据入口问题；[第六轮两仓库整合](W001_CROSS_REPOSITORY_METHOD_IDEAS_2026-11-27.md)已更新实验版本：Suitable在47050415已有NF-N2N、GraphECL、SP-GCL、FB-GCL完整参照，仍缺匹配研究预算、多图多种子的系统比较。最新[Suitable实验现象梳理](https://github.com/coinrainy/Suitable/blob/2c519a1f04bc9b41e054fa1d569b95c4fd30f2c8/reports/experiment_phenomena/README.md)（2c519a1f）进一步核实历史20种子Cora上下文比较同时改变增强、H权重和图消息权重，不能作为纯正目标增益；R6已附证据修正。不能继续笼统称缺少完整方法参照。第六轮对当时63份主题报告分工完整阅读，实验266个目录清点、245份主要结果检索及关键原始结果/代码深读；范围边界见报告。

## 3. 生效的正式决策

以 [DECISIONS](DECISIONS.md) 原文为准。D008 调整研究定位及推进方式，部分替代 D005 的旧主题锚定和阶段安排；D005 的 A/B 定位与具体候选处置保留。D001 排除传播—对比冲突/传播预对齐/传播依赖校正；普通 GNN 可用。D002 的独立方向二、三专题暂停；D003 按持续发展而非寻找空白判断研究；D004 是历史已完成事项；D007 暂停固定维度分工。实验分支 [D006](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/7edd8c59ef4b4a4aa8a1349ac2b35970eab33d0d/research/DECISIONS.md) 限于弱袋 v1。D009 定义持续研究工作与主动纠偏，不改变选题或任务约束。其他助手建议及未选定候选不自动升级为正式决策。

## 4. 当前研究工作：W001 — 发展可具体判断的 GCL 方法候选

> ACTIVE（实验反馈驱动的方法研究，未正式选题）。工作建立：2026-11-27。依据 D008、D009。

**最新用户反馈及执行提醒。** 用户要求继续开展实际研究，不停在R24初稿和下一轮建议。继承已有成熟GCL与实验认识，优先形成可比较的完整方法。R22/R23不默认续接，R24全库重加权保留为参照；本轮从负集合中重复竞争进一步发展可靠代表集合选择。群体/成员关系及不同学习任务保持开放，不把近邻采样、负样本重加权或固定群体作为唯一创新位置。

| 项目 | 当前记录 |
|---|---|
| 工作目标 | 发展有独立贡献和冻结节点分类潜力的完整无监督GCL方法，供用户选择核心研究点。 |
| 实验实际状态 | [Suitable完整报告](https://github.com/coinrainy/Suitable/blob/ec862dd43e48c83c28a44675c6e1a1db9b529c0a/reports/w001/report.md)，分支 `codex/w001-group-competition`，HEAD ec862dd4。三个阶段34+136+115=285训练分支（含共享前缀、重放、诊断，不是285次独立初始化）。无正在授权的新训练。 |
| 原型实际证据 | R21重建的三种子Cora开发验证：多正80.0123、竞争78.1728、实际任务全图随机负80.0494。多空间拼接读出不利，保留GCN仍无稳定增量。最新软关系H128 83.7160 vs P+E多正83.5432；H256 83.8765 vs GRACE84.1111、仅P保护84.2469。此前静态源码和已有审计交叉核查，非服务器独立复现。最新结果无新测试及跨图证据。 |
| 学到的认识 | 竞争接触及低q不是可迁移判别特征的依据；局部近邻异群负富集同类，集中排斥有害；相同任务下q选正不优于简单替代。真实组内共同学习能力与相似度目标/角色安排不能混同。R21报告及历史不改。 |
| 最新方法候选 | [第二十五轮：可靠困难度与负样本集合覆盖](W001_REPRESENTATIVE_NEGATIVE_SET_LEARNING_2026-11-28.md)。完整GRACE保留全节点anchor及同节点跨视图正；预热后以ProGCL可靠困难度为选样依据，固定负预算由普通背景和候选池内可靠代表构成。按成熟facility-location形式选择对已有背景/代表具有新增有效覆盖的真实节点，密度修正用于选择需求而非逐对损失权，普通单一双向InfoNCE联合比较。冻结原图GCN H。R24全图加权为比较。 |
| 研究依据及边界 | 新增ECML PKDD2021 PNS直接先例（C1-209），正式出版及托管PDF方法/Eq2–4/Alg1/Table3和截图核实；作者DPP单组件三图有正向结果，源随机游走子图GCN与GRACE不同，Eq4单正、DPP核/评价细节及代码待核。复核ProGCL Eq10–12和成熟facility-location；GRAIL预览有等量簇难负，全文/代码仍不可得。质量多样性及覆盖选择已有成熟基础，未证明独立贡献。 |
| 判断与开放发展 | 比R24更直接组织共同负集合：已选节点改变下一次选择，背景保留全图普通竞争，不叠加R21式局部硬负。首选同负预算的随机、质量top、覆盖、简单贪心和成熟quality-DPP比较；全图ProGCL/R24为完整参照。若普通成熟方法足够，不强保复杂覆盖公式。核心学习问题有直接GCL作者证据，但具体方法未训练、不认定论文贡献。 |
| 检查状态 | 累计25轮实质研究，第九次阶段检查后1轮；目标不变，R24独立重加权发展为真实负集合联合选择。新增canonical208。 |
| 权限 | 本轮为文献核查和具体方法发展，未启动训练或模拟，未修改Suitable、main、W002/W003或正式决策。 |

### 本轮之后的下一步（不替代 W001 目标）

R25已形成明确可实现候选和直接成熟方法参照。后续优先做有实际依据的方案比较与发展：若用户认可该完整学习方式，可授权有限探索，首要区分集合代表性与普通可靠困难负选择的分类价值；也可继续利用成熟GCL发展其他群体学习方式。不再次进入长期抽象构思或无目标超参搜索。GRAIL完整方法待核。正式选题及新增训练投入由用户决定。

## 5. 新对话恢复入口

先读 [AGENTS](../AGENTS.md)（特别是当前研究方式与协作规则）、本文件（特别是 §4 当前工作锚点）、[RESEARCH_TOPIC](RESEARCH_TOPIC.md)、[DECISIONS](DECISIONS.md)，再由 [RESEARCH_GUIDE](RESEARCH_GUIDE.md) 按实际研究工作选择原报告、实验及成熟方法。具体机制查 [LEARNING_MECHANISM_INDEX](LEARNING_MECHANISM_INDEX.md)，论文查 [INDEX](../literature/INDEX.csv)；按需核原文与代码。不要把历史阶段划分、索引中的 OPEN/ESTABLISHED 等历史判断或旧候选变成新研究边界。

本次调整前的当前状态见 [ad620824 快照](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/ad6208241486f177b101e1988454425267eba7df/research/STATE.md)。更早长状态见 [3f6baa4 快照](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/3f6baa4ce3fa0a45e218b38875c16eae022d33b2/research/STATE.md)；旧报告中对原 STATE §8 的引用仅指历史快照。



