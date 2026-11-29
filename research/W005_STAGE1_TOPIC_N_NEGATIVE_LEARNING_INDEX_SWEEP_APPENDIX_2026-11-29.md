# W005阶段1 R7-2补充：B/E/F全量索引中的其他负向机制相关资产筛查

日期：2026-11-29  
分支：phase2/w005-open-gcl  
状态：**R7-2第一轮索引级筛查记录，后由R7-4对其中大部分进行文档级复核；本文件保留为历史筛查快照。**

## 1. 本文件的作用

在N专题第一版比较后，对B、E、F三个去重资产索引进行负向机制关键词复查，发现另有42篇论文/研究资产的索引描述涉及负样本、负向比较、corruption、群体/子图负对象或相关机制。

这42篇不与主报告的43篇N主入口、33篇直接交叉论文、19篇第二圈边界/邻近方法重复。它们被单独列在这里，防止“没有进入N专题核心表”被误解为“没有负向学习机制”。

本文件形成时只使用去重索引的论文简介和证据状态；**不把索引简介当成完整方法核验**。后续R7-4已对42篇中的条目开展文档级复核，并调整其中直接交叉、扩展边界和资料受限项的归属。最新口径以[R7-4补充报告](W005_STAGE1_TOPIC_N_NEGATIVE_LEARNING_R7_4_DOCUMENT_LEVEL_FOLLOWUP_2026-11-29.md)为准。

## 2. 剩余索引命中项

| ID | 论文资产 | 索引层面观察到的负向机制 | 本轮处理 |
|---|---|---|---|
| P006 | [ArieL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/ArieL.md) | 在常规双视图外加入对抗视图，同一节点跨视图正、其他真实节点仍作负。 | 负池基本沿用原目标，主要贡献在对抗视图；不提升为负样本方法。 |
| P028 | [GraphACL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GraphACL_NeurIPS2023.md) | 邻居表示预测与节点均匀性目标共同训练，负向参照来自其他节点表示。 | 预测任务是主要目标，且不等同标准节点实例对比；保留为邻近任务边界。 |
| P074 | [CDLG](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CDLG.md) | 节点表示拆成通道，除节点身份对比外还有跨通道独立性判别。 | 通道间负项不是其他真实节点负样本；需区分维度/通道负对象。 |
| P084 | [DGCL_graph](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/DGCL_graph.md) | 图级表示因素解耦，负对象是其他图实例。 | 图级任务，不计节点级负样本；保留为对象单位边界。 |
| P085 | [DGD](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/DGD.md) | 以部分腐化样本组作为负组进行group discrimination。 | 负对象是腐化样本组；完整公式和作者代码未取得。 |
| P091 | [GCL-CCSE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/GCL_CCSE.md) | 社区发现与子图辅助模型共同组织节点/社区/子图对象。 | 官方摘要未明确哪些对象是正、哪些是负，也未确认传统节点负池；证据不足。 |
| P092 | [GGD](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/GGD.md) | 原始图样本组与特征置换腐化组做二元判别。 | 负对象是腐化样本，不是其他真实节点实例；保留为group discrimination边界。 |
| P093 | [GLPACO](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/GLPACO.md) | 多通道子图扰动、局部细粒度与全局模式、多目标校准。 | 摘要未提供负池/分母；不推断其负样本身份。 |
| P094 | [GSC](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/GSC.md) | 围绕中心节点采样可重叠子图，比较原始与生成子图。 | 负对象是子图表示，不是传统全图真实节点实例负。 |
| P095 | [GraphAD-CMCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/GraphAD_CMCL.md) | 节点—社区、节点—全图摘要等多粒度任务，并以合成异常作为负向对象。 | 图异常检测任务，负对象为合成异常/群体摘要；非普通节点实例负池。 |
| P097 | [HCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/HCL.md) | 层次池化后进行节点—图摘要判别，负对象来自属性腐化图。 | corruption负对象，不是其他真实节点实例负。 |
| P100 | [IGCL-CS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/IGCL_CS.md) | 固定分区形成社区表示，成员一致性与社区间关系承担主要训练。 | 没有传统其他真实节点实例负样本池；群体比较替代节点级负向竞争。 |
| P101 | [InfoMotif](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/InfoMotif.md) | motif成员形成结构摘要，并通过真实/属性腐化结构判别。 | 半监督节点分类且使用类别数；腐化结构对象，不是无监督节点实例负样本。 |
| P102 | [Injective MultiScale GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/Injective_MultiScale_GCL.md) | injective节点增强形成子图、节点和图多个粒度观察。 | 完整负样本池和对象单位未取得；仅保留为待核边界资产。 |
| P104 | [M3SGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/M3SGCL.md) | 多尺度子图观察与Siamese多路径对比。 | 摘要/章节片段不足以确认负对象单位；不推断为真实节点负样本。 |
| P106 | [MEDC](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MEDC.md) | Siamese节点对比加入深度聚类，以群体结构指导正负样本选择。 | 完整公式和代码未取得；聚类引导的节点正负关系需后续核查。 |
| P108 | [MLGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MLGCL.md) | 原图与特征kNN图进行节点实例对比，另加图级摘要和腐化图目标。 | 真实节点负样本与图级corruption对象并存；主贡献是多层次/多视图。 |
| P110 | [MTGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MTGCL.md) | 树状局部结构视图与跨视图节点实例对比共同训练。 | 保留真实节点负样本，但负样本选择不是主要贡献。 |
| P115 | [PASCAL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/PASCAL.md) | motif成员聚合为结构上下文，再以GRACE式节点实例对比。 | 保留其他真实节点负样本；motif只改变表示计算，不是新的负样本机制。 |
| P119 | [SAMCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/SAMCL.md) | 多视图子图对齐，结合节点—子图判别和特征重建。 | 异常检测任务，子图负对象/重建目标不同于传统节点实例负。 |
| P124 | [SUBG-CON](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/SUBG_CON.md) | 中心节点与局部子图摘要比较，其他中心对应子图摘要作为负。 | 负对象是子图摘要，不是传统全图真实节点实例负。 |
| P126 | [StructComp](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/StructComp.md) | 社区压缩图替代训练时节点级传播，并将训练对象改为社区级。 | 训练阶段不保留传统真实节点实例负池；群体对象替代节点对象。 |
| P130 | [Architecture Matters](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/Architecture_Matters.md) | 分析消息传递、正样本对齐和负样本均匀性对GCL表示的共同影响。 | 机制分析/消融资产，不是新的负样本方法。 |
| P133 | [CGWD-KBS2026](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/CGWD_KBS2026.md) | 节点表示与伪簇中心进行节点/群体级比较。 | 聚类任务，K按真实类别数预设，且没有传统节点实例负池。 |
| P142 | [DGSI](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/DGSI.md) | 节点—全局、节点—邻域和结构互信息目标，含边预测/重建。 | 负对象/结构任务不同于传统节点实例负；完整作者训练代码未取得。 |
| P017 | [DNGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/DNGCL.md) | 节点差异约束与节点—图摘要互信息联合学习。 | 负对象含腐化表示，完整公式/代码缺口；B为主入口。 |
| P144 | [DiGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/DiGCL.md) | 改变有向图Laplacian扰动强度形成多视图，做节点身份跨视图对比。 | 真实节点负池存在但主要贡献是有向图视图构造；论文与默认代码负池有差异。 |
| P150 | [GRASS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GRASS.md) | 用节点属性包含/不包含关系形成自对比目标。 | 不依赖传统节点—节点实例负样本；作为替代学习方式边界。 |
| P159 | [HDMI](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/HDMI.md) | 多重图中联合节点—全局、节点—属性和节点—联合对象互信息。 | 负对象主要来自corruption，不是其他真实节点身份负。 |
| P160 | [HeGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/HeGCL.md) | 异构图outline-node/meta-path-node关系学习，负样本为其他真实节点错配。 | 异构图邻近方法，graph-level为下游读出；完整正式正文未取得。 |
| P163 | [IFM](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/IFM.md) | 辅助编码器的相对难度改变主编码器真实负样本权重。 | 跨领域视觉SSL参考，不是GCL论文。 |
| P166 | [M3P-GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/M3P_GCL.md) | priority/supporting节点表示和macro-micro消息传递，保留真实节点负样本。 | 真实标签edge homophily用于选择view role；无标签预训练边界不满足。 |
| P168 | [MDGCL-Multiple-Diffusion](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MDGCL_MULTIPLE_DIFFUSION.md) | 多种图扩散构造多视图，标准节点身份跨视图InfoNCE。 | 真实节点负样本存在，但负池机制未被专门改变；与B/MDGCL不是同一论文。 |
| P172 | [MHVGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MHVGCL.md) | 多跳邻域视图形成同身份节点比较。 | 摘要级证据，精确负池和标签协议未取得。 |
| P173 | [ML2-GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/ML2_GCL.md) | 局部线性嵌入闭式权重组织正关系，其他真实节点参与负向比较。 | 负样本机制不是主要贡献；实现有负对角线/零权重补集问题。 |
| P175 | [MSCH-ASOC2026](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MSCH_ASOC2026.md) | graph-to-node与node-to-node任务结合伪簇困难样本挖掘和阶段训练。 | 图聚类任务；完整负池、K选择和冻结读出未取得。 |
| P181 | [PARETOGNN](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/PARETOGNN.md) | 五项自监督任务中只有MI-NSG保留真实节点实例负，其余含重建/预测/corruption。 | 多任务训练方法；负样本只属于其中一个任务，不应把全方法归为节点负样本方法。 |
| P183 | [RCLG-IJCAI2026](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/RCLG_IJCAI2026.md) | 局部—全局融合和cluster prototype attention，并保留节点InfoNCE真实节点负。 | 图聚类任务，K使用真实类别数，代码含邻接BCE。 |
| P188 | [SCGAT-2026](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/SCGAT_2026.md) | 节点跨视图InfoNCE与节点—社区中心CE、hub正则联合。 | 社区检测任务；真实节点负池、K和冻结线性读出未取得。 |
| P191 | [SSD](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/SSD.md) | 结构/特征teacher-student关系，公开代码在节点邻接关系和其他真实节点间构造对比。 | 正式全文/消融未取得，代码是否对应最终论文版本未确认。 |
| P197 | [Topology-Preserving Hypergraph GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/Topology_Preserving_Hypergraph_GCL.md) | 图/超图结构观察形成节点跨视图对比并加结构敏感项。 | 主文方法、精确负池和作者实现未取得；只作超图负对象边界。 |
| P201 | [WCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/WCL.md) | 辅助编码器相对距离改变主编码器真实负样本权重。 | 跨领域视觉/表格对比学习参考，不是GCL论文。 |

## 3. 本轮筛查后的范围说明

- N专题主比较仍以43篇N主入口论文为核心。
- 33篇直接交叉论文处理了其他专题中明确改变节点正负角色、负对象或负向目标的机制。
- 19篇第二圈方法处理了目标形式、层次、corruption、子图/群体负对象等重要边界。
- 本文件的42篇是剩余索引层面命中项：有的只是保留普通真实节点负池，有的负对象是腐化图/子图/群体，有的任务边界不符合普通节点级GCL，还有一些只取得摘要或方法片段。
- 其余65篇在现有索引简介中没有触发本轮关键词规则；不能据此认定它们的完整论文不存在负向比较。若总体研究后续发现相关机制，再定向补入。

**本文件只记录R7-2当时的索引级筛查，不是R7-4之后的最新分类。** R7-4将其中31篇提升为扩展边界、1篇提升为直接交叉、8篇保留待核、2篇标记为非方法/替代目标；详见补充报告。
