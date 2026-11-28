# Current Research State — W005-E 群体/成员关系、多粒度对象与跨层表示

> 2026-11-29，W005子工作，已完成30轮实质关联研究。**E方向阶段3：方向内部知识整合已完成。** S3.1统一学习过程地图、S3.2四个主题各两轮比较、S3.3作者实验与Suitable历史证据整合两轮、S3.4整体综合与发展入口均已完成，达到整体综合质量。形成四个相互交叉、层级不同的E内部研究观察入口及其作者/项目证据、反例和边界；它们不是互斥候选或优先级排名，也不等同于W005总体R2的四个跨方向入口。W005总体整合R2已吸收E阶段3成果；按总协调STATE，当前待B-S3.4方向整体综合，之后开展W005总体R3。E分支不再重复进行B/E/F交叉整合，也不自动进入方法构思、正式选题或训练。此前E方向内部整合R1/R2保留为S3.1地图及早期端到端材料，不再作为阶段3已完成的依据。从W005共同快照建立；继承的W005 R1–R4不计为本子工作完成轮次。

## 研究定位及恢复入口
- [W005 整体研究路线](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/W005_RESEARCH_ROADMAP.md) 与 [总协调 STATE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/STATE.md)：总过程、并行/汇合、用户判断与其他子工作。
- [main 共同指导](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/AGENTS.md)、[共同研究基础](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/SHARED_METHOD_DEVELOPMENT.md)、[任务定义](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/RESEARCH_TOPIC.md) 始终读最新，结合本分支 STATE 执行。
- 本次补充审查：[E分支语言与后续研究范围复审](W005_E_LANGUAGE_AND_SCOPE_REVIEW_2026-11-29.md)；[GCL术语与研究内容全面复审](W005_E_GCL_TERMINOLOGY_AND_CONTENT_AUDIT_2026-11-29.md)。后者是当前术语解释和高层报告用词的优先依据。
- 本入口：群体形成与利用、多成员参与节点表示学习、不同粒度对象及跨层/跨来源表示的形成和读出；保留正负关系、表示和任务等不同位置的研究空间，不默认群体竞争。不是固定论文题目。始终服务于完整无监督节点级 GCL 及冻结线性分类，遵守共同任务边界。

## GCL术语使用约定（2026-11-29更新）

当前高层报告和后续修订以[GCL术语与研究内容全面复审](W005_E_GCL_TERMINOLOGY_AND_CONTENT_AUDIT_2026-11-29.md)为准。核心约定：
- 主要使用“节点级实例对比”，并在首次出现时说明同一节点跨视图/观察为正样本对、其他节点表示作为负样本项。
- “其他真实节点负样本”只表示负向对象来自图中其他节点，不表示已知其语义类别不同；假负问题写作“潜在假负样本”。
- 区分负样本候选、实际进入损失的负样本项及其权重；避免“负样本分母”，改用“对比损失分母中的负样本项”。
- “群体”是跨论文分析的上位词；实际描述优先区分社区/簇、中心/原型、medoid、成员集合/子图、成员分配向量。
- “多粒度”描述比较对象单位不同；“跨层表示”描述同一节点在不同GNN层/传播深度的表示，不自动构成不同粒度任务；“多尺度”描述同类结构/表示的不同范围；“层次化”描述嵌套层级；“多视图”描述不同图观察/表示来源。
- “成员归属、成员贡献、成员可靠性、关系质量和稳定性”是分析维度，不是统一GCL标准量；只有方法显式计算时才描述为模型估计。
- 只有确实使用对比损失的目标才称“对比任务”；重建、分配一致性、熵正则、关系估计等称辅助目标/学习目标。
- 腐化负对象写作“腐化节点/图表示”，不称“假节点”；节点—图级摘要对象写作“节点—图级摘要”。群体身份伪监督、社区列对应和图实例身份等作者概念不与节点级实例对比混为一谈。

下方R1–R29历史记录可能保留当时的原始用词或阶段状态；它们用于追溯研究过程，不覆盖当前术语约定和顶部最新状态。引用历史结论时，按本节和最新复审报告解释。

## 单篇方法研究资产（2026-11-29，当前生效）
用户确认三个子工作同步采用[W005共同方法资产规范](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/W005_METHOD_ASSET_GUIDE.md)。恢复任务时先读[本分支单篇方法目录](w005_methods/README.md)及总指南的其他子分支最新目录；重要相关论文维护一份主文档，已存在则复用，证据缺口按研究价值补核。开展下一项关联研究时同步积累/修订单篇文档，关联报告引用主文档并比较完整学习方式；每轮更新目录、STATE、LOG。其他分支资产的新证据按归属提交待整合，不并发改写对方文件。
**资产历史与统计（当前口径）：** R1–R13、E14-M1–M10已建立E1–E5相关方法资产；E14-M11完成E1–E5专题覆盖复查；E14-M12完成E2多成员参与学习与E4多粒度任务的定向补强。新增及复用资产的逐篇证据状态以[方法目录](w005_methods/README.md)为准，不再在STATE顶部重复维护长篇论文清单。

当前本分支有**66份本地方法主文档**（64份图相关资产、2份跨领域资产；其中包含邻近任务、图级/超图、半监督和部分核查文档，不等于66个符合项目全部约束的GCL方法）。README索引表有69个条目：66份本地文档加3项跨分支复用入口（G-Zoom、GL-GCL历史机制报告、MERIT）；共享入口不重复计入本地数量。

跨分支重复主文档待总协调确认唯一归属：DCMSL、LCN、Str-GCL、CDLG在E/F存在并行建档或证据分散。本分支保留已有E侧研究证据，不在本分支擅自修改F侧文件；由W005总协调合并互补内容并确定唯一主文档入口。

## E方向研究地图（阶段3已完成）

> 本文件下方保留了各轮研究完成时的历史接续记录，其中“下一项”只表示当时的下一步，不代表当前待办。当前阶段、质量和接续以本文顶部状态摘要、阶段3进度表及S3.4完成记录为准。

总体路线A：分方向深入理解相互关联的成熟方法。R1–R13、E14-M1–M12已形成E1–E5关联研究基础。现正式按[阶段3工作安排](W005_E_STAGE3_INTEGRATION_PLAN_2026-11-28.md)开展方向内部知识整合：S3.1复用已有[统一学习过程地图](W005_E_INTEGRATION_R1_UNIFIED_LEARNING_PROCESS_MAP_2026-11-28.md)；S3.2开展四主题跨方法比较；S3.3整合作者实验与Suitable历史证据；S3.4形成整体认识和发展入口。此前[R2端到端比较](W005_E_INTEGRATION_R2_END_TO_END_FRAMEWORK_COMPARISON_2026-11-28.md)作为S3.2初步材料，不视为四主题比较已完成。

| 关联组 | 已有主要学习方式 | 当前覆盖判断与证据边界 |
|---|---|---|
| E1 节点与群体学习协同 | gCooL/HomoGCL/CSGCL；DPCAC/DCMSL/MCGRL/AUAR；CAP/CAGCL；CueGCL群体伪监督 | 机制覆盖较广；不再无边界搜索社区对比变体。重点比较不同群体作用位置、其他真实节点负样本的来源与参与情况、反馈及最终读出 |
| E2 多成员参与学习 | Community-CL成员分配列向量比较；GSC/FOSSIL子图匹配；N2N/NCLA邻域聚合与逐成员比较；MGDRL重叠ego-subgraph模糊聚合；CueGCL medoid伪监督；STAR集合表示；PASCAL/ROSEN高阶结构 | 主要成员参与方式已形成地图；严格项目适配仍弱。未知K、传统节点级实例对比中的其他真实节点负样本、成员集合对象及冻结读出仍须逐篇核实 |
| E3 群体形成与利用 | 固定分区、在线硬/软分配、可学习中心、跨视图/跨拓扑匹配、重叠/层次群体、medoid伪监督 | 形成方式覆盖较广；无标签粒度选择、错误分配反馈及群体间关系仍是开放问题 |
| E4 多粒度对象与跨层/跨来源表示 | MTGCL全局node-node＋局部结构比较；G-Zoom节点/邻域/采样子图；MGDRL node-subgraph/subgraph-subgraph；MLGCL node-node＋图摘要；LCN跨GNN层节点比较；S3-CL节点多跳表示与原型；HCL/HPoolGCL层次池化；复用F的G-Zoom、MUSE、FB-GCL等资产 | 不同粒度对象和比较方式覆盖较广，证据不均。重点保留各任务的负样本单位、共享编码器梯度和最终节点读出边界；多任务权重、训练调度与梯度协调主要与F交叉 |
| E5 高阶成员与结构模式 | TriCL/H²CL/PASCAL；CTAug/InfoMotif/ROSEN及相关motif、超边、ego结构 | 部分覆盖，保持开放；不为形式完整强设独立方法方向，按其实际学习对象和作用位置与E2/E4关联 |

横向问题仍保留：共同/个体语义及多来源表示分工（复用F）；结构角色与等价关系（复用B及PASCAL/InfoMotif/ROSEN）。它们不强制归入某一个E入口。注意几套名称不可混用：E1–E5是前期论文覆盖地图的五个关联组；本分支S3.4的A–D是E内部发展观察入口；W005总协调R2的A–D是B/E/F交叉后的四个跨方向发展入口。此外，E内部入口B（节点—群体代表比较）不是W005-B负样本学习子工作。S3.4的A–D与总体R2的A–D不是同一套编号；跨方向入口以[W005总体整合R2报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/W005_INTEGRATION_R2_CROSS_DIRECTION_LEARNING_ORGANIZATION_2026-11-29.md)为准。E主要研究群体/成员关系、不同粒度对象及跨层/跨来源表示怎样形成、参与节点学习并影响节点表示；F主要研究多个任务如何分配职责、协调更新、安排训练过程及形成最终表示。E仍需检查梯度路径和最终读出以确认对象的实际作用，但不把损失权重、训练调度和梯度协调本身定义为E的主要研究问题。四个发展入口是主要观察角度，不穷尽消息传递、节点信息聚合或图观察构造等其他作用。**S3.1–S3.4现已全部完成，当前接续归属W005总协调，与B/F最新成果汇合；E分支不自动启动新论文拓展、方法选题或训练。** 不能把邻近任务、摘要级线索或不满足项目约束的方法计为直接合规证据。

## R1 已完成工作及质量
[完整关联研究报告](W005_E_R1_NODE_GROUP_COLEARNING_2026-11-28.md)，固定报告提交 [490b7a23](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/490b7a23ce5b8d7c249db54214ee350e0c05ae48/research/W005_E_R1_NODE_GROUP_COLEARNING_2026-11-28.md)。
恢复共同指导及历史，复用gCooL R4完整原文/代码，补核HomoGCL论文/代码（a253ee1a）及CSGCL完整训练代码（23a0236c，原文机制与消融沿用既有核查）。三个方法群体分别承担独立学习对象、在线关系生成与辅助目标、固定节点竞争/增强先验；其他真实节点负样本池和反馈、最终原图GCN读出存在实质联系与差别。
- HomoGCL代码k-means中心停止梯度，但软分配及saliency可微，节点对比经原图H更新共享GCN；代码neg项包含跨视图身份B_ii，区别论文Eq9；README Cora mean邻居正质量，不能将代码版本与论文混同。预训练K独立超参，真实类别数只用于可选下游聚类及分类；最终作者选参协议未完全核实。
- CSGCL代码默认Leiden固定社区，不需真实类数，Team-up同anchor项抵消，是按候选强度重组真实节点竞争；作者主要收益来自增强，目标独立增益有限。新增核实实际训练、读出及分类器验证选择/周期test报告的协议边界。gCooL R4实际detach、K设置及代码日程等边界保留。
- 结合Suitable共享证据：W001局部难负不利和W004自身辅助近似收益，不否定群体共同学习，也不把辅助任务/群体代理当分类贡献。
质量：本轮目标基本完成，三种组织及实际梯度区别已清楚，足以横向进入E2；未覆盖E1全部方法，未达整个E方向可汇合综合质量。CSGCL PDF直开受阻，复用历史原文；作者代码只静态核查、未训练；未穷尽近邻或证实新贡献/分类增益。组划分和本轮方法选择是按STATE的常规研究判断，非用户确定选题。

## R2 已完成工作及质量
[关联报告](W005_E_R2_SUBGRAPH_MEMBER_COLEARNING_2026-11-28.md)（[固定版本ee5f5ec](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/ee5f5ecf7e62405d048f26adf8c4a34811a243d3/research/W005_E_R2_SUBGRAPH_MEMBER_COLEARNING_2026-11-28.md)）；[GSC主文档](w005_methods/GSC.md)、[FOSSIL主文档](w005_methods/FOSSIL.md)。按照STATE深入E2；恢复历史N2N记录，未在取得的旧direction-2记录中找到FOSSIL专篇。以FOSSIL原文明确前身GSC替代仅按主题选STAR/N2N，形成直接发展脉络。
- GSC：重叠局部子图保留成员及内部关系，WD/GWD学习，论文§4.2已写共享T，实际GWD用T_wd；缺传统真实节点负，代码按测试选encoder。FOSSIL：保留子图任务、加双向真实节点InfoNCE及共享权属性/结构融合；实际双步训练，gate停止梯度/固定表示后独立优化；FGWD成本及邻接、温度、采样等代码与论文有差异；v2节点池为成员并集。
- FOSSIL Table3作者消融显示FGWD+node比FGWD-only前三个同配图有益、CS略降；pooling cosine+node在CiteSeer和CS反而更好；缺同架构纯节点对比控制，不能确认子图任务独立增量。Table4解耦架构影响显著。代码LRE独立最大test，需改评价协议，不推断论文一定运行该版本。GSC/FOSSIL作者协议不同，不跨表排名。
- 与E1关联：群体可以是保留成员关系的比较对象，不只为节点提供归属、中心或选择权；同一节点能参与多个重叠子图任务，仍可保留节点身份区别。真实发展入口：整体成员任务与节点任务协同、重叠群体中学习职责、群体任务与最终多层表示形成配合。不预设OT、几何或增强为创新，不重做历史候选。
质量：E2首组目标基本完成；原文及固定主代码有实质新核，直接方法发展关系明确。部分截图受限，用arXiv补核关键图表；未运行代码/重新训练、未找到旧FOSSIL专篇、未覆盖STAR/N2N期刊版本及其他全部成员学习方式。未建立新方法独立贡献或分类增益；E整体尚未综合。可横向拓宽，避免围绕OT/子图变体收敛。

## R3 已完成工作及质量
[关联报告](W005_E_R3_MULTILEVEL_REPRESENTATION_2026-11-28.md)（[固定版本1b29333](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/1b29333358475c2c722184c2b57bcc385ef34c3f/research/W005_E_R3_MULTILEVEL_REPRESENTATION_2026-11-28.md)）；[S3-CL主文档](w005_methods/S3_CL.md)、[DCMSL主文档](w005_methods/DCMSL.md)。恢复EA-MGCL、MGRD、GL-GCL/LS-GCL旧记录，EA-MGCL关键全文仍不可得；选择S3-CL与CSGCL相关发展DCMSL，另复用F分支FB-GCL/H/Z，不重复建档。
- S3-CL论文：多尺度投影实例对比、混合尺度H直接语义原型目标、在线推断及EMA，作者Table3联合优于各单任务。公开main先平均输入、同向量self-contrast、固定KMeans；未调用另文件DPMM/EMA模型、无完整线性评价路径。不能以公开简化脚本对应作者表格，任务边界按论文/代码分别判断。
- DCMSL公开端到端代码：固定Leiden、同一投影上的真实节点对比和可微成员均值社区对比，最终原图投影前GCN。四个公开配置delta均小于1，在固定logit下削弱跨社区负竞争质量，相对增加同组候选份额；不把作者propulsive force动机等同实际行为。发现社区枚举编号参与统计、社区ID索引节点强度两处静态疑点；预计算JSON来源未核，NNI实际报告test accuracy/随机划分重生成；全文及独立组件消融仍缺，不能认定代码和论文完全一致。
- 关联认识：表示计算层次、学习对象粒度、任务作用位置、最终读出是不同维度。S3-CL论文群体语义直接训练H，DCMSL群体任务经投影和可微pooling影响成员，FOSSIL/FB-GCL学习最终融合表示。结合H/Z历史直接学习、W004自身辅助控制，研究不同层次任务协同与成员共同区别，不默认增加分支/损失或改变传播。
质量：E4首组基本完成，两个新主文档证据不对称；S3-CL正式PDF正文可读但截图和arXiv直开受阻，DCMSL原文公式/消融不可得，实际代码已核且未运行。EA-MGCL/MGRD/GL-GCL等仍有旧缺口；未证明新方法、分类增益。没有全量新训练或穷尽研究。

## 三轮轻量阶段检查
E1节点—群体协同、E2多成员参与学习、E4多粒度表示已分别取得首组实质进展；研究没有全部收敛到局部负分组或一种社区任务。E3虽已通过各轮了解不同群体来源，但尚未独立比较多观察群体形成/任务适配与群体作为压缩对象的作用。现有成果可供总协调部分吸收，未完成E方向综合，其他成员及多层方式不封闭。三轮形成的发展入口（共同与个体任务职责、实际成员参与、不同粒度对象的学习与最终读出、群体形成和任务匹配）有成熟方法依据，但尚非完整候选；不因已有先例否定方向或继续无界精读。用户可提前选择方法发展，当前不自行定题。

## R4 已完成工作及质量
[关联报告](W005_E_R4_GROUP_FORMATION_AND_LEARNING_2026-11-28.md)（[固定版本cd25727](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/cd25727bb58f38003dc5a0ed8a249e1112ecbd07/research/W005_E_R4_GROUP_FORMATION_AND_LEARNING_2026-11-28.md)）；[DPCAC主文档](w005_methods/DPCAC.md)、[IGCL-CS主文档](w005_methods/IGCL_CS.md)。按STATE补足E3，DPCAC正式预览/公开端到端代码，IGCL-CS原文/中型同配主代码，复用F的STAR。DPCAC全文/作者消融未得，IGCL-CS原文截图受阻、正文可读；所有代码静态核查，无新实验。
- DPCAC实际两个聚类都依赖当前投影表示，一侧结构约束可学习中心、一侧KMeans，双同组交集降跨视图真实负权；中心key停止梯度、s21=s12重复方向；群体strength作用于DeCA及负中心分数。a(t)=max(0,1-t/(.2*stride))使两群体辅助损失在四配置100/200/100/100轮退出，双聚类和真实节点负权继续，形成/利用职责不同；不主张日程独立增益。四公开K等于真实类数，需独立无标签粒度，测试最大指标与停止策略不合规，未见保存最佳encoder。
- IGCL-CS论文固定METIS划分、成员参照/邻社区关系/群体竞争，训练共同参数再换原图传播读出个体。缺传统真实节点负，传播压缩/潜在成员目标边界下仅邻近参照。作者Table5支持完整框架中的组内/组间关系与推理传播；公开代码pos(m,1)+neg_sum(m,)广播为(m,m)，实际混合各社区分母，粗图乘相似矩阵也非论文逐邻组目标，Cora公开lambda=0。静态数学辨析不等于实测影响；公开代码一次encoder后20个线性头，val条件下仍取max test，不能当20独立编码器种子或严格测试。
- 关联E1/E2/E4及历史证据：群体形成与群体的实际学习职责、不同训练时期用途、成员共同任务与个体最终表示形成可分别研究。F的STAR在线检索集合/不同成员正对/集合读出与E2有直接联系，原少样本评价不当普通冻结分类证据。不预设双聚类、OT、压缩传播或更多辅助损失为后续方法。
质量：E3首组基本完成，有实质代码/机制增量和作者证据边界。四个研究组均有首组成果（当时建议综合，现已被下方用户反馈调整）；未穷尽全部方法、未完成方向综合、未证明新方法及分类收益。发现并行DCMSL重复文档（E、F同一作者版本），不再新增副本，待协调归属。未正式选题/训练。

## R4 后用户反馈：暂不进入方向内综合（当前生效）
用户明确指出“不要太早进入综合，我认为这个方向还有很多论文”。重新审视：E1–E4每组仅首轮，9份主文档的证据层级不一，早期研究较集中于社区、子图和群体作用；不同层次表示、跨粒度组织、成员共同任务、层次/重叠群体和非社区结构模式仍有重要机制与论文未充分研究。四组均有进展不是方向覆盖充分的证据，原R4报告及此前阶段检查中建议下一轮综合的安排由本节替代；历史事实与已核证据保留。当前仍处W005路线A，继续开放关联成熟方法研究，不设固定总篇数、每组一轮或完成时间，不根据已有少数论文过早排除方向。可做局部比较与阶段检查，但不提前进入正式E方向综合或方法选题。用户决定何时具备综合基础。

### 扩展后的研究入口（可重叠、继续增补，不是固定论文清单）
| 研究入口 | 目前真实缺口与后续可调用线索 |
|---|---|
| E1 节点、邻域、子图、社区与全局的任务组织 | 不能只看社区。优先恢复N2N CVPR2022/TPAMI2024负样本版、SUBG-CON(ICDM2020/KAIS2022)、LS-GCL(Neural Networks 2024)、GL-GCL(Physica A 2025，全文受限)；扩展MCGRL (Science China Information Sciences 2026, DOI 10.1007/s11432-024-4467-3)、Multi-Scale Self-Supervised Graph Contrastive Learning With Injective Node Augmentation (TKDE 2024, DOI 10.1109/TKDE.2023.3278463)。区分单节点负、区域/摘要负、任务适配和实际读出。 |
| E2 多成员参与学习与多对象关系 | GSC/FOSSIL仅覆盖一条整体匹配脉络。复用F的STAR集合函数及少样本边界、RELGCL相对群体比较；恢复历史QARe等集合关系线索（准确题录/适配先核）；进一步寻成员关系、结构模式、多个群体之间共同判别的完整GCL，而非继续局限OT。 |
| E3 不同尺度、层次和重叠群体 | DPCAC/IGCL-CS只是两种形成方式。HPoolGCL (2026, DOI 10.1049/cit2.70096)、Structural entropy based graph contrastive learning for node classification (2025在线, DOI 10.1177/1088467X251395501)、MTGCL (2026, DOI 10.1007/s40747-025-02219-7)可探索池化层次、编码树和多尺度局部结构；HAUL (2026, DOI 10.1016/j.neucom.2026.133691)明确无负，仅作邻近机制；EA-MGCL仍是原文受限线索，不由摘要补写。 |
| E4 表示层、学习职责和最终表示 | 继续恢复LCN (Neurocomputing 2026, DOI 10.1016/j.neucom.2026.132736)、ASP 2023/2025、MUL、Str-GCL等历史资产，联系S3-CL及F的H/Z、FB-GCL；研究编码层次/跨层目标、独立及共享表示、融合和实际读出，不能全部理解成多个传播尺度或多分支。MHGCL-HA (Pattern Recognition 2026, DOI 10.1016/j.patcog.2025.112055)是多头/子空间新线索，按用户偏好不以增强本身为主。 |
| E5 高阶成员关系与跨粒度交互（开放邻近入口） | TriCL (AAAI 2023, DOI 10.1609/aaai.v37i7.26019)、H²CL（历史超图代码核查）、SE-HSSL等考察节点—群体—成员的不同目标与高阶关系；超图、异构图、图级方法的学习思想可参考，但不能冒充普通同配属性图节点级实证或原样符合任务。优先直接相关普通图，必要时跨域，不默认重启D001传播—对比协同。 |

此次覆盖复查参考[历史机制索引](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/LEARNING_MECHANISM_INDEX.md)、[第三阶段扩展记录](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/PHASE3_A_B_CANDIDATE_EXPANSION_2026-11-25.md)，并定向公开检索核对部分2024–2026论文题录/摘要（如MCGRL、MTGCL、LCN、HPoolGCL、结构熵编码树、TKDE多尺度注入、MHGCL-HA）；没有重新阅读全文、核实现或宣布这些论文均满足任务。已有完整主文档直接复用，部分机制、仅题录线索和原文缺口明确区分。此表非穷尽，后续继续寻找此前遗漏的近期/成熟论文，不限于上述名称及E1–E5。不批量建立空文档，不重复历史无效大综述。

## R5 已完成工作及质量
[关联报告](W005_E_R5_LOCAL_GLOBAL_MULTIGRANULAR_LEARNING_2026-11-28.md)（[固定版本10f676b](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/10f676b80701ae6bec356ff12db9bc1915f7477f/research/W005_E_R5_LOCAL_GLOBAL_MULTIGRANULAR_LEARNING_2026-11-28.md)）；[SUBG-CON](w005_methods/SUBG_CON.md)、[LS-GCL](w005_methods/LS_GCL.md)、[MCGRL](w005_methods/MCGRL.md)。按用户要求扩展非社区式局部/全图学习组织，选择SUBG-CON和有原文比较依据的LS-GCL，以及相关近期MCGRL（非已证LS-GCL直接后继）。恢复历史LS/GL报告，重核原文/必要代码；当前12份主文档不代表充分覆盖。
- SUBG-CON：固定PPR子图，中心与群体摘要margin对比、共享GNN、最终各子图中心H。公开代码8b66f25的PPR有限步/度归一、无论文skip、margin=.5（论文.75），实际MarginRankingLoss方向与印刷公式区别；固定摘要比较不同中心，负摘要不等同传统节点负；验证决定停止/记录，同时周期打印test。邻近学习方式而非合规底座。
- LS-GCL：v1原图节点、局部中心、子图摘要三种对象两两对比，L_NG含真实异节点；共享编码器；截图确认margin方向疑点、正式全文/作者仓库404及fine-tune表述使严格冻结读出仍待核。复用既有研究并补正，不算从零读过未见全文。
- MCGRL：正式2026论文三个拓扑、全局H/聚类细化局部Htilde及实际融合Z，MP1对EMA全局目标、MP2同/跨拓扑真实负分开分母，SIoU跨分区匹配成员重叠最大群体并在原H上对比；不同于DPCAC交集负权、DCMSL同分组群体对比。作者Table3去SGNN与SIoU/仅去SIoU/完整 Cora83.5/83.8/84.6，CiteSeer74.1/74.6/75.2，PubMed81.4/81.8/82.5。§4.2明确预训练K-means使用真实类别数；原方法不合规。代码/附录与精确聚合、dist定义和冻结/选参未核，截图核实主文，不夸大作者增益。
- 扩展线索见R5§4：N2N负样本版本及TKDE多尺度注入、GL-GCL/SLGGCL、MHVGCL（已有线索复核）、SR-CLIB 2026、多粒度MLP 2025、MLG-CPC IJCAI2023及GBGCL TPAMI2026（后两者邻近任务）等，证据分层，不批量建空文档。未完成N2N期刊版及其他层次/跨层表示研究。与历史实际反例、FOSSIL/STAR及H/Z相关，实际学习职责与最终读出要同时研究，不缩成复杂分组或正样本变体。
质量：本轮关联研究有新核完整机制和实质扩展，三个主文档证据不对称，未运行作者代码、未训练，非正式方向综合/新候选。R4后用户反馈继续生效：不因5轮/12篇或组数直接综合；继续拓展，正式综合由用户判断。

## R6 已完成工作及质量
[关联报告](W005_E_R6_HIERARCHICAL_MULTISCALE_LEARNING_2026-11-28.md)（[固定版本eb0fbe0](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/eb0fbe0755f47fe009c537aef8912ebfe29d7eed/research/W005_E_R6_HIERARCHICAL_MULTISCALE_LEARNING_2026-11-28.md)）；[HPoolGCL](w005_methods/HPoolGCL.md)、[HCL](w005_methods/HCL.md)、[MTGCL](w005_methods/MTGCL.md)。选择HPoolGCL及其真实相关前序HCL、保留实例竞争的MTGCL，恢复历史索引；结构熵编码树节点GCL原文仍受限，保留线索。新增三篇主文档（MTGCL为历史补核）；F的ASPECT/MHGCL-HA已存在，后续直接复用。
- HPoolGCL论文原图无负身份匹配，粗层保留节点与上次原图自身匹配、累计舍弃的真实节点作负，HiCR约束相邻层。公开ab39573中pool输出特征弃用、fitness参数实际未参与loss，只由离散索引决定重编码；可见路径缺直接评分梯度（自定义layers_pyg.py缺失，未运行，不断言作者全部结果错误）；共享encoder变化仍可改变下一轮选择。实际HiCR归一化/系数和论文有差别，训练loop eval状态及按test最大选encoder epoch有边界。Table8随机池化也有实绩，HiCR增益有限；不把池化复杂性或删节点当创新，缺完整传统实例负，仅邻近参照。
- HCL正式原文：多通道非共享权、L2Pool选择嵌套结构、各尺度内部节点—图摘要BCE再联合，不等于显式跨层节点对比；属性shuffle负不符合传统真实节点负。Table6扩散输入1/2/3/4尺度 Cora83.0/83.2/83.5/83.7，CiteSeer72.4/72.8/73.0/73.3。未找到可确认作者代码/精确读出，原文作者协议不外推。
- MTGCL原文：BFS各中心树边并集，全图跨视图实例NCE+树视图逐邻接节点的独立结构CE；共享GCN/投影。Eq2及局部1-hop正/≥2-hop负定义有歧义、Eq13反向分母疑重复、预设增强概率非动态。作者Table4去TV/完整 Cora83.3/85.3、CiteSeer72.1/76.4、PubMed86.7/86.4、DBLP84.2/85.1；未隔离结构loss，不能认为树结构普适有益。未取得官方实现/精确最终读出，作者LR与验证选参仅论文证据。
- 关联认识：选择节点嵌套层次（HCL/HPoolGCL）、群体聚合（IGCL-CS/DCMSL）、树关系另设节点任务（MTGCL）、不同编码表示层是不同机制；层次选择如何进入实际学习、节点职责如何变化及目标反馈路径值得研究，不默认去负/复杂池化/增强或改传播。扩展CGCL(KBS2025)、结构熵树、SEGA图级、HAUL无负、HCCH/ASHGCL异构等有出处线索，见R6§5；不算已精读。历史实际反例仍保留。
质量：R6关联研究基本完成，有实际新核机制和反馈路径差异；HPoolGCL缺池化实现、HCL/MTGCL代码未得、结构熵节点GCL全文受限。未运行代码、新训练或正式选题。六轮/15份主文档非覆盖完备，不启动正式E综合。下一轮拓展编码表示层而非继续局部池化/树结构变体。

## R7 已完成工作及质量
[关联报告](W005_E_R7_REPRESENTATION_LAYER_LEARNING_2026-11-28.md)（[固定版本dd9750a](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/dd9750a30554f790eefbf47c6016ecc49b44ad06/research/W005_E_R7_REPRESENTATION_LAYER_LEARNING_2026-11-28.md)）；[LCN](w005_methods/LCN.md)、[Str-GCL](w005_methods/Str_GCL.md)、[ASP-adaptive](w005_methods/ASP_adaptive.md)。利用历史A路线/属性结构关系研究，LCN及Str-GCL为核心，ASP-adaptive为关联对照；新增3份主文档但不计作3篇新发现。复用F的MUL、ASPECT、MHGCL-HA、FB-GCL/H/Z，未重复建档。
- LCN正式原文及5639096代码：原图单编码链X-H1(.01)及H1-HL(1)双向真实层内/跨层节点NCE，两端可微，读最深层未投影H（最后残差加法之前输出）。Wide公开脚本if dataset == 'PubMed' or 'DBLP'恒真，所有三项均走单向half_CL_loss，保留真实负但与论文双向有差别。Table5 Cora 1–6/2–6/3–6/4–6/5–6的最终读出84.2/81.5/80.3/76.4/75.7；Table8残差网络本身收益重要，匹配残差GRACE后LCN 3/4图更高，PubMed反例；Table6 PubMed仅跨层负85.5>full85.2。固定预训练与train-only CV、同encoder重复3下游划分，非3独立encoder seed；仍有dropout。
- Str-GCL原文及ff89406代码：保留主真实实例任务，辅助规则MLP单视图真实节点self-contrast及共享投影的整体矩匹配，最终只读主GNN。可训练alpha/beta、q正标量在归一self-loss相消（历史已核），匹配路径仍可作用，规则MLP实际用增强原X而非PCA输入；LGTC细节/作者脚本权重有边界。新增理解整体匹配不识别成员逐行对应（行重排不变），不能由分类提升证明特定节点规则传递。Table2作者匹配目标贡献明显，但Cora仅规则不优于去两项，未核无规则同架构控制，历史W004自身辅助是重要对照。固定预训练、训练内LR CV；十次下游划分非独立编码器seed。
- ASP-adaptive 2025继承历史全文机制，本轮摘要/固定a6db067主要代码；w无sigmoid，结构sigmoid权未归一，实际loss参数错序导致l1加权属性项、tau2/l2未用，最终h0+h1+z1无额外融合目标；读出坐标方向与分支内部关系目标须分别理解，非实测冲突。embed前未eval、eval.py语法错误，无法原样复现。未重获2025全文及完整数值消融，不声称本轮重新全读；ASP2023前序为历史比较。
- 关联认识：同一编码链层间学习、独立辅助表示训练后舍弃、模块内任务后实际组合、最终融合直接训练/门控学习依据，彼此真实不同；与历史H/Z、F的MUL等相联系。继续保留真实节点负、无真标签/类数和冻结评价边界；不默认加深/多头/加损失、统计/传播/增强为创新。新定向线索CGKS(KDD2023，Str-GCL明确引用)、MLGCL、G-MLP、GCL-LRR(UAI2026)、图级MLVCGCL（2027卷期预排）见R7§5；不是已完整核查或都合规。
质量：指定关联研究基本完成，主要增量是历史资产迁入/核验、Wide条件错误与实际训练职责/读出关联；不是新读3篇此前未知论文。18份主文档非覆盖完备，E2多对象及E5高阶成员关系仍明显不足，继续拓宽。代码仅静态检查，未运行、未训练、未选题；用户暂缓正式E综合要求继续生效。

## R8 已完成工作及质量
[关联报告](W005_E_R8_HIGH_ORDER_MEMBER_RELATIONS_2026-11-28.md)（[固定版本6292279](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/629227916034719d4cd34463e43b29f62fe06013/research/W005_E_R8_HIGH_ORDER_MEMBER_RELATIONS_2026-11-28.md)）；[TriCL](w005_methods/TriCL.md)、[H²CL](w005_methods/H2CL.md)、[PASCAL](w005_methods/PASCAL.md)。按STATE研究三粒度成员目标及普通图高阶结构对照；前两篇复用历史机制并补核，PASCAL新核正式原文，不计3篇全新发现。
- TriCL正式原文及22ecbc2代码：原生重叠超边、节点/群体各自跨视图身份NCE、成员关系原H为正/论文非成员负；实际成员负由全局置换，可仍是真成员或固定点。群体仅共同存活，成员正按目标侧存活筛选原始关联，singleton用于编码不进群体目标，节点真实全量跨视图负保留。静态分析给出关系负仍为真实成员的边际概率（节点所属可用群体比例、群体人数比例），非实测或新候选。作者Table2三类联合7图中6图最佳、仅成员较弱；Cora-C/CiteSeer/DBLP仅节点80.23/70.28/90.88，节点+群体81.45/71.38/90.94，完整81.57/72.02/91.12；NTU2012非全优。原始超图冻结节点线性，默认5 encoder seed×20划分，未见默认test选择，外部选参未核。超图数据不等同普通Planetoid。
- H²CL正式摘要、历史完整代码及809bc0b关键补核：两个仓库models.py投影/三类loss尾段5075字符一致，实际改动在成员选择和贡献，不在目标。原X/H固定相似度指导累计删除；当前隐藏初次均值相似度双向归一并加权成员，再回节点（beta=1，无detach）；成员正仍用原H，被增强删的关系仍可能参与。保留真实节点负及冻结读出；公开路径/flags及多轮删除边界未实跑。正式原文仍受限、作者表格/理论未得，不推断组件独立效应。超图/传播增强仅作邻近，不恢复D001。
- PASCAL普通图预统计中心所处6种motif，实例sum、类型内mean、类型间mean/attention；mean可化为成员出现次数加权，非独立群体或成员对比。concat Eq7先聚合再原图传播、replace Eq8替代传播，Alg4名称与公式有歧义。保留GRACE式同/跨侧真实异节点负，原图H及作者线性分类；Table4 concat相对作者GRACE六图均高，但Computers/Photo未达作者MVGRL，replace在三图优于concat，不夸大普适。官方代码未找到、实际冻结/早停和选参待核。主要贡献位于聚合，不默认复用传播机制。
- 关联认识：群体参与表示形成、群体自身比较、具体成员关系比较是不同职责；联系gCooL/DCMSL/FOSSIL及F的STAR、历史实际反例。扩展GCHL、DualCL、HyperDepth、HyperCFN（Eq23有真标签CE，非无监督）及HAGCL等可追溯线索，见R8§5，不当已精读成果。保持研究开放。
质量：R8达到局部关联研究目标，21份主文档并非充分覆盖；普通图显式成员/多对象学习仍有重要缺口，PASCAL不是独立成员对比，H²CL全文和PASCAL源码/严格协议待核；未运行代码、新训练或正式选题，继续拓展而非正式综合。

## R9 已完成工作及质量
[关联报告](W005_E_R9_NEIGHBOR_SET_RELATION_LEARNING_2026-11-28.md)（[固定版本9bcfb64](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/9bcfb6430d1928db2c0de5d3b6e382653ecfae2b/research/W005_E_R9_NEIGHBOR_SET_RELATION_LEARNING_2026-11-28.md)）；[N2N](w005_methods/N2N.md)、[NCLA](w005_methods/NCLA.md)、[QARe](w005_methods/QARe.md)。N2N恢复旧direction-2记录并核会议/期刊全文、预印本URL表及固定旧代码；NCLA普通属性图多成员对比与QARe跨域集合关系为有明确证据的不同学习组织。不声称3篇全新GCL发现。
- N2N明确CVPR2022含负、TPAMI2024含负及新增NF-N2N、JL/URL边界；传统真实节点竞争保留在surrogate分母（含自身、选中邻居），TAPS-1单邻居与top-k/全邻域组合不同，原文输入聚合与实际编码后聚合需区分。公开d3df730旧URL用真实类数作为预训练末层维度且进入loss，尽管最终读隐藏H仍不合规；实际原始点积与原文cos、分母partition及评价边界保留。预印本Table2 URL Cora/CiteSeer/Photo TAPS1 84.66/77.44/89.40，TAPS3 87.96/78.36/90.61，全邻域88.20/79.54/91.08；PubMed TAPS5优于全邻域，不普适。正式PDF正文可读、截图受阻，精确表值使用预印本，不称核完期刊最终实验代码。
- NCLA正式原文及f60de4b实际GAT多头、双向真实邻居比较：同身份+同/跨头邻居为正，非邻接真实负保留，但原完整传统实例负关系改变。平均正exp项与N2N先聚合向量不同，除以2d+1在固定图时仅加log常数，不改变对表示梯度；实际固定首头pivot非原文随机，最终拼接头，按无标签train loss选encoder、冻结LR（20划分不是20独立encoder，少标签协议）。Table4作者NCL相对InfoNCE有收益，非项目同协议证明。非默认增强/传播研究。
- QARe ECCV2022原文/8a679cd视觉SimCLR代码：集合是batch两观察、实例任务保持真实负，额外谱正则不使用显式对应gt，对任一集合重排行列不变。实际相似度版本同序谱点积符号有正文依据，不误判错误；余弦截断也改变普通作者baseline，非单变量集合正则控制。作者视觉分类收益、冻结backbone已核；非图节点实证、ReID身份任务与SparseCLR额外路径不混入，不重启谱几何/重理论方向。
- 关联认识：组合表示、逐成员相似度、集合内部关系与完整集合匹配分别承担不同职责；联系FOSSIL/STAR、旧H/Z和实际反例，保持传统真实实例负和未知真类数硬边界。新/既有待核线索CGKS、TKDE多尺度注入、LOCAL-GCL、CL-GCL、SMHCL、GraphNP、C-AFGCL/DNGCL见R9§5，摘要不计实核。发现F近期LCN/Str-GCL重复建档，待总协调统一归属。
质量：R9局部任务完成，三份主文档累计24（23份图方法＋1份跨域），非覆盖完成或合规基线清单。代码均静态检查，未训练、未选题，继续拓展，正式综合由用户判断。

## R10 已完成工作及质量
[关联报告](W005_E_R10_NODE_GROUP_GRANULARITY_LEARNING_2026-11-28.md)（[固定版本26324d1](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/26324d1c01f1124433c7bc7b352f8e4182d4406e/research/W005_E_R10_NODE_GROUP_GRANULARITY_LEARNING_2026-11-28.md)）；[StructComp](w005_methods/StructComp.md)、[DKGCCL](w005_methods/DKGCCL.md)、[CL-GCL](w005_methods/CL_GCL.md)。恢复三分支最新目录及共同指导。CGKS、编码树GCL及TKDE多尺度注入只取得题录摘要、正文受限；依据证据调整为作者明确关联的StructComp→DKGCCL，另核CL-GCL同名公开代码。本轮聚焦节点—群体双粒度，并未完整覆盖不同嵌套尺度。
- StructComp ICLR2024原文/GRACE主路径固定fa5d0954：训练社区均值及DropMember，共享MLP上的社区身份对比，原图GCN推理；不保留传统节点负。代码floor(size/2)抽取及单成员空均值静态风险，周期test暴露、50划分非50独立预训练。作者表中部分底座/图收益不普适。
- DKGCCL AAAI2026原文/扩展附录及992ba40a：个体核与群体核组合；真实成员可分别贡献，非纯社区负但也非传统节点级实例对比任务。同配加和实际个体正只所属群体、均值/全节点和尺度不同；共享Linear和原文双投影、SmoothL1蒸馏及最终MLP读出有差别。作者表及附录显示传播/蒸馏也贡献，不能把相对StructComp提升全归双核。附录D.3类数指导社区粒度、实际线性test-max保留不满足严格任务。更正过往仅称社区负的粗略理解。
- CL-GCL ICML2026正式摘要、固定4d5ccef5同名公开代码：未获全文且未独立认证作者最终官方实现；共享GCN原图/粗图共同编码、群体anchor与成员正/其他群体负。标量ridge后自归一化使正常有限成员权重恒1；成员正和未归一、群体负均值、ε默认10，非成员自适应差异。原图冻结节点读出及周期test评价；未核作者数值和完整协议。
- 三种真实学习组织不同：群体替代个体、群体/个体在同一比较中共同作用、群体作为多成员锚点。与DCMSL、FOSSIL、TriCL保留真实节点任务的方式建立关联；三者均非直接合规底座，不以传播压缩、蒸馏或修复权重作为新贡献。历史匹配正目标、局部困难负和辅助对照仅供判断。
质量：本轮完成2篇原文及关键代码＋1篇摘要/同名实现部分核；累计27份主文档不是充分覆盖或合规基线数量。未运行代码、实验或正式选题。原计划三条待核入口保留；下一轮拓宽潜在语义因素及表示分工，不提前正式综合。

## R11 已完成工作及质量
[关联报告](W005_E_R11_LATENT_FACTORS_AND_REPRESENTATION_ROLES_2026-11-28.md)（[固定版本4ad4dc3](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/4ad4dc3013ed42ccf81efc2319bd406bbf65dc41/research/W005_E_R11_LATENT_FACTORS_AND_REPRESENTATION_ROLES_2026-11-28.md)）；[CDLG](w005_methods/CDLG.md)、[SMDGCL](w005_methods/SMDGCL.md)、[DGCL图级](w005_methods/DGCL_graph.md)。恢复旧A路线及B/E/F目录；复用F的ASPECT/COIN/E²GCL和历史MGRD报告，避免重复文档。实际新发现近期SMDGCL，补CDLG历史证据，并选择DGCL图级实例条件因素学习作邻近对照。
- CDLG正式题录IEEE CYBER2023、arXiv:2306.11344及32b1c1f代码：每条边在通道间softmax路由，同身份同通道正、节点置换负、同节点通道置换负；代码实际CI循环每次覆盖并加最后NS项，最终仅(CI_last+NS_last)/n，仍有最后CI梯度但非完整设计。增强固定、路由累加与原文字面式、设备/seed有边界。真实异节点采样负、无预训练真类数、冻结原图拼接与val选LR；作者无NS/CI匹配消融，不当成通道排斥已证实收益。出版社正式PDF未单独取得。
- SMDGCL软件学报2026-09-18在线，正式全文/关键截图已核：DisenGCN式通道路由，各通道共享同一Pos/Neg匹配矩阵、分别计算每个正对与负质量的比较，再平均；没有独立的原始身份目标或逐因素样本匹配、无显式CI。真实异节点负存在，部分原负变正，不原样保留完整实例负；作者K非真类数。GCLPS引用[38]实为DNGCL，另核题名相关GCLPS DOI 10.1016/j.asoc.2026.114773，全文受限，不能代填精确规则。未找到可确认SMDGCL源码、冻结和严格评价待核。作者Table3相较GCLPS有Computers下降/PubMed持平；Table5去解耦/去匹配/完整Cora81.8/81.2/84.6、CiteSeer71.4/71.9/74.2；Table6 CiteSeer更低通道相关的去匹配版分类反而较低，代理独立性非普适分类价值。
- DGCL NeurIPS2021图级正式全文：不同图由因素原型先验p及每因素的身份比较证据构成q，联合组织因素学习，区别通道排斥、共享关系与最终融合。作者Table2均匀p/单因素/完整MUTAG89.3/86.5/92.1、NCI1 78.5/77.7/81.9；均匀p不是所有后验权重相等，图级SVM与其他真实图负不能作节点级证据；无可确认源码，Eq5/8分母有别，精确梯度待核。
- 联系ASPECT的通道成本作为最终融合依据（成本目标detach，不是逐通道loss独立训练）；COIN/E²GCL实际任务不同；MGRD原文仍不可得，仅复用历史摘要/审稿回复证据。局部认识：同一个节点多个表示不等于真实语义恢复；区分通道形成、实际任务、学习作用及最终读出，避免以更低相关或更多分支代理分类。历史W001/W004及匹配目标实测边界保留。
质量：本轮三份方法资产累计30份（含图级/跨域邻近及部分核查）；潜在语义因素局部研究有实质进展，但不同因素下实际成员关系学习、共享/互补节点表示与嵌套层次仍有缺口。未运行代码/实验、未选题，不进入正式综合。

## R12 已完成工作及质量
[关联报告](W005_E_R12_STRUCTURAL_PATTERNS_AND_MEMBER_TASKS_2026-11-28.md)（[固定版本2987026](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/2987026ae7e27be7a41357c32a25d148d444d42a/research/W005_E_R12_STRUCTURAL_PATTERNS_AND_MEMBER_TASKS_2026-11-28.md)）；[CTAug](w005_methods/CTAug.md)、[InfoMotif](w005_methods/InfoMotif.md)、[ROSEN](w005_methods/ROSEN.md)。按STATE恢复PASCAL/FOSSIL及三分支目录，因GCHL、MHGCL全文受限，自主换为结构模式直接参与辅助任务的InfoMotif和ego-network成员整体关系推断的ROSEN。三种完整学习组织作对照，不虚构直接继承关系。
- CTAug WWW2024 v2 HTML/00c5fe1实际节点主代码：core/truss凝聚结构先验改变观察和可选标识编码，普通双向真实节点级实例对比保持；代码method含GRACE时uniform删边不使用凝聚权重，GCA加权路径不同，both独立两模型训练后拼接，不能将作者全部增益归于该公开GRACE路径的凝聚保留。Table4 CS/Physics/Computers作者GRACE→CTAug92.83→92.96/95.56→95.68/86.96→87.59；作者节点收益较图级小。原图冻结线性，外层周期test选择encoder不满足严格协议；空if分支静态语法风险，未运行。
- InfoMotif ICDM2020/KAIS2022扩展版原文及cca1ffa会议代码：共享GNN、motif类型门控/实例成员聚合、辅助判别和节点敏感融合；期刊描述中心内部多实例摘要，会议代码先平均同中心实例，再取中心batch类型摘要，与期刊公式不同。任务/样本权重返回副本detach，分类融合可微。腐化属性负、先BCE后真标签CE及val选择，完整半监督非冻结，不合规。作者表值取可读正文，PDF截图超时；不能把会议代码当期刊实验证明。
- ROSEN WWW2024原文/关键页截图：每中心ego-network整体自表达块关系推断，取中心亲和行回原有邻边，交替更新关系与encoder；Eq11/12推断关系分别进入GCN与局部加权邻居正/其余节点负，原始完整实例身份任务未证保留。作者Table4 Cora/CiteSeer两处原关系84.65/73.68、仅对比推断85.77/73.94、仅编码推断85.63/73.79、完整87.72/74.13。k搜索上界依真实类数；官方源码与精确冻结读出未得。不能外推项目收益或重新开启D001。
- 比较观察先验、编码来源、独立结构任务、成员关系推断与集合对比的不同职责；复用F Local-GCL/GTCA、B GRAPE等。发现F新增CDLG与E-R11重复主文档，CI实际仅最后跨通道负及最后NS证据待总协调归并，未改对方分支。
质量：本轮33份主文档累计，不表示33个合规方法或充分覆盖；GCHL/MHGCL及多类型成员直接共同训练的普通图证据仍待拓宽。H-GCL、LineGCL等留待核线索，未补写机制。未运行代码/训练/选题，不进入正式综合。

## R13 已完成工作及质量
[关联报告](W005_E_R13_CROSS_SOURCE_REPRESENTATION_COORDINATION_2026-11-28.md)（[固定af13837](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/af13837ad0e3a03b6f1348ae0f7d6f3f44c52d62/research/W005_E_R13_CROSS_SOURCE_REPRESENTATION_COORDINATION_2026-11-28.md)）；新增[ASP2023](w005_methods/ASP_2023.md)、[AMPGCL](w005_methods/AMPGCL.md)、[CAMEL](w005_methods/CAMEL.md)，补核[ASP-adaptive](w005_methods/ASP_adaptive.md)。恢复F的FB-GCL/MUL/GTCA/ASPECT等，不重复建档。GCLPS/LineGCL仅得预览，暂保留。自主选择原生多视图CAMEL作邻近关系学习对照。
- ASP2023正式PDF/63ef805固定代码：AP原本已先组合属性项及原图表示再对比，SP局部/固定高阶，另以两模块原图表示跨模块身份对比，真实异节点负保留。实际两同空间负和一侧跨表示质量，tau1共同，非标准双向GRACE；同配代码三活跃模块，最终求和未直接承担融合目标，embed未eval。作者关键模块消融为异配图，不能外推同配独立收益。
- ASP-adaptive2025正式版文字镜像补核：节点自适应属性组合、多尺度结构、删除跨模块对比；原文Eq11线性w无显式范围，Eq10与实际代码系数作用位置有差别。Fig1作者Cora/CiteSeer共享信息与准确率非单调，Fig5文字支持两模块作用，精确柱值及原PDF图像缺失。原R7代码评价边界保留。
- AMPGCL2024正式HTML/f90ca32：与ASP相近三项真实节点级实例对比任务，另Jaccard邻居关系重叠辅助预测。Table2相较ASP完整配方有收益；Table5各λ表现不一致。实际y(N,1)和目标(N,)的MSE广播，使节点预测拟合全局目标均值而非自身目标，不能把作者提升归因节点特异性；原图/属性图表示及实际Transformer、求和读出、未eval、train/test潜在重叠及test-max均已记录。不以预测或修复代码为新方法。
- CAMEL IJCAI2025原生多视图图主文：各视图成员关系分别进入视图内/跨视图对比，区别GTCA取交集及SMDGCL共用关系。部分异节点由负变正，传统身份任务未证原样保留；原生多视图半监督下游、附录/源码与最终读出缺口，非普通同配冻结直接证据。
质量：三新增一补核，本地36份资产含邻近和部分核查，不等于合规方法数。R9–R13轻量进展检查：多对象、层次、因素、结构模式与来源协调覆盖拓宽，仍缺群体语义形成与个体区别协同的进一步普通图证据、共享互补及嵌套层次。下一轮不重复属性图融合，不自动正式综合。所有代码静态核查，无新训练或选题。

## R13 后专项覆盖审查（2026-11-28，当前执行依据）

[覆盖审查报告（固定版本）](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/9f2ba70fb86d3b8d0a21a65e950d251c6f9be10d/research/W005_E_TOPIC_COVERAGE_AUDIT_2026-11-28.md)。应用户要求，比照 W005-B 专项覆盖复核，检查本地36份方法主文档、R1–R13关联报告、历史文献索引/机制索引、B/F方法目录，并作外部定向检索及核心引用链复核。此次不计实质研究轮次，不增加主文档数量。

- 以六个可交叉的学习问题作覆盖检查：A 群体形成与利用；B 多成员参与学习、集合关系；C 群体间关系与共同竞争；D 多尺度与层级；E 群体语义与个体判别协同；F 共同/个体语义、多来源表示分工与读出。它们补充原 E1–E5 关联入口，不是互斥分类或固定研究题目。结构角色/位置/等价性为横向检查。
- B/C 为当前高优先覆盖缺口；A/D/E 仍有重要直接机制或证据缺口；F 相对丰富但不能判定充分。MUSE 为已审查索引中的实际遗漏，已核部分原文及 FOSSIL 相关引用/比较；M3SGCL 为新增待核线索；GSCL、EA-MGCL、GLPACO、DAMR、AUAR、CGKS 等按报告区分历史已知、原文缺失、任务不符和机制证据不足。GGD 等不能仅因名称含 group 计作群体语义竞争证据。不得把邻近任务或仅摘要候选计为已核合规方法。
- 保留此前十三轮及36份主文档，既不否定其已有研究价值，也不以数量宣布覆盖充分。不要求穷尽全部论文；每轮评价直接机制、引用发展链、真实节点负、无真类数、完整冻结读出、消融与相反证据。没有新来源时不重复访问失败链接；有实质证据才新增或更新单篇主文档。
- 原 R14“群体语义形成与个体区别的协同学习”暂缓但保留为 A/E 专项的重要入口，并非排除或封存；待多成员/群体关系补强后根据实际缺口选择接续。D 和 F 亦保持开放，不强制按固定顺序进行。

## E14-M1 已完成工作及质量（第14轮）
[关联报告（固定版本fdde416）](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/fdde416c8744c91e8451ad6d29b0fbbce21a8f57/research/W005_E14_M1_MEMBER_GROUP_RELATION_LEARNING_2026-11-28.md)。沿专项覆盖审查B/C缺口恢复相关成熟方法，核GSCL/RELGCL版本关系、Community-CL正式全文及FOSSIL实际相关工作MUSE。新增两份独立主文档，不重复建立GSCL方法资产。
- GSCL arXiv:2209.13964v3与RELGCL IJCAI2025高度重合：作者子集、Pair/List真实成员指数质量及门限机制、主要同配图结果和集合消融一致。未证作者明示版本对应，不重复计独立结果。GSCL早期Fig5均匀成员采样略优PageRank、all略优均匀（WikiCS/Computers）；不同k及标签诊断边界，实际源码未得。新增证据待F的RELGCL归属方吸收。
- [Community-CL](w005_methods/Community_CL.md)：Entropy2023正式全文§3/4及截图。除节点头外以N×M软归属矩阵的列（全节点成员关系）作为群体对比对象；与DCMSL群体均值及FOSSIL成员匹配不同。Table4四图双头NMI均优于单头，但聚类读出不同，真类数设M、GAE预生成增强图、不做冻结节点线性；公式排印/实际分母与代码未核，仅邻近机制。
- [MUSE](w005_methods/MUSE.md)：CIKM2023正式题录及arXiv2307.16026v1全文补核，自身、邻域、融合三身份任务保留真实节点负、度与表示控制器交替训练。FOSSIL明确参考并比较，作为识别融合和独立集合任务贡献的对照，不计另一种独立群体任务。正式ACM全文与匿名源码未得；自身原文同配数据非普遍优势，FOSSIL作者Table3缺同架构node-only且CiteSeer/CS简单pooling+node有反例，不能把完整方法差归因集合匹配。
- M3SGCL、EA-MGCL等仍无完整方法新证据，EA仓库仅ZIP未能解包；GCL-CCSE新题录/摘要、CEGCL可读作者稿入口待深入。部分完成：B/C增加群体成员归属比较、真实版本/实验去重与FOSSIL直接对照证据，但普通同配图传统实例负与群体共同任务的直接证据仍不足，不宣布专题覆盖充分。累计14轮、38份本地主文档（含邻近及部分核查），无新训练、正式综合或选题。

## E14-M2 已完成工作及质量（第15轮，部分完成）
[关联报告（固定版本0b25b78）](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/0b25b78f4eed7a35c22ed47cc8644d797a281479/research/W005_E14_M2_GROUP_DISCRIMINATION_AND_MEMBER_SET_LEARNING_2026-11-28.md)。恢复GGD/DGD相关来源及M3SGCL/GCL-CCSE新证据，重点纠正“group discrimination”与“语义成员群体学习”的概念混淆。
- [GGD](w005_methods/GGD.md)：NeurIPS2022正式全文、公式/表和官方7cf72db citation主路径已核。原图样本与特征行置换腐化样本的来源组二元BCE，每个节点样本独立输出标量；不是社区、群体向量或真实成员集合比较，也不保留传统真实异节点负。固定代码citation路径用特征mask+shuffle、同一sp_adj、推理H+A^5H；标签仅用于冻结LR。该方法是重要邻近范式，不是项目直接底座。
- [DGD](w005_methods/DGD.md)：Neurocomputing2024摘要/引言/章节片段部分核。单层MLP、多hop message-passing views、partial corruption和可学习节点聚合后BCE group discrimination；精确腐化、loss、读出/作者表/代码未得，不能认定保留真实节点负。
- GA-GGD（Information Fusion2024）摘要/引言/方法片段：在GGD原/噪声组判别上增加semantic attack generator产生语义错误节点表示，仍是来源组BCE而非语义社区间成员比较；全文/代码待核。
- M3SGCL（Applied Soft Computing2025）已取得出版社摘要/引言及部分章节片段：多结构视图、采样子图集合、online/target Siamese和multi-path multi-scale loss，作者同时提及正/负样本对并降低负样本依赖。完整loss、实际比较对象、负池、代码和冻结协议未核；非同配适配未确认。
- GCL-CCSE IJCNN2025作者主页及官方会议目录确认题名/作者/页码900–907，但无全文/代码；不把仅标题推断成节点/社区/子图三层目标。CEGCL仍为社区检测personalized self-training摘要/引言线索。
- 对照E已有FOSSIL/STAR/DCMSL/GSCL：语义成员集合、组间相对质量、社区均值或集合匹配与GGD来源组判别是不同对象。**真正同时保留真实节点负并让群体成员承担任务的普通节点GCL直接证据仍不足**。
质量：新增GGD完整、DGD部分两份主文档，累计40份本地方法主文档（含邻近和部分核查，非40个合规方法）。E14-M2部分完成，不宣布B/C覆盖充分；无新训练、正式综合或选题。

## E14-M3 已完成工作及质量（第16轮，部分完成）
[关联报告（固定版本3e71263）](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/3e712637e809d674dce83a005034248ca0cd0796/research/W005_E14_M3_MULTISCALE_SUBGRAPH_AND_COMMUNITY_METHODS_2026-11-28.md)。新增6份方法主文档，其中MLGCL/MSSGCL为完整原文机制研究，M3SGCL/GCL-CCSE/MEDC/SLGGCL为不同程度部分核查；MERIT复用F分支已有完整主文档，不重复建档。
- **MLGCL（Neurocomputing2024）**：正式题录/摘要与2021预印本全文已核。原图embedding构造feature kNN图，共享两层GCN；节点级同身份正及其他真实节点跨/同视图负，另有graph pooling级原/特征图正和特征置换腐化图负。L_node+λL_graph联合，推理只保留encoder节点表示。Table3 Cora/CiteSeer/PubMed84.4/73.5/81.3；Table5 node-only80.9/70.7/77.5、graph-only80.4/71.8/78.2、full84.4/73.5/80.5（Table3与Table5 PubMed不一致，分别保留）。直接节点任务，但feature kNN并非社区成员分配；Eq4第一组负分母索引重复正项与文字2(K−1)真实负说明不一致；作者代码、kNN刷新及严格test隔离待核。
- **MSSGCL（IJCAI2023）**：正式全文/Algorithm1/表已核，graph-level GIN+sum/SVM，subgraph sampling产生global/local。global-global同图正/其他图负；global-local同图正/其他图global负；local-local用regressor先区分同源与异源local，再固定度量推动同图local views保持差异，双层优化。8个图分类数据集平均77.52；不是节点负或节点级冻结方法，作为尺度关系机制邻近证据。
- **M3SGCL**：出版社摘要、引言及部分章节确认多结构视图+subgraph sets、online/target Siamese、多尺度subgraph-level paths，五节点分类数据集，Wisconsin相对第二名19.76%。全文/公式/作者代码/负池/标签类数/冻结读出未得；摘要同时说减少负样本依赖及使用高质量正负对，不能判定negative-free或传统真实负保留。引言MEIRT可能指F的MERIT，未能从完整参考文献表确认。
- **GCL-CCSE**：作者主页、官方目录、摘要确认community detection+subgraph auxiliary，node/community/subgraph信息；正式全文/公式/代码/真实负/类别数/读出未得，不能从题名推断三项独立目标。
- **MEDC**：KSEM2023正式摘要/参考文献可读，Siamese两视图+deep clustering layer用潜在community指导正负节点选择，三数据集；正文付费，负池/真类数/群体目标/冻结读出未知，重要直接候选。参考文献引用MERIT。
- **SLGGCL**：EAAI2025摘要/引言，local subgraphs(edge/feature augment)+global diffusion views，local-local及local-global MI，node classification；公式/负池/最终读出未核，且偏增强/传播邻近。
- MERIT复用F分支[主文档](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MERIT.md)（blob 3e703f79）：完整节点级cross-network/cross-view任务、EMA target、真实异节点负；并非本轮新发现。M3SGCL引言“MEIRT”很可能指MERIT，未确认；MSSGCL为独立IJCAI图级论文，不声称其在M3SGCL引用链上。
- SOLA-GCL全文核查后只作图级subgraph-aware view generation，主目标为whole-graph contrast，未视为成员集合节点任务。
质量：E14-M3部分完成；新建6份，累计46份本地方法主文档（含邻近和部分核查，非46个合规方法）。直接普通节点证据新增MLGCL，真正保留真实节点负并独立让多个成员/群体承担任务的直接证据仍薄。M3SGCL、GCL-CCSE、MEDC关键完整机制仍未核。无代码运行/新训练/正式综合/选题。

## 下一项具体任务 — E14-M4 社区引导节点选择与社区—子图联合方法的完整机制核查
目标：继续补强B/C多成员/群体关系直接节点方法，不以图级方法或摘要线索替代。优先恢复[E14-M3报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/3e712637e809d674dce83a005034248ca0cd0796/research/W005_E14_M3_MULTISCALE_SUBGRAPH_AND_COMMUNITY_METHODS_2026-11-28.md)及[覆盖审查](W005_E_TOPIC_COVERAGE_AUDIT_2026-11-28.md)，复用F的MERIT、E的MLGCL/MSSGCL/FOSSIL/STAR/DCMSL等已有文档，不重复。
1. **MEDC优先找全文**（KSEM2023 DOI 10.1007/978-3-031-40283-8_26）：通过Springer章节/作者机构库/会议材料核deep clustering assignment、社区数是否用真类数、正负样本是否为真实节点、是否存在独立群体目标、freeze读出及node-only消融。若全文仍受限，保留部分状态并寻找同一问题的可读直接节点方法。
2. **GCL-CCSE优先找正式8页全文**（IJCNN2025 DOI 10.1109/IJCNN64981.2025.11227153）：核community detection与subgraph auxiliary如何生成/更新，node/community/subgraph各自的正负对象、实际损失/梯度、真类数依赖、节点真实负保留及最终冻结读出。不能从摘要猜测三项独立InfoNCE。
3. **M3SGCL全文与引用核查**（Applied Soft Computing2025 DOI 10.1016/j.asoc.2025.113608）：确认high-order/global subgraph sets、online/target更新、各multi-scale path的anchor/positive/negative及是否保留原节点真实负；核其引用MERIT的MEIRT排印和MPGCL准确身份。若仍不可得，不重复同一403页面。
4. MEDC/GCL-CCSE/M3SGCL仍受限时，沿有全文的社区引导节点正负样本选择、局部成员集合比较、子图-节点协同节点GCL继续扩展；不转向纯增强/传播，不把图级MSSGCL当节点直接证据。每个方法核完整框架、真实负、无标签/未知类数、梯度、最终冻结线性及消融/反例。若方法只用community作为编码/增强来源，须与真正独立群体任务区分。
本轮之后可根据证据继续E14-M5或重新审视B/C覆盖，不能按轮数宣布完成。原R14群体语义与个体判别协同仍保留；D/F及其他E专题开放。只更新E分支，无训练/正式综合/选题授权。

<details>
<summary>审查前原 R14 安排（保留，待后续 A/E 专项吸收）</summary>

### 原计划 — R14 群体语义形成与个体区别的协同学习
**目的：** 在已有多成员/多粒度/跨来源证据基础上，进一步理解群体语义或原型怎样形成、是否承担实际对比任务、如何与真实节点实例区别共同训练并影响最终表示。不默认聚类、原型、固定真类数或更多目标。
**实施：** 恢复B/E/F最新目录及S3-CL/gCooL/DCMSL/DPCAC、F的GCL-LRR/STAR已有完整机制。主动定向寻找2023–2026普通同配属性图相关成熟节点方法，依据真实框架、作者证据和任务适配选择；[MLG-CPC](https://www.ijcai.org/proceedings/2023/513)及近期原型图聚类（DOI 10.1016/j.neunet.2026.109056）、[Multi-grained contrastive-learning driven MLPs for node classification](https://www.nature.com/articles/s41598-025-19189-y)先核任务与真实类数、标签、实际负及冻结读出，只在实质相关时用邻近对照，不把聚类、预测、分类监督或新编码器作为默认主线。重点实际成员共同任务与个体任务的组织、梯度、最终读出及作者消融，避免再做仅替换社区均值、调整正样本或重复论文。保留CGKS、编码树、GCHL、MGRD、GCLPS、LineGCL等入口，证据允许再核。
**预期成果：** 新一组真实关联方法与可复用主文档，继续拓宽实际学习组织。正式综合、选题由用户判断，不自动进入；无新增训练授权，仅更新E分支。

</details>

## 待总体整合/共享成果
未整合（由总协调记录版本）。固定报告 [W005-E R1@490b7a23](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/490b7a23ce5b8d7c249db54214ee350e0c05ae48/research/W005_E_R1_NODE_GROUP_COLEARNING_2026-11-28.md) §2–4：
- HomoGCL在线聚类中心停止梯度与soft membership可微是不同路径；saliency不仅是权重，也产生原图H的训练梯度。实际代码neg包含跨视图身份项/部分配方mean，论文Eq9/Eq8不同；无需将此差异宣称新贡献。适配K/验证测试边界见§2.2。源[固定代码](https://github.com/wenzhilics/HomoGCL/tree/a253ee1a0c0cbbb75850398ae7b680248f42277a)、[论文](https://arxiv.org/abs/2306.09614)。
- gCooL、HomoGCL、CSGCL群体三种学习职责及反馈形式、其他真实节点负样本池和相同读出的联系；CSGCL固定[代码](https://github.com/HanChen-HUST/CSGCL/tree/23a0236c37d7038505125303ec79e4d0ddc697ad)及既有消融/公式边界。可供B/F交叉思考，不将任一方案升为全局默认。
- GPCL主要图实例预训练/微调；GroupCL/GroupIG图级多子空间；Community-CL社区检测与GAE，均只作邻近参考，不能直接当冻结节点分类实证。
新增R2待整合（固定报告[ee5f5ec](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/ee5f5ecf7e62405d048f26adf8c4a34811a243d3/research/W005_E_R2_SUBGRAPH_MEMBER_COLEARNING_2026-11-28.md) §2–4）：
- GSC/FOSSIL完整直接方法谱系：子图成员及内部结构共同匹配，FOSSIL恢复传统真实节点对比、共享权双通道融合；GSC原文共享T及代码实际WD计划耦合，不能称旧机制完全独立。GSC不含真实节点负；FOSSILv2子图并集真实负，非全图池。
- FOSSIL实际gate两步更新与contrast detach，实际FGWD内部cost不是论文纯邻接；最终原图融合H，适合F共享。Table3缺同架构node-only控制，复杂FGWD非普适超pooling；Table4架构重要。GSC按测试选encoder，FOSSIL LRE独立test最大，均需严格协议适配。主文档见[本分支目录](w005_methods/README.md)，固定原始代码和表格出处在文档内。非新训练/正式候选。
新增R3待整合（固定报告[1b29333](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/1b29333358475c2c722184c2b57bcc385ef34c3f/research/W005_E_R3_MULTILEVEL_REPRESENTATION_2026-11-28.md) §1–5）：
- S3-CL论文多尺度节点任务与最终H原型语义任务的职责及Table3；公开主脚本没有论文多尺度/动态K/EMA的实际训练，评价路径缺失。主文档含固定证据，勿把公开脚本当作者论文完整复现。
- DCMSL公开代码固定Leiden、真实节点与可微社区mean共同训练投影空间；实际配置跨社区delta<1，与propulsive force叙述需区别；两处预处理索引疑点/JSON来源及NNI test报告边界、全文/消融缺口。与B/F共享，勿夸大代码行为为作者已证效果。
- 学习对象粒度、表示计算层次、任务所在空间及最终读出应分别比较；E4与F的FB-GCL/H/Z资产直接关联，三轮检查可部分吸收，尚待E3独立研究与E内综合。非新实验或正式方案。
新增R4待整合（固定报告[cd25727](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/cd25727bb58f38003dc5a0ed8a249e1112ecbd07/research/W005_E_R4_GROUP_FORMATION_AND_LEARNING_2026-11-28.md) §1–5）：
- DPCAC双在线聚类共同归属及实际群体key detach、群体strength、早期DeCA/社区对比退场但关系负权持续；原文消融缺口、固定K等于类数、测试驱动结果及停止边界。可供B/F共享实际双群体证据与任务形成/利用联系，非新候选。
- IGCL-CS成员与群体关系、训练/推理不同计算、Table5及实际(m,1)+(m,)广播分母和粗图关系差异，Cora lambda=0、单encoder/20线性头与测试选择边界；无传统真实节点负，只作邻近成熟思想，非重启传播研究。
- STAR复用F主文档，不新建；并行DCMSL重复文档：建议以[E固定主文档](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/64256bb78a6a26467d163f5a862f1d6c1680a87a/research/w005_methods/DCMSL.md)为入口吸收[F文档](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/DCMSL.md)互补证据，由总协调确认归属并统一导航，不并发修改其他分支。
- E1/E2/E3/E4四组首轮均已研究，可供总体协调部分吸收；用户要求继续拓展，不据此启动E方向综合。
新增R5待整合（固定报告[10f676b](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/10f676b80701ae6bec356ff12db9bc1915f7477f/research/W005_E_R5_LOCAL_GLOBAL_MULTIGRANULAR_LEARNING_2026-11-28.md) §1–5）：
- SUBG-CON/LS-GCL区域子图、中心、全图节点任务的实际联系；SUBG-CON原文margin与实际实现区别、负摘要边界、中心读出；LS-GCL v1真实节点负、公式疑点/冻结未核，不误报合规。
- MCGRL原文多拓扑群体匹配及成员局部表示、真实节点MP1/MP2、实际群体目标作用于H和类数依赖、作者消融及读出/代码边界；与DPCAC/DCMSL及F表示任务有可共享价值，不设为新默认方案。
- 继续扩展近期与历史线索（R5§4），12份本地主文档非全面覆盖。用户要求暂缓正式方向内综合，下一轮继续成熟方法关联研究。
新增R6待整合（固定报告[eb0fbe0](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/eb0fbe0755f47fe009c537aef8912ebfe29d7eed/research/W005_E_R6_HIERARCHICAL_MULTISCALE_LEARNING_2026-11-28.md) §1–5）：
- HPoolGCL论文不同粒度个体对比及累计舍弃负、实际池化特征/fitness不入loss的可见梯度路径（缺自定义池化实现，未运行）、HiCR与训练模式/test选择边界；HCL每层独立摘要BCE非显式跨层匹配，均非完整传统真实实例负。作者证据见各主文档，不擅自外推。
- MTGCL保留真实跨视图实例任务及树视图局部逐边结构任务、原文歧义/作者消融/读出边界，非重启传播研究；可供B/F学习不同任务的负关系和表示职责。
- 继续拓宽相关线索、未关闭层次结构入口；下一轮不同编码层表示任务，F的ASPECT/MHGCL-HA等已有资产复用，正式E综合暂缓。
新增R7待整合（固定报告[dd9750a](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/dd9750a30554f790eefbf47c6016ecc49b44ad06/research/W005_E_R7_REPRESENTATION_LAYER_LEARNING_2026-11-28.md) §1–5）：
- LCN真实层间节点任务、普通/Wide实际方向差异、Table5/6/8同配作者证据与反例，原图最后层读出与历史H/Z有实际联系；非改传播提案。
- Str-GCL主/辅助两任务及共享投影整体匹配，最终主GNN读出；可训练规则标量及余弦相消、成员行重排不变与代码实际输入/评价边界。ASP-adaptive独立模块内部对比、实际权重/分母/融合与评价限制，历史原文机制复用。
- 共享F已建MUL/ASPECT/MHGCL-HA/FB-GCL/HZ，三份E主文档累计18；CGKS等为新待核线索，继续高阶成员及多对象研究，不启动正式E综合。
新增R8待整合（固定报告[6292279](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/629227916034719d4cd34463e43b29f62fe06013/research/W005_E_R8_HIGH_ORDER_MEMBER_RELATIONS_2026-11-28.md) §1–5）：
- TriCL/H²CL原生群体及成员关系的不同任务，实际完整节点负、成员原关联与随机置换、群体存活及最终冻结读出；作者联合任务证据及边际收益限制。H²CL投影/loss代码完全一致，改变成员参与形成而非对比目标，全文/消融缺失。邻近超图机制，不当普通图直接证据。
- PASCAL普通图高阶成员类型聚合+GRACE式实例对比，真实节点负保留，实际聚合与任务区分、作者消融和源码/评价缺口；不以更复杂传播为新研究主线。
- 扩展近期GCHL/DualCL/HyperDepth/HyperCFN/HAGCL等线索，21份主文档不是覆盖完成，下一轮回普通图节点邻域及集合多对象；正式综合按用户反馈暂缓。
新增R9待整合（固定报告[9bcfb64](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/9bcfb6430d1928db2c0de5d3b6e382653ecfae2b/research/W005_E_R9_NEIGHBOR_SET_RELATION_LEARNING_2026-11-28.md) §1–5）：
- N2N含负版、URL/JL/NF边界及真实旧代码预训练类数、先聚合输入/后聚合H差异；NCLA多成员分别比较与完整实例负变化；QARe视觉集合结构项与真实实例任务、相似度版符号及非逐对象对应。分开作者证据与本项目实测。
- 24份主文档（含跨域QARe一份）；F近期LCN/Str-GCL与E-R7重复，另有DCMSL待协调归属，建议保留互补证据、确定唯一主文档，不并发修改。下一轮跨尺度群体协同，正式综合暂缓。
新增R10待整合（固定报告[26324d1](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/26324d1c01f1124433c7bc7b352f8e4182d4406e/research/W005_E_R10_NODE_GROUP_GRANULARITY_LEARNING_2026-11-28.md) §1–5）：
- StructComp/DKGCCL明确作者研究关联，社区替代实例与个体群体核联合不同；真实成员核贡献不等于传统身份对比；作者附录类数选参、传播/蒸馏及测试边界。CL-GCL仅摘要/同名公开实现部分核，标量权重恒1及社区正和/负均值实际机制；不能归因全部作者实验。
- 本轮3份主文档累计27份；CGKS/编码树/TKDE正文仍受限，未完成嵌套跨尺度覆盖。R11潜在语义及表示分工，用户要求继续扩展、正式综合暂缓。
新增R11待整合（固定报告[4ad4dc3](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/4ad4dc3013ed42ccf81efc2319bd406bbf65dc41/research/W005_E_R11_LATENT_FACTORS_AND_REPRESENTATION_ROLES_2026-11-28.md) §1–5）：
- CDLG同节点通道负与真实节点负、实际CI只保留最后项并混入NS；SMDGCL同一正负关系矩阵贯穿所有通道、作者消融及低相关不等于分类收益、GCLPS错引与实现/评价缺口。图级DGCL实例条件因素任务权重，非节点实证。与F的ASPECT实际融合依据对照，避免把独立性/路由/代理成本预设为研究贡献。
- 新增3份主文档累计30份，MGRD全文仍未得；R12结构模式的成员群体和实际学习任务，扩展CTAug、GCHL、MHGCL等题录线索（未精读），正式综合暂缓。
新增R12待整合（固定报告[2987026](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/2987026ae7e27be7a41357c32a25d148d444d42a/research/W005_E_R12_STRUCTURAL_PATTERNS_AND_MEMBER_TASKS_2026-11-28.md) §1–5）：
- CTAug凝聚先验与实际GRACE uniform绕过权重、两模型拼接和test选择边界；InfoMotif类型任务/成员实例与会议代码批次摘要差别、任务权重detach和监督分类边界；ROSEN局部整体关系推断、作者两环节消融及真类数搜索、节点级实例对比任务和读出待核。不以增强/传播/腐化负或修复代码作为新贡献。
- 三份主文档累计33份，GCHL/MHGCL全文受限，保留开放入口。F近期CDLG重复主文档需与E-R11实际CI证据一并协调；R13跨来源表示及关系任务，暂缓正式综合。
新增R13待整合（固定报告[af13837](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/af13837ad0e3a03b6f1348ae0f7d6f3f44c52d62/research/W005_E_R13_CROSS_SOURCE_REPRESENTATION_COORDINATION_2026-11-28.md) §1–5）：
- ASP2023/2025实际发展：属性组合已存在，改为自适应/多尺度并取消跨模块对比；不同协调位置、最终读出及真实负保留，原文非单调证据与代码差异。AMPGCL关系差异辅助的实际MSE广播/评价边界；CAMEL各来源成员关系分别比较，原生多视图邻近、任务与读出未全核。
- 3新增1补核，累计36份，轻量进展检查不等于方向内正式综合。R14群体语义形成与个体区别协同，用户此前要求继续拓展仍保持。
新增E14-M1待整合（[固定报告fdde416](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/fdde416c8744c91e8451ad6d29b0fbbce21a8f57/research/W005_E14_M1_MEMBER_GROUP_RELATION_LEARNING_2026-11-28.md)）：
- GSCL v3与RELGCL作者/Pair/List目标及主要作者结果高度重合，不作为两次独立验证，早期成员采样/距离组数证据供F的RELGCL主文档吸收，不重复建档。
- Community-CL软成员分配列对比及真实节点头（真类数/聚类/重构边界）、MUSE自身/邻域/融合身份任务和FOSSIL直接引用比较，均有具体原文及实际证据缺口。B/C专项未充分，后续M2优先普通节点直接方法，A/E、D、F保持开放。
新增E14-M2待整合（[固定报告0b25b78](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/0b25b78f4eed7a35c22ed47cc8644d797a281479/research/W005_E14_M2_GROUP_DISCRIMINATION_AND_MEMBER_SET_LEARNING_2026-11-28.md) §1–5）：
- GGD/DGD/GA-GGD属于原图与腐化/生成样本来源组判别，不是语义成员群体对比，且无证据保留传统真实节点负；GGD完整官方代码已核，DGD部分。
- M3SGCL多尺度子图/online-target与正负样本对、GCL-CCSE题录元数据已补，完整loss/负池/读出仍待核。E14-M2部分完成，下一项E14-M3优先直接子图成员方法。
新增E14-M3待整合（[固定报告3e71263](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/3e712637e809d674dce83a005034248ca0cd0796/research/W005_E14_M3_MULTISCALE_SUBGRAPH_AND_COMMUNITY_METHODS_2026-11-28.md) §1–6）：
- 新增MLGCL（节点真实负+图级腐化负联合）、MSSGCL（图级global/local不同关系任务）、M3SGCL/GCL-CCSE/MEDC/SLGGCL不同程度部分机制。MERIT复用F已有完整资产，不重复建档。M3SGCL的MEIRT很可能是MERIT但待参考文献表确认；MSSGCL与M3SGCL不是已证直接引用链。
- 46份本地方法资产，部分核查仍多；E14-M4优先取得MEDC/GCL-CCSE/M3SGCL完整机制，B/C未宣布充分。
并行期间仅写本分支 STATE、LOG、相关报告/索引；通过总协调同步跨方向及跨W共享认识，不并发写 main 或 W005 总分支；不自行开实验或正式选题。


新增E14-M10第二轮待总协调整合（固定报告 [第27轮](W005_E14_M10_R2_CEGCL_CUEGCL_MECHANISM_2026-11-28.md) §3–5）：CueGCL（arXiv:2311.11073v2）保留基础节点级对比，并通过真实medoid伪监督和AGC聚类空间对齐增加群体身份学习。它缓解class collision的方式目前应理解为额外群体伪监督，而非已核实的同群负样本过滤；K是否独立于真实类别数、负分母及冻结线性协议待核。可供B交叉比较假负缓解方式，但不把其社区聚类任务或未核协议提升为合规证据。
## E14-M4 已完成工作及质量（第17轮，证据补强但目标论文仍部分核查）
[E14-M4固定报告](W005_E14_M4_COMMUNITY_GUIDED_NODE_SELECTION_AND_SUBGRAPH_CONTRAST_2026-11-28.md)。
- MEDC：Springer正式摘要和参考文献表已核，确认Siamese＋deep clustering layer引导节点positive/negative选择，并引用MERIT、GDCL；全文、聚类机制、负池、类数和冻结读出未核。
- GCL-CCSE：官方作者主页/会议目录核题录，二手摘要补充community partition、subgraph sampling、node/community/subgraph信息及增强线索；IEEE全文和作者代码未得，不能推断三个独立损失或传统节点负池。
- M3SGCL：出版社摘要、引言和章节片段确认high-order/global subgraph views、sampled subgraph sets、online/target Siamese及多路径subgraph-level loss；五数据集节点分类结果为作者报告，其他真实节点负样本池、具体采样、公式和冻结线性协议仍未知。
- 交叉核查MERIT原文：Siamese online/target与其他真实节点负样本并不互斥，MERIT保留跨网络InfoNCE和跨视图对比。交叉核查MPGCL正式摘要及可见代码：PPR/GDC与feature-KNN构图、online/target Top-k正样本和节点对比路径；训练脚本导入缺失bgrl源文件，不能宣称代码完整。
- 复用E2已有GSC全文/代码，不重复建档。其固定大小局部子图、同中心正对/异中心子图负对、WD/GWD是完整子图比较方式，但不保留传统节点级InfoNCE；公开代码只配置Cora、按test选择checkpoint，其他代码—论文差异见GSC主文档。
- GDCL（B）和MERIT（F）均复用原分支主文档；MPGCL仅作为M3SGCL引用链核查，不新建重复文档。本轮没有新增方法主文档，仍为46份方法文档；更新MEDC、GCL-CCSE、M3SGCL、GSC主文档及索引/覆盖审查。
- 质量判断：E14-M4完成了本轮来源核查和交叉方法对照，但三篇目标论文正文仍受限，不能判定其满足项目硬约束，也不能判定社区—子图联合方向覆盖充分。没有训练、复现、正式综合或选题。
- 下一项E14-M5：沿GCL-CCSE引用链优先核Graph-CoRe、SaaN 2L-GRL、SOLA-GCL，先判断节点级/图级/计算子图任务，再精读；继续寻找三篇目标论文的新全文/代码入口，不重复访问已确认受限的同一来源。研究子图成员形成、子图间正负关系、community与subgraph的任务分工、传统节点负与群体对象共同优化及冻结节点读出。



## E14-M5 已完成工作及质量（第18轮，部分方法为任务邻近）
[E14-M5固定报告](W005_E14_M5_SUBGRAPH_ROLES_AND_COMMUNITY_GUIDED_NODE_CONTRAST_2026-11-28.md)。
- Graph-CoRe：IEEE摘要确认监督式对比学习与子图替换，目标偏GNN解释/预测；未证无监督节点级预训练，全文/实现未得，不建主文档。
- SaaN 2L-GRL：TKDE摘要确认子图划分、local GRL并行及SaaN抽象图上的global GRL；是可扩展两层表示架构，没有证据表明使用对比目标，不建主文档。
- SOLA-GCL：AAAI2025全文核实为图级对比，子图主要用于学习增强策略，正对为同图两视图、负对为其他图视图；不符合节点级真实负任务，也不以增强为后续主线。
- 新增[CAP](w005_methods/CAP.md)：Pattern Recognition 2026，作者预印本核心机制、算法和实验已核。Louvain/LPA社区划分＋MCTS代表性子图筛选，节点为anchor，同社区代表子图成员为正、其他社区真实节点为负，单编码器InfoNCE。预训练无标签/类别数，保留真实节点负；下游为监督微调而非冻结线性，Eq8与anchor记号存在未解决歧义，官方代码未找到。
- CAP与GDCL、gCooL、DPCAC、CSGCL、Community-CL、MEDC形成更具体的社区引导节点对比机制对照；它没有独立社区表示/社区级损失，社区通过正负样本选择影响节点学习。
- 发现CAG（同一核心作者团队、MCTS社区子图探索）、CCCL（节点级图与社区级粗化图的跨层对比、社区价值预测）、GraphAD-CMCL（node-community/node-graph对比、异常检测）等新线索，保留到E14-M6按任务和机制深度继续核查，不视为已完成方法。
- 本轮新增1份主文档，当前47份（46图相关＋1跨域视觉），不等于47个合规方法。没有代码运行、复现、新训练、正式综合或选题。
- 下一项E14-M6：优先核查CAG完整方法与CAP的同作者MCTS社区子图机制是否相同；再核CCCL、GraphAD-CMCL的完整正负对象、跨层级梯度和任务边界，同时保持开放检索，不将社区对比设为E方向唯一入口。


## E14-M6 已完成工作及质量（第19轮，四篇新增主文档，部分论文仍为摘要级）
[E14-M6固定报告](W005_E14_M6_CROSS_LEVEL_COMMUNITY_CONTRAST_AND_COMMUNITY_AWARE_GCL_2026-11-28.md)。
- CAG：IEEE摘要/引言确认MCTS Community Subgraph Explorer识别稠密代表子图，目标是增强全局特征提取；与CAP有四位共同作者且同用MCTS代表子图，但具体搜索奖励、正负对象、训练和读出未核。不能将两篇算作独立验证。
- CCCL：Neural Networks 2026正式预览确认预定义社区、edge-dropped node-level view、graph-coarsened community-level view及cross-view contrastive loss；下游社区价值回归，具体正负分母、成员映射及代码未核。
- GraphAD-CMCL：ESWA 2026摘要/引言确认拓扑+特征社区发现、node-community和node-graph双层目标，synthetic anomalies作为负样本；图异常检测任务，其他真实节点负样本池/精确公式未核。
- 新增[CAGCL](w005_methods/CAGCL.md)：CIKM2025正式目录摘要与作者代码静态核查。DANMF结构表示+KMeans(2)形成社区，同社区真实节点正、异社区真实节点负；社区one-hot进入输入，同社区边另有消息增强；完整训练将监督CE与社区对比联合优化。二分类社区数依赖、监督标签、异构社交机器人任务及test-max seed选择均不符合项目硬约束。
- 本轮区分五种社区/跨粒度角色：CAP代表子图筛选节点正样本；CAG代表稠密子图用于全局特征增强（具体实现未核）；CAGCL社区标签同时进入输入、消息和节点正负集合；CCCL社区粗化为高层图视图并跨层对齐；GraphAD-CMCL节点同时与局部社区和全局图比较。
- 新增4份方法主文档，累计51份（50图相关＋1跨域视觉，含任务邻近/部分核查，不等于51个合规方法）。没有代码运行、复现、新训练、正式综合或选题。
- 下一项E14-M7：继续开放研究，不再只围绕社区对比；优先拓展群体成员可靠性、重叠/层次群体、多群体共同学习及不同群体形成方式，并寻找普通图节点级直接方法。复用本轮跨层视图、局部—全局判别、真实节点正负组织证据，不把邻近任务直接当作合规底座。


## E14-M7 已完成工作及质量（第20轮，三种不同群体/成员机制）
[E14-M7固定报告](W005_E14_M7_OVERLAPPING_HIERARCHICAL_AND_NONALIGNED_GROUP_LEARNING_2026-11-28.md)。
- 新增[FCGL](w005_methods/FCGL.md)：Chaos, Solitons & Fractals 2026，正式摘要/引言/框架片段确认GAT节点表示、模糊成员矩阵、成员感知双视图、fuzzy Jaccard加权对比、聚类与拓扑重构多任务。全文公式、负池、K选择、代码和冻结线性未核；任务为重叠社区检测。
- 新增[Mazi](w005_methods/Mazi.md)：ECML-PKDD 2022全文核心目标/算法/实验已核。每层硬划分、跨层parent community、Skip-gram邻居正负采样、节点—parent相似及模块度；通过细到粗/粗到细交替更新表示和社区。它是非GCL且无属性输入的层次图表示方法。
- 新增[CL-OND](w005_methods/CL_OND.md)：Neurocomputing 2025全文Eq1–13及消融已核。相邻快照作为视图，same-node和同/跨视图邻居为多正样本，非邻居真实节点为负；总目标含社区结构成本和NA-NCL。任务为动态非重叠社区检测，社区数依赖真实类别数。
- 复用Community-CL、DPCAC、NCLA、N2N、HCL、HPoolGCL、MTGCL等资产，比较同层重叠、跨层嵌套和时间非对齐，避免把三者统称为多群体成员。
- **独立质量判断**：FCGL的模糊成员度表示归属程度，不等于成员可靠性；Mazi只提供跨层parent，不是同层重叠；CL-OND统一使用邻居正样本，不估计每个成员质量。当前成员可靠性仍为证据不足入口。没有一篇本轮方法满足项目全部硬约束。
- 本轮新增3份方法主文档，累计54份（53图相关＋1跨域视觉，含邻近/部分核查，不等于54个合规方法）；未运行代码、未复现、未训练、未正式综合或选题。
- 下一项E14-M8：优先研究真正估计成员质量/可靠性并影响节点多成员对比或群体表示的成熟方法；区分归属程度、置信度、节点相似度和对比困难度。优先静态普通属性图节点级GCL，继续开放跨领域参照。


## E14-M8 第一轮已完成工作及质量（第21轮，部分完成）
[E14-M8第一轮固定报告](W005_E14_M8_MEMBER_RELIABILITY_AND_POSITIVE_SAMPLE_QUALITY_2026-11-28.md)。
- 新增[SPGCL](w005_methods/SPGCL.md)：ICML2026全文及作者代码同配分支静态核查。高Dirichlet energy特征经GCN传播、低能量特征经MLP；低能量特征相似度在原图边上构造Bernoulli正样本，其他真实节点为负；论文使用冻结线性评价，不依赖真实标签/类别数。代码有能量计算、采样更新、mask、Cora额外传播和评价协议差异，未运行。
- 复用HEATS（W001）：全局自表达块矩阵与样本特异噪声E交替优化；块内权重相等，k上界依赖真实类别数。复用GPS/ASFS（main）：多指标counterpart、属性/结构/深度聚类动态自校正仍为摘要级证据，不重复建档。
- 复用B分支HiTCo-GCL、HSAN、UGCL、ProGCL、B²-Sampling：分别区分结构代表性、pair hardness、负关系不确定性和负可靠度，不把这些量改名为正成员可靠性。
- 独立认识：成员归属、pair正关系质量、结构代表性、pair困难度和负关系不确定性是不同量。SPGCL补强的是pair-level正关系质量，不是一个节点对群体的成员贡献估计。当前成员级可靠性仍是证据不足入口。
- 本轮新增1份主文档，累计55份（54图相关＋1跨域视觉，含邻近/部分核查，不等于55个合规方法）；无代码运行、无复现、无训练、无正式综合或选题。
- 下一项继续E14-M8第二轮：寻找显式估计群体成员贡献/实例质量、并用于集合表示或多成员对比的成熟方法；允许跨领域多实例学习、集合表示和鲁棒聚合，但核清其质量信号来源。继续争取获取ASFS/GPS全文或作者实现，不重复访问已确认受限入口。


## E14-M8 两轮研究完成及质量（第21–22轮，方向覆盖部分完成）
[E14-M8固定报告](W005_E14_M8_MEMBER_RELIABILITY_AND_POSITIVE_SAMPLE_QUALITY_2026-11-28.md)。
- 第一轮新增[SPGCL](w005_methods/SPGCL.md)：ICML2026全文及作者同配代码静态核查。高Dirichlet energy特征经GCN传播、低能量特征经MLP；低能量特征相似度在原图边上构造Bernoulli正样本，其他真实节点为负；论文使用冻结线性评价，不依赖真实标签/类别数。代码有能量计算、采样更新、mask、Cora额外传播和评价协议差异，未运行。
- 第二轮新增跨域[Bayes-MIL](w005_methods/Bayes_MIL.md)：ICLR2023全文确认概率化attention、实例级model/data uncertainty分解、bag标签条件SDPR和局部CRF。它区分实例重要性与贡献可信度，但依赖bag级弱监督，不是GCL。UAMIPL（Neurocomputing 2026）摘要进一步明确global Bayesian+local evidential uncertainty校准attention；全文/代码未得。
- 复用HEATS（W001）、GPS/ASFS（main摘要级）、B分支HiTCo-GCL/HSAN/UGCL/ProGCL/B²-Sampling及E2-MIL摘要，区分pair关系质量、群体成员贡献可靠性、结构代表性、pair困难度和负关系不确定性。
- **独立质量判断**：正样本pair质量已有多个直接GCL先例；实例级不确定性校准在MIL中已有成熟跨域机制；但本轮未找到同时满足静态同配属性图、无标签/类别数、真实节点负和冻结线性评价，并显式估计群体成员贡献可靠性的完整GCL方法。该结论仅限已核资产，不宣布研究空白。
- 两轮共新增2份主文档，累计56份（54图相关＋2跨域资产，含邻近/部分核查，不等于56个合规方法）；无代码运行、无复现、无训练、无正式综合或选题。
- 下一项E14-M9：研究多个真实成员怎样共同形成群体表示与判别任务，比较逐成员独立比较、加权聚合、集合函数、可靠性校准和成员间关系建模；优先静态普通图节点级GCL，复用NCLA/N2N/STAR/FOSSIL/DCMSL及Bayes-MIL/UAMIPL的适用思想，不把attention权重直接称为可靠性。


## E14-M9 第一轮已完成工作及质量（第23轮，部分完成）
[E14-M9第一轮固定报告](W005_E14_M9_CROSS_GRANULARITY_NODE_SUBGRAPH_GRAPH_LEARNING_2026-11-28.md)。
- **历史去重修正**：GSCL/RELGCL已在E14-M1研究，Pairwise/Listwise相对排序及采样已核；本轮不重复阅读、不新增GSCL主文档、不重复计数。此前将GSCL/RELGCL安排为M9新一轮是接续遗漏，已纠正。
- **GL-GCL复用而非新建**：main历史报告已对Physica A 2025预览和LS-GCL v1作详细机制研究。本轮复用该报告与E分支LS-GCL主文档；确认LS-GCL已包含PPR子图、全图/局部中心/子图均值三种表示及三项两两目标，GL-GCL公开预览可见增加KNN全局结构图层级并扩展为四种global/local node/node-subgraph/subgraph-subgraph视角。两者仅共享作者Kai Yang，直接继承关系未核；不重复建档。
- 新增[CGKS](w005_methods/CGKS.md)：KDD2023官方会议与作者/学校记录确认graph pyramid、扩展Laplacian Eigenmaps的topology-aware coarsening及粗图视图间pairwise synergy loss。ACM全文/代码未得；coarsening中的negative sampling不等于传统节点级InfoNCE真实负，任务单位及读出未核。
- 新增[Injective Multi-Scale GCL](w005_methods/Injective_MultiScale_GCL.md)：TKDE2024 IEEE摘要确认injective node augmentation、节点诱导子图，以及subgraph/node/graph三种粒度目标；全文/公式/负池/代码/冻结读出未核，摘要级。
- 复用GSC/FOSSIL/STAR/N2N/NCLA/M3SGCL/HPoolGCL/HCL/MTGCL/StructComp/IGCL-CS等资产，区分成员运输匹配、集合函数、节点—子图对比、子图—子图对比和粗图视图间协同。它们不能统称为多尺度池化或多正样本。
- **质量判断**：本轮完成了三种跨粒度学习对象组织的初步机制区分；两篇新增论文（CGKS、TKDE）均未取得足以核实完整对比损失分母中的负样本项和冻结读出的全文/代码证据，GL-GCL完整证据缺口沿用历史报告。它们均不能被当作已确认满足项目约束的直接方法或已验证增益。当前E2/E4仍开放。
- 本轮新增2份部分核查主文档（CGKS、TKDE Injective Multi-Scale GCL），复用GL-GCL历史报告，不重复建档；累计58份（56份图相关＋2份跨域，含邻近/部分核查，不等于58个合规方法）；无代码运行、无复现、无训练、无正式综合或选题。
- 下一项E14-M9第二轮：优先寻找GL-GCL、CGKS、TKDE Injective Multi-Scale GCL的全文/作者实现新入口，核对四/三层目标的真实正负对象、节点负池、损失梯度、类别数、冻结线性读出及消融；若无新来源，不重复访问受限链接。继续寻找普通同配属性图中证据更充分的node-subgraph、subgraph-subgraph、cross-scale GCL；复用已有GSC/FOSSIL/STAR/M3SGCL等资产，不重复研究GSCL/RELGCL。保持E1—E5开放，不进入正式方向内综合。


## E14-M9 第二轮已完成工作及质量（第24轮，部分完成）
[E14-M9第二轮固定报告](W005_E14_M9_SECOND_ROUND_SUBGRAPH_ALIGNMENT_AND_KERNEL_GUIDED_POSITIVES_2026-11-28.md)。
- 新增[SAMCL](w005_methods/SAMCL.md)：IEEE TNNLS2025摘要及论文链接代码静态核查。两个不同邻域子图视图；Intra-view使用节点—子图readout判别，Inter-view使用带target-conditioned marginals和拓扑距离重标定的Sinkhorn/EMD对齐非同构成员分布；另有masked target reconstruction。任务为GAD，负对象是batch subgraph summaries/mismatched subgraphs，不是完整节点负；重构为核心，不能视为项目直接方法。代码静态发现transport plan/no-gradient、inter-view negative detach、排序选择低相似负及neg_top_k类型等实现疑点，未运行。
- 新增[GCLPS](w005_methods/GCLPS.md)：Applied Soft Computing2026出版社摘要/方法片段确认两类正样本集合：原图一跳拓扑邻居，以及由k-hop子图特征聚合和subgraph-level graph kernels得到的语义正对；最终取交集，剩余节点对作为负样本。其学习对象仍是node-node pair，子图核是关系评分器，不是独立子图对比。全文/公式/负分母/类数/冻结读出/代码未核。
- 补充ArieL边界：图级目标将一个batch中的多个独立图实例作为super-nodes进行graph-instance对比，不等同单图内node-subgraph或subgraph-subgraph任务。
- **独立认识**：SAMCL把子图作为分布匹配对象；GCLPS把子图作为节点对评分依据。相同的subgraph术语对应不同学习任务。SAMCL是异常检测邻近；GCLPS更接近普通节点级GCL，且出版社明确其余节点对作为负，但合规性仍待全文和读出核查。
- 本轮新增2份主文档，累计60份（58份图相关＋2份跨域资产，含邻近/部分核查，不等于60个合规方法）；未运行代码、未复现、未训练、未正式综合或选题。
- 下一项E14-M9第三轮：优先寻找GCLPS全文/代码新来源，核对正样本交集、负分母、类数、冻结读出及消融；同时继续寻找普通同配属性图node-subgraph/subgraph-subgraph直接方法。对SAMCL只保留非对齐子图EMD及节点—子图机制参照，不迁移其GAD/重构目标；不重复访问已受限页面。E1—E5保持开放。


## E14-M9 第三轮已完成工作及质量（第25轮，部分完成）
[E14-M9第三轮固定报告](W005_E14_M9_THIRD_ROUND_NODE_SUBGRAPH_GUIDED_NEIGHBOR_GROUPING_2026-11-28.md)。
- 新增[DCL-GFD](w005_methods/DCL_GFD.md)：AAAI2025完整原文Eq2–13及实验已核。RWR子图中mask目标特征，GCN编码并mean-pool；目标节点特征经FFN，cosine node-subgraph similarity形成benign/fraud倾向；使用部分benign/fraud标签的label-aware node-subgraph loss训练；该分数再将邻居分成benign-like/fraud-like两路，分别线性变换并聚合，最后与ego表示拼接；总目标为监督weighted BCE + label-aware contrast。没有作者代码。
- **项目边界**：DCL-GFD是部分监督fraud detection，node-subgraph目标直接使用标签，最终有监督分类CE；不保留项目所需的传统真实节点InfoNCE负池，也不是冻结线性评价。只作为node-subgraph关系如何反馈成员分组和消息更新的邻近参照。
- **独立认识**：node-subgraph关系不只可以作为独立对比目标（LS/GL-GCL、SAMCL），也可以作为正样本关系评分依据（GCLPS的子图核用于node-node pair），还可以作为成员角色评分并改变邻居聚合（DCL-GFD）。三种作用不能混同。
- 本轮新增1份方法主文档，累计61份（59份图相关＋2份跨域资产，含邻近/部分核查，不等于61个合规方法）；未运行代码、未复现、未训练、未正式综合或选题。
- **下一项E14-M10**：暂时离开M9跨粒度局部入口，返回E3/E1尚未充分覆盖的群体形成与节点表示反馈。优先复用AUAR、EA-MGCL、DPCAC、MCGRL、gCooL等既有资产，重点核实固定/在线/软群体如何形成、成员分配是否可微、节点表示是否反向改变群体、群体语义如何进入最终节点表示及作者消融。EA-MGCL全文/代码缺口沿用历史，不重复访问同一受限入口。保持E1—E5开放，不进入正式方向综合。


## E14-M10 第一轮已完成工作及质量（第26轮，部分完成）
[E14-M10第一轮固定报告](W005_E14_M10_R1_CLUSTER_ASSIGNMENT_NODE_REPRESENTATION_FEEDBACK_2026-11-28.md)。
- 新增[AUAR](w005_methods/AUAR.md)独立主文档，复用main历史报告C1-068，不重复宣称新发现。WSDM2024正文确认K-means初始化C个centroids、centroids通过反向传播更新，软分配P经argmax形成硬Q；Q控制AGSF低/高频信号混合，节点表示和centroids通过alignment/uniformity共同优化。
- **负样本纠正**：作者称without negative sampling，但Eq17 inter-alignment分母对所有真实节点表示求和，其他节点是隐式负候选；centroid uniformity项本身不使用节点负。AUAR不是完全negative-free。
- **证据缺口**：C是否独立于真实类别数未确认；Eq9的KL聚类目标是否纳入最终Eq20总目标不清；Eq16抽取文本的负号与“缩小节点—中心距离”文字解释不一致；没有确认作者代码，冻结线性读出细节待核。
- 复用gCooL/HomoGCL/DPCAC/MCGRL现有主文档，比较K-means重算、可微soft assignment、可学习centroid、硬伪标签门控、node-community目标、负样本加权和群体引导消息过滤的真实反馈路径；不把“可微”视为单一优劣标准。EA-MGCL仍只保留历史作者三层目标主张，全文/代码/负池缺口不变。
- **独立判断**：群体关系进入节点学习至少有不同作用位置：正/原型目标、节点对权重、消息/信号过滤、跨拓扑群体匹配；节点表示对群体的反馈也可能通过梯度、每轮重聚类或两者并存。方法价值需看实际梯度和更新路径，而不是是否命名为community-aware。
- 本轮新增1份主文档，累计62份（60份图相关＋2份跨域资产，含邻近/部分核查，不等于62个合规方法）；无代码运行、无复现、无训练、无正式综合或选题。
- 本项已由E14-M10第二轮接续完成，具体机制与证据边界见第27轮记录；E14-M11覆盖复查也已完成，当前下一项为E14-M12定向补强E2与E4。


## E14-M10 第二轮已完成工作及质量（第27轮，部分完成）
[E14-M10第二轮固定报告](W005_E14_M10_R2_CEGCL_CUEGCL_MECHANISM_2026-11-28.md)；[CueGCL主文档](w005_methods/CueGCL.md)。

- **版本纠正：** arXiv:2311.11073 v1题名为CEGCL，v2（2025-09-23）改题CueGCL；同一版本链，不重复计数。以v2为当前研究对象。
- **主要机制：** 基础节点级跨视图对比仍保留；PeST周期性选择真实节点medoid并增量引入群体伪监督；AGC增加聚类学习路径，并用聚类/对齐目标协调PeST群体伪监督空间与聚类空间。
- **反馈路径：** 当前节点表示影响后续medoid与聚类分配；PeST伪监督损失和AGC聚类/对齐目标共同反馈编码器。medoid选择是离散更新，不能笼统称为完全可微群体分配。
- **与已有资产的差异：** CueGCL提供“群体身份作为伪监督来源”的学习组织；区别gCooL节点—社区比较、HomoGCL软关系加权、DPCAC群体关系负权、MCGRL跨拓扑群体匹配和AUAR群体引导消息混合。
- **项目边界：** K是否独立于真实类别数未核；标准节点对比负池的精确分母/是否过滤同群节点未核；节点分类结果的冻结线性协议及测试隔离未核；未找到可确认作者官方代码。不能视为已通过项目全部硬约束的直接底座。
- **质量：** 主要框架及作用位置恢复完成，但原文公式/算法/作者实现未核，故本轮部分完成；不将二手资料写成已核论文公式，不把“缓解class collision”误称为显式假负过滤。未运行代码、复现、训练或选题。
- **本轮新增1份方法主文档，当前63份（61份图相关资产＋2份跨域资产，含邻近/部分核查，不等于63个合规方法）。**
- **E14-M11已完成。下一项 E14-M12：** 定向补强E2多成员参与学习与E4多粒度任务，优先普通静态属性图节点级GCL，核实共同判别对象、真实节点负、层间任务、梯度及冻结读出。E1/E3可局部整合，E5保持开放；完成后再进入E方向内部知识整合。



## E14-M11 专题覆盖复查（2026-11-28；非新增论文研究轮次）

[固定复查报告](W005_E14_M11_COVERAGE_REASSESSMENT_2026-11-28.md)。本轮复查E1–E5、六专题覆盖审查及截至第27轮的论文资产，不新增论文主文档、不增加实质论文研究轮次。

- **E1：** 群体作用位置已较丰富，包含节点—群体目标、关系权重、消息/观察组织、跨拓扑群体匹配和群体身份伪监督；重点转为比较实际作用和项目适配。
- **E2：** 仍是最高优先缺口。普通图节点级多成员共同判别、成员内部关系/重叠成员与其他真实节点负样本协同证据不足。
- **E3：** 群体形成方式较丰富；K的无标签确定、群体间关系及成员错误反馈仍未充分。可开始局部整合。
- **E4：** 多粒度机制较丰富但证据不均；定向补足普通节点图上的node-subgraph、subgraph-subgraph及跨尺度任务的负池、梯度和读出。
- **E5：** 保持开放，暂不单独开展无边界扩展。
- 跨来源表示分工与结构角色/等价关系继续作为横向问题，复用F/B资产，不强行塞进单一E入口。

**下一项 E14-M12：** 定向补强E2与E4。先复用已有方法文档和跨分支资产，只研究尚未掌握的实质不同完整学习方式；不重复受限来源、不按论文数量设目标。E1/E3可先进行局部知识整合；E5保持开放。完成后再进入E方向内部知识整合，随后返回W005总协调与B/F交叉汇合。


## E14-M12 第一轮已完成工作及质量（第28轮，部分完成）
[固定研究报告](W005_E14_M12_R1_MGDRL_OVERLAPPING_SUBGRAPH_LEARNING_2026-11-28.md)；[MGDRL主文档](w005_methods/MGDRL.md)。

- **新方法资产：** MGDRL（OpenReview ICLR 2026匿名审稿稿）使用三个解耦视图、模糊成员权重和重叠ego-subgraph形成群体表示，并联合node-subgraph、subgraph-subgraph两种对比任务。
- **多成员参与学习：** 每个ego-subgraph成员以不同模糊权重参与整体表示；子图与其成员比较，重叠子图之间比较。不同于NCLA逐成员多正、N2N聚合、GSC/FOSSIL成员运输匹配。
- **负样本边界：** node-subgraph任务将子图外真实节点作为负对象；subgraph-subgraph任务将不相交子图作为负对象。但未看到独立传统node-node InfoNCE，不能算完整保留项目要求的传统节点级负样本。
- **评价：** 预训练不访问下游标签；作者先无监督学习embedding，再用L2正则逻辑回归评价节点分类，20个随机划分，验证集只调LR。视图数K=3，不是类别数。最终具体输出embedding分支仍待核。
- **数学/证据问题：** 子图交集关系与作者声称的原图邻接等价一般不成立；Eq6的正样本集合定义与文字/分母分解存在不一致。未找到作者官方代码，不能确定实现如何处理。
- **质量：** 新增一篇完整机制资产，显著补充E2/E4；但为审稿稿，未取得作者实现，且严格node-node负样本机制缺失，因此作为高价值近邻机制参照，不视为完全合规底座。无代码运行、复现或训练。
- **当前64份方法主文档（62份图相关资产＋2份跨域资产，含邻近/部分核查，不等于64个合规方法）。**
- **下一项 E14-M12第二轮：** 继续E2定向补强，寻找与MGDRL实质不同、同时保留传统node-node真实负的普通属性图节点级完整方法；重点核对成员集合/内部关系如何进入目标。完成后再进入E4的独立定向补强。


## E14-M12 第二轮已完成工作及质量（第29轮，机制对照完成）

[固定比较报告](W005_E14_M12_R2_E2_MEMBER_OBJECT_COMPARISON_2026-11-28.md)。本轮复用已有方法资产，不新增论文主文档。

- **E2机制地图：** 已区分Community-CL的成员分配列向量群体对比、GSC/FOSSIL的子图成员运输、MGDRL的重叠ego-subgraph模糊聚合、CueGCL的medoid伪监督、NCLA/N2N逐成员/邻域任务，以及STAR集合表示和高阶结构方法。
- **关键项目边界：** Community-CL保留node-level真实负及community-level对比，但M使用真实类别数；FOSSIL联合node InfoNCE与子图FGWD，但v2负池和测试选择有实现边界；MGDRL使用非成员真实节点负但无独立node-node InfoNCE；CueGCL保留基础节点对比但K/冻结读出未核。
- **覆盖判断：** E2机制覆盖已足以形成方向内地图并停止无边界搜索；严格满足未知类别数、传统node-node真实负、群体共同判别和冻结线性评价的完整方法仍不足。不是“没有相关方法”，而是没有已核实同时满足全部约束并证明群体任务独立价值的方法。
- **筛查边界：** 对generic hierarchical GCL under-review稿、GADREMC、CL-GCL、HAUL及M3SGCL现有摘要级证据进行定向筛选；不因标题含multi-scale/subgraph/group就新增资产或重复阅读。
- **质量：** 本轮完成E2不同学习组织比较；未新增论文文档、未运行代码、未训练、未选题。
- **下一项：** E14-M12第三轮转E4多粒度表示与读出定向补强，之后再完成E方向整体知识整合。


## E14-M12 第三轮已完成工作及质量（第30轮，部分完成；含补充证据）

[固定研究报告](W005_E14_M12_R3_E4_MULTIGRANULAR_TASKS_2026-11-28.md)；新增[GLPACO主文档](w005_methods/GLPACO.md)，补充[MTGCL主文档](w005_methods/MTGCL.md)。

- **E4完整方法比较：** MTGCL全局节点级实例对比＋局部树结构判别；G-Zoom micro/meso/macro节点、邻域和采样子图三任务；MGDRL node-subgraph/subgraph-subgraph；LS/GL-GCL多视角对象；GLPACO local/global表示协同与自适应loss calibration（仅摘要级）。
- **负样本单位：** MTGCL保留全局真实节点负并将非邻接节点作为局部结构负；G-Zoom只有micro用真实节点负、meso/macro用腐化负；MGDRL用非成员真实节点和非重叠子图作负，但无node-node InfoNCE；GLPACO负池未核。
- **读出：** MTGCL报告L2逻辑回归但最终表示分支仍需澄清；G-Zoom冻结原图/扩散视图节点表示；MGDRL报告L2逻辑回归但最终输出分支需澄清；GLPACO只确认linear-probe，严格协议未核。
- **MTGCL风险：** 多跳非邻接节点作为局部负样本，可能在同配图上造成假负压力；原文树边/正负集合、p_i权重和最终读出存在待澄清点。
- **GLPACO：** ESWA2026摘要确认多通道子图扰动、三通道、局部/全局表示及自适应loss calibration；作者报告6数据集linear-probe，4个有提升、Amazon-Computers低于部分基线。正文付费、负池/K/代码/冻结协议未核，因此只作为部分证据资产。
- **质量：** E4已有足够多的实质不同学习方式形成方向地图，不需要继续无边界搜集“多尺度”论文；证据边界仍保留。当前66份方法文档（64份图相关资产＋2份跨域资产，含邻近/部分核查，不等于66个合规方法）。无训练或选题。
- **下一项：** 进入E方向内部知识整合，形成E1–E5完整学习过程地图；不进入新方法构思或训练。之后返回W005总协调与B/F交叉整合。


## E方向内部整合第一轮已完成：E1–E5统一学习过程地图（2026-11-28）

[固定整合报告](W005_E_INTEGRATION_R1_UNIFIED_LEARNING_PROCESS_MAP_2026-11-28.md)。

- **统一过程：** 输入观察/关系来源 → 节点与多粒度表示形成 → 群体/成员对象形成 → 关系与比较任务组织 → 联合训练/反馈 → 最终节点读出。
- **E1–E5的联系：** E1关注群体在节点学习中的作用；E2关注多个成员如何共同形成学习对象；E3关注群体如何形成/更新；E4关注不同粒度表示和任务如何共同塑造节点表示；E5关注motif、超边、ego及高阶结构成员。五个入口相互交叉，不是五个模型模块。
- **核心区别：** 群体形成与群体作用不同；逐成员多正与成员集合整体判别不同；多尺度表示与多粒度学习对象不同；真实节点负、非成员节点负、非重叠子图负、腐化负和原型负不能混同；可微分配、离散重聚类、detach/EMA和交替更新必须按实际梯度路径区分；训练任务与最终读出分别判断。
- **与B/F交叉：** B提供关系适合性、困难度、候选池/参与和多负竞争的判断；E提供群体/成员/多粒度对象来源；F提供任务协同、共享表示、权重/调度与最终读出的分析。三者不互相替代。
- **项目适配：** 目前没有已核实方法可不经适配就同时满足未知类别数、传统node-node真实负、群体/成员共同任务和严格冻结线性评价。此为证据交集判断，不是说E方向没有成熟机制。
- **质量：** 形成第一版统一学习过程地图，完成跨E1–E5的机制连接；尚未完成跨入口完整框架的端到端对照，类别数、负池、梯度与读出缺口仍需保留。无新方法候选、无训练、无正式选题。
- **下一项 E整合第二轮：** 选择少量代表性完整方法，按同一完整GCL过程对照群体/成员关系进入节点任务的位置、正负对象、梯度反馈和最终读出，检验第一版地图是否遗漏重要联系；不重复论文拓展、不构思方法。之后回W005总协调与B/F交叉整合。



新增E方向内部整合第一轮待总协调整合：[E1–E5统一学习过程地图](W005_E_INTEGRATION_R1_UNIFIED_LEARNING_PROCESS_MAP_2026-11-28.md)。本轮将群体形成、多成员参与学习、不同粒度的学习任务、高阶结构及最终读出放回完整GCL过程，明确群体角色、成员对象、负样本单位、梯度反馈和readout之间的区别；与B的关系适合性/困难度/候选参与地图、F的多任务协同/表示职责地图建立交叉入口。当前只是E方向内部第一版整合，尚未完成跨入口完整方法框架对照；下一项E整合第二轮后返回W005总协调。仅E分支写入，待总协调读取和吸收。


## E方向内部整合第二轮已完成：代表性完整框架端到端比较（2026-11-28）

[固定比较报告](W005_E_INTEGRATION_R2_END_TO_END_FRAMEWORK_COMPARISON_2026-11-28.md)。

- **代表框架：** gCooL、HomoGCL、CSGCL、DPCAC、FOSSIL、S3-CL、G-Zoom、MGDRL、CueGCL、tree-guided MTGCL；交叉参考Community-CL、MLGCL、DCMSL、LS-GCL、MCGRL、HCL/HPoolGCL等。
- **完整比较维度：** 群体/成员形成、关系进入节点任务的位置、正负样本单位、实际梯度/反馈、最终节点读出、作者消融与项目适配。
- **关键综合：** 群体形成与群体作用位置不同；群体目标、节点关系权重、候选竞争条件、伪监督、成员集合任务和多粒度任务不同；真实节点负、非成员负、非重叠子图负、腐化负和原型负不能混同；任务目标与最终读出必须分开判断。
- **与B/F交叉：** E的群体/成员/多粒度对象来源可与B的负样本候选/参与/困难度地图、F的任务协调/表示分工地图整合。
- **质量：** E方向内部整合达到可汇合质量；仍保留CueGCL、GLPACO、GL-GCL、CGKS、M3SGCL等证据缺口，以及E/F重复主文档归属待协调。没有新方法候选、训练或正式选题。
- **下一项：** 交回W005总协调，将E地图与B-S3.1、F最新任务地图进行整体交叉整合；由用户决定后续是继续研究、发展方法还是补证。



新增E方向内部整合第二轮待总协调整合：[代表性完整框架端到端比较](W005_E_INTEGRATION_R2_END_TO_END_FRAMEWORK_COMPARISON_2026-11-28.md)。报告将gCooL/HomoGCL/CSGCL/DPCAC、FOSSIL、S3-CL、G-Zoom、MGDRL、CueGCL、tree-guided MTGCL等放入统一GCL过程，对照群体/成员形成、作用位置、真实节点负与其他负对象、梯度反馈和最终读出。E方向内部整合已达到可汇合质量；待总协调与B-S3.1、F最新任务地图交叉整合。未形成新候选或训练授权。


## 阶段3当前工作安排与进度（2026-11-28）

总计划：[W005-E阶段3工作安排](W005_E_STAGE3_INTEGRATION_PLAN_2026-11-28.md)。

| 阶段 | 任务 | 当前状态 |
|---|---|---|
| S3.1 | E1–E5统一学习过程地图 | 已完成第一版，复用既有R1地图；必要时按后续发现修订 |
| S3.2-主题一 | 群体如何形成、成员关系如何确定 | 两轮比较已完成，达到进入主题二的知识整合质量；原文/代码缺口保留 |
| S3.2-主题二 | 多个成员如何共同参与学习 | 两轮比较已完成，达到进入主题三的知识整合质量；原文/代码缺口保留 |
| S3.2-主题三 | 群体关系如何改变节点对比学习 | 两轮比较已完成，达到进入主题四的知识整合质量；实现/证据缺口保留 |
| S3.2-主题四 | 多粒度表示与不同粒度任务如何塑造节点表示 | 两轮比较已完成，达到进入S3.3的知识整合质量；实现/证据缺口保留 |
| S3.3 | 作者实验与Suitable历史证据整合 | 两轮完成，作者消融归因与Suitable历史结果映射已完成 |
| S3.4 | E方向整体综合与发展入口 | 已完成；待W005总协调与B/F最新成果汇合，用户决定后续方法发展 |

### S3.2主题一第一轮已完成工作及质量

[固定报告](W005_E_S3_2_THEME1_GROUP_FORMATION_AND_MEMBERSHIP_R1_2026-11-28.md)。

- 建立五个交叉观察维度：关系来源、成员表达、更新方式、梯度反馈、群体粒度/K。
- 比较固定结构分区（CSGCL、CAP、IGCL-CS）、在线表示聚类（gCooL、HomoGCL、DPCAC、MCGRL）、可学习中心/软硬成员（AUAR、Community-CL）、medoid伪监督（CueGCL）、重叠模糊成员（FCGL）和层次群体（Mazi）。
- 明确固定群体不等于同一种学习方式：CSGCL改变观察/候选logit，CAP改变正样本来源，IGCL-CS形成粗粒度群体对象。
- 明确在线群体形成不等于端到端可微：gCooL是detach硬分配与中心更新/下一轮反馈；HomoGCL软成员关系可经saliency回传节点表示；DPCAC的双分配主要以离散共同归属影响节点负权。
- 区分同层重叠成员与跨层嵌套群体；区分群体中心、成员均值、成员分配向量和真实medoid。
- **质量：部分完成。** 已形成第一版跨方法地图，但成员关系质量/稳定性、群体粒度选择和Suitable历史证据尚未深入；FCGL、CueGCL、AUAR等仍有原文/代码缺口。
- **本轮后续：** 主题二第一轮已完成，形成多成员参与学习方式地图；下一项主题二第二轮，比较成员差异保留、成员贡献分配和集合内部关系。不重新搜索普通邻居多正或普通子图池化变体，不构思方法、不训练。



### S3.2主题一第二轮已完成工作及质量

[固定报告](W005_E_S3_2_THEME1_GROUP_QUALITY_STABILITY_GRANULARITY_R2_2026-11-28.md)；新增部分核查方法资产[SR-SPG](w005_methods/SR_SPG.md)。

- **概念边界：** 区分成员归属程度、pair关系质量、群体结构强度、成员代表性、成员不确定性/置信度、跨视图一致性和时间稳定性。它们不能统一叫作成员可靠性。
- **成员质量：** HomoGCL软分配是成员关系表示，saliency是节点对关系；FCGL模糊度是重叠归属；Community-CL边际熵约束整体分配分布，不是节点置信度；CAP代表子图筛选是结构代表性；gCooL/CSGCL的结构强度不是成员级可靠度。
- **关系质量边界：** SPGCL和NS4GC主要作用于节点对关系，而不是节点对群体的成员归属。NS4GC原文/作者代码已定向核查，训练目标为self-alignment、node-neighbor alignment和semantic-aware sparsification，不是传统node-node InfoNCE；其作者代码最终K-means评估直接从Y读取簇数，故仅作关系矩阵参照。
- **稳定性：** 区分固定分区、在线重分配、跨视图/跨拓扑一致、周期性medoid刷新、交替优化和EMA时间平滑。DPCAC/MCGRL主要处理跨视图/拓扑关系；SR-SPG摘要明确提出EMA原型与时间平滑自训练目标，属于时间稳定参照，但全文公式/代码/负池/K/冻结读出仍未核。
- **粒度：** K不是唯一尺度；成员规模分布、重叠、层次、核心/外围和群体承担的学习角色都影响对象粒度。CAP作者结果显示社区划分方式和粒度会显著改变配方结果；DPCAC、MCGRL、Community-CL等存在真实类别数依赖。
- **独立判断：** 稳定不等于正确；固定分区可能稳定地保留错误，EMA可能延迟纠错，跨视图一致也可能共享偏差。软成员不自动校准为置信度。评价群体稳定性时，不能直接比较原始cluster ID，需处理簇编号置换。
- **质量：** 主题一两轮已足以形成群体形成、成员表达、质量、稳定性和粒度的比较地图；不再继续无边界搜集聚类算法。证据缺口保留，不宣称主题一所有论文机制已完全核实。
- **下一项：** S3.2主题二第一轮，比较逐成员比较、成员加权聚合、集合整体判别、子图成员匹配和成员分配向量等方式；继续区分成员归属、成员贡献、关系质量与成员可靠性。无方法构思、无训练、无选题。



### S3.2主题二第一轮已完成工作及质量

[固定报告](W005_E_S3_2_THEME2_MEMBER_COLEARNING_R1_2026-11-28.md)。

- **逐成员比较：** NCLA让多个邻居分别进入节点正项；成员仍各自比较，但邻居同时进入分母，原节点负关系发生变化。它不是群体整体判别。
- **先聚合再比较：** N2N先形成邻域向量，再让中心节点与邻域整体比较；成员进入损失前已经合并，不再逐个作为比较对象。
- **加权成员整体：** MGDRL为每个重叠ego-subgraph计算成员权重，形成局部整体表示，再做集合—集合、集合—成员两项任务；有非成员真实节点负，但没有独立传统node-node InfoNCE。
- **集合函数：** STAR把相似节点分成两个子集合，用集合函数形成两个集合向量，保留节点任务并增加集合任务；集合表示进入其少样本读出，但下游不是本项目普通冻结线性评价。STAR复用F分支主文档。
- **成员逐个匹配：** GSC/FOSSIL不把子图成员简单平均，而是保留成员特征及内部关系进行软匹配。GSC没有传统节点级负；FOSSIL增加节点InfoNCE，但v2负池仅为采样子图成员并集。
- **成员组成向量：** Community-CL直接比较全图节点的群体成员分配模式，同时保留节点任务，但群体头维度使用真实类别数。
- **群体代表伪监督：** CueGCL通过medoid提供群体身份训练信号，不等于所有成员作为集合共同比较。
- **结构成员聚合/关系调整：** PASCAL把motif成员聚合进节点表示但没有独立motif对比；ROSEN在局部成员关系上调整节点学习，更接近主题三；MUSE是自身属性与邻域信息分工，不是集合级比较。
- **质量：** 第一轮已形成主要共同学习方式地图；第二轮进一步比较了成员差异、权重含义、集合内部关系、重叠成员的多重训练路径及最终读出。主题二达到进入主题三的知识整合质量；不宣称所有论文机制均已完整核实。
- **第二轮报告：** [成员差异、成员贡献与集合内部关系](W005_E_S3_2_THEME2_MEMBER_DIFFERENCES_CONTRIBUTION_AND_INTERNAL_RELATIONS_R2_2026-11-28.md)。
- **下一项主题三第一轮：** 群体关系怎样进入节点正样本、其他真实节点负样本候选、负样本权重和实际分母；检查群体内节点是否仍互相竞争、群体间关系是否带来新的节点判别要求。复用E既有方法并与B分支负样本研究交叉对照。无方法构思、无训练、无选题。



### S3.2主题二第二轮已完成工作及质量

[固定报告](W005_E_S3_2_THEME2_MEMBER_DIFFERENCES_CONTRIBUTION_AND_INTERNAL_RELATIONS_R2_2026-11-28.md)。

- **成员差异：** NCLA逐个比较成员；N2N先聚合；MGDRL按成员权重聚合；STAR用集合求和；GSC/FOSSIL保留成员逐个匹配；Community-CL保留全图成员分配位置。它们保留的信息不同，不能统称为集合表示。
- **成员贡献：** 区分N2N均值、NCLA正项相似度影响、MGDRL模糊成员权重、GSC/FOSSIL等量匹配质量、STAR求和、CAP代表成员筛选、PASCAL结构出现次数和ROSEN局部关系权重。任何一种都不自动等于成员可靠性或对分类的真实贡献。
- **集合内部关系：** GSC/FOSSIL显式比较成员特征和内部结构；ROSEN估计局部成员间关系但主要调整中心—邻居正关系；MGDRL、STAR比较合成后的集合表示，没有像GSC/FOSSIL那样直接匹配成员间连接；NCLA/N2N主要是中心—成员关系；Community-CL比较全图成员组成；PASCAL以motif结构组织节点表示但无独立motif对比。
- **重叠成员：** 同一节点可进入多个局部集合并接受多条训练路径。MGDRL一阶邻域中，节点会出现在自身及相邻中心的集合里；高连接度节点可能因此拥有更多梯度来源。这是机制推论/待验证风险，不是作者已证明的性能偏差。
- **节点表示与读出：** GSC/FOSSIL的集合任务通过共享编码器间接影响最终节点表示；FOSSIL最终读原图融合节点向量，但其公开实现的融合门控另行更新。MGDRL最终具体冻结读出仍待核；STAR论文和公开代码的读出路径有差异。群体表示本身好，不代表冻结节点表示一定更好。
- **历史证据约束：** main共同研究基础中的W004结果显示，成员辅助相对自身属性辅助仅有很小差距，CiteSeer还低于当时基准；W001也有局部竞争集中伤害全局节点区别的反例。不能把增加成员/群体辅助目标直接解释为独立贡献。
- **质量：** 主题二两轮已形成足够完整的比较地图，可进入主题三；仍保留MGDRL读出/关系定义、FOSSIL代码差异、STAR读出差异及CueGCL/FCGL证据缺口。Suitable历史实验的完整对照留待S3.3。
- **下一项：** S3.2主题三第一轮，系统比较群体关系如何改变节点正负样本组织和其他真实节点负样本竞争；与B分支负样本研究交叉对照。不进入方法构思或训练。



### S3.2主题三第一轮已完成工作及质量

[固定报告](W005_E_S3_2_THEME3_GROUP_RELATIONS_IN_NODE_CONTRAST_R1_2026-11-28.md)。

- **正负样本身份改变：** CAP用固定社区决定节点正样本来源和异社区负样本来源；HomoGCL用软群体关系给邻居正项加权，同时将邻居整体排除出负池；ROSEN从局部成员关系估计邻居正项权重，剩余节点作为负向比较对象，但原文未充分说明是否保留独立身份正项。
- **负样本作用改变：** DPCAC保留跨视图全部真实异节点负样本，对双分组共同归属的节点降低负权；它还有节点—群体中心目标，直接群体损失早期退场而负权继续更新。
- **候选分数改变：** CSGCL给所有候选节点logit加社区强度偏置；正样本和负样本候选都会受影响，节点角色不变，且不是按A与B是否同群直接加权。
- **额外群体任务：** gCooL保留节点实例InfoNCE并增加节点—群体比较；CueGCL增加medoid伪监督和聚类空间对齐，但是否显式过滤同群负样本未核；Community-CL另有群体成员分配向量比较，但群体头维度使用真实类别数。
- **改变消息传递：** AUAR的硬群体分配控制邻居信息混合，节点对齐分母仍包含所有真实节点；群体关系先改变节点表示，而非直接改写正负样本名单。
- **与B交叉：** GDCL用伪簇过滤部分其他真实节点负样本；GRAPE学习节点对关系矩阵，分别用于负样本屏蔽或正关系增加；ProGCL是负样本可靠性加权；PNS是负候选筛选与集合选择；NegAmplify/AdNGCL按难度分组，active负样本仍共同进入一个InfoNCE分母。难度分组不等于语义群体。
- **关键边界：** 其他真实节点负样本指实际节点表示，不等于语义上已确认的异类节点；群体成员关系也不是真实标签。候选、实际参与和分母不能混为一谈。
- **质量：** 第一轮已覆盖群体关系改变节点对比的主要方式；主题三尚未收束，仍需第二轮比较节点级实例对比任务与群体关系任务的相互作用、群体内外负样本的保留/降权/排除，以及关系更新对节点竞争的影响。
- **下一项主题三第二轮：** 聚焦DPCAC、HomoGCL、gCooL、GDCL、GRAPE等代表方法，比较节点级实例对比目标与群体目标如何共存；区分降权、过滤、增加正质量和额外群体比较；补核作者消融和关键实现差异。无新论文主文档、无方法构思、无训练。



### S3.2主题三第二轮已完成工作及质量

[固定报告](W005_E_S3_2_THEME3_GROUP_NEGATIVE_INTERACTION_R2_2026-11-28.md)。

- **DPCAC：** 两种当前分组都认为A、B同群时，B仍留在对比损失分母中的其他真实节点负样本项中，只降低权重；节点—群体中心目标在训练早期逐渐退场，但群体关系对节点负权的影响继续更新。公开配置K与真实类别数相同，评估代码存在测试驱动停止/选优。
- **GDCL：** 当前伪群体中的节点不再进入A的负样本候选，但不自动成为正样本；聚类目标与节点级实例对比共同训练。公开代码使用真实类别数、标签参与检查点选择且存在正样本列表构造问题。
- **gCooL：** 节点级实例对比任务保留其他真实节点负样本，同时增加节点—群体中心比较；同群节点仍可能是节点任务中的负样本。作者WikiCS消融支持两类任务联合训练，但K与真实类别数设置及测试选优不符合项目直接使用要求。公开代码的硬分配/停止梯度路径和群体损失日程与论文描述有差异。
- **HomoGCL机制纠正：** 被移出负样本池的是图邻居，不是所有同群节点；同群但非邻居节点仍可作为负样本。邻居正项权重由软群体分配相似度决定。公开代码负掩码还有跨视图身份排除边界，未运行验证影响。
- **GRAPE：** 同一关系矩阵的负项屏蔽与正项增加是论文中的两种不同使用方案；关系矩阵通过周期性自表达估计进入节点对比。公开代码与论文的mask/positive实现存在差异，不能混成一个已复现版本。
- **关键区分：** 降低负权不等于移除负样本；移除负样本不等于增加正样本；增加群体中心任务也不等于直接把同群节点互相设为正样本。
- **关系来源：** CAP使用固定拓扑社区；HomoGCL使用当前表示形成的软分配并仅对图邻居组织正项；DPCAC用两种当前分组的一致性降负权；GDCL用伪群体过滤负候选；gCooL用群体中心作为额外比较对象；GRAPE使用节点对关系矩阵，不依赖互斥社区。
- **历史约束：** W004成员辅助相对自身属性辅助仅有很小差距，CiteSeer还低于当时基准；W001局部困难负样本过度集中曾损害全局节点区别。不能默认群体目标越强越好。
- **质量：** 两轮已覆盖群体关系改变节点正负角色、负权、负候选、额外群体任务及关系估计进入训练的主要方式；达到进入主题四的知识整合质量。未核论文/代码及项目协议边界保留，不宣称完全合规方法已经找到。
- **下一项主题四第一轮：** 比较节点、邻域、子图、群体、全局及不同传播层次的表示和任务，检查其他真实节点负样本、共享编码器梯度和最终冻结节点读出。无新论文主文档、无方法构思、无训练。



### S3.2主题四第一轮已完成工作及质量

[固定报告](W005_E_S3_2_THEME4_MULTIGRANULAR_TASKS_AND_NODE_READOUT_R1_2026-11-28.md)。

- **节点—邻域—子图三项任务：** G-Zoom让同一目标节点同时参与node-node、node-neighborhood、node-sampled-subgraph三项任务；只有micro节点任务使用其他真实节点负，meso/macro使用打乱特征得到的腐化表示。三项共同更新共享编码器，最终两种图观察的节点表示相加。
- **节点任务＋整图任务：** MLGCL在原图与feature-kNN图上保留同身份节点对比，其他真实节点为负；另外将两图节点均值池化成整图向量，整图间互为正、腐化图摘要为负。最终只读取节点编码器表示，不读整图向量。
- **全局与局部节点关系：** MTGCL保留全局同身份节点对比，并在局部树结构上比较节点及树邻接节点；两项均以真实节点为负，但局部树边定义和最终读出仍有疑点。
- **节点/中心/子图摘要配对：** LS-GCL使用全图节点、局部子图中心和局部成员均值形成三种配对任务；只有局部节点—全图节点任务明确使用其他真实节点负样本，另外两项使用其他子图摘要。其margin公式方向和最终冻结读出未核；GL-GCL仅有预览级四类任务描述，不能把LS-GCL公式直接套到GL-GCL。
- **不同传播范围＋群体原型：** S3-CL用不同传播步数的节点表示开展结构比较，并另有节点—原型语义任务；结构负样本按不同伪原型筛选真实节点，最终读取混合传播后的投影前节点表示。论文机制与公开主脚本不一致。
- **不同GNN层：** LCN让同一节点的浅层与深层表示比较，其他真实节点为负，最终读取最深层节点表示；不同层任务共享同一编码链。作者结果显示层次组合并非越多越好。
- **池化层次：** HCL在各层让节点与该层图摘要比较，负对象是腐化表示；HPoolGCL在不同池化层比较保留节点与原图目标，累计舍弃的真实节点作为粗层负，但没有完整传统node-node实例任务，且池化评分梯度和测试选优有实现边界。
- **辅助表示：** Str-GCL保留主节点级实例对比及真实节点负，同时训练规则表示并与主表示匹配；规则分支不直接进入最终读出，主GNN节点表示仍通过共享训练受影响。
- **邻近而非直接GCL：** Mazi维护嵌套社区层次并让节点表示与parent community共同更新，但采用Skip-gram负采样而非传统节点级GCL；只作为层次群体反馈参照。MGDRL/GSC/FOSSIL/STAR复用主题二已有结论，不重复建档。
- **关键区分：** 多粒度任务、层次池化、不同传播范围、不同GNN层、节点—群体中心和全图摘要不是同一种“多尺度”。“全图节点表示”仍是单个节点向量；“整图表示”才是全体节点池化后的一个图向量；G-Zoom的macro是采样子图摘要，不是整张原图摘要。
- **质量：** 第一轮形成任务单位和负对象地图；第二轮已核对G-Zoom、MLGCL、LCN、S3-CL、MTGCL、HCL、HPoolGCL、Str-GCL的梯度路径、最终读出与作者消融。主题四达到进入S3.3的知识整合质量，但GL-GCL、LS-GCL、MTGCL、HCL、HPoolGCL等仍有原文/代码/读出缺口，保留未知，不宣称全部证据闭合。
- **下一项S3.3：** 建立作者实验与Suitable历史证据对照地图，检查作者消融是否同时改变编码器、视图、负池、读出和训练日程；对照W001–W004正面结果、无增益和失败尝试；区分项目协议适配与作者论文效果。无新训练、无正式选题。



### S3.2主题四第二轮已完成工作及质量

[固定报告](W005_E_S3_2_THEME4_GRADIENT_READOUT_ABLATION_R2_2026-11-28.md)。

- **G-Zoom：** node-node、node-neighborhood、node-sampled-subgraph三项经共享GNN共同训练；邻域/子图聚合将梯度传回成员节点，PPR/top-k决定成员但不是由该损失直接学习的连续权重。最终读出两种图视图节点表示之和。作者Cora消融支持联合任务，但ogbn-arxiv去掉meso略高；只有micro使用真实节点负。
- **MLGCL：** node-node真实节点对比和graph-graph摘要对比共同更新共享GNN；图级损失经mean pooling传回参与池化的节点。最终读取原图GNN节点表示。Table5支持联合目标，但feature-kNN图也是配方组成，作者代码和严格测试隔离未核。
- **LCN：** 同节点浅层/深层双向对比，以及输入属性—浅层对比，共同更新编码链；残差使浅层信息进入后续层。最终读取最深层投影前表示。作者Table6显示跨层任务增益受数据集影响，PubMed cross-only优于完整；Wide脚本条件判断存在恒真问题，不与普通脚本混同。
- **S3-CL：** 结构目标通过多尺度投影路径更新编码器；节点—原型语义目标直接更新混合传播后的节点表示。E步原型推断停止梯度，M步更新编码器/投影头；最终读取混合传播后的投影前表示。作者消融支持结构/语义两项，但公开main脚本用固定KMeans且结构损失并非论文跨尺度实现，不能当作复现。
- **MTGCL：** 全局节点对比和局部树结构节点对比按论文描述共同更新共享GCN/投影头；最终原图/树视图读出仍未知。作者去tree-view在Cora/CiteSeer下降、PubMed上升；树边定义和局部正负范围仍有疑点。
- **HCL：** 各池化尺度节点—图摘要目标共同训练层次表示，负对象为属性打乱腐化表示；作者称端到端，但top-k评分梯度和最终跨层读出无代码确认。作者消融支持多尺度/多通道在其配方中有贡献，但不保留传统节点实例负。
- **HPoolGCL：** 最细层只有节点—目标正向相似项，N为常数，不是传统负分母；粗层以累计舍弃真实节点为负。target由同一online encoder no-grad重算并detach，最终读取原图encoder投影前表示。可见代码的fitness未参与损失，池化评分梯度仍受缺失自定义层限制；公开评价按test选epoch。
- **Str-GCL：** 主节点InfoNCE、规则表示对比、主/规则整体匹配共同反向传播；整体匹配两端可微，影响主编码器。最终只读取主GNN节点表示。Cora消融显示整体匹配贡献较明显，规则自身对比独立增量很小；手工规则相对普通辅助分支的独立价值未隔离。
- **跨方法认识：** 辅助表示不进入最终读出，不等于没有影响；关键是损失是否经实际梯度路径改变最终节点编码器。多任务联合不等于天然互补；作者消融需检查是否同时改变视图、增强、编码器、负池、读出和训练日程。
- **历史约束：** H/Z和层表示组合有项目正面依据；W001成员软关系存在配置依赖及局部困难负集中反例；W004成员辅助相对自身属性辅助仅有很小差距，CiteSeer还低于当时基准。额外辅助任务必须证明特定学习内容的增量。
- **质量：** 主题四两轮完成，达到进入S3.3的知识整合质量。GL-GCL、LS-GCL、MTGCL、HCL、HPoolGCL等原文/代码/读出缺口保留，不宣称全部证据闭合。
- **下一项S3.3：** 作者实验与Suitable历史证据整合。建立作者消融—项目历史结果对照地图，区分作者协议、项目结果、机制分析和待验证假设。无新论文主文档、无训练、无正式选题。



### S3.3第一轮已完成工作及质量

[固定报告](W005_E_S3_3_AUTHOR_AND_SUITABLE_EVIDENCE_MAP_R1_2026-11-28.md)。

- **主题一群体形成：** 作者结果支持群体粒度、成员筛选和群体反馈会影响训练；gCooL有节点/群体联合任务证据，HomoGCL软邻居略高于硬邻居，CAP代表性子图筛选消融有效；但K依赖真实类别数、监督微调、增强主导收益和消融不足等限制分别存在。
- **主题二多成员参与学习：** FOSSIL、STAR、MGDRL、GSC、NCLA、Community-CL提供成员分别比较、集合聚合、子图匹配、节点—群体成员向量等先例；复杂FGWD不普遍优于简单池化，少样本评价、子图负对象、真实类别数、代码/读出边界不能忽略。
- **主题三群体关系进入节点对比：** CAP、HomoGCL、DPCAC、gCooL、GRAPE、GDCL、CSGCL等分别改变正负样本身份、负权、负候选、群体比较或候选分数。降低负权、过滤负样本、增加正项、增加群体中心任务不是同一种作用。
- **主题四多粒度任务：** G-Zoom、MLGCL、LCN、S3-CL、MTGCL、HCL、HPoolGCL、Str-GCL有不同程度的作者消融支持；但跨数据集不总是正向，部分任务使用腐化负或池化舍弃节点负，部分代码/读出/测试协议不满足项目要求。
- **Suitable正面与反例：** H/Z及上下文正目标有实际正面证据；W001成员软关系只在原配方有小幅收益，强GRACE上不及普通身份或简单P保护；W001负集合R24简单处理有小收益但强配方增量很小，R25复杂覆盖未胜简单质量/多样性；W003条件鲁棒未超过匹配统一鲁棒目标；W004成员辅助相对自身属性辅助仅高0.0864个百分点，CiteSeer迁移低于GRACE H。
- **核心判断：** 群体、成员和多粒度机制都有成熟研究先例，但作者完整配方的提升不等于机制独立收益；Suitable历史结果显示额外成员任务、关系变化、负样本筛选和更复杂集合组织经常不能超过简单替代。必须检查真实节点负、类别数、最终读出、梯度路径和评价协议。
- **证据边界：** Suitable历史Cora测试曾参与开发，不能包装成新的独立盲测；训练/续训条件数不是独立编码器种子数；作者协议不同的分数不能横向排名。
- **质量：** 两轮完成。第一轮建立四主题作者消融与项目历史证据对照地图；第二轮逐项复核作者消融归因、Suitable正面/反例映射、独立种子、读出和测试边界。达到进入S3.4整体综合的质量。
- **下一项：** S3.4整体综合已完成；当前待W005总协调与B/F最新成果汇合。无新训练、无正式选题。



### S3.3第二轮已完成工作及质量

[固定报告](W005_E_S3_3_AUTHOR_ABLATION_ATTRIBUTION_AND_PROJECT_MAPPING_R2_2026-11-28.md)。

- **作者消融归因：** 复核gCooL、HomoGCL、CAP、CSGCL、DPCAC、FOSSIL、STAR、GSC、G-Zoom、MLGCL、LCN、S3-CL、MTGCL、HCL、HPoolGCL、Str-GCL等方法的消融比较，区分任务开关、完整配方变化和证据不足。完整模型优于删减模型不自动证明某一损失或关系机制具有独立贡献。
- **群体形成与成员关系：** W004 V19的成员来源变化没有带来稳定分类收益；W001成员关系结果受基础配方影响。不能把成员覆盖或关系来源增加直接解释为新增判别信息。
- **多成员参与学习：** W001 R21在更强配置下，成员关系不如普通身份学习或简单P保护；W004 V12成员辅助相对自身属性辅助仅有0.0864个百分点差距，CiteSeer还低于GRACE H。成员任务的特异性价值尚未建立。
- **群体关系进入正负样本：** W001局部困难负集中出现不利结果；R24简单负权有小幅收益但强配方增量很小；R25复杂覆盖未胜简单质量/多样性；W003条件q未超过匹配的统一鲁棒目标。正向成员关系收益不能外推为负向过滤收益。
- **多粒度任务与读出：** H/Z和上下文正目标有项目正面依据，但任务增量必须在匹配编码器、容量、训练配方和最终读出下判断。辅助分支不进入读出仍可能通过共享编码器影响节点表示；有梯度不等于有独立研究价值。
- **统计与评价边界：** W001/W003/W004中的训练或续训条件数不等于独立编码器随机种子；旧Cora测试曾参与开发，不能称为新盲测；作者监督微调、少样本、聚类、线性探针和严格冻结线性评价不能混排。
- **质量：** S3.3第二轮完成，作者消融归因与Suitable历史结果逐项映射已完成；保留作者论文、项目结果、机制分析和待验证假设的边界。没有新增论文主文档、没有训练或选题。

### S3.4已完成：E方向整体综合与发展入口（2026-11-28）

[固定报告](W005_E_STAGE3_SYNTHESIS_2026-11-28.md)。

- **E方向定位：** 群体/成员关系与不同粒度的表示对象怎样进入节点级GCL完整学习过程，并最终改变冻结节点表示；不是单纯社区检测或增加一个群体loss。
- **四主题关系：** 群体形成决定关系来源；多个成员可以分别参与、聚合或作为集合参与比较；群体/成员关系可以改变节点级正负比较；不同粒度的表示对象可以形成新的比较关系并影响节点表示。四主题是观察同一完整GCL的不同位置，不是必须串行堆叠的四个模块。
- **五种关系/任务作用：** 关系来源、节点参与、比较对象、训练反馈、最终读出必须分开判断；群体关系可用于正样本、负权、负候选、群体目标、集合任务或消息/观察组织。
- **发展入口及层级：** A观察群体/成员关系怎样改变节点级比较关系；B观察单个节点与群体中心/原型怎样直接比较；C观察多个成员怎样分别参与、聚合、作为集合比较、形成群体池化特征表示或成员分配向量，或保留内部关系参与匹配；D观察不同粒度的表示怎样形成、彼此比较并影响节点表示。A可与B/C结合；B重点是节点—群体代表比较，C重点是多成员本身、池化后的群体特征或成员分配模式怎样成为比较对象，D重点是不同粒度的表示与比较对象。Community-CL的全图成员分配向量和DCMSL的群体池化特征向量都是群体—群体比较对象，不是节点—群体代表比较。多任务职责分配、权重、训练日程和梯度协调主要与F方向交叉。四者不是互斥候选、优先级排名或必须同时包含的模型模块，也不是穷尽分类；消息传递、邻居信息聚合和图观察构造等其他作用仍开放。群体形成与更新作为贯穿各入口的关系来源和反馈机制，不单独强制成为模块。
- **跨W联系：** E提供群体/成员/子图/原型及不同粒度表示对象；B提供负样本适合性、困难度、候选和集合组织；F研究多个任务的职责分配、梯度协调、训练调度和最终表示。E×B的关键不是把群体等同类别，而是群体关系怎样改变其他真实节点负样本学习；E×F的关键是这些不同对象之间应建立什么比较关系、比较信号怎样影响节点表示，以及多个任务如何由F进一步协调。
- **证据判断：** 作者有多种成熟机制和局部正面消融，但协议、负样本对象、类别数、代码、读出和测试隔离差异明显；Suitable显示成员辅助、局部负关系、复杂负集合和多粒度比较均存在配置依赖、简单替代和跨图反例。尚无一个方法已在项目全部硬约束下证明独立冻结线性收益。
- **未解决边界：** GL-GCL、LS-GCL、CGKS等全文/负池/读出缺口；HCL/HPoolGCL/MTGCL等池化、树边或读出疑点；成员特异性、群体关系对节点负样本学习的独立价值，以及不同粒度比较对象的跨图稳定性仍待验证。
- **质量：** E方向阶段3完成整体综合质量；未提出完整新方法、未正式选题、未启动训练。
- **下一项：** E阶段3成果已纳入[W005总体整合R2](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/W005_INTEGRATION_R2_CROSS_DIRECTION_LEARNING_ORGANIZATION_2026-11-29.md)。按总协调STATE，先等待B-S3.4完成，再由总协调开展W005总体R3；E分支当前不新增论文研究轮次。

