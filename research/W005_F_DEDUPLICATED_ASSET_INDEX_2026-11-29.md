# W005-F 去重研究资产索引

日期：2026-11-29  
所属分支：`phase2/w005-open-gcl`  
状态：**F分支去重研究资产索引完成。** 本文件是资产导航与证据状态索引，不是新的论文综述、方法分类、F方向综合或项目合规基线清单。

## 1. 索引口径与资料边界

本索引以论文/研究资产身份为单位，不以文件名、方法缩写或README出现次数代替论文数量。每项只记录唯一入口、正式题名/可核实身份、简要研究内容及证据状态/必要边界。详细公式、训练路径、梯度分析、作者表格和未解决问题仍以对应单篇文档为准。

资料来源只限于：
- F分支当前84份单篇方法/项目资产及其明确指向的论文原文、作者公开代码、配置和作者实验；
- B/E当前单篇方法文档中被F README明确复用的交叉资产；
- 阶段0允许的正式论文、预印本和作者来源。

**严格隔离：** 不使用W001–W004历史研究、Suitable项目实验、main的`SHARED_METHOD_DEVELOPMENT.md`整体内容或旧integrated-review报告作为证据、研究解释或判断依据。F单篇文档若含旧报告复用、Suitable结果或历史项目判断，只把可与论文/作者来源明确分离的内容用于索引；无法分离的部分不采用。特别是H/Z项目资产本身按阶段0隔离；LCN、POT、GTCA等文档中指向旧历史报告的解释不作为本轮证据。

证据状态简写：
- **原文核心已核**：论文核心方法/公式/实验已核；代码若未核会明确注明。
- **原文与作者代码静态核查**：已查看论文和作者主要代码路径，未运行，不称复现。
- **部分已核**：只有摘要、引言、预览、片段、有限公式或有限代码证据。
- **邻近/跨领域/非GCL**：保留研究关联，但不将其等同于普通图无监督节点级GCL。
- **项目内部资产**：不是外部论文；若受阶段0隔离，不使用其内容作为本阶段证据。

## 2. F分支本地单篇资产

F分支当前README登记84份本地方法/项目资产。按当前目录与文档身份，包含80项图相关研究资产、3项跨领域对比学习参考（WCL、Temperature Schedules、IFM）和1项项目内部资产（H/Z）。图相关资产中仍包含图级、超图、异构图、聚类、半监督、监督、预测/重建及摘要级方法，不等于80项符合项目约束的无监督节点级GCL方法。

| 唯一入口 | 正式题名/论文身份 | 简要研究内容 | 证据状态与必要备注 |
|---|---|---|---|
| [ASPECT](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/ASPECT.md) | Node-Level Adaptive Spectral Fusion for Graph Contrastive Learning | 以节点当前两路表示的对比学习表现估计通道效用，再为每个节点确定低频/高频表示融合比例；最终融合表示直接承担节点实例对比。 | arXiv v2正式预印本核心公式、作者表格和附录已核；未取得官方源码，实际门控梯度、采样和实现路径未验证。 |
| [AdaGCL_Plus](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/AdaGCL_Plus.md) | An Adaptive Subgraph Contrastive Learning Toward Tackling Topological Bias | 以自适应子图增强和Node-IB控制局部/完整图观察差异，面向大图节点分类。 | TPAMI 2025正式摘要及作者SAINT/Cluster-GCN代码已核；完整正文未取得；公开代码使用真实标签和分类CE，属于监督节点分类实现，不是无监督预训练。 |
| [Architecture_Matters](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/Architecture_Matters.md) | Architecture Matters: Uncovering Implicit Mechanisms in Graph Contrastive Learning | 分析GNN传播、正样本对齐和负样本均匀性如何共同影响GCL表示，并用GRACE等框架做机制消融。 | NeurIPS 2023正式全文、GRACE核心代码/配置/评价已静态核查；未运行；真实类别数初始化和不同消融配置边界保留。属于机制分析资产，不是新GCL算法。 |
| [AutoSSL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/AutoSSL.md) | Automated Self-Supervised Learning for Graphs | 共享图编码器联合DGI、伪标签聚类、属性聚类、节点对相似和距离预测等多项自监督任务，并搜索任务权重。 | ICLR 2022正式全文和固定作者代码已静态核查；未运行；任务池包含腐化负、伪标签和关系预测，不是完整节点身份InfoNCE框架。 |
| [C2F](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/C2F.md) | Coarse-to-Fine Contrastive Learning on Graphs | 先按增强视图的扰动强度形成粗粒度正样本排序，再用原图节点关系分布约束不同增强表示的细粒度比较；共享真实节点候选。 | 作者稿核心框架、算法和消融已核；正式出版全文、代码、Eq.12方向及实际梯度未核；F为主入口，B为共享引用。 |
| [CDLG](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/CDLG.md) | Contrastive Disentangled Learning on Graph for Node Classification | 把节点表示拆成多个通道，分别执行节点身份判别和跨通道独立性判别，最终拼接通道表示。 | arXiv v1全文和固定作者代码已静态核查，未运行；正式出版社全文未单独取得，通道负项累加与论文公式存在差异；E为主入口，F为补充。 |
| [CGWD_KBS2026](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/CGWD_KBS2026.md) | Cluster-Guided and Weight-Decorrelated Contrastive Network for Graph Clustering | 以节点表示和伪簇中心构造节点级比较，并对簇中心进行群体级对比，辅以权重去相关。 | 出版社摘要/方法片段及作者代码静态核查；未运行；K按真实类别数预设，公开代码高置信节点索引存在静态问题，且没有传统节点实例负池。 |
| [COIN](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/COIN.md) | Graph Contrastive Learning with Orthogonal Continuous Augmentation and Information Balance | 在节点实例对比外，加入连续谱/特征增强、信息充分性和增强一致性等多项训练职责。 | 正式全文核心和公开代码部分路径已核；代码缺文件、更新路径与论文目标有明显差异，且评价存在test-selection，不称复现或合规实现。 |
| [C_AFGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/C_AFGCL.md) | Graph contrastive learning with multiple information fusion | 联合局部邻居正关系、全局传播补充和节点属性重建，形成局部、全局及自身信息三个分支。 | 出版社摘要、引言、框架和实验设置片段已核；完整公式、算法、作者代码和数值表未取得。 |
| [CaliGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/CaliGCL.md) | CaliGCL: Calibrated Graph Contrastive Learning via Partitioned Similarity and Consistency Discrimination | 保留基础节点对比，再用分块相似度和一致性判断器重新估计节点关系，交替调整正负候选角色。 | NeurIPS 2025正式全文核心公式、实验和消融已核；作者代码ZIP无法检查，公式歧义和实际实现待核；F为主入口，B为共享引用。 |
| [Contrast_Reg](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/Contrast_Reg.md) | Calibrating and Improving Graph Contrastive Learning | 在原有GCL目标之外，利用原始与腐化观察对固定参照方向进行辅助判别，校准表示学习。 | TMLR正式全文、核心公式和作者消融已核；未取得可确认官方实现；标签仅用于作者事后校准/同类诊断，不作为本项目训练信号。 |
| [ControlG](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/ControlG.md) | Feedback Control for Multi-Objective Graph Self-Supervision | 在共享GNN上联合链接存在性、属性恢复、节点—子图互信息、相关性去冗余和分区预测五项任务，并研究反馈式任务权重。 | ICML 2026作者稿全文及消融已核；正式最终版逐项差异和代码未核；任务池包含预测、重建和腐化负，不是传统节点身份负GCL。 |
| [CurGL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/CurGL.md) | Multi-Task Curriculum Graph Contrastive Learning with Clustering Entropy Guidance | 根据节点聚类熵逐步把节点分配到实例判别任务或聚类中心任务，使训练目标从节点身份竞争转向聚类一致性。 | IJCAI 2025正式全文核心公式和实验已核；未找到可确认作者实现；聚类任务不再保留传统节点实例负，K选择及读出边界待核。 |
| [DCLN](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/DCLN.md) | Dual Contrastive Learning Network for Graph Clustering | 将DGI式节点—全局判别、rank-selected真实节点负样本和特征维度级对比结合，采用课程式样本参与策略。 | 正式题录/摘要及作者公开代码模型、训练和评价路径已核；完整正文未取得，代码未运行；不把代码细节冒充论文逐式结论。 |
| [DCMSL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/DCMSL.md) | Dual influenced community strength-boosted multi-scale graph contrastive learning | 共享编码器同时优化节点级实例对比和可微社区均值对比，社区强度还影响增强及节点候选的相对权重。 | 出版社预览和固定作者主训练/损失/评价代码已核；全文公式和作者数值消融未取得；F为W005主入口，E为补充。 |
| [DGI](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/DGI.md) | Deep Graph Infomax | 以节点局部表示和全图summary进行互信息判别，通过打乱节点特征形成腐化patch作为负对象。 | ICLR 2019正式全文和作者模型、readout、判别器、训练及Logistic Regression代码已核；不是其他真实节点embedding负样本的节点实例InfoNCE。 |
| [DGSI](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/DGSI.md) | Deep Graph Structural Infomax | 联合节点—全局、节点—邻域和结构互信息目标，并包含边预测/重建等结构学习任务。 | AAAI 2023正式全文已核；未取得可核查作者训练代码；负对象及结构任务不同于传统节点实例负样本。 |
| [DIMP](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/DIMP.md) | Self-Supervised Graph Neural Networks via Diverse and Interactive Message Passing | 主要改动在编码器中不同通道的互动式消息传递；训练目标仍为DGI式节点—全局互信息判别。 | AAAI 2022正式全文和公开实现部分路径已核；未确认仓库为作者最终发布版本，未运行。 |
| [DNGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/DNGCL.md) | Graph Contrastive Learning with Node-Level Accurate Difference | 通过原图与多种观察之间的节点差异约束，以及节点—图摘要互信息，联合学习节点表示。 | 正式论文正文片段、算法和部分消融已核；完整全文入口和作者代码未取得，负对象含腐化表示；B为主入口，F为补充。 |
| [DiGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/DiGCL.md) | Directed Graph Contrastive Learning | 通过改变有向图Laplacian扰动强度形成多种结构视图，并进行节点身份跨视图对比。 | NeurIPS 2021正式全文及作者训练、评价代码已静态核查；未运行；有向图方法，论文与默认代码的负池设置存在差异。 |
| [E2GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/E2GCL.md) | Efficient and Expressive Contrastive Learning on Graph Neural Networks | 选择少量真实节点作为代表，并用覆盖式目标组织局部子图观察，以降低节点对比训练成本。 | ICDE 2024正式全文、算法和作者消融已核；补充技术报告和可确认作者实现未取得；实际负池是否为全节点或代表集合仍有缺口。 |
| [FB_GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/FB_GCL.md) | Graph Contrastive Learning with Fusion Assumption | 独立结构/属性编码分支分别学习邻居关系，再对融合节点表示直接施加原图关系与属性中心目标。 | IEEE TMM 2025接受稿核心机制、作者消融和two_fusion_loss主代码已核；其他入口未全面审计；非传统完整节点身份InfoNCE底座。 |
| [GCL_GATH](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GCL_GATH.md) | Graph Contrastive Learning with Adaptive Graph Augmentation and Topology-Feature-Level Homophily | 结合拓扑和属性关系选择邻居正样本，并进行边级自适应图增强。 | Springer正式摘要、图示和算法预览已核；作者仓库只见ZIP且未检查，完整公式、负池、类别数和冻结读出未核。 |
| [GCL_LRR](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GCL_LRR.md) | Graph Contrastive Learning with Low-Rank Regularization and Low-Rank Attention for Noisy Node Classification | 结合节点实例对比、原型对比和低秩正则/低秩注意力，面向噪声节点分类。 | arXiv v2和固定公开代码差异已核；UAI 2026正式全文未取得，旧稿作者与正式题录不同，联合实现和类别数边界待核。 |
| [GMI](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GMI.md) | Learning Representations by Graphical Mutual Information Estimation and Maximization | 以节点support graph为对象估计细粒度互信息，GMI++进一步把全局共现关系写入局部权重。 | TPAMI 2023正式全文和GMI-mean作者代码主路径已核；未确认代码包含期刊扩展GMI++完整实现，且含结构重构，不是标准节点身份InfoNCE。 |
| [GRASS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GRASS.md) | Universal Graph Self-Contrastive Learning | 通过节点属性包含/不包含关系构造自对比目标，学习节点表示而不依赖传统节点—节点实例负样本。 | IJCAI 2025正式全文、理论、实验及作者代码已静态核查；未运行；公开代码训练/读出与论文存在明显差异。 |
| [GTCA](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GTCA.md) | GNN-Transformer Cooperative Architecture for Trustworthy Graph Contrastive Learning | GCN与NodeFormer两个独立编码器共同判断拓扑近邻和表示近邻交集，再进行双向多正节点对比。 | AAAI 2025正式全文、固定作者代码和主要消融已核；未运行；交集关系离散选择不直接求导，最终采用加权冻结读出。 |
| [G_Zoom](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/G_Zoom.md) | Toward Graph Self-Supervised Learning With Contrastive Adjusted Zooming | 将节点学习分成micro节点—节点、meso节点—邻域和macro节点—采样子图三个粒度任务。 | TNNLS 2024正式全文、算法和作者消融已核；未找到可确认作者官方代码；只有micro任务保留真实节点负样本，meso/macro使用腐化目标。 |
| [GradGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GradGCL.md) | Gradient Graph Contrastive Learning | 在基础GCL表示对比之外，进一步比较由当前节点对比目标产生的梯度向量，并联合优化两类目标。 | ICDE 2024正式全文和节点消融已核；未找到可确认作者实现，梯度符号、正项索引和二阶梯度路径待核。 |
| [GraphECL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GraphECL.md) | Efficient Contrastive Learning for Fast and Accurate Inference on Graphs | 用MLP属性表示和GNN结构表示共同组织节点—邻域比较，并以同一编码任务连接两个表示来源。 | ICML 2024正式全文、同配图主代码和主要消融已核；未运行；采样分支与论文目标的等价性待核，F为主入口。 |
| [GraphLoG](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GraphLoG.md) | Self-supervised Graph-level Representation Learning with Local and Global Structure | 在多图数据集中同时学习图实例、节点中心子图实例及层次语义原型关系。 | ICML 2021正式全文和作者预训练/局部目标/层次原型/在线EM代码已静态核查；未运行；图级表示学习，不是单图节点级GCL。 |
| [GraphTCM](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GraphTCM.md) | Exploring Correlations of Self-Supervised Tasks for Graphs | 先独立训练多种图自监督任务，再估计任务间关联并组合任务表示，而非共享GNN上的联合节点对比。 | ICML 2024作者稿核心和公开代码已静态核查；未运行；包含重建、预测、DGI和子图任务，非直接合规节点身份负GCL；作者名在PMLR与稿件间有版本差异。 |
| [HAGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/HAGCL.md) | Homophilic-aware Graph Contrastive Learning | 通过属性和边掩码生成观察，实际公开路径以GRACE节点实例对比为主，并加入方差/协方差正则及掩码学习。 | 出版社摘要/预览和固定作者转导代码已核；正式全文及作者主表未取得；默认高阶边添加未执行，属性恢复项未进入主编码器损失。 |
| [HALO_IJAR2026](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/HALO_IJAR2026.md) | Hardness-Aware Bilevel-Inspired Contrastive Graph Clustering | 结合节点分配差异与实例相似度调节节点pair logits，并加入Sinkhorn swapped-assignment consistency。 | 出版社摘要/Highlights和作者代码静态核查；未运行；代码快照早于期刊发表，K按数据集类别数预设，属于聚类任务。 |
| [HDMI](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/HDMI.md) | High-order Deep Multiplex Infomax | 在多重图中联合节点—全局、节点—属性和节点—全局属性联合对象三种互信息目标。 | WWW 2021正式全文及作者模型、判别器、训练和评价代码已静态核查；未运行；负对象主要来自corruption，不是其他真实节点身份负样本。 |
| [HZ_project_asset](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/HZ_project_asset.md) | H/Z（Suitable历史完整学习配方，项目内部资产，非独立论文） | 项目内部文件，不是外部论文或独立方法条目。 | 按W005阶段0资料隔离约定，本轮不使用其内容、实验记录或历史解释作为证据；仅保留目录身份，不计入论文资产。 |
| [HeGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/HeGCL.md) | Advance Self-Supervised Learning in Heterogeneous Graph-Level Representation | 在异构图中结合outline-node和meta-path-node关系学习，负样本为其他真实节点错配；graph-level是下游读出。 | 正式题录/摘要和作者ACM/Molecule代码路径已核；完整正式论文正文未取得，未运行；异构图邻近方法。 |
| [HyperGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/HyperGCL.md) | Multi-Modal Graph Contrastive Learning via Learnable Hypergraph Views | 通过可学习超图视图组织多项跨视图节点级对比任务，并联合超图结构信息。 | arXiv 2025完整预印本已核；总目标含真实标签交叉熵，不符合严格无监督预训练约束；作者代码未取得。 |
| [IDEAL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/IDEAL.md) | Interdependence-Adaptive Mutual Information Maximization for Graph Contrastive Learning | 利用两个增强视图共同保留的边关系构造节点对依赖目标，并结合信息最大化训练。 | 正式题录/摘要和作者公开主转导代码已核；完整正式论文公式、数值消融及PPI入口未取得，代码未运行。 |
| [IFM](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/IFM.md) | Can Contrastive Learning Avoid Shortcut Solutions? | 跨领域视觉对比学习，通过辅助编码器的相对难度改变主编码器真实负样本的加权方式。 | NeurIPS 2021正式全文和MoCo核心实现已核；未运行；跨领域资产，不是GCL论文，公开脚本存在可运行性问题。 |
| [InfoGraph](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/InfoGraph.md) | Unsupervised and Semi-supervised Graph-Level Representation Learning via Mutual Information Maximization | 在多图数据集中最大化图内局部节点表示与全图summary的互信息，服务于图级表示学习。 | ICLR 2020正式全文和作者代码无监督模型、local-global损失及图级读出已核；不是单图节点分类方法。 |
| [LCN](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/LCN.md) | Layer-wise Contrastive Network for Unsupervised Graph Representation Learning | 将同一编码器浅层和深层节点表示作为观察，进行同身份跨层正对和其他真实节点负向比较，最终读取深层表示。 | Neurocomputing 2026正式全文和固定作者代码的完整证据以E主文档为准；F补充基础/Wide实现核查，未运行；E为主入口，B/F为补充。 |
| [Local_GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/Local_GCL.md) | Localized Contrastive Learning on Graphs | 单图上将真实邻居作为局部正关系，以全体节点相似度质量形成全局竞争；不是传统同节点跨视图正对。 | arXiv v1完整论文核心公式和实验已核；未取得正式发表确认及可核作者代码，局部目标的实际实现和评估待核。 |
| [M3P_GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/M3P_GCL.md) | Beyond Homophily: Graph Contrastive Learning with Macro-Micro Message Passing | 通过priority/supporting节点表示和macro-micro消息传递组织节点级对比，保留真实节点负样本。 | AAAI 2025正式全文和公开训练/模型代码已静态核查；未运行；使用真实标签计算edge homophily并选择view role，不符合无标签预训练约束。 |
| [MASS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MASS.md) | Multi-Semantic Aware Self-Supervised Learning for Multi-Label Node Classification | 以多语义投影头和原型组织节点关系，并结合特征—结构表示对比，最终拼接特征与结构表示。 | IJCAI 2026正式全文和固定作者核心代码已核；未运行；多标签任务、非线性probe、语义原型与代码KL实现差异使其不是直接合规基线。 |
| [MDGCL_MULTIPLE_DIFFUSION](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MDGCL_MULTIPLE_DIFFUSION.md) | Graph Contrastive Learning Framework with Multiple Graph Diffusion Methods | 通过PPR/Markov等扩散构造多个图视图，仍以同一节点跨视图为正的节点级InfoNCE训练。 | Neural Processing Letters 2024正式全文和消融已核；未找到可确认作者代码；无监督、真实节点负样本和冻结LR有论文证据；与B分支另一篇MDGCL不是同一论文。 |
| [MERIT](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MERIT.md) | Multi-Scale Contrastive Siamese Networks for Self-Supervised Graph Representation Learning | 联合cross-network与cross-view节点实例对比，使用online/EMA target网络并保留真实异节点竞争。 | IJCAI 2021正式全文和迁移后固定作者代码核心训练/目标/冻结评价已核；未运行；代码合并分母和测试选择与论文描述有差异，F为主入口。 |
| [MHGCL_HA](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MHGCL_HA.md) | Multi-head Graph Contrastive Learning with Hop Augmentation for Node Classification | 通过多个hop传播范围形成节点表示头，在不同头之间进行同身份正样本和其他真实节点负样本比较。 | 出版社摘要/引言及方法开头、作者完整主训练/损失/读出代码已核；正式全文和作者消融未取得，未运行；实际默认2V输出不等于所有头均独立参与。 |
| [MHGC_IPM2025](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MHGC_IPM2025.md) | Multi-scale Hard Sample Mining for Contrastive Deep Graph Clustering | 联合node-node、node-subgraph和subgraph-subgraph三类任务，并以BMM权重调整样本对参与程度。 | 出版社摘要/Highlights及作者代码静态核查；未运行；代码有多条训练路径，K直接取真实类别数并使用聚类评价。 |
| [MHVGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MHVGCL.md) | Robust Graph Contrastive Learning with Multi-Hop Views for Node Classification | 以多跳邻域视图构造同身份节点比较，意图利用不同传播范围提升节点表示鲁棒性。 | 出版社摘要/可检索正文片段及后续论文对其机制的引用已核；全文、作者代码、精确负池和标签协议未取得。 |
| [ML2_GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/ML2_GCL.md) | Manifold Learning Inspired Lightweight Graph Contrastive Learning | 单视图下用局部线性嵌入闭式权重组织节点正关系，其他真实节点参与负向比较。 | ICML 2025正式全文、公式、超参数和作者代码已静态核查；未运行；代码有负对角线/零权重补集及checkpoint边界问题。 |
| [MLG_CPC](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MLG_CPC.md) | Multi-level Graph Contrastive Prototypical Clustering | 在特征、原型和簇三个表示空间分别优化，最终输出聚类分配。 | IJCAI 2023正式全文、公式、算法、实验和消融已核；未找到作者代码；聚类数K使用真实类别数，不是直接节点分类GCL。 |
| [MSCH_ASOC2026](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MSCH_ASOC2026.md) | Multi-scale Contrastive Learning with Cluster-aware Hard Sample Mining for Attributed Graph Clustering | 结合graph-to-node与node-to-node任务，以伪簇关系进行困难样本挖掘，并按阶段逐步联合目标。 | 出版社摘要、Highlights、Introduction和方法概述片段已核；完整公式、负池、K选择、代码和冻结读出未取得。 |
| [MS_CIA](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MS_CIA.md) | Multi-Scale Self-Supervised Graph Contrastive Learning With Injective Node Augmentation | 以injective node augmentation构造子图、图和节点三种粒度的对比目标。 | IEEE正式题录和作者摘要级证据；全文公式、负池、代码和冻结读出未取得；E/Injective_MultiScale_GCL.md为同论文主入口，F为补充记录。 |
| [MUL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MUL.md) | Multi-view Unsupervised Graph Representation Learning | 联合属性图与拓扑图内的节点实例对比及跨图同身份对比，并学习特征权重和属性观察。 | IJCAI 2022正式全文核心公式、跨图对比和作者消融已核；未找到可确认作者代码；公式索引、图内目标和最终冻结读出仍有缺口。 |
| [MUX_GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MUX_GCL.md) | Multiplex Graph Contrastive Learning with Soft Negatives | 对最终层和中间层跨视图表示共同训练，并按拓扑patch affinity对真实节点负样本进行软加权。 | Electronics 2025正式全文、实验/消融和作者代码已静态核查；未运行；公开代码快照缺依赖/配置，默认权重及test-selection有边界。 |
| [MVGRL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MVGRL.md) | Contrastive Multi-View Representation Learning on Graphs | 用原图与扩散图两种拓扑视图联合节点—全局互信息目标，最终将两视图节点表示相加。 | ICML 2020正式全文及作者节点训练、数据、编码器、判别器和评价代码已静态核查；负对象来自corruption，不是其他真实节点embedding。 |
| [MVMI_FT](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MVMI_FT.md) | Maximizing Mutual Information Across Feature and Topology Views for Learning Graph Representations | 构造特征与拓扑视图，联合local-global、common local-global、重建和差异约束。 | arXiv 2021完整预印本及作者代码核心模型、损失和训练评价已核；未运行；代码存在test-selection边界，正式发表版本未确认。 |
| [NHGMI](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/NHGMI.md) | Heterogeneous Graph Multi-view Infomax with Node-wise Contrasting Samples Selection | 在meta-path和network-schema两种异构视图中，按节点选择多正样本与真实节点负样本。 | 正式摘要/可检索方法片段及作者模型、样本掩码、训练和评价代码已核；未运行；外部property.get_hybrid_sim依赖缺失，完整相似度来源无法复现。 |
| [PARETOGNN](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/PARETOGNN.md) | Multi-Task Self-Supervised Graph Neural Networks Enable Stronger Task Generalization | 共享GNN同时训练特征重建、拓扑重建、表示去相关、节点—全局MI和节点—子图MI五项任务，并用多目标梯度协调。 | ICLR 2023正式全文、主要任务/梯度代码和消融已核；未运行；五项中只有MI-NSG保留真实节点实例负，其余任务含重建/预测或corruption。 |
| [POT](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/POT.md) | Provable Training for Graph Contrastive Learning | 在保留GRACE节点身份正对和真实节点负样本的基础上，增加基于正样本与平均负样本差异的节点级margin约束。 | NeurIPS 2023正式全文、固定作者GRACE代码路径已静态核查；未复现；最坏情形理论下界和部分评价流程有疑点，不将理论保证视为已验证。 |
| [RCLG_IJCAI2026](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/RCLG_IJCAI2026.md) | Robust Contrastive Graph Clustering with Adaptive Local-Global Integration | 联合多尺度局部融合和cluster prototype attention，并保留节点级InfoNCE真实节点负样本。 | IJCAI 2026正式全文及链接代码已静态核查；未运行；代码快照早于正式版，K取真实类别数并含邻接BCE，不是项目合规基线。 |
| [RELGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/RELGCL.md) | Rethinking Graph Contrastive Learning Through Relative Similarity Preservation | 按结构距离将真实节点划分为多个集合，使用Pair或List目标比较不同距离集合的相对相似度质量。 | IJCAI 2025正式全文核心公式和作者实验已核；未取得作者代码，空集合、采样和归一化实现待核；Pair/List为不同实现，不是同轮双损失。 |
| [RGC_MM2023](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/RGC_MM2023.md) | Reinforcement Graph Clustering with Unknown Cluster Number | 通过强化学习选择簇数K，并联合真实节点InfoNCE、簇分配KL和群体状态/奖励目标。 | ACM MM 2023正式论文和作者代码已静态核查；未运行；评价主要为聚类，代码使用NMI选择best K，不能当冻结线性节点分类证据。 |
| [RGRL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/RGRL.md) | Relational Self-Supervised Learning on Graphs | 以online/EMA target网络建立全局和局部真实节点参考分布匹配，学习节点相对关系而非硬二元正负身份。 | CIKM 2022正式作者稿、同配图核心训练/评价和参数脚本已静态核查；未运行；实际KL方向与论文印刷式不同，负关系是软分布参考。 |
| [SAGCL_AAAI2026](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/SAGCL_AAAI2026.md) | Stage-Aware Graph Contrastive Learning with Node-oriented Mixture of Experts | 使用逐节点Mixture-of-Experts融合表示，并以不同训练阶段任务对齐和shuffle节点负样本组织学习。 | AAAI 2026正式全文和可见作者代码已静态核查；未运行；代码不完整且projection实现存在问题，不能称复现。 |
| [SCGAT_2026](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/SCGAT_2026.md) | A Self-Supervised Contrastive Graph Attention Framework for Community Detection in Attributed Networks | 联合节点跨视图InfoNCE、节点—社区中心CE和hub正则，面向属性网络社区检测。 | 出版社摘要、Highlights、引言、框架和实验概述已核；完整公式、K-means簇数、真实节点负池、代码和冻结线性读出未取得。 |
| [SMHCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/SMHCL.md) | Multi-Hop Contrastive Learning with Feature Augmentation for Node Classification | 通过多跳传播和特征增强构造多视图节点对比，并在总目标中加入真实标签分类交叉熵。 | ECAI 2025正式全文和主要公式/消融已核；未取得实现；属于半监督邻近方法，不是纯无监督冻结线性GCL。 |
| [SPAN](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/SPAN.md) | Spectral Augmentation for Self-Supervised Learning on Graphs | 根据谱变化设计两种边扰动分布，构造拓扑增强视图并进行节点—全局互信息学习。 | ICLR 2023正式全文和作者node task/augmentor/contrastive/evaluator代码已静态核查；负样本来自corruption，主要贡献是视图增强。 |
| [SSD](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/SSD.md) | Self-Supervised Distillation for Heterophilic Graph Representation Learning | 用结构与特征两路teacher/student关系进行蒸馏，公开代码在节点邻接关系和其他真实节点之间构造对比项。 | TKDE 2026正式摘要及公开主代码已核；正式全文和作者消融未取得，代码是否对应最终论文版本未确认。 |
| [STAR](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/STAR.md) | Enhancing Unsupervised Graph Few-shot Learning via Set Functions and Optimal Transport | 在普通节点实例InfoNCE之外，构造相似成员集合并用set function进行集合级对比；下游再用OT适配少样本任务。 | KDD 2025作者稿核心、公开同图训练/损失/集合函数/评价代码已静态核查；未运行；few-shot读出依赖support/query特征，不等于普通冻结线性探针。 |
| [SUGAR](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/SUGAR.md) | Subgraph Neural Network with Reinforcement Pooling and Self-Supervised Mutual Information Mechanism | 在多图分类中采样子图、强化学习池化，并加入子图—全局互信息辅助目标。 | WWW 2021正式全文和作者主模型、互信息判别、强化学习池化及训练代码已核；主任务使用标签，是监督图分类，不是无监督节点GCL。 |
| [SimGRL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/SimGRL.md) | A simple self-supervised graph representation learning framework via triplets | 在单图编码表示上以真实邻居作为正节点、随机真实节点作为负节点，使用triplet hinge目标。 | Complex & Intelligent Systems 2023正式全文和作者实验已核；未取得可确认作者源码，空邻域、采样排重和评价实现待核；B为共享引用。 |
| [Sp2GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/Sp2GCL.md) | Sp2GCL（NeurIPS 2023；空间与谱表示联合对比） | 由原图空间编码器和谱编码器形成两种节点表示，以同一节点跨来源为正、其他真实节点为负进行联合对比。 | NeurIPS 2023正式论文核心机制/消融及固定作者节点代码已核；未运行；公开实现投影和最终平均读出与论文描述存在差异。 |
| [Str_GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/Str_GCL.md) | Str-GCL: Structural Commonsense Driven Graph Contrastive Learning | 保留节点级身份InfoNCE，另以结构规则表示进行自对比，并用两路统计匹配共同训练共享编码器。 | WWW 2025作者稿全文、主要消融和固定GRACE插件代码已核；未运行；E为主入口，F补充实现分析；统计匹配不等于逐节点对应。 |
| [SubG_Con](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/SubG_Con.md) | Sub-graph Contrast for Scalable Self-Supervised Graph Representation Learning | 以PPR为中心采样局部子图，比较中心节点和子图context摘要，并以错配node-subgraph pair构成负关系。 | ICDM 2020正式全文和作者代码已核；未运行；负关系不是传统node-node InfoNCE；E为主入口，F为补充。 |
| [Temperature_Schedules](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/Temperature_Schedules.md) | Temperature Schedules for Self-Supervised Contrastive Methods on Long-Tail Data | 跨领域图像对比学习中，按预设周期振荡全局温度，以改变实例对比的相对难度侧重。 | ICLR 2023正式全文和SimCLR主代码已核；未运行；MoCo实现和评价notebook未审；不把真实类别频率用于本项目无标签训练。 |
| [Topology_Preserving_Hypergraph_GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/Topology_Preserving_Hypergraph_GCL.md) | Topology-Preserving and Structure-Aware (Hyper)graph Contrastive Learning for Node Classification | 以图/超图结构观察形成节点跨视图对比，并加入结构敏感项。 | 正式摘要和附录A等部分内容可读；主文方法细节、精确负池及作者完整训练实现未取得。 |
| [UGCL_2022](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/UGCL_2022.md) | Unifying Graph Contrastive Learning with Flexible Contextual Scopes | 以节点表示和多跳传播后的context表示构成相对比较，调节上下文范围而非使用普通双视图身份InfoNCE。 | ICDM 2022作者稿和固定引用图代码已核；IEEE最终全文及测试隔离未认证；与IJCAI 2025 Uncertainty-guided UGCL不是同一论文。 |
| [UGCL_IJCAI2025](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/UGCL_IJCAI2025.md) | Uncertainty-guided Graph Contrastive Learning from a Unified Perspective | 用pairwise uncertainty同时调节多尺度增强边参与和真实节点负样本权重。 | IJCAI 2025正式全文与公式已核；未找到作者代码；K-means簇数及U_ij公式/文字存在不一致，F为主入口，B为补充。 |
| [UGT_GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/UGT_GCL.md) | Unsupervised Graph Transformer With Augmentation-Free Contrastive Learning | 以augmentation-free Graph Transformer形成多尺度节点表示，并利用近邻关系构造正样本。 | TKDE 2024作者/出版摘要级证据；全文、作者代码、负样本池和读出协议未取得。 |
| [USAF_GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/USAF_GCL.md) | Unbiased and Augmentation-Free Self-Supervised Graph Representation Learning | 结合global/local语义视图与pseudo-homology关系进行无增强自监督图表示学习。 | Pattern Recognition 2024出版社摘要与书目信息已核；完整方法、真实标签含义、负样本池及读出未核。 |
| [WCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/WCL.md) | Difficulty-Based Sampling for Debiased Contrastive Representation Learning | 跨领域视觉/表格对比学习，以辅助编码器和主编码器的相对距离改变真实负样本的加权方式。 | CVPR 2023正式全文核心方法和作者实验已核；未取得可确认作者代码；跨领域参考，不是GCL论文。 |
| [h_GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/h_GCL.md) | Multi-level Graph Contrastive Learning Based on Homophily Assumption | 以node、local和global多层对象组织正样本任务，并采用online/target参照和额外正则。 | 出版社摘要、引言及算法预览已核；核心损失、负样本池、冻结读出和可执行代码未取得。 |

## 3. 跨分支重复文档与唯一主入口

身份核对R2/R4已确认，F本地资产中有8项与B/E其他分支的文档指向同一篇论文。它们仍是F当前本地资产，但不得跨分支重复计数。

| 论文 | W005唯一主入口 | F分支记录的角色 |
|---|---|---|
| *Layer-wise Contrastive Network for Unsupervised Graph Representation Learning*（LCN） | E/LCN.md | F/LCN.md为补充，记录基础版/Wide实现和单向分支差异；B另补充负样本分析。 |
| *Graph Contrastive Learning with Node-Level Accurate Difference*（DNGCL） | B/DNGCL.md | F/DNGCL.md为补充；F当前文档的论文正文证据为片段级，不能与B的正式全文证据等同。 |
| *Contrastive Disentangled Learning on Graph for Node Classification*（CDLG） | E/CDLG.md | F/CDLG.md为补充；正式出版社全文未单独取得，预印本和固定代码边界保留。 |
| *Dual influenced community strength-boosted multi-scale graph contrastive learning*（DCMSL） | F/DCMSL.md | E/DCMSL.md为补充；正式全文和作者数值消融未取得。 |
| *Str-GCL: Structural Commonsense Driven Graph Contrastive Learning* | E/Str_GCL.md | F/Str_GCL.md为补充实现与辅助任务分析。 |
| *Sub-graph Contrast for Scalable Self-Supervised Graph Representation Learning*（SUBG-CON） | E/SUBG_CON.md | F/SubG_Con.md为补充；同一论文，不按文件名大小写差异重复计数。 |
| *Multi-Scale Self-Supervised Graph Contrastive Learning With Injective Node Augmentation* | E/Injective_MultiScale_GCL.md | F/MS_CIA.md为同论文补充记录；两份均为摘要级证据。 |
| *Uncertainty-guided Graph Contrastive Learning from a Unified Perspective*（IJCAI 2025 UGCL） | F/UGCL_IJCAI2025.md | B/UGCL.md为补充；不得与F/UGCL_2022.md（ICDM 2022）合并。 |

**相似名称但不是重复论文：**
- F/UGCL_2022.md（*Unifying Graph Contrastive Learning with Flexible Contextual Scopes*，ICDM 2022）与F/UGCL_IJCAI2025.md（*Uncertainty-guided Graph Contrastive Learning from a Unified Perspective*，IJCAI 2025）是不同论文。
- F/MDGCL_MULTIPLE_DIFFUSION.md（*Graph Contrastive Learning Framework with Multiple Graph Diffusion Methods*）与B分支的MDGCL（*Debiased Graph Contrastive Learning with Knowledge of Model Discrepancy*）是不同论文。
- F/MLG_CPC.md（*Multi-level Graph Contrastive Prototypical Clustering*）与E/MLGCL.md（*Multi-level graph contrastive learning*）是不同论文。
- F/Topology_Preserving_Hypergraph_GCL.md与F/HyperGCL.md是不同题名、不同出版记录的资产。
- F/GraphTCM作者稿与PMLR记录的作者姓名存在版本差异，仍为同一篇论文，不重复建档。

本轮不修改B/E/F源分支文件，不删除、移动或合并任何重复文档。保留补充文档是为了保留不同的原文核查范围、代码路径和分析记录；唯一主入口用于后续查找和计数。

## 4. 跨分支共享资产与外部入口

### 4.1 B/E README复用的F单篇资产

以下资产由B/E README作为共享入口引用，仍以F当前单篇文档为准，不属于F目录之外的新资产，也不额外计数。

| F主入口 | 来源分支 | 当前可确认内容与边界 |
|---|---|---|
| [CaliGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/CaliGCL.md) | B | NeurIPS 2025论文核心及作者实验已核；代码ZIP未检查。 |
| [RELGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/RELGCL.md) | B | IJCAI 2025正式全文核心已核；Pair/List为不同实现，作者代码未取得。 |
| [GraphECL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GraphECL.md) | B | ICML 2024正式论文和同配图主代码已核；采样分支等价性未核。 |
| [SimGRL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/SimGRL.md) | B | triplet节点级正负关系及作者实验已核；作者源码未取得。 |
| [C2F](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/C2F.md) | B | 作者稿核心框架和消融已核；正式版公式、代码和梯度仍有缺口。 |
| [DCMSL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/DCMSL.md) | B、E | F为W005主入口；论文全文和作者数值消融未取得，E为补充。 |
| [G-Zoom](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/G_Zoom.md) | E | TNNLS 2024全文与作者消融已核；未找到可确认作者官方代码。 |
| [MERIT](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MERIT.md) | E | IJCAI 2021全文和作者代码核心已核；代码与论文目标及测试选择协议存在差异。 |
| [FB-GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/FB_GCL.md) | E | 接受稿核心与two_fusion_loss主代码已核；分支目标不等同传统节点身份InfoNCE。 |
| [STAR](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/STAR.md) | E | KDD 2025作者稿和公开代码已核；少样本OT读出不同于普通冻结线性探针。 |
| [H/Z项目资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/HZ_project_asset.md) | E | 项目内部资产，不是外部论文；按阶段0隔离，不使用其内容或实验作为阶段1证据。 |

### 4.2 F README复用的E单篇资产

| E主入口 | F中的引用角色 |
|---|---|
| [IGCL-CS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/IGCL_CS.md) | E为主入口；F README引用其UAI 2025论文与代码核查。 |
| [S3-CL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/S3_CL.md) | E为主入口；F README引用其AAAI 2023论文及DPMM伪原型负样本机制。 |

以上共享资产不重复建立副本，不把E主文档中的机制描述改写为F独立发现。

## 5. 数量校正与使用边界

F分支当前资产按以下口径登记：
- F本地方法/项目资产：**84项**；
- 图相关研究资产：80项；
- 跨领域参考：3项（WCL、Temperature Schedules、IFM）；
- 项目内部资产：1项（H/Z，按阶段0隔离）；
- 其中8项在B/E也存在同论文文档，唯一主入口及补充关系见第3节；
- F README另有2项E分支共享引用（IGCL-CS、S3-CL）；B/E也复用F的多项当前单篇资产，均不增加F本地数量。

**84是F分支当前本地资产文件数，不等于84篇独立且符合项目全部约束的无监督节点级GCL方法。** 资产中包含图级、超图、异构图、聚类、跨领域、监督、半监督、预测/重建、任务分析、摘要级和项目内部材料。不能按目录数量判断研究覆盖充分，也不能把作者实验、摘要、代码静态检查或历史项目结果相互替代。

## 6. 本轮未执行事项

- 未修改F/B/E源分支README或任何单篇方法文档；
- 未删除、合并、移动或复制重复文档；
- 未使用W001–W004、Suitable、main的SHARED_METHOD_DEVELOPMENT或旧integrated-review报告中的研究结论、实验结果和解释；
- 未把H/Z项目资产作为阶段1证据；
- 未开展新的大范围文献搜索、总体GCL综合、研究问题提出、方法构思或实验。

## 7. 下一步

F分支去重研究资产索引已完成。**B、E、F三份去重资产索引现已全部完成。** 下一步不是继续扩展论文池，而是按照阶段0约定进行阶段1总体研究认识的最终验收与独立反向审查：回到B、E、F原始单篇资产和论文/作者证据，检查三条分支真正建立的知识、覆盖盲区、证据薄弱处和可能的组织偏差；不直接进入研究问题、方法构思或实验。
