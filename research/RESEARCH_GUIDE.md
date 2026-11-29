# W005当前研究指南

**当前状态：阶段0已完成；阶段1 R1–R4均已完成，R3总体认识已根据独立反向审查修订。建议阶段1进入完成确认，等待用户判断是否结束本阶段。**  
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

## 6. 当前研究入口

阶段1已完成：
- R1：[B](W005_STAGE1_R1_B_INDEPENDENT_RESTORATION_2026-11-29.md)、[E](W005_STAGE1_R1_E_INDEPENDENT_RESTORATION_2026-11-29.md)、[F](W005_STAGE1_R1_F_INDEPENDENT_RESTORATION_2026-11-29.md)三份独立认识恢复报告及[R1质量审查](W005_STAGE1_R1_QUALITY_AND_NEXT_STEP_2026-11-29.md)；
- R2：[跨分支完整方法案例核验](W005_STAGE1_R2_CROSS_BRANCH_CASE_AUDIT_2026-11-29.md)；
- R3：[总体GCL认识初稿](W005_STAGE1_R3_INITIAL_OVERALL_GCL_UNDERSTANDING_2026-11-29.md)及[经R4修订版](W005_STAGE1_R3_REVISED_AFTER_R4_2026-11-29.md)；
- R4：[独立反向审查、R3修订决定与阶段判断](W005_STAGE1_R4_REVIEW_AND_R3_REVISION_2026-11-29.md)。

R4新增并核实了负样本自由图自监督、节点—全局摘要、节点—属性和超图群体成员学习等方式；同时修正了若干术语和实现边界。总体认识仍不声称GCL文献穷尽，只有出现具体重要事实缺口时才定向核查。

**当前建议：阶段1进入完成确认。** 是否正式结束本阶段由用户决定；在用户确认前不自动启动阶段2，不提出研究问题、方法候选、创新入口、优先级或实验方案。

阶段0前的旧研究指南已归档：[旧版RESEARCH_GUIDE快照](archive/W005_RESEARCH_GUIDE_PRE_STAGE0_2026-11-29.md)。该快照只作历史追溯，不是当前执行指令。
