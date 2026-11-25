# 候选一第三阶段：B 路线文献扩展（2026-11-26）

## 0. 本轮范围与仓库约束

- 仓库：coinrainy/node-wise-gcl-learning-effectiveness
- 分支：phase2/integrated-review
- 本轮主题：属性、结构及其他关系证据如何改变节点级 GCL 的正负样本、对比对象及其训练作用。
- 本轮只新增临时编号 B-NEW-01 至 B-NEW-09，不分配正式 C1 编号。
- 本轮只创建本报告；不修改 literature/INDEX.csv、research/STATE.md、research/LOG.md 或 research/LEARNING_MECHANISM_INDEX.md。

本轮先检查了 AGENTS.md、RESEARCH_TOPIC.md、STATE.md、PHASE2_INTEGRATED_REVIEW.md、PHASE1_SYNTHESIS.md、LEARNING_MECHANISM_INDEX.md，以及 2026-11-25 的 A/B 候选扩展、路线扩展和机制核查报告。候选去重同时检查了现有索引和研究报告，而不是只检查 INDEX.csv。

### 去重说明

以下工作已经在现有索引或 11 月 25 日报告中出现，本轮不重复编号：

- Node Similarity、GPS、FD4GCL、GRAPE、CGDS、GraphTP、LocWGCL、PMGCL、NegAmplify、HNGCL、SIGNA；
- HiTCo-GCL、ASHGCL、NSHN 等已在前序 A/B 路线报告中记录的工作；
- 索引中已有的 B2-Sampling（C1-137）、PUGCL（C1-019）、UAFGCL（C1-120）、DPCAC（C1-113）、Graph Contrastive Learning with Node-Level Accurate Difference（C1-117）及 Unsupervised Graph Transformer With Augmentation-Free Contrastive Learning。

其中 B2-Sampling、PUGCL、DPCAC 和 Node-Level Accurate Difference 等已有条目仍可在后续阅读中继续核查；它们不属于本轮新增论文。

---

## 1. 新增候选论文

本轮新增工作并不都符合一般同配属性图上的无监督节点级预训练任务。以下明确区分直接相关、异构/动态图邻近工作，以及其他任务的参考价值。

### B-NEW-01 — Robust Graph Representation Learning with Asymmetric Debiased Contrasts

- 作者：Wen Li, Wing W. Y. Ng, Hengyou Wang, Jianjun Zhang, Cankun Zhong
- 年份与 venue：2025，Expert Systems with Applications 269，126345
- 论文：[DOI 10.1016/j.eswa.2024.126345](https://doi.org/10.1016/j.eswa.2024.126345)
- 任务定位：普通属性图上的节点级 GCL，直接相关。

**作者研究的问题**

对抗视图可能改变节点的语义身份。如果仍对原始视图和对抗视图施加对称、等强度的对比约束，可能将身份已经改变的对抗节点过度拉近；同时，将所有负样本视为同等可靠也会产生错误排斥。

**核心学习思想**

方法包含两个相互配合的调整：

1. asymmetric contrastive function：不再对原始节点与对抗节点施加完全对称的对比作用，降低对抗视图身份变化带来的影响；
2. weighted debiased negative contrast：估计负样本分布，对疑似假负样本降低负向作用，对更可信的负样本保留或加强排斥。

因此，它并非只做假负样本识别，还改变了不同视图在对比目标中的作用强度。

**样本角色与任务约束**

- Anchor：目标节点的原始/常规视图表示。
- Positive：同一目标节点在其他视图中的对应表示，包括对抗视图。
- Negative：其他节点表示；通过估计的负样本分布进行去偏加权。
- 传统节点级负样本：保留节点级负样本对象，但对其负向作用进行调整；具体负样本候选池和最终分母形式仍需结合完整公式核查。
- 真实标签与类别数：作者将其定义为无监督 GCL；没有发现预训练正负关系构造使用真实标签或真实类别数的证据。
- 评价：节点分类任务；是否严格使用冻结表示后的线性分类器，当前资料未确认。

**后续阅读价值**

值得重点核查 asymmetric contrastive function 的梯度作用，以及它与 weighted debiased negative contrast 是否分别解决不同问题。该工作仍包含较强的假负样本处理成分，但不应将其全部贡献归结为假负样本检测。

### B-NEW-02 — DropMix: Better Graph Contrastive Learning with Harder Negative Samples

- 作者：Yueqi Ma, Minjie Chen, Xiang Li
- 年份与 venue：2023，2023 IEEE International Conference on Data Mining Workshops（ICDMW）
- 论文：[DOI 10.1109/ICDMW60847.2023.00145](https://doi.org/10.1109/ICDMW60847.2023.00145)
- 任务定位：节点级图对比学习，直接相关；会议 workshop 论文，优先级需适当控制。

**作者研究的问题**

普通负样本中可能同时存在过于容易的负样本和过于困难、甚至可能是语义相近节点的负样本。只依据单一相似度排序，难以同时处理这两类情况。

**核心学习思想**

DropMix 结合局部和全局结构信息评估负样本难度：

1. 使用局部邻接关系与全局 PPR 关系衡量候选负样本的难度；
2. 过滤过于容易以及可能过度相似的负样本，保留一定难度范围内的候选；
3. 对选出的困难负样本进行部分表示维度混合，生成额外的困难负样本。

它的不同之处不只是选择更相似的负样本，还尝试通过两个负样本的部分表示组合，形成新的负样本。

**样本角色与任务约束**

- Anchor：一个视图中的目标节点表示。
- Positive：同一节点在另一个视图中的对应表示。
- Negative：初始候选为其他节点；通过局部邻接和全局 PPR 关系筛选困难程度，再构造混合负样本。
- 传统节点级负样本：基础节点级负样本池保留；额外生成混合负样本。最终损失中原始负样本池是否完整保留，仍建议对照官方实现确认。
- 真实标签与类别数：负样本构造本身不依赖真实类别标签或类别数。但论文实验使用验证准确率进行 early stopping 和超参数选择，因此其模型选择过程并非完全不接触标签。
- 评价：节点分类；没有确认其是否严格采用冻结表示后的线性分类。

**后续阅读价值**

这是本轮值得阅读的负样本多样性候选。重点应放在局部结构与全局结构如何共同决定负样本难度，以及部分维度混合是否产生了超出普通 hard negative mining 的效果。


**第三阶段第一篇代表论文深读补充（2026-11-26）：** 已完成原论文全文与官方代码交叉核查，详细结果见 [DropMix 完整机制与代码核查](PHASE3_B_DROPMIX_MECHANISM_REVIEW_2026-11-26.md)。需修正上文尚待代码确认的判断：官方代码实际采用 MVGRL/DGI 风格节点—图级 BCE 判别目标，而非标准节点—节点 InfoNCE；局部与 PPR 难度分别排序，未执行论文所述联合排序；选中负样本被部分维度混合后替换进入判别器，并非在原始负样本之外追加；论文验证准确率 early stopping 与代码训练 BCE loss early stopping 不一致。代码确实采用冻结 embedding 后的线性 LogReg 评价，但仅支持 Cora/CiteSeer/PubMed。

### B-NEW-03 — Heterogeneous Data Augmentation in Graph Contrastive Learning for Effective Negative Samples（DAENS）

- 作者：Adnan Ali, Jinlong Li, Huanhuan Chen
- 年份与 venue：2024，Computers & Electrical Engineering 118，Part A，109304
- 论文：[DOI 10.1016/j.compeleceng.2024.109304](https://doi.org/10.1016/j.compeleceng.2024.109304)
- 任务定位：一般属性图上的节点级 GCL，直接相关，但方法较依赖图增强。

**作者研究的问题**

作者认为传统 GCL 使用大量负样本，但同质化视图可能导致正负样本质量不足，并增加计算与内存开销。

**核心学习思想**

DAENS 采用二维特征遮蔽与结构边删除形成异质视图。与本轮 B 路线最相关的不是增强操作本身，而是其负样本组织方式：实验表明，只使用跨视图负样本（inter-view negatives）也能获得较好的节点分类效果。

**样本角色与任务约束**

- Anchor：一个视图中的目标节点。
- Positive：同一节点在另一视图中的对应表示。
- Negative：来自另一视图的其他节点；不使用同视图负样本。
- 传统节点级负样本：保留跨视图节点级负样本，但缩小了负样本池，不再使用完整的同视图和跨视图负样本集合。
- 真实标签与类别数：自监督预训练；没有发现正负样本构造使用真实标签或类别数的证据。
- 评价：8 个基准数据集上的节点分类，论文报告最高 5.84% 的准确率提升；冻结线性分类协议未确认。

**后续阅读价值**

可以作为“负样本来自哪些视图”这一组织方式的参考。但它的主要技术路线依赖异质图增强，不应将本轮 B 路线重新转向增强方法设计。

### B-NEW-04 — Enhancing Homophily in Heterogeneous Graph Contrastive Learning via Connection Strength and Multi-view Self-Expression（HGMS）

- 作者：Haosen Wang, Chenglong Shi, Can Xu, Surong Yan, Rong Xie, Pan Tang
- 年份与 venue：2025，SIGIR 2025，709–718
- 论文：[DOI 10.1145/3726302.3729968](https://doi.org/10.1145/3726302.3729968)
- 代码：[GitHub](https://github.com/senllh/HGMS)
- 任务定位：异构图节点级 GCL，邻近参考；不是一般同质属性图方法。

**作者研究的问题**

异构图中的邻居关系不一定具有同质性。只依赖原始结构构造视图，可能保留不可靠关系，并在节点对比中形成错误的负样本关系。

**核心学习思想**

HGMS 有两个主要机制：

1. 根据 connection strength 调整异构边删除，优先保留具有较强连接关系的元路径边；
2. 使用 multi-view self-expression 从子空间关系中估计节点之间的同质性，将求解得到的自表达矩阵作为额外关系视图，并用于缓解对比损失中的假负样本问题。

它值得关注的地方是：不是只根据当前节点表示相似度调整负样本，而是先利用多视图自表达关系估计节点间关系，再将这种关系用于对比学习。

**样本角色与任务约束**

- Anchor：异构图中的目标节点。
- Positive：原始图及增强图中同一节点的对应表示；自表达矩阵额外提供节点间同质性关系。
- Negative：节点级对比损失中的其他节点候选；自表达关系用于识别或缓解不可靠的负样本关系。
- 传统节点级负样本：保留节点级对比负样本，并对其中不可靠的关系进行处理。
- 真实标签与类别数：自监督预训练；自表达关系不依赖真实标签或真实类别数。
- 评价：多个下游任务，包含节点分类；冻结线性分类协议未确认。

**后续阅读价值**

值得进一步核查自表达矩阵到底是作为软正样本关系、负样本可信度，还是额外视图参与损失。当前不应将其简单归类为又一种相似度阈值筛选。

**深读更新（2026-11-26，C1-200）：** [完整报告](PHASE3_B_HGMS_MECHANISM_REVIEW_2026-11-26.md)。正式 SIGIR 题录与同工作 arXiv v1 全文、官方源码已核；ACM 最终全文未得，未运行。S 自表达关系实际构造第三视图，公开负项 A*(1-pos*S) 对原有负样本恒权1，默认 ACM/IMDB FNF 路径退化普通跨视图 InfoNCE；不能按摘要认定真实负样本降权有效。预训练标签/类别数未进入损失，冻结原图融合表示、验证选择分类器但每轮计算 test，外部 pos 文件未逐字节核。异构图邻近机制；B 第一批已完成，后续内部综合。

### B-NEW-05 — Triple-supervised Progressive Contrastive Learning for Heterogeneous Graph Embedding（TSPCL）

- 作者：Huan Xu, Jia Liu, Xipeng Yuan, Wei Huang, Yajun Du, Tianrui Li
- 年份与 venue：2026，Information Fusion 129，104051
- 论文：[DOI 10.1016/j.inffus.2025.104051](https://doi.org/10.1016/j.inffus.2025.104051)
- 任务定位：异构图节点表示学习，节点级对比，邻近参考。

**作者研究的问题**

异构图 GCL 中，随机或静态负样本采样难以适应训练过程中样本难度的变化；同时，单纯聚合节点特征也难以显式表达复杂的异构关系语义。

**核心学习思想**

TSPCL 采用渐进式对比学习：

1. 先进行粗粒度正负样本对比；
2. 再通过动态困难负样本挖掘和数据增强，开展细粒度对比；
3. 通过元路径分解获得异构关系三元组，并以辅助关系向量优化任务表达结构语义。

这里的 triple-supervised 指利用图结构和元路径构造的关系三元组进行辅助学习，不应误解为使用真实节点类别标签。

**样本角色与任务约束**

- Anchor：一个视图中的目标节点。
- Positive：同一节点在另一视图中的对应表示。
- Negative：初始负样本为其他节点；随后进行动态困难负样本挖掘，并通过混合增强构造伪困难负样本。
- 传统节点级负样本：保留，困难负样本从节点级候选中进一步挖掘，并增加伪困难负样本。
- 真实标签与类别数：论文定位为自监督异构图表示学习；辅助三元组来自元路径结构，而非真实类别标签。未发现预训练使用真实类别数的证据。
- 评价：3 个公开异构图数据集上的下游任务，包含节点表示评价；冻结线性分类协议未确认。

**后续阅读价值**

这是本轮值得深入阅读的动态负样本组织候选。需要重点核查粗粒度和细粒度目标是否真正改变负样本的训练作用，以及混合伪困难负样本与原始节点负样本如何共同进入最终损失。

### B-NEW-06 — Dynamic Heterogeneous Graph Representation Based on Adaptive Negative Sample Mining via High-Fidelity Instances and Context-Aware Uncertainty Learning（HCUAN）

- 作者：Wenhao Bai, Liqing Qiu, Weidong Zhao
- 年份与 venue：2025，Expert Systems with Applications 278，127291
- 论文：[DOI 10.1016/j.eswa.2025.127291](https://doi.org/10.1016/j.eswa.2025.127291)
- 任务定位：动态异构图节点表示学习，邻近参考。

**作者研究的问题**

动态异构图中的节点关系和样本难度随时间变化。传统负样本采样难以区分不同负样本与 anchor 的实际关联程度。

**核心学习思想**

HCUAN 使用局部—全局编码器生成高保真 anchor instances 及对应的正负样本，再通过 context-aware uncertainty learning 评估每个负样本与 anchor 的关联程度。负样本不再被视为等价对象，而是依据上下文不确定性分配不同作用。

**样本角色与任务约束**

- Anchor：局部—全局编码器生成的高保真节点实例。
- Positive：与该高保真 anchor 对应的正样本实例；具体跨视图/跨时间的精确定义仍需完整方法部分核查。
- Negative：动态异构图中采样得到的节点级负样本；通过上下文不确定性估计其与 anchor 的关联，并调整其作用。
- 传统节点级负样本：明确保留负样本挖掘机制；具体候选池是否包含所有其他节点，待核。
- 真实标签与类别数：作者将其定义为自监督动态异构图表示学习；未发现使用真实类别标签或类别数的证据。
- 评价：12 个动态数据集上的节点分类和链接预测；冻结线性分类协议未确认。

**后续阅读价值**

值得了解它如何定义高保真 anchor，以及不确定性估计究竟依据节点属性、结构关系还是二者的联合表示。它提供的是动态异构图中的负样本差异化机制，不应直接等同于静态图中的困难负样本加权。

### B-NEW-07 — Uncertainty-Aware Dynamic Graph Contrastive Learning for Node Classification and Anomaly Detection（UDGCL）

- 作者：Long Xu, Zhiqiang Pan, Honghui Chen
- 年份与 venue：2026，Engineering Applications of Artificial Intelligence 179，115181
- 论文：[DOI 10.1016/j.engappai.2026.115181](https://doi.org/10.1016/j.engappai.2026.115181)
- 任务定位：动态图节点级 GCL，邻近参考。

**作者研究的问题**

动态网络中节点的结构角色可能随时间改变。若把所有跨时间节点关系视为同等可靠，结构变化较大的节点可能产生不可靠的正负对比信号。

**核心学习思想**

UDGCL 提出 temporal contrast uncertainty（TCU），由图结构中的结构熵和时间变化系数共同估计跨时间对比的可靠性，并据此采用：

1. 自适应时间窗口采样；
2. 不确定性加权的节点级对比目标；
3. 按不确定性软分组的原型校准。

它不仅调整负样本权重，还根据节点的结构变化程度调整跨时间采样范围。

**样本角色与任务约束**

- Anchor：某一时间快照中的节点表示。
- Positive：同一节点在自适应时间窗口内的跨时间表示。
- Negative：不同节点的跨时间对比对象；多尺度时间核依据 TCU 调整负样本权重，降低不可靠或结构不兼容比较的作用。
- 传统节点级负样本：保留节点级加权对比目标，并非无负样本方法。
- 真实标签与类别数：TCU 来自图结构和时间变化，自监督计算；原型分组依据不确定性，不是使用真实类别标签。原型数量等实现超参数仍需核查。
- 评价：5 个动态图节点分类数据集，以及 7 个异常检测数据集；其中真实异常标签用于下游异常检测评价。冻结线性分类协议未确认。

**后续阅读价值**

它提供了不同于静态节点相似度的关系可靠性判断方式：节点在不同时间的结构变化会影响其对比关系是否值得保持。迁移到静态图需要重新定义可靠性依据，不能直接照搬时间窗口。

### B-NEW-08 — Enhancing Heterogeneous Graph Contrastive Learning with Strongly Correlated Subgraphs

- 作者：Yanxi Liu, Bo Lang
- 年份与 venue：2023，ICONIP 2023；收录于 Springer Lecture Notes in Computer Science 14452，2024，86–102
- 论文：[Springer DOI 10.1007/978-981-99-8076-5_7](https://doi.org/10.1007/978-981-99-8076-5_7)
- 任务定位：异构图节点级 GCL，邻近参考。

**作者研究的问题**

部分节点级 GCL 主要使用同一节点跨视图表示作为正样本，未充分利用目标节点周围的结构和属性关系。

**核心学习思想**

该方法为每个目标节点选择一个由结构关系和属性信息共同确定的强相关子图，再利用子图编码对正负样本特征进行 feature shifting，以改善相近样本之间的区分。

其关键不只是增加邻居正样本，而是让目标节点相关子图参与正负样本特征的组织与调整。

**样本角色与任务约束**

- Anchor：目标节点。
- Positive：与目标节点相关的正样本及其特征表示；具体正样本集合定义需进一步核对全文。
- Negative：节点级对比中的负样本，并依据子图编码进行特征调整；精确候选池和完整负样本保留方式待核。
- 传统节点级负样本：论文明确涉及节点级正负样本，但当前可访问资料不足以确认完整负样本池是否原样保留。
- 真实标签与类别数：论文定位为无监督异构图表示学习；未发现正负样本构造使用真实类别标签或类别数的证据。
- 评价：异构图节点分类等实验；冻结线性分类协议未确认。

**后续阅读价值**

值得核查其强相关子图如何确定，以及 feature shifting 是改变样本表示、样本权重还是实际正负关系。由于当前方法细节仍有待全文核查，暂不对其与已有多正样本方法作强差异判断。

### B-NEW-09 — IGCLAPS: An Interpretable Graph Contrastive Learning Method with Adaptive Positive Sampling for scRNA-seq Data Analysis

- 作者：Weihua Zheng, Wenwen Min, Shunfang Wang
- 年份与 venue：2025，Bioinformatics 41(8)，btaf411
- 论文：[DOI 10.1093/bioinformatics/btaf411](https://doi.org/10.1093/bioinformatics/btaf411)
- 代码：[GitHub](https://github.com/ZhengWeihuaYNU/IGCLAPS)
- 任务定位：单细胞图聚类，不是一般属性图节点分类方法；作为软正样本关系分配的邻近参考。

**作者研究的问题**

单细胞图对比学习中，正样本关系不仅应依据同一细胞的跨视图表示，还需要考虑细胞之间的表达相似性和潜在聚类关系。

**核心学习思想**

IGCLAPS 使用双头图对比学习模块，同时学习细胞表示和聚类结果。Adaptive positive sampling 根据表达相似度，以及模型自身产生的软聚类标签，动态识别正样本对。

这是一种模型内部软关系反馈参与正样本构造的机制，而不是使用真实细胞类型标签构造正样本。

**样本角色与任务约束**

- Anchor：一个视图中的细胞节点。
- Positive：同一细胞跨视图表示，以及表达相似且软聚类关系相近的其他细胞。
- Negative：未被选为正样本的其他细胞；实例级对比保留细胞级对比对象，但完整负样本分母仍需核查。
- 传统节点级负样本：存在实例级细胞对比目标；精确负样本池待核。
- 真实标签与类别数：正样本选择使用模型生成的软聚类标签，不是人工真实标签。聚类头需要输出维度，具体聚类数如何确定应进一步核查，不能直接假定完全不需要类别数。
- 评价：单细胞聚类、可视化和差异表达分析；不是冻结节点表示后的线性分类。

**后续阅读价值**

值得关注其软聚类关系如何参与正样本动态更新，以及软标签是否比单纯表达相似度提供了独立的关系判断依据。由于任务是细胞聚类，不能直接视为符合当前节点分类目标的 GCL 方法。

---

## 2. 本轮覆盖的研究脉络

本轮新发现的工作主要补充了以下几类机制：

1. **负样本难度和多样性**：DropMix 使用局部结构与全局 PPR 关系评估难度，并通过部分表示混合生成额外困难负样本。
2. **负样本来源与视图关系**：DAENS 只使用跨视图负样本，改变了负样本池的组成方式。
3. **负样本可靠性与不确定性**：AD-RGCL、HGMS、HCUAN 和 UDGCL 分别从对抗视图可信度、自表达关系、上下文不确定性和跨时间结构变化等角度调整对比作用。
4. **训练过程中的动态负样本组织**：TSPCL 根据训练过程中的样本难度逐步挖掘困难负样本，并生成伪困难负样本。
5. **结构与属性共同确定关系对象**：Strongly Correlated Subgraphs 使用结构和属性选择目标节点相关子图，再调整正负样本特征。
6. **模型内部软关系参与正样本选择**：IGCLAPS 使用模型生成的软聚类标签与表达相似性共同识别正样本对，但其任务是单细胞聚类。

这些机制并不属于同一种负样本处理方式，也不应统一归纳成“假负样本检测”。其中有些改变负样本难度，有些改变负样本来源，有些改变关系可靠性，还有些直接改变正样本集合。

## 3. 未纳入直接候选池的相关工作

以下工作与 B 路线存在联系，但不符合本轮的任务边界，或当前证据不足，因此不分配 B-NEW 编号：

- **HPoolGCL: Augmentation-Free Cross-Granularity Graph Contrastive Learning With Hierarchical Pooling（2026）**：通过层次池化构造跨粒度对比关系。论文将其归为不使用显式负样本采样的方法，不能直接视为保留传统节点级负样本的方案；其损失中的冗余抑制机制需要与传统节点负样本严格区分。
- **Graph Contrastive Learning with Electrostatic Self-Adaptive Repulsion（CLEAR，2026）**：采用全局排斥机制替代大规模显式负样本池，不符合保留传统节点级负样本的要求。
- **Core-periphery Structure-aware Graph Contrastive Learning（CP-GCL，2026）**：根据核心—边缘结构调整节点贡献，但主要使用节点—图对比及特征打乱构造的负视图，不是传统节点—节点负样本组织；同时较依赖视图增强。
- **A Graph Contrastive Learning Algorithm Integrating Graph Transformer（GCL-GT，2025/2026）**：使用局部邻居正样本和非邻居负样本，任务表面上相关，但论文对负样本生成的描述存在不一致，且发表渠道和实验协议需要进一步核实，暂不列为优先候选。
- **Graph Contrastive Learning with Negative Sample Selection Strategy（GCNSS，2022）**：使用分类器信息指导负样本选择，但属于半监督方法，依赖真实标签，不符合当前预训练约束。
- **Self-Contrastive Graph Diffusion Network（SCGDN，2023）**：涉及图扩散与对比学习的协同优化，属于此前明确不作为本轮重点推进的路线。
- **AFANS（2024）**：使用 EMA 正样本与对抗生成负样本，但其核心评价对象是图级表示，不是节点级对比；只能作为图级负样本生成的邻近参考。
- **Layer-diverse Negative Sampling for Graph Neural Networks（2024）**：使用 DPP 选择多样化负样本，但其主要作用位置是 GNN 消息传递，而不是节点级 GCL 对比目标，不列为直接 GCL 候选。

---

## 4. 现阶段值得后续阅读的论文

不根据论文数量判断方向是否饱和。按照当前任务相关性和机制差异，建议优先顺序如下：

### 第一组：值得优先完整阅读

1. **TSPCL**：动态困难负样本挖掘、伪困难负样本生成，以及结构三元组辅助监督，机制组合较完整。
2. **DropMix**：同时使用局部与全局关系衡量负样本难度，并通过表示混合生成新负样本，值得核查实际损失和实现。
3. **HGMS**：多视图自表达关系如何参与节点关系判断，值得重点核查其软关系矩阵的实际作用。
4. **Strongly Correlated Subgraphs**：结构和属性共同确定节点相关子图，再调整正负样本特征，是一个不同于普通相似度排序的思路。

### 第二组：有价值，但任务适配需要额外判断

5. **AD-RGCL**：不对称视图约束与负样本去偏的组合值得核查。
6. **HCUAN**：高保真 anchor 与上下文不确定性负样本组织，适用于理解动态异构图。
7. **UDGCL**：通过节点结构变化判断跨时间对比可靠性，提供了动态关系视角。
8. **DAENS**：跨视图负样本池的组织方式值得了解，但不建议将其增强路线作为后续主线。

### 第三组：邻近任务参考

9. **IGCLAPS**：软聚类关系参与正样本选择，值得了解其软关系更新机制，但不能直接作为当前节点分类任务的方法候选。

---

## 5. 仍然缺少文献覆盖的部分

本轮不据此判断研究空白或方向饱和，只记录当前文献覆盖不足：

1. **一般静态同配属性图中的新型节点正样本组织仍相对不足。** 新发现的多种结构—属性联合正样本机制主要来自异构图或单细胞聚类；一般属性图中，除了已有 GPS、PMGCL、ASHGCL 等工作，本轮没有发现足够多具有明显不同学习思想的高质量新方法。
2. **负样本多样性仍有进一步覆盖空间。** DropMix 提供表示混合，DAENS 改变跨视图负样本池；但除这些方式外，能够同时考虑结构关系、属性关系和节点表示多样性的节点级 GCL 工作仍不多。
3. **软正负关系分配在一般属性图中的覆盖不足。** IGCLAPS 使用模型生成的软聚类关系，但任务是单细胞聚类；HGMS 使用自表达关系，但面向异构图。还缺少更多一般属性图节点级 GCL 的直接证据。
4. **动态节点对比角色调整主要出现在动态或异构图中。** HCUAN、UDGCL 等方法提供了不同机制，但它们依赖时间变化或异构关系，能否适用于静态同配属性图尚不能直接判断。
5. **冻结线性分类协议的信息仍不充分。** 多篇新候选虽然报告节点分类效果，但未明确说明编码器是否冻结、下游分类器是否仅为线性模型。后续精读时需要单独核实。

## 6. 本轮结论

本轮新增 9 篇候选论文，覆盖负样本难度与多样性、跨视图负样本池、软关系矩阵、渐进式负样本挖掘、上下文不确定性、跨时间关系可靠性，以及结构—属性共同参与的正负样本组织。

目前证据支持继续扩大 B 路线的机制覆盖，但不支持判断 B 路线已经饱和，也不支持仅凭这些论文确定某一种机制就是最值得研究的方向。

本轮没有进行 A/B 交叉分析，没有设计新方法，没有修改共享索引、状态、日志或学习机制索引。

## 2026-11-26 内部综合后的覆盖更正

见 [B 路线综合](PHASE3_B_SYNTHESIS_2026-11-26.md)。此前对正样本/软关系研究覆盖不足的判断仅针对当时新补论文及已核证据，并非一般属性图缺乏先例。NCLA、HomoGCL、Node Similarity、SIGNA 等已提供不同固定/软/随机关系及目标组织方式；NCLA/SIGNA 本轮补核原文与源码。B-NEW-02/04 已转正式条目 C1-197/200，其余保留原证据边界，不根据候选数判饱和，不机械追加精读。
