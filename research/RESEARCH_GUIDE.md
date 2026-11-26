# 研究知识与历史经验入口

本文件帮助在具体方法研究中调用已有研究，不规定方向、候选数量或阅读流程。原五阶段安排已结束（D008），以下阶段名称仅用于定位历史资料，不是新的研究顺序。原节点间学习效果主题是开放视角。当前任务以 [STATE](STATE.md) 为准，用户正式决策以 [DECISIONS](DECISIONS.md) 为准。本文件不替代论文、代码和实验原始证据。

## 1. 如何真正利用积累

以当前具体研究工作为入口，优先调用真正有帮助的完整 GCL 方法、已有重要问题、作者实验和历史结果；也可从跨领域思想或可信实验出发。已有成熟方法既可以成为研究起点，也可以作为合理替代和对照。结合原有有效机制及不同自然发展方式，不要等方案确定才查相近研究。已有实验同时保留有效认识、失败边界和不确定性，不只是排除清单。以下是知识导航而非研究边界；按需补核证据，不机械重读或再次做全量综述。

| 需要恢复的知识 | 优先入口及进一步追溯 |
|---|---|
| GCL 整体学习过程、节点角色及学习作用 | [第一阶段综合](PHASE1_SYNTHESIS.md)、[第四阶段综合](PHASE4_NODE_WISE_LEARNING_SYNTHESIS_2026-11-26.md)；其中含基础 GCL、节点关系、反馈及参与机制，原报告继续沿链接定位 |
| 已有方法如何在原框架上持续改进 | [第三阶段持续改进案例](PHASE3_GCL_RESEARCH_PROGRESSION_STUDY_2026-11-26.md)、[第三阶段整体复盘](PHASE3_OVERALL_REVIEW_2026-11-26.md)；比较 HeCo++、ASP、Str-GCL、Node Similarity、GRAPE 等实际改动、保留机制、消融及适用条件，不把论文拆成零件 |
| 表示形成、内部层次、辅助信号、特征分工、不同结构/属性来源 | [A 综合](PHASE3_A_SYNTHESIS_2026-11-26.md)、[第二阶段整合](PHASE2_INTEGRATED_REVIEW.md)、[A/B 关系证据协调评估](PHASE3_RELATION_EVIDENCE_REPRESENTATION_COORDINATION_ASSESSMENT_2026-11-26.md)；从 ASP/FB-GCL、LCN、Str-GCL、ASPECT、CDLG 等完整方法理解职责、最终读出及实现边界 |
| 正负关系、困难度、真实候选参与及学习反馈 | [B 综合](PHASE3_B_SYNTHESIS_2026-11-26.md)、[第一阶段综合](PHASE1_SYNTHESIS.md)、[第四阶段节点参与比较](PHASE4_NODE_PARTICIPATION_MECHANISM_COMPARISON_E2NEG_ADNGCL_NEGAMPLIFY_2026-11-26.md)；NCLA、HomoGCL、Node Similarity、GRAPE、IFL、NML-GCL、CaliGCL 等作用不同，不预设增加正样本、困难负或新评分 |
| 节点、群体、局部结构及训练组织 | [第二阶段整合](PHASE2_INTEGRATED_REVIEW.md)、[A 综合](PHASE3_A_SYNTHESIS_2026-11-26.md)、[第四阶段综合](PHASE4_NODE_WISE_LEARNING_SYNTHESIS_2026-11-26.md)；N2N、LS-GCL、TriCL、RELGCL、E2Neg、HCHSM 等任务/负样本边界须分别核实 |
| 已有实验究竟检验过什么 | [第四阶段实验整合](PHASE4_EXPERIMENT_LITERATURE_CROSS_INTEGRATION_2026-11-26.md)、[第五阶段实验整合](PHASE5_EXPERIMENT_LITERATURE_CROSS_INTEGRATION_2026-11-26.md)、[最新弱袋实验复核](PHASE5_GROUP_WEAK_RELATION_EXPERIMENT_REVIEW_2026-11-26.md)；优先追溯相近实现、对照和数据协议，而非重新导入全部旧实验 |

具体机制查 [LEARNING_MECHANISM_INDEX](LEARNING_MECHANISM_INDEX.md)，以其中原报告入口继续定位；论文身份、版本和阅读状态查 [INDEX.csv](../literature/INDEX.csv) 与 [ID_ALIASES](../literature/ID_ALIASES.md)。机制索引的 ESTABLISHED/OPEN 等是历史研究判断，不是当前技术许可、真实覆盖程度或已证明创新空间。A/B 以及原五阶段只是历史知识组织，不要求交叉或依次研究；旧报告中的研究范围和阶段建议不限制新研究。已出现的成熟方法也可以直接作为新构思基础。

## 2. 按实际学习行为调用历史案例

这里保留能够帮助下一次设计的认识与反例，不是负面结论清单或已证明规律。只有当前思路实质相近时才追溯。实际效果与机制诊断、作者实验与项目实验、未训练候选与训练失败必须分开。

- **关系估计、作用与候选质量**：[历史 H/Z 对照](PHASE5_EXPERIMENT_LITERATURE_CROSS_INTEGRATION_2026-11-26.md) 中 matched Cora 10 编码器种子 identity85.0844、positive-only85.5590、negative-only85.1112、both85.4530；历史 test-guided 开发，旧 H 正目标由核生成。它支持在具体目标下比较关系角色，不支持固定“正优于负”的原则。[Suitable 历史案例](https://github.com/coinrainy/Suitable/blob/24eaebeddaa3f753b4dc13a80571f1aff0acf4dc/docs/gcl_research_experience.md) 还记录邻域匹配/纯度、关系教学、普通均匀负权等对照。旧案例的本地 Windows 路径不是当前可访问的原始证据；优先用上述整合报告内固定 GitHub 链接。
- **学习因素、相似度、采样与退化**：[DENS 关系条件化因素](https://github.com/coinrainy/Suitable/blob/593a58d05ba9d833185c8fcca8a8a34b7ea21ace/reports/relation_factor_gcl/report.md) 的 Cora 单种子 FactorK81.4207 vs RandomK83.6531，最终98.3717%与容易负采样重合。具体关系条件对选样作用很弱；不能据此排除全部因素学习。相关的新候选应先考虑成熟替代和目标实际作用。
- **群体、集合、关系不确定性**：[弱袋独立复核](PHASE5_GROUP_WEAK_RELATION_EXPERIMENT_REVIEW_2026-11-26.md) 中106次训练、5独立确认编码器，strong83.2694、weak_struct83.2113、weak_random83.2814。结构分袋增加独立正质量要求，同候选的分袋无独立增量；不能推断群体筛选或其他群体学习无效。对固定群体中心、transport、forest 的证据见[第五阶段实验整合](PHASE5_EXPERIMENT_LITERATURE_CROSS_INTEGRATION_2026-11-26.md)。
- **辅助目标、表示职责、优化与读出**：同一实验整合中的 provider/PRESS、PCGrad、条件矩读出等没有稳定分类增量；多任务梯度关系、代理改善或增加读出容量不是最终价值。与之并列恢复 Str-GCL/LCN/ASP 等作者有实际依据的完整学习方式，不将旧 H/Z 当成唯一框架。
- **几何、关系约束与评价口径**：[候选 A 原始报告入口](https://github.com/coinrainy/Suitable/blob/3c3cdabf3ac457e0304087ca1971c0fbd40ae12f/candidate_a/README.md)。H0/MST 等具体目标未稳定超过对照；432/270标签预算复评不同；保留普通节点负样本。只限制对应机制和协议，不重开已结束的具体路线。早期 CCP-GCL、方向性几何等需要时再追溯旧分支，不批量迁移。

## 3. 构思历史和候选去留

此处只记录具体候选的处置与依据；没有选定的新方法不成为下一轮默认主线。用户正式决策见 DECISIONS。

| 候选 | 当前定位及原因 |
|---|---|
| [关系证据条件化表示协调](PHASE3_RELATION_EVIDENCE_REPRESENTATION_COORDINATION_ASSESSMENT_2026-11-26.md) | D005 暂搁具体方案：来源关系一致不自动要求表示强对齐或解耦 |
| [节点—属性、邻域集合](PHASE5_OPEN_METHOD_IDEA_EXPLORATION_2026-11-26.md) | 储备思想，未选定；旧实验及独立贡献边界见[第五阶段整合 §4](PHASE5_EXPERIMENT_LITERATURE_CROSS_INTEGRATION_2026-11-26.md) |
| [联合匹配、共同相似度](PHASE5_CORE_LEARNING_METHOD_DEVELOPMENT_2026-11-26.md) | 用户不满意，具体实现暂不推进；数学差异的分类依据不足、单分支退化风险，未训练 |
| [阶段式互补](PHASE5_STAGEWISE_COMPLEMENTARY_GCL_2026-11-26.md)、[独立关系发现](PHASE5_INDEPENDENT_RELATION_DISCOVERY_GCL_2026-11-26.md) | 未选定、未训练；用户指出双编码器路径依赖，互补/独立参考的价值缺充分依据，不是禁止多编码器 |
| [分群体负竞争](PHASE5_GROUP_CONDITIONED_GCL_FRAMEWORK_2026-11-26.md)、[群体条件判别](PHASE5_GROUP_RELATION_REFINEMENT_2026-11-26.md) | 历史未验证备选，不因未试就自动优先，也不被弱袋结果否定 |
| [群体弱袋 v1](PHASE5_GROUP_LEVEL_WEAK_RELATION_LEARNING_2026-11-26.md) | D006：已实验，无结构分袋独立增量，停止该实现；不调参挽救 |
| [共同训练群体](PHASE5_RELATION_ORGANIZED_TRAINING_GROUPS_2026-11-26.md)、[双端判别](PHASE5_JOINT_NODE_RELATION_TRAINING_REASSESSMENT_2026-11-26.md) | 未训练，组批主要改变真实候选，联合双端强调困难侧。用户明确对双端不感兴趣；不继续变体 |
| [固定维度分工](PHASE5_TASK_SCOPED_REPRESENTATION_GCL_2026-11-26.md) | D007：用户明确暂停，额外身份任务与固定投影缺充分理由；不自动换门控/维度继续，不代表否定多任务、正负样本或表示学习 |
| [相关节点间的对比关系传递](PHASE5_GRAPH_RELATION_TRANSFER_SOFT_CONTRAST_2026-11-26.md) | 按用户要求仅保留普通未选定、未训练候选。SCE 软目标保留身份及真实节点负样本，原图邻居共享 teacher 关系分布；实际核查 SCE 原文与 RGRL 代码。若相关节点的关系高度冗余，可能仅为普通动态多正的变体；独立收益和完整先例待核，不默认推进。 |
| [节点间可复用的判别能力](PHASE5_DEEP_OPEN_EXPLORATION_SUPPORT_QUERY_CONTRAST_2026-11-26.md) | 未选定、未训练；保留节点真实负对比，比较全成员原型、support/query 原型及由 support 联合求解的临时判别方向；S3-CL 公开 main.py 与论文机制不一致，不能照搬；伪组判别边界、独立收益及直接先例待核。另有正负解耦条件分析及关系对象学习构思，未关闭宽泛方向。 |
| [成熟方法目标发展：SIGNA、RELGCL](PHASE5_MATURE_GCL_OBJECTIVE_DEVELOPMENT_2026-11-26.md) | 用户反馈不具吸引力，暂不优先推进；未选定、未训练，不否定宽泛研究方向。SIGNA：随机角色概率不等于实际损失系数，局部双向关系与全局负关系可独立归一化；须留意邻接判别任务边界和既有软目标先例。RELGCL：集合数目与相对平均关系强度可分开，原 sum/mean/等量采样须比较；不把简单归一化当独立贡献。另有 NCLA 联合多头成熟替代，不默认推进或合并。 |
| [共享特征学习、参照节点参与表示形成](PHASE5_OPEN_CORE_IDEAS_SHARED_FEATURES_COMPARATIVE_ENCODING_2026-11-26.md) | 两项未选定的学习思想，不确定具体方法。NCL 的视觉线性评价与 GCFormer 的有监督图分类机制提供不同依据；对照 CDLG、GRASS、FB-GCL、普通投影和参考相似度线性重参数化。真实节点负样本保留，不默认词典、稀疏性、双分支或负传播。待用户选择后发展。 |

过去的完整阶段与候选状态历史仍可在 [旧 STATE 快照](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/3f6baa4ce3fa0a45e218b38875c16eae022d33b2/research/STATE.md) 及 [LOG](LOG.md) 追溯；旧报告中的“下一步”不覆盖当前 STATE。

## 4. 证据使用

[本轮复盘与证据修正](PHASE5_RESEARCH_WORKFLOW_REVIEW_2026-11-26.md#3-证据可靠性修正对历史核查声明的覆盖说明) 对此前若干第五阶段外部核查声明作出更正，并保存本轮实际核实的来源、版本、位置和失败情况。INDEX 的最新备注及该复核优先于历史无依据的核查措辞。历史机制报告可以提供启发及查找入口；决定核心机制、任务适配或直接先例时，使用能追溯的原文/代码证据，必要时定向复核。未核实不等于不相关或没有先例。当前不要求重审200篇论文。