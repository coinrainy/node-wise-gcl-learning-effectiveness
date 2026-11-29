# W005阶段1 R7-4：负样本专题剩余资产的文档级复核与范围校准

日期：2026-11-29  
分支：phase2/w005-open-gcl  
状态：**R7-4初轮文档级扩展的历史记录。其覆盖分类、扩展边界及39篇剩余资产状态已由R7-5重新审查和校准；当前数量以[R7-5来源文档反向核查](W005_STAGE1_TOPIC_N_NEGATIVE_LEARNING_R7_5_SOURCE_AUDIT_2026-11-29.md)为准。**

## 1. 为什么在R7-3之后继续检查

R7-3确认了原版专题表格内部没有重复，并对B/E/F索引中的42篇命中项完成了索引级登记。但索引命中与单篇文档核查不是同一层证据：有些论文的索引简介没有出现“negative”，其完整方法却实际改变了负向比较；另一些索引命中项虽然确实出现负对象，却只是保留普通节点实例负池或使用corruption/子图对象，不应自动提升为直接研究负样本机制的方法。

因此，本轮不重新扩展关键词搜索，而是回到剩余单篇文档，重点完成两项校准：
1. 将已经能够从单篇文档确认的关键负向机制，提升到合适的专题交叉或边界层级；
2. 将仍然缺少完整损失、负池或作者实现的论文保留为未解决项，不以摘要补齐。

本轮仍遵守阶段0资料隔离；没有使用W001–W004或Suitable历史实验作为论文机制的正反证据。

## 2. 新增的直接跨专题机制

以下5篇论文的主入口不在N，但其完整训练目标直接改变了节点正负关系、负对象或负向任务的组织，建议纳入N专题的直接交叉层。

| ID | 论文 | 实际机制 | 证据边界 |
|---|---|---|---|
| P038 | [IFL-GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/IFL_GCL.md) | 保留同/跨视图其他真实节点候选；warmup后根据当前表示周期识别额外正关系，并把逐项正目标加入原候选分母。被选节点不因此从分母移除，不能把该机制概括为删除假负。 | SIGIR 2025原文与固定代码静态核；代码未运行，缓存方向和分块路径存在差异。 |
| P103 | [LS-GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/LS_GCL.md) | 完整目标包含L_NS、L_NG、L_SG三项成对margin-ranking比较：除其他真实节点g_j外，也以其他节点的局部子图摘要s_j作为负对象；三项共同更新共享GNN，不是同一个InfoNCE分母。原文margin式的最小化/最大化方向有符号疑点，且未确认摘要梯度截断与最终读出。 | 论文公式与评价边界已整理；编码梯度/最终融合和若干目标细节仍有不确定项。 |
| P110 | [MTGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MTGCL.md) | 全局跨视图任务以其他真实节点为负；局部树结构任务另以非邻接真实节点为负。两个任务都使用真实节点负，但正关系来源和负集合不同。 | 2026正式全文核心公式和作者实验已核；未找到可确认作者代码，局部多跳定义和部分公式下标有疑点。 |
| P132 | [C2F](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/C2F.md) | 同一批真实节点候选同时进入粗粒度实例比较和细粒度关系分布学习；细粒度目标学习不同增强表示对同一批负对象的相对分数分布，不是负样本彼此直接对比。 | 作者稿公式与目标方向存在排版/符号歧义；作者完整实现、stop-gradient和memory bank细节未核。 |
| P139 | [CurGL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/CurGL.md) | 按当前聚类分配熵给节点分配实际任务：实例任务保留其他真实节点负样本；聚类任务改为同节点/簇中心比较，其他真实节点不再进入该anchor的实例负分母。训练中任务配额逐步变化。 | 正式论文核心机制与作者消融已核；官方代码未取得，任务权重公式有符号顺序矛盾，k的无标签来源未确认。 |

**这5篇不是同一种负样本方法：**
- IFL-GCL改变额外正关系的参与方式，但原候选仍在分母中；
- LS-GCL在节点级真实负比较之外加入群体摘要负对象；
- MTGCL同时有全局节点负和局部结构负；
- C2F让真实节点负对象参与跨视图关系分布学习；
- CurGL改变节点实际承担的比较任务，部分节点从真实节点实例竞争转向簇中心比较。

这些差异应保留，不能统称为“负样本加权”或“假负样本筛选”。

## 3. 扩展边界/邻近方法：从42篇索引命中及65篇未触发索引规则的论文中补入

以下46篇不作为直接负样本学习核心入口，但其完整方法确实涉及不同负向对象、负样本来源、节点参与方式或相关任务边界。它们从原42篇索引命中项及原65篇未触发关键词的论文中补充得到。

| ID | 论文 | 与负向学习有关的实际机制 | 证据边界 |
|---|---|---|---|
| P006 | [ArieL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/ArieL.md) | 对抗视图仍按节点身份构造正负关系：同一节点对抗表示为正，其他真实节点在普通/对抗视图中继续作为负。主要改变表示来源，不改变负样本身份池。 | 作者节点级代码主路径已静态核；未运行。 |
| P017 | [DNGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/DNGCL.md) | 节点观察差异判别与节点—图摘要互信息并行；后者的负对象来自特征行打乱的腐化表示，不是其他真实节点的干净embedding。 | 正式论文正文片段、算法和部分消融已核；完整全文入口及作者代码未取得。 |
| P028 | [GraphACL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GraphACL_NeurIPS2023.md) | 邻居预测与节点表示均匀性联合；均匀性项以同一online encoder的其他真实节点表示为负向参照，但不是传统同ID跨视图InfoNCE。 | NeurIPS 2023原文和官方同配图代码已核；主要目标含邻居预测，非本项目直接底座。 |
| P059 | [SP-AGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/SP_AGCL.md) | 普通视图、特征kNN相似性保持视图和对抗视图分别形成节点级对比项；各项均以同节点为正、其他真实节点为负。kNN邻居不会自动转为正样本。 | KDD 2023原文及固定作者节点代码已静态核；未运行。 |
| P060 | [SUGRL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/SUGRL.md) | 以共享随机置换得到的真实节点表示作triplet负对象；同一负集合服务于属性/结构正和邻居聚合正两类距离要求。它不是双视图全库InfoNCE，也没有证据表明不同正任务使用互补负池。 | AAAI 2022论文核心和同配小图代码已核；代码的距离形式、归一化及下游标签分割边界与论文描述有差异。 |
| P074 | [CDLG](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CDLG.md) | 除节点身份跨视图比较外，还存在跨通道独立性判别；通道间被区分的对象不是其他真实节点身份负样本。 | arXiv v1和固定作者代码静态核；正式出版社全文未单独取得，论文/代码通道负项有差异。 |
| P079 | [CTAug](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CTAug.md) | 节点路径继承GRACE/GCA式身份对比，其他真实节点仍作为同/跨视图负样本；结构先验主要改变观察与消息传递，没有新增群体负任务。 | 作者固定节点实现已静态核；测试指标参与外层checkpoint选择，不能作为严格评价协议。 |
| P084 | [DGCL-graph](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/DGCL_graph.md) | 图级表示解耦，负对象是其他图实例，不是单图内部其他节点。 | NeurIPS 2021正式全文和作者消融已核；作者代码未确认。 |
| P085 | [DGD](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/DGD.md) | 以部分腐化样本组作为负组进行group discrimination，不能据“negative group”推断为其他真实节点负池。 | 出版社摘要/引言/章节片段已核；完整公式、实验表和作者代码未取得。 |
| P092 | [GGD](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/GGD.md) | 原始/增强图样本组与特征行置换形成的腐化样本组进行BCE判别；不是社区成员之间的比较，也没有真实节点实例负池。 | NeurIPS 2022正式全文和作者代码已静态核；未运行。 |
| P094 | [GSC](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/GSC.md) | 中心节点对应的原始/生成子图进行正向匹配，其他中心的子图表示作为负；损失基于子图成员运输匹配，不是全图真实节点InfoNCE。 | ECCV 2022正式全文及固定作者转导代码已静态核；未运行。 |
| P095 | [GraphAD-CMCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/GraphAD_CMCL.md) | 合成异常被明确用作负对象，并有节点—社区/节点—全图等多粒度比较；是否另保留传统真实节点负池未确认。 | 正式摘要、Highlights、引言及方法章节结构已核；完整损失公式和作者代码未取得，任务为图异常检测。 |
| P097 | [HCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/HCL.md) | 层次池化后以节点—图摘要等目标进行判别，负对象来自属性腐化图，而非其他真实节点实例负样本。 | ISWC 2022正式全文和作者消融已核；未找到可确认作者代码。 |
| P100 | [IGCL-CS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/IGCL_CS.md) | 固定图分区形成社区表示，成员一致性和群体间关系承担主要训练；社区比较替代传统其他真实节点实例负池。 | UAI 2025正式论文和中型同配图代码路径已核；未运行，代码有EMA方向、损失广播和评价边界问题。 |
| P101 | [InfoMotif](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/InfoMotif.md) | motif成员形成结构摘要，并用属性腐化的motif/结构对象进行判别；属于半监督节点分类，使用真实类别数，不是无监督节点实例负样本。 | KAIS 2022全文和相关作者代码已静态核；半监督训练及代码版本边界已记录。 |
| P108 | [MLGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MLGCL.md) | 节点级目标保留同节点跨视图正和其他真实节点负；额外图级目标则以特征打乱后的腐化图表示为负。两种负对象单位并存。 | arXiv v1全文及正式题录/摘要已核；作者代码未确认，节点目标公式有索引疑点。 |
| P115 | [PASCAL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/PASCAL.md) | motif成员聚合为结构上下文，最终训练目标仍是普通节点实例对比，其他真实节点在同/跨视图中作为负；没有独立motif成员对比损失。 | 2022正式全文和作者实验已核；作者代码、严格冻结和选参协议待核。 |
| P119 | [SAMCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/SAMCL.md) | 负向比较对象是batch中错配的子图摘要/子图表示，不是全图其他真实节点；并与子图重建及异常检测目标共同训练。 | TNNLS 2025摘要和链接代码静态核；全文公式和消融未取得，代码有负分数detach等实现边界。 |
| P124 | [SUBG-CON](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/SUBG_CON.md) | 中心节点与其局部子图摘要为正，其他中心对应子图摘要为负；负对象是子图摘要而不是传统节点实例池。 | ICDM 2020正式全文和固定Planetoid作者代码已静态核；未运行。 |
| P126 | [StructComp](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/StructComp.md) | 训练对象从节点转为社区；GRACE版本中同社区另一观察为正、其他社区为负，训练阶段不保留其他真实节点实例负池。 | ICLR 2024正式全文和固定GRACE代码已静态核；未运行。 |
| P133 | [CGWD](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/CGWD_KBS2026.md) | 节点级任务使用其他伪簇中心作为负对象，群体级任务也比较不同簇中心；不保留传统其他真实节点embedding负池。 | 出版社摘要/方法片段及作者代码已静态核；K按真实类别数预设，代码索引有问题。 |
| P142 | [DGSI](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/DGSI.md) | Global/Local RMI使用打乱特征生成的腐化节点表示作负；结构互信息另以非边参与边结构预测/重建。两者都不是传统节点身份负池。 | AAAI 2023正式全文已核；作者训练代码未取得。 |
| P144 | [DiGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/DiGCL.md) | 同节点跨视图为正，其他真实节点为负；负样本池基本沿用普通节点实例对比，主要贡献是有向图结构视图构造。 | NeurIPS 2021正式全文及作者训练/评价代码已静态核；论文与默认代码负池有差异。 |
| P159 | [HDMI](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/HDMI.md) | 三个互信息任务的负对象均由特征行打乱构造；任务间负对象的具体构造方式不同，不是其他真实节点身份负池。 | WWW 2021正式全文及作者模型/训练/评价代码已静态核；未运行。 |
| P160 | [HeGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/HeGCL.md) | outline节点与meta-path节点表示跨视图匹配，其他真实节点的meta-path表示作为负；图级只是下游读出，不是图—图预训练对比。 | 正式题录/摘要和作者ACM/Molecule代码路径已核；完整正式论文正文未取得，异构图邻近方法。 |
| P163 | [IFM](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/IFM.md) | 辅助编码器的相对距离改变主编码器中真实负样本的权重；这是视觉对比学习中的跨编码器负难度调节，不是GCL论文。 | NeurIPS 2021正式全文和MoCo核心实现已静态核；未运行。 |
| P166 | [M3P-GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/M3P_GCL.md) | 节点任务的负对象是priority/supporting视图中的其他真实节点；但视图角色由真实标签计算的edge homophily决定，不能作为无标签预训练方案。 | AAAI 2025正式全文和公开训练/模型代码已静态核；标签派生角色选择边界明确。 |
| P168 | [MDGCL-Multiple-Diffusion](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MDGCL_MULTIPLE_DIFFUSION.md) | 多种扩散图构造不同视图，节点目标仍是同身份跨视图正和其他真实节点负；负池没有独立新机制。 | Neural Processing Letters 2024正式全文和消融已核；作者代码未确认。 |
| P173 | [ML²-GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/ML2_GCL.md) | 以局部线性重构权重组织正关系，其他真实节点仍作为负候选且权重均匀；正关系变化而负池基本不变。 | ICML 2025正式全文和作者代码已静态核；代码有负对角线/零权重补集问题。 |
| P181 | [PARETOGNN](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/PARETOGNN.md) | 五项任务中只有MI-NSG保留真实节点实例负；DGI式MI用corruption，TopoRec用非边，其他任务没有节点负池。 | ICLR 2023正式全文、主要任务/梯度代码和消融已核；未运行。 |
| P183 | [RCLG](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/RCLG_IJCAI2026.md) | 节点InfoNCE保留所有其他真实节点负，同时另有cluster prototype attention/局部—全局融合任务；K使用真实类别数。 | IJCAI 2026正式全文及链接代码已静态核；代码快照早于正式版且含邻接BCE。 |
| P191 | [SSD](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/SSD.md) | 公开代码路径以其他真实节点和teacher/student表示形成非标准负向分母；不能把该代码公式直接等同正式论文目标。 | TKDE 2026正式摘要及公开主代码已核；正式全文和作者消融未取得，版本对应未确认。 |
| P197 | [Topology-Preserving Hypergraph GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/Topology_Preserving_Hypergraph_GCL.md) | 同节点跨图/超图视图为正，其他真实节点在同/跨视图进入负样本项；结构敏感项修正正向梯度而非新增负任务。 | 正式摘要和附录A部分内容可读；主文方法、负池公式下标和作者完整训练实现未取得。 |
| P201 | [WCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/WCL.md) | 辅助编码器的相对难度改变主编码器真实负样本权重；它不是离散筛选，负项仍进入加权对比目标。 | CVPR 2023正式全文核心方法和作者实验已核；未取得可确认作者代码，属于跨领域参考。 |

**这46篇不是46个新的负样本算法。** 其价值在于覆盖不同对象单位和训练组织，例如：
- 真实节点embedding作为负对象；
- 特征打乱、错误匹配或对抗观察产生的corruption负对象；
- 社区中心、原型、子图摘要、超边成员等非节点对象；
- 负向比较只存在于多任务框架中的某一个任务；
- 负样本身份没有变化，但不同视图/编码器改变了负表示的来源；
- 负样本机制本身来自视觉对比学习等跨领域工作。

只有明确区分这些对象，才能避免把“其他真实节点负样本”“腐化patch”“社区中心”和“子图摘要”混成一种负样本机制。

| P089 | [FOSSIL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/FOSSIL.md) | 子图任务以其他中心对应的原始/生成子图作为负对象；节点任务另保留同ID跨视图正和同/跨视图其他真实节点负。两种对象单位并行。 | ICDM 2020正式全文和固定作者代码已静态核；未运行，节点/子图采样实现与论文存在差异。 |
| P096 | [H²CL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/H2CL.md) | 超图成员任务与节点级任务分开；节点级跨视图InfoNCE保留其他真实节点负，成员关系任务有自己的群体对象。 | 作者公开实现核心路径已静态核；未运行，超边成员筛选与增强视图交集边界需保留。 |
| P125 | [Str-GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/Str_GCL.md) | 主节点任务保留GRACE式其他真实节点负；额外规则表示分支也用其他真实节点规则表示作负，并以特征统计匹配连接两路。 | 正式全文核心与作者代码主路径已核；真实标签仅用于论文诊断，未见进入预训练主目标。 |
| P128 | [ASPECT](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/ASPECT.md) | 低/高频表示分别进行节点身份跨视图对比，同节点为正、其他真实节点为负；门控按节点融合两路表示。 | 正式论文核心公式、作者实验已核；作者代码及完整训练/评价协议仍有边界。 |
| P138 | [ControlG](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/ControlG.md) | 多任务池中的节点—局部子图InfoNCE以其他节点的子图摘要为负；其余任务还含重建/预测/腐化负对象，不是传统节点身份负池。 | ICML 2026作者稿完整核心与消融已核；正式最终稿逐项一致性和源码未核，任务池不符合本项目核心偏好。 |
| P143 | [DIMP](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/DIMP.md) | 节点—全局摘要判别中的负对象是节点特征打乱后经同一编码器得到的腐化表示，不是其他真实节点embedding。 | 作者公开代码模型/训练路径已静态核；正式全文与作者最终实现对应关系未完全确认。 |
| P146 | [FB-GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/FB_GCL.md) | 原图/属性图分支以邻居为正、非邻居真实节点为负；融合表示另有属性中心正负比较。不是标准身份InfoNCE。 | 论文核心目标和公开实现路径已核；最终融合与分支目标共同更新，需区分不同负对象单位。 |
| P162 | [IDEAL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/IDEAL.md) | 默认路径以增强图间真实节点邻接关系为正、非共同邻接关系为负，实际是pairwise edge-relation BCE，不是节点实例InfoNCE。 | 正式摘要与公开主代码已核；主目标接近结构关系重构，非本项目直接方法底座。 |
| P169 | [MERIT](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MERIT.md) | Cross-network与cross-view两类任务都以同节点为正、其他真实节点为负；目标网络提供EMA key，负向竞争在不同任务中有不同分母组织。 | IJCAI 2021正式全文及固定作者训练/目标/冻结评价路径已核；论文Eq10与代码目标不完全一致。 |
| P174 | [MLG-CPC](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MLG_CPC.md) | 负对象主要是其他节点的cluster-assignment向量和其他cluster prototypes；没有传统节点embedding负样本池。 | 论文核心框架和作者代码已核；使用真实类别数设置聚类数，且多个目标不等于普通节点GCL。 |
| P185 | [RGC](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/RGC_MM2023.md) | 节点实例对比明确保留同/跨视图其他真实节点负；另加聚类指导和未知簇数策略，群体目标不替代节点负池。 | MM 2023正式全文和作者代码主路径已核；聚类评估与测试NMI选参边界不等同冻结线性分类。 |
| P192 | [STAR](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/STAR.md) | 普通节点实例InfoNCE保留其他真实节点负；另以相似成员子集进行集合级比较，集合任务不等同于社区中心负样本。 | 论文核心框架与作者代码路径已核；原少样本分类评价需与项目冻结读出分开。 |

## 4. 仍受资料限制的13篇论文

以下论文已定位到负向学习线索，但目前无法恢复足够完整的负样本池、分母或训练作用。它们不计入已核实的直接交叉或边界机制表。

| ID | 论文 | 尚未解决的问题 |
|---|---|---|
| P052 | [PMGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/PMGCL.md) | 正样本挖掘方法，现有文档确认使用BMM识别潜在正对，但没有足够证据恢复完整负池、额外正目标与分母的精确关系。 |
| P081 | [CueGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CueGCL.md) | 基础节点对比保留真实节点负样本的证据存在，但v2正文/作者实现未取得，不能确认是否显式过滤同簇负或只增加群体伪监督。 |
| P088 | [FCGL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/FCGL.md) | 摘要确认fuzzy InfoNCE与连续成员相似度，但具体负样本池、分母和真实节点负作用未核。 |
| P091 | [GCL-CCSE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/GCL_CCSE.md) | 社区和子图对象参与正负构造的线索存在，但对象角色、节点级负池和损失组织均未核。 |
| P093 | [GLPACO](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/GLPACO.md) | 多通道子图扰动与多目标校准已知，负样本池和分母未取得。 |
| P102 | [Injective MultiScale GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/Injective_MultiScale_GCL.md) | 仅确认节点/子图/图多粒度观察；各任务的正负对象和节点级负池未取得。 |
| P104 | [M3SGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/M3SGCL.md) | 仅确认多尺度子图视图与Siamese多路径对比；负对象单位、原真实节点负池和各路径目标未核。 |
| P106 | [MEDC](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MEDC.md) | 摘要确认深度聚类引导节点正负样本选择，但未取得完整公式、分母和作者代码。 |
| P120 | [SLGGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/SLGGCL.md) | 摘要提到local/global contrastive learning，无法确认anchor、正负对象、InfoNCE/MI目标和真实节点负池。 |
| P123 | [SR-SPG](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/SR_SPG.md) | 结构鲁棒与稳定原型指导已知，但精确节点负池、原型负项和真实类别数依赖未核。 |
| P172 | [MHVGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MHVGCL.md) | 多跳视图及节点负向比较仅部分确认；完整分母、同/跨视图负池和评价协议未取得。 |
| P175 | [MSCH](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MSCH_ASOC2026.md) | 聚类中心困难样本与阶段式任务组织已知，但负对象究竟是节点还是原型、具体分母和K选择未核。 |
| P188 | [SCGAT](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/SCGAT_2026.md) | 节点InfoNCE及节点—社区中心目标已知，但InfoNCE分母和真实节点负候选未取得。 |

这些论文保留为待核资产，不根据摘要推断负对象，也不因证据不足而从全量台账删除。

## 5. 不是新增方法、但应保留的两项证据资产

| ID | 论文/资产 | 用途 | 边界 |
|---|---|---|---|
| P055 | [PyGCL negative benchmark](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/PyGCL_Negative_Benchmark.md) | 统一比较多种图对比困难负策略的经验基准；标准节点身份正/其他真实节点负作为比较背景。它是比较证据，不是独立新方法。 | 作者稿及固定代码静态核；代码未运行，部分loss实现有问题。 |
| P156 | [GraphTCM](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GraphTCM.md) | 分析多个自监督任务之间的可线性迁移关联；八项任务中DGI/SubgCon使用corruption负，GRACE作为额外对照。它是任务相关性分析，不是新的负样本训练方法。 | 正式论文与主要实现已核；不能将任务可迁移性直接解释为联合训练收益。 |

另外，P130 Architecture Matters 是机制分析/消融资产而非新的负样本方法；P150 GRASS采用节点属性包含关系进行自对比，没有传统其他真实节点embedding负池。二者不计入直接交叉或扩展边界方法，但保留在全量研究资产中。

## 6. 当前专题覆盖口径校准

按当前单篇文档复核结果，N专题的有效覆盖口径更新为：

| 层级 | 数量 | 含义 |
|---|---:|---|
| N主入口 | 43 | 主要研究负样本学习的论文 |
| 直接跨专题 | 38 | 原33篇，加本轮5篇；直接改变/组织节点负向关系或负向任务 |
| 原第二圈边界/邻近 | 19 | R7-2已经核对的目标形式、层次、corruption、子图/群体对象等方法 |
| 扩展边界/邻近 | 46 | 本轮从剩余资产中完成文档级确认的其他负向对象/任务边界 |
| 资料受限、待核 | 13 | 负向机制线索明确，但关键损失/负池/对象角色尚不能确认 |
| 支撑性分析/基准 | 2 | PyGCL负样本基准、GraphTCM任务关联分析 |
| 筛查后不计入负样本方法 | 2 | Architecture Matters机制分析；GRASS无传统节点负对象的替代学习方式 |
| 尚未完成文档级负向机制筛查 | 39 | 原65篇未触发索引关键词的资产中，本轮未逐篇核查的其余论文 |

以上各类按当前工作登记互不重复，合计覆盖202篇初始台账论文。**这是一份覆盖状态和证据等级账，不是声称202篇论文的负向机制都已全文核验。** 其中39篇仍未完成文档级筛查；13篇关键机制仍受资料限制。

## 7. 对R7-3结论的影响

R7-3关于“原版43篇主入口、33篇直接交叉、19篇第二圈和42篇索引命中项内部无重复”的判断，对当时版本仍然成立。但本轮发现原版索引级分类不能作为最终专题边界：部分剩余资产在单篇文档中已经有更充分证据，应提升为直接交叉或扩展边界；另有一些未触发索引关键词的论文，也有实际负向机制。

因此：
- R7-3保留为对第一版专题的内部审查记录，不删除；
- 本R7-4补充将专题覆盖扩展为38篇直接交叉、19篇原第二圈、46篇扩展边界；
- 需要再安排一次独立反向检查，特别检查本轮新增直接交叉论文是否过度扩大“直接相关”边界，以及扩展边界中是否有论文仅保留普通负池、没有足够专题价值；
- 该检查通过后，N专题才形成稳定的第一阶段研究资产；仍不意味着W005阶段1完成。

## 8. 后续复核说明

R7-5已重新检查本报告的5篇直接交叉、46篇扩展边界和13篇资料受限项，并逐篇筛查本报告当时登记的39篇剩余资产。R7-5将直接交叉更新为47篇、扩展边界更新为65篇、资料受限更新为15篇；另将8篇标记为仅保留普通负样本背景、1篇标记为与N专题无关。R7-4的原始统计保留为当时版本，不再作为当前覆盖账。

本轮不提出项目方法候选、不决定是否永久保留传统节点级负样本约束，也不设计实验。
