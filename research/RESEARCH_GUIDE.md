# W005当前研究指南

**当前状态（2026-11-30）：阶段0完成；阶段1已完成六项专题第一轮综合、七类研究问题地图、R1跨专题整合、R2剩余资产核对、R3-6 R1—R10定向关系审计及N专题R7-6差异校正。202篇论文身份均已登记，但不代表全部论文完成同等深度的全文/代码审计。阶段1总体独立反向审查已在独立分支提交，并与总协调自查完成差异比较；总体认识主文档已整合修订，相关导航与状态文件已同步，最终验收意见已形成并建议通过（附范围限制）；当前待用户确认是否正式关闭阶段1。阶段1尚未关闭。
当前研究范围和资料边界以[阶段0约定](W005_STAGE0_SCOPE_SOURCE_AND_ANTI_PATH_DEPENDENCY_PROTOCOL_2026-11-29.md)为准；本指南只提供执行导航，不另行扩大或改变其范围。

## 1. 新对话必读顺序

1. main [AGENTS.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/AGENTS.md)，特别是W005总体研究认识阶段的资料隔离例外；
2. main [RESEARCH_TOPIC.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/RESEARCH_TOPIC.md)，仅用于恢复项目长期目标和正式任务定义；
3. 本分支[STATE.md](STATE.md)；
4. [阶段0研究边界、资料来源与反路径依赖约定](W005_STAGE0_SCOPE_SOURCE_AND_ANTI_PATH_DEPENDENCY_PROTOCOL_2026-11-29.md)；
5. [W005整体研究路线](W005_RESEARCH_ROADMAP.md)。

**阶段1不要把main的SHARED_METHOD_DEVELOPMENT.md作为整体输入。** 该文件混合了成熟方法、W001–W004历史研究和Suitable项目实验。需要的成熟方法知识从B/E/F单篇资产和对应原始论文重新取得。

## 2. 阶段1允许使用的研究资产

### B：负样本学习

- [B当前STATE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/STATE.md)
- [B单篇方法资产目录](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/README.md)
- [B阶段3纯文献整体综合](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/W005_B_STAGE3_SYNTHESIS_2026-11-29.md)

B-S3.4是纯文献综合，可作为方向内知识入口；使用其他报告时，跳过其中涉及Suitable和W001–W004的部分。

### E：群体、成员与多粒度对象

- [E当前STATE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/STATE.md)
- [E单篇方法资产目录](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/README.md)
- [E阶段3综合](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/W005_E_STAGE3_SYNTHESIS_2026-11-28.md)
- [E术语与内容终审](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/W005_E_GCL_TERMINOLOGY_AND_CONTENT_AUDIT_2026-11-29.md)

E的综合和部分比较报告含有Suitable项目证据。阶段1只使用能够明确识别为论文原文、作者实现和作者实验的内容；项目实验部分不得使用。无法分离时回到单篇方法文档和原论文。

### F：学习任务组织

- [F当前STATE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/STATE.md)
- [F单篇方法资产目录](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/README.md)
- [F统一任务—机制地图](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/W005_F_S3_1_R2_FULL_TASK_MECHANISM_MAP_2026-11-28.md)
- [F完整学习组织综合](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/W005_F_S3_2_R3_INTEGRATED_LEARNING_ORGANIZATION_AND_EVIDENCE_2026-11-29.md)
- [F内部质量审查](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/W005_F_S3_3_INTERNAL_QUALITY_AND_ENTRYPOINT_READINESS_AUDIT_2026-11-29.md)

F的部分综合报告包含Suitable项目实验。阶段1只使用能够明确识别的论文事实、作者实现和作者实验；不得使用项目实验部分。无法分离时回到单篇方法文档和原论文。

## 3. 允许补充的外部资料

可以使用B/E/F已有资产对应的GCL原论文、作者公开代码、补充材料和作者实验。用户已判断当前资料足以进入总体认识整理，暂不开展大范围文献拓展。只有当总体整理或独立反向审查暴露出具体、重要且影响判断的事实盲区时，才定向查找相关论文或作者资料；不为论文数量、覆盖形式或预设分类而搜索。

所有重要结论须区分：
- 论文事实；
- 作者实现；
- 作者实验；
- 研究者分析；
- 未知或待核。

## 4. 阶段1禁止使用的资料

- W001、W002、W003、W004历史研究分支及其候选、报告、实验解释和摘要；
- Suitable项目的全部历史实验、事后诊断和校准报告；
- main SHARED_METHOD_DEVELOPMENT.md整体；
- W005 R1–R4历史方法候选、已撤回的R2四个跨方向入口及旧自动续接案例；
- B/E/F报告中无法与上述历史内容可靠分离的段落。

这些资料保留在仓库中，但不属于阶段1输入。不要通过记忆、旧STATE、LOG、共享总结或其他分支的间接引用引入。

## 5. 阶段1要做与不做

**要做：**
- 分别理解B/E/F实际建立的GCL知识；
- 以完整方法为单位理解学习对象、目标、训练组织和节点表示形成；
- 比较方法之间真实的联系、差异、互补和冲突；
- 对B/E/F以外的研究保持开放；只有总体整理或独立审查暴露具体重要盲区时才定向补充；
- 追溯原文、作者代码和作者实验；
- 后期开展不先阅读主综合结论的独立反向审查。

**不做：**
- 不提出具体研究问题、方法候选或方向排名；
- 不将B/E/F变成GCL领域边界；
- 不以保留传统节点级负样本作为文献筛选条件；
- 不使用Suitable历史结果；
- 不设计实验协议、不选择基线或数据集、不启动训练。

## 5.1 全部论文专题化研究的强制要求（R7）

用户要求覆盖B/E/F资产中的全部论文，但不要求每篇都写成一篇同等篇幅的独立长报告。当前[全量台账](W005_STAGE1_ALL_PAPERS_REVIEW_REGISTER_2026-11-29.md)登记202个去重论文身份，另有1项非论文内部资产；[专题组织地图](W005_STAGE1_CORPUS_TOPIC_ORGANIZATION_MAP_DRAFT_2026-11-29.md)为全部202篇建立了暂定主入口。版本和身份如需修正，必须记录依据。

每篇论文必须进入至少一个相关专题，并在专题比较中得到足够覆盖：
- 论文身份、正式版本、相关版本和可获得资料；
- 作者从哪些前序工作出发、发现了什么具体问题、如何解释问题原因；
- 为什么选择当前解决方式，而不是其他可能的改变位置；
- 完整学习框架中保留、改变和新增的机制，以及对节点/图表示的实际作用；
- 与最接近前序工作的逐项比较，区分真正新增、直接继承、场景迁移和简单组合；
- 理论、实验、消融、代码、训练协议和最终readout分别支持什么；
- 贡献边界、适用条件、证据不足和我们的独立判断。

**质量规则：**
1. 以专题为主要研究单位，将所有相关论文放在一起比较；不能只挑代表论文或容易取得全文的论文。
2. 每篇论文有一个暂定主入口，但专题归属不互斥；一篇论文可以进入多个专题，后续按实际机制补充交叉链接。
3. 已有单篇方法文档是详细事实来源，但不能未经原文核查直接复制为专题结论。
4. 专题内必须比较具体问题解释、解决方式、完整学习过程和最接近前序工作；不能只写“与某某类似”。
5. 全文不可得时继续查找作者版本、机构仓储和补充资料；仍不可得则标记“受资料限制未完成”，记录已查来源及无法作出的判断。
6. 作者动机、论文事实、作者代码、作者实验和研究者判断分开记录。
7. 每轮更新专题覆盖的论文ID、证据状态、交叉关系、未解决问题和下一专题工作；批次按专题复杂度决定，不按固定论文数。
8. 全部专题完成后，再做跨专题研究问题演化、方法前序关系和贡献边界的最终综合。
9. R5代表案例和R6少量单篇报告只作为已有证据，不构成全量专题研究完成的证明。

## 6. 当前研究入口与成果要求

**历史阶段记录（2026-11-29）：** 当时R1–R5和少量R6单篇核查已完成，202篇论文专题化研究尚未完成，因此暂停最终验收。此后专题综合、R2覆盖核对及R3-6 R10已推进；当前进度以本指南顶部、STATE和当前接续部分为准。

### 6.1 阶段1成果结构与三套认识框架

阶段1的资料成果与概念框架需要分开理解：

1. **单篇方法文档：详细事实来源。** 保留论文自身术语、完整方法、公式、作者实现、作者实验和未知内容。
2. **六项专题报告：组织已有论文知识。** N、R、G、V、T、O分别整理负样本学习、正向关系、比较对象与学习粒度、多视图与表示来源、多任务与训练组织、对比及替代目标。
3. **七类研究问题入口：定位作者实际解决的问题。** 它们不是同层次、互斥的领域分类。
4. **六层学习过程：比较完整方法。** 图观察与表示来源、关系依据、学习对象与参与范围、学习要求与目标表达、训练组织与参数更新、最终表示与读出。
5. **总体研究认识主文档：跨专题综合。** 解释上述三套结构的联系、方法之间的真实差异、前序关系、贡献边界及证据状态。

这三套结构不是一一对应关系。六项专题用于组织论文，七类问题用于理解研究动机和问题，六层过程用于比较实际学习机制。六层过程是分析视角，不是固定模型框架。

### 6.2 术语与分类边界

- G专题正式名称为“比较对象与学习粒度”；群体、成员关系是其中的重要内容，但不能将G整体缩窄为社区学习。
- 术语必须跟随具体论文和实际机制。不要把anchor、query、key等词作为所有GCL方法的通用术语或必填字段；只有原文/代码使用，或解释具体公式确有必要时才使用。
- 优先按实际对象描述：节点/节点表示、正负样本、参与比较的表示、邻域、群体/原型、子图、全图摘要、属性、超边、损失项、参数更新和最终读出。
- 图消息传递中的邻居与损失中的比较对象，只在影响方法理解时区分；不为每篇论文罗列无关角色。
- 六层学习过程是阅读和比较方法的视角，不是固定模型框架。六项专题、七类问题入口和六层观察过程均不构成互斥分类。
- 不为形式完整增加冗余术语、字段、表格或分类。论文事实、作者实现、作者实验、研究者分析和未知内容必须分开。

### 6.3 当前文件与修订任务

- [R3经R4修订版总体认识](W005_STAGE1_R3_REVISED_AFTER_R4_2026-11-29.md)：R1–R5初步总体认识主体；不是全量论文梳理的替代。
- [R4独立审查与R3修订决定](W005_STAGE1_R4_REVIEW_AND_R3_REVISION_2026-11-29.md)
- [全部论文台账与专题入口](W005_STAGE1_ALL_PAPERS_REVIEW_REGISTER_2026-11-29.md)：202篇身份、主入口和证据进度。
- [全量论文专题组织框架与初步映射](W005_STAGE1_CORPUS_TOPIC_ORGANIZATION_MAP_DRAFT_2026-11-29.md)：当前专题结构和交叉比较入口。
- [R7-1：负样本学习专题边界与全量关联论文初步核对](W005_STAGE1_TOPIC_N_NEGATIVE_LEARNING_SCOPE_AND_MEMBERSHIP_2026-11-29.md)：第一轮跨B/E/F专题成员与负对象边界审查；尚非专题完整比较。
- [R6-1首轮逐篇梳理](W005_STAGE1_ALL_PAPERS_R6_01_B_P001_P002_2026-11-29.md)：P001 ACGA完成；P002开始公开资料核查。
- [R6-2第二轮逐篇梳理](W005_STAGE1_ALL_PAPERS_R6_02_B_P002_P003_2026-11-29.md)：P002 AD-RGCL受资料限制未完成；P003 AGE完成；P203+ ERMAV为尚未确认直接关系的候选线索。
- [代表案例验收材料](W005_STAGE1_ACCEPTANCE_REVIEW_GCL_COMPLETE_LEARNING_MODES_2026-11-29.md)：仅供初步总体认识参考，不能代替全量梳理。
- [覆盖审查与成果形式修订](W005_STAGE1_ACCEPTANCE_COVERAGE_AUDIT_2026-11-29.md)：已纠正此前将Anchor/Key及F索引泛化的建议，并明确阶段1成果的实际用途和组织方式。
- [资产盘点R1：B/E/F目录基线与文件名级重复检查](W005_STAGE1_ASSET_INVENTORY_R1_2026-11-29.md)：确认214份本地Markdown资产、7组同名重复候选、12项跨分支共享方法引用及F README重复登记问题；明确目录计数不等于唯一论文数。
- [资产身份核对R2：七组同名论文及主入口判断](W005_STAGE1_ASSET_IDENTITY_R2_SAME_NAME_RECONCILIATION_2026-11-29.md)：七组同名候选已确认为7篇论文，提出每篇主入口和补充文档；发现gCooL两份源文档题名错误，未修改源分支。
- [资产身份核对R3：12项跨分支共享方法引用](W005_STAGE1_ASSET_IDENTITY_R3_SHARED_REFERENCE_RECONCILIATION_2026-11-29.md)：12项共享引用全部核对，均指向现有唯一主入口；保留DPCAC/NCLA旧固定快照与当前文档的微小文字差异，以及DCMSL的F主入口、E补充关系。
- [资产身份核对R4：不同文件名下的同论文记录与近似名称排查](W005_STAGE1_ASSET_IDENTITY_R4_DIFFERENT_FILENAME_DUPLICATE_RECONCILIATION_2026-11-29.md)：确认PNS/Probing Negative Sampling、Injective Multi-Scale GCL/MS-CIA、IJCAI2025 UGCL三组不同文件名重复记录；并排除多个近似名称/缩写碰撞。

**B分支去重资产索引已完成**：[W005-B去重研究资产索引](W005_B_DEDUPLICATED_ASSET_INDEX_2026-11-29.md)。

**E分支去重资产索引已完成**：[W005-E去重研究资产索引](W005_E_DEDUPLICATED_ASSET_INDEX_2026-11-29.md)。

**F分支去重资产索引已完成**：[W005-F去重研究资产索引](W005_F_DEDUPLICATED_ASSET_INDEX_2026-11-29.md)。索引保留84项F本地资产，明确8项跨分支同论文记录、B/E共享主入口和项目内部资料隔离；不修改F源分支。

**F分支去重资产索引已完成**：[W005-F去重研究资产索引](W005_F_DEDUPLICATED_ASSET_INDEX_2026-11-29.md)。

**总体认识覆盖导航已完成**：[W005阶段1总体认识覆盖导航](W005_STAGE1_FINAL_COVERAGE_MAP_2026-11-29.md)。该文件连接B/E/F已经形成的主要知识、关键机制差异及原始资产入口，不建立GCL领域统一分类，也不把资产数量当作知识覆盖证明。

**GCL实际研究问题初步地图已完成**：[W005阶段1：GCL实际研究问题初步梳理](W005_STAGE1_GCL_RESEARCH_PROBLEM_MAP_2026-11-29.md)。该报告调用R3/R5及B/E/F已有综合，归纳七类相互交叉的问题；不代表领域穷尽，也不提出项目研究问题。

**问题之间的联系与区别已初步整理**：[W005阶段1：GCL研究问题之间的联系、区别与贡献形成逻辑](W005_STAGE1_GCL_RESEARCH_PROBLEM_RELATIONSHIPS_2026-11-29.md)。该报告进一步区分观察、关系、比较对象和训练组织，比较了六组交叉关系及三类宽泛问题的不同解决方式。

**第一轮跨方向发展脉络地图已完成**：[W005阶段1：GCL研究问题的发展脉络与论文之间的实际关系](W005_STAGE1_GCL_RESEARCH_DEVELOPMENT_LINEAGES_2026-11-29.md)。该报告梳理八类主要发展脉络，区分明确继承、问题递进、并行路线和机制关联；它不是全部202篇论文的前序关系审计，仍有多个脉络待分轮补齐。

**R专题第一轮机制综合已完成**：[W005阶段1：正向关系与节点关系学习的发展脉络](W005_STAGE1_POSITIVE_RELATION_AND_NODE_RELATION_LINEAGES_2026-11-30.md)。该报告纳入24篇R主入口及16项直接交叉资产，区分邻居/上下文、关系证据、软关系目标、正关系发现反馈和群体关系；不代表全部前序关系审计或领域穷尽。

**群体、成员与多粒度专题第一轮机制综合已完成**：[W005阶段1：群体、成员与多粒度对象的发展关系](W005_STAGE1_GROUP_MEMBER_AND_MULTIGRANULAR_DEVELOPMENT_LINEAGES_2026-11-30.md)。该报告比较群体形成、成员参与、子图/超边及多粒度任务，区分不同对象单位、负对象和梯度路径；不代表全部前序关系审计或领域穷尽。

**多视图与表示来源专题第一轮机制综合已完成**：[W005阶段1：多视图与表示来源的发展关系](W005_STAGE1_MULTI_VIEW_AND_REPRESENTATION_SOURCE_LINEAGES_2026-11-30.md)。该报告区分图观察来源、表示来源、比较任务、梯度联系和最终读出；不代表全部前序关系审计或领域穷尽。

**多任务与训练组织专题第一轮机制综合已完成**：[W005阶段1：多任务与训练组织的发展关系](W005_STAGE1_MULTI_TASK_AND_TRAINING_ORGANIZATION_LINEAGES_2026-11-30.md)。该报告区分任务目标、全局权重、梯度协调、时间调度、节点级任务分配、交替反馈和负样本参与日程；不代表全部前序关系审计或领域穷尽。

**对比目标与替代自监督目标专题第一轮机制综合已完成**：[W005阶段1：对比目标与替代自监督目标的发展关系](W005_STAGE1_CONTRASTIVE_AND_ALTERNATIVE_OBJECTIVES_LINEAGES_2026-11-30.md)。该报告区分互信息估计、InfoNCE、距离/排序、关系目标、分布匹配、辅助目标及无负样本自监督方式；不代表全部前序关系审计或领域穷尽。

**七类问题交叉关系第一轮整合（R1）已完成**：[W005阶段1：七类GCL研究问题的交叉关系与完整学习机制初步整合](W005_STAGE1_CROSS_TOPIC_INTERACTION_MAP_R1_2026-11-30.md)。该报告说明七类问题并非同层次互斥分类，比较图观察、关系依据、对象参与、学习目标、训练组织和最终读出之间的交叉；不是阶段1最终总体认识或独立盲审。

**剩余台账入口与跨专题覆盖核对（R2）已完成第一轮**：[W005阶段1 R2：剩余台账入口与跨专题覆盖核对](W005_STAGE1_R2_REMAINING_ASSET_COVERAGE_AUDIT_2026-11-30.md)。该报告逐项核对77项没有五专题直接链接的台账入口，区分N专题已覆盖、此前总体认识已涉及、相邻机制/支撑证据及跨领域/监督/图级/资料受限边界；不代表所有单篇已重新核实或阶段1最终完成。

**主要前序关系与贡献边界审计（R3-1）已完成第一轮**：[W005阶段1 R3：主要前序关系与论文贡献边界审计](W005_STAGE1_R3_PREDECESSOR_AND_CONTRIBUTION_AUDIT_R1_2026-11-30.md)。该报告区分直接发展、同一研究版本扩展、问题递进、并行路线和机制关联，核查代表性发展关系；不是全部论文前序关系审计。

**负样本学习发展关系与贡献边界审计（R3-2）已完成**：[W005阶段1 R3-2：负样本学习发展关系与贡献边界审计](W005_STAGE1_R3_PREDECESSOR_AND_CONTRIBUTION_AUDIT_R2_2026-11-30.md)。该报告核查DCL/HBNM→ProGCL、GDCL→SAGCL-Zhao等发展关系，并区分负关系估计、集合组成、动态参与和直接训练节点选择；不是全部负样本论文前序关系穷尽。

**群体、邻居、原型、子图与多粒度比较对象审计（R3-3）已完成第一轮**：[W005阶段1 R3-3：群体、邻居、原型、子图与多粒度比较对象的发展关系审计](W005_STAGE1_R3_PREDECESSOR_AND_CONTRIBUTION_AUDIT_R3_2026-11-30.md)。该报告区分逐成员比较、邻域聚合、节点—群体代表、群体整体、子图/集合及多粒度任务，并核查GSC→FOSSIL、CSGCL→DCMSL等发展关系；不是E/F全部相关论文的前序关系穷尽。

**多视图、表示来源与跨层学习发展关系审计（R3-4）已完成第一轮**：[W005阶段1 R3-4：多视图、表示来源与跨层学习的发展关系审计](W005_STAGE1_R3_PREDECESSOR_AND_CONTRIBUTION_AUDIT_R4_2026-11-30.md)。该报告区分图观察来源、表示来源、学习关系、参数更新角色及最终读出，核查ASP→ASP-adaptive直接发展，并比较GraphECL/Sp²GCL、LCN/MUX-GCL等同主题不同组织；不是全部多视图论文的前序关系穷尽。

**R3整体发展关系与贡献边界复核（R3-5）已完成**：[W005阶段1 R3-5：R3-1至R3-4整体发展关系与贡献边界复核](W005_STAGE1_R3_PREDECESSOR_AND_CONTRIBUTION_AUDIT_R5_2026-11-30.md)。该报告对齐五份专题发展关系报告与R3四轮审计，统一关系标签，补入TriCL→H²CL并澄清GMI/GMI++、HCL/HBNM及CSGCL/DCMSL边界；明确R3仍不是202篇论文逐篇前序审计。

**202篇论文台账对照（R3-6 R1）已启动**：[首批台账对照报告](W005_STAGE1_R3_REGISTER_RECONCILIATION_R1_2026-11-30.md)。首批P003/P021/P038/P048/P050已核，P003主要前序关系完成，其他4项仍待追溯论文自身相关工作；下一批P052/P057/P058/P060/P062。

**R3-6 R2第二批已完成**：[第二批台账对照报告](W005_STAGE1_R3_REGISTER_RECONCILIATION_R2_2026-11-30.md)。P057 SGCL、P058 SIGNA、P060 SUGRL主要前序关系已核；P052 PMGCL与P062 WLGCL保留资料限制；下一批P090/P122/P150/P151/P173。

**R3-6 R3第三批已完成**：[第三批台账对照报告](W005_STAGE1_R3_REGISTER_RECONCILIATION_R3_2026-11-30.md)。P122 SPGCL、P150 GRASS、P151 GTCA、P173 ML²-GCL主要前序关系已核；P090 GCLPS因正式全文/引用链资料不足保留待核。下一批P184/P194。

**R3-6 R4第四批已完成**：[第四批台账对照报告](W005_STAGE1_R3_REGISTER_RECONCILIATION_R4_2026-11-30.md)。P184 RELGCL和P194 SimGRL主要前序关系已核；两者的集合相对比较与triplet hinge目标属于并行路线。当前剩余明确待核项目为P021/P038/P048/P050/P052/P062/P090。



**R3-6 R5第五批已完成**：[第五批台账对照报告](W005_STAGE1_R3_REGISTER_RECONCILIATION_R5_2026-11-30.md)。P021/P038/P048主要前序关系已核；P050完成预印本层面核查、正式KDD版差异待核；P090引用链已恢复，并发现高度相似的早期专利公开线索。

**R3-6 R6第六批已完成**：[第六批台账对照报告](W005_STAGE1_R3_REGISTER_RECONCILIATION_R6_2026-11-30.md)。P052正式IJMLC身份、Algorithm 1高层流程及ProGCL/NCLA前序已核；P062正式TMLR身份和MoCHi/WL前序已核，并补查当前官方代码与论文多正目标差异；P050 KDD正式题录确认但ACM全文仍受限；P090与CN119202713A早期公开流程完成权利要求级对照。R主入口明确待核标记由2项降为0项，但完整版本/代码/专利边界及其他专题覆盖仍未完成。

**R3-6 R7补充已完成**：[P050/P090边界核查报告](W005_STAGE1_R3_REGISTER_RECONCILIATION_R7_2026-11-30.md)。P050正式KDD题录已核但ACM全文仍受限；P090与CN119202713A的公开时间线和核心技术流程高度相似，法律及影响关系不作推断。

**R3-6 R8第八批已完成**：[其他专题五项论文前序关系报告](W005_STAGE1_R3_REGISTER_RECONCILIATION_R8_2026-11-30.md)。P064 AMPGCL回应ASP但不是直接版本扩展；P074 CDLG继承DisenGCN的neighborhood routing；P168 MDGCL借鉴MVGRL的PPR扩散但保留local-local任务；P177 MUX-GCL结合跨尺度与负样本研究线；P170 MHGCL-HA因正式Related Work缺失暂不判定直接前序。

**R3-6 R9第九批已完成**：[多任务自监督协调与梯度信号报告](W005_STAGE1_R3_REGISTER_RECONCILIATION_R9_2026-11-30.md)。P131 AutoSSL、P181 PARETOGNN、P156 GraphTCM、P138 ControlG、P153 GradGCL主要前序/关联关系已核；明确区分任务权重搜索、每步梯度协调、任务表示关系建模、时间预算调度及样本/表示梯度学习。

**R3-6 R10第十批已完成**：[DCLN、GGD及DGI/MVGRL机制关系报告](W005_STAGE1_R3_REGISTER_RECONCILIATION_R10_DCLN_GGD_DGI_MVGRL_2026-11-30.md)。P140 DCLN、P092 GGD已核；P085实际为DGD，已修正R9编号。R10区分DGI单视图local-global、MVGRL跨视图local-global、GGD来源组BCE和DCLN的真实节点/维度DCCM。

**当前状态：** N专题R7-6独立审查及差异校正已完成；阶段1总体独立反向审查已在独立分支提交，并与总协调自查完成差异比较。总体认识主文档已修订整合，见[阶段1总体GCL研究认识（修订整合版）](W005_STAGE1_FINAL_OVERALL_GCL_UNDERSTANDING_2026-11-29.md)。独立报告见[总体独立反向审查报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-stage1-independent-review/research/W005_STAGE1_OVERALL_INDEPENDENT_REVERSE_REVIEW_R1_2026-11-30.md)。最终验收意见见[W005阶段1最终验收意见](W005_STAGE1_FINAL_ACCEPTANCE_REVIEW_2026-11-30.md)，建议通过（附范围限制）；当前仅待用户确认是否正式关闭阶段1。
阶段0前的旧研究指南已归档：[旧版RESEARCH_GUIDE快照](archive/W005_RESEARCH_GUIDE_PRE_STAGE0_2026-11-29.md)。该快照只作历史追溯，不是当前执行指令。


## 2026-11-30 当前接续

**总体认识修订已完成第一轮整合：** 当前权威主文档为[W005阶段1总体GCL研究认识（修订整合版）](W005_STAGE1_FINAL_OVERALL_GCL_UNDERSTANDING_2026-11-29.md)。它已整合六项专题、七类问题入口、六层学习过程、R1/R2、R3-6 R1—R10、N专题R7-6以及总体独立反向审查。

**独立审查与差异比较：**
- [总协调反向自查（非盲审）](W005_STAGE1_COORDINATOR_REVERSE_REVIEW_2026-11-30.md)；
- [总体独立反向审查报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-stage1-independent-review/research/W005_STAGE1_OVERALL_INDEPENDENT_REVERSE_REVIEW_R1_2026-11-30.md)。

**当前阶段：** 阶段1总体认识已完成修订收束；[最终验收意见](W005_STAGE1_FINAL_ACCEPTANCE_REVIEW_2026-11-30.md)建议通过（附范围限制），当前待用户确认是否正式关闭阶段1。202篇论文身份及八个暂定主入口已登记，但不代表全部论文完成同等深度的全文、代码和前序关系审计。G专题正式名称为“比较对象与学习粒度”。WLGCL论文定义与作者代码差异、GCLPS早期公开技术方案等贡献边界已在总体主文档中明确。

**最终验收意见：** [W005阶段1总体研究认识最终验收意见](W005_STAGE1_FINAL_ACCEPTANCE_REVIEW_2026-11-30.md)建议通过阶段1总体研究认识成果验收（附范围和证据限制）。总体认识、覆盖导航、台账、STATE、LOG和ROADMAP已完成同步。**阶段1正式关闭仍待用户确认**；即使确认关闭，也不自动启动阶段2，不提出项目方法候选或实验方案。

继续遵循阶段0资料边界：不使用W001–W004历史研究和Suitable项目实验作为当前阶段研究证据；传统节点级负样本项目约束是否调整、实验协议均留待后续分别讨论。
