# W005历史README索引（截至2026-12-02）

本文件保存原README中较长的历史研究报告索引，供需要追溯时使用。

**注意：** 以下报告中的“当前方向”“下一步”“优先”等均为当时记录，不构成当前研究要求。旧 `open-method-development` R01–R08具体方法报告及候选属于用户明确排除的历史探索，不得作为当前研究依据。

---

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

## 历史开放式方法探索记录（不作为当前研究方向）

- [独立重启 R01：中间层成员学习任务的两种组织方式比较](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/open-method-development/independent-restart-r01-intermediate-layer-member-learning-2026-12-02.md)
- 该报告记录当时的一轮探索；其候选和优先判断均为历史内容，不构成当前研究任务。
