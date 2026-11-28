# W005-F S3.1 R2 — 全量已有资产任务—机制矩阵

日期：2026-11-28  
状态：F本地84份方法/项目资产已完成映射；跨B/E资产按唯一主文档复用。  
用途：与 [R1统一学习任务地图](W005_F_S3_1_R1_MAP_SKELETON_AND_PRESSURE_TEST_2026-11-28.md) 配套。此矩阵是任务级映射，不是论文排名、方法推荐或合规名单。

## 1. 记录规则

### 1.1 学习任务标记

这些标记描述实际优化要求，不是互斥论文类别。一篇方法可有多个标记，同一标记下也可能存在完全不同的损失和梯度路径。

| 标记 | 实际学习要求 | 需要记录的对象 |
|---|---|---|
| T1 | 节点身份/实例比较 | anchor节点、同一节点跨视图/跨表示正对象、真实节点负对象及实际分母 |
| T2 | 节点—邻居/成员关系比较 | anchor与邻居或成员集合；成员是否逐个进入目标、是否只形成集合表示 |
| T3 | 节点相对关系、集合排序或triplet | 近/远节点集合、相对分数分布、triplet三元组；不强制套InfoNCE |
| T4 | 节点—群体/原型/中心比较 | 节点、所属群体中心、其他群体中心；真实节点负与群体负分开 |
| T5 | 节点—子图或子图—子图比较 | 节点、其局部子图、其他子图及子图摘要 |
| T6 | 节点—全局图/图级对象比较 | 节点patch、所属图summary、其他图summary；区分单图与多图 |
| T7 | 节点—属性/特征/通道比较 | 属性中心、特征维度、通道表示或node-attribute对象 |
| T8 | 分配/聚类一致性目标 | 软分配、assignment、伪簇统计或跨视图分配目标 |
| T9 | 腐化对象判别/互信息估计 | 原始节点/patch与打乱、腐化或错配对象；负样本不是自动等于真实节点负 |
| T10 | 重建、预测、矩约束或其他辅助正则 | 被预测/重建/约束的对象及其梯度路径；不自动算独立对比任务 |
| T11 | 任务关系估计、迁移或训练后融合 | 独立任务表示、任务间可迁移性、后融合权重 |

### 1.2 跨任务控制标记

- C1 候选/关系控制：改变正负候选、候选池边界、关系过滤或样本集合。
- C2 pair贡献控制：候选仍在，但改变相似度logit、pair权重或目标质量。
- C3 节点参与控制：区分只改变某节点的候选集合、改变其anchor参与、只抽取部分anchor、或让不同节点执行不同任务。
- C4 时间/反馈控制：任务条件日程、任务加入/退出、交替更新、关系重新估计或目标刷新。
- C5 参数协作：共享/独立编码器、共享分母、独立损失、stop-gradient、EMA、任务权重及梯度协调。
- C6 表示职责与readout：训练参照、辅助分支、融合表示、最终冻结节点表示分别记录。

### 1.3 证据和项目适配

矩阵中的机制按现有单篇文档的证据范围记录。标注“部分/摘要/预览”时，不补猜未取得的anchor、负池、梯度或readout。项目适配至少分别检查：预训练标签/真实类别数、传统真实节点负样本、冻结线性读出、验证/测试隔离。邻近方法可以提供学习组织知识，但不自动计入直接合规方法。

## 2. 任务级组织总览

| 任务标记 | 已覆盖的不同学习方式 | 代表资产 | 关键辨析 |
|---|---|---|---|
| T1 | 同节点跨视图、跨层、跨模型、跨扩散、跨阶段身份比较 | Sp2GCL、LCN、DiGCL、MDGCL、MERIT、MHGCL-HA、ASPECT | 多个表示/视图可以仍是同一个身份目标；不按分支或loss数量计算任务数 |
| T2 | 邻居正集合、逐节点邻居筛选、跨模型邻域关系 | GraphECL、NCLA、NHGMI、ML²-GCL、GCL-GATH、GTCA | 样本候选改变不等于节点执行了不同任务；需说明邻居是否逐个参与目标 |
| T3 | 结构距离壳层、triplet、粗细关系分布、正负关系平滑 | RELGCL、SimGRL、C2F、NeRS、RGRL、UGCL(ICDM2022) | 集合相对比较、triplet、分布匹配与InfoNCE不是同一目标 |
| T4 | 节点—群体、节点—原型、中心竞争、群体级独立任务 | S3-CL、gCooL、DCMSL、STAR、RGC、CGWD、SCGAT | 群体可过滤真实节点负、改变pair贡献、作为独立对象或替代节点负；四者不能混称 |
| T5 | node-subgraph、subgraph-subgraph、中心节点—上下文子图 | MHGC、G-Zoom、SubG-Con、LS-GCL、STAR、HCHSM | 子图负不是传统节点embedding负；图级下游pooling不等于图级预训练任务 |
| T6 | node-global、node-graph、local-global、graph-instance | DGI、MVGRL、DIMP、DGSI、InfoGraph、GraphLoG、MLGCL | corruption patch、其他图summary、真实节点负和全局原型是不同负对象 |
| T7 | feature/channel、node-attribute、特征维度或属性中心目标 | CDLG、HDMI、GRASS、MLG-CPC、FB-GCL、DCLN | 特征维度/属性中心负不计传统真实节点负 |
| T8 | swapped assignment、伪簇分配、cluster consistency/KL | HALO、CurGL、RGC、MASS、MLG-CPC、MSCH | assignment目标不自动等于node-to-prototype InfoNCE |
| T9 | corruption-based MI、原始/腐化判别 | DGI、Contrast-Reg、MVGRL、SPAN、HDMI、HCHSM、Str-GCL | 打乱属性得到的负patch与其他真实节点负样本不同 |
| T10 | 邻接重构、边预测、属性恢复、矩约束、方差/协方差、低秩等 | FB-GCL、DGSI、MVMI-FT、RCLG、PARETOGNN、HAGCL、POT、GCL-LRR | 记录其约束对象和梯度，不因它与对比loss相加就认定是有价值的任务协作 |
| T11 | 独立任务训练、任务迁移估计、后融合 | GraphTCM | 不是共享encoder多任务联合反传 |

## 3. F本地84份方法/项目资产逐项映射

说明：同一资产可在“任务”栏出现多个目标；“控制”栏单列候选、节点参与、时间和梯度组织。此表不将摘要级/邻近方法提升为完整证据。

| 资产 | 实际任务记录 | 控制及参数/表示组织 | 证据与项目边界 |
|---|---|---|---|
| ASPECT | T1：最终融合表示上的节点身份InfoNCE；通道损失成本用于构造门控目标，不是两路各自独立NCE | C2/C5/C6：逐节点低/高频门控；通道成本目标stop-gradient，标准身份目标训练融合表示；最终读出原图融合表示 | v2论文核心已核，源码未取得；论文层面有真实节点负和冻结线性评价，代码候选/梯度仍待核 |
| AdaGCL+ | T10：监督节点分类CE | C4：根据训练loss调整edge-drop rate；改变视图构造，不是无监督任务调度 | 作者代码使用真实标签构造mask并优化CE，不计无监督合规GCL |
| Architecture Matters | T1：GRACE节点身份对比目标及其组成项消融 | C5/C6：分析编码器/投影及正负目标组成；不是新增多任务框架 | 原文、GRACE代码和配置已核；主要作为基础任务组织对照 |
| AutoSSL | T6：DGI node-global MI；T8：Metis伪标签/属性聚类任务；T2/T3：PAIRSIM、PAIRDIS节点对关系分类 | C5：五个任务共享GCN、各有任务头；ES或元梯度依据伪同配性代理调整全局任务权重，不是逐节点路由 | 正式论文及五任务代码已核；一般图SSL邻近，任务池不等于纯节点身份GCL，代理不保证线性分类提升 |
| C2F | T1/T3：coarse排序目标与fine关系分布目标，作用于共享节点候选矩阵；细目标学习同一真实节点对不同负对象的相对关系 | C5：同一S矩阵共享归一化，粗细目标联合构成一个训练目标；不是两个互不相关的InfoNCE | 作者稿核心已核、代码未取得；Eq12方向和实际梯度待核，真实节点负保留但目标不是普通身份InfoNCE |
| CDLG | T1：同节点同通道跨视图对应；T7：固定节点、打乱通道的负比较 | C5/C6：共享DisenGCN，节点轴与通道轴两类负任务联合；最终拼接通道表示 | 预印本及主代码已核；真实节点负存在，但通道置换可能保留自身索引，不能称严格无自身负 |
| CGWD | T4：节点到伪簇中心比较；群体中心之间另有cluster-level对比 | C1/C5：群体中心替代node-level真实负，两个对象层次共享encoder | 正式方法片段和代码已核；无传统真实节点负，K按真实类别数预设，聚类评价 |
| COIN | T1：原图/增强图同节点身份对比；T10：谱值/特征系数约束及充分性相关目标 | C4/C5/C6：增强器与编码器分阶段更新，另有辅助encoder；最终读出与原文/代码路径不一致 | 正式全文核心与部分代码已核，但代码缺依赖、detach和更新路径存在重大差异；不能认证项目适配 |
| C-AFGCL | T2：局部邻居正关系；T6：全局传播补充；T10：属性重建/恢复 | C5：多目标共享部分表示，具体梯度和读出尚未完整核 | 出版页摘要/框架片段，属于部分证据；负池和冻结读出待核 |
| CaliGCL | T1：节点身份对比；T3：关系估计/校准目标 | C4/C5：对比模型与关系判断器交替更新，关系可随训练重估 | 正式论文核心与作者节点结果已核；源码/关键公式更新细节待核 |
| Contrast-Reg | T1：基础GCL身份对比；T9：原始表示与腐化表示相对于共享判别方向的二元判别 | C5：辅助项与原NCE共同更新共享GNN；真实节点负仍由基础GCL保留 | 正式原文和作者消融已核；腐化负不是节点实例负，官方实现及具体集成待核 |
| ControlG | T10：链接存在、属性恢复及其他图自监督预测/重建任务 | C4/C5：SENSE评估任务梯度/频率，PLAN分配目标执行份额，CONTROL按block顺序执行任务 | ICML2026作者稿和消融已核；一般图SSL邻近，任务池含预测/重建且没有标准节点身份负 |
| CurGL | T1：实例身份判别；T4/T8：节点—簇中心判别及聚类分配 | C3/C4：按节点当前熵逐节点路由，聚类任务配额随训练增加；两类任务共享GCN | 正式论文核心和消融已核、无官方代码；聚类任务不再用传统节点负，K来源/冻结线性读出不清 |
| DCLN | T6：DGI node-global；T1：node-level DCCM；T7：feature-dimension DCCM | C1/C3：node-level负样本按当前表示rank选择；多种任务共享训练 | 正式摘要和作者代码已核，完整正文待补；三种目标的负来源不同 |
| DCMSL | T1：节点身份对比，异社区关系改变节点负logit；T4：节点—社区中心对比 | C2/C5：同一共享Z承载节点与群体目标；实际delta配置小于1，异组负相对质量被减弱 | 正式预览与核心代码已核，全文/消融待补；与E分支存在重复主文档，需总协调归并 |
| DGI | T6/T9：节点patch与全图summary互信息判别，负patch由特征行打乱生成 | C5/C6：单一node-global目标；最终节点表示来自encoder | 正式原文与作者代码已核；无传统其他真实节点负 |
| DGSI | T6：node-global MI；T2：node-neighborhood MI；另有structural MI | T5/C5：不同MI估计与结构目标共同训练 | 正式原文已核、代码未取得；含edge prediction/reconstruction，负对象含corruption/非边，不是标准节点负 |
| DIMP | T6/T9：DGI式node-global互信息判别，负patch由属性打乱构造 | C5：改变消息传递通道，但没有新增community-level任务 | 正式原文与公开实现部分核；仍是node-global目标 |
| DNGCL | T9：原始节点与增强观察的节点级判别；T3：不同节点观察变化比例关系；T6：节点—图互信息目标 | C5：共享GCN，多种目标共同训练；差异项约束观察变化比例 | 仅可检索正文片段、公式和消融，全文/代码缺失；node-global腐化负不是传统真实节点负 |
| DiGCL | T1：同一节点身份InfoNCE在不同Laplacian扰动强度下重复执行 | C4/C5：全局epoch级pacing改变视图条件，同一encoder顺序更新 | 论文与代码已核；论文和默认代码负池不同，有向图邻近，非普通无向同配图直接基线 |
| E²GCL | T1：在代表节点子集上执行局部视图节点对比 | C3/C5/C6：先选真实代表节点作为直接训练anchor，未选节点仍可通过传播/覆盖关系影响训练；最终全图原图读出 | 正式全文及作者消融已核、无代码；代表节点覆盖思想有价值，但不等于逐节点任务类型切换 |
| FB-GCL | T2：原图邻接关系目标、属性KNN邻接关系目标、融合表示邻接关系目标；T7：融合表示与属性中心比较 | C5/C6：两个独立GCN分支及逐节点attention融合；分支和融合目标均有梯度，最终读出融合表示 | 接受稿公式和核心代码已核；负对象是非邻居真实节点但关系目标具有重建式性质，不等同传统身份InfoNCE |
| GCL-GATH | T2：拓扑/属性联合筛选邻居正样本 | C1/C3/C4：节点级正邻居选择；边权改变增强图构造，不等于任务调度 | 出版页摘要、图和算法预览；源码、负池、K及冻结读出待核 |
| GCL-LRR | T1：节点身份对比；T4：节点—原型对比；T10：低秩尾部谱能量约束 | C5/C6：多个目标共享GCN；最终读出可为原图H或后续谱变换 | 旧稿核心和代码已核但版本/正式全文不一致；噪声标签分类邻近，类数/监督和读出不满足本项目直接适配 |
| GMI/GMI++ | T6：节点—support graph细粒度互信息；T10：结构重构；GMI++以PPMI加入全局共现权重 | C1/C5：局部support graph和特征边缘负采样 | 正式原文和GMI-mean代码已核；负来自特征边缘分布而非真实节点embedding |
| GRASS | T7：node-attribute inclusion/non-inclusion自对比 | C5/C6：拓扑/PPMI投影固定，decoder训练与最终节点读出不对称 | 正式全文、理论、代码已核；没有传统node-node负，代码与论文存在差异 |
| GTCA | T1/T2：两个编码器根据结构/属性关系形成同节点及邻居比较对象，共同训练关系判断 | C1/C5/C6：两个encoder共同估计关系，按关系权重组织目标，最终加权冻结读出 | 正式全文和主代码已核；分块索引/空集合实现差异需保留，不能仅按双编码器称多任务 |
| G-Zoom | T1：micro node-node；T2：meso node-neighborhood；T5：macro node-subgraph | C5：三任务联合训练，但负来源不同；仅micro明确保留真实节点负，meso/macro使用corruption | 正式全文和消融已核，未找到作者官方代码；冻结线性评价可见 |
| GradGCL | T1：基础节点/图对比目标；T7：当前对比目标的梯度向量作为第二类比较对象 | C5：联合优化表示和梯度相关目标，若梯度向量参与反传需保留可微路径 | 正式全文及作者表已核，代码未取得；梯度定义/高阶路径及节点负实现待核，不把梯度向量称训练历史 |
| GraphECL | T2：跨模型邻域正关系；节点anchor分别与两类真实负对象竞争 | C5/C6：GNN与MLP表征共同参与任务，最终由单MLP读出 | 原文/主要代码已有核查；跨模型邻域任务是独立学习要求，不等于两个普通视图身份loss |
| GraphLoG | T11/T6：graph-instance、同图subgraph-instance、层次global-semantic prototype任务 | C5：不同对象层次及prototype目标联合组织；最终为图级读出 | 正式原文和作者代码静态核；多图graph-level，不是单图节点级冻结分类 |
| GraphTCM | T1/T6/T10：多种图SSL任务分别预训练，任务池含对比、重建和预测 | C5/C6/T11：任务独立训练，冻结表示上线性探头估计迁移关系，再学习后融合；不共享encoder联合反传 | 正式作者稿和代码静态核；邻近图SSL，包含预测/重建，不是直接节点级GCL |
| HAGCL | T1：基础节点身份InfoNCE；T10：std/sim/cov矩约束及掩码辅助目标 | C5：掩码、encoder和projector分开更新；最终原图encoder读出 | 摘要/预览及固定主代码已核，正式全文/作者主表缺失；公开代码默认路径未执行论文描述的高阶边添加 |
| HALO | T1：同节点跨视图正、其他真实节点负，assignment差异改变pair logits；T8：swapped assignment consistency | C2/C5：pair权重与独立assignment目标同时更新共享encoder/cluster head | 作者代码静态核、出版社全文证据有限；K按数据集类别数，聚类评价 |
| HDMI | T6：node-global MI；T7：node-feature MI；T6：node-summary-feature联合MI | C5：多目标共享表示；负样本由corruption构造 | 正式原文和主要代码已核；multiplex扩展及读出与项目任务不同 |
| H/Z | T1：Z投影空间节点身份对比及真实负；H：关系驱动的表示目标/历史positive-only任务 | C5/C6：同一GCN不同表示位置承担不同目标，H/Z梯度作用不等价；最终读出按Suitable历史配方为H | 项目内部实验资产，不是外部论文；不同配方、权重和readout不可泛化，须引用历史固定配置 |
| HeGCL | T2：outline-node与meta-path-node跨视图匹配，其他真实节点错配为负 | C5/C6：异构图多meta-path表示共享训练；graph-level pooling主要是下游读出，不是独立graph contrast | 摘要和作者代码已核，完整正文待补；异构图邻近 |
| HyperGCL | T1：三项跨视图节点对比目标；另有监督分类目标 | C5：多个视图/目标共享encoder | 正式方法有标签CE，不能算严格无监督节点级GCL |
| IDEAL | T10：共同保留边/非边关系的跨视图BCE判别 | C1/C5/C6：同一共享encoder，两视图关系共同决定正/负边目标；不调用额外GRACE目标 | 摘要及公开转导主路径已核；edge reconstruction型邻近方法，不是传统node identity InfoNCE |
| IFM | T1：原InfoNCE与最坏方向扰动后的同一正负logit目标 | C5：同一批anchor/key与编码器，联合优化原/扰动目标；不是新增对象或独立任务 | 原文和MoCo核心代码已核；跨域成熟思想，负样本身份不变 |
| InfoGraph | T6：局部node/patch表示与所属graph summary的互信息判别 | C5/C6：多图graph-level，负对象为其他图summary | 正式原文和作者代码已核；不是单图节点真实负样本 |
| LCN | T1：同节点浅层/深层表示身份对比，其他真实节点作为负；代码另有输入属性到浅层辅助项 | C5/C6：共享encoder不同层参与训练，最终冻结节点H读出 | 正式全文和固定主代码已补核；直接节点级相关，论文与代码辅助项/划分有差异 |
| Local-GCL | T2/T3：局部邻居集合为正，所有真实节点参与全局竞争，使用核近似全局质量 | C1/C5/C6：单encoder、全节点汇总；不是普通同ID跨视图InfoNCE | arXiv全文核心已核、作者代码未取得；冻结LogReg有作者证据，核近似细节待实现核实 |
| M3P-GCL | T1：priority/supporting节点表示执行身份对比，其他真实节点作为负 | C3/C5：节点view-role由edge homophily选择 | 正式全文和代码已核，但view-role选择读取真实标签派生homophily，不符合无标签预训练 |
| MASS | T4：多语义head的node-prototype目标；T8：跨视图语义分配一致性；T10：方差/边平滑约束 | C5/C6：多个codebook/head共享encoder，但语义head数直接取真实类别数；最终MLP读出 | 正式全文和代码已核；多标签邻近，使用真实类别数且非线性读出，不直接适配 |
| MDGCL-Multiple Diffusion | T1：多个扩散观察下同一节点跨视图身份比较 | C5/C6：多扩散视图是任务条件/观察来源，不自动构成独立语义任务 | 正式原文及已有代码记录部分已核；具体负池/读出按单篇文档证据保留 |
| MERIT | T1：cross-network在线—target身份对比；T1：cross-view同节点对比，另分同视图/跨视图真实负 | C5/C6：共享online encoder、EMA target及predictor；原图/扩散图pre-projector表示进入最终读出 | 正式原文和主要代码已核；公开评价存在test-guided早停，代码Eq10与论文不同 |
| MHGCL-HA | T1：不同传播范围head之间的同节点身份对比 | C5/C6：多个head共享同一身份任务；多头不等于多种语义任务；最终拼接读出 | 正式预览与核心训练/读出代码已核；全文、作者消融待核 |
| MHGC | T1：node-node；T5：node-subgraph；T5：subgraph-subgraph；另有cluster assignment目标 | C2/C5：多对象任务共享模型，BMM/伪簇关系调节pair贡献 | 作者代码路径静态核；发表版与代码对应关系未确认，K使用真实类别数且最终聚类读出 |
| MHVGCL | T1：同节点不同hop views构成正、其他节点作为负 | C5/C6：多跳表示是不同观察来源，现有证据未显示独立群体/全局任务 | 仅摘要/正文片段和后续论文引用；负池、共享参数、标签及冻结读出待核 |
| ML²-GCL | T2：单视图中以LLE为邻居正样本权重，其他真实节点为负 | C1/C2：逐节点正集合和权重变化，但仍是同一节点对比目标 | 正式全文、公式和代码静态核；冻结LR，代码有负对角/零权重候选等边界 |
| MLG-CPC | T7：feature-level MSE/orthogonality；T4：prototype-level ProDisc；T8：cluster assignment/statistics consistency | C5/C6：多表示空间各有目标；输出为cluster assignment而非冻结节点embedding | 正式全文与算法已核；K按真实类别数设置，聚类邻近方法 |
| MSCH | T6：graph-to-node；T1：node-to-node；T8：self-supervised clustering | C1/C2/C4：伪簇指导样本/难度权重，先graph-to-node再加入node-to-node和聚类 | 仅摘要/Highlights/框架片段；精确负池、K、阶段触发和冻结读出待核 |
| MS-CIA | T5：subgraph-level；T6：graph-level；T1：node-level任务 | C5：三粒度任务可能联合，但具体anchor/负池/梯度尚未核 | 作者摘要/题录及二级survey线索，原文公式/代码/冻结读出待核 |
| MUL | T1：拓扑图和特征图中的节点对比；另有跨图来源比较；T10：特征选择/掩码及重构型属性目标 | C5/C6：不同图来源由不同GCN表示，最终读出和冻结路径待核 | 正式论文框架、跨图目标及消融已核；公式、图内目标、readout/代码不完整 |
| MUX-GCL | T1：每层effective patch跨视图身份比较，其他节点为负；中间层也作为训练目标 | C2/C5/C6：patch affinity对负logit软加权；中间层只训练、不进入最终readout，最终层冻结 | 正式全文和作者代码静态核；缺失依赖/配置、默认权重和test-selection边界 |
| MVGRL | T6：两个扩散视图下对称local-global MI | C5/C6：两个方向共享局部/全局编码器目标，负来自corruption；最终两视图节点表示相加 | 正式原文和作者node代码已核；没有传统node-node负 |
| MVMI-FT | T6：local-global MI与common local-global MI；T10：邻接重构和disagreement约束 | C5：多视图任务共享训练，MI负来自corruption、结构项用非边节点对 | 完整预印本和作者代码已核；公开代码有test-selection问题，不是传统节点负GCL |
| NHGMI | T1：inter-view与intra-view节点对比；不同meta-path/schema视图参与 | C1/C3/C5/C6：每个节点按相似度选择top正与sim≤0真实节点负；schema分支训练但不进入最终readout | 正式摘要/片段及作者模型、mask、训练代码已核；相似度依赖缺失、test-selection泄漏 |
| PARETOGNN | T6：MI-NSG；T2/T3：PairSim/PairDis；T10：feature reconstruction与topology reconstruction | C5：共享encoder、任务头独立，MGDA按共享encoder梯度求Pareto权重 | 正式原文及作者主要代码已核；一般图SSL邻近，任务池多数非节点身份GCL，只有MI-NSG有真实节点负 |
| POT | T1：基础节点身份InfoNCE；T10：节点级最坏情形margin/compactness辅助目标 | C5/C6：POT直接作用未投影GCN表示，NCE作用投影表示；两项联合更新共享encoder | 正式原文及GRACE代码已核；理论下界/实现存在问题，不能称严格鲁棒保证 |
| RCLG | T1：node InfoNCE并保留真实节点负；T10：邻接BCE；local/global prototype attention只作表示上下文 | C5/C6：多尺度local attention与global prototype attention共同形成节点表示 | 正式全文和代码已核；代码K取真实类别数并含邻接BCE，prototype不是独立prototype contrastive loss |
| RELGCL | T3：按结构距离壳层比较近/远节点集合，Pair与List是替代目标 | C1/C5/C6：同一anchor面对集合级分母；不是逐节点标准InfoNCE | 正式论文公式/消融已核，作者代码未取得；负对象是真实节点但任务不同于身份对比 |
| RGC | T1：node InfoNCE真实节点负；T8：cluster KL | C4/C5：RL基于state/reward选择K，cluster KL更新encoder；最终聚类读出 | 正式论文与代码静态核；代码NMI选择best K，非冻结线性评价 |
| RGRL | T3：global relation distribution与local relation distribution两项匹配目标 | C5/C6：online/target参照分布共同更新在线GCN，最终pre-projector节点表示 | 正式原文与同配图主代码已核；实际KL方向与论文式不同，源目标替代传统身份负 |
| SAGCL | T1：节点在FT/FP/LLM阶段的跨来源匹配；节点级shuffle负样本 | C3/C5/C6：NodeMoE逐节点专家融合，阶段表示与负样本组织共同影响GNN输出 | 正式论文与不完整代码已核；TAG/LLM领域邻近，代码缺文件、forward内新建Linear等问题 |
| SCGAT | T1：ICP/ICD同节点InfoNCE；T4：node-to-community center CE；T10：hub正则 | C5：节点与群体目标可能共享训练 | 出版社摘要/框架片段，负池、K、代码、冻结线性读出待核 |
| SMHCL | T1：多跳视图同节点身份对比；T10：真实标签分类CE | C5/C6：多跳观察和特征方向削弱；分类监督与自监督目标共同训练 | 正式全文已核，方法目标明确含标签CE，不能算纯无监督预训练 |
| SPAN | T6：谱增强视图上的对称node-global MI | C5/C6：同一类node-global任务在两个谱视图执行，负由feature corruption构造 | 正式原文与作者代码已核；主要贡献是视图增强，没有传统节点负 |
| SSD | T1：原图邻居正关系及identity-only观察正关系；两观察共享真实节点竞争；另有online MSE | C5/C6：online/EMA target共享encoder；teacher冻结、EMA更新；最终按图选择online readout | 正式摘要和公开主路径已核，正式全文/作者表未取得；代码与摘要任务名不完全可对照，保留差异 |
| STAR | T1：节点身份InfoNCE；T5：由相似成员组成的set-level对比 | C5/C6：同一encoder、独立节点/集合投影；最终H与集合表示拼接 | 正式原文和主要代码已核；few-shot query依赖support/query特征，不是标准冻结全类线性探针 |
| SUGAR | T6/T5：图级subgraph-global互信息；T10：监督图分类与RL pooling | C4/C5：RL reward使用分类准确率，训练依赖标签 | 正式原文和作者代码已核；监督graph classification邻近，不是无监督节点GCL |
| SimGRL | T3：anchor—邻居正—随机真实节点负的triplet hinge | C1/C5：单图一次编码、每anchor采样一个正和负；不是同ID跨视图InfoNCE | 正式全文核心已核、源码未得；真实负样本存在，采样排重和严格评价待核 |
| Sp2GCL | T1：空间与谱来源的同节点身份对比 | C5/C6：两个来源表示共同执行同一类身份目标，最终按作者节点代码平均读出 | 正式原文及既有节点代码已核；多来源不自动等于多任务 |
| Str-GCL | T1：基础节点身份InfoNCE；T9：辅助规则表示自对比；T10：主/辅表示均值和协方差匹配 | C5/C6：共享encoder、辅助MLP/规则权重分支共同训练；辅助分支不进入最终节点readout | 作者全文及固定GRACE插件代码已核；归一化后正标量权重相消等实现边界已记录 |
| SubG-Con | T5：中心节点与context-subgraph summary之间margin ranking | C1/C5：负对象为错配node-subgraph pair，不是node-node InfoNCE | 正式原文和作者代码已核；保留为跨对象任务，不计传统节点负样本 |
| Temperature Schedules | T1：同一节点身份InfoNCE | C4：全局温度余弦振荡改变同一目标的竞争尺度，不增加任务类型 | 原文与SimCLR主代码已核；跨域图像SSL，MoCo/评价实现待核 |
| Topology-Preserving Hypergraph GCL | T1：同一节点跨结构感知视图身份对比；T10：结构敏感梯度修正 | C5/C6：图/超图来源影响观察与正向梯度，但不是两个独立graph/hypergraph任务 | 摘要、附录A及部分附录可读，主文/代码受限；负样本公式有下标疑点 |
| UGCL (ICDM2022) | T3：节点与n-hop聚合表示的相对比较，其他真实节点进入竞争 | C5/C6：主GCN与辅助传播encoder共同训练，最终读出主H与传播表示的平均 | 作者稿及核心代码已核；不是普通双视图身份InfoNCE，训练/最终传播操作不完全一致 |
| UGCL (IJCAI2025) | T1：同节点跨视图身份对比 | C1/C2/C4：同一pair uncertainty同时控制边保留与真实节点负权重 | 正式全文已核，作者代码未找到；K-means簇数来源待核，冻结读出未认证 |
| UGT-GCL | 多尺度Transformer表示及nearest-neighbor正样本关系；实际独立任务数未确认 | C1/C3：摘要描述邻居选择与多尺度表示，不能据摘要推断分母/梯度 | 仅摘要级，全文/代码/负池/标签与readout待核 |
| USAF-GCL | global/local语义视图与pseudo-homology目标；精确任务对象未确认 | C1/C5：pseudo-homology可能影响视图或比较关系，实际路径待核 | 摘要级，真实标签含义、负池和读出待核 |
| WCL | T1：主加权对比目标；T3：辅助模型间距离/难度比较 | C5：两个编码器并行承担不同职责，辅助难度信息调节主任务 | 图像SSL跨域参照；原文结果已核，源码/梯度边界待核；tau_plus依赖同类先验 |
| h-GCL | T1：node-level；T5：node/local；T6：node/global目标（仅摘要/算法预览支持） | C5/C6：online/target表示承担不同参照职责 | 2026摘要/算法预览；核心负池、独立目标与冻结readout待核 |

## 4. B/E跨分支资产复用（不重复建档）

以下是本轮实际调用的代表性共享主文档。它们补足F本地84份资产没有覆盖或覆盖较弱的节点/群体、负样本与多层次任务，不计入F本地84份文件。

| 来源 | 资产 | 对F任务地图的补充 | 关键边界 |
|---|---|---|---|
| E | gCooL | T1节点身份InfoNCE + T4 node-to-community + T8 DeCA群体形成 | 节点真实负与群体中心负并存；群体任务按训练进程衰减；原配置K接近真实类别数、作者评价有test-selection边界 |
| E | S3-CL | T1结构身份对比 + T4 node-to-prototype语义对比 | DPMM未知K；真实节点负按不同伪原型过滤；论文有linear evaluation，但公开main代码不忠实实现论文完整路径 |
| E | HomoGCL | T1身份对比中加入在线邻居正关系；关系分数由当前聚类分配产生 | 可微saliency可反向影响同一encoder；论文与代码的sigma公式不同；负池不等于所有其他节点 |
| E | CSGCL | T1身份对比；社区强度作为logit偏置控制候选贡献 | 固定Leiden社区，不形成独立community contrast；公共anchor项在分子分母抵消，实际按候选节点强度加权 |
| E | DPCAC | T1节点身份任务与T4群体/社区目标的联合组织 | 具体分区、负池及真实类别数边界以E主文档为准；不把社区构造与任务协作混为一谈 |
| E | DCMSL | T1身份负logit调整 + T4社区中心任务 | F与E存在重复主文档；实际delta<1的作用方向已补正 |
| E | IGCL-CS | T4成员—群体与community-community竞争 | 以群体centroid替代传统节点负；METIS分区比例不依赖真实类数；作者代码EMA方向与论文相反 |
| E | LS-GCL | T5子图节点/摘要与T6全图节点之间三组triplet关系 | 各组使用其他真实节点的对应表示；作者下游少量标签微调，公式优化方向待代码验证 |
| E | MLGCL | T1节点身份对比 + T6 graph-level全局向量比较 | 节点负与图级负对象不同；feature-kNN图不等于显式群体任务 |
| E | MSSGCL | graph-global/global、global-local、local-local三类图级目标 | 同图两个local views不必然为正；多图graph-level，不是单图节点负 |
| E | MTGCL | T1全局节点身份任务 + T2局部结构节点比较 | 两种任务都保留真实节点负，但对象/关系不同 |
| E | NCLA | T1身份对比 + T2多头邻居正样本 | 邻居候选及负池按节点/视图变化；K/标签与冻结读出边界按E文档 |
| E | FOSSIL | T5子图层次关系 + T1节点真实负对比 | 群体/子图成员与个体目标分开，注意双步训练和门控读出 |
| E | MCGRL | T1节点对比 + 跨拓扑群体对应/局部表示目标 | K-means使用真实类别数；群体匹配与LS-GCL中心子图任务不同 |
| E | Community-CL | T4社区成员分配向量之间的contrastive clustering | 社区检测任务，真实类数用于社区头；没有普通节点身份负样本 |
| E | InfoMotif | T9 motif-specific MI/DGI与motif成员/中心摘要 | 会议版公开代码与期刊描述不完全相同；整体含监督分类，不是严格无监督节点GCL |
| B | ProGCL | T1身份InfoNCE中的负可靠性权重与额外混合困难负 | 原有真实负保留；可靠性是无标签代理，不是真实类别概率 |
| B | PNS | T1身份InfoNCE；关系过滤后DPP选择负集合 | DPP用于负集合选择，损失没有显式负—负直接比较；DPP核公式/实现有疑点 |
| B | Node Similarity | T1身份对比中分别调整正向关系与负向关系 | 两权不是互补概率；固定权重改变同一任务的吸引/排斥，不是新增独立任务 |
| B | NegAmplify | T1身份InfoNCE；不同难度池共同进入同一个分母 | E/M/H是负候选难度分组，不是三个独立任务；数量变化与loss规模混杂 |
| B | E2Neg | T1身份对比只对代表节点anchor直接训练 | 代表节点提供训练覆盖，不等于只与虚拟簇中心对比；最终原图全节点读出 |
| B | CGDS | 同一基础对比任务的正/负/fuzzy候选边界随训练扩大 | 逐节点候选集延迟参与与逐节点任务路由不同；完整公式/代码仍待核 |
| B | HCHSM | T6 node-graph、T5 node-subgraph、T1 node-node层次MI任务 | 三种任务用腐化对象判别，非传统真实节点InfoNCE负；逐级选择改变辅助任务参与范围 |
| B | SGCL | 结构关系平滑后形成同一节点对的正/负关系目标 | 真实节点对保留，但损失是关系掩码平方误差，不是标准全库InfoNCE |
| B | NeRS | 一阶/二阶关系signed target + 跨视图身份NCE | 保留真实节点负；signed target改变目标分布，非简单负权 |
| B | SUGRL | 两个triplet目标（结构正、邻居均值正）共享真实节点负集合 | 共享负池不等于多个负集合互补；目标尺度/归一化影响共同更新 |
| B | ImGCL | 原基础GCL任务只对被选节点子集直接训练 | 逐节点anchor参与与负样本key筛选不同；原方法预训练簇数使用真实类别数，不直接合规 |

## 5. R2映射后最重要的横向判断

### 5.1 “多视图/多表示”经常仍是同一个任务

Sp2GCL、LCN、MHGCL-HA、MDGCL、DiGCL、MHVGCL等的关键变化是节点表示来自不同观察、层或传播条件，但主要比较要求仍是同一节点身份。不能因多了分支、head、view或loss实例就称为多任务协作。

### 5.2 “多个loss”也不自动意味着多个独立任务

- HALO的assignment consistency是分配目标，不是node-to-prototype InfoNCE。
- RCLG的prototype attention是表示上下文，不是独立原型对比任务。
- HAGCL的方差/协方差项是表示正则，不是新增节点比较对象。
- DiGCL的不同扰动强度是同一身份目标的不同条件。
- MUX-GCL的不同层patch承担多层比较，但需区分各层是否构成独立语义要求；不能只凭层数判断。
- Contrast-Reg、Str-GCL等包含辅助判别/矩匹配目标，必须分别检查对象、梯度和最终读出。

### 5.3 关系信息至少有四种不同作用位置

1. **改变候选集合**：S3-CL按伪原型过滤真实节点负；NHGMI逐节点选正负集合；PNS先过滤再选负集合。
2. **改变pair贡献**：HALO的assignment-aware logit weighting；MUX-GCL按patch affinity软加权负logit；CSGCL的社区强度偏置。
3. **形成独立比较目标**：S3-CL node-to-prototype、gCooL node-to-community、CGWD node/cluster双层比较。
4. **改变节点执行的任务**：CurGL按节点熵路由身份/聚类任务。

这些机制对负样本、节点表示和梯度的作用并不相同。

### 5.4 节点参与必须拆成至少四种情况

- **候选变化**：节点仍执行同一任务，但每个anchor的正负候选不同（NHGMI、ML²-GCL、GCL-GATH）。
- **负key选择**：所有节点仍可能作为anchor，只有部分节点进入某anchor的负集合（ProGCL、PNS、NegAmplify等）。
- **anchor子集选择**：只有代表节点直接接受对比损失，其余节点仍可能通过消息传播/覆盖关系参与（E²GCL、E2Neg、ImGCL）。
- **任务路由**：不同节点在同一训练阶段执行不同目标（CurGL）。

不能把这些统一称为“逐节点学习”或“动态采样”。

### 5.5 任务协调的方式并不只有加权求和

共享encoder上的固定loss加权、按共享梯度动态协调、分时执行、逐节点路由、teacher/target参照、独立训练后任务迁移估计再融合，都是不同的训练组织。AutoSSL、PARETOGNN、ControlG、GraphTCM分别提供不同邻近机制，但它们的任务池与项目约束并不相同。

## 6. 项目适配与证据分布

本轮不以“符合/不符合”给整篇论文一个单一标签，而是按任务记录分别保留：
- 传统真实节点负：真实其他节点embedding、错配node-subgraph、corruption patch、centroid/prototype、其他图summary、非边edge pair、feature dimension不是同一种负对象。
- 预训练监督：真实标签、真实类别数、伪标签、无标签关系代理需分别标注；伪标签不是自动合规，仍需检查其类别数来源。
- 最终读出：冻结线性分类、非线性MLP、聚类、少样本support/query或图级readout不能互换。
- 证据：正式论文、作者代码、作者实验、项目历史结果分别记录；静态代码检查不等于运行复现。

R2全量映射后，C5/C6仍是“有不同机制先例，但符合本项目全部约束的直接实例较少”的状态；这不是没有研究依据，也不是可以宣布整个方向没有空间。

## 7. 资产覆盖清点

F本地方法目录当前包含84份方法/项目主文档（其中H/Z为项目内部资产，其余包括直接GCL、邻近图SSL、跨领域方法和部分证据文档）。本矩阵已为84份本地资产逐项登记任务和控制机制。B/E跨分支资产作为独立共享来源引用，不重复计入F本地84份，也不复制主文档。部分摘要/预览级资产只登记其已确认内容，不将未知损失和readout补猜。

## 8. 下一步

F-S3.1 R2完成后，下一步应转入F-S3.2：在本矩阵基础上比较不同完整学习组织方式如何共同影响节点表示。优先比较：
1. 同一身份目标在不同表示/观察上执行，与多个独立比较任务共同训练的差别；
2. 关系信息改变候选集合、pair贡献、独立目标或节点任务路由时，梯度及最终表示有何不同；
3. 共享encoder联合反传、交替更新、teacher/target参照、独立任务训练后融合的实际差别；
4. 节点/群体/子图/全局任务中，哪些表示只作训练参照，哪些进入最终冻结读出。

此阶段仍不进行方法构思、选题或实验。