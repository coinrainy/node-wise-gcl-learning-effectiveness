# W005-E 去重研究资产索引

日期：2026-11-29  
所属分支：`phase2/w005-open-gcl`  
状态：**E分支去重资产索引完成。** 本文件是资产导航与证据状态索引，不是新的论文综述、方法分类、E方向综合或项目合规基线清单。

## 1. 索引口径与资料边界

本索引以论文/研究资产身份为单位，不以文件名、方法缩写或README条目数代替论文数量。每项只记录唯一入口、正式题名/可核实身份、简要研究内容及证据状态/必要边界。详细公式、训练路径、梯度分析、作者表格和未解决问题仍以对应单篇文档为准。

资料来源只限于：
- E分支当前66份单篇方法文档及其明确指向的论文原文、作者公开代码、配置和作者实验；
- B/F当前单篇方法文档中被E README明确复用的交叉资产；
- 阶段0允许的正式论文、预印本和作者来源。

**严格隔离：** 不使用W001–W004历史研究、Suitable项目实验、main的`SHARED_METHOD_DEVELOPMENT.md`整体内容或旧integrated-review报告作为证据、研究解释或判断依据。E单篇文档中若有历史报告复用、Suitable结果或旧研究结论，只把可与原论文/作者来源明确分离的内容用于索引；无法分离的部分不采用。特别是CSGCL、ASP相关方法、H²CL、gCooL等文档中标记为历史复用的内容，不据此升级证据状态。

证据状态简写：
- **原文核心已核**：论文核心方法/公式/实验已核；代码若未核会明确注明。
- **原文与作者代码静态核查**：已查看论文和作者主要代码路径，未运行，不称复现。
- **部分已核**：只有摘要、引言、预览、片段、有限公式或有限代码证据。
- **邻近/跨领域/非GCL**：保留研究关联，但不将其等同于普通图无监督节点级GCL。
- **身份/正式题名未完全确认**：使用现有文档能支持的论文标识，不自行补造正式题名。

## 2. E分支本地单篇资产

E分支README登记66份本地方法文档，其中64份为图相关资产、2份为跨领域参考。以下66份文件各保留一个本地入口；同一论文在其他B/F分支出现时，归属关系另见第3节，不重复计为新的论文。

| 唯一入口 | 正式题名/论文身份 | 简要研究内容 | 证据状态与必要备注 |
|---|---|---|---|
| [AMPGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/AMPGCL.md) | Learning from Feature and Global Topology: Adaptive Multi-View Parallel Graph Contrastive Learning | 以原图局部/高阶结构和属性图构造多路节点表示，联合三项节点实例对比，并用辅助目标约束属性与结构邻居重叠。 | 2024正式全文核心公式、消融及固定作者代码已静态核查，未运行；代码分母、辅助MSE广播和评价流程与论文描述存在差异。 |
| [ASP_2023](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/ASP_2023.md) | Attribute and Structure Preserving Graph Contrastive Learning | 分别学习属性保持与结构保持表示，并以模块内节点对比和跨模块比较共同训练；最终读出由作者代码确定。 | AAAI 2023正式全文、作者代码和主要消融已核，未运行；论文图类型选择和实际读出/随机性细节需保留边界。 |
| [ASP_adaptive](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/ASP_adaptive.md) | Unifying Attribute and Structure Preservation for Enhanced Graph Contrastive Learning | 在属性/结构两类表示上进行节点自适应组合，并把固定高阶结构发展为多尺度结构聚合，分别训练模块内对比目标。 | 2025正式文本镜像主文及固定作者主要代码已核；未重新取得出版社PDF精确图像和完整消融，公开评价脚本存在语法问题，未运行。 |
| [AUAR](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/AUAR.md) | Towards Alignment-Uniformity Aware Representation in Graph Contrastive Learning | 以图掩码卷积和自适应图信号滤波形成两路节点表示，联合节点—节点、节点—聚类中心的alignment/uniformity目标。 | WSDM 2024主文、核心公式和作者实验已核；补充材料及可确认作者实现未取得，聚类数和目标细节边界见单篇文档。 |
| [Bayes_MIL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/Bayes_MIL.md) | A New Probabilistic Perspective on Attention-Based Multiple Instance Learning for Whole Slide Images | 为整张病理切片中的实例attention建立概率分布，并分解模型与数据不确定性；属于跨领域多实例学习，不是GCL。 | ICLR 2023正式全文核心公式和消融已核；代码未核，不能把图节点群体直接等同于图像patch bag。 |
| [CAG](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CAG.md) | Community-Driven Contrastive Learning: Enhancing Global Representation in Graph Neural Networks | 以社区结构和MCTS引导的社区子图探索器提取代表性稠密子图，再通过对比学习增强全局图特征。 | IEEE正式摘要与引言级信息已核；全文公式、损失对象、完整实验和作者代码未取得。 |
| [CAGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CAGCL.md) | A Community-Aware Graph Contrastive Learning Model for Social Bot Detection | 先发现潜在社区，再以社区增强和社区感知对比组织同社区正关系、异社区负关系。 | CIKM 2025正式目录摘要及作者代码静态核查；全文未取得、代码未运行；任务为有监督社交机器人检测，类别数边界需保留。 |
| [CAMEL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CAMEL.md) | Strategy-Architecture Synergy: A Multi-View Graph Contrastive Paradigm for Consistent Representations | 面向原生多视图图，利用各视图自己的邻居关系组织跨视图节点比较，并联合优化共享编码器。 | IJCAI 2025主文核心公式、Fig.4和Table 1已核；附录、作者代码及最终融合/冻结读出细节未取得，主文任务为半监督节点分类。 |
| [CAP](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CAP.md) | An Efficient Community-Aware Pre-training Method for Graph Neural Networks | 先在每个社区中选择代表性子图，再用其中真实节点形成节点级正样本、其他社区节点形成负样本。 | 作者预印本全文核心机制、算法和消融已核；最终发表版与预印本差异及作者代码未核；下游为监督微调而非严格冻结线性评价。 |
| [CCCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CCCL.md) | Cross-level Graph Contrastive Learning for Community Value Prediction | 构造节点级图视图和粗化社区图视图，跨层对比学习服务于社区价值预测。 | 正式出版摘要、引言和方法章节概述已核；完整公式、算法和作者代码未取得；下游是社区级价值预测，不是节点分类。 |
| [CDLG](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CDLG.md) | Contrastive Disentangled Learning on Graph for Node Classification | 将节点表示拆成多个通道，分别进行同节点跨视图判别和跨通道独立性判别。 | arXiv v1核心方法、作者实验和固定代码已静态核查，未运行；正式出版社PDF未单独取得，公开代码的通道负项累加与论文目标存在差异。 |
| [CGKS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CGKS.md) | Contrastive Cross-scale Graph Knowledge Synergy | 建立图金字塔和拓扑感知粗化图，在不同粗尺度图之间组织成对对比学习。 | KDD 2023正式摘要及作者/机构页面已核；全文、具体损失、任务单位和作者实现未取得。 |
| [CL_GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CL_GCL.md) | CL-GCL（ICML 2026，PMLR 306:73611–73630；现有单篇文档未给出可核实的完整正式题名） | 公开同名实现以社区为anchor，对所属多个节点成员进行正向学习，并以其他社区作为负向对象；不是普通节点实例InfoNCE。 | 正式发表摘要已核；公开同名代码静态检查但未确认其为作者最终实现，论文全文和作者实验未取得，不能把代码行为反推为论文事实。 |
| [CL_OND](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CL_OND.md) | A Contrastive Learning Strategy for Optimizing Node Non-alignment in Dynamic Community Detection | 把相邻时间快照作为观察，以节点及邻居构成多正关系，非邻居真实节点参与负向比较。 | Neurocomputing 2025正式全文公式和主要消融已核；未找到可确认作者代码；动态社区检测、类别数和冻结线性评价边界不符合普通静态图设置。 |
| [CSGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CSGCL.md) | CSGCL（IJCAI 2023；arXiv:2305.04658） | 固定社区强度影响边和特征观察构造，并在节点对比logit中调整候选节点的相对权重；社区本身不是独立学习对象。 | 固定作者训练、损失和评价代码已静态核查，未运行；本轮未重新取得论文正文和消融，不使用旧历史报告中的相关结论。 |
| [CTAug](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CTAug.md) | Graph Contrastive Learning with Cohesive Subgraph Awareness | 用k-core/k-truss凝聚结构重要性调整图增强，节点级路径仍使用GRACE式跨视图实例对比。 | WWW 2024作者稿全文及固定节点代码已核，未运行；公开GRACE路径存在uniform采样绕过凝聚权重的实现差异，评价有测试选择边界。 |
| [Community_CL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/Community_CL.md) | An Enhanced Community Detection Algorithm Based on Contrastive Learning | 联合节点表示对比与社区成员分配向量对比，并通过图自编码器生成增强图。 | Entropy 2023正式全文核心公式、算法和实验已核；作者代码未取得；社区头维度使用真实类别数，任务为社区检测。 |
| [CueGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CueGCL.md) | CueGCL: Cluster-aware Personalized Self-Training for Unsupervised Graph Contrastive Learning（v2；v1题名不同） | 以medoid伪监督和聚类空间对齐引导节点级对比，联合学习节点表示与群体划分。 | 仅核arXiv v1/v2元数据、v2架构图及部分二手机制说明；v2全文和作者代码未取得，不能把未核公式写成作者原式。 |
| [DCL_GFD](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/DCL_GFD.md) | Dynamic Neighborhood Modeling via Node-Subgraph Contrastive Learning for Graph-Based Fraud Detection | 以节点—子图比较估计节点倾向，再据此调整邻居信息聚合，并结合部分标签学习欺诈检测。 | AAAI 2025正式全文公式和实验已核；未找到可确认作者代码；属于部分监督欺诈检测，不是无监督节点级GCL。 |
| [DCMSL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/DCMSL.md) | Dual influenced community strength-boosted multi-scale graph contrastive learning | 将节点级实例对比与社区级对比联合训练，社区池化表示可微并向成员回传梯度；社区强度还影响观察构造和节点负项。 | 出版社预览及固定作者端到端代码已核；全文公式、作者数值消融和预计算来源未取得；F为W005主入口，E为补充文档。 |
| [DGCL_graph](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/DGCL_graph.md) | Disentangled Contrastive Learning on Graphs（图级方法） | 在图级表示上学习多个潜在因素，并根据图实例对比证据调整因素贡献；不是节点级GCL。 | NeurIPS 2021正式全文和作者消融已核；未找到可确认作者实现；负对象是其他图实例，不能计为节点级负样本方法。 |
| [DGD](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/DGD.md) | When decoupled GCN meets group discrimination: A special graph contrastive learning framework | 以解耦特征编码、多跳结构观察和部分腐化负组进行group discrimination。 | 出版社摘要、引言和方法章节结构片段已核；完整公式、实验表和作者代码未取得；摘要中的负组不能擅自解释为其他真实节点负样本。 |
| [DKGCCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/DKGCCL.md) | DKGCCL（AAAI 2026，DOI 10.1609/aaai.v40i17.38476） | 以节点核和群体核组织双粒度关系比较，群体结构决定成员贡献；另包含传播表示蒸馏与快速推理路径。 | AAAI 2026论文、扩展附录和同配图作者代码已静态核查，未运行；没有传统节点实例对比目标，社区数量/测试选择边界见单篇文档。 |
| [DPCAC](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/DPCAC.md) | Effective multi-scale graph contrastive learning via dual-perspective clustering and adaptive contrast | 结合两种聚类分配、节点实例对比和节点—社区目标，并按训练进程调整社区目标的作用。 | 出版社预览和固定作者节点分类代码已核；全文方法与作者消融未取得；聚类分配、损失和读出需以单篇文档的部分核查边界为准，E为主入口。 |
| [FCGL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/FCGL.md) | Fuzzy Contrastive Graph Learning for Overlapping Community Detection | 以模糊成员矩阵表达节点对多个社区的连续归属，并用成员关系参与对比学习。 | 正式摘要、引言和框架片段已核；全文公式、完整实验和作者代码未取得；任务为重叠社区检测。 |
| [FOSSIL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/FOSSIL.md) | A Fused Gromov-Wasserstein Approach to Subgraph Contrastive Learning | 对重叠采样子图联合匹配成员特征与内部结构，并将子图对比与节点级实例对比共同训练。 | TMLR 2025正式全文核心及固定作者代码已静态核查，未运行；论文与代码的OT、融合门控和更新路径存在差异。 |
| [GCLPS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/GCLPS.md) | Semantic Enhancement in Graph Contrastive Learning by Combining Topology and Features | 结合拓扑邻居和特征子图关系筛选语义正样本，剩余节点对承担负向比较。 | 出版社摘要和方法片段已核；完整公式、损失分母、作者代码及冻结读出未取得。 |
| [GCL_CCSE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/GCL_CCSE.md) | Empowering Graph Contrastive Learning with Consolidated Community and Subgraph Essentials | 将社区发现与子图辅助模型结合，使用社区级和子图级对象补充节点级学习。 | 官方会议目录、作者主页及二手摘要级描述已核；IEEE全文、公式和可确认作者代码未取得，不能确定实际正负对象。 |
| [GGD](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/GGD.md) | Rethinking and Scaling Up Graph Contrastive Learning: An Extremely Efficient Approach with Group Discrimination | 将原始图样本组与特征置换形成的腐化样本组进行二元判别，学习的是来源组区分而非真实节点之间的实例对比。 | NeurIPS 2022正式全文和作者官方代码已静态核查，未运行；负对象是腐化样本，不是其他真实节点表示。 |
| [GLPACO](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/GLPACO.md) | Global and local perspective adaptive collaborative optimisation for graph contrastive learning | 通过多通道子图扰动形成节点表示，结合局部细粒度特征与全局模式，并自适应校准多个学习目标。 | 出版社摘要与元数据已核；正文、损失公式、负样本池、真实类别数边界和作者代码未取得。 |
| [GSC](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/GSC.md) | Generative Subgraph Contrast for Self-Supervised Graph Representation Learning | 围绕中心节点采样可重叠子图，以原始/生成子图间的节点特征和内部结构匹配构成子图对比。 | ECCV 2022正式全文和固定作者转导代码已静态核查，未运行；负对象是子图而非传统全图真实节点实例负样本。 |
| [GraphAD_CMCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/GraphAD_CMCL.md) | Community-aware Multi-granularity Contrastive Learning for Graph Anomaly Detection | 联合节点—社区和节点—全图摘要等多粒度目标，并以合成异常作为负向对象。 | 正式摘要、Highlights、引言及方法章节结构已核；完整损失公式、附录和作者代码未取得；任务为图异常检测。 |
| [H2CL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/H2CL.md) | Heterogeneity-Aware Hypergraph Contrastive Learning for Robust Representation Learning | 在超图中联合节点、超边和成员关系学习，并按成员差异调整群体表示贡献。 | ICML 2026正式摘要及固定作者代码关键路径已核；完整论文公式、理论和作者消融未取得；超图任务，不等同普通图。 |
| [HCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/HCL.md) | Improving Graph Representation with Hierarchical Contrastive Learning | 通过层次池化形成多个尺度，并在各尺度进行节点—图级摘要判别，负对象来自属性腐化图。 | ISWC 2022正式全文和作者消融已核；未找到可确认作者代码；腐化节点/摘要负对象不同于传统真实节点实例负样本。 |
| [HPoolGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/HPoolGCL.md) | Augmentation-Free Cross-Granularity Graph Contrastive Learning With Hierarchical Pooling | 通过层次池化保留不同尺度的真实节点子集，并让保留节点与被舍弃节点承担不同粒度的比较任务。 | 正式全文和公开训练/损失/读出代码已核；公开实现缺失自定义池化文件，评分梯度与论文实现对应关系未确认。 |
| [HomoGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/HomoGCL.md) | HomoGCL（KDD 2023；arXiv:2306.09614） | 在线聚类形成软群体关系，用其调整邻居正样本质量和节点对比中的负样本参与，并加入原图关系辅助目标。 | 论文核心机制、固定作者节点代码及主要结果已核，未运行；实际负样本排除邻居，不能称完整保留原始GRACE负样本集合。 |
| [IGCL_CS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/IGCL_CS.md) | Improving Graph Contrastive Learning with Community Structure | 用固定图分区构造群体表示，结合成员一致性和群体间关系学习，群体比较在该方法中承担主要训练单位。 | UAI 2025正式论文和中型同配图作者代码路径已核，未运行；无传统其他真实节点实例负样本，代码存在EMA方向、损失广播和评价边界问题。 |
| [InfoMotif](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/InfoMotif.md) | Beyond Localized Graph Neural Networks: An Attributed Motif Regularization Framework | 按motif类型聚合局部成员形成结构摘要，并用真实/属性腐化结构判别学习motif表示。 | KAIS 2022期刊全文及ICDM 2020作者代码已静态核查；属于半监督节点分类，使用真实类别数和腐化负对象，不是无监督节点实例GCL。 |
| [Injective_MultiScale_GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/Injective_MultiScale_GCL.md) | Multi-Scale Self-Supervised Graph Contrastive Learning With Injective Node Augmentation | 以injective节点增强形成子图、节点和图等多个粒度的观察，并设计多粒度对比目标。 | IEEE正式摘要级证据；全文、精确目标、负样本池和作者代码未取得；E为主入口，F/MS_CIA.md为同论文补充记录。 |
| [LCN](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/LCN.md) | Layer-wise Contrastive Network for Unsupervised Graph Representation Learning | 把同一编码器不同层的节点表示作为观察，进行跨层节点实例对比，并以最深层节点表示作为最终读出。 | Neurocomputing 2026正式全文、作者普通/Wide训练和读出代码已静态核查，未运行；E为主入口，B/F为补充实现和负样本分析。 |
| [LS_GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/LS_GCL.md) | Local Structure-aware Graph Contrastive Representation Learning | 围绕每个节点联合比较局部子图中心、局部成员摘要和全图节点表示，形成三种节点/群体关系任务。 | arXiv v1全文和作者消融已核；正式出版全文及作者代码未取得，margin目标方向和冻结读出仍有疑点。 |
| [M3SGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/M3SGCL.md) | Multi-Scale Sub-graph View Generation and Siamese Contrastive Learning for Graph Representations | 从原图生成多尺度子图观察，以online/target Siamese网络和多路径子图对比组织节点表示学习。 | 正式题录、摘要、Highlights和部分章节片段已核；全文公式、完整实验表和作者代码未取得，实际负样本单位不明。 |
| [MCGRL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MCGRL.md) | Multi-topology contrastive graph representation learning | 在多种拓扑视图间联合节点实例对比、跨拓扑群体匹配和局部节点表示学习。 | 2026正式全文核心公式和作者实验已核；未找到可确认作者代码；预训练聚类使用真实类别数，读出融合细节待核。 |
| [MEDC](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MEDC.md) | Community-Enhanced Contrastive Siamese Networks for Graph Representation Learning | 在Siamese节点对比框架中加入深度聚类层，以群体结构指导节点正负样本选择。 | Springer正式摘要和参考文献表已核；章节正文、完整公式和作者代码未取得。 |
| [MGDRL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MGDRL.md) | Multi-view Graph Disentanglement via Joint Contrastive Optimization | 用多个表示视图、模糊成员权重和ego-subgraph表示，联合节点—子图与子图—子图对比。 | ICLR 2026匿名审稿稿的主要方法、损失和实验设置已核；未找到作者代码，稿件状态非正式接收版本，子图关系定义有待澄清。 |
| [MLGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MLGCL.md) | Multi-level graph contrastive learning | 同时在原图与特征k近邻图上进行节点级实例对比，并加入图级摘要与腐化图目标。 | arXiv v1全文及期刊正式题录/摘要已核；未找到可确认作者代码；保留真实节点负样本，图级负对象另为腐化图。 |
| [MSSGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MSSGCL.md) | Multi-Scale Subgraph Contrastive Learning | 为图级表示构造global与local子图观察，分别学习global-global、global-local和local-local关系。 | IJCAI 2023正式全文和作者实验已核；未找到可确认作者代码；是图级表示学习，不是节点级直接方法。 |
| [MTGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MTGCL.md) | Multi-scale tree-guided contrastive learning for structure-aware graph representation | 在树状局部结构视图上进行节点关系比较，并与跨视图节点实例对比共同训练。 | 2026正式全文核心公式和作者实验已核；未找到可确认作者代码；论文保留真实节点负样本，但局部树边定义和最终读出细节仍有缺口。 |
| [MUSE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MUSE.md) | Multi-View Contrastive Learning for Heterophilic Graphs via Information Reconstruction | 分别学习属性、结构及融合表示，并对三个表示空间进行节点实例对比，再以节点自适应控制器形成最终融合表示。 | arXiv v1全文核心公式和作者实验已核；正式ACM版本差异及作者代码未核；主要研究异配图，不能直接外推同配图优势。 |
| [Mazi](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/Mazi.md) | Joint Learning of Hierarchical Community Structure and Node Representations | 交替优化节点表示与嵌套社区层次，让细层节点和其上一级社区表示相互影响。 | ECML-PKDD 2022正式全文、算法和作者实验已核；未找到可确认作者实现；不是GCL，且不使用属性特征。 |
| [N2N](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/N2N.md) | Self-Supervised Node Representation Learning via Node-to-Neighbourhood Alignment（TPAMI 2024；前身CVPR 2022） | 把节点表示与其邻域聚合表示对齐，并以其他真实节点表示作为负向比较对象。 | 会议/期刊论文核心及公开旧URL代码已核；未取得期刊完整复现代码；公开实现用真实类别数确定预训练输出维度，不符合无类别数约束。 |
| [NCLA](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/NCLA.md) | Neighbor Contrastive Learning on Learnable Graph Augmentation | 在多头GAT表示间，将同一节点和真实邻居作为正关系，其他非邻居真实节点作为负向对象。 | AAAI 2023正式全文、固定作者代码和主要消融已核，未运行；邻居仍在分母但转为正关系，故原始实例负关系并非完整不变。 |
| [PASCAL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/PASCAL.md) | Subgraph Adaptive Structure-Aware Graph Contrastive Learning | 将中心节点周围motif实例的成员表示聚合为结构上下文，再以GRACE式节点实例对比学习。 | 2022正式全文和作者实验已核；未找到可确认作者代码；论文明确保留其他真实节点负样本，实际冻结和选参协议待核。 |
| [QARe](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/QARe.md) | Contrasting Quadratic Assignments for Set-Based Representation Learning | 在视觉实例对比之外，以集合内部相似结构的二次分配约束两个观察集合；不是图学习方法。 | ECCV 2022正式全文和SimCLR作者代码路径已静态核查，未运行；跨领域视觉参考，不能作为GCL实证。 |
| [ROSEN](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/ROSEN.md) | Graph Contrastive Learning Reimagined: Exploring Universality | 在每个ego-network内整体推断成员亲和关系，再将其用于局部正负关系组织和节点对比。 | WWW 2024正式全文、核心公式和消融已核；未找到可确认作者代码；作者搜索局部块数时使用真实类别数上界，实例对比目标也被局部关系改变。 |
| [S3_CL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/S3_CL.md) | Eliciting Structural and Semantic Global Knowledge in Unsupervised Graph Contrastive Learning | 联合多跳结构节点对比和节点—原型语义对比，并用DPMM伪原型关系组织真实节点负样本。 | AAAI 2023正式全文和作者公开代码已核；未运行；公开main脚本未实现论文完整DPMM、多尺度和负样本筛选路径。 |
| [SAMCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/SAMCL.md) | Subgraph-Aligned Multi-View Contrastive Learning for Graph Anomaly Detection | 对齐不同视图的局部子图，并结合节点—子图判别和特征重建进行图异常检测。 | TNNLS 2025摘要及论文链接代码静态检查已核；全文公式和消融未取得；重建任务与子图负对象均不同于普通节点实例GCL。 |
| [SLGGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/SLGGCL.md) | Simultaneously local and global contrastive learning of graph representations | 构造局部子图和全局扩散观察，并联合local-local与local-global互信息目标。 | 出版社摘要、Highlights、引言及章节摘要已核；完整公式、实验表和作者代码未取得。 |
| [SMDGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/SMDGCL.md) | 基于样本语义匹配的解耦图对比学习方法 | 将节点表示分解为多个子空间，以共享的语义匹配关系矩阵组织各通道正负节点对比。 | 《软件学报》2026正式全文和主要消融已核；未找到可确认作者代码；部分真实节点关系由负样本转为正样本，不等于保留原始实例负关系不变。 |
| [SPGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/SPGCL.md) | Revisiting Positive Samples in Graph Contrastive Learning: From the Perspective of Message Passing | 分析消息传递造成的正样本预对齐，并依据特征维度信息量组织低能量特征引导的邻居正关系。 | ICML 2026正式全文和作者同配图代码已静态核查，未运行；公开仓库仍标记核心实现待发布，代码评价协议与论文附录有差异。 |
| [SR_SPG](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/SR_SPG.md) | Contrastive Graph Clustering with Structure-Robust Learning and Stable Prototype Guidance | 结合节点自适应特征门控与时间平滑的原型指导，稳定图聚类中的成员分配。 | 出版社预览、PubMed摘要和机构介绍已核；完整公式、更新日程、消融和作者代码未取得。 |
| [SUBG_CON](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/SUBG_CON.md) | Sub-graph Contrast for Scalable Self-Supervised Graph Representation Learning | 以PPR为中心采样可重叠子图，比较中心节点与子图成员摘要，并以其他中心的子图摘要作为负对象。 | ICDM 2020正式论文和固定Planetoid作者代码已静态核查，未运行；负对象是子图摘要，不是传统全图真实节点实例负样本。E为主入口，F为补充。 |
| [Str_GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/Str_GCL.md) | Structural Commonsense Driven Graph Contrastive Learning | 保留普通节点级实例对比，另用结构规则表示和统计匹配目标辅助训练最终节点表示。 | WWW 2025正式全文、作者消融和固定代码已静态核查，未运行；E为主入口，F补充代码分析；统计匹配不等于逐节点对应。 |
| [StructComp](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/StructComp.md) | Substituting propagation with structural compression in training graph contrastive learning | 用社区压缩图替代训练阶段的节点级消息传播，并把节点级对比训练对象改为社区级对象。 | ICLR 2024正式全文和固定GRACE代码已静态核查，未运行；训练阶段不保留传统真实节点实例负样本池。 |
| [TriCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/TriCL.md) | I'm Me, We're Us, and I'm Us: Tri-directional Contrastive Learning on Hypergraphs | 在超图中联合节点级、超边级和成员关系三类对比任务，并以共享编码器共同更新节点和群体表示。 | AAAI 2023正式全文、作者主训练/编码/损失/冻结评价代码已静态核查，未运行；原生超图任务，不能直接等同普通图。 |
| [gCooL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/gCooL.md) | Graph Communal Contrastive Learning | 在节点实例对比之外，联合学习社区分配和节点—社区比较，使同一群体成员共同参与群体目标。 | WWW 2022正式论文核心和固定作者代码已核，未运行；B为W005唯一主入口，E为补充；论文正式题名按出版记录登记。 |

## 3. 跨分支重复文档与唯一主入口

身份核对R2/R4已确认，E本地资产中有7项与其他分支的文档指向同一篇论文。它们仍是E当前单篇资产，但不得跨分支重复计数。

| 论文 | W005唯一主入口 | E分支记录的角色 |
|---|---|---|
| *Layer-wise Contrastive Network for Unsupervised Graph Representation Learning*（LCN） | E/LCN.md | B、F均有同论文文档；E为主入口，B补充负样本分析，F补充Wide实现分析。 |
| *Graph Communal Contrastive Learning*（gCooL） | B/gCooL.md | E/gCooL.md为补充；正式论文题名按WWW 2022出版记录登记。 |
| *Contrastive Disentangled Learning on Graph for Node Classification*（CDLG） | E/CDLG.md | F/CDLG.md为补充；正式出版社PDF未单独取得的证据边界保留。 |
| *Dual influenced community strength-boosted multi-scale graph contrastive learning*（DCMSL） | F/DCMSL.md | E/DCMSL.md为补充；正式全文和作者消融缺口不能通过合并两份部分文档而升级。 |
| *Str-GCL: Structural Commonsense Driven Graph Contrastive Learning* | E/Str_GCL.md | F/Str_GCL.md为补充实现分析。 |
| *Sub-graph Contrast for Scalable Self-Supervised Graph Representation Learning*（SUBG-CON） | E/SUBG_CON.md | F/SubG_Con.md为补充；同一论文，不按文件名差异重复计数。 |
| *Multi-Scale Self-Supervised Graph Contrastive Learning With Injective Node Augmentation* | E/Injective_MultiScale_GCL.md | F/MS_CIA.md为同论文补充记录；两份均为摘要级证据，不因重复出现而升级。 |

其他跨分支归属按已完成的R2/R3/R4身份核对结果处理：
- DPCAC、NCLA：E为主入口，B README中的链接是共享引用；
- IGCL-CS、S3-CL：E为主入口，F README中的链接是共享引用；
- LCN、CDLG、Str-GCL、SUBG-CON：E为主入口；
- DCMSL、gCooL：分别以F、B为主入口；
- 不要把UGCL（IJCAI 2025）与UGCL（ICDM 2022）按缩写合并；E目录没有独立UGCL主文档。

本轮不修改B/E/F源分支文件，不删除、移动或合并任何重复文档。保留补充文档是为了保留不同的原文核查范围、代码路径和分析记录；唯一主入口用于后续查找和计数。

## 4. E README中的跨分支复用与线索

### 4.1 当前B/F单篇资产引用

E README还明确复用以下当前W005单篇资产。这些是跨分支参考，不属于E的66份本地文件，也不增加E论文计数。

| 来源分支 | 资产 | W005主入口及用途 |
|---|---|---|
| F | [G-Zoom](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/G_Zoom.md) | F主入口；多粒度节点/邻域/采样子图学习的参考。E README说明其不同粒度任务使用的负对象并不相同。 |
| F | [MERIT](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MERIT.md) | F主入口；跨网络/跨视图节点级对比参考，保留真实异节点负样本；代码与论文目标及评价协议的差异见F单篇文档。 |
| F | [FB-GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/FB_GCL.md) | F单篇资产；作为不同表示来源共同学习的参考。 |
| F | [H/Z project asset](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/HZ_project_asset.md) | F项目资产；不是独立论文计数项。 |
| F | [STAR](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/STAR.md) | F单篇资产；E README将其作为集合/少样本评价边界的补充参考。 |
| B | [HiTCo-GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/HiTCo_GCL.md) | B主入口；用于区分拓扑重要性和困难负样本。 |
| B | [HSAN](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/HSAN.md) | B主入口；深度图聚类/困难样本相关参考，任务和监督边界见B单篇文档。 |
| F/B补充 | [UGCL 2025](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/UGCL_IJCAI2025.md) | F为主入口，B/UGCL.md为补充；不与ICDM 2022同缩写论文混淆。 |
| B | [ProGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/ProGCL.md) | B主入口；负样本可靠性和困难度联合处理的参考。 |
| B | [B²-Sampling](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/B2_Sampling.md) | B主入口；负样本采样和关系标记的参考。 |

上述资产仍以各自分支的单篇文档为准；本索引不复制其方法分析，也不据此形成跨方向综合结论。

### 4.2 摘要级外部线索

| 线索 | 当前可确认内容 | 证据边界 |
|---|---|---|
| UAMIPL（Neurocomputing 2026） | E README记录其使用global Bayesian uncertainty与local evidential uncertainty校准attention。 | 仅摘要级线索；弱监督multi-instance partial-label任务，全文/代码未核，不计入E本地66份文档。 |
| E2-MIL（Medical Image Analysis 2024） | E README记录其使用instance-level uncertainty过滤attention产生的噪声伪标签。 | 摘要/Highlights级线索；WSI监督任务，未建立E单篇方法文档，不计入E本地66份文档。 |

### 4.3 按阶段0隔离的旧历史引用

E README还引用了HEATS、GPS、ASFS及GL-GCL等旧报告/历史研究资料。阶段1不得通过这些引用间接使用W001–W004、Suitable或旧integrated-review结论，因此本索引不采纳这些历史报告中的机制解释、作者实验映射或项目判断。若未来确需研究其中某篇论文，应重新以论文原文和作者来源建立独立证据，不从旧报告继承结论。

## 5. 数量校正与使用边界

E分支当前资产数量按以下口径登记：
- E本地方法文档：**66份**；
- 其中图相关资产：64份；
- 跨领域参考：2份（Bayes-MIL、QARe）；
- E README显式列出的跨分支复用入口：3项（G-Zoom、GL-GCL历史机制报告、MERIT）；其中G-Zoom和MERIT是当前F单篇资产，GL-GCL旧历史报告按阶段0隔离；
- E本地66份中，有7项在B/F也存在同论文文档；它们仍只按论文身份计一次，不额外增加E数量；
- 另有B/F叙述性引用及2项摘要级外部线索，不计入E本地文档数。

**66是E分支当前本地资产文件数，不等于66篇符合项目全部约束的无监督节点级GCL方法。** 资产中包含图级、超图、跨领域、社区检测、异常检测、半监督、监督、非GCL和摘要级研究。不能按目录数量判断研究覆盖充分，也不能把作者结果或静态代码检查称为项目复现。

## 6. 本轮未执行事项

- 未修改E/B/F源分支README或任何单篇方法文档；
- 未删除、合并、移动或复制重复文档；
- 未使用W001–W004、Suitable、main的SHARED_METHOD_DEVELOPMENT或旧integrated-review报告中的研究结论、实验结果和解释；
- 未重新开展大范围文献搜索，也未把摘要级线索升级为完整方法研究；
- 未进行E方向或B/E/F总体综合、研究问题提出、方法构思、候选筛选或实验设计。

## 7. 下一步

E分支去重资产索引已完成。下一轮按同一口径建立**F分支去重资产索引**，核对F本地资产、跨分支重复记录、B/E共享主入口和摘要线索。B/E/F三份资产索引完成后，再进行阶段1总体认识的最终验收和独立反向审查；不因索引完成而提前进入研究问题或方法发展。
