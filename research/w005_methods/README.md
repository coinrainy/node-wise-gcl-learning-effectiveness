# F：学习任务与训练组织单篇论文资产

本目录保存不同学习对象、表示来源和训练组织相关的单篇 GCL 论文文档。它是论文知识库，不是当前研究路线、用户兴趣排序或候选清单。

- 当前活跃研究入口：[W005总体研究](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/phase2/w005-open-gcl)
- 项目目标与约束：[main RESEARCH_TOPIC](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/RESEARCH_TOPIC.md)
- 当前分支状态：[STATE](../STATE.md)

文档可能涉及不同任务、图级/超图/异构图、监督或跨领域研究，证据深度也不相同。收录不代表符合项目全部要求。论文事实、作者实现、作者实验和研究者分析应分别判断。文档中的“研究价值”“可发展方向”“后续建议”等属于形成当时的研究者分析，不是当前研究指令、用户偏好或创新限制；当前研究方向以 main 和 W005 最新状态及用户反馈为准。


## 资料使用分层（请先阅读）

- **直接方法证据：** 优先查阅明确属于无监督节点级GCL、且能核实训练目标与冻结节点表示的论文。即使是这类论文，也要按单篇文档的证据状态判断，不能默认全部合规。
- **邻近方法：** 图级、超图、异构图、监督/半监督、异配图、重建/预测、跨领域方法，可用于理解某种学习思想或方法边界；不能直接当作本项目可用底座或项目效果证据。
- **不完整线索：** 仅摘要、出版社预览、二手资料或部分代码的条目，只能作为检索入口。不得据此补造完整损失、梯度路径或最终读出。
- **历史分析：** 单篇文档中的研究价值、可发展方向和后续建议是当时的研究者判断，不是当前路线或候选。当前研究以W005 STATE和用户最新要求为准。
- **收录不等于认可：** 论文数量、文档篇幅、代码静态核查均不等于复现，也不意味着论文适合本项目。

## 单篇论文文档

共 85 份。

| 论文/方法 | 内容摘要与证据提示 |
|---|---|
| [AdaGCL+](AdaGCL_Plus.md) | TPAMI2025；正式摘要与作者SAINT/Cluster-GCN代码已核，完整正文未取得 ／ 动态调整增强率，但代码用真实标签构造正负mask并优化分类CE，属于监督方法，不是无监督任务调度 |
| [AlignGate v3](AlignGate_v3.md) | arXiv:2604.01878v3（2026-11-26）；完整方法与作者实验已核，代码未核；重点是通道InfoNCE与alignment-only门控的梯度分工 |
| [Architecture Matters](Architecture_Matters.md) | 正式原文、GRACE核心代码/配置/评估已核，真实类数初始化与消融配置边界 |
| [ASPECT v2](ASPECT.md) | 2026预印本v2；保留版本历史与原文机制，不能代表最新v3 |
| [AutoSSL](AutoSSL.md) | ICLR2022正式全文与固定a136cfdd代码；全局伪同配代理任务权重搜索，非传统节点身份负GCL |
| [C-AFGCL](C_AFGCL.md) | 正式出版页摘要/引言/框架片段；局部邻居正/真实节点负、全局传播补全、属性重建；全文公式/代码/冻结读出待核 |
| [C2F](C2F.md) | 比较要求；TNNLS正式题录、作者稿完整核心及消融已核；正式全文、Eq12方向/梯度及代码待核 |
| [CaliGCL](CaliGCL.md) | 原文核心机制、节点结果及消融已核；代码ZIP无法读取，公式歧义待核 |
| [CDLG](CDLG.md) | 预印本全文、32b1c1f7主代码；真实节点与通道两负任务、BCE与原文公式差异、置换自身及冻结协议边界 |
| [CGWD](CGWD_KBS2026.md) | KBS2026；出版社方法片段和作者代码静态核查 ／ node-level same-node positive/other-cluster centroid negatives + cluster-level centroid contrast；无传统节点负；K预设；代码high-confidence index疑似只选一个节点 |
| [COIN](COIN.md) | 多模块职责；正式全文及部分固定代码已核，实际梯度detach/缺失类/真实类数输入及test选参疑点，作者表待核 |
| [Contrast-Reg](Contrast_Reg.md) | 辅助判别；TMLR正式全文及作者消融已核，官方实现、具体基础方法集成和选参待核 |
| [ControlG](ControlG.md) | 任务时间分配；ICML2026正式题录与作者稿全文/消融已核；最终正式版、代码未核，非传统节点身份负GCL |
| [CurGL](CurGL.md) | 正式原文核心任务转换、聚类结果已核；代码、k选择待核；非项目合规源框架 |
| [DCLN](DCLN.md) | TNNLS2024；正式摘要与作者代码已核，完整正文待补 ／ MVGRL式跨视图local-global BCE（Readout/Discriminator组件借自DGI）+ 节点级rank-selected真实节点负样本DCCM + 特征维度DCCM；摘要近常量风险未在DCLN上测量 |
| [DCMSL](DCMSL.md) | 正式预览、核心代码及实际delta配置已核；全文及消融待核；E为补充记录，F为主入口；W005去重索引已明确归属，源分支文档保留互补证据 |
| [DGI](DGI.md) | ICLR2019；完整原文与作者代码 ／ 单一 node-global MI；单图负样本为特征行打乱后的 patch，不是其他真实节点 embedding |
| [DGSI](DGSI.md) | AAAI2023；完整原文，作者代码未取得 ／ global MI + local-neighborhood MI + structural MI；含边预测/重构，不是传统节点负样本方法 |
| [DiGCL](DiGCL.md) | NeurIPS2021；正式全文与作者训练/评价代码已核 ／ 有向图节点身份对比的epoch-level多任务课程；任务仅改变Laplacian perturbation强度，论文/默认代码负池不一致 |
| [DIMP](DIMP.md) | AAAI2022；完整原文与公开实现部分核 ／ 编码器采用互动式、通道差异消息传递；训练目标仍为 DGI 式 node-global，不另设社区任务 |
| [DNGCL](DNGCL.md) | 可检索正文片段/消融/算法，正式全文入口及代码缺口，腐化负邻近 |
| [E²GCL](E2GCL.md) | 代表节点与任务覆盖；正式全文与作者消融，实际负池/权重实现、补充报告待核 |
| [FB-GCL](FB_GCL.md) | 原文/主代码已核，任务适配边界 |
| [G-Zoom](G_Zoom.md) | TNNLS2024；完整原文、作者消融已核，未找到作者官方代码 ／ 单图节点级 micro/meso/macro 三任务；仅 micro 保留真实节点负样本，meso/macro 使用 corruption |
| [GCL-GATH](GCL_GATH.md) | IJMLC2025；正式摘要、Figure1/2和Algorithm1预览；作者仓库仅见ZIP，源码未检查 ／ 拓扑与属性共同选择邻居正样本，边级自适应增强；负池、标签/类数和冻结读出待核 |
| [GCL-LRR](GCL_LRR.md) | 实例/原型/整体约束与读出；UAI题录、arXiv v2及固定公开代码差异已核；正式全文、联合实现及类数待核 |
| [GCN-MLP](GCN_MLP.md) | arXiv:2509.25742v4全文；无增强/无负样本，GCN与MLP对齐；冻结LR结果在同配图较弱，视图互补收益主要面向异配图 |
| [GMI / GMI++](GMI.md) | TPAMI2023；完整原文与 GMI-mean 代码 ／ node-support graph 的细粒度 MI；GMI++用PPMI将全局共现写入局部权重；含结构重构 |
| [GradGCL](GradGCL.md) | 正式全文及节点消融/比较已核，表示梯度可微路径、Eq.19正项及实际代码待核 |
| [GraphECL](GraphECL.md) | 原文/主代码已核，采样等价待核 |
| [GraphLoG](GraphLoG.md) | ICML2021；完整原文与作者代码静态核查 ／ 多图graph-level：graph-instance、节点中心subgraph-instance及层次prototype；不同层次负样本单位不同，不是单图节点级方法 |
| [GraphTCM](GraphTCM.md) | 正式题录及作者稿、代码静态核查，邻近图SSL，组合目标与默认评价差异 |
| [GRASS](GRASS.md) | IJCAI2025；正式全文、理论、实验及作者代码静态核查 ／ node-attribute inclusion/non-inclusion自对比；不是传统node-node负样本 |
| [GTCA](GTCA.md) | AAAI2025正式全文、635898be主代码；两编码器共同判断关系与训练、分块索引/空集合差异、加权冻结读出 |
| [h-GCL](h_GCL.md) | IJMLC2026；正式摘要/引言及算法预览，代码未公开 ／ node/local/global正样本任务，online/target参照；L_OC/L_MI正则公式可见，核心负池和读出待核 |
| [HAGCL](HAGCL.md) | 正式预览和固定403da187转导主代码；全文/作者主表待核，默认高阶边与辅助掩码更新边界 |
| [HALO](HALO_IJAR2026.md) | IJAR2026；出版社摘要/Highlights和作者代码静态核查 ／ assignment差异与instance similarity共同调节节点pair logits；真实节点负仍保留；另有Sinkhorn swapped-assignment consistency；K预设、聚类评价 |
| [HDMI](HDMI.md) | WWW2021；完整原文与作者主要代码已核 ／ 节点—全局、节点—属性、节点—联合对象三种 MI；负样本均由 corruption 构造；HDMI 扩展 multiplex 层融合 |
| [HeGCL](HeGCL.md) | TNNLS2024；摘要及作者 ACM/Molecule 代码已核，完整正文待补 ／ 异构图 outline-node 与 meta-path-node 匹配，负样本为其他真实节点错配；graph-level 是下游读出而非独立 graph contrast |
| [HyperGCL.md](HyperGCL.md) | *HyperGCL: Multi-Modal Graph Contrastive Learning via Learnable Hypergraph Views*（IJCNN 2025） ／ 完整 arXiv 原文 ／ 三项跨视图节点级对比任务；但总目标含真实标签交叉熵，不符合严格无监督约束 |
| [IDEAL](IDEAL.md) | TKDE2024题录摘要与99c4b284转导主代码；共同边二元关系目标，结构重构型邻近，正式全文/消融及PPI待核 |
| [IFM](IFM.md) | 特征学习；跨域，原文及MoCo核心目标已核；统一margin等价分析，公开脚本可运行性与严格评估待核 |
| [InfoGraph](InfoGraph.md) | ICLR2020；完整原文与作者代码已核 ／ 多图 graph-level local-global MI；负样本是 batch 中其他图的 global summary，不是同图其他节点 |
| [LCN](LCN.md) | Neurocomputing2026；正式全文与作者固定代码补核 ／ 同节点浅层—深层为正、两层其他真实节点为负；基础版本无外部图增强，冻结Logistic Regression；代码另有输入属性辅助项和评价划分差异 |
| [Local-GCL](Local_GCL.md) | arXiv:2212.04604v1全文；局部邻居及全节点核近似竞争，非普通身份正；源码、正式发表、核参数及评估待核 |
| [M3P-GCL](M3P_GCL.md) | AAAI2025；正式全文与公开代码静态核查 ／ priority/supporting节点表示与真实节点负；真实标签派生edge homophily决定view role |
| [MASS](MASS.md) | IJCAI2026全文与固定d109bc8a核心代码；真类数、非线性probe及KL实现差异，多标签邻近 |
| [MDGCL_MULTIPLE_DIFFUSION.md](MDGCL_MULTIPLE_DIFFUSION.md) | *Graph Contrastive Learning Framework with Multiple Graph Diffusion Methods*（2024） ／ 出版方完整原文 ／ PPR/Markov 全局扩散进入视图，仍是单一 local-local 节点 InfoNCE；无监督、真实节点负样本、冻结 LR |
| [MERIT](MERIT.md) | IJCAI2021完整原文+迁移后固定f36e9a99核心代码；跨网络及在线真实负，合并分母与论文差异、测试选择边界 |
| [MHGC](MHGC_IPM2025.md) | IPM2025出版社摘要/Highlights及作者代码静态核查 ／ node-node、node-subgraph、subgraph-subgraph三对象任务联合训练；真实类别数K，聚类评价 |
| [MHGCL-HA](MHGCL_HA.md) | 互补能力；正式预览及核心训练/读出代码已核；全文、作者消融待核 |
| [MHVGCL.md](MHVGCL.md) | *Robust Graph Contrastive Learning with Multi-Hop Views for Node Classification*（2025） ／ 摘要/正文片段与后续引用 ／ 多跳视图中的同身份节点对比；全文、代码、精确负池与标签协议待核 |
| [ML²-GCL](ML2_GCL.md) | ICML2025；正式全文、公式、超参数及作者代码静态核查 ／ 单视图、LLE闭式正样本权重、其他真实节点负、冻结LR；直接C5方法 |
| [MLG-CPC](MLG_CPC.md) | IJCAI2023；完整论文、公式、算法、实验与消融已核；未找到作者代码 ／ feature/prototype/cluster三个表示空间分别优化；聚类邻近，真实类别数K、最终cluster assignment，不是直接合规节点GCL |
| [MS-CIA](MS_CIA.md) | -C2；作者摘要/正式题录；子图/图/节点三粒度；二级survey同时列InfoNCE节点实例与JS节点—图判别线索，原文公式/负池/代码/冻结读出待核 |
| [MSCH](MSCH_ASOC2026.md) | ASOC2026；摘要、Highlights、Introduction及框架概述，完整公式/代码未取得 ／ graph-to-node与node-to-node任务，伪簇hard mining，先graph-to-node后加入node-to-node与clustering；负池/K/读出待核 |
| [MUL](MUL.md) | 特征学习；原文框架、跨图真实负及消融已核；图内公式、实际读出/冻结及源码待核 |
| [MUX-GCL](MUX_GCL.md) | Electronics2025；正式全文、消融和作者代码静态核查；代码缺失依赖/配置，默认权重及test-selection存在边界 ／ 最终层与所有中间层跨视图比较；真实节点负样本按拓扑patch affinity软加权；中间层只承担训练职责 |
| [MVGRL](MVGRL.md) | ICML2020；完整原文与作者 node 代码 ／ 双视图对称 local-global MI；node task 负样本来自 corruption；最终节点表示为两视图相加 |
| [MVMI-FT](MVMI_FT.md) | arXiv2021；完整预印本与作者代码 ／ 多视图 local-global、common local-global、重构和差异约束；代码 test-selection 有问题 |
| [NHGMI](NHGMI.md) | Knowledge-Based Systems2024；正式摘要/可检索方法片段与作者模型、样本掩码、训练/评价代码已核；get_hybrid_sim外部依赖缺失 ／ 异构图node-wise样本集合选择；按节点相似度选多正与真实节点负，meta-path/schema inter-intra联合；schema训练分支不进入最终读出，验证代码有test-selection泄漏 |
| [PARETOGNN](PARETOGNN.md) | ICLR2023正式全文与固定e6092b0a代码；每步共享encoder梯度MGDA，五任务中仅MI-NSG有真实节点负，含重建/预测 |
| [POT](POT.md) | 稳定比较；NeurIPS正式全文、固定ad4910b9 GRACE代码及H/Z职责已核；理论下界和公开引文图val/test次序疑点，未复现 |
| [RCLG](RCLG_IJCAI2026.md) | IJCAI2026正式全文与作者链接代码静态核查；代码快照早于正式版 ／ 多尺度local attention与cluster prototype global attention；真实节点InfoNCE，但代码用真类数K并含邻接BCE |
| [RELGCL](RELGCL.md) | 完整原文核心目标/消融已核，官方代码及实际选参待核 |
| [RGC](RGC_MM2023.md) | ACM MM2023正式论文与作者代码静态核查 ／ RL选择有界K，真实node InfoNCE + cluster KL + cluster-state/reward；聚类评价，代码NMI选择best K |
| [RGRL](RGRL.md) | 完整原文/同配图主代码已核，KL方向与代码评价模式边界、项目教师反例 |
| [SAGCL（AAAI2026）](SAGCL_AAAI2026.md) | AAAI2026；正式全文与不完整作者代码静态核查 ／ TAG中NodeMoE逐节点专家融合、FT/FP/LLM阶段任务及shuffle真实节点负 |
| [SCGAT](SCGAT_2026.md) | Chaos, Solitons & Fractals 2026；出版社摘要、Highlights、引言与框架片段；完整公式/作者代码未取得 ／ ICP/ICD节点InfoNCE、节点—社区中心CE、hub正则；K、真实负池与冻结线性读出待核 |
| [SimGRL](SimGRL.md) | 比较要求；正式原文triplet/真实节点采样及实验已核；代码、排除自身、归一及评价待核 |
| [SMHCL](SMHCL.md) | 多跳观察的随机中心比较；原文已核，半监督邻近方法，不计无监督合规证据 |
| [Sp2GCL](Sp2GCL.md) | 原文/既有节点代码已核 |
| [SPAN](SPAN.md) | ICLR2023；完整原文与作者代码 ／ 谱增强视图上的对称 node-global MI；代码负样本来自 corruption，主要贡献是视图增强 |
| [SSD](SSD.md) | TKDE2026正式摘要、公开56e1da63主代码；共享教师学生、真实节点竞争及在线MSE，正式全文/消融和其他入口待核 |
| [STAR](STAR.md) | 原文、核心代码和少样本评价已核，任务适配/读出边界 |
| [Str-GCL](Str_GCL.md) | 训练辅助；作者全文、主要消融、固定GRACE插件代码已核；归一化尺度相消与分布匹配路径、其他插件边界 |
| [SubG-Con](SubG_Con.md) | ICDM2020；完整原文与作者代码 ／ 中心节点—context subgraph 对比；负关系是错配 node-subgraph pair，不是 node-node InfoNCE |
| [SUGAR](SUGAR.md) | WWW2021；完整原文与作者代码已核 ／ graph-level subgraph-global MI，但主任务和 RL reward 使用标签，整体是监督图分类，不能算无监督节点级 GCL |
| [TS](Temperature_Schedules.md) | 跨领域，原文及SimCLR主代码已核；MoCo/评价实现待核 |
| [Topology_Preserving_Hypergraph_GCL.md](Topology_Preserving_Hypergraph_GCL.md) | *Topology-Preserving and Structure-Aware (Hyper)graph Contrastive Learning for Node Classification*（2025） ／ 摘要与附录 A 可读 ／ 图/超图结构视图仍使用单一节点级跨视图对比目标，附加结构敏感项 |
| [UGCL(ICDM2022)](UGCL_2022.md) | 正式题录及作者稿v1、固定训练/读出代码，IEEE最终全文与测试隔离未认证；区别B的UGCL |
| [UGCL（IJCAI2025）](UGCL_IJCAI2025.md) | IJCAI2025；正式全文与公式已核；未找到作者代码 ／ 同一pair uncertainty控制增强边与真实节点负权重；K-means簇数待核 |
| [UGT-GCL](UGT_GCL.md) | TKDE2024；摘要级，未取得全文/作者代码 ／ augmentation-free Graph Transformer、nearest-neighbor正样本、多尺度表示 |
| [USAF-GCL](USAF_GCL.md) | Pattern Recognition2024；摘要级，未取得全文/作者代码 ／ global/local语义视图与pseudo-homology；真实标签含义和负池待核 |
| [WCL](WCL.md) | 跨领域，原文两编码器相对难度及线性结果已核；源码/梯度边界待核 |
