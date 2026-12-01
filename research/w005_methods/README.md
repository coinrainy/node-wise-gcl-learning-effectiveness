# W005-B 单篇方法资产目录

统一规范：[W005_METHOD_ASSET_GUIDE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/W005_METHOD_ASSET_GUIDE.md)。以下为B前九组、困难负专项H1/H2、假负专项F1/F2/F3及R15/R16补充成果（含明确部分已核、邻近和基准证据）；每篇一份主文档，后续修订原文件，关联报告保留。

**当前接续状态：** B的16轮关联研究及S3.1–S3.4均已完成，分支内部质量/术语终审已完成；本目录不再有默认“下一篇”或当前待执行研究任务。下方各轮记录中的“下一步/下一项”是当时的历史交接，当前状态以[STATE](../STATE.md)顶部和[最终质量审查](../W005_B_FINAL_QUALITY_AUDIT_2026-11-29.md)为准。

**GCL术语说明：** 通用描述优先使用“计算自身损失的节点”“候选比较对象”“实际负样本集合”“消息来源节点”等具体表述。anchor、key、query等仅在论文或作者实现确实采用这些术语时作为特定方法的原始术语，不作为所有GCL方法通用的分析框架。

**资产计数：** 64份本地单篇方法/项目主文档＋10项跨分支共享方法资产＝74个主文档入口；另有3份有效摘要/线索级本地研究记录（AGCL、ECLA、PUGCL），合计77项唯一研究资产。DAENS线索文件已迁为完整单篇方法文档的导航指针，不另计。表格只列64份本地主文档和10项共享主文档；3份线索在文末单独列出。

| 方法 | 证据状态与关联组 |
|---|---|
| [ProGCL](ProGCL.md) | B1/B3；核心机制/主非分块代码已核，部分实现待补 |
| [Node Similarity](Node_Similarity.md) | B1/F1；早期预印本与作者官方38bc4549主实现/读出已核，正式ACM全文、版本差异及严格测试隔离待核 |
| [AUGCL](AUGCL.md) | B1/F3；原文节点级机制及结果已核；官方仓库仅图级GraphCL路径，节点GCA代码缺失 |
| [GRAPE](GRAPE.md) | B1/H2；WWW2024作者全文/表1/2及核心代码已核，论文/代码机制差异明确，未运行 |
| [NML-GCL](NML_GCL.md) | B1；IJCAI2025原文/算法/实验及官方32b6013代码已静态核；代码的pairwise度量参数化、E更新输入梯度和单预训练seed与论文描述/10次运行需区分，未运行 |
| [PNS](PNS.md) | B2；正式身份、公开稿核心框架/消融已核；合法DPP核、官方代码及推理评价细节待核 |
| [NegAmplify](NegAmplify.md) | B2/F3；v1原文、固定主代码已核；补记作者反对过度清除假负的反向立场 |
| [AdNGCL v2](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/7943c98e6b2883c64dff2f4187be8ca58832d9aa/research/PHASE3_B_ADNGCL_V2_MECHANISM_REVIEW_2026-11-26.md) | B2；复用整合分支既有完整主文档，R2复核v2正文；官方代码/S1待核 |
| [M-Mix](M_Mix.md) | B3；原文与固定公开节点实现已核，混合位置/负分区/读出差异、数据加载依赖待补 |
| [ID-MixGCL](ID_MixGCL.md) | B3；v2正文/算法与作者实验已核，源码与严格冻结评价待核 |
| [HNGCL](HNGCL.md) | B3；正式题录/摘要及固定公开代码已核，正式全文/作者独立消融未得；配置及测试选择边界 |
| [DropMix](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/7943c98e6b2883c64dff2f4187be8ca58832d9aa/research/PHASE3_B_DROPMIX_MECHANISM_REVIEW_2026-11-26.md) | B3；共享既有原文/实现完整主文档，实际MVGRL节点—图摘要BCE为邻近任务，不作传统节点实例对比中其他真实节点负样本的合规证据 |
| [FD4GCL](FD4GCL.md) | B4；历史英文原文核查+同作者中文正文；阈值矛盾，完整分母、读出及代码待核 |
| [IFL-GCL](IFL_GCL.md) | B4；原文及固定4ebb358c代码，完整分母、加权归一、方向缓存与评价差异 |
| [DGCL-PU](DGCL_PU.md) | B4；正式PDF核心目标、算法及消融已核，标签/类数、权重实现与严格评价待核 |
| [GDCL](GDCL.md) | B4；正式全文及公开train.py，真实标签checkpoint、类数/test选择不符合项目协议 |
| [AdaS](AdaS.md) | B5；作者原文采样/极化/去偏及消融，先验/源码待核 |
| [SGCL](SGCL.md) | B5；原文及固定338e3646代码，项目历史pilot；相似目标/实现差异 |
| [NeRS](NeRS.md) | B5；作者全文signed目标/双关系任务，融合更新/严格线性待核 |
| [UGCL](UGCL.md) | B5；正式主文及消融，附录/源码/K/读出待核 |
| [CaliGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/536857ffd0f152ad8ef8990d2000e8c54d177c30/research/w005_methods/CaliGCL.md) | B5/F；复用F主文档，原文核心已核，公式/实现边界，B比较见R5 |
| [E2Neg](E2Neg.md) | B6；复用历史、原文与059c5baa主代码；训练图/中心身份、谱和增强alias边界 |
| [GraphTP](GraphTP.md) | B6；v1完整核心机制/作者实验，正式全文与源码/读出待核 |
| [GRAIL](GRAIL.md) | B6；论文明确伪簇等量困难负样本与balanced loss；固定作者主分支sel_pos/sel_neg为空、bal_loss未定义，核心实现不可复原；冻结LogReg评价代码已核 |
| [B2-Sampling](B2_Sampling.md) | B6/H2；部分已核：正式摘要、作者主页/报告文字；新定位作者PDF但超时，全文/实现未得 |
| [ImGCL](ImGCL.md) | B6；正式原文核心机制/实验，真实类别数及不均衡协议限制 |
| [DPCAC](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/a88479277577710f6cd88dcbeee70b484ee4df63/research/w005_methods/DPCAC.md) | B6/E；共享E主文档，双同组降权与节点—社区目标、任务边界 |
| [DCMSL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/536857ffd0f152ad8ef8990d2000e8c54d177c30/research/w005_methods/DCMSL.md) | B6/E/F；F为主入口、E为补充证据，B通过共享链接调用；W005去重索引已明确唯一主入口，源分支文档保留互补证据 |
| [RELGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/536857ffd0f152ad8ef8990d2000e8c54d177c30/research/w005_methods/RELGCL.md) | B6/F；共享F主文档，距离集合相对比较，源框架标准节点实例对比任务边界 |
| [HiTCo-GCL](HiTCo_GCL.md) | B7；正式预览/固定ZIP关键代码已核，论文全文/消融、入口与目标边界 |
| [WLGCL](WLGCL.md) | B7；可读稿及固定7cd958dc实现，最终稿/实际依赖与真实类数输入边界 |
| [GALE](GALE.md) | B7；正式身份/原文及固定b2fd32bf节点实现；原图关系目标非普通身份分母 |
| [Hafidi GraphCL](GraphCL_Hafidi.md) | B7；Signal Processing 2022作者稿，真实负采样与实证；源码、Eq2/3聚合待核 |
| [CGDS](CGDS.md) | B8；部分已核：预处理关系排序与课程扩参与，全文目标/日程待核 |
| [MDGCL](MDGCL.md) | B8；匿名审稿稿，Eq9/10条件化简、两模型反馈，发表/实现待核 |
| [AGE](AGE.md) | B8；邻近图表示；正式原文+固定f5ee4195实现，在线全局pair排序及BCE边界，非普通身份GCL |
| [FNC](FNC.md) | B8；跨领域视觉SSL；正式原文及adf5da5d目标，公开attraction+multi-crop与论文消融区别 |
| [IFND](IFND.md) | B8；跨领域视觉SSL；正式原文及Table6，伪标签渐进接受/真实K限制，源码404 |
| [SUGRL](SUGRL.md) | B9；正式原文及固定367271f7小图实现，多重真实负要求/上界detach、归一及读出差异 |
| [GCL-GT](GCL_GT.md) | B9；部分已核：2026在线全文多参照/真实负意图；关键公式、表值、严格读出/实现待核 |
| [NCLA](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/86fe9f02e2f6abb711590971749a86245d2d8cec/research/w005_methods/NCLA.md) | B9/E；共享E原文/代码资产，邻居正指数质量与多头真实负/concat |
| [GraphECL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/e2481074cd0e57e8a8f146887b70c31937c5b2ae/research/w005_methods/GraphECL.md) | B9/F；共享F完整机制/主代码，实际不同参照的负分区、MLP读出 |
| [SimGRL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/e2481074cd0e57e8a8f146887b70c31937c5b2ae/research/w005_methods/SimGRL.md) | B9/F；共享F完整原文，triplet实际有限要求、代码待核 |
| [C2F](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/e2481074cd0e57e8a8f146887b70c31937c5b2ae/research/w005_methods/C2F.md) | B9/F；共享F作者稿，粗细共同候选矩阵/关系要求及Eq12实现缺口 |
| [PHASES](PHASES.md) | B10-H1；TKDE2023题录及作者预印本核心框架/实验；Eq17–18代数核查，正式全文/源码待核 |
| [PyGCL困难负统一基准](PyGCL_Negative_Benchmark.md) | B10-H1；NeurIPS D&B2021正文/补充、固定早期/当前代码；基准证据而非新算法，具体论文实验路径未确认 |
| [SIGNA](SIGNA.md) | B10-H1；历史C1-192及PHASES引用链，作者稿与固定3436157核心实现复核；近邻角色学习，非直接难负挖掘 |
| [LocWGCL](LocWGCL.md) | H2；部分已核：原题录/摘要、同作者GA-GCC后续原文Eq3–5及截图，原2024全文与精确目标待核 |
| [ConCur](ConCur.md) | H2；部分已核：出版社摘要/引言、三路及课程记忆库意图；全文/实际负目标/源码待核 |
| [GraphRank](GraphRank.md) | F1；arXiv v2核心排序目标及作者图表已核，正式身份/源码/严格读出待核，非KDD正式论文 |
| [PMGCL](PMGCL.md) | F1；正式2026题录/算法图及同名匿名稿分层核查，正式全文/作者表/实现待核 |
| [DCL](DCL.md) | F2；跨域基础，NeurIPS2020原文/作者代码已核，整体去偏及实际梯度，严格先验/评价边界 |
| [HBNM/HCL](HBNM.md) | F2；跨域基础，ICLR2021原文/作者代码，原图实验为图级；可微困难权与DCL关系 |
| [Structure-Adaptive GCL（Zhao）](SAGCL_Zhao.md) | F2；TNNLS2024、历史C1-077，原文核心机制已核，截图/代码/真实K与协议仍待核 |
| [PNS / Probing Negative Sampling](Probing_Negative_Sampling.md) | B10-F3；复用main C1-209/W001 R25既有完整核查，正式归档至B；K-hop/Mixup正集合用于分布估计，最终仍为身份正项，DPP筛选剩余负并加权 |
| [GCNSS](GCNSS.md) | B10-F3；Information Sciences2022作者代码已核；半监督CE+预测top-k筛负，明确不符合无监督约束 |
| [NDSCL](NDSCL.md) | B10-F3；历史C1-179摘要资产，本轮补正式全文；监督伪标签，明确不符合无监督约束 |
| [LAD](LAD.md) | B10-F3/主题三；正式摘要/引言已核：kNN与一阶邻居拟合局部分布生成视图，并对局部潜在假负施加加权惩罚；具体分母/权重公式和代码待核 |
| [AD-RGCL](AD_RGCL.md) | B10-F3/主题三；正式摘要/引言已核：降低对抗视图学习信号，并估计负分布、提高真实负权重；具体正负项、分母和代码待核 |
| [LCN](LCN.md) | R16；Neurocomputing2026原文核心目标/消融及官方主要训练代码已核；层内与跨层真实节点负共同进入同一分母，未运行 |
| [HCHSM](HCHSM.md) | R15/R16；TNNLS2024论文及公开训练/模型/判别器代码已静态核；多粒度任务与动态困难节点选择，但负样本为corrupted views，属邻近参考 |
| [HSAN](HSAN.md) | R15；AAAI2023原文Eq3–11/Alg1及官方训练/模型/损失代码已核；每10 epoch动态更新正负pair权重，但真实类别数与标签checkpoint选择不符合项目约束 |
| [DCGCL](DCGCL.md) | R15；Neural Networks2026 online摘要/章节预览，双通道生成负及后期动态注入；全文公式/代码/真实节点负边界待核 |
| [DAENS](DAENS.md) | B-S3.2主题三；2024论文主张与官方训练代码已核；只使用跨视图其他真实节点负样本，不使用同视图负项，也未生成额外负样本表示；作者test选择协议有问题 |
| [GROC](GROC.md) | B-S3.2主题三覆盖检查；2021早期节点级GCL全文/Algorithm 1/Eq.(1)已核；梯度驱动边添加/删除，节点实例对比的正负规则不变，无独立负向量生成 |
| [SP-AGCL](SP_AGCL.md) | B-S3.2主题三覆盖检查；KDD2023论文与固定官方node代码已核；普通视图、特征kNN视图、对抗视图三组节点级对比，均保留身份正负规则 |
| [ArieL](ArieL.md) | B-S3.2主题三；ACM TKDD2024论文与固定官方node代码已核；对抗视图作为第三视图，保留真实节点负样本并冻结线性评价 |
| [ACGA](ACGA.md) | B-S3.2主题三；AAAI2025论文与官方节点代码已核；度辅助生成正/负图，但代码节点分类路径使用真实标签且目标与论文有差异 |
| [DNGCL](DNGCL.md) | B-S3.2主题三；Fundamental Research2025全文已核，无代码；原始/增强节点差异与跨尺度MI，非传统节点—节点负样本机制 |
| [GraphACL (NeurIPS 2023)](GraphACL_NeurIPS2023.md) | B-S3.2主题四；正式论文与官方同配图代码已核；一跳邻居预测与online节点均匀性负项联合目标，预测任务为主，作为邻近参照 |
| [gCooL](gCooL.md) | B-S3.2主题四；WWW2022论文与固定作者代码沿用W005 R4完整核查；节点实例对比、DeCA社区分配、节点—社区对比三目标，K与代码梯度/评价边界需注意 |
| [CGC](CGC.md) | B-S3.2主题三；WWW2023论文全文已核；生成结构扰动/特征mask图级负样本，非节点级负样本 |
| [CCGC](CCGC.md) | B-S3.2主题三；CAAI Transactions 2026全文已核；压缩后的counterfactual图级负样本，仍为图级InfoNCE |
| [BalanceGCL](BalanceGCL.md) | B-S3.2主题三；AAAI-26论文全文已核；按伪类别生成K−1个图级负图，类别数/分类器依赖，不计节点级直接覆盖 |

关联研究：[B-R1固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/4819ef29015c0f2407ccb4c31e794acf03d2b6d2/research/W005_B_R1_NEGATIVE_SUITABILITY_HARDNESS_UTILIZATION_2026-11-28.md)。E/F资产及共享去重规则见总指南。[B-R2固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/d149f697879e6ed2cd7cbbf927ff2174d6fc5b2d/research/W005_B_R2_NEGATIVE_SET_ORGANIZATION_2026-11-28.md)；AdNGCL新复核及关联分析在R2报告，未重复创建同论文文件。[B-R3固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/37ce5242f1af24f89cecb56b7b26afe410d86e78/research/W005_B_R3_NEGATIVE_OBJECT_CONSTRUCTION_2026-11-28.md)；[B方向三轮阶段综合](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/7a19d99003df402287f0201368626ef5f4ae8115/research/W005_B_PHASE_SYNTHESIS_2026-11-28.md)。[B-R4固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/59846150f0899c419c15b9b4802118753b93ee99/research/W005_B_R4_FALSE_NEGATIVE_ROLE_AND_RELATION_FEEDBACK_2026-11-28.md)。[B-R5固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/299a77303e78aa2fff38f16a4f1e44ae41a4538e/research/W005_B_R5_NEGATIVE_OBJECTIVES_AND_DIFFICULTY_RESPONSE_2026-11-28.md)。[B-R6固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/3068cc44fb3d9f3887d193c5ad155e10bac89767/research/W005_B_R6_MULTI_NEGATIVE_COMPETITION_AND_REGIONAL_BALANCE_2026-11-28.md)。[B-R7固定报告及阶段检查](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/f36750d7cc0530ce77ce59cb50606db5b93f90c8/research/W005_B_R7_RELATION_FORMATION_AND_NON_MIXED_NEGATIVES_2026-11-28.md)。[B-R8固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/f31c989a53a8517c24928657b565bbe91d77cb8f/research/W005_B_R8_UNCERTAIN_NEGATIVE_ROLE_AND_REASSESSMENT_2026-11-28.md)。[B-R9固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/0c5d7f1c1672c11e7a16417a7b9d20fdf2fdd9da/research/W005_B_R9_MULTI_NEGATIVE_COMPARISON_REQUIREMENTS_2026-11-28.md)。当前77项唯一研究资产（本地67项＝64份方法/项目主文档＋3份有效研究线索；共享10项；含基准、邻近/跨域、审稿稿、部分核实及不完全合规实现，DCMSL只计一次），不重复计ProGCL。各证据层级及待核项见主文档；按实际研究需求维护，不机械扩充。

**当前覆盖补充入口：** [R3后覆盖复核与后续关联研究任务](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/713b9e7d55e21f969fc52de0696326dd1a710903/research/W005_B_COVERAGE_REASSESSMENT_2026-11-28.md)。R3时已建主文档12个入口；R4新增4个，R5新增4份并共享登记1份，R6新增5份并共享登记3份（两份新文档部分已核），R7新增4份（HiTCo正式全文未得；DCGCL仅报告线索），R8新增5份（含1部分、1审稿稿、1邻近及2视觉SSL），R9新增2份（1部分）及共享登记4份，历史已核但未充分纳入/仍需核实的方法另按证据状态管理，不把候选表计为主文档或精读成果。

**R9后最新专项覆盖审查（优先于原B10安排）：** [困难负样本、假负样本专项文献覆盖复核](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/5bb1124c466c5b9a403efffd9444835ab5952e13/research/W005_B_HARD_FALSE_NEGATIVE_COVERAGE_AUDIT_2026-11-28.md)。44入口不是专项充分覆盖依据；PHASES及统一GCL负挖掘对照为本次新明确遗漏，其余候选按证据级别与真实任务边界保留。专项补强任务见STATE。此次审查不新增精读/主文档计数。

**B10专项历史状态说明：** 下列H1/H2/F1/F2/F3记录的是当时对困难负样本与假负样本专项覆盖的补充审查及未核线索。它们不是当前待执行任务，也不与B分支已完成的R1–R16及S3.1–S3.4状态冲突；未取得原文/代码的条目继续保留为证据缺口，不代表当前必须逐项补完。

**B10-H1实质补深：** [渐进屏蔽与统一基准报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/1ff3cfa0df6a0deeb4a1037abf0d96c50f59adb5/research/W005_B10_H1_HARD_NEGATIVE_PROGRESSIVE_MASKING_AND_BENCHMARK_2026-11-28.md)。新增3份资产（1直接方法、1基准、1历史近邻），47入口不是专项充分覆盖或完整复现计数。当时计划继续H2及B10-F；后续专项任务按历史证据记录保留，当前不构成待办。

**B10-H2实质补深（目标部分完成）：** [关系识别与动态选择报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/248b805b88e7eba58a7049f29459203f507f02fc/research/W005_B10_H2_HARD_NEGATIVE_RELATION_AND_DYNAMIC_SELECTION_2026-11-28.md)。GRAPE/B2原文档修订，新增LocWGCL/ConCur两份明确部分证据主文档；未核五项保留，49入口不作充分覆盖或完整精读计数。当时计划进入B10-F1；相关未核缺口按原证据等级保留。

**B10-F1补深（目标部分完成）：** [有限比较与正负角色报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/360ca68757792082368fb7b215f16f0cb355380b/research/W005_B10_F1_FALSE_NEGATIVE_ROLE_AND_FINITE_COMPARISON_2026-11-28.md)。新增GraphRank与PMGCL（部分）两主文档，更新Node Similarity作者实现及版本/评价边界；当时计划进入F2；相关未核缺口按原证据等级保留。51入口不是精读计数。

**B10-F2补深（部分完成）：** [整体去偏与关系反馈报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/a2d6acbe63ab546f6ec6fd88d157f8fb8b46e483/research/W005_B10_F2_FALSE_NEGATIVE_DEBIASING_AND_STRUCTURE_FEEDBACK_2026-11-28.md)。新增3主文档（1直接、2跨域基础），更新FD4GCL/DGCL-PU协议证据；54入口不等于直接论文精读数。当时计划进入F3定向补证与覆盖复查；相关未核缺口按原证据等级保留。

## B10-F3新增研究线索（非完整方法文档）
以下三项仍是有效的摘要/线索级研究记录，分别为AGCL、ECLA、PUGCL；DAENS已迁入完整单篇方法文档，下面的DAENS条目仅作历史导航指针，不另计资产。
- [AGCL](../w005_gcl_method_leads/AGCL.md)：摘要/引言，局部/全局扩散与迭代关系选择，完整目标待核。
- [PUGCL](../w005_gcl_method_leads/PUGCL.md)：摘要级pairwise uncertainty，损失/角色待核。
- [ECLA](../w005_gcl_method_leads/ECLA.md)：2026在线双权+可学习增强，训练标签边界未知。
- [DAENS](../w005_gcl_method_leads/DAENS.md)：跨视图负池/异质增强邻近方法，不是专门假负识别。

[B10-F3专项覆盖复核报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/4824a14f295766a1e57799dd2a0ba5f22ccc9241/research/W005_B10_F3_FALSE_NEGATIVE_COVERAGE_REASSESSMENT_2026-11-28.md)。F3当时63研究资产入口（本分支53份、共享10份），含完整、部分、跨域、不合规与摘要线索；不能按入口数认定充分覆盖。R15/R16新增LCN、HCHSM、DCGCL、HSAN四份主文档后，当前77个研究资产入口（本分支67份、共享10份）。

**R15动态负样本调整补充：** [固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/e153e40bb2393a67b504469088fa453f86fb3c77/research/W005_B_R15_DYNAMIC_NEGATIVE_ADJUSTMENT_2026-11-28.md)。将动态变化区分为候选身份、参与数量、权重、角色和负对象生成；补充HCHSM/DCGCL/HSAN，修订ConCur证据边界；HSAN的pair权重机制有代码证据，但使用真实簇数及测试标签选checkpoint，属邻近方法。足以形成动态机制地图，不等于论文穷尽。

**R16不同负比较任务协同补充：** [固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/b0a9ca3cf761d03e685ea7ffbe01b2c88924d8c4/research/W005_B_R16_NEGATIVE_COMPARISON_TASK_COORDINATION_2026-11-28.md)。新增LCN直接方法资产，比较LCN/GraphECL/SUGRL/C2F/NCLA/RELGCL/HCHSM等不同协同形式；为后续研究比较提供了不同协同形式的证据，但不同方法的任务适配与证据等级仍需区分。

**阶段3.1统一学习过程地图：** [W005-B阶段3.1工作底图](../W005_B_STAGE3_LEARNING_PROCESS_MAP_2026-11-28.md)。以单篇论文文档为机制事实入口、R1–R16关联报告为比较入口，将关系证据、候选池/实际参与、负对象构造、比较目标、动态更新、共同优化和最终读出放回完整GCL过程。此为第一版地图，尚非B方向最终综合。

**阶段3.2工作安排与当前成果：** S3.2现采用四个比较主题（关系证据与学习角色；负样本集合形成/选择/组织；负样本对象构造/组合；比较目标与任务共同形成表示）及三个贯穿维度（训练动态与反馈、目标相互作用、节点表示与最终读出）。[阶段3整合计划](../W005_B_STAGE3_INTEGRATION_PLAN_2026-11-28.md)。主题一第一轮已形成[关系证据与节点学习角色比较报告](../W005_B_S3_2_THEME1_RELATION_EVIDENCE_TO_LEARNING_ROLE_2026-11-28.md)，不是主题一最终综合。
主题一第二轮已形成[关系处置方式与梯度比较报告](../W005_B_S3_2_THEME1_TREATMENT_GRADIENT_COMPARISON_2026-11-28.md)，比较软降权、mask、额外正匹配、硬角色重分配及采样分布调整对分母、梯度、归一化和反馈路径的不同影响。随后完成[PU/伪簇、局部结构与群体关系证据覆盖检查](../W005_B_S3_2_THEME1_RELATION_SOURCE_COVERAGE_CHECK_2026-11-28.md)：补充分布级负质量去偏（DCL/HBNM跨域基础、MDGCL部分图上证据）与CGDS模糊关系渐进参与边界；确认DGCL-PU/GDCL/SAGCL、LocWGCL/PNS、UGCL/DPCAC/DCMSL主要提供不同关系来源或跨任务耦合，并未形成大量新的负处置家族。主题一已阶段性收束，当时计划转入主题二，后续主题二已完成“负样本集合如何形成、选择和组织”。

**主题二第一轮已形成[候选集合、实际参与范围与节点表示比较角色报告](../W005_B_S3_2_THEME2_CANDIDATE_ACTIVE_ANCHOR_KEY_COMPARISON_2026-11-28.md)**：比较PNS的集合级选择、NegAmplify按当前节点难度分组抽样、AdNGCL v2固定候选容量与全图共享组预算/跨轮次负样本刷新，以及E2Neg缩小损失计算节点范围并重构训练图。重点区分损失计算节点集合、候选比较对象集合、实际负样本集合和消息来源节点集合，以及集合内部多样性、难度覆盖、跨轮次参与变化和全局代表节点选择。主题二后续比较已在S3.2完成，文末下一轮计划仅为历史交接。

**主题二第二轮已形成[动态参与日程、候选刷新与区域/代表性组织报告](../W005_B_S3_2_THEME2_DYNAMIC_SCHEDULE_REGION_ORGANIZATION_2026-11-28.md)**：比较PHASES逐步屏蔽hard negatives、CGDS正负集合扩展/fuzzy zone缩小、ConCur easy-to-hard memory bank、GraphTP原型条件过滤、GRAIL伪簇区域等量hard-negative与balanced loss、B²-Sampling代表性覆盖/高风险关系纠正。同步修订PHASES、CGDS、ConCur、GRAIL、B²单篇文档；当时计划开展主题二第三轮，后续已完成多个负样本在对比损失中的组织与梯度比较。

**主题二第三轮已形成[多个负样本在对比损失中的组织与梯度作用报告](../W005_B_S3_2_THEME2_NEGATIVE_SET_OBJECTIVE_INTERACTION_2026-11-28.md)**：区分负集合选择与对比损失本身。常见节点级InfoNCE中，各负样本分别与当前节点计算相似度并共同进入分母，梯度通过共同分母归一化耦合，但不等于负样本之间直接对比。NegAmplify/AdNGCL按难度分组后仍使用共同分母；PNS的DPP作用于集合选择且核索引有疑点；GRAIL提出balanced contrastive loss但公式/实现缺失；B²修订正负pair关系不等于负样本间直接对比。同步修订PNS、GRAIL、B²-Sampling、NegAmplify单篇文档。主题二已阶段性收束，下一步转入主题三“负样本对象如何构造与组合”。

**主题三第一轮已形成[负样本表示的构造方式及其在GCL中的实际角色报告](../W005_B_S3_2_THEME3_NEGATIVE_REPRESENTATION_CONSTRUCTION_AND_ROLE_2026-11-28.md)**：比较ProGCL-mix构造额外负样本表示、M-Mix使用混合后的节点表示作为损失计算对象、ID-MixGCL混合节点表示与身份目标、HNGCL共享生成负样本集合、WLGCL关系不一致候选及插值负样本、HiTCo-GCL扰动特征后重新编码、DropMix节点—图摘要BCE及DCGCL对象粒度未知。明确混合/生成不都意味着新增负样本；需区分新表示在实际训练中承担的作用，以及原真实节点负样本是否保留、损失形式和梯度路径。主题三后续比较已完成，原下一轮计划仅为历史交接。


**S3.2主题三第二轮已形成[非混合式图/特征扰动与生成视图比较报告](../W005_B_S3_2_THEME3_NONMIXED_GRAPH_PERTURBATION_AND_GENERATED_VIEW_COMPARISON_2026-11-28.md)**：新增ArieL、ACGA、DNGCL单篇文档，并补齐CGC、CCGC、BalanceGCL图级负样本文档。ArieL对抗视图作为第三个节点级视图，同节点为正、其他节点为负样本表示，保留真实节点负样本；ACGA论文的负生成图中同一节点承担triplet负角色，intra-GCL按度辅助变量确定真实节点负，但公开节点分类代码使用真实标签且未直接实现论文Eq.(14)；DNGCL学习原始/增强节点差异并用特征行shuffle构造跨尺度MI负样本，不等于传统节点负池；CGC/CCGC/BalanceGCL均为图级负样本，不计节点级直接覆盖。主题三当时继续开放，后续定向补充和覆盖检查已完成真正改变节点级负对象/负样本表示而非仅改变正视图或图级负图的成熟方法。

**主题三第三轮已形成[节点级负对象的身份与实际参与报告](../W005_B_S3_2_THEME3_NODE_NEGATIVE_OBJECT_IDENTITY_AND_PARTICIPATION_2026-11-28.md)**：新增DAENS单篇方法文档，并更新LAD/AD-RGCL/DCGCL证据边界。DAENS官方代码只使用跨视图真实节点负样本，不使用同视图负项，也没有额外生成负样本表示；其2D特征mask通过随机选择特征维度并对所选节点—特征位置逐元素mask实现。DAENS作者评价代码跨预训练epoch按test F1选最佳结果且评估划分变化，不符合项目测试隔离协议。LAD局部kNN/一阶邻居同时用于局部分布生成视图和潜在假负加权，但精确分母/权重形式未知；AD-RGCL联合对抗视图非对称处理和负分布去偏，但正负项/分母未核；DCGCL明确后期注入扰动生成困难负对象，但对象粒度与原真实负池关系仍未知。


**主题三定向覆盖检查已完成**：[覆盖检查报告](../W005_B_S3_2_THEME3_TARGETED_COVERAGE_CHECK_2026-11-28.md)。本轮补入GROC（2021）和SP-AGCL（KDD2023）两个此前未进入B方法目录的节点级对抗/辅助视图方法；明确它们都通过保持节点实例对应关系的视图对比改变正负节点表示，不生成独立负样本向量。NeurIPS2023 GraphACL（非增强式邻居预测+uniformity负项）转为主题四入口；TKDD2024 GraphACL和AFANS是图级方法，不计节点级覆盖。主题三达到阶段性收束条件，LAD/AD-RGCL/DCGCL等公式/代码缺口保留，不阻塞主题四。



**S3.2主题四第一轮已形成[多个比较目标如何共同影响节点表示报告](../W005_B_S3_2_THEME4_MULTI_OBJECTIVES_AND_SHARED_NODE_REPRESENTATIONS_2026-11-28.md)**：恢复并比较GraphACL（NeurIPS2023）、gCooL、GraphECL、LCN、DNGCL、HCHSM、RELGCL、ArieL、SP-AGCL及R16已有SUGRL/C2F/NCLA。区分独立目标共享表示、多个负比较分区进入同一目标、多视图复用同一对比目标、同一负集合承担不同参照要求和替代目标。GraphACL以邻居预测和uniformity为核心，因项目不以预测任务为主而仅作邻近参照；gCooL的DeCA代码分支主要更新社区中心，社区对比和节点对比更新节点编码器；GraphECL在单一广义目标内整合不同负比较分区；LCN代码含层间与输入—浅层辅助对比；HCHSM的多层次BCE负对象不是传统真实节点负样本。主题四继续开放。


**S3.2主题四第二轮已形成[比较目标之间的梯度相互作用与节点角色变化报告](../W005_B_S3_2_THEME4_GRADIENT_INTERACTIONS_AND_NODE_ROLE_CHANGES_2026-11-28.md)**：明确共同分母中的多比较项与独立loss相加的区别，比较GraphACL/GraphECL共同分母、gCooL/LCN/DNGCL/HCHSM独立目标、ArieL/SP-AGCL多视图损失、SUGRL/C2F同一负集合多参照，以及stop-gradient/EMA对节点编码器的实际梯度边界。主题四继续开放。


**S3.2主题四第三轮已形成[作者消融、训练日程与最终冻结读出证据报告](../W005_B_S3_2_THEME4_ABLATION_SCHEDULE_AND_FROZEN_READOUT_EVIDENCE_2026-11-28.md)**：核查gCooL、GraphECL、LCN、SUGRL、C2F、NCLA等作者组合消融，ArieL/SP-AGCL/DNGCL/HCHSM等训练日程和最终读出。作者证据支持特定协议下的组合收益，但数据集依赖与论文—代码日程差异明显；尚无普遍多目标互补/冲突结论。当时计划补充机制上真正不同的成熟多目标GCL框架并做覆盖检查，后续已完成。


**S3.2主题四第四轮已形成[机制不同的成熟多目标GCL组织报告](../W005_B_S3_2_THEME4_FOURTH_ROUND_DISTINCT_MULTI_OBJECTIVE_GCL_FRAMEWORKS_2026-11-28.md)**：复用E/F已完成的MUSE、ASP、FOSSIL、PARETOGNN、GraphTCM单篇研究，并补充S3-CL。新增组织类别包括不同表示来源的节点实例对比与融合（MUSE/ASP）、节点实例负与子图结构匹配（FOSSIL）、DPMM伪原型筛选真实节点负并与节点—原型语义目标联合（S3-CL）、共享encoder梯度协调（PARETOGNN，邻近参考）、独立任务训练后迁移性融合（GraphTCM，邻近参考）。不复制E/F文档、不新增重复论文资产。当时计划开展主题四定向覆盖检查，后续已完成并阶段性收束。


**S3.2主题四定向覆盖检查已完成并阶段性收束**：[覆盖检查报告](../W005_B_S3_2_THEME4_TARGETED_COVERAGE_CHECK_2026-11-28.md)。对照B方法目录/R1–R16及E/F完整资产，确认已覆盖同类InfoNCE多视图、共同分母多负分区、同一负集合多参照、节点—社区/原型、节点—子图、不同表示来源比较与融合、online/EMA、辅助表示/稳定性目标、共享encoder梯度协调、任务级调度、独立任务训练后融合及代表节点参与。GTCA、COIN、GradGCL、E²GCL、ControlG、AutoSSL已归入既有类别或邻近参考，没有发现仍缺失的一整类高价值项目合规多目标组织方式。论文/代码/评价缺口继续保留，不以覆盖收束等同于全部证据完备。下一项进入B-S3.3作者证据与项目历史实验整合。


---

## S3.3作者证据与Suitable历史实验整合（2026-11-29）

[B-S3.3固定报告](../W005_B_S3_3_AUTHOR_AND_SUITABLE_EVIDENCE_MAP_2026-11-29.md)将本目录中的四主题方法证据与Suitable历史实验对应起来。使用本目录时应保留作者论文、作者代码、项目训练、事后标签诊断和协议边界之间的区别；报告不是逐篇论文复现声明，也不把所有目录资产视为项目合规方法。


---

## B方向阶段3整体知识综合（S3.4，2026-11-29）

[W005-B阶段3整体知识综合](../W005_B_STAGE3_SYNTHESIS_2026-11-29.md)以本目录单篇方法文档、S3.1统一地图、S3.2四主题比较和R1–R16关联研究为依据，综合关系依据、候选/实际参与、负对象表示、多目标组织及其与梯度路径和最终读出的联系。本报告仅为文献知识综合，不使用项目实验，也不提出方法发展入口。
