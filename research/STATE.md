# Current Research State

> 当前工作分支：`phase2/integrated-review`  
> 最近整理：2026-11-26  
> **本文件是当前状态的唯一权威入口。** 详细研究过程保留在 `research/LOG.md`；旧报告中的阶段性下一步不覆盖本文件。

## 1. 原始研究主题与任务约束

研究目标见 [RESEARCH_TOPIC.md](RESEARCH_TOPIC.md)：

面向真实同配属性图，研究同一种无监督节点级图对比学习机制作用于不同节点时，学习条件和实际学习作用如何形成、如何影响最终节点表示，并探索如何改进整体学习机制，以提升冻结表示后的节点分类效果。

任务硬约束：

- 无监督节点级 GCL 预训练，不使用真实节点标签、真实类别数或标签派生监督信息。
- 保留传统节点级负样本机制；可以研究其组织方式，但不以完全无负样本范式替代。
- 主要评价冻结预训练编码器后的线性节点分类；下游训练标签只用于训练线性分类器，不更新预训练编码器。
- 不以节点、边、邻域或潜在状态预测，以及遮蔽重建作为核心预训练方向。
- 图增强不是默认创新入口，但可以作为成熟的辅助技术。
- 不预设研究方向、模型框架、创新位置或节点差异必须被消除。

## 2. 当前阶段

**第一至第三阶段的知识建设与方向探索已完成；第四阶段已完成问题图谱建立与审核、Suitable 实验—文献交叉整合、POT/HCHSM/GRADE 节点训练信号比较，以及 E2Neg/AdNGCL/NegAmplify 节点参与机制比较。项目尚未选出核心学习思想，没有正式方法方案，也没有本项目实验。**

- 第一阶段：广泛建立候选一相关 GCL 文献基础，并形成完整学习过程的整体认识。已完成，见 [PHASE1_SYNTHESIS.md](PHASE1_SYNTHESIS.md)。
- 第二阶段：从已有 GCL 研究中发现和比较不同学习路径，整合方向二、方向三专题积累。已完成，见 [PHASE2_INTEGRATED_REVIEW.md](PHASE2_INTEGRATED_REVIEW.md) 和 [PHASE2_DIRECTION_DISCOVERY_2026-11-25.md](PHASE2_DIRECTION_DISCOVERY_2026-11-25.md)。
- 第三阶段：将属性—结构协同学习作为首个优先方向，完成 A/B 文献扩展、机制和任务协议核查、代表论文研究、内部综合、论文持续改进案例、联合候选压力测试及整体复盘。阶段性完成，见 [PHASE3_OVERALL_REVIEW_2026-11-26.md](PHASE3_OVERALL_REVIEW_2026-11-26.md)。
- 第四阶段第一轮：回到原始节点间学习效果主题，建立基于已有论文的研究问题图谱，并完成独立审核和修订。已完成，见 [修订版问题图谱](PHASE4_NODE_WISE_LEARNING_EFFECTIVENESS_PROBLEM_MAP_2026-11-26.md) 与 [独立审核报告](PHASE4_NODE_WISE_LEARNING_EFFECTIVENESS_AUDIT_2026-11-26.md)。
- 第四阶段问题级比较：已完成 Suitable 实验—文献交叉整合，以及 POT、HCHSM、GRADE 的原论文与作者代码静态核查。三篇论文的节点差异依据和机制作用位置不同；HCHSM 不保留传统 all-other-node InfoNCE 负样本池，POT 理论推导与代码均有待进一步核查的边界。详见 [实验—文献交叉整合](PHASE4_EXPERIMENT_LITERATURE_CROSS_INTEGRATION_2026-11-26.md) 和 [POT/HCHSM/GRADE 比较报告](PHASE4_NODE_TRAINING_SIGNAL_COMPARISON_POT_HCHSM_GRADE_2026-11-26.md)。
- 第四阶段第三轮：已完成 E2Neg、AdNGCL v2、NegAmplify 的节点参与机制比较和作者代码静态核查。E2Neg 同时缩小 anchor 与 key 集合，部分非中心节点只作消息来源；AdNGCL/NegAmplify 保留全部 anchor，主要改变 per-anchor negative key 曝光，且其预算调度是全图共享。E2Neg/NegAmplify 公开代码存在影响实现解释的风险；AdNGCL 未取得官方代码。详见 [节点参与机制比较报告](PHASE4_NODE_PARTICIPATION_MECHANISM_COMPARISON_E2NEG_ADNGCL_NEGAMPLIFY_2026-11-26.md)。

A/B 当前定位：A（不同来源/层次表示如何形成）和 B（节点正负关系如何组织）是已经积累的知识视角，不是后续研究的固定边界，也不是必须拼接的两个模块。属性—结构协同方向仍开放，但不再作为默认唯一主线。

## 3. 当前可靠的整体认识

- 节点不是相互独立的训练实例。一个节点可以同时作为 anchor、positive/negative 关系对象、message source、representation carrier 和 state/feedback source。
- 节点作为 anchor 的损失、作为其他 anchor 的关系对象、作为传播信息来源的作用可能不同；共享编码器和对比目标使这些作用相互耦合。
- 节点间学习信号、损失、梯度、表示质量和最终冻结分类质量不是同一个量。总体准确率提升不能自动证明某类节点的学习差异得到改善。
- 关系相似度、关系可靠性、正负角色、困难程度和实际梯度贡献不同；同一关系证据进入正向项、负向分母、屏蔽操作或软权重，会产生不同学习作用。
- 表示参与训练不等于进入最终读出。辅助分支或中间层即使最终被丢弃，也可能通过共享参数影响主表示；反过来，拼接额外表示带来的收益也不能自动归因于训练信号改善。
- 不同学习目标是否互补，需要分析其对共享编码器和最终读出的实际作用，不能只看损失项数量或模块名称。
- 节点间差异本身不自动是缺陷。研究应理解差异何时有价值、何时可能妨碍冻结表示分类，以及已有机制怎样影响这些过程。
- 研究方向是持续发展的研究问题，不是单篇论文或单个机制。已有先例约束具体创新主张，不自动关闭宽泛方向；具体方法实质重复时则应承认先例并调整。

## 4. 正式研究决策

以 [DECISIONS.md](DECISIONS.md) 为准：

- **D001：REJECTED。** 不再主动研究“图传播与对比学习的协同”作为核心方向，包括传播—对比冲突、传播预对齐和传播依赖校正等路线。普通 GNN 消息传播仍可作为编码器基础机制。
- **D002：ACTIVE。** 暂停 `phase2/direction-2` 和 `phase2/direction-3` 两个独立专题线程；不关闭节点关系学习、状态反馈、训练组织等宽泛研究空间。
- **D003：ACTIVE。** 研究方向应按持续发展的研究问题脉络理解；论文数量不是饱和度指标，必须比较多篇论文的实质贡献、不同解决路径和证据。
- **D004：COMPLETED。** 属性—结构协同学习作为第三阶段首个优先方向的阶段性探索已完成；不代表该宽泛方向被关闭。
- **D005：ACTIVE。** 后续研究重新锚定原始节点间学习效果主题；A/B 保留为知识视角，不要求交叉或组合。关系证据条件化表示对齐候选暂时搁置；“整组关系作为学习对象”的宽泛新颖性表述已放弃。

助手的优先级建议、历史报告中的“下一步”或阶段性候选，不自动成为用户正式决策。

## 5. 当前开放的研究观察入口

下一阶段不按 A/B 或旧方向编号划分固定研究方向。以下是恢复已有知识的入口，不是预先确定的候选或必须完成的模块：

1. **表示来源、层次与辅助信号：** ASP、FB-GCL、Str-GCL、LCN、ASPECT、MGRD 等。关注不同节点获得的表示学习条件，以及训练期辅助信号如何影响最终读出。
2. **节点关系角色与候选参与：** NCLA、HomoGCL、Node Similarity、FD4GCL、GRAPE、SIGNA、IFL-GCL、AdNGCL v2 等。关注 anchor、positive、negative 角色及候选集合如何改变实际训练作用。
3. **当前状态、反馈、训练组织与优化过程：** POT、HCHSM、IFL-GCL、ASPECT、CurGL、CaliGCL、UGCL、CGDS，以及第二阶段方向三综合记录。区分当前状态、外部参考和历史轨迹；不将 loss、相似度、熵或梯度代理直接等同于节点真实学习进展或最终分类质量。
4. **结构范围、群体关系与表示判别能力：** N2N、TriCL、LS-GCL、GL-GCL、H²CL、RELGCL 等。区分一般同配属性图直接证据与异构图/超图/异配图邻近参考；表示有效维度作为次级观察保留，不重启已结束的方向性几何正则化路线。

方向二、方向三的独立专题仍暂停；历史梯度重组、TKC 直接迁移、History Bank 等具体候选不自动恢复。D001 排除的方向不主动重启。

## 6. 当前尚未解决的问题

- 已形成并审核修订节点间学习效果研究问题图谱；主要问题群、跨问题分析维度和证据口径已重新区分，但各问题的具体机制联系仍需在后续比较中检验。
- 尚未选出一个研究依据充分、核心机制明确、值得进入完整方法设计的学习思想。
- Suitable 的 masked-attribute pair utility 诊断显示：特定辅助重构目标的一阶梯度效用不等于语义关系或冻结分类收益；该结果是冻结模型的事后诊断，不是节点学习进展测量。
- 现有不少论文只报告总体冻结分类收益，尚不能据此解释不同节点分别受到何种学习作用、哪些节点受益及原因。
- 若后续某项具体判断依赖未核实的论文机制、标签/类别数协议、节点级负样本池或冻结评价，再针对性补读原文/代码；证据缺口不等于创新空白。

## 7. 文献索引与历史资料状态

- 当前正式论文索引：**199 条 canonical records**。阅读状态：`method_verified` 39、`code_checked` 30、`abstract_read` 104、`unread` 26。核实状态与阅读状态独立，具体定义见 [literature/README.md](../literature/README.md)。C1-001（POT）、C1-002（HCHSM）、C1-090（GRADE）、C1-021（E2Neg）、C1-106（NegAmplify）已完成原文及作者代码静态核查，未运行复现；C1-198（AdNGCL v2）已完成原文方法核查，但未取得官方代码。C1-068（AUAR）已完成原文机制核查；C1-096（N2N）已完成原文及官方代码静态核查；C1-111（Architecture Matters）已完成官方代码静态核查。C1-142 已按最终 TMLR 2025 版本更新题名、作者、venue 和 OpenReview 链接；早期 arXiv 标题保留在 remarks。
- C1-163 与 C1-136 是同一篇 MTGCL 论文，已合并为 canonical ID C1-136；历史报告中的 C1-163 保留为 alias，映射见 [literature/ID_ALIASES.md](../literature/ID_ALIASES.md)。
- A/B 原始扩展共 47 个临时编号：DropMix、AdNGCL、H²CL、HGMS 转为 C1-197 至 C1-200；MGRD 映射已有 C1-121；其余 42 个临时编号尚未映射。该数量不等于去重后的独立论文数，也不代表应全部转入正式索引。
- A/B 文献拓展、单篇机制核查、内部综合、论文持续改进案例、联合思想发现、候选压力测试及第三阶段复盘均保留在 research/ 中。先查 [学习机制索引](LEARNING_MECHANISM_INDEX.md) 和相应综合报告，再按需打开原始证据报告；不要重复完整阅读。
- `research/LOG.md` 保存历史过程，不是当前状态或下一步的权威来源。无需每轮从头阅读全部日志。

## 8. 当前阶段状态与下一步

第四阶段已完成问题图谱建立/审核、Suitable 实验—文献交叉整合、POT/HCHSM/GRADE 节点训练信号比较，以及 E2Neg/AdNGCL v2/NegAmplify 节点参与机制比较。最新报告见 [POT/HCHSM/GRADE 比较](PHASE4_NODE_TRAINING_SIGNAL_COMPARISON_POT_HCHSM_GRADE_2026-11-26.md) 和 [E2Neg/AdNGCL/NegAmplify 节点参与比较](PHASE4_NODE_PARTICIPATION_MECHANISM_COMPARISON_E2NEG_ADNGCL_NEGAMPLIFY_2026-11-26.md)。

本轮最重要的认识是：E2Neg 同时缩小 anchor 和 negative-key 集合；AdNGCL v2 与 NegAmplify 保留所有节点作为 anchor，主要改变每个 anchor 的 active negative keys。AdNGCL 的 HANS 预算和 NegAmplify 的 CSS 比例都是全图共享调度，不是逐节点训练进展调度。未进入某个 anchor 的 negative set，不代表节点在整个训练中退出：它仍可能作为自己的 anchor/positive、其他 anchor 的 key 或 message source。E2Neg 中部分非中心节点只作重构子图的消息来源，也有节点完全不进入训练子图。

当前没有选出新方法。E2Neg 保留真实节点负样本但只在中心集合中计算损失，且官方代码的原地增强使两视图存在 alias 问题；AdNGCL 保留全部 anchor 和真实节点负样本 active 子集，但没有官方代码；NegAmplify 论文保留全节点 anchor 与真实节点负样本子集，但公开代码的损失项、难度池切片、采样比例步长、函数调用和 test selection 均存在风险。三者的作者总体分类结果不能证明某些节点因特定参与方式而独立受益。

**下一步建议先做跨轮次机制综合，而不是立即设计新方法：**

1. 将 POT/HCHSM/GRADE 的训练信号与学习条件比较，与 E2Neg/AdNGCL/NegAmplify 的 anchor/key/message-source 参与比较放在一起。
2. 区分节点输入条件、节点是否产生自身 anchor loss、作为其他 anchor key 的累计曝光、消息来源作用，以及最终冻结表示结果。
3. 判断现有论文是否已经提供足够不同的解决方式，哪些结论是作者实验直接支持、哪些仍是机制分析、哪些只是证据缺口。
4. 综合后再决定继续研究参与方式、转向表示路径/辅助信号或状态反馈，或重新开放其他学习思想。

这只是当前建议，不是用户正式方向决策。暂不设计方法、不运行实验、不恢复 Cora 变体搜索。研究方向仍由用户决定。

## 9. 新对话恢复顺序

1. `AGENTS.md`
2. 本文件 `research/STATE.md`
3. `research/RESEARCH_TOPIC.md` 与 `research/DECISIONS.md`
4. `research/PHASE1_SYNTHESIS.md`、`research/PHASE3_OVERALL_REVIEW_2026-11-26.md`、`research/PHASE4_NODE_WISE_LEARNING_EFFECTIVENESS_PROBLEM_MAP_2026-11-26.md`、`research/PHASE4_NODE_WISE_LEARNING_EFFECTIVENESS_AUDIT_2026-11-26.md`、`research/PHASE4_EXPERIMENT_LITERATURE_CROSS_INTEGRATION_2026-11-26.md`、`research/PHASE4_NODE_TRAINING_SIGNAL_COMPARISON_POT_HCHSM_GRADE_2026-11-26.md` 和 `research/PHASE4_NODE_PARTICIPATION_MECHANISM_COMPARISON_E2NEG_ADNGCL_NEGAMPLIFY_2026-11-26.md`
5. `research/LEARNING_MECHANISM_INDEX.md`、`research/PHASE2_INTEGRATED_REVIEW.md`
6. 仅按当前任务查阅对应的 A/B 综合报告、具体论文机制报告和论文索引。

不要把历史报告里的阶段性下一步当成当前任务；当前下一步只以本文件第 8 节为准。


## 10. 第四阶段第二轮：实验与文献交叉整合（2026-11-26）

- 已恢复当前研究分支 phase2/integrated-review，并读取 A/B 综合、GCL 论文持续改进案例、关系证据评估和第四阶段问题图谱。
- 已恢复 Suitable 的 codex/cora-relations-training 最新提交 f2619e349ed1d00b4f915194392b3f4c884a7914。纳入此前的关系构造、contextual positive、pairwise attraction、anchor allocation、上下文教师、Kernel DU，以及最新 masked-attribute pair utility 冻结诊断。
- 新建 [实验—文献交叉整合报告](PHASE4_EXPERIMENT_LITERATURE_CROSS_INTEGRATION_2026-11-26.md)，区分直接先例、部分覆盖、邻近参考和任务适配边界。
- 关键结论：N2N 是节点—邻域正目标的直接概念先例；Suitable context operator 与 Kernel DU 的线性核条件均值估计器属于同一机制家族；Architecture Matters 已有保留节点级负样本的 NO Pos GCL 先例；Node Similarity 已有正负关系角色分离先例。Suitable 的具体实验仍有价值，但不能据此宣称上述宽泛思想为首次提出。
- 最新 masked-attribute pair utility 是冻结 GCN 的一阶梯度诊断，不训练编码器、不测分类准确率；它选出的节点对同类纯度低于属性/表示余弦控制，说明辅助目标梯度效用不能自动等同语义关系或节点学习效果。
- 更新 literature/INDEX.csv：C1-068 升级为 method_verified；C1-096 与 C1-111 升级为 code_checked，并记录 N2N 官方代码的类别数依赖边界。
- 更新 LEARNING_MECHANISM_INDEX.md，增加 Suitable 实验与 A/B 文献交叉索引。
- Suitable 结果仍为 test-guided exploratory evidence；本轮未修改 Suitable、未运行新实验、未设计方法、未修改 main 或正式研究决策。
- 当前没有选定论文方法或关闭宽泛研究方向。后续问题入口由用户决定，详见第 8 节。


## 11. 第四阶段：POT、HCHSM 与 GRADE 节点训练信号比较（2026-11-26）

- 已恢复当前分支最新状态、原始研究主题、正式决策、第四阶段问题图谱/审核报告、第一阶段相关记录及 Suitable 交叉整合结果。
- 深入核对 POT（NeurIPS 2023）、HCHSM（IEEE TNNLS 2024）、GRADE（NeurIPS 2022）原论文及作者公开代码，均为静态代码核查，未运行复现。
- 新建 [POT/HCHSM/GRADE 比较报告](PHASE4_NODE_TRAINING_SIGNAL_COMPARISON_POT_HCHSM_GRADE_2026-11-26.md)，分别还原基础框架、节点差异依据、核心改动、训练目标、作者实验、任务适配和代码边界。
- **POT：** 直接观察节点级 InfoNCE loss 异质性；Node Compactness 是跨允许拓扑增强的最坏情形正相似度减平均负相似度 margin 代理，不是 loss 或分类准确率。POT 在保留标准 InfoNCE 和其他节点负样本的基础上，对所有节点增加 compactness BCE 正则。冻结 embedding 后 LogReg，预训练不使用标签/类别数。独立核对 Appendix A.2 发现 Eq.19→20 将依赖中间节点 j1 的第一层激活松弛系数替换为目标节点 i 的系数，存在索引依赖丢失；本轮确认代数疑点，但未重新复现历史四节点数值反例。官方代码逐节点权重传播与论文 Theorem 2 的目标节点系数表达式不显然一致；mini-batch 还裁剪批外邻居，理论保证需保留疑问。
- **HCHSM：** 使用原图/属性与 PPR+Laplacian 平滑视图、两个参数独立 GCN；row-wise shuffle 属性构造 corrupted negative。所有节点参与 node-to-graph MI，hard proxy 为 s_neg-s_pos；选中节点额外参与 node-to-subgraph 和 node-to-node MI。它改变的是额外任务参与分配，不是标准 InfoNCE 负样本权重或 anchor 采样。负例不是其他真实节点的传统 all-node negative pool，因此不满足本项目负样本硬约束。预训练不使用标签/类别数，冻结 embedding 后 LogReg；公开代码按训练 loss 保存 checkpoint，和论文描述的 validation-loss plateau 不一致；Amazon split 也与论文描述有差异。
- **GRADE：** 从 degree bias 及 GCL 已有的群体表现差异出发，tail 节点做邻域插值扩展，head 节点做相似邻居净化；保留所有节点的标准双视图 InfoNCE 和其他节点负样本。无标签/类别数预训练，冻结 embedding 后 Logistic Regression。作者按度数组报告下游 group mean/bias，不是单节点训练轨迹。官方代码 head purification 的 similarity distribution 未按原图邻居集合 mask，可能从全图相似节点采样，与论文公式不一致；代码测试集取 degree<50 前1000节点而非论文随机抽样，影响公平性指标复现。
- 三篇论文的研究对象和作用位置不同：POT=训练目标正则；HCHSM=节点额外任务分配；GRADE=结构输入/视图增强。不得统一称为困难节点检测。
- 更新 literature/INDEX.csv：C1-001、C1-002、C1-090 补入作者代码链接和本轮共享报告路径，阅读/核实状态从 method_verified 升级为 code_checked；remarks 记录静态核查边界，未运行复现。
- 更新 LEARNING_MECHANISM_INDEX.md，增加三篇论文机制对照和任务边界。
- 未修改 AGENTS.md、RESEARCH_TOPIC.md、DECISIONS.md；未修改 main 和原始专题分支；无新方法、无实验、无正式方向决策。


## 12. 第四阶段第三轮：E2Neg、AdNGCL v2 与 NegAmplify 节点参与方式比较（2026-11-26）

- 已恢复第四阶段问题图谱/审核、POT/HCHSM/GRADE 比较、AdNGCL v2 深读和第一阶段 E2Neg/NegAmplify 代码记录；避免重复既有检查，重点重建 anchor/key/message-source 的完整数据流。
- 新建 [E2Neg、AdNGCL v2、NegAmplify 节点参与机制比较报告](PHASE4_NODE_PARTICIPATION_MECHANISM_COMPARISON_E2NEG_ADNGCL_NEGAMPLIFY_2026-11-26.md)。
- **E2Neg：** 谱中心节点同时作为 anchor 与 negative key；重构子图中被分配给中心的非中心邻居只作为消息来源；未进入任何中心子图的节点不参与预训练计算。训练后在原图为所有节点提取 embedding。默认 cluster=50 是谱簇超参数，不是标签类别数。官方代码 `augment` 原地修改并返回同一 tensor，`train.py` 随后分别编码 `sub_x` 与 `sub_aug_x`，静态数据流显示两个视图 alias，和论文中心交换增强不一致；未运行。论文/代码下游划分分别为10/90与10/10/80。
- **AdNGCL v2：** 所有节点均为 anchor 并有 positive pair；每 anchor 固定候选池及 active subset。候选身份/难度分组是 per-anchor，HANS 类别利用率和预算调度是全图共享；不是逐节点训练进展调度。未 active 的负样本 key 仍可作为其他 anchor 的 key、自己的 anchor/positive 和全图 message source。无官方代码，仍为 method_verified。
- **NegAmplify：** 所有节点均为 anchor；每 anchor 根据正对相似度将候选 key 分为 easy/middle/hard，CSS 用全局 loss trend 调整共享采样比例。公开代码与论文有重要差异：论文包含 intra/inter-view negatives，代码仅构造 cross-view masks；middle mask 切片不等于25%–75%区间；代码比例每次合计增加4个百分点而论文 kappa 每次增加1个百分点；InfoNCE.compute 定义5参数但调用6参数；脚本跨 epoch 用 test Micro-F1 选择并报告最高值。静态检查，未运行。
- 三篇的真实参与差异：E2Neg 同时改变 anchor 和 key；AdNGCL/NegAmplify 保留全部 anchor，主要改变 key 曝光；三者均没有辅助节点目标。E2Neg 通过重构子图限制 message source，另外两篇保留全图 message passing。
- 更新 literature/INDEX.csv：C1-021（E2Neg）与 C1-106（NegAmplify）更新共享比较报告路径和详细代码核查备注；C1-021 的 verification_status 更新为 code_checked。C1-198（AdNGCL v2）保留 method_verified，备注增加其全局共享调度和参与角色边界；未将未找到官方代码标为 code_checked。
- 更新 LEARNING_MECHANISM_INDEX.md，新增 AA 节和快速导航。
- 更新 STATE.md，记录本轮完成与下一步建议。
- 未修改 AGENTS.md、RESEARCH_TOPIC.md、DECISIONS.md；未修改 main 或两个原始专题分支；没有设计方法、运行实验或作出正式方向决策。


## 12. 第四阶段第三轮：节点参与方式比较（2026-11-26）

详见 [E2Neg、AdNGCL v2、NegAmplify 节点参与机制比较报告](PHASE4_NODE_PARTICIPATION_MECHANISM_COMPARISON_E2NEG_ADNGCL_NEGAMPLIFY_2026-11-26.md)。

- **E2Neg（C1-021）：** 谱中心节点同时作为 anchor 和 negative key；重构子图中的部分非中心邻居只作消息来源，未进入任何中心子图的节点不参与预训练。默认 cluster=50 是谱簇数超参数，不是标签类别数。论文保留真实节点负样本，但只在中心集合内形成负样本池。公开代码有两项影响中心/视图身份的实现疑点：`augment` 原地修改并返回同一 tensor，导致两个视图 alias；`svds` 未显式选择最小奇异值/低频谱分量，默认 LM 后反转，可能与论文的低频谱选择方向相反。均为静态检查，未运行。
- **AdNGCL v2（C1-198）：** 所有节点均为 anchor；每 anchor 固定候选池和 active negative subset。候选身份/难度分组是 per-anchor，HANS 利用率日程是全图共享，不是逐节点自适应。未 active 的 key 仍可能作为其他 anchor 的 key、自己的 anchor/positive 和全图 message source。无官方代码，保持 method_verified。
- **NegAmplify（C1-106）：** 所有节点均为 anchor；每 anchor 按相似度分为 E/M/H 池，CSS 用全局 loss trend 调整共享采样比例。公开代码与论文存在 intra-view loss 缺失、middle mask 区间错误、采样比例增量不匹配、InfoNCE 调用签名不匹配和 test-guided epoch 选择风险；仅静态核查，未运行。
- 角色判断：E2Neg 同时改变 anchor 和 key；AdNGCL/NegAmplify 保留全部 anchor，主要改变 key 曝光；三者均无额外辅助节点任务。Message-source 参与不等于该节点自己的输出 embedding 直接进入损失。
- 索引：C1-021 与 C1-106 的 notes_path 更新为本轮比较报告，C1-021 verification_status 更新为 code_checked；C1-198 仍为 method_verified。正式论文记录数及阅读状态计数不变。
- 下一步：先综合本轮节点参与机制与 POT/HCHSM/GRADE 训练信号/学习条件比较，区分输入条件、anchor loss、key exposure、message-source 作用、表示变化和冻结分类证据。综合后再决定继续参与机制还是转向其他研究入口；不自动设计方法。
