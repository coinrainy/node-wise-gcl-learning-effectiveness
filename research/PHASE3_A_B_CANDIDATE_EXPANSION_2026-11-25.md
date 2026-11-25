# 第三阶段第三轮：A/B 两条路线的开放式文献扩展

> 工作分支：\`phase2/integrated-review\`  
> 基于提交：\`9f26d716f2704c57209283f118e91295148dbe62\`  
> 日期：2026-11-25  
> 本轮目标：扩大 A/B 两条路线的候选 GCL 论文池；只做题录、摘要和公开页面层面的初步识别，不开展系统全文阅读或代码审计。  
> 本轮新增：33 条候选记录（C1-164 至 C1-196）。

## 0. 本轮结果概览

本轮从多视图 GCL、单视图节点对比、跨视图一致性、异构图、正样本选择、负样本去偏、困难样本生成、多视图聚类、推荐系统和多模态图学习等不同入口扩展搜索。

**新增 33 篇候选论文**，不意味着 33 篇都符合本项目任务。候选分为三类：

- **较直接的节点级 GCL 候选：** MLGCL、ConGCL、Multi-Scale Self-Supervised GCL with Injective Node Augmentation、SIGNA、Simplified GCL 等。它们值得后续优先核查，但当前只确认到题录/摘要层面。
- **相邻 GCL 研究：** 多视图图聚类、异构图、推荐、空间转录组、遥感和图级对比学习等。这些工作可以帮助拓宽学习机制视野，但不能直接当作一般同配属性图上的节点级 GCL 先例。
- **任务或机制边界不匹配的参考：** 半监督伪标签、负样本免费 Siamese、图级样本对比、聚类目标、边级对比等。保留它们是为了记录相关研究思想，不表示建议将其直接迁移到当前任务。

本轮没有做创新性筛选，没有判断 A 或 B 是否饱和，也没有提出方法。

## 1. A 路线：属性、结构与多视图如何参与节点表示学习

### A1. 直接或较接近节点级 GCL 的候选

| ID | 论文与发表信息 | 作者关注的问题及核心思想 | 任务相关性 |
|---|---|---|---|
| C1-164 | **Multi-level graph contrastive learning**，Pengpeng Shao、Jianhua Tao，Neurocomputing，2024。 [论文](https://doi.org/10.1016/j.neucom.2023.127101) | 从不同层次/空间视图组织图对比学习，关注单一表示视图难以同时表达不同层次关系的问题。 | 节点表示学习相关；具体视图定义、负样本和冻结线性协议待核。 |
| C1-165 | **ConGCL: Improving Augmentation Consistency for Graph Contrastive Learning**，Weixin Bu 等，Pattern Recognition，2024。 [论文](https://doi.org/10.1016/j.patcog.2023.110182) · [代码](https://github.com/brysonwx/ConGCL) | 作者关注随机图增强可能破坏节点语义/结构一致性；使用 context entailment 整合语义与结构属性，挖掘更可靠的一致关系。 | 节点级 GCL 直接相关；具体训练协议仍待核。 |
| C1-166 | **Multi-Scale Self-Supervised Graph Contrastive Learning With Injective Node Augmentation**，H. Zhang 等，IEEE TKDE，2024。 [论文](https://doi.org/10.1109/TKDE.2023.3278463) | 从节点增强和多尺度对比组织表示，涉及节点、子图/图层次的自监督关系。 | 节点分类相关；增强与多尺度目标的具体负样本协议待核。 |
| C1-173 | **Multi-Hop Contrastive Learning with Feature Augmentation for Node Classification（SMHCL）**，Xuxia Zeng 等，ECAI 2025 proceedings（FAIA，2026 在线出版）。 [论文](https://doi.org/10.3233/FAIA251207) | 使用多跳视图与频谱/特征增强形成多尺度对比信号，关注局部邻域不足以表达多跳关系的问题。 | 节点分类相关；是否为完全无监督预训练、是否冻结线性评价待核。 |

### A2. 多视图、跨视图和异构图方向的邻近候选

| ID | 论文与发表信息 | 作者关注的问题及核心思想 | 任务相关性 |
|---|---|---|---|
| C1-167 | **Strategy-Architecture Synergy: A Multi-View Graph Contrastive Paradigm for Consistent Representations（CAMEL）**，Shuman Zhuang 等，IJCAI，2025。 [论文](https://doi.org/10.24963/ijcai.2025/811) | 多视图图数据的视图异质性使直接把各视图当作普通增强不够合适；通过可学习架构、自适应边删除和邻域一致性目标扩展正样本。 | 多视图图节点分类/聚类；不是单一属性图的直接任务设置，但与 A/B 均相关。 |
| C1-168 | **Hierarchical Cross-View Contrastive Learning for Heterogeneous Graph（HCCH）**，Qun Zhang 等，Expert Systems with Applications，2026。 [论文](https://doi.org/10.1016/j.eswa.2025.130173) | 关注异构图多种视图间的一致性与互补性；以细粒度元路径视图和粗粒度节点类型/注意力视图组织层次化跨视图学习，并引入动态采样。 | 异构图节点表示邻近参考；元路径和异构类型假设与一般同配属性图不同。 |
| C1-169 | **Multi-View Graph Clustering via Node-Guided Contrastive Encoding（NGCE）**，Yazhou Ren 等，ICML，2025。 [论文](https://proceedings.mlr.press/v267/ren25b.html) | 关注多视图图聚类中节点特征与不同视图表示的协同，使用节点引导的表示编码整合不同视图信息。 | 多视图聚类任务；不是冻结线性节点分类方法。 |
| C1-170 | **Multi-View Graph Contrastive Clustering via Consensus Constraint（MGC4）**，Wentao Li 等，Neurocomputing，2026。 [论文](https://doi.org/10.1016/j.neucom.2026.133069) | 通过跨视图结构共识约束选择正关系，并依据跨视图图距离调整对比权重，关注不同视图中节点关系不一致的问题。 | 多视图图聚类；正样本关系组织与 B 也相关。 |
| C1-171 | **Robust Graph Contrastive Learning for Incomplete Multi-View Clustering（RGCL）**，Deyin Zhuang 等，IJCAI，2025。 [论文](https://www.ijcai.org/proceedings/2025/810) · [代码](https://github.com/DYZ163/RGCL) | 面向不完整多视图聚类，利用跨视图一致性转移补全缺失关系，并通过鲁棒对比学习处理噪声对应和潜在假负样本。 | 多视图聚类；A/B 交叉邻近参考。 |
| C1-172 | **Beyond Local Aggregation: Global Graph Contrastive Learning for Multi-View Fusion（G2CM）**，Xueyang Min 等，Neural Networks，2026。 [论文](https://doi.org/10.1016/j.neunet.2026.108714) | 关注局部聚合难以充分表达多视图全局关系的问题；结合全局拓扑与视图特定表示，并组织视图内/视图间对比关系。 | 多视图融合邻近参考；具体是否适用于单图节点分类待核。 |
| C1-174 | **Graph Contrastive Learning with Min-Max Mutual Information（GCLMI）**，Yuhua Xu 等，Information Sciences，2024。 [论文](https://www.sciencedirect.com/science/article/pii/S0020025524003786) | 从特征视图和拓扑视图之间的信息关系出发，以互信息最大化/最小化组织不同视图的表示。 | 主要为图级表示/图分类任务，作为视图关系组织参考。 |
| C1-175 | **A Multi-View Graph Contrastive Learning Framework for Deciphering Spatially Resolved Transcriptomics Data（MuCoST）**，Lei Zhang、Shu Liang、Lin Wan，Briefings in Bioinformatics，2024。 [论文](https://doi.org/10.1093/bib/bbae255) · [代码](https://github.com/tju-zl/MuCoST) | 关注空间邻近关系无法表达非局部共表达依赖的问题；融合基因表达相关性和空间位置构造共表达图、空间邻接图及扰动视图。 | 空间转录组领域；是属性关系与空间结构联合建图的邻近参考。 |
| C1-176 | **Heterogeneous Graph Contrastive Multi-View Learning（HGCML）**，Zehong Wang 等，SDM，2023。 [论文](https://doi.org/10.1137/1.9781611977554.ch17) · [代码](https://github.com/Zehong-Wang/HGCML) | 关注异构图中不同元路径视图提供的语义与结构关系；使用多视图对比及语义/结构相关的正样本构造。 | 异构图节点级学习邻近参考；需核实其负样本与下游评价设置。 |
| C1-177 | **GA-Clip: Semantic-Aware Graph Augmentation for Contrastive Learning**，S. Lu 等，IEEE ICME，2025。 [论文](https://doi.org/10.1109/ICME59968.2025.11210233) | 面向文本属性图，关注固定图构造难以充分表达文本语义、文本与拓扑融合不足的问题；使用语义感知的图增强组织对比视图。 | 文本属性图专用，属于 A 的邻近参考；增强是其核心入口。 |
| C1-194 | **SGCL: Semantic-Aware Graph Contrastive Learning with Lipschitz Graph Augmentation**，Jinhao Cui 等，IEEE ICDE，2024。 [论文](https://doi.org/10.1109/ICDE60146.2024.00235) | 关注增强过程可能扰动语义相关节点；使用 Lipschitz 常数估计节点语义相关性，并优先扰动语义不相关节点。 | 主要为图级表示和迁移任务；作为视图语义保持的邻近参考。 |
| C1-195 | **Higher-Order Semantic-Aware Adaptive Graph Contrastive Learning（HSAGCL）**，Xianxian Li 等，IJCNN，2024。 [论文](https://doi.org/10.1109/IJCNN60899.2024.10651232) | 关注局部消息传递难以表达高阶结构依赖，以及正负样本构造未考虑语义相似性；提取高阶子结构语义并以注意力分数辅助视图与样本关系构造。 | 图级分类任务；不属于直接节点级 GCL。 |

## 2. B 路线：正负样本与节点关系组织的补充候选

### B1. 节点级或与节点关系较接近的候选

| ID | 论文与发表信息 | 作者关注的问题及核心思想 | 任务相关性 |
|---|---|---|---|
| C1-192 | **Single-View Graph Contrastive Learning with Soft Neighborhood Awareness（SIGNA）**，Qingqiang Sun 等，AAAI，2025。 [论文](https://doi.org/10.1609/aaai.v39i19.34282) · [代码](https://github.com/sunisfighting/SIGNA) | 关注结构邻居与语义相似邻居不一致，以及跨视图增强的信息损失；利用邻居表示的随机扰动形成潜在正样本，并在训练过程中切换部分邻居的正/负角色。 | 节点级任务，值得后续优先纳入阅读；完整负样本池和冻结评价协议仍待核。 |
| C1-193 | **Simplified Graph Contrastive Learning Model Without Augmentation**，Yue-Na Lin 等，IEEE TKDE，2025。 [论文](https://doi.org/10.1109/TKDE.2025.3590482) | 关注图增强可能破坏语义、双分支编码器带来额外计算成本；尝试以单一 GNN 编码器和投影头构成简化对比框架。 | 节点级 GCL 候选；正负样本完整定义和冻结线性协议待后续核查。 |
| C1-178 | **Multi-Scale Contrastive Learning with Cluster-Aware Hard Sample Mining for Attributed Graph Clustering（MSCH）**，Lijuan Zhou 等，Applied Soft Computing，2026。 [论文](https://doi.org/10.1016/j.asoc.2026.114758) | 面向属性图聚类，使用高置信聚类信息构造正负关系，并对困难样本进行多尺度加权。 | 属性图聚类邻近参考；伪标签/聚类目标及类别数依赖需核。 |
| C1-179 | **Node Classification in Complex Networks Based on Multi-View Debiased Contrastive Learning（NDSCL）**，Zhe Li 等，Complex & Intelligent Systems，2024。 [论文](https://doi.org/10.1007/s40747-024-01441-z) | 关注负样本采样偏差和伪标签分布不均；通过半监督分类器生成伪标签，并据此去偏负样本选择。 | 半监督节点分类；训练使用标签和类别信息，不符合本项目无监督预训练约束，仅作关系去偏参考。 |
| C1-180 | **Generating Counterfactual Hard Negative Samples for Graph Contrastive Learning（CGC）**，Haoran Yang 等，WWW，2023。 [论文](https://doi.org/10.1145/3543507.3583499) | 关注随机负样本可能是假负样本；通过反事实机制生成与正样本相似但语义不同的困难负样本。 | 主要是图级样本对比的邻近参考，不能直接当作节点级负样本方法。 |
| C1-181 | **Generating Compressed Counterfactual Hard Negative Samples for Graph Contrastive Learning（CCGC）**，Haoran Yang 等，CAAI Transactions on Intelligence Technology，2026。 [论文](https://doi.org/10.1049/cit2.70102) | 在 CGC 的反事实困难负样本生成基础上，针对增强图存储成本增加知识蒸馏压缩模块。 | 图级 GCL 邻近参考；不是一般节点级负样本机制的直接先例。 |
| C1-182 | **Adversarial Contrastive Graph Augmentation with Counterfactual Regularization（ACGA）**，Tao Long 等，AAAI，2025。 [论文](https://doi.org/10.1609/aaai.v39i18.34101) | 关注规则式方法难以生成有意义困难负样本；通过模型化对抗增强生成正图样本和困难负图样本。 | 图级图增强邻近参考，增强是核心贡献。 |
| C1-183 | **Negative Sampling Strategy Based on Multi-Hop Neighbors for Graph Representation Learning（NSHN）**，Kaiyu Zhang 等，Expert Systems with Applications，2025。 [论文](https://doi.org/10.1016/j.eswa.2024.125688) · [代码](https://github.com/zhangkaiyu-zky/NSHN) | 面向推荐系统，使用多跳邻居构造候选负样本，并通过自适应去噪降低假负样本影响。 | 推荐系统专用；可参考多跳负样本组织，但不直接适配一般属性图节点分类。 |
| C1-184 | **Unsupervised Node Clustering via Contrastive Hard Sampling**，Hang Cui、Tarek Abdelzaher，arXiv，2024。 [论文](https://arxiv.org/abs/2409.07718) | 关注节点聚类中困难正负关系的构造；利用类别不变特征和虚拟节点形成竞争性困难样本。 | 无监督节点聚类邻近参考，不是冻结线性分类任务。 |
| C1-185 | **Semantics-Preserved Graph Siamese Representation Learning（SGSRL）**，Tianfeng Wang 等，Information Processing & Management，2023。 [论文](https://doi.org/10.1016/j.ipm.2023.103505) | 关注局部结构未参与正样本选择会产生假正样本；结合节点自身信息和局部子图结构选择正样本，并进行类别信息感知特征增强。 | 该方法是 negative-sample-free Siamese 学习，不保留传统节点级负样本；仅作正样本选择的邻近参考。 |
| C1-186 | **Hierarchical Neighbor-Enhanced Graph Contrastive Learning for Recommendation**，Hongjie Wei 等，Knowledge-Based Systems，2025。 [论文](https://doi.org/10.1016/j.knosys.2025.113263) | 关注单层邻居建模不足；结合局部/全局结构邻居表示和层次化语义邻居构造推荐对比关系。 | 推荐系统专用；作为多层邻居关系组织的邻近参考。 |
| C1-187 | **Adaptive Graph Contrastive Learning with Hard Negative Mining for Multimodal Hyperspectral and LiDAR Classification（AGCL）**，Linfeng Wu、Huiqing Wang，iScience，2026。 [论文](https://doi.org/10.1016/j.isci.2026.114914) · [代码](https://github.com/Zenro2000/AGCL/tree/main) | 结合 HSI 与 LiDAR 两种模态，进行跨模态对齐、动态图构造和困难负样本挖掘。 | 自监督预训练后进行监督微调，属于遥感多模态图邻近参考，不是冻结线性节点分类协议。 |
| C1-188 | **Graph Contrastive Learning With High-Order Relations for Hyperspectral Image Clustering（GCLHR）**，Renxiang Guan 等，IEEE TGRS，2026。 [论文](https://doi.org/10.1109/TGRS.2026.3669248) | 关注高阶正样本不足和假负样本；通过亲和矩阵、多次随机游走发现远距离正样本，并过滤疑似假负样本。 | 高光谱图聚类任务；高阶正负关系机制可作为邻近参考。 |
| C1-189 | **Spatial-Spectral Graph Contrastive Clustering With Hard Sample Mining for Hyperspectral Images（SSGCC）**，Renxiang Guan 等，IEEE TGRS，2024。 [论文](https://doi.org/10.1109/TGRS.2024.3464648) | 以空间和光谱双视图构造关系，使用空间—光谱相似度动态提高困难样本权重、降低容易样本权重。 | 高光谱聚类任务；属于 A/B 交叉的领域邻近参考。 |
| C1-190 | **Contrastive Multiview Subspace Clustering of Hyperspectral Images Based on Graph Convolutional Networks**，Renxiang Guan 等，IEEE TGRS，2024。 [论文](https://doi.org/10.1109/TGRS.2024.3370633) | 结合多视图子空间关系与图卷积表示，利用对比学习处理不同视图的关系组织。 | 高光谱多视图聚类邻近参考。 |
| C1-191 | **SeVa: Semantic Constraint-Enhanced Variational Graph Contrastive Learning for Hyperspectral Image Clustering**，A. Yang 等，IEEE TMM，2026。 [论文](https://doi.org/10.1109/TMM.2026.3705523) | 关注预定义增强可能引起语义漂移，以及变分分布匹配不一定直接提升聚类判别性；结合语义约束和变分图对比学习。 | 高光谱图聚类邻近参考。 |

### B2. 图级、聚类、推荐和其他领域的邻近候选

| ID | 论文与发表信息 | 作者关注的问题及核心思想 | 任务相关性 |
|---|---|---|---|
| C1-180 | **Generating Counterfactual Hard Negative Samples for Graph Contrastive Learning（CGC）**，Haoran Yang 等，WWW，2023。 [论文](https://doi.org/10.1145/3543507.3583499) | 关注随机负样本可能是假负样本；通过反事实机制生成与正样本相似但语义不同的困难负样本。 | 主要是图级样本对比的邻近参考，不能直接当作节点级负样本方法。 |
| C1-181 | **Generating Compressed Counterfactual Hard Negative Samples for Graph Contrastive Learning（CCGC）**，Haoran Yang 等，CAAI Transactions on Intelligence Technology，2026。 [论文](https://doi.org/10.1049/cit2.70102) | 在 CGC 的反事实困难负样本生成基础上，针对增强图存储成本增加知识蒸馏压缩模块。 | 图级 GCL 邻近参考；不是一般节点级负样本机制的直接先例。 |
| C1-182 | **Adversarial Contrastive Graph Augmentation with Counterfactual Regularization（ACGA）**，Tao Long 等，AAAI，2025。 [论文](https://doi.org/10.1609/aaai.v39i18.34101) | 关注规则式方法难以生成有意义困难负样本；通过模型化对抗增强生成正图样本和困难负图样本。 | 图级图增强邻近参考，增强是核心贡献。 |
| C1-183 | **Negative Sampling Strategy Based on Multi-Hop Neighbors for Graph Representation Learning（NSHN）**，Kaiyu Zhang 等，Expert Systems with Applications，2025。 [论文](https://doi.org/10.1016/j.eswa.2024.125688) · [代码](https://github.com/zhangkaiyu-zky/NSHN) | 面向推荐系统，使用多跳邻居构造候选负样本，并通过自适应去噪降低假负样本影响。 | 推荐系统专用；可参考多跳负样本组织，但不直接适配一般属性图节点分类。 |
| C1-184 | **Unsupervised Node Clustering via Contrastive Hard Sampling**，Hang Cui、Tarek Abdelzaher，arXiv，2024。 [论文](https://arxiv.org/abs/2409.07718) | 关注节点聚类中困难正负关系的构造；利用类别不变特征和虚拟节点形成竞争性困难样本。 | 无监督节点聚类邻近参考，不是冻结线性分类任务。 |
| C1-185 | **Semantics-Preserved Graph Siamese Representation Learning（SGSRL）**，Tianfeng Wang 等，Information Processing & Management，2023。 [论文](https://doi.org/10.1016/j.ipm.2023.103505) | 关注局部结构未参与正样本选择会产生假正样本；结合节点自身信息和局部子图结构选择正样本，并进行类别信息感知特征增强。 | 该方法是 negative-sample-free Siamese 学习，不保留传统节点级负样本；仅作正样本选择的邻近参考。 |
| C1-186 | **Hierarchical Neighbor-Enhanced Graph Contrastive Learning for Recommendation**，Hongjie Wei 等，Knowledge-Based Systems，2025。 [论文](https://doi.org/10.1016/j.knosys.2025.113263) | 关注单层邻居建模不足；结合局部/全局结构邻居表示和层次化语义邻居构造推荐对比关系。 | 推荐系统专用；作为多层邻居关系组织的邻近参考。 |
| C1-187 | **Adaptive Graph Contrastive Learning with Hard Negative Mining for Multimodal Hyperspectral and LiDAR Classification（AGCL）**，Linfeng Wu、Huiqing Wang，iScience，2026。 [论文](https://doi.org/10.1016/j.isci.2026.114914) · [代码](https://github.com/Zenro2000/AGCL/tree/main) | 结合 HSI 与 LiDAR 两种模态，进行跨模态对齐、动态图构造和困难负样本挖掘。 | 自监督预训练后进行监督微调，属于遥感多模态图邻近参考，不是冻结线性节点分类协议。 |
| C1-188 | **Graph Contrastive Learning With High-Order Relations for Hyperspectral Image Clustering（GCLHR）**，Renxiang Guan 等，IEEE TGRS，2026。 [论文](https://doi.org/10.1109/TGRS.2026.3669248) | 关注高阶正样本不足和假负样本；通过亲和矩阵、多次随机游走发现远距离正样本，并过滤疑似假负样本。 | 高光谱图聚类任务；高阶正负关系机制可作为邻近参考。 |
| C1-189 | **Spatial-Spectral Graph Contrastive Clustering With Hard Sample Mining for Hyperspectral Images（SSGCC）**，Renxiang Guan 等，IEEE TGRS，2024。 [论文](https://doi.org/10.1109/TGRS.2024.3464648) | 以空间和光谱双视图构造关系，使用空间—光谱相似度动态提高困难样本权重、降低容易样本权重。 | 高光谱聚类任务；属于 A/B 交叉的领域邻近参考。 |
| C1-190 | **Contrastive Multiview Subspace Clustering of Hyperspectral Images Based on Graph Convolutional Networks**，Renxiang Guan 等，IEEE TGRS，2024。 [论文](https://doi.org/10.1109/TGRS.2024.3370633) | 结合多视图子空间关系与图卷积表示，利用对比学习处理不同视图的关系组织。 | 高光谱多视图聚类邻近参考。 |
| C1-191 | **SeVa: Semantic Constraint-Enhanced Variational Graph Contrastive Learning for Hyperspectral Image Clustering**，A. Yang 等，IEEE TMM，2026。 [论文](https://doi.org/10.1109/TMM.2026.3705523) | 关注预定义增强可能引起语义漂移，以及变分分布匹配不一定直接提升聚类判别性；结合语义约束和变分图对比学习。 | 高光谱图聚类邻近参考。 |
| C1-196 | **Deep Multi-View Contrastive Clustering via Graph Structure Awareness（DMvCGSA）**，Lunke Fei 等，IEEE TIP，2025。 [论文](https://doi.org/10.1109/TIP.2025.3573501) | 利用 GCN 自编码器保留多视图数据间的潜在结构，结合实例级相似度引导对比和聚类级一致性对比。 | 多视图聚类任务；A/B 交叉邻近参考。 |

## 3. A/B 交叉候选

以下论文同时涉及表示/视图组织和节点关系组织，建议后续阅读时不要只把它们归入 A 或 B：

- **CAMEL（C1-167）：** 多视图结构适配 + 邻域一致性正样本扩展。
- **HCCH（C1-168）：** 细/粗粒度异构视图 + 动态样本组织。
- **MGC4（C1-170）：** 多视图结构共识 + 正样本关系和权重。
- **RGCL（C1-171）：** 不完整视图表示 + 假负样本/噪声对应处理。
- **G2CM（C1-172）：** 全局/视图特定表示 + 视图内外正负关系。
- **HGCML（C1-176）：** 元路径多视图 + 语义/结构正样本采样。
- **MSCH（C1-178）：** 属性图多尺度表示 + 聚类引导的正负和困难样本。
- **AGCL（C1-187）：** 跨模态表示对齐 + 困难负样本挖掘。
- **GCLHR（C1-188）：** 高阶关系表示 + 远距离正样本和假负样本过滤。
- **SSGCC（C1-189）：** 空间/光谱双视图 + 困难样本加权。
- **DMvCGSA（C1-196）：** 视图特定表示 + 实例级/聚类级对比。

这只是候选标记，不代表这些方法的交叉机制已经完成比较。

## 4. 已收录、此次不重复登记的相关论文

本轮搜索还重新命中了不少已经在仓库中的工作。为避免重复，不新增条目：

- **A 路线已有记录：** MUL、ASP 2023/2025、FB-GCL、GCL-JAM、LAGraph、LCN、LLNCL（C1-060）、MHVGCL（C1-061）、LS-GCL（C1-109）、DNGCL（C1-117）、SP-AGCL（C1-138）、FDAGCL（C1-125）等。
- **B 路线已有记录：** GPS（C1-011）、AUGCL（C1-018）、GRAIL（C1-062）、Node Similarity（C1-072）、FD4GCL（C1-108）、CGDS（C1-110）、NegAmplify（C1-106）、HiTCo-GCL（C1-104）、GRAPE（C1-014）、HNGCL（C1-154）、GraphTP（C1-155）、LocWGCL（C1-156）、PMGCL（C1-157）、MTGCL（C1-163）等。
- **其他已收录邻近工作：** AFECL（C1-046）、NCLA（C1-008）等。

另有部分搜索结果因与此前明确排除的传播—对比协同方向重叠，未纳入本轮候选清单；不借此重新开启该方向。

## 5. 本轮搜索覆盖与仍待补充的文献范围

### 已扩展的研究脉络

- A：多层次视图、增强一致性、单图/多视图表示、异构图、空间/多模态视图、图级和聚类级视图交互。
- B：单视图邻域正负角色、无增强对比、假负样本去偏、反事实困难负样本、负样本数量/难度、聚类引导样本、推荐中的多跳负样本、高阶正样本。
- A/B：多视图共识正样本、跨视图假负样本处理、空间—属性/光谱—结构联合样本关系。

### 目前仍缺少覆盖的部分

1. **一般同配属性图上的直接节点级 GCL 仍然是主要缺口。** 新增文献中相当一部分来自多视图聚类、异构图、遥感、空间转录组和推荐系统，不能直接替代一般同配属性图方法。
2. **A 路线需要继续补充不以随机图增强为核心的表示组织工作。** 当前新发现的若干多视图方法仍以增强、图构造或聚类目标为主要贡献。
3. **B 路线需要继续寻找不依赖真实标签、类别数或伪标签的节点级正负关系组织方法。** NDSCL、MSCH 等部分工作依赖半监督/聚类信息；图级反事实方法也不能直接替代节点级负样本机制。
4. **A/B 交叉的直接任务匹配证据仍有限。** 已发现不少交叉方法，但其任务多为异构图、多视图聚类或多模态领域，后续需要进一步寻找一般属性图上的节点级工作。

以上是文献覆盖情况，不是创新空白判断，也不表示某条路线已饱和。

## 6. 本轮证据边界与后续阅读入口

- 本轮只根据出版社/会议页面、摘要、公开算法简介和题录信息建立候选；没有系统阅读所有全文，没有检查所有官方代码。
- 除题录与摘要可确认的作者问题和机制外，未核实的负样本定义、真实标签/类别数依赖、预训练协议、冻结线性评价均标记为待核。
- 本轮没有进行方法比较、创新性筛选或方向去留决策。
- 后续可由用户从新增清单中选择感兴趣的论文，再决定是否深入阅读。

