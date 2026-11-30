# W005阶段1 R7-5：R7-4来源文档反向核查与剩余资产逐篇筛查

日期：2026-11-29  
分支：phase2/w005-open-gcl  
状态：**R7-5来源文档复核和剩余资产筛查已完成；本报告是历史过程记录，不是严格盲审。后续R7-6已完成独立审查和差异校正，阶段1已于2026-11-30通过验收并正式关闭。**

## 1. 本轮核查范围与独立性说明

本轮以B/E/F单篇研究文档为主要依据，重新检查R7-4新增的5篇直接交叉论文、46篇扩展边界论文和13篇资料受限论文，并逐篇检查此前尚未完成文档级负向机制筛查的39篇资产。核查重点是：论文是否真正改变或扩展了负向比较对象、候选关系、训练任务或负样本作用，而不是只看标题、索引关键词或“contrastive”字样。

本轮遵守阶段0资料隔离要求，没有使用W001–W004历史研究或Suitable实验作为论文机制的正反证据。需要说明：本轮协调者此前已经阅读过R7-4报告，因此这是一项**基于源文档的反向复核**，不是完全盲审。它可以纠正R7-4的覆盖与分类，但不能替代阶段0所要求的、由未读R7-4结论的独立对话进行最终盲审。

## 2. R7-4新增的5篇直接交叉论文：保留，但细化其含义

| ID | 论文 | 复核判断 | 必须保留的边界 |
|---|---|---|---|
| P038 | [IFL-GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/IFL_GCL.md) | 保留为直接交叉。它给部分真实节点增加逐项正向目标，但这些节点仍留在原候选分母中。 | 不能把它简化为“删除假负”；额外正向作用和原分母竞争同时存在。 |
| P103 | [LS-GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/LS_GCL.md) | 保留为直接交叉。节点级真实异节点负比较与局部/全局群体摘要负对象并行。 | 原文目标符号方向和最终读出存在疑点；不能将三项目标描述成已完全复现的标准InfoNCE。 |
| P110 | [MTGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MTGCL.md) | 保留为直接交叉。全局跨视图节点任务和局部树结构任务分别组织真实节点负向比较。 | 树边/多跳定义、公式下标和实现仍有不确定性；作者所称多跳非邻居负不能自动视为真实异类。 |
| P132 | [C2F](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/C2F.md) | 保留为直接交叉。相同真实节点候选既参与粗粒度实例比较，也参与细粒度相对分布学习。 | 细粒度目标不是负样本彼此直接对比；目标分布方向、stop-gradient和memory bank实现未核。 |
| P139 | [CurGL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/CurGL.md) | 保留为直接交叉。训练过程中，部分节点从真实节点实例竞争转为簇中心比较，实际负向对象随任务变化。 | 聚类任务中其他真实节点不再进入该节点的实例负分母；类别数独立性和完整实现未确认。 |

**判断：** 这5篇均有足够理由保留在N专题交叉表，但它们分别对应额外正向目标、群体摘要负对象、局部结构负、关系分布目标和任务切换，不应合并成一种“负样本筛选”。

## 3. R7-4的46篇扩展边界：需要拆成两类，不能全部视为新的负样本机制

R7-4的46篇扩展边界并非同等程度地改变负样本学习。逐篇复核后，应拆为：

### 3.1 34篇确实涉及不同负向对象、目标或比较单位

P017 DNGCL、P028 GraphACL、P060 SUGRL、P074 CDLG、P084 DGCL-graph、P085 DGD、P092 GGD、P094 GSC、P095 GraphAD-CMCL、P097 HCL、P100 IGCL-CS、P101 InfoMotif、P108 MLGCL、P119 SAMCL、P124 SUBG-CON、P126 StructComp、P133 CGWD、P142 DGSI、P159 HDMI、P160 HeGCL、P163 IFM、P181 PARETOGNN、P191 SSD、P201 WCL、P089 FOSSIL、P096 H²CL、P125 Str-GCL、P138 ControlG、P143 DIMP、P146 FB-GCL、P162 IDEAL、P169 MERIT、P174 MLG-CPC、P192 STAR。

这些方法涉及腐化表示、社区/原型、子图摘要、图级对象、超图成员、维度/通道、EMA目标表示、梯度或多任务中的不同负向比较。它们是有价值的边界资产，但不等于34个保留传统节点实例负样本的合规方法；具体对象和证据限制沿用[R7-4补充报告](W005_STAGE1_TOPIC_N_NEGATIVE_LEARNING_R7_4_DOCUMENT_LEVEL_FOLLOWUP_2026-11-29.md)中的单篇链接。

### 3.2 12篇主要保留普通真实节点负样本作为背景，并没有提出新的负样本机制

P006 ArieL、P059 SP-AGCL、P079 CTAug、P115 PASCAL、P128 ASPECT、P144 DiGCL、P166 M3P-GCL、P168 MDGCL、P173 ML²-GCL、P183 RCLG、P185 RGC、P197 Topology-Preserving Hypergraph GCL。

它们仍然值得在各自的视图构造、表示组织或任务专题中研究，但其主要贡献并不是重新组织负样本身份或负向目标。将它们留在扩展边界表，是为了标明完整方法中原有负样本机制的保留情况；**不能把这12篇当作12个新的负样本学习方向或方法。**

## 4. 此前39篇剩余资产的逐篇文档级筛查

### 4.1 新增9篇直接跨专题论文

| ID | 论文 | 实际负向学习联系 | 证据边界 |
|---|---|---|---|
| P022 | [GCL-GT](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GCL_GT.md) | 用原始属性表示分别与全局结构表示、一阶邻居聚合表示形成不同正向比较；非邻接真实节点作为triplet负向比较对象。它不是标准InfoNCE。 | 现有文档确认了负对象和两种正关系，但Eq.(5)–(6)方向、总目标及读出仍不清楚；不能补写成确定的margin损失。 |
| P067 | [AUAR](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/AUAR.md) | 作者称不进行负样本采样，但跨通道节点对齐项的分母仍包含其他真实节点表示；另有基于质心的均匀性/聚类目标。 | 公式提取存在符号疑点，聚类数C及最终读出协议仍待核。重要结论仅是“不采样不等于没有负向竞争”。 |
| P071 | [CAMEL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CAMEL.md) | 多视图下分别使用本视图邻居、另一视图邻居形成正关系，并保留同节点对应；其他真实非邻居节点参与负向竞争。 | IJCAI 2025主文已核；附录、作者代码、最终读出及半监督训练边界未完全核实。 |
| P080 | [Community-CL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/Community_CL.md) | 节点头进行同ID跨视图对比，其他真实节点为负；社区头直接比较节点对社区的归属向量，同一社区列跨视图为正、其他社区列为负。 | 正式全文和算法已核；部分公式索引/温度有疑点，社区头维度使用真实类别数，不能作为未知类别数的直接方案。 |
| P105 | [MCGRL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MCGRL.md) | 跨拓扑节点任务以同节点为正、其他真实节点的目标表示为负；另有跨拓扑群体匹配任务。两类学习同时影响节点表示。 | 正式全文核心已核；聚类数使用真实类别数，批次负池及最终读出仍有边界，不能作严格合规方案。 |
| P107 | [MGDRL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MGDRL.md) | 同时存在子图之间的负向比较，以及节点/子图关系任务中对其他非成员真实节点的负向比较；不能简化为单一节点InfoNCE。 | 证据来自匿名审稿稿及其方法整理，非正式接收版；正负子图索引与公式存在疑点，必须保留版本限制。 |
| P135 | [C-AFGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/C_AFGCL.md) | 局部节点任务以一阶邻居为正、其他真实节点为负；另有全局信息补全与节点自身属性重建分支。 | 当前只有出版摘要、引言和框架片段；全局分支的负池、完整公式、梯度路径和读出未核。 |
| P158 | [HALO](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/HALO_IJAR2026.md) | 聚类分配差异改变节点级对比中不同真实节点对的权重，其他跨视图真实节点仍留在分母；另有交换分配一致性目标。 | 出版社摘要/Highlights与作者代码已静态核；代码版本早于期刊发表，K的设置与聚类评价边界需保留。 |
| P161 | [HyperGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/HyperGCL.md) | NetCL将同ID、原图邻居及至少一个超图视图中共享超边的节点列为正；其余真实节点为负，并采用top-t负样本选择。 | 完整训练还包含真实标签交叉熵，使用类别数；这是监督节点分类方法，不是项目的无监督合规方案。 |

这9篇中，P022、P071、P080、P105、P107、P135、P158和P161各自改变了正负关系、比较对象或负向任务组织；P067则揭示了“没有显式负采样”与“没有负向竞争”之间的区别。P161、P071等方法存在监督训练，P105使用真实类别数，P107是匿名稿，P135资料不完整；进入交叉表不代表符合项目训练约束。

### 4.2 新增19篇扩展边界/邻近方法

| ID | 论文 | 负向机制及边界 | 证据状态 |
|---|---|---|---|
| P003 | [AGE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/AGE.md) | 按当前表示的全局相似度排序选择高端正节点对、低端负节点对，以二元目标训练；不是跨视图身份InfoNCE。 | KDD 2020全文及作者代码路径已核；属于图嵌入方法，不是标准节点级GCL。 |
| P075 | [CGKS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CGKS.md) | 公开摘要提到负采样用于拓扑感知图粗化/嵌入；这不等于已确认跨尺度对比损失使用了传统节点负样本。 | 仅摘要级证据，具体对比对象、负池、读出和代码未取得。 |
| P082 | [DCL-GFD](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/DCL_GFD.md) | 图欺诈检测中的节点—子图对比，负对象与动态邻域/子图错配有关；不是普通节点实例负池。 | AAAI 2025全文已核；属于部分监督欺诈检测任务，不作无监督节点GCL证据。 |
| P086 | [DKGCCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/DKGCCL.md) | 个体核与群体核共同决定节点/社区关系比较；群体成员贡献进入比较质量，但不等于传统其他真实节点InfoNCE负池。 | AAAI 2026论文、附录和作者同配图代码已静态核；社区数量与测试选择边界见单篇文档。 |
| P109 | [MSSGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MSSGCL.md) | 全局—局部、局部—局部子图对比中，负对象是其他图/子图表示；不是单图内部其他真实节点。 | IJCAI 2023正式全文已核；主要是图级表示学习。 |
| P112 | [Mazi](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/Mazi.md) | 层级社区表示学习中使用Skip-gram negative sampling，并以节点—上层社区关系共同训练；不是节点级GCL实例对比。 | ECML-PKDD 2022正式全文已核；不使用属性特征，负采样公式存在索引疑点。 |
| P116 | [QARe](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/QARe.md) | 图像实例对比保留其他图像实例负样本，另增加集合内部相似矩阵约束；属于集合级视觉对比学习。 | ECCV 2022正式全文和SimCLR代码路径已核；跨领域参考，不是GCL证据。 |
| P129 | [AdaGCL+](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/AdaGCL_Plus.md) | 正负样本掩码由真实类别标签构造，并结合分类交叉熵；负样本角色直接依赖监督标签。 | TPAMI 2025正式摘要及作者SAINT/Cluster-GCN代码已核；公开代码属于监督节点分类，不是无监督预训练。 |
| P131 | [AutoSSL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/AutoSSL.md) | 任务搜索池同时包含DGI腐化负对象，以及PAIRSIM中基于属性KNN补集采样的真实节点负对；各任务的负对象单位不同。 | ICLR 2022全文和固定作者代码已核；这是多任务图SSL搜索框架，不是单一节点身份InfoNCE。 |
| P137 | [Contrast-Reg](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/Contrast_Reg.md) | 基础GCL的真实节点负池仍保留，另增加原始/腐化观察相对于参考方向的二元判别；辅助负对象来自corruption，不是其他真实节点。 | TMLR正式全文与作者消融已核；实现未核，腐化输入和参数更新细节仍有边界。 |
| P148 | [GCL-LRR](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GCL_LRR.md) | 旧稿包含节点对比中的其他真实节点负样本，以及原型对比中的其他原型负样本；另有低秩正则。 | 正式UAI 2026版本与arXiv v2差异未核；公开代码主路径是有标签训练，不能认证为无监督实现。 |
| P149 | [GMI](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GMI.md) | 互信息判别的负对象由随机置换节点特征形成；邻接重构另用边/非边节点对。两者都不是传统干净真实节点InfoNCE负池。 | TPAMI 2023全文与GMI-mean代码主路径已核；期刊扩展GMI++完整实现未确认，含结构重构。 |
| P153 | [GradGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GradGCL.md) | 在基础GCL表示对比之外，将当前对比目标产生的梯度向量作为新的比较对象；基础节点负样本继承自对应方法。 | ICDE 2024正式全文已核；节点实验候选池、梯度归一化和高阶梯度路径未由作者代码确认。 |
| P155 | [GraphLoG](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GraphLoG.md) | 图级局部任务使用其他中心子图表示作为负；全局任务使用图与原型链错配负。负对象不是单图节点实例。 | ICML 2021正式全文和作者核心代码已静态核；属于图级表示学习。 |
| P164 | [InfoGraph](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/InfoGraph.md) | 多图batch中的局部节点表示与其他图的全局摘要错配形成负样本；负对象是其他图摘要，不是同图其他节点。 | ICLR 2020正式全文和作者无监督代码已核；属于图级表示学习。 |
| P167 | [MASS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MASS.md) | 多语义任务中，特征—结构对齐项对其他真实节点施加负向约束，另有语义原型和结构任务；不是普通节点InfoNCE。 | IJCAI 2026全文和作者核心代码已核；预训练使用真实类别数控制语义头数，下游为多标签非线性分类。 |
| P179 | [MVMI-FT](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MVMI_FT.md) | 互信息判别的负对象来自特征打乱后的腐化表示；邻接重构的非边负样本服务于边重构任务。 | arXiv 2021预印本和作者代码已核；不等同节点身份InfoNCE，公开代码有test-selection问题。 |
| P193 | [SUGAR](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/SUGAR.md) | 图级互信息任务使用其他图或腐化图作为负对象；强化池化/图分类主任务使用标签反馈。 | WWW 2021正式全文和作者主代码已核；监督图分类，不是无监督节点级GCL。 |
| P196 | [Temperature Schedules](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/Temperature_Schedules.md) | 全局温度日程改变同一InfoNCE分母中不同真实负样本的相对贡献；负样本身份不变，但难度权重随训练阶段变化。 | ICLR 2023正式全文和SimCLR主代码已核；跨领域视觉对比学习，不是GCL论文。 |

这些论文中有些并非GCL方法，有些属于图级、监督或跨领域学习。它们保留在边界层，是为了明确负对象单位与训练任务的差别，不将其作为普通同配属性图节点级GCL的直接方法证据。

### 4.3 新增2篇资料仍不足的论文

| ID | 论文 | 未解决问题 |
|---|---|---|
| P069 | [CAG](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CAG.md) | 当前仅取得正式摘要/引言级资料。社区驱动的全局表示学习已知，但contrastive loss的正负对象、分母和真实节点负池未确认。 |
| P073 | [CCCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CCCL.md) | 已确认节点层与社区层构成跨层级视图对比；正负配对、负对象集合、是否另保留节点实例对比及完整分母未确认。 |

### 4.4 另有8篇只保留普通真实节点负样本，没有新的N专题机制

| ID | 论文 | 复核结果 |
|---|---|---|
| P027 | [GROC](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GROC.md) | 保留同节点跨视图正和同/跨视图其他真实节点负；主要变化是对抗图结构/特征观察，不改变负样本身份规则。 |
| P064 | [AMPGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/AMPGCL.md) | 多个表示来源之间进行节点实例对比，其他真实节点仍为负；没有单独的负样本组织机制。 |
| P065 | [ASP 2023](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/ASP_2023.md) | 属性/结构多任务均使用同节点正与其他真实节点负；主要贡献是表示来源与任务组合。 |
| P066 | [ASP-adaptive](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/ASP_adaptive.md) | 属性/结构自适应组合仍使用普通真实节点负；主要变化在表示组合与传播尺度。 |
| P111 | [MUSE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MUSE.md) | 多个节点视图任务均使用其他真实节点作为负；研究重点是异配图多视图和信息重建，不是负样本机制。 |
| P134 | [COIN](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/COIN.md) | 主节点InfoNCE保留其他真实节点负；另有增强器/信息平衡任务，但未改变负样本身份或形成独立负样本策略。 |
| P176 | [MUL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MUL.md) | 跨图和图内节点目标均包含其他真实节点负；另有多视图与多样性目标，但精确图内分母公式仍有疑点。 |
| P189 | [SMHCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/SMHCL.md) | 多跳视图节点对比保留其他真实节点负；完整训练另含真实标签分类损失，负样本组织本身未改变。 |

这8篇继续留在原所属专题，作为完整GCL方法的背景参照；不因使用了其他真实节点负样本，就自动纳入N专题直接交叉表。

### 4.5 1篇与本专题无关

- **P068 Bayes-MIL：** 面向whole-slide image的multiple-instance learning，研究对象是图像patch/bag，不是图节点；现有文档没有提供可纳入N专题的节点级负向比较机制。不纳入N专题，但仍保留在E分支全量台账。

## 5. 更新后的全量覆盖账

按当前文档级复核，202篇初始台账的N专题筛查状态如下。各类按当前登记互不重复：

| 类别 | 数量 | 说明 |
|---|---:|---|
| N主入口 | 43 | 主要研究负样本学习的论文 |
| 直接跨专题 | 47 | 原38篇，加本轮9篇 |
| 原第二圈边界/邻近 | 19 | R7-2原有边界方法 |
| 扩展边界/邻近 | 65 | 原46篇，加本轮19篇；其中原46篇再分为34篇不同负向对象/目标和12篇普通负样本背景 |
| 资料受限、待核 | 15 | 原13篇，加P069、P073 |
| 普通负样本背景、不计入N专题交叉 | 8 | 保留普通节点负，但没有新的负样本机制 |
| 本专题无关 | 1 | P068 Bayes-MIL |
| 支撑性分析/基准 | 2 | P055 PyGCL negative benchmark、P156 GraphTCM |
| 筛查后不计入负样本方法 | 2 | P130 Architecture Matters机制分析；P150 GRASS的替代学习目标 |

合计202篇。**本轮完成的是202篇现有单篇文档的负向机制范围筛查，不是202篇原始论文全部全文和作者代码均已重新核验。** 15篇仍受资料限制，部分扩展边界方法也仅有摘要/预印本/代码路径证据；证据等级不能因进入表格而升级。

## 6. 对R7-4的修订结论

1. R7-4新增的5篇直接交叉论文均保留，但需按各自实际任务描述，不能统称为负样本筛选。
2. R7-4的46篇扩展边界中，34篇涉及不同负向对象/目标；另12篇只是保留普通节点负样本，不能视为新的负样本机制。
3. 此前39篇未完成文档级筛查的资产中，新增9篇直接交叉、19篇扩展边界、2篇资料受限；另8篇只有普通负样本背景，1篇与N专题无关。
4. R7-4的“39篇尚未完成文档级筛查”现已清零；这不等于15篇资料受限论文的负池已得到解决。
5. 当前N专题覆盖范围不应再按“论文出现negative关键词”扩张。后续只在其他专题综合发现具体机制联系时定向补入，不再追求把每篇普通GCL都列入N专题。

## 7. 独立性、阶段边界与下一步

本报告是基于B/E/F单篇文档的来源复核，能够纠正R7-4的分类和数量，但由于协调者已经阅读R7-4报告，**不构成完全盲审**。若严格执行阶段0的独立审查标准，仍需另一个未阅读R7-4/R7-5结论的对话，从main目标、阶段0约定和B/E/F单篇资产出发独立检查，并比较差异。具体交接要求见[R7-6严格盲审交接说明](W005_STAGE1_TOPIC_N_NEGATIVE_LEARNING_R7_6_BLIND_REVIEW_HANDOFF_2026-11-29.md)。

本轮不提出项目研究问题、方法候选或实验方案；不决定是否永久保留传统节点级负样本约束。阶段1保持开放。
