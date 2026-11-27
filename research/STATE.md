# Current Research State

> 工作分支：`phase2/integrated-review`  
> 最近更新：2026-11-28  
> **唯一当前状态入口。** 历史过程见 [LOG](LOG.md)，知识与案例见 [RESEARCH_GUIDE](RESEARCH_GUIDE.md)。

## 1. 目标与任务

以 [RESEARCH_TOPIC](RESEARCH_TOPIC.md) 和正式决策 D008 为准：面向真实同配属性图的无监督节点级 GCL，发展有独立贡献、能改善冻结节点表示分类的完整方法。具体研究主题保持开放；原节点间学习效果差异仅保留为研究视角，不要求新方法围绕它展开。近期优先形成一个值得发展的核心研究点，再考察学位论文总体主题及后续相关独立研究点。

预训练不使用真实标签、类别数及标签派生监督，保留真实节点级负样本；冻结线性分类，测试不参与选方法/参数/检查点。预测、遮蔽重建及 D001 排除方向不重启；图增强非默认创新入口。除此不预设机制、框架或创新位置。

后续新方法开发默认优先以 GRACE 为起点；具体学习问题更适合其他成熟完整框架时，可按其学习目标选择。W001 已授权的当前工作及既有实验继续按本分支 STATE 和交接记录执行，不因默认底座调整而回头重构历史实验。全局方法开发原则见 [AGENTS §3](../AGENTS.md)，正式记录见 [W003 D010](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w003-open-gcl/research/DECISIONS.md#d010--默认以-grace-作为方法开发底座不强制采用-w001-hz-配方)。

## 2. 当前研究状态

**原有五阶段研究安排已结束，转为围绕具体研究工作持续发展方法。** 用户对近期研究结果与方式不满意，已授权研究定位及组织调整（[D008](DECISIONS.md#d008--调整研究定位与推进方式结束原有五阶段安排)），随后授权建立可追踪的持续研究工作机制（[D009](DECISIONS.md#d009--以具体研究工作为单位持续推进与主动纠偏)）。已有阶段报告及实验保留为研究资产，不是当前任务清单。用户已认可群体成员关系辅助节点学习的核心思想，并明确要求W001从纯构思转入GPT与Codex实验协同发展。此前群体竞争任务的 Codex 实验已完成；R24/R25 经 GPT 方法研究后再次进入协同实验研究，第二次实验交接已准备，尚未启动新训练，未正式选定论文方法或学位论文主题。

- 论文索引保留208个 canonical 记录，阅读进度与证据等级分开。已有研究涉及完整成熟方法、表示学习、关系组织、群体与训练过程；A/B 仅为知识视角。按实际问题调用，不必重建论文池或重读全部报告。
- [历史 H/Z 实验整合](PHASE5_EXPERIMENT_LITERATURE_CROSS_INTEGRATION_2026-11-26.md) 及[群体弱袋实验复核](PHASE5_GROUP_WEAK_RELATION_EXPERIMENT_REVIEW_2026-11-26.md) 保留正面结果、失败及协议边界。弱袋 v1 在106次训练后未获得结构分袋独立收益，停止具体实现；无待运行的 Photo 扩展。不否定相关宽泛方向。
- 固定维度分工、双端判别、SIGNA/RELGCL 局部候选不默认续接；关系传递、support/query、共享特征及参照式编码等均为未选定储备，详情及用户反馈见 [RESEARCH_GUIDE §3](RESEARCH_GUIDE.md#3-构思历史和候选去留)。不能将最近候选自动设为下一轮主线。用户强调抽象思想不足以判断，应给出具体学习过程。
- 历史证据修正仍有效：[构思与证据复盘](PHASE5_RESEARCH_WORKFLOW_REVIEW_2026-11-26.md)；旧 Suitable 多项结果是 test-guided 开发/单种子，Cora 既有测试已开放。历史结果用于研究认识，不称新方法盲测。
- [2026-11-26历史审查](REPOSITORY_AUDIT_2026-11-26.md)保留当时知识转用与证据入口问题；[第六轮两仓库整合](W001_CROSS_REPOSITORY_METHOD_IDEAS_2026-11-27.md)已更新实验版本：Suitable在47050415已有NF-N2N、GraphECL、SP-GCL、FB-GCL完整参照，仍缺匹配研究预算、多图多种子的系统比较。最新[Suitable实验现象梳理](https://github.com/coinrainy/Suitable/blob/2c519a1f04bc9b41e054fa1d569b95c4fd30f2c8/reports/experiment_phenomena/README.md)（2c519a1f）进一步核实历史20种子Cora上下文比较同时改变增强、H权重和图消息权重，不能作为纯正目标增益；R6已附证据修正。不能继续笼统称缺少完整方法参照。第六轮对当时63份主题报告分工完整阅读，实验266个目录清点、245份主要结果检索及关键原始结果/代码深读；范围边界见报告。

## 3. 生效的正式决策

以 [DECISIONS](DECISIONS.md) 原文为准。D008 调整研究定位及推进方式，部分替代 D005 的旧主题锚定和阶段安排；D005 的 A/B 定位与具体候选处置保留。D001 排除传播—对比冲突/传播预对齐/传播依赖校正；普通 GNN 可用。D002 的独立方向二、三专题暂停；D003 按持续发展而非寻找空白判断研究；D004 是历史已完成事项；D007 暂停固定维度分工。实验分支 [D006](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/7edd8c59ef4b4a4aa8a1349ac2b35970eab33d0d/research/DECISIONS.md) 限于弱袋 v1。D009 定义持续研究工作与主动纠偏，不改变选题或任务约束。其他助手建议及未选定候选不自动升级为正式决策。

## 4. 当前研究工作：W001 — 发展可具体判断的 GCL 方法候选

> ACTIVE（第二次 GPT/Codex 协同实验研究；已交接待执行，未正式选题）。工作建立：2026-11-27。依据 D008、D009。

**最新用户反馈及执行提醒。** 用户明确要求 R24/R25 再次进入 GPT 与 Codex 实验协同，建立独立实验任务，从 Cora 开始，允许 Codex 根据成熟算法和实际证据自主调整学习机制、实现及技术路线。目标是研究负节点间关系如何组织有效负学习，而不是验证固定公式；吸收上轮反例，避免无目的调参或缺乏证据的反复修补。两种候选独立开放，不预定 R25 必须胜出或与 R24 叠加；W001 其他群体/任务研究空间仍保留。

| 项目 | 当前记录 |
|---|---|
| 工作目标 | 发展有独立贡献和冻结节点分类潜力的完整无监督GCL方法，供用户选择核心研究点。 |
| 第二次实验交接 | Suitable 新分支 `codex/w001-negative-set`，起点 ec862dd43e48c83c28a44675c6e1a1db9b529c0a，交接提交 a9367e22340a652fef0d15eb198a62b747c2366f。[当前方法与实验交接](https://github.com/coinrainy/Suitable/blob/a9367e22340a652fef0d15eb198a62b747c2366f/research/active/W001_NEGATIVE_SET.md) 是 Codex 任务入口。仅建分支与文档，未启动训练；实际设备、本地工作树和二进制资产待核实。 |
| 上一次实验（已完成） | [Suitable完整报告](https://github.com/coinrainy/Suitable/blob/ec862dd43e48c83c28a44675c6e1a1db9b529c0a/reports/w001/report.md)，旧分支 `codex/w001-group-competition`。三个阶段34+136+115=285训练分支（含共享前缀、重放、诊断，不是285次独立初始化）。原型不再默认续接。 |
| 上次实际证据 | R21重建的三种子Cora开发验证：多正80.0123、竞争78.1728、实际任务全图随机负80.0494。多空间拼接读出不利，保留GCN仍无稳定增量。软关系H128 83.7160 vs P+E多正83.5432；H256 83.8765 vs GRACE84.1111、仅P保护84.2469。此前静态源码和已有审计交叉核查，非服务器独立复现。最新结果无新测试及跨图证据。 |
| 学到的认识 | 竞争接触及低q不是可迁移判别特征的依据；局部近邻异群负富集同类，集中排斥有害；相同任务下q选正不优于简单替代。真实组内共同学习能力与相似度目标/角色安排不能混同。旧DPP/HT共享负库近似指标的改善不能替代冻结分类价值。 |
| 当前方法起点 | [R24重复竞争修正](W001_NEGATIVE_REDUNDANCY_COMPETITION_2026-11-28.md)：双视图负节点间软重复度调整全库真实负贡献。[R25可靠困难度与负集合覆盖](W001_REPRESENTATIVE_NEGATIVE_SET_LEARNING_2026-11-28.md)：按 anchor 以普通背景负和候选池中具有新增有效覆盖的真实负共同形成预算集合。两者保持成熟节点对比及最终原图H，可独立发展。 |
| 研究依据及边界 | PNS（ECML PKDD2021，C1-209）作者DPP消融正向，源子图框架与GRACE不同，核/评价细节及代码待核；ProGCL成熟可靠困难度及固定权实现、E2Neg代表选择与训练图同时变化、GRAIL预览有簇间均衡困难负。GRAIL全文与代码仍未获；尚未证明独立贡献。 |
| 实验推进及判断 | 默认纯GRACE而非旧H/Z强配方；先Cora，匹配普通GRACE、ProGCL型权重、R24独立/组合；R25同预算背景和候选池下比较随机、质量选择、简单去重复与成熟quality-DPP等，按证据决定补齐。检查权重归一与实际竞争尺度、负数变化、选样及重复修正是否真有增量。由可区分pilot到必要的多独立种子，之后按证据和授权考虑跨图。冻结线性分类、开发验证与测试隔离，旧Cora测试已开放不称独立盲测。自主调整并阶段复盘；成熟替代足够时不维护复杂公式，具体版本持续无益则暂停而非无限扫参。 |
| 检查状态 | 累计25轮实质研究，第九次阶段检查后1轮；此次是整体审查和实验交接，不虚增轮次；canonical208。 |
| 权限 | 用户已要求建立独立任务并准备持续实验研究，Codex在用户指定的获准环境中执行。此次已写入Suitable专用分支，未启动训练、未创建实际本地工作树、未核实新任务设备与模型文件；此前设备授权不自动延续。正式选题仍由用户决定，两仓库main、旧实验、W002/W003、正式规则及决策未修改。 |

### 本轮之后的下一步（不替代 W001 目标）

用户向 Codex 发出本次 Goal 任务，按[交接记录](https://github.com/coinrainy/Suitable/blob/a9367e22340a652fef0d15eb198a62b747c2366f/research/active/W001_NEGATIVE_SET.md)与现行实验规范推进实际研究，不要求完成固定清单或固定算法。GPT 下次恢复本状态和新分支实际实验报告、配置及关键产物，基于真实结果判断负节点关系的分类价值和方法发展空间，继续协同研究；不默认重启纯构思或原群体竞争实现。若有实际收益，再围绕其成熟方法差异补全论文贡献核查；若无，先判断具体原因，保留其他有依据的发展路径。

## 5. 新对话恢复入口

先读 [AGENTS](../AGENTS.md)（特别是当前研究方式与协作规则）、本文件（特别是 §4 当前工作锚点）、[RESEARCH_TOPIC](RESEARCH_TOPIC.md)、[DECISIONS](DECISIONS.md)，再由 [RESEARCH_GUIDE](RESEARCH_GUIDE.md) 按实际研究工作选择原报告、实验及成熟方法。具体机制查 [LEARNING_MECHANISM_INDEX](LEARNING_MECHANISM_INDEX.md)，论文查 [INDEX](../literature/INDEX.csv)；按需核原文与代码。不要把历史阶段划分、索引中的 OPEN/ESTABLISHED 等历史判断或旧候选变成新研究边界。

本次调整前的当前状态见 [ad620824 快照](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/ad6208241486f177b101e1988454425267eba7df/research/STATE.md)。更早长状态见 [3f6baa4 快照](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/3f6baa4ce3fa0a45e218b38875c16eae022d33b2/research/STATE.md)；旧报告中对原 STATE §8 的引用仅指历史快照。



