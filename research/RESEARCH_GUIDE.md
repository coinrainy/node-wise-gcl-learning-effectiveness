# W005研究指南

**当前状态：已完成候选审查、方法谱系、多来源身份目标位置与梯度路径比较、GraphCBV近邻及代码审计，并完成第十二轮节点级任务分配与表示门控/负样本加权边界比较。GraphCBV已覆盖全局Anchor Contrast与Feature Fusion Contrast自适应融合，但其聚类对齐使用真实类别数、任务为聚类且代码存在实现问题，不是本项目合规方法。原候选一A/B/C为训练组织草图，候选二暂停，MUSE→AlignGate直接迁移降级。当前仅保留待核观察：在所有节点始终保留身份对比及真实负样本的前提下，是否有必要按节点调整额外融合/关系任务的参与程度。下一步在202篇论文资产中定向排查是否已有同样完整组织，不启动训练。**

本指南用于恢复W005当前研究状态、查找阶段1成果并保持后续研究连续性。它不替代main的共同研究规则和项目任务定义，也不自动启动下一阶段。

## 1. 权威入口与恢复顺序

新对话先阅读：

1. main [AGENTS.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/AGENTS.md)：共同研究协作规则；
2. main [RESEARCH_TOPIC.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/RESEARCH_TOPIC.md)：项目目标和正式约束；
3. main [STATE.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/STATE.md)：项目级工作状态；
4. 本分支 [STATE.md](STATE.md)：W005当前状态；
5. [research/README.md](README.md)：W005成果导航；
6. 根据具体任务进入相应总体报告、专题报告或单篇方法文档。

**职责区分：**
- main AGENTS：共同研究规则；
- main RESEARCH_TOPIC：项目目标和正式任务约束；
- W005 STATE：W005当前状态；
- 本README：研究资料导航；
- LOG：按时间记录研究过程；
- archive：已退出当前工作入口的历史材料。

发生状态冲突时，以main最新共同指导、用户最新决定和W005 STATE为准。

## 2. 阶段1的最终成果

阶段1已完成并关闭。当前权威总体认识是：

[W005阶段1总体GCL研究认识（修订整合版）](stage1/final-overall-gcl-understanding-2026-11-29.md)

最终验收依据和用户确认记录：

[W005阶段1最终验收意见](stage1/final-acceptance-review-2026-11-30.md)

阶段1主要成果包括：
- 六项专题的第一轮跨论文综合；
- 七类GCL研究问题入口；
- 六层完整学习过程观察框架；
- 跨专题关系整合与剩余资产核查；
- 重点前序关系和贡献边界的定向审计；
- N专题R7-6独立审查与差异校正；
- 总体独立反向审查和最终验收。

六项专题的职责：
- N：负样本学习；
- R：正向关系与节点关系学习；
- G：比较对象与学习粒度；
- V：多视图与表示来源；
- T：多任务与训练组织；
- O：对比目标与替代自监督目标。

六项专题是论文知识的组织方式；七类问题入口用于理解研究问题；六层学习过程用于比较完整机制。三者不是互斥分类，也不是一一对应关系。

## 3. 主要资料入口

### 总体认识与问题地图

- [总体GCL研究认识](stage1/final-overall-gcl-understanding-2026-11-29.md)
- [GCL研究问题地图](stage1/gcl-research-problem-map-2026-11-29.md)
- [研究问题之间的联系与区别](stage1/gcl-research-problem-relationships-2026-11-29.md)
- [跨专题交叉关系](stage1/cross-topic-interaction-map-r1-2026-11-30.md)
- [总体认识覆盖导航](stage1/final-coverage-map-2026-11-29.md)

### 六项专题

- [N：负样本学习R7-6差异校正版](stage1/topic-n-negative-learning-r7-6-blind-review-revised-2026-11-30.md)
- [R：正向关系与节点关系](stage1/positive-relation-and-node-relation-lineages-2026-11-30.md)
- [G：比较对象与学习粒度](stage1/group-member-and-multigranular-development-lineages-2026-11-30.md)
- [V：多视图与表示来源](stage1/multi-view-and-representation-source-lineages-2026-11-30.md)
- [T：多任务与训练组织](stage1/multi-task-and-training-organization-lineages-2026-11-30.md)
- [O：对比目标与替代自监督目标](stage1/contrastive-and-alternative-objectives-lineages-2026-11-30.md)

### 论文与证据

- [202篇论文身份台账](stage1/all-papers-review-register-2026-11-29.md)
- [B资产索引](W005_B_DEDUPLICATED_ASSET_INDEX_2026-11-29.md)
- [E资产索引](W005_E_DEDUPLICATED_ASSET_INDEX_2026-11-29.md)
- [F资产索引](W005_F_DEDUPLICATED_ASSET_INDEX_2026-11-29.md)
- [R3-6 R10关系核查](stage1/r3-register-reconciliation-r10-dcln-ggd-dgi-mvgrl-2026-11-30.md)

### 独立审查

- [N专题R7-6差异校正版](stage1/topic-n-negative-learning-r7-6-blind-review-revised-2026-11-30.md)
- [总体独立反向审查报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-stage1-independent-review/research/W005_STAGE1_OVERALL_INDEPENDENT_REVERSE_REVIEW_R1_2026-11-30.md)
- [总协调反向自查（非盲审）](stage1/coordinator-reverse-review-2026-11-30.md)

## 3.1 论文价值与研究问题判定

后续识别研究机会时，必须区分研究主题、真实研究问题、研究机会和论文方向。不能因某类方法已存在就认定存在研究空白，也不能因某种机制尚未使用就制造问题。

项目级判定标准见main [AGENTS：论文价值与研究问题判定](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/AGENTS.md#论文价值与研究问题判定)。核心是说明具体学习困难、已有完整方法的实际覆盖、尚未充分处理的能力、自然完整的方法发展方式，以及通过冻结节点表示分类验证其价值的路径。

RQ1阶段的初步问题地图不等于研究机会清单。中性复核时应允许保留、改写、合并、拆分或撤回问题，不预设优先级；不得把问题存在直接升级为创新空白或可发表方法。

## 4. 证据与术语要求

后续使用阶段1成果时，继续区分：
- **论文事实**：论文正文、公式、算法和实验设置明确描述的内容；
- **作者实现**：公开代码实际执行的操作；
- **作者实验**：作者在其数据和评价协议下报告的结果；
- **研究者分析**：对机制、关系、梯度和贡献边界的独立解释；
- **未知/资料受限**：现有材料不能确认的内容。

代码静态阅读不称为运行复现；作者整体实验结果不自动证明某个组件的独立因果作用；202篇论文身份登记不代表同等深度的全文和代码审计。

术语应跟随论文和实际机制。不要把anchor、query、key等词当作所有GCL方法的通用字段；优先使用节点、正负样本、比较对象、邻域、群体、子图、损失、参数更新和最终读出等清楚表述。

## 4.1 W001—W004与Suitable历史实验的使用边界

历史实验用于提供研究线索和待核查的正反例，不直接作为方向级结论。实验表现不理想，可能来自方法设计、代码实现、训练配置或评价协议；实验表现较好，也可能受到其他组件、超参数或评价选择影响。

后续引用历史实验时，按以下顺序核查：

1. **方法设计：** 原本希望改变什么节点关系、比较对象或学习行为？学习目标是否合理，多个任务是否可能冲突？
2. **实现正确性：** 代码是否按设计形成候选集合和正负样本？损失、分母、归一化、停止梯度、参数更新及最终读出是否一致？
3. **实验设置：** 基线、模型容量、训练配置、随机种子、数据划分、超参数选择和测试隔离是否足以支持比较？
4. **结果解释：** 消融是否隔离核心机制？结果是否稳定？是否存在更简单的替代方式？

不能把“历史结果不理想”直接解释为“方法思想无效”，也不能把“历史结果提升”直接解释为“核心机制有效”。若代码、配置或评价协议没有核实，必须标记证据不足；不推断问题一定来自方法或实现。正面与负面历史证据采用相同标准。

历史结果可以影响后续核查优先级，但不能单独决定宽泛方向或新候选的去留。只有在具体机制和实现可比时，才将历史结果作为对应机制的证据。

## 5. 阶段1资料边界的适用范围

阶段0规定的W001–W004/Suitable资料隔离，是阶段1的阶段性来源边界。阶段1已经关闭，该隔离规则不再限制后续研究。

后续研究中，应根据当前共同研究问题和证据需要决定：
- 是否以及如何使用W001–W004的历史研究；
- 是否需要调用Suitable中的既有实验；
- 哪些论文、作者代码和外部方法需要补充；
- 哪些项目约束保持不变，哪些需要重新讨论。

不能未经判断就把历史研究全部当作证据，也不能因阶段1曾隔离它们而永久排除。

## 6. 当前接续与待决定事项

W005已完成阶段1总体GCL研究认识、P001–P202首轮问题收集、全量问题重组、B/E/F三组深入比较及遗漏补充。R1已重新凝练六个共同研究问题，并将多任务训练组织、目标/表示评价和计算效率区分为跨问题维度或次级目标。此前四类问题结构和两个待深化观察保留为历史资料，不再预设为当前问题框架。

**此前按用户要求开展的逐篇论文研究问题收集已完成。** 以阶段1《全部论文身份台账》P001–P202为去重顺序，复用B/E/F已有单篇方法文档和原文核查记录。每篇分别记录：
- 作者实际提出的问题及其具体背景；
- 用准确、自然的GCL术语归纳后的研究问题；
- 完整学习过程：图观察、编码与表示形成、节点/邻居/群体/子图对象、正负关系、损失及任务之间的联系、参数更新和最终读出；
- 论文保留和改变的机制，以及与前序方法的实质关系；
- 任务范围、作者实现差异和证据边界。

不得为了批量处理而将方法压缩成模块清单或数句摘要；资料不完整时应明确写出未知内容，而不是以概括句掩盖缺口。

作者陈述、我们的归纳和研究者判断必须分开。一个论文可以涉及多个问题；相似关键词不意味着问题相同。图级GCL、邻近图表示学习、跨领域参考及部分核查论文均保留其知识价值，但须明确任务范围，不能全部称为节点级GCL。材料不足时不补写未知机制。

- 总索引：[逐篇论文研究问题收集](paperwise_problem_collection/README.md)；
- 已完成：P001–P202首轮提取（26个批次），详见[逐篇论文问题收集总索引](paperwise_problem_collection/README.md)；
- 当前综合：[全量研究问题与不同解决方式比较（第一轮）](paperwise_problem_collection/research-problems-and-comparative-solutions-2026-12-01.md)。
- 已完成：[负样本学习完整方法与研究发展空间](paperwise_problem_collection/negative-learning-comparative-development-2026-12-01.md)。
- 已完成：[群体与成员共同学习完整方法与研究发展空间](paperwise_problem_collection/group-member-colearning-comparative-development-2026-12-01.md)。
- 已完成：[学习任务组织与最终节点表示形成的深入比较](paperwise_problem_collection/task-organization-and-final-node-representation-comparative-development-2026-12-01.md)。
- 已完成：[B/E/F三组深入比较覆盖范围与片面性复盘](paperwise_problem_collection/three-comparisons-coverage-retrospective-2026-12-01.md)。
- 已完成：[B方向遗漏补充与反向核查](paperwise_problem_collection/B-negative-learning-omission-supplement-and-reverse-check-2026-12-01.md)，并修订B深入比较原报告。
- 已完成：[E方向遗漏补充与反向核查](paperwise_problem_collection/E-group-member-omission-supplement-and-reverse-check-2026-12-01.md)，并修订E深入比较原报告。
- 已完成：[F方向遗漏补充与反向核查](paperwise_problem_collection/F-task-organization-omission-supplement-and-reverse-check-2026-12-01.md)，并修订F深入比较原报告。
- 已完成：R1共同研究问题凝练，详见[共同GCL研究问题地图](paperwise_problem_collection/common-gcl-research-problem-map-r1-2026-12-01.md)。
- 已完成：R2-01节点关系角色与负样本集合比较，详见[报告](paperwise_problem_collection/R2-01-node-relation-roles-and-negative-set-organization-2026-12-01.md)。
- 已完成：R2-02群体成员共同学习与多粒度对象比较，详见[报告](paperwise_problem_collection/R2-02-group-member-and-multigranular-learning-comparison-2026-12-01.md)。
- 已完成：R2-03不同表示来源与最终节点表示比较，详见[报告](paperwise_problem_collection/R2-03-representation-sources-and-final-node-readout-comparison-2026-12-01.md)。
- 已完成：R2整体校准，详见[R2跨问题校准报告](paperwise_problem_collection/R2-cross-problem-calibration-2026-12-01.md)。
- 已完成：R3-01研究机会初筛与历史证据校准，详见[报告](paperwise_problem_collection/R3-01-paper-grounded-opportunity-screening-and-history-calibration-2026-12-01.md)。
- 已完成：R3-02机会A定向覆盖核查，详见[报告](paperwise_problem_collection/R3-02-node-wise-negative-task-and-candidate-role-coverage-audit-2026-12-01.md)。机会A宽泛表述已撤回。
- 已完成：R3-03群体成员独立学习价值定向核查，详见[报告](paperwise_problem_collection/R3-03-group-member-independent-learning-value-audit-2026-12-01.md)。机会B宽泛表述已撤回。
- 已完成：R3-04 R1剩余共同问题与跨问题维度复核，详见[报告](paperwise_problem_collection/R3-04-review-of-remaining-common-problems-and-next-research-mode-2026-12-01.md)。
- 已完成：MD-01成熟GCL问题发展入口比较，详见[报告](paperwise_problem_collection/MD-01-mature-gcl-problem-development-entry-comparison-2026-12-01.md)。这是历史工作入口比较，不构成当前正式方向。
- 已完成：MD-02负样本学习三种解决路线比较，详见[报告](paperwise_problem_collection/MD-02-negative-learning-solution-route-comparison-2026-12-01.md)。A/B/C的比较是历史研究记录，不构成当前研究路线。
- 当前工作：已完成[候选完整学习过程审查](W005_OPEN_METHOD_CANDIDATE_AUDIT_ROUND1_2026-12-01.md)、[成熟方法发展脉络研究](w005-complete-method-lineage-and-candidate-development-round2-2026-12-01.md)、[候选一前作直接对照](w005-candidate-one-relative-comparison-predecessor-audit-round3-2026-12-01.md)、[候选一训练组织推演](w005-candidate-one-training-organization-stress-test-round4-2026-12-01.md)、[完整GCL方法谱系研究](w005-method-lineage-and-predecessor-development-round5-2026-12-01.md)、[候选一直接前作对照](w005-candidate-one-direct-predecessor-comparison-round6-2026-12-01.md)、[多来源表示与融合任务发展比较](w005-multisource-representation-and-fusion-task-development-round7-2026-12-01.md)、[MUSE/AlignGate迁移审查](w005-muse-aligngate-transfer-audit-and-route-revision-round8-2026-12-01.md)、[身份监督位置与融合读出比较](w005-identity-supervision-placement-and-fused-readout-comparison-round9-2026-12-01.md)、[梯度路径与编码器共享方式比较](w005-multisource-identity-objectives-gradient-paths-round10-2026-12-01.md)、[GraphCBV近邻方法核查](w005-graphcbv-near-predecessor-audit-round11-2026-12-01.md)及[节点级任务分配边界比较](w005-node-wise-task-allocation-and-adaptive-contrast-boundary-round12-2026-12-01.md)。下一步在202篇论文资产中定向排查“全节点身份InfoNCE持续保留，同时按节点调整第二个对比/关系任务权重”的完整方法，区分任务权重、表示门控、负样本加权与任务替换。未启动实验。
- 当前工作：已完成[候选完整学习过程审查](W005_OPEN_METHOD_CANDIDATE_AUDIT_ROUND1_2026-12-01.md)、[成熟方法发展脉络研究](w005-complete-method-lineage-and-candidate-development-round2-2026-12-01.md)、[候选一前作直接对照](w005-candidate-one-relative-comparison-predecessor-audit-round3-2026-12-01.md)、[候选一训练组织推演](w005-candidate-one-training-organization-stress-test-round4-2026-12-01.md)及[完整GCL方法谱系研究](w005-method-lineage-and-predecessor-development-round5-2026-12-01.md)。下一步继续候选一与NeRS、MUSE、ASPECT、CDLG/SMDGCL的逐式对照，检查A/B/C的正负样本池、共享/独立编码器、梯度路径和最终读出；候选二不扩展。历史实验只作线索，按第4.1节分别核查方法设计、实现正确性和实验协议。未启动实验。
- 早期批次01–08、10–13记录相对简略；涉及实质方法比较时按需恢复单篇文档与原文证据，不重新逐篇精读全部论文。保留未知负池、公式和评价边界；项目要求保留传统节点级负样本，不限定具体对比损失。

P001–P202首轮收集、全量问题重组、R1/R2比较、B/E/F补漏及R3首轮筛查均已完成。当前以R1六项共同研究问题和C1为开放地图，B/E/F可独立或自然交叉。候选及近邻方法核查以W005 STATE和开放式方法发展报告为准。

- 当前方法发展报告：[W005第一轮：基于已有GCL完整方法的开放式方法发展与交叉探索](W005_OPEN_METHOD_DEVELOPMENT_ROUND1_2026-12-01.md)。
- 已完成：[成熟完整GCL方法的发展脉络与两个候选的再发展（第二轮）](w005-complete-method-lineage-and-candidate-development-round2-2026-12-01.md)。

- 已完成：[候选一的相对比较前作直接对照与完整方法边界（第三轮）](w005-candidate-one-relative-comparison-predecessor-audit-round3-2026-12-01.md)。

- 已完成：[候选一不同训练组织的节点级推演与冲突审查（第四轮）](w005-candidate-one-training-organization-stress-test-round4-2026-12-01.md)。
