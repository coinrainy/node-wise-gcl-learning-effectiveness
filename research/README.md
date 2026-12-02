# W005研究资料导航

**当前状态（2026-12-02）：** 本轮重新开展开放式GCL方法构思。旧 `open-method-development` R01–R08具体报告及候选不作为本轮推理依据；本轮重新利用B、E论文资产、阶段1总体GCL认识及B×E R01–R11，形成三条独立思路。当前优先发展“按表示层次分配节点身份与成员关系学习职责”，尚未定稿。见[本轮独立重启构思报告](open-method-development/independent-method-conception-restart-2026-12-02.md)。

本目录记录W005的GCL总体研究认识、专题比较、论文资产、证据核查和当前研究状态。阶段1详细报告统一收纳在[stage1目录](stage1/README.md)，本文件保留总体导航。后续研究采用问题驱动的持续循环，不把旧阶段2—5作为严格顺序，也不预设具体研究方向或方法。

## 一、从哪里开始

新对话或恢复研究时，按以下顺序阅读：

1. [本文件：W005研究资料导航](README.md)——了解资料结构和权威入口；
2. [当前研究状态](STATE.md)——确认已经完成什么、当前是否有待办；
3. main [AGENTS.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/AGENTS.md)和[RESEARCH_TOPIC.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/RESEARCH_TOPIC.md)——恢复共同研究规则和项目任务；
4. 仅在涉及项目级正式决定时查看main [DECISIONS.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/DECISIONS.md)；W005当前方法研究不读取main SHARED_METHOD_DEVELOPMENT或其他汇总W001–W004历史研究的材料；
5. [W005研究指南](RESEARCH_GUIDE.md)——了解资料使用、术语和连续性要求；
6. [阶段1总体GCL研究认识](stage1/final-overall-gcl-understanding-2026-11-29.md)及[最终验收意见](stage1/final-acceptance-review-2026-11-30.md)——恢复阶段1最终成果与完成边界。

[研究路线](W005_RESEARCH_ROADMAP.md)用于了解后续研究组织方式；[LOG](LOG.md)用于追溯工作过程，不代替当前STATE。
## 当前工作：开放式GCL方法构思与发展

B、E方向的论文资产和方向综合已完成；W005 B×E R01–R11已完成第一轮交叉资产映射、完整方法比较、前序发展和项目适配审查。当前工作重心由整理与排查转向主动方法构思。

论文资产用于积累方法认识、启发构思和支持定向核查，不作为必须逐项审查的清单。构思与文献研究交替推进；不要求先证明研究空白，不预设B、E必须组合，不恢复旧候选或旧R12任务。

**本轮新构思成果（当前入口）**

- [独立重启后的开放式GCL方法构思（2026-12-02）](open-method-development/independent-method-conception-restart-2026-12-02.md)：重新从基础研究成果出发，形成任务按表示层次分配、不同表示来源承担不同关系职责、重叠成员相对关系结构三条思路；当前优先发展思路A。

**历史开放式方法探索**

以下R01–R08仅作为历史记录保留，**不属于本轮研究依据，不作为当前方法构思的候选或接续路线**。本轮没有读取其具体报告。



- [R01：全局负样本参与分配与群体来源分层竞争](open-method-development/r01-global-negative-role-allocation-and-group-conditioned-negative-competition-2026-12-01.md)：首轮构思记录，包含两条初步方法线；其中全局使用次数均衡已在R02中撤回，原群体属性均值加成员相似度方案也已被重新组织。
- [R02：群体整体相似与成员个体困难的分层负样本学习](open-method-development/r02-group-collective-affinity-and-member-hardness-2026-12-02.md)：初始路线；后续R03/R04已对其定义作出实质修订，不再作为当前默认路线。
- [R03：群体—成员耦合的节点负样本选择](open-method-development/r03-coupled-group-member-negative-selection-2026-12-02.md)：在R02基础上转向实际负样本集合构造。群体参与机会由当前剩余成员困难供给决定，成员选择后从所有重叠群体移除并更新后续竞争；所有节点仍为锚点，负样本仍为真实节点，最终使用标准节点级InfoNCE。该方法假设依赖固定有限负样本预算，尚未定稿。
- [R04：群体剩余负向质量与成员梯度覆盖联合选择](open-method-development/r04-group-residual-negative-mass-and-member-gradient-coverage-2026-12-02.md)：撤回R03原有定义后重新构思。群体按未被代表的负向质量获得参与机会；成员根据自身负向作用及其代表群体剩余负向质量的能力选择；选中成员会软性降低与其共享局部群体关系且负向更新方向相似的其他成员的剩余参与质量。仍为待发展假设，依赖固定有限负样本预算。
- [R05：群体条件下的成员负向角色分布一致性](open-method-development/r05-broadening-group-conditioned-negative-role-consistency-2026-12-02.md)：在完整节点级InfoNCE和全部真实节点负样本不变的前提下，以重叠局部群体定义条件负样本集合，约束同一成员集合中的相对负向作用分布在两个图观察下保持一致。它不筛选负样本、不构造群体表示，是区别于R04采样路线的待发展假设。
- [R06：群体—成员关系对节点比较与表示形成的两种新组织方式](open-method-development/r06-group-member-node-comparison-and-representation-2026-12-02.md)：提出节点—群体统一比较，以及群体条件成员表示两条独立路线。前者改变节点与群体候选的归一化组织，后者让同一节点在多个重叠群体中形成条件表示并整合为最终节点表示；均保留传统节点级负样本，尚未定稿。
- [R07：重叠群体中的成员对条件关系学习](open-method-development/r07-overlapping-group-conditioned-member-pair-learning-2026-12-02.md)：初始成员对关系InfoNCE经深入审查后暂不作为强方案接受；新重组路线改为群体条件下的成员对非加性互动消息，将两个成员在群体其余成员背景下产生的互动汇总进节点表示，由完整节点级InfoNCE直接训练。仍为待检验假设，重点近邻为FOSSIL FGWD、H²CL HAHE、标准注意力消息传递及AFECL边级对比。
- [R08：消息传递引起的节点相似度变化对比学习](open-method-development/r08-propagation-induced-similarity-change-contrastive-learning-2026-12-02.md)：从LCN、SPGCL、DNGCL等方法出发，研究消息传递前后节点对相似度的变化如何进入节点级InfoNCE；并行保留节点消息更新轨迹路线。两条均为待检验假设，重点风险是同配图中的负样本排斥可能被放大。


**主要入口**
- [B方向论文资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/phase2/w005-b-negative-learning/research)
- [E方向论文资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/phase2/w005-e-group-learning/research)
- [阶段1总体GCL研究认识](stage1/final-overall-gcl-understanding-2026-11-29.md)

**B×E已完成的研究报告**
- [方向纠偏报告](paperwise_problem_collection/BE-cross-negative-set-organization-reorientation-2026-12-01.md)
- [R01：资产交叉映射](paperwise_problem_collection/be-cross-asset-interaction-map-r01-2026-12-01.md)
- [R02：完整方法谱系与学习过程比较](paperwise_problem_collection/be-cross-method-lineage-and-learning-process-comparison-r02-2026-12-01.md)
- [R03：独立反向审查](paperwise_problem_collection/be-cross-independent-reverse-audit-r03-2026-12-01.md)
- [R04：负样本集合组织的同题多解比较](paperwise_problem_collection/be-negative-set-organization-same-problem-multiple-solutions-r04-2026-12-01.md)
- [R05：方法发展脉络与贡献边界](paperwise_problem_collection/be-method-development-lineages-and-contribution-boundaries-r05-2026-12-01.md)
- [R06：其他B×E交叉方式](paperwise_problem_collection/be-alternative-crossings-learning-requirements-r06-2026-12-01.md)
- [R07：群体—节点区分与关系来源分歧](paperwise_problem_collection/be-group-node-distinction-and-relation-disagreement-r07-2026-12-01.md)
- [R08：群体关系来源分歧审查](paperwise_problem_collection/be-group-relation-source-disagreement-audit-r08-2026-12-01.md)
- [R09：B×E整体收束与项目适配](paperwise_problem_collection/be-cross-overall-synthesis-and-project-fit-r09-2026-12-01.md)
- [R10：项目适配方法发展审查](paperwise_problem_collection/be-project-fit-method-development-review-r10-2026-12-01.md)
- [R11：FOSSIL、DCMSL与GRAIL完整方法比较](paperwise_problem_collection/be-comparison-of-fossil-dcmsl-grail-development-opportunities-r11-2026-12-01.md)

当前不调用W001–W004历史研究、Suitable历史实验或main的SHARED_METHOD_DEVELOPMENT；未经授权不启动训练。
## 二、阶段1的核心成果

### 1. 总体研究认识

- [总体GCL研究认识（修订整合版）](stage1/final-overall-gcl-understanding-2026-11-29.md)：当前权威总体认识，明确六项专题、七类研究问题入口和六层学习过程的不同职责。
- [阶段1最终验收意见](stage1/final-acceptance-review-2026-11-30.md)：记录验收标准、范围限制和用户正式确认。
- [总体独立反向审查](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-stage1-independent-review/research/W005_STAGE1_OVERALL_INDEPENDENT_REVERSE_REVIEW_R1_2026-11-30.md)：独立审查的完整报告。
- [总协调反向自查](stage1/coordinator-reverse-review-2026-11-30.md)：非盲审的自查记录，与独立报告配合阅读。

### 2. 六项专题研究

| 专题 | 主要内容 | 报告 |
|---|---|---|
| N | 负向关系、候选、实际参与、负对象及负向目标 | [R7-6差异校正版](stage1/topic-n-negative-learning-r7-6-blind-review-revised-2026-11-30.md) |
| R | 正向关系、关系估计与节点关系学习 | [R专题报告](stage1/positive-relation-and-node-relation-lineages-2026-11-30.md) |
| G | 比较对象与学习粒度，包括群体、成员、子图和高阶对象 | [G专题报告](stage1/group-member-and-multigranular-development-lineages-2026-11-30.md) |
| V | 图观察来源、不同表示及其学习关系 | [V专题报告](stage1/multi-view-and-representation-source-lineages-2026-11-30.md) |
| T | 多种学习要求如何共同训练、更新和融合 | [T专题报告](stage1/multi-task-and-training-organization-lineages-2026-11-30.md) |
| O | 对比目标、排序/关系目标及替代自监督目标 | [O专题报告](stage1/contrastive-and-alternative-objectives-lineages-2026-11-30.md) |

这些专题是论文知识的组织方式，不是六个互斥的研究方向。同一篇论文可以涉及多个专题。

### 3. 问题地图与交叉认识

- [七类GCL研究问题地图](stage1/gcl-research-problem-map-2026-11-29.md)：帮助定位论文实际在解决什么问题。
- [研究问题之间的联系与区别](stage1/gcl-research-problem-relationships-2026-11-29.md)：解释相近问题为什么会有不同解决方式。
- [跨专题交叉关系](stage1/cross-topic-interaction-map-r1-2026-11-30.md)：分析关系、比较对象、目标、训练组织和最终读出如何相互影响。
- [RQ1 R01：初步问题地图](rq1-r01-problem-opportunity-map-2026-11-30.md)：第一轮整理三条暂定问题族及多任务交叉观察。
- [RQ1 R02第一轮：中性复核](rq1-r02-neutral-problem-map-review-2026-11-30.md)：检查R01问题族的层次混合、已有覆盖和反例，并补入直接损失节点参与、表示来源互补与融合两个待检验维度。

**论文发展关系与贡献边界的详细核查**

- [R5：研究问题、解决方式与贡献形成逻辑](stage1/r5-problem-solution-and-contribution-logic-2026-11-29.md)
- [R5：任务组织与上下文学习](stage1/r5-task-organization-and-context-learning-2026-11-29.md)
- [R5：前序工作比较与贡献边界](stage1/r5-predecessor-comparison-and-contribution-boundaries-2026-11-29.md)
- [R3-1至R3-5：主要发展关系与贡献审计](stage1/r3-predecessor-and-contribution-audit-r5-2026-11-30.md)
- **R3-6定向前序关系核查（R1–R10）**：按批次核查重点论文的最接近前序、作者明确的问题递进、实际新增机制及资料限制。
  - [R1：P003、P021、P038、P048、P050](stage1/r3-register-reconciliation-r1-2026-11-30.md)
  - [R2：P052、P057、P058、P060、P062](stage1/r3-register-reconciliation-r2-2026-11-30.md)
  - [R3：P090、P122、P150、P151、P173](stage1/r3-register-reconciliation-r3-2026-11-30.md)
  - [R4：RELGCL与SimGRL](stage1/r3-register-reconciliation-r4-2026-11-30.md)
  - [R5：GALE、IFL-GCL、NeRS、Node Similarity与GCLPS](stage1/r3-register-reconciliation-r5-2026-11-30.md)
  - [R6：PMGCL、WLGCL与GCLPS的近邻关系](stage1/r3-register-reconciliation-r6-2026-11-30.md)
  - [R7：Node Similarity正式版本与GCLPS早期公开方案](stage1/r3-register-reconciliation-r7-2026-11-30.md)
  - [R8：AMPGCL、CDLG、MDGCL、MHGCL-HA与MUX-GCL](stage1/r3-register-reconciliation-r8-2026-11-30.md)
  - [R9：AutoSSL、PARETOGNN、GraphTCM、ControlG与GradGCL](stage1/r3-register-reconciliation-r9-2026-11-30.md)
  - [R10：DCLN、GGD与DGI/MVGRL](stage1/r3-register-reconciliation-r10-dcln-ggd-dgi-mvgrl-2026-11-30.md)

这些报告是案例级审计记录，不代表202篇论文的全部前序关系均已完成同等深度核查。具体事实与证据状态以各报告和单篇资产为准。

七类问题入口与六项专题不是一一对应关系；六层学习过程则是比较完整方法的观察视角，不是固定模型框架。

### 4. 论文与证据入口

- [202篇论文身份台账](stage1/all-papers-review-register-2026-11-29.md)：身份、版本、专题入口和证据状态的总登记。
- [B去重资产索引](W005_B_DEDUPLICATED_ASSET_INDEX_2026-11-29.md)
- [E去重资产索引](W005_E_DEDUPLICATED_ASSET_INDEX_2026-11-29.md)
- [F去重资产索引](W005_F_DEDUPLICATED_ASSET_INDEX_2026-11-29.md)

**B/E/F源分支状态：** 三个方向内部研究和质量收尾均已完成，目前作为知识资产分支保留，没有自动待执行任务。它们保存单篇方法文档和方向内部综合，后续是否重新使用或重启，由具体研究任务决定。

- [B：负样本学习知识资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/README.md)
- [E：群体、成员与多粒度学习知识资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/README.md)
- [F：学习任务与训练组织知识资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/README.md)
- [单篇方法研究资产规范](W005_METHOD_ASSET_GUIDE.md)：说明B/E/F单篇论文文档的内容、证据和去重要求。
- [R2剩余资产核对](stage1/r2-remaining-asset-coverage-audit-2026-11-30.md)：核对未直接进入五项专题报告的资产。
- [R3-6 R10关系核查](stage1/r3-register-reconciliation-r10-dcln-ggd-dgi-mvgrl-2026-11-30.md)：最后一批定向前序关系与机制核查。

单篇方法文档仍是具体论文公式、代码路径、作者实验和未知内容的详细来源。

## 三、阶段1成果的范围限制

- 202篇论文身份均已登记，另有1项非论文内部资产；这不代表202篇论文都完成同等深度的全文、代码和前序关系审计。
- 六项专题均完成第一轮综合，R3-6完成了定向关系核查；不代表建立了全部论文的完整引用谱系。
- 作者代码静态检查不等于运行或复现；作者实验不能自动证明某个组件的独立因果作用。
- 当前总体认识不是GCL领域穷尽性综述，也没有确定项目具体研究问题、方法底座或实验协议。

## 四、论文资产的当前使用方式

- B、E两个分支的论文索引、单篇方法文档和方向综合是主要方法知识来源。
- 阶段1总体GCL研究认识、论文台账及B×E R01–R11报告按当前构思需要调用，不要求重新逐篇阅读或按既有分类寻找候选。
- 先利用已有知识开展联想和方法构思；当某个设计需要进一步理解或确认时，再定向回到论文、补充材料和作者代码。
- 不要求先确认研究空白，不强制B×E组合，不把旧候选、旧问题清单或报告中的历史“下一步”作为当前任务。
- W005当前不调用W001–W004历史研究、Suitable项目历史实验、main的SHARED_METHOD_DEVELOPMENT及其他间接汇总这些内容的材料。

## 五、其他历史研究资产与归档

- [研究方式调整与Suitable历史实验校准](W005_RESEARCH_WORKFLOW_AND_EVIDENCE_CALIBRATION_2026-11-29.md)：仅作为历史文件保留，不属于当前W005方法研究资料来源。
- [LOG](LOG.md)：按时间追加研究记录。
- [archive](archive/README.md)：阶段0前材料、被替代草稿、旧的共同研究基础快照及已完成交接文件的归档说明。

当前状态以[STATE.md](STATE.md)为准；历史报告中的“下一步/待办”只代表形成报告时的计划，不自动成为当前任务。

## 当前研究报告

- [W005 STATE](STATE.md)：当前工作状态、研究边界和连续性入口。
- [W005研究指南](RESEARCH_GUIDE.md)：当前论文资产使用方式、方法构思原则和资料边界。
- [B×E R01–R11报告](#当前工作开放式gcl方法构思与发展)：已完成的交叉方法研究资产。
- 其他研究报告、论文台账和单篇方法文档均保留为知识资产，按当前思考需要调用；形成时的“下一步”不自动构成当前待办。

## 历史研究：节点级辅助任务参与方式的前作核查与研究判断（第十三至第二十一轮）

> 本节为已完成的历史研究。原定的零优化步梯度分解已被2026-12-01最新要求暂停，不再是当前待办；当前任务是开放式GCL方法构思与发展，见上方当前工作说明。

第二十轮进一步核对SUGRL、GraphRank、RELGCL、C2F、NeRS和Node Similarity，发现有限margin、集合排序、signed target和连续关系权重均已有近邻方法。InfoNCE中单个负样本梯度会随softmax概率减小，但所有负样本的总梯度质量为1-p_pos，不能只凭单项梯度小就认为整体负向推动可以忽略。当前有限分离仅保留为待核问题；下一步分析真实同配图中单项/总负向梯度及其与关系来源的联系，判断是否存在影响冻结表示的实际问题。

- [逐篇论文问题收集总索引](paperwise_problem_collection/README.md)
- [批次01：P001–P008](paperwise_problem_collection/batch-01-p001-p008.md)
- [批次02：P009–P016](paperwise_problem_collection/batch-02-p009-p016.md)
- [批次03：P017–P024](paperwise_problem_collection/batch-03-p017-p024.md)
- [批次04：P025–P032](paperwise_problem_collection/batch-04-p025-p032.md)
- [批次05：P033–P040](paperwise_problem_collection/batch-05-p033-p040.md)
- [批次06：P041–P048](paperwise_problem_collection/batch-06-p041-p048.md)
- [批次07：P049–P056](paperwise_problem_collection/batch-07-p049-p056.md)
- [批次08：P057–P064](paperwise_problem_collection/batch-08-p057-p064.md)
- [批次09：P065–P072](paperwise_problem_collection/batch-09-p065-p072.md)
- [批次10：P073–P080](paperwise_problem_collection/batch-10-p073-p080.md)
- [批次11：P081–P088](paperwise_problem_collection/batch-11-p081-p088.md)
- [批次12：P089–P096](paperwise_problem_collection/batch-12-p089-p096.md)
- [批次13：P097–P104](paperwise_problem_collection/batch-13-p097-p104.md)
- [批次14：P105–P112](paperwise_problem_collection/batch-14-p105-p112.md)
- [批次15：P113–P120](paperwise_problem_collection/batch-15-p113-p120.md)
- [批次16：P121–P128](paperwise_problem_collection/batch-16-p121-p128.md)
- [批次17：P129–P136](paperwise_problem_collection/batch-17-p129-p136.md)
- [批次18：P137–P144](paperwise_problem_collection/batch-18-p137-p144.md)
- [批次19：P145–P152](paperwise_problem_collection/batch-19-p145-p152.md)
- [批次20：P153–P160](paperwise_problem_collection/batch-20-p153-p160.md)
- [批次21：P161–P168](paperwise_problem_collection/batch-21-p161-p168.md)
- [批次22：P169–P176](paperwise_problem_collection/batch-22-p169-p176.md)
- [批次23：P177–P184](paperwise_problem_collection/batch-23-p177-p184.md)
- [批次24：P185–P192](paperwise_problem_collection/batch-24-p185-p192.md)
- [批次25：P193–P200](paperwise_problem_collection/batch-25-p193-p200.md)
- [批次26：P201–P202](paperwise_problem_collection/batch-26-p201-p202.md)
- [全量研究问题与不同解决方式比较（第一轮）](paperwise_problem_collection/research-problems-and-comparative-solutions-2026-12-01.md)：全部202个论文ID已纳入工作性组织，作为R1来源资产。
- [R1共同GCL研究问题地图](paperwise_problem_collection/common-gcl-research-problem-map-r1-2026-12-01.md)：重新审视原10个主阅读位置，形成六个共同研究问题及三类跨问题维度，P001–P202主阅读位置追溯完整。
- [R2-01节点关系角色与负样本集合组织](paperwise_problem_collection/R2-01-node-relation-roles-and-negative-set-organization-2026-12-01.md)：已完成RQ1/RQ2第一组完整方法比较，区分关系依据、学习角色、候选集合、active集合与直接训练节点。
- [R2-02群体成员共同学习与多粒度对象学习](paperwise_problem_collection/R2-02-group-member-and-multigranular-learning-comparison-2026-12-01.md)：已完成RQ3/RQ4第二组比较，区分群体关系、成员贡献、邻域/子图/集合/全局对象及层次训练。
- [R2-03不同表示来源与最终节点表示](paperwise_problem_collection/R2-03-representation-sources-and-final-node-readout-comparison-2026-12-01.md)：已完成RQ5第三组比较，区分表示来源、比较任务、参数更新及最终读出。
- [R3-01研究机会初筛与历史证据校准](paperwise_problem_collection/R3-01-paper-grounded-opportunity-screening-and-history-calibration-2026-12-01.md)：已完成RQ1–RQ6及C1的首轮机会筛查，并用W001/W003/W004历史证据排除直接重复路线。
- [R3-02逐节点负样本参与与比较任务组织定向覆盖核查](paperwise_problem_collection/R3-02-node-wise-negative-task-and-candidate-role-coverage-audit-2026-12-01.md)：已撤回机会A宽泛表述，严格交集版本暂不确认为研究机会。
- [负样本学习完整方法与研究发展空间](paperwise_problem_collection/negative-learning-comparative-development-2026-12-01.md)：第一轮比较及补漏修订已完成。
- [B方向遗漏补充与反向核查](paperwise_problem_collection/B-negative-learning-omission-supplement-and-reverse-check-2026-12-01.md)：已完成。
- [群体与成员共同学习完整方法与研究发展空间](paperwise_problem_collection/group-member-colearning-comparative-development-2026-12-01.md)：第一轮比较及补漏修订已完成。
- [E方向遗漏补充与反向核查](paperwise_problem_collection/E-group-member-omission-supplement-and-reverse-check-2026-12-01.md)：已完成。
- [学习任务组织与最终节点表示形成的深入比较](paperwise_problem_collection/task-organization-and-final-node-representation-comparative-development-2026-12-01.md)：第一轮比较及补漏修订已完成。
- [F方向遗漏补充与反向核查](paperwise_problem_collection/F-task-organization-omission-supplement-and-reverse-check-2026-12-01.md)：已完成。
- [B/E/F三组深入比较覆盖范围与片面性复盘](paperwise_problem_collection/three-comparisons-coverage-retrospective-2026-12-01.md)：已完成；B、E、F补漏均已完成。
- [W005 R1：共同GCL研究问题地图](paperwise_problem_collection/common-gcl-research-problem-map-r1-2026-12-01.md)：已完成首轮问题凝练。
- [W005 R2-01：节点关系角色与负样本集合组织](paperwise_problem_collection/R2-01-node-relation-roles-and-negative-set-organization-2026-12-01.md)：RQ1/RQ2第一组比较已完成。
- [W005 R2-02：群体成员共同学习与多粒度对象学习](paperwise_problem_collection/R2-02-group-member-and-multigranular-learning-comparison-2026-12-01.md)：RQ3/RQ4第二组比较已完成。
- [W005 R2-03：不同表示来源与最终节点表示](paperwise_problem_collection/R2-03-representation-sources-and-final-node-readout-comparison-2026-12-01.md)：RQ5第三组比较已完成。
- [W005 R2整体校准](paperwise_problem_collection/R2-cross-problem-calibration-2026-12-01.md)：已完成RQ1–RQ5边界、跨报告论文身份与自然交叉校准。
- [W005 R3-01研究机会初筛与历史证据校准](paperwise_problem_collection/R3-01-paper-grounded-opportunity-screening-and-history-calibration-2026-12-01.md)：已完成初筛与历史证据校准。
- [W005 R3-02逐节点负样本参与与比较任务组织](paperwise_problem_collection/R3-02-node-wise-negative-task-and-candidate-role-coverage-audit-2026-12-01.md)：机会A宽泛表述已撤回。
- [W005 R3-03群体成员关系独立学习价值](paperwise_problem_collection/R3-03-group-member-independent-learning-value-audit-2026-12-01.md)：机会B宽泛表述已撤回。
- [W005 R3-04 R1剩余共同问题与跨问题维度复核](paperwise_problem_collection/R3-04-review-of-remaining-common-problems-and-next-research-mode-2026-12-01.md)：R3首轮筛查完成，下一项转向成熟GCL问题下不同完整解决方式的发展比较。

- [W005 MD-01成熟GCL问题的发展入口比较](paperwise_problem_collection/MD-01-mature-gcl-problem-development-entry-comparison-2026-12-01.md)：历史工作入口比较，负样本学习曾暂列优先深入的问题家族；不构成当前正式方向。

- [W005 MD-02负样本学习三种解决路线的完整方法比较](paperwise_problem_collection/MD-02-negative-learning-solution-route-comparison-2026-12-01.md)：历史比较记录，区分关系角色调整、候选参与组织和多种比较要求；不构成当前研究路线。


- [W005 MD-03负样本关系作用与比较要求](paperwise_problem_collection/MD-03-negative-comparison-requirements-and-mature-method-development-2026-12-01.md)：历史定向比较已完成；MD-04只是当时的接续建议，已被用户最新要求覆盖，不再作为当前路线。
- [W005 B×E交叉方向纠偏：以群体/成员关系组织负样本集合](paperwise_problem_collection/BE-cross-negative-set-organization-reorientation-2026-12-01.md)：根据用户最新要求暂停B单线与E单线候选，转向研究负样本集合内部的群体/成员关系及共同竞争；尚未确认研究空白或形成方法。


- [W005第一轮：基于已有GCL完整方法的开放式方法发展与交叉探索](W005_OPEN_METHOD_DEVELOPMENT_ROUND1_2026-12-01.md)：形成两个待深化的完整学习方式，说明训练过程、具体节点例、最接近方法、历史证据和风险；未确定最终方法或启动实验。

- [W005两个开放式方法候选的完整学习过程审查](W005_OPEN_METHOD_CANDIDATE_AUDIT_ROUND1_2026-12-01.md)：已完成候选一和候选二的训练对象、关系依据、正负样本、任务作用、参数更新及最终读出审查，并修订两种学习方式。

- [成熟完整GCL方法的发展脉络与两个候选的再发展（第二轮）](w005-complete-method-lineage-and-candidate-development-round2-2026-12-01.md)：整理ASP/ASP-adaptive、GSC/FOSSIL、N2N/NCLA、gCooL/DCMSL等前作发展关系，并进一步修订候选一和候选二。

- [候选一的相对比较前作直接对照与完整方法边界（第三轮）](w005-candidate-one-relative-comparison-predecessor-audit-round3-2026-12-01.md)：补充SUGRL、GraphRank、SimGRL、NeRS、GALE等近邻方法，进一步收窄候选一的潜在贡献边界。

- [候选一不同训练组织的节点级推演与冲突审查（第四轮）](w005-candidate-one-training-organization-stress-test-round4-2026-12-01.md)：以具体节点分析身份负样本与来源排序的共同作用，比较A/B/C三种完整训练组织。

- [完整GCL方法谱系与前作发展方式研究（第五轮）](w005-method-lineage-and-predecessor-development-round5-2026-12-01.md)：研究GSC→FOSSIL、2025 ASP→ASP-adaptive、ProGCL及N2N/NCLA等完整方法的发展方式，并据此评估两个候选。


- [候选一A/B/C与成熟多来源GCL方法的完整对照（第六轮）](w005-candidate-one-direct-predecessor-comparison-round6-2026-12-01.md)：对照NeRS、MUSE、AlignGate v3、CDLG、SMDGCL、GTCA、Node Similarity、C2F等，修正候选一的来源表示与pairwise rank含义，并调整后续研究入口。

- [多来源节点表示与融合任务的完整方法发展比较（第七轮）](w005-multisource-representation-and-fusion-task-development-round7-2026-12-01.md)：比较MUSE、ASP/ASP-adaptive、AMPGCL、NeRS、AlignGate v3和FB-GCL，形成MUSE式属性/上下文视图与AlignGate式alignment-only融合的待发展路线。

- [MUSE与AlignGate的完整训练机制审查及发展路线修订（第八轮）](w005-muse-aligngate-transfer-audit-and-route-revision-round8-2026-12-01.md)：修正MUSE控制器梯度路径与AlignGate偏差诊断的适用范围；结合MUSE的融合目标消融和同配图作者结果，将直接迁移路线降级，转向分支身份与融合身份目标的共同组织问题。

- [多来源GCL中节点身份监督位置与融合读出的完整比较（第九轮）](w005-identity-supervision-placement-and-fused-readout-comparison-round9-2026-12-01.md)：统一比较ASP 2023、ASP-adaptive、MUSE、NeRS、AlignGate、AMPGCL和FB-GCL，区分分支身份、跨来源身份、最终融合身份及alignment-only四种不同训练要求。

- [多来源身份目标的梯度路径与编码器共享方式比较（第十轮）](w005-multisource-identity-objectives-gradient-paths-round10-2026-12-01.md)：比较ASP 2023、ASP-adaptive、MUSE、NeRS、AlignGate、AMPGCL和FB-GCL的损失梯度、参数共享及最终读出。

- [GraphCBV近邻方法与作者代码核查（第十一轮）](w005-graphcbv-near-predecessor-audit-round11-2026-12-01.md)：确认Anchor Contrast与Feature Fusion Contrast自适应融合已有直接先例，并审计其真实类别数依赖、聚类任务边界和公开代码问题。

- [节点级任务分配、表示门控与负样本加权的边界比较（第十二轮）](w005-node-wise-task-allocation-and-adaptive-contrast-boundary-round12-2026-12-01.md)：区分GraphCBV全局目标权重、MUSE/ASPECT/AlignGate节点级表示门控、DPCAC/NHGMI节点级负样本调整和CurGL节点级任务路由。

- [节点级辅助任务参与方式的定向前作核查（第十三轮）](w005-node-wise-auxiliary-task-participation-audit-round13-2026-12-01.md)：复核S3-CL、POT、HCHSM、CurGL、MUSE、AlignGate、DPCAC、HALO、NHGMI、ML²-GCL及全局多任务方法，区分任务权重、样本重加权、表示门控和任务替换。

- [额外对比任务的独立学习目的与节点级参与信号（第十四轮）](w005-auxiliary-task-independent-purpose-and-node-signal-analysis-round14-2026-12-01.md)：区分最终融合身份对比与节点—上下文/成员关系任务的独立作用，分析逐节点权重是否只是样本重加权，以及关系可靠性、难度、必要性和梯度兼容性等无标签信号的证据边界。

- [节点—成员关系依据与关系可靠性信号审查（第十五轮）](w005-node-member-relation-evidence-and-reliability-audit-round15-2026-12-01.md)：区分成员内部一致性、中心—成员关系、成员贡献和任务适用性；重点复核N2N、NCLA、ML²-GCL、MGDRL、S3-CL、DPCAC及HALO。

- [成员关系任务的独立作用与节点身份对比内部正样本组织比较（第十六轮）](w005-member-task-independent-role-and-adaptive-participation-round16-2026-12-01.md)：比较N2N/NCLA/ML²-GCL与FOSSIL/gCooL/S3-CL，区分成员关系作为节点身份正样本组织与独立子图/群体任务两种学习位置。

- [独立成员关系任务的价值与现有对照审查（第十七轮）](w005-independent-member-task-value-and-existing-controls-round17-2026-12-01.md)：对照FOSSIL、gCooL、S3-CL与N2N/NCLA/ML²-GCL，并结合作者消融及W001/W004历史证据，判断独立成员任务是否提供了无法替代的分类价值。

- [负样本比较要求与有限分离机制的定向审查（第十八轮）](w005-negative-comparison-requirement-and-finite-separation-audit-round18-2026-12-01.md)：比较ProGCL、AUGCL、AdaS、PHASES、SUGRL、GraphRank、RELGCL、C2F、NeRS及Node Similarity，区分候选参与、连续权重、有限分离与相对排序。

- [有限分离要求的梯度含义与项目负样本约束审查（第十九轮）](w005-negative-margin-gradient-semantics-and-project-boundary-round19-2026-12-01.md)：推导InfoNCE与hinge组合的梯度，区分保留真实节点负样本与保留原样InfoNCE公式，并明确有限分离需要改变的目标位置。

- [有限分离前作边界与InfoNCE负向梯度再审（第二十轮）](w005-finite-separation-predecessor-boundary-and-infonce-gradient-audit-round20-2026-12-01.md)：比较SUGRL、GraphRank、RELGCL、C2F、NeRS、Node Similarity，并推导InfoNCE单项负梯度与总负向梯度质量，修正有限分离方向的研究问题。

- [InfoNCE负样本梯度质量、方向与关系来源分布分析（第二十一轮）](w005-infonce-negative-gradient-mass-and-relation-source-analysis-round21-2026-12-01.md)：核对GRACE实际分母，推导单项与总负样本梯度、query/key角色和共享编码器梯度路径，并审查Suitable历史负梯度探针的证据边界。

## 当前开放式方法研究：独立重启 R01

- [独立重启 R01：中间层成员学习任务的两种组织方式比较](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/open-method-development/independent-restart-r01-intermediate-layer-member-learning-2026-12-02.md)
- 当前比较：中心—成员关系分布一致性；成员对中心中间表示的实际影响分布。
- 暂定优先：成员实际影响分布。尚未定稿，不启动训练。
