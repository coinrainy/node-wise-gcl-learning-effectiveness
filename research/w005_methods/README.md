# W005-F 单篇方法与项目资产目录

统一规范：[W005_METHOD_ASSET_GUIDE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/W005_METHOD_ASSET_GUIDE.md)。F-R1–R29、F-S3.1 R1–R3、F-S3.2 R1–R3及F-S3.3内部质量审查均已完成；F的研究资产已纳入W005阶段1总体认识，阶段1于2026-11-30正式关闭。当前目录有84份本地方法/项目Markdown资产，R2全量映射覆盖84项。F分支保持暂停，不自动进入方法构思或训练；后续是否选择某个观察入口由用户决定。C5/C6及部分方法证据缺口仍保留，不宣称覆盖穷尽。

| 主文档 | 证据状态及关联组 |
|---|---|
| [GraphECL](GraphECL.md) | F1；原文/主代码已核，采样等价待核 |
| [Sp2GCL](Sp2GCL.md) | F1；原文/既有节点代码已核 |
| [FB-GCL](FB_GCL.md) | F1；原文/主代码已核，任务适配边界 |
| [H/Z](HZ_project_asset.md) | F1/F2；项目内部配方，非外部论文 |
| [RGRL](RGRL.md) | F2；完整原文/同配图主代码已核，KL方向与代码评价模式边界、项目教师反例 |
| [RELGCL](RELGCL.md) | F2；完整原文核心目标/消融已核，官方代码及实际选参待核 |
| [STAR](STAR.md) | F3；原文、核心代码和少样本评价已核，任务适配/读出边界 |
| [DCMSL](DCMSL.md) | F3；正式预览、核心代码及实际delta配置已核；全文及消融待核；E为补充记录，F为主入口；W005去重索引已明确归属，源分支文档保留互补证据 |
| [CaliGCL](CaliGCL.md) | F4；原文核心机制、节点结果及消融已核；代码ZIP无法读取，公式歧义待核 |
| [CurGL](CurGL.md) | F4；正式原文核心任务转换、聚类结果已核；代码、k选择待核；非项目合规源框架 |
| [WCL](WCL.md) | F4；跨领域，原文两编码器相对难度及线性结果已核；源码/梯度边界待核 |
| [TS](Temperature_Schedules.md) | F4；跨领域，原文及SimCLR主代码已核；MoCo/评价实现待核 |
| [ASPECT v2](ASPECT.md) | 2026预印本v2；保留版本历史与原文机制，不能代表最新v3 |
| [AlignGate v3](AlignGate_v3.md) | arXiv:2604.01878v3（2026-11-26）；完整方法与作者实验已核，代码未核；重点是通道InfoNCE与alignment-only门控的梯度分工 |
| [MHGCL-HA](MHGCL_HA.md) | 互补能力；正式预览及核心训练/读出代码已核；全文、作者消融待核 |
| [IFM](IFM.md) | 特征学习；跨域，原文及MoCo核心目标已核；统一margin等价分析，公开脚本可运行性与严格评估待核 |
| [MUL](MUL.md) | 特征学习；原文框架、跨图真实负及消融已核；图内公式、实际读出/冻结及源码待核 |
| [SimGRL](SimGRL.md) | 比较要求；正式原文triplet/真实节点采样及实验已核；代码、排除自身、归一及评价待核 |
| [C2F](C2F.md) | 比较要求；TNNLS正式题录、作者稿完整核心及消融已核；正式全文、Eq12方向/梯度及代码待核 |
| [LCN](LCN.md) | F-R9层间任务；历史原文证据与固定主代码复核，Wide实际单向分支疑点；正式全文/作者表待补 |
| [Str-GCL](Str_GCL.md) | F-R9训练辅助；作者全文、主要消融、固定GRACE插件代码已核；归一化尺度相消与分布匹配路径、其他插件边界 |
| [COIN](COIN.md) | F-R9多模块职责；正式全文及部分固定代码已核，实际梯度detach/缺失类/真实类数输入及test选参疑点，作者表待核 |
| [E²GCL](E2GCL.md) | F-R10代表节点与任务覆盖；正式全文与作者消融，实际负池/权重实现、补充报告待核 |
| [GCL-LRR](GCL_LRR.md) | F-R10实例/原型/整体约束与读出；UAI题录、arXiv v2及固定公开代码差异已核；正式全文、联合实现及类数待核 |
| [SMHCL](SMHCL.md) | F-R10多跳观察的随机中心比较；原文已核，半监督邻近方法，不计无监督合规证据 |
| [GradGCL](GradGCL.md) | F-R11；正式全文及节点消融/比较已核，表示梯度可微路径、Eq.19正项及实际代码待核 |
| [DNGCL](DNGCL.md) | F-R11；可检索正文片段/消融/算法，正式全文入口及代码缺口，腐化负邻近 |
| [HAGCL](HAGCL.md) | F-R11；正式预览和固定403da187转导主代码；全文/作者主表待核，默认高阶边与辅助掩码更新边界 |
| [MASS](MASS.md) | F-R11；IJCAI2026全文与固定d109bc8a核心代码；真类数、非线性probe及KL实现差异，多标签邻近 |
| [CDLG](CDLG.md) | R12；预印本全文、32b1c1f7主代码；真实节点与通道两负任务、BCE与原文公式差异、置换自身及冻结协议边界 |
| [GTCA](GTCA.md) | R12；AAAI2025正式全文、635898be主代码；两编码器共同判断关系与训练、分块索引/空集合差异、加权冻结读出 |
| [Local-GCL](Local_GCL.md) | R12；arXiv:2212.04604v1全文；局部邻居及全节点核近似竞争，非普通身份正；源码、正式发表、核参数及评估待核 |
| [MERIT](MERIT.md) | R13；IJCAI2021完整原文+迁移后固定f36e9a99核心代码；跨网络及在线真实负，合并分母与论文差异、测试选择边界 |
| [SSD](SSD.md) | R13；TKDE2026正式摘要、公开56e1da63主代码；共享教师学生、真实节点竞争及在线MSE，正式全文/消融和其他入口待核 |
| [IDEAL](IDEAL.md) | R13；TKDE2024题录摘要与99c4b284转导主代码；共同边二元关系目标，结构重构型邻近，正式全文/消融及PPI待核 |
| [Contrast-Reg](Contrast_Reg.md) | F-R14辅助判别；TMLR正式全文及作者消融已核，官方实现、具体基础方法集成和选参待核 |
| [POT](POT.md) | F-R14稳定比较；NeurIPS正式全文、固定ad4910b9 GRACE代码及H/Z职责已核；理论下界和公开引文图val/test次序疑点，未复现 |
| [ControlG](ControlG.md) | F-R14任务时间分配；ICML2026正式题录与作者稿全文/消融已核；最终正式版、代码未核，非传统节点身份负GCL |
| [Architecture Matters](Architecture_Matters.md) | F-R15/C1/C3；正式原文、GRACE核心代码/配置/评估已核，真实类数初始化与消融配置边界 |
| [UGCL(ICDM2022)](UGCL_2022.md) | F-R15/C1；正式题录及作者稿v1、固定训练/读出代码，IEEE最终全文与测试隔离未认证；区别B的UGCL |
| [GraphTCM](GraphTCM.md) | F-R15/C2；正式题录及作者稿、代码静态核查，邻近图SSL，组合目标与默认评价差异 |
| [AutoSSL](AutoSSL.md) | F-R16/C2；ICLR2022正式全文与固定a136cfdd代码；全局伪同配代理任务权重搜索，非传统节点身份负GCL |
| [PARETOGNN](PARETOGNN.md) | F-R16/C2；ICLR2023正式全文与固定e6092b0a代码；每步共享encoder梯度MGDA，五任务中仅MI-NSG有真实节点负，含重建/预测 |
| [C-AFGCL](C_AFGCL.md) | F-R17/C2；正式出版页摘要/引言/框架片段；局部邻居正/真实节点负、全局传播补全、属性重建；全文公式/代码/冻结读出待核 |
| [MS-CIA](MS_CIA.md) | F-R17/R19-C2；作者摘要/正式题录；子图/图/节点三粒度；二级survey同时列InfoNCE节点实例与JS节点—图判别线索，原文公式/负池/代码/冻结读出待核 |

| [MUX-GCL](MUX_GCL.md) | F-R24；Electronics2025正式全文、实验/消融与作者代码静态核查；代码快照缺失依赖/配置，默认权重与test-selection存在复现边界 |
| [h-GCL](h_GCL.md) | F-R24；2026正式摘要/引言与算法预览；node/local/global任务及online/target职责可见；L_OC/L_MI正则公式可见，核心损失/负池/冻结读出/可执行代码待核 |
| [Unsupervised Graph Transformer](UGT_GCL.md) | F-R24；TKDE2024摘要级；augmentation-free、nearest-neighbor正样本、多尺度表示，负池/读出/标签协议待核；与UGCL(ICDM2022)区分 |
| [USAF-GCL](USAF_GCL.md) | F-R24；Pattern Recognition2024摘要级；global/local语义视图与pseudo-homology，真实标签歧义、负池及读出待核 |

| [MLG-CPC](MLG_CPC.md) | F-R25；IJCAI2023正式全文/公式/算法/消融已核，无作者代码；聚类邻近，K使用真实类别数，最终输出cluster assignment |
| [GCL-GATH](GCL_GATH.md) | F-R25；Springer摘要、图示与算法预览；作者仓库仅有ZIP未检查；拓扑/属性联合选邻居正样本与边级自适应增强，负池/类数/冻结读出待核 |

| [ML²-GCL](ML2_GCL.md) | F-R26；ICML2025正式全文/公式/超参数表及作者代码静态核查；单视图、LLE闭式正样本权重、其他真实节点负、冻结LR；代码存在负对角线/零权重补集及checkpoint边界 |
| [UGCL（IJCAI2025）](UGCL_IJCAI2025.md) | F-R26；IJCAI2025正式全文与公式已核；pair uncertainty同时控制多尺度增强边和真实节点负权重；K-means簇数及U_ij公式/文字不一致待核；与ICDM2022 UGCL区分 |
| [M3P-GCL](M3P_GCL.md) | F-R26；AAAI2025正式全文与公开训练/模型代码静态核查；priority/supporting节点表示、真实节点负；使用真实标签计算edge homophily并选择view role，不符合无标签预训练 |
| [SAGCL（AAAI2026）](SAGCL_AAAI2026.md) | F-R26；AAAI2026正式全文及作者代码静态核查；TAG的NodeMoE逐节点专家融合和FT/FP/LLM阶段对齐、shuffle真实节点负；代码不完整且projection层实现有问题 |
| [GRASS](GRASS.md) | F-R26；IJCAI2025正式全文、理论、实验及作者代码静态核查；node-attribute包含/不包含对比，无传统node-node负；公开代码训练/读出存在严重差异 |
| [SCGAT（2026）](SCGAT_2026.md) | F-R27；出版社摘要/Highlights/引言与框架片段；节点跨视图InfoNCE、节点—社区中心CE和hub正则；K-means簇数、真实节点负池、完整公式/代码及冻结线性读出待核 |
| [RCLG（IJCAI2026）](RCLG_IJCAI2026.md) | F-R28；正式全文与作者代码静态核查；node InfoNCE保留真实节点负，多尺度局部融合、cluster prototype attention；代码K取真实类别数并含邻接BCE，不是合规基线 |
| [MSCH（ASOC2026）](MSCH_ASOC2026.md) | F-R29；出版社摘要/Highlights/Introduction及方法概述片段；graph-to-node与node-to-node目标、伪簇hard mining、先单任务后联合任务；负池/K/冻结读出和完整公式待核 |
| [CGWD（KBS2026）](CGWD_KBS2026.md) | F-R29；出版社方法片段及作者代码静态核查；node-level以其他pseudo-cluster centroids为负，cluster-level centroid contrast共同训练；K按真实类别数预设，公开代码高置信节点索引存在严重静态问题 |
| [HALO（IJAR2026）](HALO_IJAR2026.md) | F-R29；出版社摘要/Highlights及作者代码静态核查；cluster assignment关系调节node-level pair logits，真实节点负样本保留，另有Sinkhorn swapped-assignment consistency；K按数据集类别数预设，聚类读出 |
| [MHGC（IPM2025）](MHGC_IPM2025.md) | F-R28；出版社摘要/Highlights及作者代码静态核查；node-node、node-subgraph、subgraph-subgraph三任务共享模型，BMM调节pair权重；K直接取真实类别数，聚类评价有test-selection |
| [RGC（MM2023）](RGC_MM2023.md) | F-R28；正式论文与作者代码静态核查；RL在2–10范围选择K，node InfoNCE保留真实节点负，另有cluster KL与群体状态/奖励；仅聚类评价，代码用NMI选择best K |

关联研究：[F-R1固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/e66c64ce2d2e17b5a9e1665c64bf24c7fe2ce448/research/W005_F_R1_REPRESENTATION_TASK_ORGANIZATION_2026-11-28.md)。gCooL、HomoGCL等引用[E目录](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/README.md)，NML-GCL等引用[B目录](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/README.md)。[F-R2固定关联报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/3f73a17b255100eedc519abb90c5f1110e583d06/research/W005_F_R2_RELATION_COMPARISON_TASKS_2026-11-28.md)；CoMM保持历史已有证据链接，按实际研究价值再扩展。

[F-R3固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/31fa56757467a32fc1e6f3a69fa81cbd252c623d/research/W005_F_R3_COMMON_INDIVIDUAL_TASK_COORDINATION_2026-11-28.md)；gCooL/HomoGCL/CSGCL/GSC/FOSSIL复用E主文档，非F新建。

[F-R4固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/c2ca28478547c6b834c366b0b9ed75f3087620b6/research/W005_F_R4_DYNAMIC_TASK_ORGANIZATION_2026-11-28.md)。CoCLR引用W002历史方法证据；F3 DCMSL公开配置方向已补正，待总协调确认唯一主文档。

[F-R5固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/28b16d08fe5004e490a6a8182b4064fb6eda55ca/research/W005_F_R5_DIFFICULTY_AND_TASK_EMPHASIS_2026-11-28.md)；ProGCL/AdNGCL复用B已有资产，历史DIHCL/DoCL研究按原报告引用；两篇新增跨领域资产不计为GCL论文。

[F-R6固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/99bf5efe0a18fd100e6bc2f26fa9f3114d01bbda/research/W005_F_R6_COMPLEMENTARY_LEARNING_TASKS_2026-11-28.md)；CoMM复用W002既有证据，不新增重复文档。

[F-R7固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/72f57185d2f1cefd2aba0c9ed42ddcbd753b28a3/research/W005_F_R7_FEATURE_LEARNING_AND_COMPARISON_REQUIREMENTS_2026-11-28.md)；Xue等ICML2023特征抑制研究作为理论和受控实验依据；SGCL/NeRS复用B主文档，不重复建档。

[F-R8固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/354d0112e6a1e3dca4e60a21c2d1d2e5f7b81bc5/research/W005_F_R8_RELATIVE_AND_RELATIONAL_COMPARISON_TASKS_2026-11-28.md)；RELGCL/RGRL/IFM及B SGCL/NeRS复用已有资产。

[F-R9固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/a0ad7dd09abd61ab7c6a0dc407d2f53958fec3e3/research/W005_F_R9_OPEN_LITERATURE_EXPANSION_2026-11-28.md)；历史C1-038/050/126补深，不计三篇全新发现；GCL-LRR、HAGCL、MHVGCL、SLGGCL、MTGCL、E²GCL六项相关入口的证据等级分别见报告，未建立完整机制主文档，不计已深读论文。下一轮保持开放。

[F-R10固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/196c5c82ca1f11d336cfa5b359b2b79b6353447f/research/W005_F_R10_OPEN_LITERATURE_EXPANSION_2026-11-28.md)；E²GCL（旧C1-070）、GCL-LRR（旧C1-042）补深，纠正R9 GCL-LRR历史题名未确认状态；SMHCL半监督邻近。其他七项关联入口按证据层次保留，不算全文深读，保持开放。

[F-R11固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/495d0a415cebc653d9113ee7c7507dac04436458/research/W005_F_R11_OPEN_LITERATURE_EXPANSION_2026-11-28.md)；旧C1-027/117/098补深、MASS新增关联入口；共四份主文档，证据层次不同，不计四篇全新论文或全部合规基线。24篇图学习/图对比相关文档（含邻近）+3篇跨域+H/Z内部资产。F/E的LCN、Str-GCL及DCMSL重复记录已在W005去重索引中明确唯一主入口和补充关系；源分支文档保留互补证据，不重复计数或物理合并。该轮为历史拓展记录。

[F-R12固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/9bd66acaa9720f36390077a39cbba6bbefc9697b/research/W005_F_R12_OPEN_LITERATURE_EXPANSION_2026-11-28.md)；[CDLG@0aba0703](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/0aba07036e37fe3821cde9d3980a29bad891ae4c/research/w005_methods/CDLG.md)、[GTCA@31d9e474](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/31d9e474b7052ebc620aba87837f87a60e85dbed/research/w005_methods/GTCA.md)、[Local-GCL@9fa912bd](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/9fa912bd4342a3c945e1d2c47d42ef6688fede8d/research/w005_methods/Local_GCL.md)。GTCA历史C1-047补深、CDLG历史线索整理、Local-GCL本轮全文研究入口。C-AFGCL/GLPACO/SLGGCL/SSD仅预览或摘要；MTGCL/MDGCL已有E/B资产不重复。F当前27篇图学习/图对比相关文档（含邻近）+3篇跨域+H/Z内部资产，非全局去重计数；整体综合暂缓。

[F-R13固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/57d0d50c184624e6c099a79b7620dc0e1a752e92/research/W005_F_R13_OPEN_LITERATURE_EXPANSION_2026-11-28.md)；[MERIT@696ec827](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/696ec82779e3f449533fd14c8ad253ba81435cc8/research/w005_methods/MERIT.md)、[SSD@b04c58cd](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/b04c58cdfd06efbe7c5211d764831514eb2155a4/research/w005_methods/SSD.md)、[IDEAL@21027da8](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/21027da8e114988152d92f8e436521cf878cc88c/research/w005_methods/IDEAL.md)。轻量五轮覆盖质量检查，不作整体综合；F当前30篇图学习/图对比相关文档（含邻近）+3篇跨域+H/Z内部资产，非全局去重或严格合规计数。E/F的CDLG、LCN、Str-GCL和DCMSL重复记录已在W005去重索引中明确唯一主入口和补充关系；源分支文档保留互补证据，不重复计数或物理合并。DAMR/TAG2M/cMLPs/GCFormer按证据边界保留，D&C复用历史记录。保持开放拓展。

[F-R14固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/b76d31c6329c8076cb43ec026ccb7e9e08f00a43/research/W005_F_R14_OPEN_LITERATURE_EXPANSION_2026-11-28.md)；[Contrast-Reg@9d8cecdd](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/9d8cecddf2526ea821c412171e1981be3aec6cdc/research/w005_methods/Contrast_Reg.md)、[POT@023edae6](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/023edae6e89c5ee96ca84b1fe1c67f9376b8229d/research/w005_methods/POT.md)、[ControlG@8b5f6ca5](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/8b5f6ca563c77aa40e5e0a3d4977bf95983d5afc/research/w005_methods/ControlG.md)。两篇直接GCL插件与一篇邻近多目标SSL研究均复用历史C1入口，不计三篇全新发现；F当前33篇图学习/图对比相关文档（含邻近）、3篇跨域及H/Z内部资产。POT公开评价次序新证据、任务比较与任务时间分配均保留，不默认构思或收敛。

[R14后F专项覆盖初步复核（历史初审）](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/ea4a7ec211294640288edc4b4b1d4593a3cdae1b/research/W005_F_COVERAGE_AUDIT_2026-11-28.md)：按C1–C6六个可交叉学习问题审查当前资产；GraphTCM、AutoSSL、PARETOGNN、WAS等仅为相关入口，Architecture Matters/InfoGCL等历史及B/E共享研究按实际需要调用；没有新增单篇主文档或研究轮次。下一项按专项检查、补强真实节点级GCL证据，整体综合暂缓。

[R15 C1/C2专项补强](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/4b4c5f7b075a563789a8a96360b7db19b6ea45e6/research/W005_F_R15_C1_C2_TASK_COVERAGE_2026-11-28.md)：三份主文档，复用B统一基准并补读对比对象/目标证据（不计新单篇）；36篇图相关资产（含邻近），3篇跨域及H/Z。C1/C2均未宣布覆盖充分，继续C2第二组，C1重要入口及C3–C6专项开放。
[F-R16 C2任务协作补强](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/2376290723f63bf6ccceadfc0b0d77c68f001fcb/research/W005_F_R16_C2_TASK_COLLABORATION_2026-11-28.md)；[AutoSSL@97d009e6](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/97d009e66bd0cd0b3cb6b5feb58a4ef007eca3ae/research/w005_methods/AutoSSL.md)、[PARETOGNN@5ea1aa45](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/5ea1aa45dfba809f797fe17109f7594597c972fe/research/w005_methods/PARETOGNN.md)。任务关系测量、全局代理权重、共享梯度协调与逐节点/时间调度的区别；当前38篇图相关资产（含邻近），非全部合规。C2继续补直接GCL协作证据，C1与C3–C6保留。

[F-R17 C2直接GCL多任务协作](../W005_F_R17_C2_DIRECT_GCL_TASK_COLLABORATION_2026-11-28.md)（[固定ab4fe16b](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/ab4fe16b813e2ca3ae621e711c6c2a59b2d0aecb/research/W005_F_R17_C2_DIRECT_GCL_TASK_COLLABORATION_2026-11-28.md)）；[C-AFGCL@34f119cc](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/34f119cc6054aef442a7a03f0904bddf60f6bf82/research/w005_methods/C_AFGCL.md)、[MS-CIA@a7ffcbcd](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/a7ffcbcd9714c5a128bb06561b79e31d5c7d6b91/research/w005_methods/MS_CIA.md)。复用E的EA-MGCL审查，新增出版页信息，不复制E文档。当前47篇图相关方法主文档（含邻近/部分核查），不等于47个合规基线。后续覆盖按实际研究问题继续维护，不以文档数量判断充分性。


## R18 新增单篇方法资产（2026-11-28）

| 文档 | 论文 | 证据状态 | 对 F 的定位 |
|---|---|---|---|
| [HyperGCL.md](HyperGCL.md) | *HyperGCL: Multi-Modal Graph Contrastive Learning via Learnable Hypergraph Views*（IJCNN 2025） | 完整 arXiv 原文 | 三项跨视图节点级对比任务；但总目标含真实标签交叉熵，不符合严格无监督约束 |
| [MDGCL_MULTIPLE_DIFFUSION.md](MDGCL_MULTIPLE_DIFFUSION.md) | *Graph Contrastive Learning Framework with Multiple Graph Diffusion Methods*（2024） | 出版方完整原文 | PPR/Markov 全局扩散进入视图，仍是单一 local-local 节点 InfoNCE；无监督、真实节点负样本、冻结 LR |
| [MHVGCL.md](MHVGCL.md) | *Robust Graph Contrastive Learning with Multi-Hop Views for Node Classification*（2025） | 摘要/正文片段与后续引用 | 多跳视图中的同身份节点对比；全文、代码、精确负池与标签协议待核 |
| [Topology_Preserving_Hypergraph_GCL.md](Topology_Preserving_Hypergraph_GCL.md) | *Topology-Preserving and Structure-Aware (Hyper)graph Contrastive Learning for Node Classification*（2025） | 摘要与附录 A 可读 | 图/超图结构视图仍使用单一节点级跨视图对比目标，附加结构敏感项 |

**缩写注意：**
- 本目录的 MDGCL-Multiple Diffusion 与 B 分支的 MDGCL-Model Discrepancy 是两篇不同论文，不能因缩写相同而复用同一方法文档。
- 本目录的拓扑保持图/超图 GCL 与不确定性引导 GCL 等其他同名缩写工作必须按完整标题区分。
- SMHCL 原文训练标签使用的内部矛盾已补入 [SMHCL.md](SMHCL.md)；当前不将其计作严格无监督合规方法。
- **MLG-CPC**（IJCAI2023, Multi-level Graph Contrastive Prototypical Clustering）与E分支 **MLGCL**（Neurocomputing2024, Multi-level Graph Contrastive Learning）是不同论文，不能合并。



[R19固定报告](../W005_F_R19_MULTIGRANULAR_TASK_OBJECTS_2026-11-28.md)：补充SLGGCL的local-local/local-global MI任务主张、M3SGCL的online/target多路径子图对比、MS-CIA的InfoNCE+JS二级分类线索、EA-MGCL社区中心与density/pooling任务片段，以及SDCL正式题录。均按证据等级区分，未核实的当前节点、正负样本对象、真实节点负样本集合、共享梯度和冻结读出不补写。R19当时部分完成，C2当时仍未判充分；后续R21至R29及F-S3.1至S3.3均已完成。文末下一轮计划仅为历史交接。


## R20 新增单篇方法资产（2026-11-28）

| 主文档 | 论文与证据状态 | 对 F 的定位 |
|---|---|---|
| [DGI](DGI.md) | ICLR2019；完整原文与作者代码 | 单一 node-global MI；单图负样本为特征行打乱后的 patch，不是其他真实节点 embedding |
| [MVGRL](MVGRL.md) | ICML2020；完整原文与作者 node 代码 | 双视图对称 local-global MI；node task 负样本来自 corruption；最终节点表示为两视图相加 |
| [DIMP](DIMP.md) | AAAI2022；完整原文与公开实现部分核 | 编码器采用互动式、通道差异消息传递；训练目标仍为 DGI 式 node-global，不另设社区任务 |
| [DGSI](DGSI.md) | AAAI2023；完整原文，作者代码未取得 | global MI + local-neighborhood MI + structural MI；含边预测/重构，不是传统节点负样本方法 |
| [SPAN](SPAN.md) | ICLR2023；完整原文与作者代码 | 谱增强视图上的对称 node-global MI；代码负样本来自 corruption，主要贡献是视图增强 |
| [MVMI-FT](MVMI_FT.md) | arXiv2021；完整预印本与作者代码 | 多视图 local-global、common local-global、重构和差异约束；代码 test-selection 有问题 |
| [GMI / GMI++](GMI.md) | TPAMI2023；完整原文与 GMI-mean 代码 | node-support graph 的细粒度 MI；GMI++用PPMI将全局共现写入局部权重；含结构重构 |
| [SubG-Con](SubG_Con.md) | ICDM2020；完整原文与作者代码 | 中心节点—context subgraph 对比；负关系是错配 node-subgraph pair，不是 node-node InfoNCE |

**跨分支复用：** [HCHSM（B 分支主文档）](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/HCHSM.md) 已完整记录 node-graph、node-subgraph、node-node 层次任务及 hard sample mining；R20 只复用，不在 F 重复建档。

[R20 固定报告](../W005_F_R20_NODE_GLOBAL_SUBGRAPH_TASKS_2026-11-28.md)：系统区分 node-global、node-neighborhood、node-subgraph 三类对象，以及 corruption negatives、错配 node-subgraph negatives、非边重构 negatives。R20新增8份F主文档，C2仍未判充分；下一轮R21继续扩展子图、全局与层次关系研究及真实节点负样本交集。




## R21 新增单篇方法资产（2026-11-28）

| 主文档 | 论文与证据状态 | 对 F 的定位 |
|---|---|---|
| [G-Zoom](G_Zoom.md) | TNNLS2024；完整原文、作者消融已核，未找到作者官方代码 | 单图节点级 micro/meso/macro 三任务；仅 micro 保留真实节点负样本，meso/macro 使用 corruption |
| [HDMI](HDMI.md) | WWW2021；完整原文与作者主要代码已核 | 节点—全局、节点—属性、节点—联合对象三种 MI；负样本均由 corruption 构造；HDMI 扩展 multiplex 层融合 |
| [DCLN](DCLN.md) | TNNLS2024；正式摘要与作者代码已核，完整正文待补 | MVGRL式跨视图local-global BCE（Readout/Discriminator组件借自DGI）+ 节点级rank-selected真实节点负样本DCCM + 特征维度DCCM；摘要近常量风险未在DCLN上测量 |
| [HeGCL](HeGCL.md) | TNNLS2024；摘要及作者 ACM/Molecule 代码已核，完整正文待补 | 异构图 outline-node 与 meta-path-node 匹配，负样本为其他真实节点错配；graph-level 是下游读出而非独立 graph contrast |
| [InfoGraph](InfoGraph.md) | ICLR2020；完整原文与作者代码已核 | 多图 graph-level local-global MI；负样本是 batch 中其他图的 global summary，不是同图其他节点 |
| [SUGAR](SUGAR.md) | WWW2021；完整原文与作者代码已核 | graph-level subgraph-global MI，但主任务和 RL reward 使用标签，整体是监督图分类，不能算无监督节点级 GCL |

**跨分支复用：** [InfoMotif（E 分支主文档）](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/InfoMotif.md) 已记录 motif-specific MI/DGI 与监督节点分类的关系；R21/R22复用，不重复建档。

[R21 固定报告](../W005_F_R21_NODE_SUBGRAPH_GRAPHLEVEL_TASKS_2026-11-28.md)：重点区分真实节点负样本、corruption negatives、跨图 summary negatives、标签依赖的图级负样本；明确区分单图节点任务、多图 graph-level 任务、图级下游读出。R21新增6份 F 主文档，C1/C2仍未判充分；R22已在下方继续补强跨层节点任务与多图graph-level任务，仍未进入整体综合。


## R22 新增与补强单篇方法资产（2026-11-28）

| 主文档 | 论文与证据状态 | 对 F 的定位 |
|---|---|---|
| [GraphLoG](GraphLoG.md) | ICML2021；完整原文与作者代码静态核查 | 多图graph-level：graph-instance、节点中心subgraph-instance及层次prototype；不同层次负样本单位不同，不是单图节点级方法 |
| [LCN](LCN.md) | Neurocomputing2026；正式全文与作者固定代码补核 | 同节点浅层—深层为正、两层其他真实节点为负；基础版本无外部图增强，冻结Logistic Regression；代码另有输入属性辅助项和评价划分差异 |

**跨分支复用：**
- [LS-GCL（E分支主文档）](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/LS_GCL.md)：R22取得完整原文证据，确认三个triplet关系都使用其他真实节点的对应表示作负样本；作者下游使用少量标签微调，且Eq8–10的优化方向缺少代码验证，不重复建档。
- [MSSGCL（E分支主文档）](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MSSGCL.md)：多图graph-level global-global、global-local与local-local对抗目标；同图两个local view不被一律拉近。
- [InfoMotif（E分支主文档）](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/InfoMotif.md)：复用，不重复建档。

[R22 固定报告](../W005_F_R22_CROSS_SCALE_NODE_AND_MULTIGRAPH_TASKS_2026-11-28.md)：新增GraphLoG主文档，补强LCN，复用LS-GCL/MSSGCL等；区分单图节点任务与多图graph-level任务、真实节点负样本与图/子图/原型错配负样本。R22完成本轮拓展但C1/C2仍未判充分；R23已在下方继续补充C5/C6逐节点任务组织与训练动态证据。


## R23 新增单篇方法资产（2026-11-28）

| 主文档 | 论文与证据状态 | 对 F 的定位 |
|---|---|---|
| [NHGMI](NHGMI.md) | Knowledge-Based Systems2024；正式摘要/可检索方法片段与作者模型、样本掩码、训练/评价代码已核；get_hybrid_sim外部依赖缺失 | 异构图node-wise样本集合选择；按节点相似度选多正与真实节点负，meta-path/schema inter-intra联合；schema训练分支不进入最终读出，验证代码有test-selection泄漏 |
| [DiGCL](DiGCL.md) | NeurIPS2021；正式全文与作者训练/评价代码已核 | 有向图节点身份对比的epoch-level多任务课程；任务仅改变Laplacian perturbation强度，论文/默认代码负池不一致 |
| [AdaGCL+](AdaGCL_Plus.md) | TPAMI2025；正式摘要与作者SAINT/Cluster-GCN代码已核，完整正文未取得 | 动态调整增强率，但代码用真实标签构造正负mask并优化分类CE，属于监督方法，不是无监督任务调度 |

**复用而不重复建档：**
- [CurGL](CurGL.md)：逐节点在身份判别与簇中心判别之间分配任务；聚类任务不再使用传统真实节点负样本，k选择和作者代码仍有缺口。
- [AutoSSL](AutoSSL.md)：全局任务权重由伪同配性代理/元梯度调整，不是逐节点任务分配。
- [GraphTCM](GraphTCM.md)：先独立训练多任务，再估计任务迁移关系并后融合，不是共享encoder的联合多任务训练。

[R23 固定报告](../W005_F_R23_NODEWISE_TASK_ROUTING_AND_TRAINING_DYNAMICS_2026-11-28.md)：区分逐节点样本选择、逐节点任务分配、epoch级任务课程、全局任务权重、训练后任务相关性组合和动态增强参数。R23部分完成，C5/C6获得实质补强，但C1–C6仍未宣布覆盖充分；下一轮R24继续开放扩展。


## R24 新增单篇方法资产（2026-11-28）

| 主文档 | 论文与证据状态 | 对 F 的定位 |
|---|---|---|
| [MUX-GCL](MUX_GCL.md) | Electronics2025；正式全文、消融和作者代码静态核查；代码缺失依赖/配置，默认权重及test-selection存在边界 | 最终层与所有中间层跨视图比较；真实节点负样本按拓扑patch affinity软加权；中间层只承担训练职责 |
| [h-GCL](h_GCL.md) | IJMLC2026；正式摘要/引言及算法预览，代码未公开 | node/local/global正样本任务，online/target参照；L_OC/L_MI正则公式可见，核心负池和读出待核 |
| [UGT-GCL](UGT_GCL.md) | TKDE2024；摘要级，未取得全文/作者代码 | augmentation-free Graph Transformer、nearest-neighbor正样本、多尺度表示；C3/C5候选 |
| [USAF-GCL](USAF_GCL.md) | Pattern Recognition2024；摘要级，未取得全文/作者代码 | global/local语义视图与pseudo-homology；真实标签含义和负池待核 |

**跨分支复用：**
- E分支Community-CL、MLGCL、DPCAC、MTGCL、M3SGCL及Injective Multi-Scale GCL复用E主文档，不重复建档。
- B分支CGDS复用[CGDS.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/CGDS.md)，其动态变化是逐节点样本集合边界/课程，不等同CurGL式逐节点任务分配。
- LCN已在F-R9研究，本轮复用其浅层/深层表示比较与最终读出证据，不重复建档；与MUX-GCL的跨增强视图、全尺度比较及软负样本权重不同。
- DAMR已在F-R13按部分证据登记，本轮不重复建档；其global指图结构动态重构，不是node-global representation task。

[R24固定报告](../W005_F_R24_CROSS_SCALE_REPRESENTATION_AND_MULTILEVEL_TASKS_2026-11-28.md)：C3补充跨层训练参照与最终读出职责，C4补充隐式k-hop patch和node/local/global候选；C5/C6保持开放。R24部分完成，未进入方法构思或整体综合。


## R25 新增单篇方法资产（2026-11-28）

| 主文档 | 论文与证据状态 | 对 F 的定位 |
|---|---|---|
| [MLG-CPC](MLG_CPC.md) | IJCAI2023；完整论文、公式、算法、实验与消融已核；未找到作者代码 | feature/prototype/cluster三个表示空间分别优化；聚类邻近，真实类别数K、最终cluster assignment，不是直接合规节点GCL |
| [GCL-GATH](GCL_GATH.md) | IJMLC2025；正式摘要、Figure1/2和Algorithm1预览；作者仓库仅见ZIP，源码未检查 | 拓扑与属性共同选择邻居正样本，边级自适应增强；负池、标签/类数和冻结读出待核 |

**跨分支复用：**
- [MCGRL（E分支主文档）](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MCGRL.md)复用E-R5完整研究，不重复建档。它以多拓扑、global/local节点表示、SIoU群体匹配及真实节点负样本共同学习；但K-means使用真实类别数，且作者下游为半监督评价。
- LCN、MUX-GCL、h-GCL、C-AFGCL等F资产沿用原文档，不重复建档。

[R25固定报告](../W005_F_R25_REPRESENTATION_SPACE_SEPARATION_AND_NODEWISE_POSITIVE_SELECTION_2026-11-28.md)：C3补充分空间的不同表示职责；C4比较prototype/cluster与global/local节点对象；C5/C6增加GCL-GATH邻居正样本选择和边级增强候选。R25部分完成，未进入方法构思或整体综合。


## R26 新增单篇方法资产（2026-11-28）

| 主文档 | 论文与证据状态 | 对 F 的定位 |
|---|---|---|
| [ML²-GCL](ML2_GCL.md) | ICML2025；正式全文、公式、超参数及作者代码静态核查 | 单视图、LLE闭式正样本权重、其他真实节点负、冻结LR；直接C5方法 |
| [UGCL（IJCAI2025）](UGCL_IJCAI2025.md) | IJCAI2025；正式全文与公式已核；未找到作者代码 | 同一pair uncertainty控制增强边与真实节点负权重；C5/C6直接候选，K-means簇数待核 |
| [M3P-GCL](M3P_GCL.md) | AAAI2025；正式全文与公开代码静态核查 | priority/supporting节点表示与真实节点负；真实标签派生edge homophily决定view role |
| [SAGCL（AAAI2026）](SAGCL_AAAI2026.md) | AAAI2026；正式全文与不完整作者代码静态核查 | TAG中NodeMoE逐节点专家融合、FT/FP/LLM阶段任务及shuffle真实节点负 |
| [GRASS](GRASS.md) | IJCAI2025；正式全文、理论、实验及作者代码静态核查 | node-attribute inclusion/non-inclusion自对比；不是传统node-node负样本 |

**缩写与跨方向复用注意：**
- ML²-GCL（ICML2025）不同于MLG-CPC（IJCAI2023）和MLGCL（Neurocomputing2024）。
- UGCL（IJCAI2025）不同于既有UGCL（ICDM2022）。
- SAGCL（AAAI2026，NodeMoE）不同于SAGCL_Zhao（TNNLS2024，Structure-Adaptive GCL）。
- UGCL IJCAI2025与ML²-GCL也与B方向负样本学习有直接联系；F保留主文档，B后续可复用，不重复建档。
- SGCL复用B分支主文档，NCLA复用E分支主文档；R26比较时不重复建档。

[R26固定报告](../W005_F_R26_NODEWISE_RELATION_ORGANIZATION_AND_STAGE_AWARE_LEARNING_2026-11-28.md)：ML²-GCL补充直接逐节点正样本权重组织；UGCL补充不确定性对增强和负权的协同；M3P-GCL/SAGCL补充priority-supporting及阶段/专家来源职责；GRASS补充node-attribute替代比较对象。R26部分完成，未进入方法构思或整体综合。


## R27 新增与跨方向复用资产（2026-11-28）

| 主文档/来源 | 论文与证据状态 | 对 F 的定位 |
|---|---|---|
| [SCGAT](SCGAT_2026.md) | Chaos, Solitons & Fractals 2026；出版社摘要、Highlights、引言与框架片段；完整公式/作者代码未取得 | ICP/ICD节点InfoNCE、节点—社区中心CE、hub正则；K、真实负池与冻结线性读出待核 |
| [IGCL-CS（E分支主文档）](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/IGCL_CS.md) | UAI2025正式全文及中型同配代码已核；F-R27补核出EMA方向与论文相反、loss广播/评价差异 | METIS分区比例避免真实类数；节点—群体成员对齐、群体间竞争；没有传统真实节点负样本 |
| cMLPs（F-R13筛查复用） | Scientific Reports2025正式全文；本轮补清Eq14–20的目标语义 | edge/feature/node-shuffle三粒度共享MLP，但总目标含真实标签CE，node shuffle区分类内/类间，不是无监督GCL |
| GraphAD-CMCL、CCCL（E分支主文档） | 复用E14-M6已有方法文档，不重复建档 | 分别是node-community/node-graph异常检测、node-graph/community-graph跨层视图对比；任务边界见E主文档 |

**R27重要缩写/复用说明：**
- IGCL-CS复用E分支唯一主文档；F仅在固定报告中记录其对节点负样本与群体负样本的取舍，不重复建档。
- cMLPs已在F-R13筛查，本轮补充精确任务语义，仍不新建合规方法主文档。
- gCooL、DPCAC、GraphAD-CMCL、CCCL等均复用E分支原文档；不把群体任务统一叫作community contrastive。
- [R27固定报告](../W005_F_R27_NODE_AND_COMMUNITY_TASK_ORGANIZATION_2026-11-28.md)：SCGAT为新部分证据资产；IGCL-CS跨方向补核；cMLPs复核。R27部分完成，未进入方法构思或整体综合。


## R28 跨分支复用与新增资产（2026-11-28）

| 主文档/来源 | 论文与证据状态 | 对F的定位 |
|---|---|---|
| [S3-CL（E分支主文档）](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/S3_CL.md) | AAAI2023正式原文及作者主代码既有核查；R28补核§4.1：真实节点负样本从不同DPMM伪原型节点中采样 | 论文层面DPMM未知K + 真实节点负 + node-to-prototype语义softmax + linear evaluation；公开main代码不对应论文完整机制 |
| [RGC](RGC_MM2023.md) | ACM MM2023正式论文与作者代码静态核查 | RL选择有界K，真实node InfoNCE + cluster KL + cluster-state/reward；聚类评价，代码NMI选择best K |
| [MHGC](MHGC_IPM2025.md) | IPM2025出版社摘要/Highlights及作者代码静态核查 | node-node、node-subgraph、subgraph-subgraph三对象任务联合训练；真实类别数K，聚类评价 |
| [RCLG](RCLG_IJCAI2026.md) | IJCAI2026正式全文与作者链接代码静态核查；代码快照早于正式版 | 多尺度local attention与cluster prototype global attention；真实节点InfoNCE，但代码用真类数K并含邻接BCE |
| MSCH/HALO/CGEN | 2026出版社摘要/章节片段；未取得完整损失与代码核验 | 继续跟踪cluster-aware hard mining、graph-to-node/node-to-node与bilevel cluster uncertainty；负池/K/冻结读出待核 |

**R28重要判断：** S3-CL已在E分支，R28将其重新调用到F的交叉问题中；不能再把“未知K+真实节点负样本”作为未被研究的空白。RGC提供另一种动态K+node InfoNCE机制；MHGC提供不同节点/子图对象任务；RCLG区分原型注意力上下文与独立原型对比。详见[R28固定报告](../W005_F_R28_UNKNOWN_K_AND_MULTILEVEL_NODE_CONTRAST_2026-11-28.md)。R28部分完成，未进入方法构思或整体综合。


## R29 新增资产与阶段复核（2026-11-28）

| 主文档 | 论文与证据状态 | 对F的定位 |
|---|---|---|
| [HALO](HALO_IJAR2026.md) | IJAR2026；出版社摘要/Highlights和作者代码静态核查 | assignment差异与instance similarity共同调节节点pair logits；真实节点负仍保留；另有Sinkhorn swapped-assignment consistency；K预设、聚类评价 |
| [CGWD](CGWD_KBS2026.md) | KBS2026；出版社方法片段和作者代码静态核查 | node-level same-node positive/other-cluster centroid negatives + cluster-level centroid contrast；无传统节点负；K预设；代码high-confidence index疑似只选一个节点 |
| [MSCH](MSCH_ASOC2026.md) | ASOC2026；摘要、Highlights、Introduction及框架概述，完整公式/代码未取得 | graph-to-node与node-to-node任务，伪簇hard mining，先graph-to-node后加入node-to-node与clustering；负池/K/读出待核 |

**R29阶段判断：** F已完成R1–R29，当前不再适合无限期维持开放式论文拓展。C1–C6均有可追溯的多种学习组织证据，足以进入F方向内部知识整合；但这不代表覆盖充分，也不代表方法已确定。C5/C6的直接合规方法仍较少，MSCH细节待核，HALO/CGWD均有真实类别数或负对象边界。下一步建议进入F-S3.1统一学习任务地图，不再默认做泛化搜索；整合中若出现真实关键证据缺口，再定向补核。

[R29固定报告](../W005_F_R29_TARGETED_COVERAGE_AND_STAGE_REASSESSMENT_2026-11-28.md)。R29部分完成，未进入方法构思、选题或实验。


## F-S3.1 R3 统一学习任务地图反向压力审查（2026-11-28）

- [R2全量学习任务—机制映射](../W005_F_S3_1_R2_FULL_TASK_MECHANISM_MAP_2026-11-28.md)
- [R2映射复核报告](../W005_F_S3_1_R2_MAPPING_REVIEW_2026-11-28.md)
- [R3反向压力审查报告](../W005_F_S3_1_R3_REVERSE_PRESSURE_AUDIT_2026-11-28.md)

R3确认R1七环节地图和R2的T1–T8/C1–C6索引可以描述现有主要资产。后续比较时显式区分损失计算节点、候选比较对象、上下文表示的参与方式，以及目标来源、梯度路径和任务间耦合方式；负对象继续区分N-real、N-group、N-context、N-corrupt、N-mismatch，并补充N-edge/N-feature子类。R1–R3完成，下一项F-S3.2。


## F-S3.2 方向内部实质比较（2026-11-29）

- [R1：学习对象与关系信息作用位置比较](../W005_F_S3_2_R1_TASK_OBJECTS_AND_RELATION_CONTROL_COMPARISON_2026-11-29.md)
- [R2：训练协调、梯度路径与最终读出比较](../W005_F_S3_2_R2_TRAINING_COORDINATION_GRADIENT_PATH_AND_READOUT_2026-11-29.md)

R1比较同一身份目标跨表示执行与真正不同对象任务，并区分群体关系改变负候选、pair贡献、独立目标、逐节点任务路由或负对象替代。R2进一步比较独立loss联合反传、共同分母、E/M交替、EMA/target、全局任务权重、共享encoder梯度协调、block级时间分配、独立任务训练后融合，以及这些机制如何进入最终冻结readout。

主要复用LCN、MUX-GCL、gCooL、S3-CL、DCMSL、MERIT、CaliGCL、FOSSIL、MUSE、ASP、AutoSSL、PARETOGNN、ControlG、GraphTCM等已有主文档及B/E分支相关资产，不重复建档。该阶段R3已完成，见下方完整学习组织综合报告。


## F-S3.2 方向内完整学习组织综合（2026-11-29）

- [R1：学习对象与关系信息作用位置比较](../W005_F_S3_2_R1_TASK_OBJECTS_AND_RELATION_CONTROL_COMPARISON_2026-11-29.md)
- [R2：训练协调、梯度路径与最终读出比较](../W005_F_S3_2_R2_TRAINING_COORDINATION_GRADIENT_PATH_AND_READOUT_2026-11-29.md)
- [R3：完整学习组织综合与作者/项目证据交叉判断](../W005_F_S3_2_R3_INTEGRATED_LEARNING_ORGANIZATION_AND_EVIDENCE_2026-11-29.md)

R3形成四个有依据的发展入口：身份竞争与关系信息协同；身份与群体/上下文任务的梯度协作；多表示来源、任务职责与最终冻结表示；多任务协调与训练过程组织。它们不是互斥候选或正式选题。作者消融和Suitable历史正反证据共同说明，多任务互补与梯度变化必须结合真实负对象、参数更新、训练日程和最终readout判断。

F-S3.1、F-S3.2 R1–R3完成；F-S3.3已完成分支内部质量收尾与入口成熟度审查，见[固定报告](../W005_F_S3_3_INTERNAL_QUALITY_AND_ENTRYPOINT_READINESS_AUDIT_2026-11-29.md)。用户明确暂停B/E/F交叉综合；F分支不再默认扩展论文池，当前等待用户选择具体入口。未授权方法构思、正式选题或训练。


## F-S3.3 分支内部质量收尾与发展入口成熟度审查（2026-11-29）

- [F-S3.3：分支内部质量收尾与发展入口成熟度审查](../W005_F_S3_3_INTERNAL_QUALITY_AND_ENTRYPOINT_READINESS_AUDIT_2026-11-29.md)

本轮核对84份本地方法/项目资产与R2映射表、README索引、STATE/LOG和S3.2报告的一致性；修正过时的跨方向下一步说明及关键内部链接。四个发展入口并非四个同层级候选：A/B主要描述学习要求和比较对象，C描述表示职责与最终读出，D描述横向训练组织。入口成熟度、项目适配、作者证据、Suitable反例和必要对照均在报告中分别记录。

**当前状态：** F-R1–R29、F-S3.1、F-S3.2和F-S3.3全部完成；F资产已纳入W005阶段1跨专题整合，阶段1于2026-11-30正式关闭。F分支仍作为独立源资产保留，当前暂停、无自动待办；用户未选择具体方法发展入口。
