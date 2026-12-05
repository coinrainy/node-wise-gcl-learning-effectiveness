# E：群体、成员与多粒度关系学习论文资产

本目录保存群体、成员及多粒度 GCL 研究相关的单篇论文文档。它是论文知识库，不是当前研究路线、用户兴趣排序或候选清单。**E是文献组织视角，不是严格的方法分类或封闭的技术范围。**

E不只涉及社区划分、聚类中心或群体级损失。相关学习对象还可能来自邻居集合、节点邻域、ego-subgraph、重叠子图、层次结构、超边及其他多个节点共同参与的关系集合。成员可以分别参与比较，也可以共同形成表示、参与集合匹配，或通过不同训练目标影响共享编码器。

群体归属不自动意味着正样本，成员权重不自动等于可靠性，群体整体比较也不等同于成员逐个比较。应核对论文实际的群体来源、成员定义、正负对象、候选范围、损失作用和最终节点表示。

E与B可能交叉：同一方法可以同时涉及群体/成员学习和节点正负比较。需要时应跨分支调用论文，不按存放位置限制方法理解；也不强制把B、E机制组合成一个方法。

- 当前活跃研究入口：[W005总体研究](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/phase2/w005-open-gcl)
- 项目目标与约束：[main RESEARCH_TOPIC](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/RESEARCH_TOPIC.md)
- 当前分支状态：[STATE](../STATE.md)

文档可能包含不同证据深度，也可能涉及图级、超图、异构图、监督、半监督或跨领域任务。收录不代表符合项目全部要求。论文事实、作者实现、作者实验和研究者分析应分别判断。

**历史标记说明：** 下表中的E1、E2、E3、E4、E5、E14、M4、R等旧轮次或旧专题标记只用于追溯资料整理来源，不代表当前研究阶段、方法分类、优先级或必须延续的任务。不要将这些标记当作新的研究指令。


## 资料使用分层（请先阅读）

- **直接方法证据：** 优先查阅明确属于无监督节点级GCL、且能核实训练目标与冻结节点表示的论文。即使是这类论文，也要按单篇文档的证据状态判断，不能默认全部合规。
- **邻近方法：** 图级、超图、异构图、监督/半监督、异配图、重建/预测、跨领域方法，可用于理解某种学习思想或方法边界；不能直接当作本项目可用底座或项目效果证据。
- **不完整线索：** 仅摘要、出版社预览、二手资料或部分代码的条目，只能作为检索入口。不得据此补造完整损失、梯度路径或最终读出。
- **历史分析：** 单篇文档中的研究价值、可发展方向和后续建议是当时的研究者判断，不是当前路线或候选。当前研究以W005 STATE和用户最新要求为准。
- **收录不等于认可：** 论文数量、文档篇幅、代码静态核查均不等于复现，也不意味着论文适合本项目。

## 单篇论文文档

共 68 份。

| 论文/方法 | 内容摘要与证据提示 |
|---|---|
| [AFECL](AFECL.md) | AAAI2025；单视图边—边对比，边表示由端点节点表示拼接，line graph中共享端点的边作正向比较、其他边作负；论文及作者代码静态核查，未保留独立传统节点级InfoNCE；代码line-graph分母覆盖全部采样边，较论文Eq.(6)按端点枚举的候选范围更广，且测试集参与checkpoint选择 |
| [AMPGCL](AMPGCL.md) | 2024正式HTML及固定代码，三任务及关系重叠辅助、MSE广播和测试选择边界 |
| [ASP2023](ASP_2023.md) | AAAI2023原文/固定代码，三项节点级实例对比、两模块协调、实际读出及消融边界 |
| [ASP-adaptive](ASP_adaptive.md) | 正式正文文字镜像及固定主要代码已核，原PDF精确消融图值待核，评价/任务权重差异 |
| [AUAR](AUAR.md) | WSDM2024正文机制/公式/实验已核，复用main；K-means初始化可学习centroids、软P/硬Q，Q控制低/高频信号混合；Eq17 all-node denominator含真实节点负；C数、KL总目标角色、Eq16符号及冻结读出待核，无作者代码 |
| [Bayes-MIL](Bayes_MIL.md) | ICLR2023正式全文；概率化实例attention、model/data uncertainty分解、bag标签条件SDPR与空间CRF；跨域弱监督MIL，不是无监督GCL |
| [CAG](CAG.md) | IEEE摘要/引言；MCTS Community Subgraph Explorer筛选稠密代表子图以增强全局特征；contrastive loss对象、负池、训练/读出未核；与CAP同团队关联，非独立验证 |
| [CAGCL](CAGCL.md) | CIKM2025正式摘要＋作者代码静态核查；同社区真实节点正、异社区真实节点负及社区消息增强；监督bot检测、K=2类别数依赖、test-max seed边界 |
| [CAMEL](CAMEL.md) | IJCAI2025原生多视图邻近，主文核心已核；实际负、附录/源码和最终读出边界 |
| [CAP](CAP.md) | Pattern Recognition 2026作者预印本核心机制/算法/消融已核；社区代表子图筛选节点正样本、异社区真实节点负；无标签预训练，但下游监督微调、非冻结线性；Eq8/anchor记号及代码待核 |
| [CCCL](CCCL.md) | Neural Networks 2026正式预览；edge-dropped节点图与coarsened社区图跨视图对比；预定义社区、社区价值回归；配对/负池/代码未核 |
| [CDLG](CDLG.md) | IEEE CYBER2023题录、预印本及固定32b1c1f代码；实际通道负累加差异，正式PDF/独立目标证据边界 |
| [CGKS](CGKS.md) | KDD2023官方会议/作者摘要；graph pyramid、拓扑感知coarsening扩展Laplacian Eigenmaps、粗图视图pairwise synergy；ACM全文/代码、任务单位、节点负池及读出未核 |
| [CL-GCL](CL_GCL.md) | ICML2026摘要＋固定同名公开实现部分核；全文与作者最终版本待核，标量权重退化及社区负 |
| [CL-OND](CL_OND.md) | Neurocomputing 2025正式全文Eq1–13及消融；相邻快照多正样本邻居对比、非邻居真实节点负；动态非重叠社区、类别数依赖、非冻结线性 |
| [Community-CL](Community_CL.md) | Entropy2023正式全文、成员分配列对比；社区检测/真实类数/重构边界，非直接合规节点方法 |
| [CSGCL](CSGCL.md) | 历史原文/固定代码已核，本轮原文直开受限 |
| [CTAug](CTAug.md) | WWW2024原文HTML与固定节点主代码；真实节点负保持、GRACE uniform绕过权重及test选择边界 |
| [CueGCL（v2；v1题名 CEGCL）](CueGCL.md) | arXiv:2311.11073v2；medoid伪监督＋DEC式聚类空间对齐＋节点级对比；正文公式/作者代码/K设定/冻结线性协议未核，部分机制来自架构图及二手说明 |
| [DCL-GFD](DCL_GFD.md) | AAAI2025正式全文Eq2–13/实验；node-subgraph cosine异常倾向＋部分标签contrastive，驱动benign/fraud两路邻居聚合；部分监督fraud detection，不是无监督节点GCL，标签/CE直接参与 |
| [DCMSL](DCMSL.md) | 部分已核：出版社预览及公开端到端节点分类代码，全文/消融/预计算来源待核；F并行重复资产待总协调确认归属 |
| [DGCL（图级）](DGCL_graph.md) | NeurIPS2021原文及作者消融；实例条件因素学习，图级邻近资产非合规节点任务，代码待核 |
| [DGD](DGD.md) | Neurocomputing2024摘要/引言部分核；partial corruption、多hop及BCE组判别，loss/代码/读出待核 |
| [DKGCCL](DKGCCL.md) | AAAI2026原文/扩展附录与同配主代码；个体群体核实际贡献、类数选参/蒸馏/test边界，非传统实例任务 |
| [DPCAC](DPCAC.md) | 部分已核：正式预览及公开主训练/群体形成/损失/评价代码，原文全文与消融缺失 |
| [FCGL](FCGL.md) | Chaos, Solitons & Fractals 2026正式摘要/引言/框架片段；模糊成员矩阵、fuzzy Jaccard加权对比、成员感知增强和多任务；负池/K/代码/冻结读出未核，重叠社区检测任务 |
| [FOSSIL](FOSSIL.md) | 原文/主模型、损失、训练、评估代码已核，实际融合梯度/FGWD及测试评估边界 |
| [GCL-CCSE](GCL_CCSE.md) | 官方题录/作者页＋二手摘要；community partition与subgraph sampling线索；全文、目标组织和负池未核 |
| [GCLPS](GCLPS.md) | Applied Soft Computing2026出版社摘要/方法片段；原图一跳邻居与k-hop子图核语义正样本取交集，剩余节点对为负；node-node目标而非subgraph contrast，全文/分母/类数/冻结读出/代码未核 |
| [Input-aware and Cluster-aware Regularization](Input_aware_Cluster_aware_Regularization_2023.md) | 正式论文主体方法与作者实验已核；包含节点表示—输入信息对比、群体中心—成员节点比较及Graph-Cut局部比较。作者代码/附录未取得，K的无标签确定方式和成员权重的独立作用未核。 |
| [gCooL](gCooL.md) | 原文/核心代码已核，类数及评估适配边界 |
| [GGD](GGD.md) | NeurIPS2022正式全文及官方citation代码；原/腐化来源组BCE，不是语义成员集合，无真实节点负 |
| [GLPACO](GLPACO.md) | ESWA2026出版社摘要；多通道子图扰动、三通道表示、local/global提取、自适应loss calibration、linear-probe节点分类；正文/负池/K/冻结协议/代码未核 |
| [GraphAD-CMCL](GraphAD_CMCL.md) | ESWA 2026摘要/引言；node-community与node–graph-level summary双层目标，synthetic anomalies为负；异常检测，真实节点负池/公式/代码未核 |
| [GSC](GSC.md) | 复用；全文与转导代码机制已核；子图对比而非传统节点负，测试选checkpoint/代码范围边界见主文档 |
| [H²CL](H2CL.md) | 历史完整主代码及本轮关键核验，正式摘要，全文/数值消融未得，超图邻近参照 |
| [HCL](HCL.md) | 正式原文与消融已核，代码及具体读出待核，腐化负邻近参照 |
| [HomoGCL](HomoGCL.md) | 原文/主代码已核；论文2σ²方差公式与代码sigma分母差异已分列，完整选参待核 |
| [HPoolGCL](HPoolGCL.md) | 正式原文/公开主训练及损失已核，自定义池化文件缺失、评分梯度/评价边界；缺完整传统实例负 |
| [IGCL-CS](IGCL_CS.md) | 核心原文及中型同配主代码已核；另核出EMA更新方向与论文相反、损失广播/评价差异；无传统真实节点负，邻近参照 |
| [InfoMotif](InfoMotif.md) | ICDM2020/KAIS2022邻近半监督，期刊正文与会议代码核查，类型/成员摘要及权重梯度差异 |
| [Injective Multi-Scale GCL](Injective_MultiScale_GCL.md) | TKDE2024 IEEE摘要；injective node augmentation、node-induced subgraphs、subgraph/node/graph三粒度目标；全文、公式、负池、代码及冻结读出未核 |
| [LCN](LCN.md) | 历史机制及正式原文、普通/Wide主代码补核，Wide恒真条件与评价重复边界 |
| [LS-GCL](LS_GCL.md) | 复用并补核v1正文/消融，正式全文、代码、实际loss方向及冻结读出待核 |
| [M3SGCL](M3SGCL.md) | 正式摘要/引言及部分章节；high-order/global subgraph、online-target多路径；负池/采样/冻结读出未核；补MERIT/MPGCL引用链 |
| [Mazi](Mazi.md) | ECML-PKDD 2022全文核心目标/算法/实验；跨层parent表示、模块度与Skip-gram联合，细到粗/粗到细交替更新；非GCL、无属性输入、同层硬划分 |
| [MCGRL](MCGRL.md) | 2026正式原文与消融已核，保留真实节点负但预训练用真实类数，代码/附录/聚合待核 |
| [MEDC](MEDC.md) | Springer正式摘要/参考文献；Siamese＋deep clustering引导节点正负选择；引用MERIT/GDCL，正文/负池/类数/读出未核 |
| [MGDRL](MGDRL.md) | ICLR 2026匿名审稿稿；三视图解耦＋模糊成员聚合＋node-subgraph/subgraph-subgraph对比；有非成员真实节点负与冻结LR评价，但无独立node-node InfoNCE；子图重叠图定义待澄清，无作者代码 |
| [MLGCL](MLGCL.md) | Neurocomputing2024正式题录/2021预印本全文，节点真实负＋图级腐化负联合；Eq4公式疑点/代码待核 |
| [MSSGCL](MSSGCL.md) | IJCAI2023正式全文，图级local/global子图三种不同关系任务，非节点级直接方法 |
| [MTGCL](MTGCL.md) | 历史机制补核正式原文与作者实验，保留真实跨视图负，树边/代码及读出待核 |
| [MUSE](MUSE.md) | CIKM2023题录+预印本原文、三项节点级实例对比及融合控制器，与FOSSIL实际引用和比较；正式全文/源码待核 |
| [N2N](N2N.md) | 会议/期刊含负版与URL/JL区分，原文及旧代码补核，真实类数不合规，预印本消融 |
| [NCLA](NCLA.md) | 普通图多头邻居对比，原文及固定主代码/消融已核，改变实例负关系边界 |
| [PASCAL](PASCAL.md) | 普通图正式原文和作者实验已核，真实节点负保留，源码及严格评价待核 |
| [QARe](QARe.md) | 跨域视觉集合正则，原文/实际SimCLR及线性评价已核，非GCL实证 |
| [ROSEN](ROSEN.md) | WWW2024原文及关键截图，ego整体关系与实际局部正负，真类数搜索及源码/读出缺口 |
| [S3-CL](S3_CL.md) | 正式原文核心机制/公开主代码已核，主脚本不对应完整论文机制；补核其真实节点负样本按不同DPMM伪原型筛选，兼有未知K与node-prototype语义对比 |
| [SAMCL](SAMCL.md) | IEEE TNNLS2025摘要＋论文链接代码静态核查；非对齐子图EMD/Sinkhorn、节点—子图判别及masked reconstruction；GAD任务，子图负而非完整节点负，重构核心，代码存在梯度/负筛选疑点，未运行 |
| [SLGGCL](SLGGCL.md) | EAAI2025摘要/引言，local subgraph+global diffusion的node分类邻近，公式/负池待核 |
| [SMDGCL](SMDGCL.md) | 软件学报2026正式全文及消融；各通道共享匹配关系、真实负变化、GCLPS错引；源码/冻结待核 |
| [SPGCL](SPGCL.md) | ICML2026全文及作者同配代码静态核查；Dirichlet energy分工与低能量特征引导邻边Bernoulli正样本，其他真实节点为负；论文冻结线性/无类别数，代码评价与论文有差异；pair-level质量，非群体成员可靠性 |
| [SR-SPG](SR_SPG.md) | S3.2主题一；Neural Networks 2026；EMA原型引导与时间平滑自训练目标；仅摘要/预览级，负池、K、代码和冻结读出待核 |
| [Str-GCL](Str_GCL.md) | 原文、主代码/规则/实际读出已核，整体匹配与节点对应区别 |
| [StructComp](StructComp.md) | ICLR2024原文/GRACE固定代码已核；社区替代真实节点实例、原图推理与评价边界 |
| [SUBG-CON](SUBG_CON.md) | 原文与固定Planetoid代码已核，margin/采样/读出差异；缺传统节点负，邻近参照 |
| [TriCL](TriCL.md) | 正式原文及固定主代码补核，原生超图三类任务/实际负置换，邻近参照 |
