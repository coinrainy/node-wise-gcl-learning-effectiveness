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

**第一至第三阶段的知识建设与方向探索已完成；第四阶段第一轮已建立并经独立审核修订节点间学习效果研究问题图谱。项目尚未选出核心学习思想，没有正式方法方案，也没有本项目实验。**

- 第一阶段：广泛建立候选一相关 GCL 文献基础，并形成完整学习过程的整体认识。已完成，见 [PHASE1_SYNTHESIS.md](PHASE1_SYNTHESIS.md)。
- 第二阶段：从已有 GCL 研究中发现和比较不同学习路径，整合方向二、方向三专题积累。已完成，见 [PHASE2_INTEGRATED_REVIEW.md](PHASE2_INTEGRATED_REVIEW.md) 和 [PHASE2_DIRECTION_DISCOVERY_2026-11-25.md](PHASE2_DIRECTION_DISCOVERY_2026-11-25.md)。
- 第三阶段：将属性—结构协同学习作为首个优先方向，完成 A/B 文献扩展、机制和任务协议核查、代表论文研究、内部综合、论文持续改进案例、联合候选压力测试及整体复盘。阶段性完成，见 [PHASE3_OVERALL_REVIEW_2026-11-26.md](PHASE3_OVERALL_REVIEW_2026-11-26.md)。
- 第四阶段第一轮：回到原始节点间学习效果主题，建立基于已有论文的研究问题图谱，并完成独立审核和修订。已完成，见 [修订版问题图谱](PHASE4_NODE_WISE_LEARNING_EFFECTIVENESS_PROBLEM_MAP_2026-11-26.md) 与 [独立审核报告](PHASE4_NODE_WISE_LEARNING_EFFECTIVENESS_AUDIT_2026-11-26.md)。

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

- 当前正式论文索引：**199 条 canonical records**。阅读状态：`method_verified` 42、`code_checked` 27、`abstract_read` 104、`unread` 26。核实状态与阅读状态独立，具体定义见 [literature/README.md](../literature/README.md)。C1-068（AUAR）已完成原文机制核查；C1-096（N2N）已完成原文及官方代码静态核查；C1-111（Architecture Matters）已完成官方代码静态核查。C1-142 已按最终 TMLR 2025 版本更新题名、作者、venue 和 OpenReview 链接；早期 arXiv 标题保留在 remarks。
- C1-163 与 C1-136 是同一篇 MTGCL 论文，已合并为 canonical ID C1-136；历史报告中的 C1-163 保留为 alias，映射见 [literature/ID_ALIASES.md](../literature/ID_ALIASES.md)。
- A/B 原始扩展共 47 个临时编号：DropMix、AdNGCL、H²CL、HGMS 转为 C1-197 至 C1-200；MGRD 映射已有 C1-121；其余 42 个临时编号尚未映射。该数量不等于去重后的独立论文数，也不代表应全部转入正式索引。
- A/B 文献拓展、单篇机制核查、内部综合、论文持续改进案例、联合思想发现、候选压力测试及第三阶段复盘均保留在 research/ 中。先查 [学习机制索引](LEARNING_MECHANISM_INDEX.md) 和相应综合报告，再按需打开原始证据报告；不要重复完整阅读。
- `research/LOG.md` 保存历史过程，不是当前状态或下一步的权威来源。无需每轮从头阅读全部日志。

## 8. 当前阶段状态与下一步

第四阶段第一轮的问题图谱审核，以及第二轮 Suitable 实验与 A/B 文献交叉整合均已完成。最新交叉整合报告为 [PHASE4_EXPERIMENT_LITERATURE_CROSS_INTEGRATION_2026-11-26.md](PHASE4_EXPERIMENT_LITERATURE_CROSS_INTEGRATION_2026-11-26.md)。

本轮没有选出新的方法，也没有将 Contextual Positive、Kernel DU 或其他 Suitable 机制确定为论文主线。A/B 仍是文献知识视角，不要求组合；Suitable 的实验结果是探索性证据，不取代当前节点间学习效果主题。

后续由用户决定是否聚焦以下问题之一，不能自动开始方法设计或恢复 Cora 变体搜索：

1. 节点—上下文/邻域表示如何参与正样本目标，以及现有直接先例和具体差异；
2. 节点作为 anchor、positive key、negative key、关系端点和消息来源的总参与影响；
3. 节点级训练代理（loss、梯度、重构 utility、关系相似度）与冻结分类收益之间的证据关系；
4. 当前状态、EMA 关系更新与同一节点历史训练轨迹之间的区别。

选择问题后，先比较其已有 GCL 研究和 Suitable 实验依据；不因存在相似先例就关闭宽泛方向，也不因实现形式不同就自动认定创新。

## 9. 新对话恢复顺序

1. `AGENTS.md`
2. 本文件 `research/STATE.md`
3. `research/RESEARCH_TOPIC.md` 与 `research/DECISIONS.md`
4. `research/PHASE1_SYNTHESIS.md`、`research/PHASE3_OVERALL_REVIEW_2026-11-26.md`、`research/PHASE4_NODE_WISE_LEARNING_EFFECTIVENESS_PROBLEM_MAP_2026-11-26.md`、`research/PHASE4_NODE_WISE_LEARNING_EFFECTIVENESS_AUDIT_2026-11-26.md` 和 `research/PHASE4_EXPERIMENT_LITERATURE_CROSS_INTEGRATION_2026-11-26.md`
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
