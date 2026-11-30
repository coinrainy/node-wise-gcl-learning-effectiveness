# W005-B 去重研究资产索引

日期：2026-11-29  
所属分支：`phase2/w005-open-gcl`  
状态：**B分支去重资产索引完成。** 本文件是导航与证据状态索引，不是新的论文综述、方法分类或合规基线清单。

## 1. 索引口径

本索引以论文/研究资产身份为单位，不以文件数量或缩写数量计数。每条记录只保留：
- 唯一主入口；
- 正式题名或可核实的论文身份；
- 一句话说明实际研究内容；
- 当前证据状态与必须保留的边界。

不从摘要补写损失，不把作者论文结果称为复现，不把邻近方法、图级方法、跨领域方法或监督方法伪装成项目可用基线。具体公式、代码路径、实验数值和未解决问题仍以单篇主文档为准。

资料边界：本索引只使用B/E/F当前原始研究资产、论文原文、作者公开代码及作者实验资料。**不使用W001–W004、Suitable或旧integrated-review报告中的历史研究结论或实验结果。** 单篇文档中混有历史内容时，只调用可与原论文/作者来源明确分离的事实；无法分离的内容不作为本索引依据。

证据状态简写：
- **完整核心已核**：论文核心方法/实验已核；若代码未核会单独注明。
- **原文与代码静态核查**：已查看论文和作者主要代码路径，未运行，不称复现。
- **部分已核**：只有摘要、引言、预览、部分公式或有限代码证据。
- **邻近/跨领域/基准**：保留研究关联，但不等同于直接、合规的节点级GCL方法。

## 2. B分支本地单篇资产

B原README登记64份本地方法/项目文档。R4身份核对确认其中 `PNS.md` 与 `Probing_Negative_Sampling.md` 是同一篇论文，因此以下合并为**63个不同论文/资产入口**。PNS保留为唯一主入口；Probing文档只作为同论文补充/历史记录，不重复计数。

| 唯一入口 | 正式题名/论文身份 | 简要研究内容 | 证据状态与必要备注 |
|---|---|---|---|
| [ACGA](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/ACGA.md) | Adversarial Contrastive Graph Augmentation with Counterfactual Regularization | 以节点度作为辅助变量生成正向与反事实负向图，组织原图、正图和负图上的节点比较。 | AAAI 2025全文与节点分类代码主路径已静态核查；代码未运行。公开节点分类代码与论文目标存在差异，且标签使用边界需注意。 |
| [AD-RGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/AD_RGCL.md) | Robust Graph Representation Learning with Asymmetric Debiased Contrasts | 降低对抗视图在对比目标中的作用，并估计负样本分布、调整真实节点负样本权重。 | 部分已核：正式摘要、引言及方法入口；完整公式、训练实现和读出未取得。 |
| [AGE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/AGE.md) | Adaptive Graph Encoder for Attributed Graph Embedding | 对平滑属性表示形成的全局节点对相似度排序，按训练阶段选择两端关系对学习；不是标准节点实例对比。 | KDD 2020原文核心与固定作者代码已核；邻近图表示学习方法，不作为完整节点GCL底座。 |
| [AUGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/AUGCL.md) | Affinity Uncertainty-based Hard Negative Mining in Graph Contrastive Learning | 以anchor为中心划分相对亲和组，训练不确定性估计器，并用边界不确定性调整真实节点负样本的学习权重。 | 论文节点级机制与作者结果已核；公开代码仅核到图级GraphCL路径，节点GCA实现未取得。 |
| [AdaS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/AdaS.md) | Boosting Graph Contrastive Learning via Adaptive Sampling | 用非单调难度采样分布、极化正则和PU式校正共同组织真实节点负样本。 | TNNLS 2024作者全文核心公式、算法和消融已核；未取得可确认官方代码。 |
| [ArieL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/ArieL.md) | Adversarial Graph Contrastive Learning | 在常规双视图外加入对抗视图，同一节点跨视图仍为正，其他真实节点继续作为负样本。 | TKDD 2024论文与官方节点分类主要代码路径已核；代码未运行。 |
| [B²-Sampling](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/B2_Sampling.md) | Fusing Balanced and Biased Sampling for Graph Contrastive Learning | 结合拓扑/表示距离覆盖不同负样本区域，并修订高风险负样本对的关系标记。 | 部分已核：正式摘要、作者主页和报告说明；全文公式、同质图实现及完整代码未取得。 |
| [BalanceGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/BalanceGCL.md) | Graph Contrastive Learning with Balanced Hard Negatives and Fine-grained Semantic-aware Positives | 按伪类别为每张图生成类别均衡的图级困难负图，并构造细粒度语义正图。 | AAAI 2026正式论文全文方法已核；图级方法，当前未核作者代码。 |
| [CCGC](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/CCGC.md) | Generating Compressed Counterfactual Hard Negative Samples for Graph Contrastive Learning | 生成结构扰动与特征掩蔽的图级反事实负图，并在生成前加入特征压缩和层间自蒸馏。 | 2026正式论文全文与核心公式已核；未取得可核实作者代码。与CGC为不同论文，属于扩展关系。 |
| [CGC](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/CGC.md) | Generating Counterfactual Hard Negative Samples for Graph Contrastive Learning | 通过结构扰动和特征掩蔽生成图级反事实困难负样本。 | WWW 2023全文方法与损失已核；作者代码链接未核实现。图级负图，不是节点级负向量。 |
| [CGDS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/CGDS.md) | Curriculum-guided Dynamic Division Strategy for Graph Contrastive Learning | 按结构和特征关系预排序，将候选分为正、负和模糊区，再逐步扩大正负集合的参与范围。 | 部分已核：出版社可见摘要、引言和方法预览；完整公式、代码、消融及标签边界待核。 |
| [ConCur](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/ConCur.md) | Self-supervised Graph Representation Based on Contrastive Learning with Curriculum Negative Sampling | 以triplet网络和负样本记忆库组织候选，按难度从易到难提供负样本。 | 部分已核：出版社摘要、引言和章节预览；完整方法、损失和作者实现未取得。 |
| [DAENS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/DAENS.md) | Heterogeneous Data Augmentation in Graph Contrastive Learning for Effective Negative Samples | 结合1D/2D特征掩蔽与删边增强；作者代码的节点目标只使用跨视图其他真实节点作为负样本。 | 论文摘要/引言与作者主要代码路径已核；代码未运行，出版社全文细节仍有缺口。原线索文件仅为本单篇文档指针。 |
| [DCGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/DCGCL.md) | Dual-channel Hard Negative Sample Generation for Graph Contrastive Learning | 通过双通道扰动邻接矩阵和节点特征生成困难负对象，并在训练后期动态加入。 | 部分已核：正式题录、摘要、引言及方法章节预览；完整公式、代码和实验表未取得。 |
| [DCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/DCL.md) | Debiased Contrastive Learning | 用正样本先验修正混合负样本分布中的整体负指数质量，而非逐个判断假负。 | NeurIPS 2020原文与固定作者代码已核；跨领域视觉对比学习基础，不是GCL论文。 |
| [DGCL-PU](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/DGCL_PU.md) | Debiased Graph Contrastive Learning Based on Positive and Unlabeled Learning | 利用伪簇和PU倾向估计器估计候选关系，再对真实节点负样本项进行加权。 | 2024正式论文核心公式、算法和消融已核；官方代码未确认，标签来源、真实类别数及冻结评价仍有边界。 |
| [DNGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/DNGCL.md) | Graph Contrastive Learning with Node-Level Accurate Difference | 联合原始/增强节点差异约束与节点—图跨尺度互信息任务。 | Fundamental Research 2025全文核心已核；未取得作者代码。B为主入口，F为重复补充文档。 |
| [E2Neg](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/E2Neg.md) | Does GCL Need a Large Number of Negative Samples? Enhancing Graph Contrastive Learning with Effective and Efficient Negative Sampling | 从谱聚类结果选择真实节点代表，构造局部星形训练图，让代表节点承担直接对比任务。 | AAAI 2025论文与固定公开代码已静态核查；代码未运行，论文与实现的谱选择、视图构造和读出存在差异。 |
| [FD4GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/FD4GCL.md) | False Negative Sample Detection for Graph Contrastive Learning | 结合属性相似与PPR结构关系识别潜在假负，并调整节点对的学习角色。 | 正式英文版与同作者中文正文的核心关系机制已核；完整分母、阈值日程、代码及读出仍有缺口，两个版本不视为逐式相同。 |
| [FNC](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/FNC.md) | Boosting Contrastive Self-Supervised Learning with False Negative Cancellation | 视觉对比学习中比较假负样本消除与额外吸引两种处置方式。 | WACV 2022原文与固定实现已核；跨领域视觉SSL参考，不是GCL论文。 |
| [GALE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GALE.md) | Equivalence is All: A Unified View for Self-supervised Graph Learning | 用结构等价与属性等价的交集确定节点正关系，其余节点对承担负向判别；目标不是标准InfoNCE。 | ICML 2025原文核心及官方节点代码已静态核查；代码未运行，保留结构等价近似和实现边界。 |
| [GCL-GT](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GCL_GT.md) | A Graph Contrastive Learning Algorithm Integrating Graph Transformer | 结合Transformer全局参照与GCN局部结构参照，以triplet式目标学习节点表示。 | 2026在线论文的框架、损失意图和作者表格部分已核；关键公式、完整实现和严格读出未证。 |
| [GCNSS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GCNSS.md) | Graph Contrastive Learning with Negative Samples Selecting Strategy | 使用监督分类器的预测类别集合筛选节点负样本，并联合监督分类损失。 | Information Sciences 2022原文与作者代码已核；明确使用真实训练标签和类别数，属于半监督边界资产，不符合无标签预训练约束。 |
| [GDCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GDCL.md) | Graph Debiased Contrastive Learning with Joint Representation Clustering | 联合训练节点表示与软聚类，用伪簇关系筛选真实节点负样本。 | IJCAI 2021论文与公开训练代码已静态核查；公开路径使用真实类别数、标签checkpoint及测试选择，不作为项目合规实现。 |
| [GRAIL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GRAIL.md) | Graph Contrastive Learning with Balanced Negative Sampling | 按增强视图伪簇均衡选择困难负样本，并提出balanced contrastive loss，同时扩展正样本。 | 部分已核：正式摘要/引言/方法预览和公开外围代码；核心选择、完整损失公式及关键代码缺失。 |
| [GRAPE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GRAPE.md) | Towards Expansive and Adaptive Hard Negative Mining: Graph Contrastive Learning via Subspace Preserving | 以子空间保持关系逐步扩展和调整困难负样本集合，提供可插入现有GCL框架的方案。 | WWW 2024正式论文核心与作者节点代码已核；代码未运行，论文与代码的关系更新及目标路径差异已记录。 |
| [GROC](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GROC.md) | Towards Robust Graph Contrastive Learning | 通过对比损失梯度驱动边添加/删除形成对抗视图，保留节点实例对比的正负规则。 | 2021作者预印本全文、算法和节点评价段已核；未核作者实现。 |
| [GraphACL_NeurIPS2023](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GraphACL_NeurIPS2023.md) | Simple and Asymmetric Graph Contrastive Learning without Augmentations | 将一跳邻居表示预测与节点均匀性目标结合；负向参照来自其他节点表示。 | NeurIPS 2023正式论文与官方同配图代码已核；预测任务是主要目标，作为邻近GCL资产，不等同标准节点实例对比。 |
| [GraphCL_Hafidi](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GraphCL_Hafidi.md) | Negative Sampling Strategies for Contrastive Self-Supervised Learning of Graph Representations | 比较随机、属性相似度区间和不同结构跳数等节点负样本采样策略。 | Signal Processing 2022作者稿核心及实验已核；未确认作者代码。 |
| [GraphRank](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GraphRank.md) | Graph Ranking Contrastive Learning | 以同一节点跨视图为正、随机异节点为负，采用带间隔的hinge排序目标。 | arXiv 2310.14525v2核心机制和作者图表已核；正式发表及作者代码未核，不将错误DOI当作正式身份。 |
| [GraphTP](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GraphTP.md) | Topology Reorganized Graph Contrastive Learning with Mitigating Semantic Drift | 利用拓扑重组视图和原型相对分数，决定真实节点负样本的参与。 | 作者预印本核心机制和实验已核；正式期刊全文、作者代码及严格冻结读出待核。 |
| [HBNM](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/HBNM.md) | Contrastive Learning with Hard Negative Samples | 通过指数倾斜改变负样本难度分布，并结合去偏校正。 | ICLR 2021原文与作者代码已核；跨领域视觉SSL基础，原论文图实验为图级InfoGraph，不是节点级分类GCL。 |
| [HCHSM](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/HCHSM.md) | Hierarchically Contrastive Hard Sample Mining for Graph Self-supervised Pre-training | 联合节点—图、节点—子图和节点—节点互信息判别，并逐层选择困难节点。 | TNNLS 2024论文与公开主要训练/判别器代码已静态核查；负对象主要是corrupted views，属于邻近多粒度方法，不等同真实节点负池。 |
| [HNGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/HNGCL.md) | Adversarial Hard Negative Generation for Complementary Graph Contrastive Learning | 通过对抗网络生成共享困难负表示库，并与原有真实节点负样本共同参与对比。 | SDM 2023正式摘要及作者核心代码路径已核；完整论文和作者原始消融未取得，代码未运行。 |
| [HSAN](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/HSAN.md) | Hard Sample Aware Network for Contrastive Deep Graph Clustering | 结合属性/结构视图、伪簇与动态样本对权重，服务于深度图聚类。 | AAAI 2023原文和官方训练/损失代码已核；聚类任务和类别数/评价设置使其成为邻近参考，不是标准冻结线性节点分类底座。 |
| [HiTCo_GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/HiTCo_GCL.md) | Improving the Quality of Positive and Negative Samples based on Topological Analysis and Counterfactual Reasoning for Graph Contrastive Learning | 按拓扑重要性选择邻居正样本，并以反事实推理生成困难负样本。 | Expert Systems with Applications 2025正式题录/摘要及作者代码关键路径已核；完整论文和消融未取得，多个代码入口不可混为一套方法。 |
| [ID_MixGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/ID_MixGCL.md) | Identity Mixup for Graph Contrastive Learning | 混合节点表示与软身份目标，让混合表示承担query，其他真实节点仍作为负样本。 | arXiv v2核心方法、算法和作者实验已核；正式版逐项差异、作者代码和严格冻结评价待核。 |
| [IFL_GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/IFL_GCL.md) | InfoNCE Is a Free Lunch for Graph Contrastive Learning | 在标准节点对比预热后，周期性发现额外正关系，并用逐正样本log-softmax项改变原对比目标。 | SIGIR 2025原文和固定公开代码已静态核查；代码未运行，双向缓存、分块路径与论文目标存在差异。 |
| [IFND](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/IFND.md) | Incremental False Negative Detection for Contrastive Learning | 逐轮聚类并逐步接受伪标签关系；尚未接受的样本继续承担普通实例负样本角色。 | ICLR 2022原文核心已核；跨领域视觉SSL参考，作者代码入口本轮不可访问。 |
| [ImGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/ImGCL.md) | Revisiting Graph Contrastive Learning on Imbalanced Node Classification | 按伪簇与节点重要性调整参与节点集合，处理类别不平衡节点分类。 | AAAI 2023核心论文已核；训练使用真实类别数设定聚类数，不符合项目无真实类别数约束。 |
| [LAD](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/LAD.md) | Local Augmentation and Debiasing for Graph Contrastive Learning | 以特征k近邻和一阶邻居拟合局部分布生成视图，并减弱这些局部节点对anchor的潜在假负作用。 | 部分已核：正式摘要、引言和方法入口；完整公式、作者代码、分母及评价协议未取得。 |
| [LCN](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/LCN.md) | Layer-wise Contrastive Network for Unsupervised Graph Representation Learning | 把同一GCN不同层的节点表示作为视图，跨层同节点为正，层内与跨层其他真实节点负共同进入同一分母。 | Neurocomputing 2026原文核心、消融和官方主要训练代码已核；代码未运行。E为W005主入口，B/F为补充记录。 |
| [LocWGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/LocWGCL.md) | Seeking False Hard Negatives for Graph Contrastive Learning | 利用局部邻域及二阶结构信息识别潜在假困难负，并调整其负向作用。 | 部分已核：原文题录/摘要及作者后续论文对局部机制的重述；2024原文全文、源码和精确损失未取得。 |
| [MDGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/MDGCL.md) | Debiased Graph Contrastive Learning with Knowledge of Model Discrepancy | 用两个独立编码器的相似度一致/差异识别候选假负，并在各自对比目标中调整负样本参与。 | 匿名公开稿核心机制与代数边界已核；稿件标注under review，发表状态、作者实现和最终版本未确认。 |
| [M_Mix](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/M_Mix.md) | Generating Hard Negatives via Multi-sample Mixing for Contrastive Learning | 按当前表示相似度混合多个节点，改变参与对比的query/负表示，而非仅新增固定负key。 | KDD 2022原文核心与作者node路径已静态核查；代码未运行，论文与公开节点实现的训练组织存在差异。 |
| [NDSCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/NDSCL.md) | Node Classification in Complex Networks Based on Multi-view Debiased Contrastive Learning | 通过真实标签分类器产生伪标签，并按伪类别组织多视图正负关系及自适应margin。 | 2024正式全文方法已核；半监督训练显式使用真实标签，不符合项目无标签预训练约束。 |
| [NML_GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/NML_GCL.md) | Negative Metric Learning for Graphs | 学习负度量网络，与图编码器交替优化，使每个anchor对真实负节点的比较权重由学习到的负度量决定。 | IJCAI 2025正式论文核心、算法与消融已核；作者代码、输入权梯度和补充超参待核。 |
| [NeRS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/NeRS.md) | Negative Relational Smoothing for Graph Contrastive Learning | 把一阶、二阶关系写入带符号节点目标，并与跨视图实例对比共同优化。 | Pattern Recognition 2026作者全文核心机制、算法和消融已核；源码、融合系数更新及严格评价待核。 |
| [NegAmplify](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/NegAmplify.md) | From Overfitting to Robustness: Quantity, Quality, and Variety Oriented Negative Sample Selection in Graph Contrastive Learning | 将真实负样本按easy/medium/hard分层采样，并根据训练变化逐步增加参与负样本数量。 | Applied Soft Computing 2025原文核心与固定公开训练代码已静态核查；代码未运行，论文与代码的分层区间/日程不同。 |
| [Node_Similarity](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/Node_Similarity.md) | Enhancing Contrastive Learning on Graphs with Node Similarity | 分别利用属性相似与PPR结构相似形成正、负权重，改变真实节点在对比目标中的作用。 | KDD 2024正式题录、早期预印本核心及作者官方代码已核；正式ACM全文版本差异和严格测试隔离待核。 |
| [PHASES](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/PHASES.md) | Progressive Hard Negative Masking: From Global Uniformity to Local Tolerance | 根据当前表示动态排序并逐步屏蔽最相似的真实节点负样本，未被屏蔽者仍参与原对比目标。 | TKDE 2023作者预印本核心公式、算法和实验已核；正式版全文和作者代码未取得，预印本梯度推导有待保留的代数疑点。 |
| [PMGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/PMGCL.md) | Positive Mining in Graph Contrastive Learning | 用二分量Beta混合模型估计潜在正关系，并把选中节点加入多正比较，同时保留真实节点候选分母。 | 正式2026版本的题录/算法图已核；完整目标主要来自对应关系尚未确认的匿名审稿稿，正式全文和作者代码未取得。 |
| [PNS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/PNS.md) | Probing Negative Sampling for Contrastive Learning to Learn Graph Representations | 以随机游走子图形成节点观察，用局部正集合拟合关系分布，再筛除潜在假负、以DPP选择多样剩余负并加权。 | ECML PKDD 2021公开会议稿核心算法和实验已核；正式章节全文及作者代码未取得，DPP核的合法构造/实现仍有疑点。B为唯一主入口。 |
| [ProGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/ProGCL.md) | ProGCL: Rethinking Hard Negative Mining in Graph Contrastive Learning | 用Beta混合模型估计负样本可靠性，再与困难度结合赋权；可额外混合困难负表示。 | ICML 2022核心论文和固定作者主代码路径已静态核查；代码未运行，论文mix公式与代码分数混合实现不同。 |
| [PyGCL_Negative_Benchmark](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/PyGCL_Negative_Benchmark.md) | An Empirical Study of Graph Contrastive Learning | 在统一图增强与节点实例对比设置下比较多种困难负策略的经验基准。 | NeurIPS Datasets and Benchmarks 2021正文、补充材料及相关代码已核；基准证据，不是新GCL算法。 |
| [SAGCL_Zhao](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/SAGCL_Zhao.md) | Unsupervised Structure-Adaptive Graph Contrastive Learning | 学习中间图结构，并以伪簇关系参与节点负样本筛选及结构目标优化。 | TNNLS 2024论文核心公式和算法已核；作者代码未确认，真实类别数独立性及评价协议待核。 |
| [SGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/SGCL.md) | Smoothed Graph Contrastive Learning via Seamless Proximity Integration | 将图结构平滑为节点对软关系，用平方吸引/排斥目标替代普通InfoNCE分母。 | LoG 2024正式题录、作者v2核心机制和固定代码已核；代码未运行，论文与实现的相似度、掩码和损失形式存在差异。 |
| [SIGNA](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/SIGNA.md) | Single-View Graph Contrastive Learning with Soft Neighborhood Awareness | 单视图中以结构邻居作为正关系、其他节点作为负关系，并通过独立归一的正负项训练。 | AAAI 2025正式论文与固定作者代码主路径已静态核查；代码未运行。 |
| [SP_AGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/SP_AGCL.md) | Similarity-Preserving Adversarial Graph Contrastive Learning | 在常规双视图外加入特征kNN相似保持视图和对抗视图，继续使用节点身份正与真实异节点负。 | KDD 2023论文公式与官方节点级代码已静态核查；代码未运行。 |
| [SUGRL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/SUGRL.md) | Simple Unsupervised Graph Representation Learning | 以MLP节点表示为anchor，GCN结构表示和邻居均值表示为不同正参照，并用随机置换节点表示承担负角色。 | AAAI 2022论文核心、作者小图主训练/模型/读出代码已核；代码未运行，代码路径与论文公式及评价设置有差异。 |
| [UGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/UGCL.md) | Uncertainty-guided Graph Contrastive Learning from a Unified Perspective | 同一pairwise uncertainty同时控制增强视图中的边保留和真实节点负样本权重。 | IJCAI 2025正式论文主文和公式已核；作者代码、K-means簇数选择及实际读出待核。F为W005主入口，B为补充分析。 |
| [WLGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/WLGCL.md) | Graph Contrastive Learning via Weisfeiler-Leman Dual-View Sampling | 结合WL结构相似与当前表示相似，交集用于正关系，异或关系作为困难负来源，并构造混合负表示。 | 作者可读稿和固定代码已静态核查；正式最终版本未确认，代码中正负索引、负池和类别数输入仍有疑点。 |
| [gCooL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/gCooL.md) | Graph Communal Contrastive Learning | 联合节点实例对比、可学习社区分配和节点—社区对比；社区关系同时参与群体形成与节点表示学习。 | WWW 2022论文及固定作者代码已核；代码未运行。B为W005主入口、E为补充。注意B/E单篇文档当前标题写法不准确，索引采用正式题名。 |

### 2.1 已确认的B本地重复与跨分支归属

| 论文 | W005唯一主入口 | B分支记录的角色 |
|---|---|---|
| *Probing Negative Sampling for Contrastive Learning to Learn Graph Representations* | B/PNS.md | B/Probing_Negative_Sampling.md为同论文重复记录，不另计。该重复文档含W001历史内容；PNS.md末尾也含Suitable/W001段落，二者均未作为本索引证据。 |
| *Layer-wise Contrastive Network for Unsupervised Graph Representation Learning* | E/LCN.md | B/LCN.md为补充文档。 |
| *Graph Contrastive Learning with Node-Level Accurate Difference* | B/DNGCL.md | F/DNGCL.md为补充文档。 |
| *Graph Communal Contrastive Learning* | B/gCooL.md | E/gCooL.md为补充文档；B/E源文档标题存在正式题名错误，本索引按正式出版题名登记，不在本轮修改源文件。 |
| *Uncertainty-guided Graph Contrastive Learning from a Unified Perspective*（IJCAI 2025） | F/UGCL_IJCAI2025.md | B/UGCL.md为补充分析。不得与ICDM 2022的UGCL（*Unifying Graph Contrastive Learning with Flexible Contextual Scopes*）合并。 |

其他跨分支重复关系见[R2同名身份核对](stage1/asset-identity-r2-same-name-reconciliation-2026-11-29.md)及[R4不同文件名身份核对](stage1/asset-identity-r4-different-filename-duplicate-reconciliation-2026-11-29.md)。例如CDLG、DCMSL、Str-GCL、SubG-Con、Injective Multi-Scale GCL等并非B本地独有资产，主入口归属以总协调身份核对结果为准。

## 3. 跨分支共享资产

B原README还登记10项共享/外部引用。其中8项指向E/F当前单篇主文档，作为B可调用的补充资产；另2项指向旧`phase2/integrated-review`历史报告，按阶段0约定排除，不打开、不引用、不作为本阶段证据。

| W005主入口 | 正式题名/论文身份 | 简要研究内容 | 证据状态与必要备注 |
|---|---|---|---|
| [F/CaliGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/CaliGCL.md) | *Calibrated Graph Contrastive Learning via Partitioned Similarity and Consistency Discrimination* | 用分块相似度与关系判断器动态重估节点关系，并把关系判断结果反馈到对比目标。 | NeurIPS 2025原文核心已核；代码未核。 |
| [E/DPCAC](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/DPCAC.md) | *Effective Multi-scale Graph Contrastive Learning via Dual-perspective Clustering and Adaptive Contrast* | 结合两种聚类关系、节点实例对比和节点—社区目标；公开实现中的聚类数使用数据集类别数。 | 部分已核：出版社预览和作者节点分类主代码；完整论文/消融未得，真实类别数边界须保留。 |
| [F/DCMSL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/DCMSL.md) | *Dual Influenced Community Strength-boosted Multi-scale Graph Contrastive Learning* | 节点实例对比与社区级对比联合训练，固定社区关系同时影响节点负项权重和社区表示学习。 | 部分已核：出版社预览及作者核心代码；完整论文/数值消融未得，测试驱动选择风险已在单篇文档记录。 |
| [F/RELGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/RELGCL.md) | *Rethinking Graph Contrastive Learning Through Relative Similarity Preservation* | 按结构距离划分节点集合，通过近远集合的指数相似度质量比例建立相对比较目标。 | IJCAI 2025原文核心已核；作者代码未取得。原方法不等同于保留标准跨视图身份InfoNCE。 |
| [E/NCLA](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/NCLA.md) | *Neighbor Contrastive Learning on Learnable Graph Augmentation* | 多头GAT中将同节点及真实邻居作为正关系，其他节点参与负比较，最终拼接多头表示。 | AAAI 2023原文和主要训练/损失/冻结读出代码已核；代码未运行。邻居已进入正目标，不能称完整保留普通实例负池。 |
| [F/GraphECL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GraphECL.md) | GraphECL（ICML 2024；正式题名见PMLR出版页） | 由属性MLP和结构GNN形成不同参照，以跨模型邻域比较共同训练，最终读取单路MLP表示。 | 正式论文、同配图主要代码及作者消融已核；采样分支等价性待核。 |
| [F/SimGRL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/SimGRL.md) | *A Simple Self-supervised Graph Representation Learning Framework via Triplets* | 单图编码后以真实邻居为正、随机真实节点为负，使用triplet间隔目标。 | 2023正式全文核心已核；实际源码未取得，空邻域/负采样细节待核。 |
| [F/C2F](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/C2F.md) | *Coarse-to-Fine Contrastive Learning on Graphs* | 共享真实节点候选，在粗粒度增强排序目标与细粒度跨视图关系目标之间联合优化。 | 作者稿核心框架和实验已核；正式出版全文、代码及部分目标梯度细节待核。 |

### 3.1 隔离的旧历史引用

B原README还列有AdNGCL v2与DropMix两个指向旧`phase2/integrated-review`报告的入口。它们不是B当前`w005_methods`目录中的独立单篇主文档。本阶段不读取其历史报告、不调用其机制分析或实验结论；若未来确需研究，应重新以对应论文原文和作者来源建立证据，而不是从旧报告继承。

## 4. 线索级资产

以下3项目前只作为论文线索登记，不计作完整机制已核方法。DAENS曾另有线索文件，但该文件现在只是指向[DAENS.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/DAENS.md)的导航指针，不另计一项。

| 线索入口 | 正式题名/论文身份 | 当前可确认内容 | 证据缺口 |
|---|---|---|---|
| [AGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_gcl_method_leads/AGCL.md) | *Adaptive Graph Contrastive Learning*（Neurocomputing 2024；DOI 10.1016/j.neucom.2023.127019） | 摘要称通过扩散形成局部/全局结构信息，并迭代选择相似与不相似节点对。 | 全文、具体关系分数、负池/分母、标签/类别数边界、冻结读出和作者实现未核。 |
| [ECLA](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_gcl_method_leads/ECLA.md) | *Enhancing Contrastive Learning on Learnable Graph Augmentation*（IEEE Transactions on Big Data；DOI 10.1109/TBDATA.2026.3703236） | 摘要称以可学习边增强和双权对比目标分别处理语义相似正关系与潜在假负。 | 全文、训练标签边界、正负候选、损失公式、冻结线性评价和代码未核。 |
| [PUGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_gcl_method_leads/PUGCL.md) | *Pairwise Uncertainty-Based Graph Contrastive Learning*（IEEE TCSS 2026；DOI 10.1109/TCSS.2026.3713233） | 摘要称按anchor构造affinity/estrangement样本，并用pairwise uncertainty estimator评估节点对。 | 全文、估计器监督来源、负池/目标、训练反馈、标签/类别数和读出未核。 |

## 5. 数量校正与使用边界

B原README的登记口径是64份本地单篇文档、10项共享/外部引用、3项线索，共77个目录条目。R4确认本地64份文档中PNS与Probing Negative Sampling是同一论文，因此本索引归并为63个不同本地资产。10项共享/外部引用中，8项是E/F当前单篇主文档，另2项是旧integrated-review历史报告且本阶段隔离。DAENS线索文件为重复指针，不额外计数。

因此，本索引当前可调用的不同资产为：
- B本地不同论文/资产：63项；
- E/F共享主文档：8项；
- 摘要/线索级资产：3项；
- 合计：**74项当前阶段可追溯资产**；
- 另有2项旧历史报告引用明确隔离，不作为本阶段证据。

这里的74是B入口可调用资产数量，不等于74篇符合项目约束的无监督节点级GCL方法，更不代表文献覆盖穷尽。资产中包含图级、跨领域、邻近、监督、摘要级和基准类材料。**不以数量判断研究覆盖质量，也不把索引作为合规基线清单。**

## 6. 本轮未执行事项

- 未修改B/E/F任何源分支的README或单篇文档；
- 未合并、删除、移动或复制重复文件；
- 未使用W001–W004、Suitable或旧integrated-review报告中的方法结论/实验结果；
- 未开展新的大范围文献搜索、机制综合、研究问题提出、方法构思或实验；
- 未将部分核查资产升级为完整机制已核。

## 7. 下一步

B分支去重资产索引已完成。下一轮按同一口径建立**E分支去重资产索引**，再处理F。完成B/E/F后，才进行阶段1总体认识的最终验收；届时应以单篇主文档和作者证据为基础，不按资产类别数量或某一分支的内部主题体系替代完整GCL研究认识。
