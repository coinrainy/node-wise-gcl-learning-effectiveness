# GCL 论文知识库

本目录统一保存项目已收集的 **219 篇论文**单篇研究记录。所有论文使用同一索引，不按研究方向或方法路线预先分组。

## 如何使用

- 论文库是检索和证据来源，不是研究路线、方法候选排名或用户兴趣清单。
- 每次方法研究应从当前核心研究想法出发，重新检索整个论文库中相关但不局限于近期讨论过的论文，并按需扩展外部经典及近期 GCL 文献。
- 不得把最近对话列举的少数论文当成默认基线、固定阅读清单或创新边界。已经讨论过的论文可以再次使用，但不能因此忽略其他更相关的成熟方法。
- 不要求每轮重读全部论文，也不要求机械地覆盖固定数量；重点是避免只围绕熟悉的少数论文构思，并确保相关工作判断有足够覆盖。
- 单篇记录的证据深度不同。根据当前研究问题，按需查阅原文、公式、算法及评价协议；摘要级、预览级或二手线索不能支持未核实的训练细节。
- 图级、超图、异构图、监督/半监督、重建/预测及跨领域工作可以作为邻近参考，但必须保留任务和证据边界。
- 论文作者报告结果与本项目实验结果是不同证据，不得混称。

## 论文索引

| 论文 | 记录摘要与证据提示 |
|---|---|
| [ACGA](ACGA.md) | AAAI2025论文与官方节点代码已核；度辅助生成正/负图，但代码节点分类路径使用真实标签且目标与论文有差异 |
| [AD-RGCL](AD_RGCL.md) | 正式摘要/引言已核：降低对抗视图学习信号，并估计负分布、提高真实负权重；具体正负项、分母和代码待核 |
| [AdaGCL+](AdaGCL_Plus.md) | TPAMI2025；正式摘要与作者SAINT/Cluster-GCN代码已核，完整正文未取得 ／ 动态调整增强率，但代码用真实标签构造正负mask并优化分类CE，属于监督方法，不是无监督任务调度 |
| [AdaS](AdaS.md) | 作者原文采样/极化/去偏及消融，先验/源码待核 |
| [AFECL](AFECL.md) | AAAI2025；单视图边—边对比，边表示由端点节点表示拼接，line graph中共享端点的边作正向比较、其他边作负；论文及作者代码静态核查，未保留独立传统节点级InfoNCE；代码line-graph分母覆盖全部采样边，较论文Eq.(6)按端点枚举的候选范围更广，且测试集参与checkpoint选择 |
| [AGE](AGE.md) | 邻近图表示；正式原文+固定f5ee4195实现，在线全局pair排序及BCE边界，非普通身份GCL |
| [AlignGate v3](AlignGate_v3.md) | arXiv:2604.01878v3（2026-11-26）；完整方法与作者实验已核，代码未核；重点是通道InfoNCE与alignment-only门控的梯度分工 |
| [AMPGCL](AMPGCL.md) | 2024正式HTML及固定代码，三任务及关系重叠辅助、MSE广播和测试选择边界 |
| [Architecture Matters](Architecture_Matters.md) | 正式原文、GRACE核心代码/配置/评估已核，真实类数初始化与消融配置边界 |
| [ArieL](ArieL.md) | ACM TKDD2024论文与固定官方node代码已核；对抗视图作为第三视图，保留真实节点负样本并冻结线性评价 |
| [ASP-adaptive](ASP_adaptive.md) | 正式正文文字镜像及固定主要代码已核，原PDF精确消融图值待核，评价/任务权重差异 |
| [ASP2023](ASP_2023.md) | AAAI2023原文/固定代码，三项节点级实例对比、两模块协调、实际读出及消融边界 |
| [ASPECT v2](ASPECT.md) | 2026预印本v2；保留版本历史与原文机制，不能代表最新v3 |
| [AUAR](AUAR.md) | WSDM2024正文机制/公式/实验已核，复用main；K-means初始化可学习centroids、软P/硬Q，Q控制低/高频信号混合；Eq17 all-node denominator含真实节点负；C数、KL总目标角色、Eq16符号及冻结读出待核，无作者代码 |
| [AUGCL](AUGCL.md) | 原文节点级机制及结果已核；官方仓库仅图级GraphCL路径，节点GCA代码缺失 |
| [AutoSSL](AutoSSL.md) | ICLR2022正式全文与固定a136cfdd代码；全局伪同配代理任务权重搜索，非传统节点身份负GCL |
| [B2-Sampling](B2_Sampling.md) | 部分已核：正式摘要、作者主页/报告文字；新定位作者PDF但超时，全文/实现未得 |
| [BalanceGCL](BalanceGCL.md) | AAAI-26论文全文已核；按伪类别生成K−1个图级负图，类别数/分类器依赖，不计节点级直接覆盖 |
| [BGCL](BGCL.md) | arXiv2021；贝叶斯随机编码器、节点概率表示及可学习增强概率已核 ／ 仍用逐节点InfoNCE负样本；OS-GCL的概率表示前序 |
| [Bayes-MIL](Bayes_MIL.md) | ICLR2023正式全文；概率化实例attention、model/data uncertainty分解、bag标签条件SDPR与空间CRF；跨域弱监督MIL，不是无监督GCL |
| [C-AFGCL](C_AFGCL.md) | 正式出版页摘要/引言/框架片段；局部邻居正/真实节点负、全局传播补全、属性重建；全文公式/代码/冻结读出待核 |
| [C2F](C2F.md) | 比较要求；TNNLS正式题录、作者稿完整核心及消融已核；正式全文、Eq12方向/梯度及代码待核 |
| [CAG](CAG.md) | IEEE摘要/引言；MCTS Community Subgraph Explorer筛选稠密代表子图以增强全局特征；contrastive loss对象、负池、训练/读出未核；与CAP同团队关联，非独立验证 |
| [CAGCL](CAGCL.md) | CIKM2025正式摘要＋作者代码静态核查；同社区真实节点正、异社区真实节点负及社区消息增强；监督bot检测、K=2类别数依赖、test-max seed边界 |
| [CaliGCL](CaliGCL.md) | 原文核心机制、节点结果及消融已核；代码ZIP无法读取，公式歧义待核 |
| [CAMEL](CAMEL.md) | IJCAI2025原生多视图邻近，主文核心已核；实际负、附录/源码和最终读出边界 |
| [CAP](CAP.md) | Pattern Recognition 2026作者预印本核心机制/算法/消融已核；社区代表子图筛选节点正样本、异社区真实节点负；无标签预训练，但下游监督微调、非冻结线性；Eq8/anchor记号及代码待核 |
| [CCCL](CCCL.md) | Neural Networks 2026正式预览；edge-dropped节点图与coarsened社区图跨视图对比；预定义社区、社区价值回归；配对/负池/代码未核 |
| [CCGC](CCGC.md) | CAAI Transactions 2026全文已核；压缩后的counterfactual图级负样本，仍为图级InfoNCE |
| [CDLG](CDLG.md) | IEEE CYBER2023题录、预印本及固定32b1c1f代码；实际通道负累加差异，正式PDF/独立目标证据边界 |
| [CGC](CGC.md) | WWW2023论文全文已核；生成结构扰动/特征mask图级负样本，非节点级负样本 |
| [CGC（WWW 2022）](CGC_Community_Clustering_WWW2022.md) | 社区发现任务；节点特征、邻居同配与多粒度社区中心三类对比目标，周期性更新聚类；使用腐化负样本和预设聚类数，非冻结节点分类方法 |
| [CGDS](CGDS.md) | 部分已核：预处理关系排序与课程扩参与，全文目标/日程待核 |
| [CGKS](CGKS.md) | KDD2023官方会议/作者摘要；graph pyramid、拓扑感知coarsening扩展Laplacian Eigenmaps、粗图视图pairwise synergy；ACM全文/代码、任务单位、节点负池及读出未核 |
| [CGWD](CGWD_KBS2026.md) | KBS2026；出版社方法片段和作者代码静态核查 ／ node-level same-node positive/other-cluster centroid negatives + cluster-level centroid contrast；无传统节点负；K预设；代码high-confidence index疑似只选一个节点 |
| [CL-GCL](CL_GCL.md) | ICML2026正式摘要＋同名公开实现静态核查 ／ 群体锚点—成员正向集合—其他群体锚点负向比较；摘要声称在温和条件下近似节点级对比损失，理论细节/论文与代码逐项对应待核 |
| [CL-OND](CL_OND.md) | Neurocomputing 2025正式全文Eq1–13及消融；相邻快照多正样本邻居对比、非邻居真实节点负；动态非重叠社区、类别数依赖、非冻结线性 |
| [COIN](COIN.md) | 多模块职责；正式全文及部分固定代码已核，实际梯度detach/缺失类/真实类数输入及test选参疑点，作者表待核 |
| [COLES](COLES.md) | NeurIPS2021；正关系图与随机负关系图共同训练，block-contrastive、负样本几何平均及固定SSGC代码已核；少样本评价，非项目统一协议 |
| [PamC](PamC.md) | Neurocomputing2023；软聚类meta-node代理全部负样本组合，正边稀疏比较＋meta-node负比较；图聚类方法，K预设、AE初始化，非直接合规节点GCL |
| [Community-CL](Community_CL.md) | Entropy2023正式全文、成员分配列对比；社区检测/真实类数/重构边界，非直接合规节点方法 |
| [ConCur](ConCur.md) | 部分已核：出版社摘要/引言、三路及课程记忆库意图；全文/实际负目标/源码待核 |
| [Contrast-Reg](Contrast_Reg.md) | 辅助判别；TMLR正式全文及作者消融已核，官方实现、具体基础方法集成和选参待核 |
| [ControlG](ControlG.md) | 任务时间分配；ICML2026正式题录与作者稿全文/消融已核；最终正式版、代码未核，非传统节点身份负GCL |
| [ConGM](ConGM.md) | CIKM2025官方摘要确认线性节点匹配、二次边对齐及两级困难负选择；全文未取得；公开demo代码与训练调用存在严重不一致，作者归属未确认 |
| [CSGCL](CSGCL.md) | 原文及固定代码已有核查记录；目前出版社原文访问受限 |
| [CTAug](CTAug.md) | WWW2024原文HTML与固定节点主代码；真实节点负保持、GRACE uniform绕过权重及test选择边界 |
| [CueGCL（v2；v1题名 CEGCL）](CueGCL.md) | arXiv:2311.11073v2；medoid伪监督＋DEC式聚类空间对齐＋节点级对比；正文公式/作者代码/K设定/冻结线性协议未核，部分机制来自架构图及二手说明 |
| [CurGL](CurGL.md) | 正式原文核心任务转换及聚类结果已核；代码、k选择待核；以聚类任务为目标，非冻结线性节点分类方法 |
| [DAENS](DAENS.md) | 2024论文主张与官方训练代码已核；只使用跨视图其他真实节点负样本，不使用同视图负项，也未生成额外负样本表示；作者test选择协议有问题 |
| [DCGCL](DCGCL.md) | Neural Networks2026 online摘要/章节预览，双通道生成负及后期动态注入；全文公式/代码/真实节点负边界待核 |
| [DCL](DCL.md) | 跨域基础，NeurIPS2020原文/作者代码已核，整体去偏及实际梯度，严格先验/评价边界 |
| [DCL-GFD](DCL_GFD.md) | AAAI2025正式全文Eq2–13/实验；node-subgraph cosine异常倾向＋部分标签contrastive，驱动benign/fraud两路邻居聚合；部分监督fraud detection，不是无监督节点GCL，标签/CE直接参与 |
| [DCLN](DCLN.md) | TNNLS2024；正式摘要与作者代码已核，完整正文待补 ／ MVGRL式跨视图local-global BCE（Readout/Discriminator组件借自DGI）+ 节点级rank-selected真实节点负样本DCCM + 特征维度DCCM；摘要近常量风险未在DCLN上测量 |
| [DCMSL](DCMSL.md) | 正式预览、核心代码及实际 delta 配置已核；全文及消融待核；节点与社区层级的学习目标共同参与训练，完整机制见单篇文档 |
| [DGCL-PU](DGCL_PU.md) | 正式PDF核心目标、算法及消融已核，标签/类数、权重实现与严格评价待核 |
| [DGCL（图级）](DGCL_graph.md) | NeurIPS2021原文及作者消融；实例条件因素学习，图级邻近资产非合规节点任务，代码待核 |
| [DGD](DGD.md) | Neurocomputing2024摘要/引言部分核；partial corruption、多hop及BCE组判别，loss/代码/读出待核 |
| [DGI](DGI.md) | ICLR2019；完整原文与作者代码 ／ 单一 node-global MI；单图负样本为特征行打乱后的 patch，不是其他真实节点 embedding |
| [DGSI](DGSI.md) | AAAI2023；完整原文，作者代码未取得 ／ global MI + local-neighborhood MI + structural MI；含边预测/重构，不是传统节点负样本方法 |
| [DiGCL](DiGCL.md) | NeurIPS2021；正式全文与作者训练/评价代码已核 ／ 有向图节点身份对比的epoch-level多任务课程；任务仅改变Laplacian perturbation强度，论文/默认代码负池不一致 |
| [DIMP](DIMP.md) | AAAI2022；完整原文与公开实现部分核 ／ 编码器采用互动式、通道差异消息传递；训练目标仍为 DGI 式 node-global，不另设社区任务 |
| [DKGCCL](DKGCCL.md) | AAAI2026原文/扩展附录与同配主代码；个体群体核实际贡献、类数选参/蒸馏/test边界，非传统实例任务 |
| [DNGCL](DNGCL.md) | 可检索正文片段/消融/算法，正式全文入口及代码缺口，腐化负邻近 |
| [Dynamic Division GCL](Dynamic_Division_GCL.md) | Knowledge-Based Systems 2024；结构/属性共同划分正负样本与fuzzy zone，并通过easy-to-difficult curriculum逐步扩展；完整公式/代码/冻结读出待核 |
| [Fuzzy Boundaries (ICML 2025)](Fuzzy_Boundary_ICML2025.md) | GAE属性重建预训练、K-means原型、Gaussian模糊边界构造与prototype contrastive contraction；不是节点级fuzzy negative方法，且重建任务不符合本项目边界 |
| [EA-MGCL](EA_MGCL.md) | Neurocomputing2025摘要/引言/框架片段已核；node、node-community、community三级对比，density/pooling社区任务；公式、K、负池、读出与代码未核 |
| [DPCAC](DPCAC.md) | 部分已核：正式预览及公开主训练/群体形成/损失/评价代码，原文全文与消融缺失 |
| [E²GCL](E2GCL.md) | 代表节点与任务覆盖；正式全文与作者消融，实际负池/权重实现、补充报告待核 |
| [E2Neg](E2Neg.md) | 原文与059c5baa主代码已核；训练图/中心身份、谱和增强alias边界 |
| [FB-GCL](FB_GCL.md) | 原文/主代码已核，任务适配边界 |
| [FCGL](FCGL.md) | Chaos, Solitons & Fractals 2026正式摘要/引言/框架片段；模糊成员矩阵、fuzzy Jaccard加权对比、成员感知增强和多任务；负池/K/代码/冻结读出未核，重叠社区检测任务 |
| [FD4GCL](FD4GCL.md) | 英文原文与同作者中文正文交叉核对；阈值矛盾，完整分母、读出及代码待核 |
| [FNC](FNC.md) | 跨领域视觉SSL；正式原文及adf5da5d目标，公开attraction+multi-crop与论文消融区别 |
| [FOSSIL](FOSSIL.md) | 原文/主模型、损失、训练、评估代码已核，实际融合梯度/FGWD及测试评估边界 |
| [GBGCL (TPAMI 2026)](GBGCL_TPAMI2026.md) | 正式题录/摘要已核；异配图上的自适应粒球多粒度正负样本组织；全文公式/代码/负池/冻结读出未核 |
| [GBNS-GCL (CISAT 2026)](GBNS_GCL_CISAT2026.md) | 第三方题录/摘要转述；粒球级＋节点级对比、跨视图粒球一致性及边界感知难负；原文/公式/类别数/冻结读出未核 |
| [G-Zoom](G_Zoom.md) | TNNLS2024；完整原文、作者消融已核，未找到作者官方代码 ／ 单图节点级 micro/meso/macro 三任务；仅 micro 保留真实节点负样本，meso/macro 使用 corruption |
| [GALE](GALE.md) | 正式身份/原文及固定b2fd32bf节点实现；原图关系目标非普通身份分母 |
| [GCL-CCSE](GCL_CCSE.md) | 官方题录/作者页＋二手摘要；community partition与subgraph sampling线索；全文、目标组织和负池未核 |
| [GCL-GATH](GCL_GATH.md) | IJMLC2025；正式摘要、Figure1/2和Algorithm1预览；作者仓库仅见ZIP，源码未检查 ／ 拓扑与属性共同选择邻居正样本，边级自适应增强；负池、标签/类数和冻结读出待核 |
| [GCL-GT](GCL_GT.md) | 部分已核：2026在线全文多参照/真实负意图；关键公式、表值、严格读出/实现待核 |
| [G2CL](G2CL.md) | Neural Networks 2026；已核出版社摘要/引言片段；梯度动态捕获、语义与拓扑假负策略、信息素消息传递；全文与公式未核 |
| [GCL-LRR](GCL_LRR.md) | 实例/原型/整体约束与读出；UAI题录、arXiv v2及固定公开代码差异已核；正式全文、联合实现及类数待核 |
| [GCLPS](GCLPS.md) | Applied Soft Computing2026出版社摘要/方法片段；原图一跳邻居与k-hop子图核语义正样本取交集，剩余节点对为负；node-node目标而非subgraph contrast，全文/分母/类数/冻结读出/代码未核 |
| [GCLS²](GCLS2.md) | CIKM2025正式题录/摘要与作者mini-training路径已核；三角形支持边形成高层结构正关系图；mini路径后续含监督分类且输出维度使用真实类别数，正式全文及large-training待核 |
| [GPS](GPS.md) | TNNLS 2025题录/摘要已核；中心性、拓扑距离、邻域重叠、语义距离四类证据选正样本，并提出三个节点级目标；完整公式/负池/代码/冻结读出待核 |
| [GCN-MLP](GCN_MLP.md) | arXiv:2509.25742v4全文；无增强/无负样本，GCN与MLP对齐；冻结LR结果在同配图较弱，视图互补收益主要面向异配图 |
| [GCNSS](GCNSS.md) | Information Sciences2022作者代码已核；半监督CE+预测top-k筛负，明确不符合无监督约束 |
| [gCooL](gCooL.md) | WWW2022论文与固定作者代码已有完整核查记录；节点实例对比、DeCA社区分配、节点—社区对比三目标，K与代码梯度/评价边界需注意 |
| [GLEN](GLEN.md) | NeurIPS2022；总散度与图近似类内散度的LogDet秩差目标；理论条件较强，作者代码训练入口未取得 |
| [GDCL](GDCL.md) | 正式全文及公开train.py，真实标签checkpoint、类数/test选择不符合项目协议 |
| [GGD](GGD.md) | NeurIPS2022正式全文及官方citation代码；原/腐化来源组BCE，不是语义成员集合，无真实节点负 |
| [GLPACO](GLPACO.md) | ESWA2026出版社摘要；多通道子图扰动、三通道表示、local/global提取、自适应loss calibration、linear-probe节点分类；正文/负池/K/冻结协议/代码未核 |
| [GMI / GMI++](GMI.md) | TPAMI2023；完整原文与 GMI-mean 代码 ／ node-support graph 的细粒度 MI；GMI++用PPMI将全局共现写入局部权重；含结构重构 |
| [GradGCL](GradGCL.md) | 正式全文及节点消融/比较已核，表示梯度可微路径、Eq.19正项及实际代码待核 |
| [GRAIL](GRAIL.md) | 论文明确伪簇等量困难负样本与balanced loss；固定作者主分支sel_pos/sel_neg为空、bal_loss未定义，核心实现不可复原；冻结LogReg评价代码已核 |
| [GRAPE](GRAPE.md) | WWW2024作者全文/表1/2及核心代码已核，论文/代码机制差异明确，未运行 |
| [GraphACL (NeurIPS 2023)](GraphACL_NeurIPS2023.md) | 正式论文与官方同配图代码已核；一跳邻居预测与online节点均匀性负项联合目标，预测任务为主，作为邻近参照 |
| [GraphAD-CMCL](GraphAD_CMCL.md) | ESWA 2026摘要/引言；node-community与node–graph-level summary双层目标，synthetic anomalies为负；异常检测，真实节点负池/公式/代码未核 |
| [GraphECL](GraphECL.md) | 原文/主代码已核，采样等价待核 |
| [GraphLoG](GraphLoG.md) | ICML2021；完整原文与作者代码静态核查 ／ 多图graph-level：graph-instance、节点中心subgraph-instance及层次prototype；不同层次负样本单位不同，不是单图节点级方法 |
| [GraphRank](GraphRank.md) | arXiv v2核心排序目标及作者图表已核，正式身份/源码/严格读出待核，非KDD正式论文 |
| [GraphTCM](GraphTCM.md) | 正式题录及作者稿、代码静态核查，邻近图SSL，组合目标与默认评价差异 |
| [GraphTP](GraphTP.md) | v1完整核心机制/作者实验，正式全文与源码/读出待核 |
| [GRASS](GRASS.md) | IJCAI2025；正式全文、理论、实验及作者代码静态核查 ／ node-attribute inclusion/non-inclusion自对比；不是传统node-node负样本 |
| [GROC](GROC.md) | 2021早期节点级GCL全文/Algorithm 1/Eq.(1)已核；梯度驱动边添加/删除，节点实例对比的正负规则不变，无独立负向量生成 |
| [GSC](GSC.md) | 复用；全文与转导代码机制已核；子图对比而非传统节点负，测试选checkpoint/代码范围边界见主文档 |
| [GTCA](GTCA.md) | AAAI2025正式全文、635898be主代码；两编码器共同判断关系与训练、分块索引/空集合差异、加权冻结读出 |
| [h-GCL](h_GCL.md) | IJMLC2026；正式摘要/引言及算法预览，代码未公开 ／ node/local/global正样本任务，online/target参照；L_OC/L_MI正则公式可见，核心负池和读出待核 |
| [H²CL](H2CL.md) | 完整主代码已有静态核查记录；正式摘要可见，全文/数值消融未取得，属超图邻近参照 |
| [Hafidi GraphCL](GraphCL_Hafidi.md) | Signal Processing 2022作者稿，真实负采样与实证；源码、Eq2/3聚合待核 |
| [HAGCL](HAGCL.md) | 正式预览和固定403da187转导主代码；全文/作者主表待核，默认高阶边与辅助掩码更新边界 |
| [HALO](HALO_IJAR2026.md) | IJAR2026；出版社摘要/Highlights和作者代码静态核查 ／ assignment差异与instance similarity共同调节节点pair logits；真实节点负仍保留；另有Sinkhorn swapped-assignment consistency；K预设、聚类评价 |
| [HBNM/HCL](HBNM.md) | 跨域基础，ICLR2021原文/作者代码，原图实验为图级；可微困难权与DCL关系 |
| [HCHSM](HCHSM.md) | TNNLS2024论文及公开训练/模型/判别器代码已静态核；多粒度任务与动态困难节点选择，但负样本为corrupted views，属邻近参考 |
| [HCL](HCL.md) | 正式原文与消融已核，代码及具体读出待核，腐化负邻近参照 |
| [HAUL](HAUL.md) | Neurocomputing 2026；出版社摘要、引言和方法概述已核 ／ anchor、PPR diffusion、局部增强三视图；动量双分支；节点/社区/图级对齐＋uniformity，无显式负样本；公式、代码、类别数与冻结读出待核 |
| [CHCC](CHCC.md) | JKSUCIS 2026全文已核；节点身份正＋不包含锚点的超边群体负对象，另有超边—K-means原型目标；K/超图聚类任务，不是冻结节点分类 |
| [CGEN](CGEN_Entropy2026.md) | Entropy 2026全文已核；属性混淆负＋第二近伪簇原型负进入同一InfoNCE，按训练阶段调整权重；依赖伪簇/K与聚类任务 |
| [DualCL](DualCL.md) | JKSUCIS 2026全文已核；原超图/对偶超图两对象域，节点与群体跨域对应正样本，随机负采样；另含关联重构目标 |
| [HyFi](HyFi.md) | arXiv 2025完整预印本已核；共享群体成员为弱正样本，按共同超边数加权，并联合群体级对比；正式发表版本/代码未核 |
| [HCGC](HCGC_TMM2026.md) | IEEE TMM 2026 Early Access；已核题录/摘要；单步多阶 Laplacian filtering＋层次感知对比学习，属性图聚类任务；全文公式/负池/K/冻结读出/代码未核 |
| [HDMI](HDMI.md) | WWW2021；完整原文与作者主要代码已核 ／ 节点—全局、节点—属性、节点—联合对象三种 MI；负样本均由 corruption 构造；HDMI 扩展 multiplex 层融合 |
| [HeGCL](HeGCL.md) | TNNLS2024；摘要及作者 ACM/Molecule 代码已核，完整正文待补 ／ 异构图 outline-node 与 meta-path-node 匹配，负样本为其他真实节点错配；graph-level 是下游读出而非独立 graph contrast |
| [HiTCo-GCL](HiTCo_GCL.md) | 正式预览/固定ZIP关键代码已核，论文全文/消融、入口与目标边界 |
| [HNGCL](HNGCL.md) | 正式题录/摘要及固定公开代码已核，正式全文/作者独立消融未得；配置及测试选择边界 |
| [HomoGCL](HomoGCL.md) | 原文/主代码已核；论文2σ²方差公式与代码sigma分母差异已分列，完整选参待核 |
| [HPoolGCL](HPoolGCL.md) | 正式原文/公开主训练及损失已核，自定义池化文件缺失、评分梯度/评价边界；缺完整传统实例负 |
| [HSAN](HSAN.md) | AAAI2023原文Eq3–11/Alg1及官方训练/模型/损失代码已核；每10 epoch动态更新正负pair权重，但真实类别数与标签checkpoint选择不符合项目约束 |
| [HyperGCL.md](HyperGCL.md) | *HyperGCL: Multi-Modal Graph Contrastive Learning via Learnable Hypergraph Views*（IJCNN 2025） ／ 完整 arXiv 原文 ／ 三项跨视图节点级对比任务；但总目标含真实标签交叉熵，不符合严格无监督约束 |
| [ID-MixGCL](ID_MixGCL.md) | v2正文/算法与作者实验已核，源码与严格冻结评价待核 |
| [IDEAL](IDEAL.md) | TKDE2024题录摘要与99c4b284转导主代码；共同边二元关系目标，结构重构型邻近，正式全文/消融及PPI待核 |
| [IOT-CL](IOT_CL.md) | ICML2023跨域CL；IOT三种边缘约束、InfoNCE等价、负匹配均匀化已核 ／ 先于Neg-MMIOT的全局点集匹配框架；无图节点实验 |
| [IFL-GCL](IFL_GCL.md) | 原文及固定4ebb358c代码，完整分母、加权归一、方向缓存与评价差异 |
| [IFM](IFM.md) | 特征学习；跨域，原文及MoCo核心目标已核；统一margin等价分析，公开脚本可运行性与严格评估待核 |
| [IFND](IFND.md) | 跨领域视觉SSL；正式原文及Table6，伪标签渐进接受/真实K限制，源码404 |
| [IGCL-CS](IGCL_CS.md) | 核心原文及中型同配主代码已核；另核出EMA更新方向与论文相反、损失广播/评价差异；无传统真实节点负，邻近参照 |
| [ImGCL](ImGCL.md) | 正式原文核心机制/实验，真实类别数及不均衡协议限制 |
| [InfoGraph](InfoGraph.md) | ICLR2020；完整原文与作者代码已核 ／ 多图 graph-level local-global MI；负样本是 batch 中其他图的 global summary，不是同图其他节点 |
| [InfoMotif](InfoMotif.md) | ICDM2020/KAIS2022邻近半监督，期刊正文与会议代码核查，类型/成员摘要及权重梯度差异 |
| [Injective Multi-Scale GCL](Injective_MultiScale_GCL.md) | TKDE2024 IEEE摘要；injective node augmentation、node-induced subgraphs、subgraph/node/graph三粒度目标；全文、公式、负池、代码及冻结读出未核 |
| [Input-aware and Cluster-aware Regularization](Input_aware_Cluster_aware_Regularization_2023.md) | 正式论文主体方法与作者实验已核；包含节点表示—输入信息对比、群体中心—成员节点比较及Graph-Cut局部比较。作者代码/附录未取得，K的无标签确定方式和成员权重的独立作用未核。 |
| [LAD](LAD.md) | 正式摘要/引言已核：kNN与一阶邻居拟合局部分布生成视图，并对局部潜在假负施加加权惩罚；具体分母/权重公式和代码待核 |
| [LCN](LCN.md) | Neurocomputing2026；正式全文与作者固定代码补核 ／ 同节点浅层—深层为正、两层其他真实节点为负；基础版本无外部图增强，冻结Logistic Regression；代码另有输入属性辅助项和评价划分差异 |
| [Local-GCL](Local_GCL.md) | arXiv:2212.04604v1全文；局部邻居及全节点核近似竞争，非普通身份正；源码、正式发表、核参数及评估待核 |
| [LocWGCL](LocWGCL.md) | 部分已核：原题录/摘要、同作者GA-GCC后续原文Eq3–5及截图，原2024全文与精确目标待核 |
| [LS-GCL](LS_GCL.md) | 复用并补核v1正文/消融，正式全文、代码、实际loss方向及冻结读出待核 |
| [M-Mix](M_Mix.md) | 原文与固定公开节点实现已核，混合位置/负分区/读出差异、数据加载依赖待补 |
| [M3P-GCL](M3P_GCL.md) | AAAI2025；正式全文与公开代码静态核查 ／ priority/supporting节点表示与真实节点负；真实标签派生edge homophily决定view role |
| [M3SGCL](M3SGCL.md) | 正式摘要/引言及部分章节；high-order/global subgraph、online-target多路径；负池/采样/冻结读出未核；补MERIT/MPGCL引用链 |
| [MASS](MASS.md) | IJCAI2026全文与固定d109bc8a核心代码；真类数、非线性probe及KL实现差异，多标签邻近 |
| [Mazi](Mazi.md) | ECML-PKDD 2022全文核心目标/算法/实验；跨层parent表示、模块度与Skip-gram联合，细到粗/粗到细交替更新；非GCL、无属性输入、同层硬划分 |
| [MCGRL](MCGRL.md) | 2026正式原文与消融已核，保留真实节点负但预训练用真实类数，代码/附录/聚合待核 |
| [MDGCL](MDGCL.md) | 匿名审稿稿，Eq9/10条件化简、两模型反馈，发表/实现待核 |
| [MDGCL_MULTIPLE_DIFFUSION.md](MDGCL_MULTIPLE_DIFFUSION.md) | *Graph Contrastive Learning Framework with Multiple Graph Diffusion Methods*（2024） ／ 出版方完整原文 ／ PPR/Markov 全局扩散进入视图，仍是单一 local-local 节点 InfoNCE；无监督、真实节点负样本、冻结 LR |
| [MEDC](MEDC.md) | Springer正式摘要/参考文献；Siamese＋deep clustering引导节点正负选择；引用MERIT/GDCL，正文/负池/类数/读出未核 |
| [MERIT](MERIT.md) | IJCAI2021完整原文+迁移后固定f36e9a99核心代码；跨网络及在线真实负，合并分母与论文差异、测试选择边界 |
| [MGDRL](MGDRL.md) | ICLR 2026匿名审稿稿；三视图解耦＋模糊成员聚合＋node-subgraph/subgraph-subgraph对比；有非成员真实节点负与冻结LR评价，但无独立node-node InfoNCE；子图重叠图定义待澄清，无作者代码 |
| [MHGC](MHGC_IPM2025.md) | IPM2025出版社摘要/Highlights及作者代码静态核查 ／ node-node、node-subgraph、subgraph-subgraph三对象任务联合训练；真实类别数K，聚类评价 |
| [MHGCL-HA](MHGCL_HA.md) | 互补能力；正式预览及核心训练/读出代码已核；全文、作者消融待核 |
| [MHVGCL.md](MHVGCL.md) | *Robust Graph Contrastive Learning with Multi-Hop Views for Node Classification*（2025） ／ 摘要/正文片段与后续引用 ／ 多跳视图中的同身份节点对比；全文、代码、精确负池与标签协议待核 |
| [ML²-GCL](ML2_GCL.md) | ICML2025；正式全文、公式、超参数及作者代码静态核查 ／ 单视图、LLE闭式正样本权重、其他真实节点负、冻结LR；直接节点级GCL方法 |
| [MLG-CPC](MLG_CPC.md) | IJCAI2023；完整论文、公式、算法、实验与消融已核；未找到作者代码 ／ feature/prototype/cluster三个表示空间分别优化；聚类邻近，真实类别数K、最终cluster assignment，不是直接合规节点GCL |
| [MLGCL](MLGCL.md) | Neurocomputing2024正式题录/2021预印本全文，节点真实负＋图级腐化负联合；Eq4公式疑点/代码待核 |
| [MS-CIA](MS_CIA.md) | 摘要及正式题录；子图/图/节点三粒度；二级survey同时列InfoNCE节点实例与JS节点—图判别线索，原文公式/负池/代码/冻结读出待核 |
| [MSCH](MSCH_ASOC2026.md) | ASOC2026；摘要、Highlights、Introduction及框架概述，完整公式/代码未取得 ／ graph-to-node与node-to-node任务，伪簇hard mining，先graph-to-node后加入node-to-node与clustering；负池/K/读出待核 |
| [MSSGCL](MSSGCL.md) | IJCAI2023正式全文，图级local/global子图三种不同关系任务，非节点级直接方法 |
| [MTGCL](MTGCL.md) | 正式原文与作者实验已核，保留真实跨视图负，树边/代码及读出待核 |
| [MUL](MUL.md) | 特征学习；原文框架、跨图真实负及消融已核；图内公式、实际读出/冻结及源码待核 |
| [MUSE](MUSE.md) | CIKM2023题录+预印本原文、三项节点级实例对比及融合控制器，与FOSSIL实际引用和比较；正式全文/源码待核 |
| [MUX-GCL](MUX_GCL.md) | Electronics2025；正式全文、消融和作者代码静态核查；代码缺失依赖/配置，默认权重及test-selection存在边界 ／ 最终层与所有中间层跨视图比较；真实节点负样本按拓扑patch affinity软加权；中间层只承担训练职责 |
| [MVGRL](MVGRL.md) | ICML2020；完整原文与作者 node 代码 ／ 双视图对称 local-global MI；node task 负样本来自 corruption；最终节点表示为两视图相加 |
| [MVMI-FT](MVMI_FT.md) | arXiv2021；完整预印本与作者代码 ／ 多视图 local-global、common local-global、重构和差异约束；代码 test-selection 有问题 |
| [OTGCL](OTGCL.md) | KBS2026；出版社摘要/附录/复杂度与评价边界已核 ／ DOTA保持加权度边缘，MSS按节点度筛选同视图负样本；正文主体受限、无公开代码，不是跨 anchor 全局耦合 |
| [OS-GCL](OS_GCL.md) | IJCAI2025正式全文与作者代码静态核查 ／ 节点高斯表示、概率消息传递、ProbNCE及负样本高斯汇总；代码与论文目标有差异 |
| [N2N](N2N.md) | 会议/期刊含负版与URL/JL区分，原文及旧代码补核，真实类数不合规，预印本消融 |
| [NCLA](NCLA.md) | 普通图多头邻居对比，原文及固定主代码/消融已核，改变实例负关系边界 |
| [NDSCL](NDSCL.md) | 正式全文已核；监督伪标签，明确不符合无监督约束 |
| [NegAmplify](NegAmplify.md) | v1原文、固定主代码已核；补记作者反对过度清除假负的反向立场 |
| [Neg-MMIOT-CL](Neg_MMIOT_CL.md) | arXiv2026跨域对比学习；完整三元组MMOT与PushPull算法、UCL设置/视觉实验已核 ／ 全局anchor-positive-negative耦合；非GCL，图节点适配与计算效率待研究 |
| [NeRS](NeRS.md) | 作者全文signed目标/双关系任务，融合更新/严格线性待核 |
| [NHGMI](NHGMI.md) | Knowledge-Based Systems2024；正式摘要/可检索方法片段与作者模型、样本掩码、训练/评价代码已核；get_hybrid_sim外部依赖缺失 ／ 异构图node-wise样本集合选择；按节点相似度选多正与真实节点负，meta-path/schema inter-intra联合；schema训练分支不进入最终读出，验证代码有test-selection泄漏 |
| [NML-GCL](NML_GCL.md) | IJCAI2025原文/算法/实验及官方32b6013代码已静态核；代码的pairwise度量参数化、E更新输入梯度和单预训练seed与论文描述/10次运行需区分，未运行 |
| [NeuCGC](NeuCGC.md) | TKDE2026论文全文及官方代码静态核查；原邻居中性对、全局中性因子与高置信伪簇邻居；真实类别数K及聚类测试选epoch，不符合本项目直接实验协议 |
| [Node Similarity](Node_Similarity.md) | 早期预印本与作者官方38bc4549主实现/读出已核，正式ACM全文、版本差异及严格测试隔离待核 |
| [PARETOGNN](PARETOGNN.md) | ICLR2023正式全文与固定e6092b0a代码；每步共享encoder梯度MGDA，五任务中仅MI-NSG有真实节点负，含重建/预测 |
| [PASCAL](PASCAL.md) | 普通图正式原文和作者实验已核，真实节点负保留，源码及严格评价待核 |
| [PHASES](PHASES.md) | TKDE2023题录及作者预印本核心框架/实验；Eq17–18代数核查，正式全文/源码待核 |
| [PGCL](PGCL.md) | TNNLS 2024图级完整方法；Sinkhorn原型分配一致性、跨群体真实负样本筛选及原型距离加权；作为群体/成员两层负样本组织的跨粒度先例，非节点级方法 |
| [PMGCL](PMGCL.md) | 正式2026题录/算法图及同名匿名稿分层核查，正式全文/作者表/实现待核 |
| [PNS](PNS.md) | 正式身份、公开稿核心框架/消融已核；合法DPP核、官方代码及推理评价细节待核 |
| [POT](POT.md) | 稳定比较；NeurIPS正式全文、固定ad4910b9 GRACE代码及H/Z职责已核；理论下界和公开引文图val/test次序疑点，未复现 |
| [ProGCL](ProGCL.md) | 核心机制/主非分块代码已核，部分实现待补 |
| [PyGCL困难负统一基准](PyGCL_Negative_Benchmark.md) | NeurIPS D&B2021正文/补充、固定早期/当前代码；基准证据而非新算法，具体论文实验路径未确认 |
| [QARe](QARe.md) | 跨域视觉集合正则，原文/实际SimCLR及线性评价已核，非GCL实证 |
| [RCLG](RCLG_IJCAI2026.md) | IJCAI2026正式全文与作者链接代码静态核查；代码快照早于正式版 ／ 多尺度local attention与cluster prototype global attention；真实节点InfoNCE，但代码用真类数K并含邻接BCE |
| [ReGCL](ReGCL.md) | AAAI2024正式全文已核；输入特征梯度分析消息传递冲突，GGSL调整图结构，GW-NCE调整正负样本贡献；代码未核 |
| [RELGCL](RELGCL.md) | 完整原文核心目标/消融已核，官方代码及实际选参待核 |
| [SCGAT](SCGAT.md) | Chaos, Solitons & Fractals 2026摘要/方法片段；node InfoNCE、伪社区中心对齐与hub角色正则；社区检测任务，完整公式/负池/K/冻结读出待核 |
| [RGC](RGC_MM2023.md) | ACM MM2023正式论文与作者代码静态核查 ／ RL选择有界K，真实node InfoNCE + cluster KL + cluster-state/reward；聚类评价，代码NMI选择best K |
| [RGRL](RGRL.md) | 完整原文/同配图主代码已核，KL方向与代码评价模式边界、固定教师输入对照未改善分类 |
| [ROSEN](ROSEN.md) | WWW2024原文及关键截图，ego整体关系与实际局部正负，真类数搜索及源码/读出缺口 |
| [S3-CL](S3_CL.md) | 正式原文核心机制/公开主代码已核，主脚本不对应完整论文机制；补核其真实节点负样本按不同DPMM伪原型筛选，兼有未知K与node-prototype语义对比 |
| [SACL](SACL.md) | TNNLS2025全文及优化算法已核；多投影头对同一对实例学习不同稀疏度的距离矩阵，共享编码器联合更新；正文详述图节点实验缺失，作为跨领域方法参照 |
| [SAGCL（AAAI2026）](SAGCL_AAAI2026.md) | AAAI2026；正式全文与不完整作者代码静态核查 ／ TAG中NodeMoE逐节点专家融合、FT/FP/LLM阶段任务及shuffle真实节点负 |
| [SAMCL](SAMCL.md) | IEEE TNNLS2025摘要＋论文链接代码静态核查；非对齐子图EMD/Sinkhorn、节点—子图判别及masked reconstruction；GAD任务，子图负而非完整节点负，重构核心，代码存在梯度/负筛选疑点，未运行 |
| [SCGAT](SCGAT_2026.md) | Chaos, Solitons & Fractals 2026；出版社摘要、Highlights、引言与框架片段；完整公式/作者代码未取得 ／ ICP/ICD节点InfoNCE、节点—社区中心CE、hub正则；K、真实负池与冻结线性读出待核 |
| [SCE](SCE.md) | KDD2020；图平滑隐式提供正向关系，负样本对组成稀疏图并共同最大化整体距离；固定传播＋可训练线性映射 |
| [SSGE](SSGE.md) | Neural Networks2025正式全文与作者代码静态核查 ／ 节点正样本对齐＋整体协方差匹配各向同性高斯；无显式负样本 |
| [SGCL](SGCL.md) | 原文及固定338e3646代码，项目单seed试运行记录，非作者结果复现；相似目标/实现差异 |
| [SIGNA](SIGNA.md) | 及PHASES引用链，作者稿与固定3436157核心实现复核；近邻角色学习，非直接难负挖掘 |
| [SimGRL](SimGRL.md) | 比较要求；正式原文triplet/真实节点采样及实验已核；代码、排除自身、归一及评价待核 |
| [SLGGCL](SLGGCL.md) | EAAI2025摘要/引言，local subgraph+global diffusion的node分类邻近，公式/负池待核 |
| [SMDGCL](SMDGCL.md) | 软件学报2026正式全文及消融；各通道共享匹配关系、真实负变化、GCLPS错引；源码/冻结待核 |
| [SMHCL](SMHCL.md) | 多跳观察的随机中心比较；原文已核，半监督邻近方法，不计无监督合规证据 |
| [SP-AGCL](SP_AGCL.md) | KDD2023论文与固定官方node代码已核；普通视图、特征kNN视图、对抗视图三组节点级对比，均保留身份正负规则 |
| [Sp2GCL](Sp2GCL.md) | 原文/既有节点代码已核 |
| [SPAN](SPAN.md) | ICLR2023；完整原文与作者代码 ／ 谱增强视图上的对称 node-global MI；代码负样本来自 corruption，主要贡献是视图增强 |
| [SPGCL](SPGCL.md) | ICML2026全文及作者同配代码静态核查；Dirichlet energy分工与低能量特征引导邻边Bernoulli正样本，其他真实节点为负；论文冻结线性/无类别数，代码评价与论文有差异；pair-level质量，非群体成员可靠性 |
| [SR-SPG](SR_SPG.md) | Neural Networks 2026；EMA原型引导与时间平滑自训练目标；仅摘要/预览级，负池、K、代码和冻结读出待核 |
| [SSD](SSD.md) | TKDE2026正式摘要、公开56e1da63主代码；共享教师学生、真实节点竞争及在线MSE，正式全文/消融和其他入口待核 |
| [STAR](STAR.md) | 原文、核心代码和少样本评价已核，任务适配/读出边界 |
| [Str-GCL](Str_GCL.md) | 原文、主代码/规则/实际读出已核，整体匹配与节点对应区别 |
| [StructComp](StructComp.md) | ICLR2024原文/GRACE固定代码已核；社区替代真实节点实例、原图推理与评价边界 |
| [Structural Entropy GCL](Structural_Entropy_GCL.md) | Intelligent Data Analysis 2026；已核出版社摘要/题录；结构熵编码树视图＋注意力边重加权视图，graph-tree contrastive loss；全文公式/负池/冻结读出/代码未核 |
| [Structure-Adaptive GCL（Zhao）](SAGCL_Zhao.md) | TNNLS2024；原文核心机制已核，截图/代码/真实K与协议仍待核 |
| [SUBG-CON](SUBG_CON.md) | 原文与固定Planetoid代码已核，margin/采样/读出差异；缺传统节点负，邻近参照 |
| [SUGAR](SUGAR.md) | WWW2021；完整原文与作者代码已核 ／ graph-level subgraph-global MI，但主任务和 RL reward 使用标签，整体是监督图分类，不能算无监督节点级 GCL |
| [SUGRL](SUGRL.md) | 正式原文及固定367271f7小图实现，多重真实负要求/上界detach、归一及读出差异 |
| [Topology_Preserving_Hypergraph_GCL.md](Topology_Preserving_Hypergraph_GCL.md) | *Topology-Preserving and Structure-Aware (Hyper)graph Contrastive Learning for Node Classification*（2025） ／ 摘要与附录 A 可读 ／ 图/超图结构视图仍使用单一节点级跨视图对比目标，附加结构敏感项 |
| [TriCL](TriCL.md) | 正式原文及固定主代码补核，原生超图三类任务/实际负置换，邻近参照 |
| [TS](Temperature_Schedules.md) | 跨领域，原文及SimCLR主代码已核；MoCo/评价实现待核 |
| [UGCL](UGCL.md) | 正式主文及消融，附录/源码/K/读出待核 |
| [UGCL（ICDM2022）](UGCL_2022.md) | 正式题录及作者稿v1、固定训练/读出代码，IEEE最终全文与测试隔离未认证；与UGCL（IJCAI2025）为不同论文，按发表年份与来源区分 |
| [UGCL（IJCAI2025）](UGCL_IJCAI2025.md) | IJCAI2025；正式全文与公式已核；未找到作者代码 ／ 同一pair uncertainty控制增强边与真实节点负权重；K-means簇数待核 |
| [UGT-GCL](UGT_GCL.md) | TKDE2024；摘要级，未取得全文/作者代码 ／ augmentation-free Graph Transformer、nearest-neighbor正样本、多尺度表示 |
| [URGC](URGC.md) | Information Sciences2026；无增强、负样本主导的均匀性自对比；节点实验使用未训练GNN，完整公式/代码未取得 |
| [USAF-GCL](USAF_GCL.md) | Pattern Recognition2024；摘要级，未取得全文/作者代码 ／ global/local语义视图与pseudo-homology；真实标签含义和负池待核 |
| [WCL](WCL.md) | 跨领域，原文两编码器相对难度及线性结果已核；源码/梯度边界待核 |
| [WLGCL](WLGCL.md) | 可读稿及固定7cd958dc实现，最终稿/实际依赖与真实类数输入边界 |

## 尚待核实的论文线索

以下仅为线索，尚未达到完整单篇方法资产的证据标准：

- [AGCL](unverified/AGCL.md)
- [ECLA](unverified/ECLA.md)
- [PUGCL](unverified/PUGCL.md)
