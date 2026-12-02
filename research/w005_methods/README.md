# W005-E 单篇方法研究目录（阶段3已完成；67份本地方法主文档，另有3项跨分支复用入口）

S3.2四主题、S3.3两轮、S3.4整体综合及分支内部质量/术语终审均已完成。E方向成果已纳入W005阶段1总体认识；W005阶段1于2026-11-30通过验收并正式关闭，见[W005总体研究认识](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/stage1/final-overall-gcl-understanding-2026-11-29.md)和[W005研究导航](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/README.md)。当前本分支有67份本地方法主文档（65份图相关、2份跨领域；含邻近任务、图级/超图、半监督和部分核查，不等于67个合规GCL方法）。目录表格另列3项跨分支复用入口（G-Zoom、GL-GCL历史机制报告、MERIT），不计入本地数量。质量复审与整理记录：[E分支质量复审](../W005_E_BRANCH_REVIEW_AND_CLEANUP_2026-11-29.md)；语言与后续研究范围复审：[E分支语言与研究范围复审](../W005_E_LANGUAGE_AND_SCOPE_REVIEW_2026-11-29.md)；当前GCL术语约定：[GCL术语与研究内容全面复审](../W005_E_GCL_TERMINOLOGY_AND_CONTENT_AUDIT_2026-11-29.md)。E主要研究群体/成员关系、不同粒度对象和跨层/跨来源表示如何参与节点学习；F主要研究多个任务如何分配职责、共享参数、协调梯度、安排训练过程并影响最终读出。E1–E5是前期论文覆盖关联组；E分支内部A–D是S3.4发展观察入口；W005总协调R2中的A–D属于阶段0前的历史跨方向入口，现已归档，不是当前专题或执行入口。三套编号不能互换；E内部入口B（节点—群体代表比较）也不是W005-B负样本学习子工作。

**术语说明：** 本目录中的“多成员参与学习”是对逐成员比较、成员聚合、集合比较、成员匹配和成员分配向量比较等机制的统称，不表示所有成员都被设为正样本；“多粒度对象”与“跨层表示”分开；“多尺度”与“层次化”也不互换；每个任务的真实节点负样本、腐化负对象和群体/子图负对象分别记录。具体规则见[GCL术语与研究内容全面复审](../W005_E_GCL_TERMINOLOGY_AND_CONTENT_AUDIT_2026-11-29.md)。

主题二第一轮：[多个成员如何参与节点表示学习](../W005_E_S3_2_THEME2_MEMBER_COLEARNING_R1_2026-11-28.md)；第二轮：[成员差异、成员贡献与集合内部关系](../W005_E_S3_2_THEME2_MEMBER_DIFFERENCES_CONTRIBUTION_AND_INTERNAL_RELATIONS_R2_2026-11-28.md)。主题三第一轮：[群体关系怎样改变节点正负样本学习](../W005_E_S3_2_THEME3_GROUP_RELATIONS_IN_NODE_CONTRAST_R1_2026-11-28.md)。主题三第二轮：[群体关系与其他真实节点负样本怎样共同作用](../W005_E_S3_2_THEME3_GROUP_NEGATIVE_INTERACTION_R2_2026-11-28.md)。主题四第一轮：[不同粒度对象、跨层表示与最终节点读出怎样影响节点表示](../W005_E_S3_2_THEME4_MULTIGRANULAR_TASKS_AND_NODE_READOUT_R1_2026-11-28.md)；第二轮：[多粒度对象与跨层表示的梯度路径、最终读出与作者消融](../W005_E_S3_2_THEME4_GRADIENT_READOUT_ABLATION_R2_2026-11-28.md)。主题四两轮完成。S3.3第一轮：[作者实验与Suitable历史证据对照](../W005_E_S3_3_AUTHOR_AND_SUITABLE_EVIDENCE_MAP_R1_2026-11-28.md)。S3.3第二轮：[作者消融归因复核与Suitable历史结果逐项映射](../W005_E_S3_3_AUTHOR_ABLATION_ATTRIBUTION_AND_PROJECT_MAPPING_R2_2026-11-28.md)。S3.4整体综合：[E方向整体综合与发展入口](../W005_E_STAGE3_SYNTHESIS_2026-11-28.md)。E方向阶段3已完成，其纯文献资产和作者证据已纳入W005阶段1总体认识；W005阶段1已于2026-11-30通过验收并正式关闭。

统一规范：[W005_METHOD_ASSET_GUIDE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/W005_METHOD_ASSET_GUIDE.md)。当前E1–E5、R1–R13及E14-M1–M12相关研究资产均已登记；E14-M11为专题覆盖复查，E14-M12完成E2/E4定向补强。每篇论文保留唯一主文档；跨分支复用入口只链接原主文档，不重复计入本地文件数。

| 主文档 | 证据状态及关联组 |
|---|---|
| [gCooL](gCooL.md) | E1；原文/核心代码已核，类数及评估适配边界 |
| [HomoGCL](HomoGCL.md) | E1；原文/主代码已核；论文2σ²方差公式与代码sigma分母差异已分列，完整选参待核 |
| [CSGCL](CSGCL.md) | E1；历史原文/固定代码已核，本轮原文直开受限 |
| [GSC](GSC.md) | E2/E14-M4复用；全文与转导代码机制已核；子图对比而非传统节点负，测试选checkpoint/代码范围边界见主文档 |
| [FOSSIL](FOSSIL.md) | E2；原文/主模型、损失、训练、评估代码已核，实际融合梯度/FGWD及测试评估边界 |
| [S3-CL](S3_CL.md) | E4；正式原文核心机制/公开主代码已核，主脚本不对应完整论文机制；R28补核其真实节点负样本按不同DPMM伪原型筛选，兼有未知K与node-prototype语义对比 |
| [DCMSL](DCMSL.md) | E1/E3/E4；部分已核：出版社预览及公开端到端节点分类代码，全文/消融/预计算来源待核；F并行重复资产待总协调确认归属 |
| [DPCAC](DPCAC.md) | E3；部分已核：正式预览及公开主训练/群体形成/损失/评价代码，原文全文与消融缺失 |
| [IGCL-CS](IGCL_CS.md) | E3；核心原文及中型同配主代码已核；另核出EMA更新方向与论文相反、损失广播/评价差异；无传统真实节点负，邻近参照 |
| [SUBG-CON](SUBG_CON.md) | E1/R5；原文与固定Planetoid代码已核，margin/采样/读出差异；缺传统节点负，邻近参照 |
| [LS-GCL](LS_GCL.md) | E1/R5；复用并补核v1正文/消融，正式全文、代码、实际loss方向及冻结读出待核 |
| [MCGRL](MCGRL.md) | E1/E3/E4/R5；2026正式原文与消融已核，保留真实节点负但预训练用真实类数，代码/附录/聚合待核 |
| [HPoolGCL](HPoolGCL.md) | E3/R6；正式原文/公开主训练及损失已核，自定义池化文件缺失、评分梯度/评价边界；缺完整传统实例负 |
| [HCL](HCL.md) | E3/R6；正式原文与消融已核，代码及具体读出待核，腐化负邻近参照 |
| [MTGCL](MTGCL.md) | E3/E1/R6；历史机制补核正式原文与作者实验，保留真实跨视图负，树边/代码及读出待核 |
| [G-Zoom（F分支共享资产）](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/G_Zoom.md) | E4/R21复用；micro真实node-node负＋meso node-neighborhood＋macro node-sampled-subgraph；仅micro用真实节点负，其他两项用腐化目标节点；linear node classification，严格冻结/测试选择细节待核 |
| [LCN](LCN.md) | E4/R7；历史机制及正式原文、普通/Wide主代码补核，Wide恒真条件与评价重复边界 |
| [Str-GCL](Str_GCL.md) | E4/R7；原文、主代码/规则/实际读出已核，整体匹配与节点对应区别 |
| [ASP-adaptive](ASP_adaptive.md) | E4/R7/R13；正式正文文字镜像及固定主要代码已核，原PDF精确消融图值待核，评价/任务权重差异 |
| [TriCL](TriCL.md) | E5/R8；正式原文及固定主代码补核，原生超图三类任务/实际负置换，邻近参照 |
| [H²CL](H2CL.md) | E5/R8；历史完整主代码及本轮关键核验，正式摘要，全文/数值消融未得，超图邻近参照 |
| [PASCAL](PASCAL.md) | E5/E2/R8；普通图正式原文和作者实验已核，真实节点负保留，源码及严格评价待核 |
| [N2N](N2N.md) | E1/E2/R9；会议/期刊含负版与URL/JL区分，原文及旧代码补核，真实类数不合规，预印本消融 |
| [NCLA](NCLA.md) | E2/R9；普通图多头邻居对比，原文及固定主代码/消融已核，改变实例负关系边界 |
| [AFECL](AFECL.md) | AAAI2025；单视图边—边对比，边表示由端点节点表示拼接，line graph中共享端点的边作正向比较、其他边作负；论文及作者代码静态核查，未保留独立传统节点级InfoNCE；代码line-graph分母覆盖全部采样边，较论文Eq.(6)按端点枚举的候选范围更广，且测试集参与checkpoint选择 |
| [Bayes-MIL](Bayes_MIL.md) | E14-M8；ICLR2023正式全文；概率化实例attention、model/data uncertainty分解、bag标签条件SDPR与空间CRF；跨域弱监督MIL，不是无监督GCL |
| [QARe](QARe.md) | E2/R9；跨域视觉集合正则，原文/实际SimCLR及线性评价已核，非GCL实证 |
| [StructComp](StructComp.md) | E3/R10；ICLR2024原文/GRACE固定代码已核；社区替代真实节点实例、原图推理与评价边界 |
| [DKGCCL](DKGCCL.md) | E1/E3/R10；AAAI2026原文/扩展附录与同配主代码；个体群体核实际贡献、类数选参/蒸馏/test边界，非传统实例任务 |
| [CL-GCL](CL_GCL.md) | E1/E3/R10；ICML2026摘要＋固定同名公开实现部分核；全文与作者最终版本待核，标量权重退化及社区负 |

| [CDLG](CDLG.md) | E4/R11；IEEE CYBER2023题录、预印本及固定32b1c1f代码；实际通道负累加差异，正式PDF/独立目标证据边界 |
| [SMDGCL](SMDGCL.md) | E4/R11；软件学报2026正式全文及消融；各通道共享匹配关系、真实负变化、GCLPS错引；源码/冻结待核 |
| [DGCL（图级）](DGCL_graph.md) | E4/R11；NeurIPS2021原文及作者消融；实例条件因素学习，图级邻近资产非合规节点任务，代码待核 |

| [CTAug](CTAug.md) | E5/R12；WWW2024原文HTML与固定节点主代码；真实节点负保持、GRACE uniform绕过权重及test选择边界 |
| [InfoMotif](InfoMotif.md) | E5/R12；ICDM2020/KAIS2022邻近半监督，期刊正文与会议代码核查，类型/成员摘要及权重梯度差异 |
| [ROSEN](ROSEN.md) | E2/E5/R12；WWW2024原文及关键截图，ego整体关系与实际局部正负，真类数搜索及源码/读出缺口 |

| [ASP2023](ASP_2023.md) | E4/R13；AAAI2023原文/固定代码，三项节点级实例对比、两模块协调、实际读出及消融边界 |
| [AMPGCL](AMPGCL.md) | E4/R13；2024正式HTML及固定代码，三任务及关系重叠辅助、MSE广播和测试选择边界 |
| [CAMEL](CAMEL.md) | E2/E4/R13；IJCAI2025原生多视图邻近，主文核心已核；实际负、附录/源码和最终读出边界 |

| [Community-CL](Community_CL.md) | E14-M1；Entropy2023正式全文、成员分配列对比；社区检测/真实类数/重构边界，非直接合规节点方法 |
| [MUSE](MUSE.md) | E14-M1/F；CIKM2023题录+预印本原文、三项节点级实例对比及融合控制器，与FOSSIL实际引用和比较；正式全文/源码待核 |

| [GGD](GGD.md) | E14-M2；NeurIPS2022正式全文及官方citation代码；原/腐化来源组BCE，不是语义成员集合，无真实节点负 |
| [DGD](DGD.md) | E14-M2；Neurocomputing2024摘要/引言部分核；partial corruption、多hop及BCE组判别，loss/代码/读出待核 |

| [CAG](CAG.md) | E14-M6；IEEE摘要/引言；MCTS Community Subgraph Explorer筛选稠密代表子图以增强全局特征；contrastive loss对象、负池、训练/读出未核；与CAP同团队关联，非独立验证 |
| [CCCL](CCCL.md) | E14-M6；Neural Networks 2026正式预览；edge-dropped节点图与coarsened社区图跨视图对比；预定义社区、社区价值回归；配对/负池/代码未核 |
| [GraphAD-CMCL](GraphAD_CMCL.md) | E14-M6；ESWA 2026摘要/引言；node-community与node–graph-level summary双层目标，synthetic anomalies为负；异常检测，真实节点负池/公式/代码未核 |
| [CAGCL](CAGCL.md) | E14-M6；CIKM2025正式摘要＋作者代码静态核查；同社区真实节点正、异社区真实节点负及社区消息增强；监督bot检测、K=2类别数依赖、test-max seed边界 |
| [FCGL](FCGL.md) | E14-M7；Chaos, Solitons & Fractals 2026正式摘要/引言/框架片段；模糊成员矩阵、fuzzy Jaccard加权对比、成员感知增强和多任务；负池/K/代码/冻结读出未核，重叠社区检测任务 |
| [Mazi](Mazi.md) | E14-M7；ECML-PKDD 2022全文核心目标/算法/实验；跨层parent表示、模块度与Skip-gram联合，细到粗/粗到细交替更新；非GCL、无属性输入、同层硬划分 |
| [CL-OND](CL_OND.md) | E14-M7；Neurocomputing 2025正式全文Eq1–13及消融；相邻快照多正样本邻居对比、非邻居真实节点负；动态非重叠社区、类别数依赖、非冻结线性 |
| [SR-SPG](SR_SPG.md) | S3.2主题一；Neural Networks 2026；EMA原型引导与时间平滑自训练目标；仅摘要/预览级，负池、K、代码和冻结读出待核 |
| [SPGCL](SPGCL.md) | E14-M8；ICML2026全文及作者同配代码静态核查；Dirichlet energy分工与低能量特征引导邻边Bernoulli正样本，其他真实节点为负；论文冻结线性/无类别数，代码评价与论文有差异；pair-level质量，非群体成员可靠性 |
| [CAP](CAP.md) | E14-M5；Pattern Recognition 2026作者预印本核心机制/算法/消融已核；社区代表子图筛选节点正样本、异社区真实节点负；无标签预训练，但下游监督微调、非冻结线性；Eq8/anchor记号及代码待核 |
| [MLGCL](MLGCL.md) | E14-M3；Neurocomputing2024正式题录/2021预印本全文，节点真实负＋图级腐化负联合；Eq4公式疑点/代码待核 |
| [MSSGCL](MSSGCL.md) | E14-M3；IJCAI2023正式全文，图级local/global子图三种不同关系任务，非节点级直接方法 |
| [GL-GCL（复用历史机制报告）](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/PHASE3_A_GLGCL_MECHANISM_REVIEW_2026-11-26.md) | E14-M9复用；Physica A 2025预览及LS-GCL v1发展脉络已在历史报告核查；不重复建立副本。全文/负池/冻结读出仍未核 |
| [AUAR](AUAR.md) | E14-M10；WSDM2024正文机制/公式/实验已核，复用main历史C1-068；K-means初始化可学习centroids、软P/硬Q，Q控制低/高频信号混合；Eq17 all-node denominator含真实节点负；C数、KL总目标角色、Eq16符号及冻结读出待核，无作者代码 |
| [DCL-GFD](DCL_GFD.md) | E14-M9；AAAI2025正式全文Eq2–13/实验；node-subgraph cosine异常倾向＋部分标签contrastive，驱动benign/fraud两路邻居聚合；部分监督fraud detection，不是无监督节点GCL，标签/CE直接参与 |
| [SAMCL](SAMCL.md) | E14-M9；IEEE TNNLS2025摘要＋论文链接代码静态核查；非对齐子图EMD/Sinkhorn、节点—子图判别及masked reconstruction；GAD任务，子图负而非完整节点负，重构核心，代码存在梯度/负筛选疑点，未运行 |
| [GCLPS](GCLPS.md) | E14-M9；Applied Soft Computing2026出版社摘要/方法片段；原图一跳邻居与k-hop子图核语义正样本取交集，剩余节点对为负；node-node目标而非subgraph contrast，全文/分母/类数/冻结读出/代码未核 |
| [CGKS](CGKS.md) | E14-M9；KDD2023官方会议/作者摘要；graph pyramid、拓扑感知coarsening扩展Laplacian Eigenmaps、粗图视图pairwise synergy；ACM全文/代码、任务单位、节点负池及读出未核 |
| [Injective Multi-Scale GCL](Injective_MultiScale_GCL.md) | E14-M9；TKDE2024 IEEE摘要；injective node augmentation、node-induced subgraphs、subgraph/node/graph三粒度目标；全文、公式、负池、代码及冻结读出未核 |
| [M3SGCL](M3SGCL.md) | E14-M3/M4；正式摘要/引言及部分章节；high-order/global subgraph、online-target多路径；负池/采样/冻结读出未核；补MERIT/MPGCL引用链 |
| [GCL-CCSE](GCL_CCSE.md) | E14-M3/M4；官方题录/作者页＋二手摘要；community partition与subgraph sampling线索；全文、目标组织和负池未核 |
| [MEDC](MEDC.md) | E14-M3/M4；Springer正式摘要/参考文献；Siamese＋deep clustering引导节点正负选择；引用MERIT/GDCL，正文/负池/类数/读出未核 |
| [SLGGCL](SLGGCL.md) | E14-M3；EAAI2025摘要/引言，local subgraph+global diffusion的node分类邻近，公式/负池待核 |
| [MERIT（F分支共享）](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MERIT.md) | E14-M3复用；IJCAI2021节点级cross-network/cross-view，真实异节点负保留；F已有唯一主文档，不重复计数 |



## E14-M8跨分支复用入口（不重复建档）
- **HEATS（CVPR2024）**：复用[W001重叠成员关系研究§3.1](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/W001_OVERLAPPING_MEMBER_RELATION_DEVELOPMENT_2026-11-27.md)及[正式全文](https://openaccess.thecvf.com/content/CVPR2024/papers/Zhuo_Improving_Graph_Contrastive_Learning_via_Adaptive_Positive_Sampling_CVPR_2024_paper.pdf)：全局自表达块矩阵、样本特异噪声E、交替更新；k搜索上界依赖真实类别数。
- **GPS（TNNLS2025）、ASFS（Array2026）**：复用[main关系组织比较报告§3.2–3.4](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/PHASE2_RELATION_ORGANIZATION_COMPARISON_2026-11-25.md)：GPS多指标counterpart选择、ASFS属性/结构/深度聚类自校正；目前均为摘要级，细节待核。
- **HiTCo-GCL、HSAN、UGCL、ProGCL、B²-Sampling**：复用[B分支方法文档](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/README.md)，用于区分结构代表性、pair hardness、负不确定性和负可靠度，不重复建立E副本。
- **UAMIPL（Neurocomputing 2026）**：摘要级线索，global Bayesian uncertainty＋local evidential uncertainty校准attention；弱监督multi-instance partial-label任务，全文/代码未核。
- **E2-MIL（Medical Image Analysis 2024）**：摘要/Highlights线索，instance-level uncertainty用于过滤attention产生的噪声伪标签；WSI监督任务，未建立完整方法文档。


关联研究：[E-R1固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/490b7a23ce5b8d7c249db54214ee350e0c05ae48/research/W005_E_R1_NODE_GROUP_COLEARNING_2026-11-28.md)。与F的共同/个体学习共享gCooL主文档；其他B/F资产从总指南查找。[E-R2固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/ee5f5ecf7e62405d048f26adf8c4a34811a243d3/research/W005_E_R2_SUBGRAPH_MEMBER_COLEARNING_2026-11-28.md)。历史N2N作为对照直接调用[旧机制比较§2](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/direction-2/research/phase2/direction-2/MECHANISM_COMPARISON.md)与[群体关系报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/direction-2/research/phase2/direction-2/GROUP_RELATION_REVIEW.md)，历史机制在R9补核并归入[N2N主文档](N2N.md)，保留实际旧代码类数及期刊复现边界。[E-R3固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/1b29333358475c2c722184c2b57bcc385ef34c3f/research/W005_E_R3_MULTILEVEL_REPRESENTATION_2026-11-28.md)。跨分支复用[F的FB-GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/FB_GCL.md)及[H/Z项目资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/HZ_project_asset.md)，不重复建档。EA-MGCL、MGRD/GL-GCL原文缺口沿用历史，LS-GCL v1符号与读出待核，未据摘要建空档。[E-R4固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/cd25727bb58f38003dc5a0ed8a249e1112ecbd07/research/W005_E_R4_GROUP_FORMATION_AND_LEARNING_2026-11-28.md)；复用[F的STAR主文档](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/STAR.md)（少样本评价边界）。DCMSL在F并行建档，待总协调合并唯一入口及互补证据，不重复计数。本分支9份方法主文档，证据状态不一，其他共享方法单列。用户反馈后暂缓E方向内综合，继续扩展关联成熟方法；下一项为R5节点、局部群体和更大范围结构学习。扩展入口、候选证据状态和接续见[STATE](../STATE.md)，不批量创建未经研究的主文档。当前9篇数量不是覆盖充分标准。

[E-R5固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/10f676b80701ae6bec356ff12db9bc1915f7477f/research/W005_E_R5_LOCAL_GLOBAL_MULTIGRANULAR_LEARNING_2026-11-28.md)：三篇新主文档（LS-GCL复用历史核查），本分支现有12份主文档，证据层级不一。§4另记近期和既有待核线索，非已精读成果。R6进一步研究多尺度/层次结构与成员关系，其他入口保持开放；不自动转正式综合。

[E-R6固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/eb0fbe0755f47fe009c537aef8912ebfe29d7eed/research/W005_E_R6_HIERARCHICAL_MULTISCALE_LEARNING_2026-11-28.md)：新增3份方法资产（MTGCL复用历史核查），当前15份，证据状态不一。结构熵编码树GCL等仍待全文；F的ASPECT/MHGCL-HA等直接复用。下一项R7不同编码层的学习职责，继续拓展，不转正式综合。

[E-R7固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/dd9750a30554f790eefbf47c6016ecc49b44ad06/research/W005_E_R7_REPRESENTATION_LAYER_LEARNING_2026-11-28.md)：新增3份主文档（均利用历史机制，定向补核，不等同3篇新发现），累计18份。共享F的[MUL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MUL.md)、ASPECT、MHGCL-HA、FB-GCL/HZ，避免重复。CGKS等新增待核线索见R7§5；下一项R8高阶成员关系与跨粒度交互，继续拓展，不自动转正式综合。

[E-R8固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/629227916034719d4cd34463e43b29f62fe06013/research/W005_E_R8_HIGH_ORDER_MEMBER_RELATIONS_2026-11-28.md)：新增3份主文档（TriCL/H²CL复用历史证据并补核，PASCAL新核原文），累计21份；超图任务不算普通图直接证据。扩展GCHL、DualCL、HyperDepth、HyperCFN等边界线索见§5；下一项R9回普通图节点—邻域与集合关系学习，不进入正式综合。

[E-R9固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/9bcfb6430d1928db2c0de5d3b6e382653ecfae2b/research/W005_E_R9_NEIGHBOR_SET_RELATION_LEARNING_2026-11-28.md)：新增N2N、NCLA、QARe三份主文档，累计24份（23份图方法资产与1份跨域视觉资产，非全部合规基线）。F近期LCN/Str-GCL并行重复（另有DCMSL）待总协调确认唯一主文档，不覆盖其他分支。下一项R10群体层次与跨尺度共同学习，暂不正式综合。

[E-R10固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/26324d1c01f1124433c7bc7b352f8e4182d4406e/research/W005_E_R10_NODE_GROUP_GRANULARITY_LEARNING_2026-11-28.md)：StructComp、DKGCCL、CL-GCL三份主文档，累计27份（26图相关＋1跨域视觉）。CGKS/结构熵编码树/TKDE多尺度注入原文仍受限；实际为节点—群体双粒度研究而非完整嵌套层次覆盖。两篇全文/主代码及一篇摘要/公开同名实现部分核，均非严格任务底座。下一轮R11潜在语义因素与多表示分工；继续拓宽，暂不正式综合。


[E-R11固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/4ad4dc3013ed42ccf81efc2319bd406bbf65dc41/research/W005_E_R11_LATENT_FACTORS_AND_REPRESENTATION_ROLES_2026-11-28.md)：CDLG、SMDGCL、DGCL图级新增3份主文档，累计30份（含图级/超图邻近、跨域QARe及部分核查，非全合规）。复用F的ASPECT/COIN/E²GCL及旧MGRD，MGRD原文仍未得。下一项R12结构模式形成的成员群体和实际学习任务，保持开放，暂不正式综合。


[E-R12固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/2987026ae7e27be7a41357c32a25d148d444d42a/research/W005_E_R12_STRUCTURAL_PATTERNS_AND_MEMBER_TASKS_2026-11-28.md)：新增CTAug、InfoMotif、ROSEN，累计33份主文档（含半监督/图级/超图/跨域邻近及部分核查）。GCHL/MHGCL正文未得，保留入口。F近期CDLG重复归属待总体协调。R13跨来源表示与关系学习的协调，暂不正式综合。


[E-R13固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/af13837ad0e3a03b6f1348ae0f7d6f3f44c52d62/research/W005_E_R13_CROSS_SOURCE_REPRESENTATION_COORDINATION_2026-11-28.md)：新增ASP2023、AMPGCL、CAMEL三份，补核ASP-adaptive2025正文；累计36份主文档（非全部合规）。GCLPS/LineGCL全文机制仍待核。下一项R14群体语义形成与个体区别协同；继续拓展，暂不正式综合。

### R13 后专项覆盖审查（2026-11-28）

[六专题覆盖审查报告（初版固定版本）](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/9f2ba70fb86d3b8d0a21a65e950d251c6f9be10d/research/W005_E_TOPIC_COVERAGE_AUDIT_2026-11-28.md)。本段仅保留R13后首次六专题审查的历史基线（当时36份文档、下一项E14-M1），不代表当前进度；E14-M1至E14-M4的后续补充见下方各轮报告，当前下一项E14-M5。


[E14-M1固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/fdde416c8744c91e8451ad6d29b0fbbce21a8f57/research/W005_E14_M1_MEMBER_GROUP_RELATION_LEARNING_2026-11-28.md)：第14轮，新增Community-CL、MUSE，累计38份；GSCL v3与F的RELGCL实际方法与主要作者结果高度重合，不新增独立主文档，早期采样证据见报告§2待F吸收。B/C专项部分完成，下一项E14-M2继续直接节点方法补强，不提前正式综合。


[E14-M2固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/0b25b78f4eed7a35c22ed47cc8644d797a281479/research/W005_E14_M2_GROUP_DISCRIMINATION_AND_MEMBER_SET_LEARNING_2026-11-28.md)：第15轮，新增GGD完整及DGD部分两份主文档，累计40份（含邻近及部分核查，非全部合规）。GA-GGD摘要/引言作为GGD后续；M3SGCL摘要/引言及部分章节、GCL-CCSE题录和页码补核，完整方法未得。明确区分来源组判别与真实语义成员群体比较。下一项E14-M3继续核多尺度子图成员任务和community-subgraph联合方法，E14专项未完成。


[E14-M3固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/3e712637e809d674dce83a005034248ca0cd0796/research/W005_E14_M3_MULTISCALE_SUBGRAPH_AND_COMMUNITY_METHODS_2026-11-28.md)：新增MLGCL、MSSGCL、M3SGCL、GCL-CCSE、MEDC、SLGGCL六份主文档；复用F分支MERIT。累计46份方法主文档，非全部合规。E14-M4已对MEDC/GCL-CCSE/M3SGCL进行证据补强，详见下方固定报告。


[E14-M4固定报告](../W005_E14_M4_COMMUNITY_GUIDED_NODE_SELECTION_AND_SUBGRAPH_CONTRAST_2026-11-28.md)：第17轮，更新MEDC/GCL-CCSE/M3SGCL及复用GSC，交叉核查MERIT/MPGCL/GDCL。三篇目标论文仍未取得完整正文/代码；GSC为子图级对比但不保留传统节点负。46份方法文档不变，E14-M5继续沿子图引用链拓展，不进入正式综合。


[E14-M5固定报告](../W005_E14_M5_SUBGRAPH_ROLES_AND_COMMUNITY_GUIDED_NODE_CONTRAST_2026-11-28.md)：第18轮，核查Graph-CoRe、SaaN 2L-GRL、SOLA-GCL的子图角色，新增CAP主文档并复用B/E/F已有资产。CAP是社区引导节点级真实正负采样方法，但下游监督微调、非冻结线性；三篇原定论文均非严格直接方法。CAG/CCCL/GraphAD-CMCL列为下一轮新入口。当前47份文档，不进入正式综合。


[E14-M6固定报告](../W005_E14_M6_CROSS_LEVEL_COMMUNITY_CONTRAST_AND_COMMUNITY_AWARE_GCL_2026-11-28.md)：第19轮，新增CAG、CCCL、GraphAD-CMCL、CAGCL四份方法主文档。区分MCTS代表子图、跨层社区图视图、节点—社区/全图双目标及社区引导真实节点正负组织；所有任务边界和证据等级见报告。当前51份文档，不进入正式综合；下一项E14-M7拓展成员可靠性、重叠/层次群体及多群体共同学习。


[E14-M7固定报告](../W005_E14_M7_OVERLAPPING_HIERARCHICAL_AND_NONALIGNED_GROUP_LEARNING_2026-11-28.md)：第20轮，新增FCGL、Mazi、CL-OND三份主文档，分别覆盖同层模糊重叠成员、跨层嵌套硬社区、动态快照非对齐多正样本。成员可靠性不等于模糊归属度；当前仍缺少直接估计成员质量并用于静态节点级GCL的完整合规方法。当前54份文档，不进入正式综合；下一项E14-M8聚焦成员可靠性。


[E14-M8固定报告](../W005_E14_M8_MEMBER_RELIABILITY_AND_POSITIVE_SAMPLE_QUALITY_2026-11-28.md)：第21–22轮，新增SPGCL（ICML2026节点级GCL）与Bayes-MIL（ICLR2023跨域实例不确定性）两份主文档；复用HEATS/GPS/ASFS及B分支负关系方法。明确pair质量、成员贡献可靠性、结构代表性、pair困难度与负不确定性的边界。UAMIPL为摘要级近邻。当前56份文档，E14-M8两轮完成但方向覆盖仍部分完成；下一项E14-M9转向多个真实成员如何共同形成群体表示与判别任务。


[E14-M9第一轮固定报告](../W005_E14_M9_CROSS_GRANULARITY_NODE_SUBGRAPH_GRAPH_LEARNING_2026-11-28.md)：复用GL-GCL历史机制报告，新增CGKS、TKDE Injective Multi-Scale GCL两份部分核查主文档，分别覆盖两层图视图中的node/node-subgraph/subgraph-subgraph任务、粗化图金字塔跨尺度view-to-view synergy、injective节点增强下的三粒度任务。GSCL/RELGCL已由E14-M1研究，本轮不重复。两篇新增方法的完整负池/冻结读出均未核；GL-GCL缺口沿用历史报告，当前仅为机制入口。累计58份主文档，E14-M9第一轮部分完成；下一轮优先补新来源与普通同配属性图直接证据。


[E14-M9第二轮固定报告](../W005_E14_M9_SECOND_ROUND_SUBGRAPH_ALIGNMENT_AND_KERNEL_GUIDED_POSITIVES_2026-11-28.md)：新增SAMCL（GAD邻近，EMD对齐非对齐子图并做节点—子图任务）与GCLPS（子图核仅用于node-node正样本筛选）两份方法主文档；补充ArieL图实例级目标边界。当前60份方法文档，M9两轮均部分完成，仍未进入正式方向综合。


[E14-M9第三轮固定报告](../W005_E14_M9_THIRD_ROUND_NODE_SUBGRAPH_GUIDED_NEIGHBOR_GROUPING_2026-11-28.md)：新增DCL-GFD（AAAI2025）完整原文资产，补充node-subgraph关系作为邻居角色评分并改变消息聚合的实例；任务为部分监督fraud detection，不能当作无监督GCL。M9三轮局部研究后，下一项E14-M10转向群体形成与节点表示反馈，M9缺口保留。


[E14-M10第一轮固定报告](../W005_E14_M10_R1_CLUSTER_ASSIGNMENT_NODE_REPRESENTATION_FEEDBACK_2026-11-28.md)：新增AUAR独立主文档，复用main历史C1-068；与gCooL/HomoGCL/DPCAC/MCGRL比较群体分配和节点表示反馈。M10第一轮部分完成，下一轮转向CEGCL等群体形成—节点表示协同方法。

| [CueGCL（v2；v1题名 CEGCL）](CueGCL.md) | E14-M10第二轮；arXiv:2311.11073v2；medoid伪监督＋DEC式聚类空间对齐＋节点级对比；正文公式/作者代码/K设定/冻结线性协议未核，部分机制来自架构图及二手说明 |
| [MGDRL](MGDRL.md) | E14-M12第一轮；ICLR 2026匿名审稿稿；三视图解耦＋模糊成员聚合＋node-subgraph/subgraph-subgraph对比；有非成员真实节点负与冻结LR评价，但无独立node-node InfoNCE；子图重叠图定义待澄清，无作者代码 |
| [GLPACO](GLPACO.md) | E14-M12第三轮；ESWA2026出版社摘要；多通道子图扰动、三通道表示、local/global提取、自适应loss calibration、linear-probe节点分类；正文/负池/K/冻结协议/代码未核 |
