# Phase 3 A 路线：属性与结构关系参与节点表示学习的文献扩展（第二轮）

日期：2026-11-26  
分支：`phase2/integrated-review`  
临时编号：A-NEW-10 至 A-NEW-22  
前序报告：[第一轮 A 路线扩展](PHASE3_A_LITERATURE_EXPANSION_2026-11-26.md)

## 1. 本轮范围与去重

本轮继续扩大 A 路线候选池，重点补充多视图表示交互、局部—全局联合表示、语义/结构多层次编码、节点表示的正负关系通道，以及不同图任务中的表示协调方式。

本轮再次检查了当前分支的 `literature/INDEX.csv`，没有重复登记已存在的 FA-GCL（C1-031）、COIN（C1-126）、结构熵 GCL（C1-129）、MTGCL（C1-136/C1-163）、MHGCL-HA（C1-114）、Ada-View（C1-141）、GCL-JAM（C1-024）等工作。它们虽然在本轮搜索中再次出现，但不作为新增候选。

本轮将新增工作分为三类：
- **较直接的节点级 GCL**：在一般属性图上进行无监督节点表示学习，或至少直接研究节点级多视图表示。
- **任务相邻的节点表示学习**：异构图、动态网络、多视图图数据等，保留其表示机制，但不等同于一般同配属性图。
- **其他图对比学习参考**：属性图聚类或多视图聚类，学习机制有参考价值，但任务目标和评价协议与当前研究不同。

不因论文包含增强、聚类或异构图而一概排除；同时不把这些任务直接算作符合当前约束的节点级方法。

---

## 2. 新增候选论文

### A-NEW-10 — Structure-augmentation and Attribute-aware Graph Contrastive Learning with Weak Information（SA-GCL）

- **作者**：Wen Li、Kai Yang、Kairong Li
- **年份 / venue**：2025，Knowledge-Based Systems 327，Article 114015
- **链接**：[论文](https://doi.org/10.1016/j.knosys.2025.114015)
- **作者关注的问题**：图数据可能同时存在结构缺失、属性信息不足、标签稀缺和非同配关系；单一视图难以同时利用长程属性关系、全局拓扑及属性关联。
- **核心机制**：构造四种互补图视图：原始图、利用长程邻居特征形成的 feature-completion graph、增强得到的 global-structure graph，以及基于节点属性关联构造的 attribute-aware graph。通过多视图联合对比学习协调不同视图，并额外使用 feature-completion graph 与原始图之间的 prototype contrastive alignment。
- **对节点表示的影响**：节点表示不再只来自原始拓扑或单一属性相似图；长程特征补充、全局结构和属性关联分别形成不同视图，再通过联合目标共同影响编码器。
- **任务与适配程度**：节点级 GCL，实验包括不同同配程度图上的节点分类和链路预测；研究目标与 A 路线接近，但作者重点面向弱信息和非同配图，不是专门针对一般同配属性图。
- **标签 / 类别数**：作者将方法描述为 GCL，并讨论标签稀缺问题；当前公开摘要与方法片段尚不足以确认所有训练路径是否完全不使用真实标签、伪标签或类别数，标记为**待核**。
- **负样本**：确认包含多视图对比与 prototype contrastive alignment；具体负样本集合、是否完整保留全体节点级负样本尚未核实。
- **评价**：九个真实数据集上的节点分类和链路预测；冻结线性分类协议未核实。
- **证据边界**：当前根据出版社摘要、引言及可访问方法片段整理，未完成官方代码审计。该方法以四视图构造和联合增强为主，作为 A 路线候选保留，不据此将“再增加一个视图”视为独立创新主张。

### A-NEW-11 — Global Augmentation and Local-aware Multi-view Graph Contrastive Learning（GL-GCL）

- **作者**：Wen Li、Kairong Li、Kai Yang
- **年份 / venue**：2025，Physica A: Statistical Mechanics and its Applications 673，Article 130685
- **链接**：[论文](https://doi.org/10.1016/j.physa.2025.130685)
- **作者关注的问题**：仅使用节点级局部对比容易忽略全局结构；已有局部视图也较少直接比较不同节点邻域所形成的子图关系。
- **核心机制**：把原图和增强后的全局结构图作为两个层次；每个层次同时构造局部和全局表示。局部视图通过节点排序选取语义子图，分别形成目标节点表示和平均池化后的子图表示；全局视图由共享 GNN 与 MLP 得到节点表示。总目标包含四类对比：全局 node-node、局部 node-node、局部 node-subgraph、局部 subgraph-subgraph。
- **对节点表示的影响**：节点表示同时受到自身在全局图中的位置、局部语义子图中的表示，以及子图整体表示的约束；不再只有同一节点跨增强视图的一种对应关系。
- **任务与适配程度**：一般图上的节点级 GCL，作者报告六个真实数据集的节点分类和链路预测结果；与当前节点级任务较接近。
- **标签 / 类别数**：论文称使用自监督 GCL，但具体训练代码中是否存在伪标签或类别数输入尚未核实。
- **负样本**：四类多尺度对比目标已确认；每个目标的负样本池、是否完整保留传统全节点级负样本尚待核实。
- **评价**：节点分类和链路预测；冻结编码器后的线性评价协议尚未核实。
- **证据边界**：已核对出版社摘要和可访问的方法说明。图增强、KNN 全局结构图和 PPR 子图是重要支撑机制；本轮保留它的核心参考价值在于局部节点、子图和全局节点表示之间的多层次交互。
- **2026-11-26 第二轮深入核查**：正式预览确认 KNN 保证至少 k 邻居、两个图层级分别以 PPR 生成语义子图、共享 GNN/MLP、四类对比对象；正式全文与 SSRN 16 页预印本下载均受限，GitHub 未找到可验证官方代码。具体 KNN 距离、正负样本、损失、最终读出、消融和冻结协议仍待核；不能推断为 InfoNCE。补读同作者 LS-GCL v1（三类 margin triplet 关系、PPR 子图），区分前序论文与 GL-GCL 的事实。详见 [GL-GCL 机制与证据报告](PHASE3_A_GLGCL_MECHANISM_REVIEW_2026-11-26.md)。

### A-NEW-12 — Simultaneously Local and Global Contrastive Learning of Graph Representations（SLGGCL）

- **作者**：Shuai An、Binsheng Hong、Zhaori Guo、Shunzhi Zhu、Kaibiao Lin、Fan Yang
- **年份 / venue**：2025，Engineering Applications of Artificial Intelligence 145，Article 110203
- **链接**：[论文](https://doi.org/10.1016/j.engappai.2025.110203)
- **作者关注的问题**：单一尺度表示难以兼顾局部邻居细节和全局结构语义，且只在一个尺度对比容易忽略图的多尺度性质。
- **核心机制**：结合边扰动、属性遮蔽和图扩散，分别构造局部子图视图和全局扩散图视图；再通过多层次对比目标联合学习局部与全局表示。
- **对节点表示的影响**：节点表示同时受局部子图和全局扩散视图约束，试图兼顾邻域细节与更大范围的结构语义。
- **任务与适配程度**：节点级图表示学习，面向节点分类；论文将方法定位为无监督学习，属于较直接的节点级候选。
- **标签 / 类别数**：作者声称无需额外标签成本，但完整预训练路径及是否使用类别数尚未核实。
- **负样本**：多层次对比已确认，具体负样本池和传统节点级负样本保留情况待核。
- **评价**：真实数据集上的节点分类；冻结线性评价协议待核。
- **证据边界**：当前依据出版社摘要和方法概述。它与 GL-GCL 都研究局部—全局关系，但 SLGGCL 更强调局部子图与全局扩散图的并行表示；GL-GCL 进一步显式加入 node-subgraph 与 subgraph-subgraph 对比。二者不能仅因都使用 local/global 而视为相同机制。

### A-NEW-13 — Towards Superior Graph Representation: A Multi-Level Cross-View Approach Integrating Information Bottleneck and Contrastive Learning（SR-CLIB）

- **作者**：Ruishuang Sun、Enguang Zuo、Xiaoyi Lv、Ziwei Yan、Chen Chen、Cheng Chen
- **年份 / venue**：2026，Applied Soft Computing 197，Article 115148
- **链接**：[论文](https://doi.org/10.1016/j.asoc.2026.115148)
- **作者关注的问题**：常见 GCL 主要进行单视图学习或跨视图对齐，较少同时考虑不同视图之间的关系，以及同一视图内部全局结构和局部细节之间的关系；不同层次的信息量也缺少协调。
- **核心机制**：构造两个增强视图，并从其中一个视图采样局部子图；采用双编码器分别处理不同视图和局部结构。目标包括两个增强全局视图之间的互信息最大化、全局视图与局部子图之间的互信息最大化，以及局部子图与未采样部分之间的信息差异控制；再通过信息瓶颈约束各层次信息量。
- **对节点表示的影响**：将跨视图关系和同一视图内部的全局—局部关系放入同一训练框架，节点表示同时受到跨视图一致性和局部结构信息约束。
- **任务与适配程度**：图表示学习，实验包含节点分类和图分类，属于 A 路线的直接机制参考；具体节点级实验协议仍需核查。
- **标签 / 类别数**：摘要强调对比式自监督学习，但预训练中真实标签、伪标签及类别数的完整使用情况待核。
- **负样本**：使用互信息/对比目标，具体负样本构造、是否保留传统节点级负样本尚待核。
- **评价**：十二个公开数据集，包含节点分类和图分类；冻结线性评价协议待核。
- **证据边界**：本轮根据出版社摘要和方法片段整理。信息瓶颈是其重要组成，但本轮不对其理论推导做评价；保留的核心参考是跨视图和视图内部不同尺度的联合表示学习。

### A-NEW-14 — HetDualCL: Dual-Encoder Contrastive Learning for Heterogeneous Graphs

- **作者**：Yangding Li、Jiawei Chai、Wenjie Zhang、Changwei Li、Xiangchao Zhao、Bingbing Xu、Shichao Zhang
- **年份 / venue**：2026，Neural Networks 203，Article 109205
- **链接**：[论文](https://doi.org/10.1016/j.neunet.2026.109205)
- **作者关注的问题**：异构图自监督方法常只利用单一信息视角或单一编码器，难以同时表达局部拓扑和多跳长程语义。
- **核心机制**：使用 network-schema view 表示局部拓扑，由增强 GNN 编码；使用 multi-hop view 表示长程语义，由 Gated Causal Convolutional（GCC）编码；通过跨视图对比目标联合优化两个编码器。
- **对节点表示的影响**：局部拓扑和多跳语义不再由单一编码器混合处理，而是分别形成表示，再通过跨视图目标建立联系。
- **任务与适配程度**：异构图上的自监督节点表示学习，实验包括 ACM、DBLP、Freebase、Academic 四个基准的节点分类和聚类。属于节点级 GCL，但不是一般同构属性图。
- **标签 / 类别数**：作者明确定位为 self-supervised learning；预训练真实标签和类别数使用情况仍需代码/全文核查。
- **负样本**：跨视图对比目标已确认，但具体负样本池及是否保留传统全节点级负样本尚未核实。
- **评价**：节点分类和聚类；冻结线性评价设置待核。
- **证据边界**：本轮根据出版社摘要和 PubMed 题录核查。它是局部结构编码器与长程语义编码器协同学习的直接异构图先例。

### A-NEW-15 — Toward Robust Heterogeneous Graphs Representation Learning via Multi-View Attention and Contrastive Learning（RoGAT）

- **作者**：Amin Nazari、Muharram Mansoorizadeh、Hassan Khotanlou
- **年份 / venue**：2026，Knowledge-Based Systems 352，Article 116946
- **链接**：[论文](https://doi.org/10.1016/j.knosys.2026.116946)
- **作者关注的问题**：异构图中只学习节点表示或只使用一种语义视图，难以同时建模节点、关系和元路径层面的信息；结构噪声和稀疏连接还会削弱表示稳定性。
- **核心机制**：建立 relation-level 与 meta-path-level 两个互补表示分支，分别通过关系感知注意力和元路径语义注意力编码；再通过跨视图对比目标建立联系，并使用自适应融合模块形成最终表示。
- **对节点表示的影响**：最终节点表示不仅融合不同视图的节点表示，还显式利用关系级和元路径级信息；融合权重随视图信息变化。
- **任务与适配程度**：异构图节点表示学习，实验包括 ACM、DBLP、IMDB 的节点分类和聚类。属于节点级 GCL 邻近工作，不是一般同构属性图。
- **标签 / 类别数**：当前摘要和方法片段未能确认真实标签、伪标签或类别数是否进入训练。
- **负样本**：跨视图对比目标已确认，但负样本定义尚未核实。
- **评价**：节点分类和聚类；冻结线性评价协议待核。
- **证据边界**：出版社摘要的 highlights 称跨视图对齐无需图增强，但正文概述又提到生成多个增强视图；这一处存在表述不一致，后续阅读需核实实际训练路径。本文保留其关系级、元路径级和节点级表示融合的机制参考价值。

### A-NEW-16 — CHMA-Net: Contrastive Triplet Networks for Heterogeneous Graph Representation Learning with Multiscale Augmentation

- **作者**：Xiuli Xiang、Huanhuan Chi、Xuchu Jiang、Zonggao Wang
- **年份 / venue**：2026，Expert Systems with Applications 325，Article 132665
- **链接**：[论文](https://doi.org/10.1016/j.eswa.2026.132665)
- **作者关注的问题**：异构图具有多类型关系和高阶语义，普通增强策略难以同时保持语义、结构和特征信息的一致性。
- **核心机制**：从语义、结构和特征三个维度构造多尺度视图：元路径语义增强、拓扑重构和特征扰动；使用三分支 GNN 编码，再通过跨视图和跨网络双重对比目标联合优化，并在节点和图层面建模多尺度语义一致性。
- **对节点表示的影响**：节点表示同时接受语义视图、拓扑视图和特征视图的约束；三分支编码和跨网络对比使不同来源表示相互影响，而不是简单拼接。
- **任务与适配程度**：异构图节点表示学习，实验包括五个基准上的节点分类和聚类。属于节点级 GCL 邻近参考。
- **标签 / 类别数**：作者将其定位为 self-supervised GCL；真实标签、类别数和伪标签在预训练中的使用情况待核。
- **负样本**：采用 triplet network、cross-view 和 cross-network contrastive objective；具体负样本对象和传统节点级负样本池是否保留待核。
- **评价**：节点分类和聚类；冻结线性评价协议待核。
- **证据边界**：本轮根据出版社摘要和可访问方法片段整理。其主要贡献同时涉及多视图构造和三分支编码，不能简单等同于普通双视图融合。

### A-NEW-17 — Leveraging Contrastive Learning for Enhanced Node Representations in Tokenized Graph Transformers（GCFormer）

- **作者**：Jinsong Chen、Hanpeng Liu、John E. Hopcroft、Kun He
- **年份 / venue**：2024，NeurIPS 2024
- **链接**：[NeurIPS 论文](https://papers.nips.cc/paper_files/paper/2024/file/9be39b35906526b8d240056daac72c6f-Paper-Conference.pdf) · [arXiv](https://arxiv.org/abs/2406.19258)
- **作者关注的问题**：已有 tokenized graph Transformer 往往只选择与目标节点相似度高的少数节点作为 token，低相似节点携带的差异信息被忽略。
- **核心机制**：分别根据属性相似度和拓扑相似度，为每个目标节点构造正 token 序列和负 token 序列。正序列选择 top-k 相似节点，负序列从剩余节点中采样。两个序列分别进入 Transformer 分支，得到正、负信息表示；最终节点表示采用正 token 表示减去负 token 表示的 signed readout，并配合对比目标训练。
- **对节点表示的影响**：节点表示不是只聚合相似节点，而是显式保留相似节点提供的共同信息和不相似节点提供的差异信息，并通过正负 token 表示的差分形成最终节点表示。
- **任务与适配程度**：一般属性图上的节点分类方法，实验覆盖同配和异配图；但不是无监督节点级预训练方法。
- **标签 / 类别数**：训练目标明确包含节点分类交叉熵 `L_ce`，与对比损失联合优化；真实标签参与训练，类别数用于分类器输出，因此不符合当前无监督预训练约束。
- **负样本**：属性与拓扑两种空间都显式构造负 token；对比目标将目标节点表示与正 token 均值拉近、与负 token 表示区分。它不是标准 GRACE 全节点负样本池。
- **评价**：端到端节点分类准确率，不是冻结编码器后的线性分类。
- **独立参考价值**：尽管任务不适配，它提供了一个不同于常规融合的表示组织方式：正关系和负关系先分别编码，再以 signed readout 形成节点表示。

### A-NEW-18 — Deep Attributed Graph Clustering with Feature Consistency Contrastive and Topology Enhanced Network（FCC-TEN）

- **作者**：Xin Huang、Fan Yang、Guanqiu Qi、Yuanyuan Li、Ranqiao Zhang、Zhiqin Zhu
- **年份 / venue**：2024，Knowledge-Based Systems 305，Article 112634
- **链接**：[论文](https://doi.org/10.1016/j.knosys.2024.112634)
- **作者关注的问题**：属性编码与拓扑编码来自不同网络，直接融合可能无法同时保持两者的独立性和一致性；单纯线性融合也难以处理两类信息质量差异。
- **核心机制**：AE 学习属性表示，GAT 学习拓扑表示；Fusion Graph Convolutional Auto-encoder（FGC-AE）融合 AE 各层属性表示并补充拓扑信息；Feature Consistency Contrastive 模块通过两个 MLP，在特征层和标签/聚类分配层约束 AE 与 GAT 表示的一致性，同时保留两个编码器的独立性。
- **对节点表示的影响**：不是把属性和结构表示直接压成一个相同空间，而是让两个编码分支保留各自特点，再用一致性目标建立联系。
- **任务与适配程度**：属性图深度聚类，不是标准无监督节点级 GCL 和冻结线性分类任务。
- **标签 / 类别数**：方法输出聚类分配；摘要提到 label-level consistency，但该 label 是真实标签还是模型聚类分配需要全文核查。聚类数依赖待核。
- **负样本**：包含 feature-level 和 label-level consistency contrastive，但是否存在传统节点级负样本池未核实。
- **评价**：五个改进属性图数据集上的聚类评价，不是冻结线性分类。
- **独立参考价值**：适合作为“保持两个编码器的独立性，同时提取一致信息”的邻近表示学习参考；不能直接当作当前节点级 GCL 方法。

### A-NEW-19 — Multi-Scale Graph Contrastive Learning for Community Detection in Dynamic Graphs（MSGCL）

- **作者**：Min Teng、Chao Gao、Xianghua Li、Zhen Wang、Kefeng Fan、Vladimir I. Nekorkin
- **年份 / venue**：2026，Information Processing & Management 63(2)，Article 104410
- **链接**：[论文](https://doi.org/10.1016/j.ipm.2025.104410)
- **作者关注的问题**：动态网络中单一视图容易受到噪声影响，节点表示还需要同时考虑局部关系、全局结构和时间变化。
- **核心机制**：融合邻居重叠相似度与拓扑结构相似度增强图特征；两个独立 GCN 分别学习局部节点表示和全局图表示；通过 local-local 与 local-global 对比学习形成多尺度表示；最后使用 LSTM 建模节点表示随时间的平滑变化。
- **对节点表示的影响**：节点表示同时受到局部节点关系和全局图关系约束，并通过时间模块处理跨时间片变化。
- **任务与适配程度**：动态网络社区检测，不是静态一般同配属性图节点分类；作为局部—全局表示协同的邻近参考。
- **标签 / 类别数**：社区检测任务，论文报告 NMI/ARI；是否使用已知社区数、真实标签或伪标签参与训练尚待核。
- **负样本**：local-local 和 local-global 对比已确认，具体负样本对象和传统节点级负样本池待核。
- **评价**：六个真实动态图和四个合成动态图上的社区检测指标，不是冻结线性分类。
- **独立参考价值**：其局部节点—全局图的表示交互与普通跨视图节点对齐不同，值得作为多尺度表示组织的参考。

### A-NEW-20 — Position-Aware and Degree-Adaptive Graph Neural Networks for Multi-View Representation Learning（PDGNN）

- **作者**：Haiyao Su、Yuhong Chen、Jielong Lu、Aiping Huang、Shiping Wang
- **年份 / venue**：2026，Knowledge-Based Systems，Article 115997
- **链接**：[论文](https://doi.org/10.1016/j.knosys.2026.115997)
- **作者关注的问题**：多视图图学习往往侧重视图内传播，忽略视图之间的高阶关系；传统 GNN 对节点度数差异和结构位置建模不足，静态融合也难以适应视图差异。
- **核心机制**：通过 K-step random-walk return probability 构造各视图的多尺度结构位置签名；使用相似度引导的投影策略融合跨视图结构签名；引入动态 degree encoding 和 kernel-enhanced graph convolution 调整消息权重；最后用全局视图注意力和特征级 gating 进行层次融合，并加入跨视图对比目标。
- **对节点表示的影响**：节点表示同时编码多视图中的结构位置、节点度数和视图特异信息；最终表示由全局视图注意力和特征门控共同形成。
- **任务与适配程度**：多视图图表示学习，数据集包含 GRAZ02、Hdigit 等多视图数据，不是一般单一同构属性图。
- **标签 / 类别数**：关键词和实验设置指向 semi-supervised classification；真实标签用于下游分类，类别数用于分类器配置。具体对比目标是否只在训练集标签下优化尚待核。
- **负样本**：跨视图对比目标已确认，负样本定义未核。
- **评价**：多视图分类任务，不是冻结单图编码器后的线性节点分类。
- **独立参考价值**：跨视图结构位置编码、节点度数调节和层次融合构成一套完整的多视图表示组织方式，适合作为邻近参考。

### A-NEW-21 — Multi-View Contrastive Deep Subspace Clustering for Attributed Graph（MvCDSC）

- **作者**：Yanglan Gan、Zhengtian Gu、Guangwei Xu、Guobing Zou
- **年份 / venue**：2025，Expert Systems with Applications
- **链接**：[论文](https://doi.org/10.1016/j.eswa.2025.130921)
- **作者关注的问题**：多视图属性图聚类中，只从最终层表示构造自表达系数矩阵会忽略网络浅层和深层的多尺度关系，也难以保持不同视图的共享与特异信息。
- **核心机制**：使用 view-specific 与 shared graph autoencoder 分别学习视图特异表示和跨视图共享表示；在浅层和深层之间对齐自表达系数矩阵，形成多尺度一致性约束；直接对自表达系数矩阵进行对比学习，并用伪标签定义正样本、假负样本和负样本。
- **对节点表示的影响**：除节点 embedding 外，还把节点之间的自表达关系矩阵作为学习对象；不同层次的关系矩阵共同约束最终聚类表示。
- **任务与适配程度**：多视图属性图聚类，不是当前标准节点级 GCL。
- **标签 / 类别数**：对比关系依赖伪标签；聚类数设置及其是否依赖真实类别数待核。
- **负样本**：有正、假负和负关系，但作用对象是自表达系数矩阵，不等同于传统节点级 InfoNCE 负样本池。
- **评价**：节点聚类指标，不是冻结线性节点分类。
- **独立参考价值**：它展示了对比学习可以直接作用于节点关系矩阵，而不只作用于节点 embedding；同时将浅层和深层关系矩阵纳入一致性约束。

### A-NEW-22 — Partially View-Aligned Representation Learning via Cross-View Graph Contrastive Network（PVA-CVGCL）

- **作者**：Yiming Wang、Dongxia Chang、Zhiqiang Fu、Jie Wen、Yao Zhao
- **年份 / venue**：2024，IEEE Transactions on Circuits and Systems for Video Technology 34(8)，7272–7283
- **链接**：[论文](https://doi.org/10.1109/TCSVT.2024.3376720)
- **作者关注的问题**：多视图数据存在部分样本无法跨视图对齐的情况，要求所有视图中的所有样本一一对应会损失有效信息。
- **核心机制**：使用 view-specific autoencoder 学习每个视图的独立表示，再通过 cross-view graph contrastive module 进行 cluster-level alignment；将视图对齐扩展到多个视图，而不是只做两个视图之间的逐样本对齐。
- **对表示学习的影响**：保留视图特异表示，再通过图级/簇级关系建立跨视图联系，适合研究“部分对应时如何协调不同表示空间”。
- **任务与适配程度**：部分对齐多视图数据上的表示学习，实验为多视图聚类和分类；它不是单一属性图上的节点级 GCL。
- **标签 / 类别数**：当前公开摘要不足以确认训练标签、伪标签和聚类数使用情况，待核。
- **负样本**：跨视图图对比模块已确认，但其对比对象主要是 cluster-level alignment，不等同于传统节点级负样本机制。
- **评价**：多视图聚类和分类，不是冻结节点表示线性分类。
- **独立参考价值**：适合作为跨视图不完全对应情况下的表示协调参考，不作为当前任务直接候选。

---

## 3. 本轮新增的表示学习方式

本轮新增工作进一步扩展了 A 路线的表示组织范围：

1. **四视图互补编码**：SA-GCL 将特征补充、全局结构、属性关联和原始图放入联合学习。
2. **节点—子图—全局图多层次表示**：GL-GCL 和 SLGGCL 同时使用局部节点、局部子图和全局结构表示；其中 GL-GCL 明确包含 node-node、node-subgraph、subgraph-subgraph 等对比。
3. **跨视图与视图内层次联合优化**：SR-CLIB 将两个全局视图和同一视图内的全局—局部关系一起优化。
4. **局部拓扑与长程语义双编码**：HetDualCL 使用不同编码器分别形成局部结构和多跳语义表示。
5. **节点—关系—元路径多层次融合**：RoGAT 将关系级与元路径级表示共同用于最终节点表示。
6. **多尺度语义、结构、特征三路表示**：CHMA-Net 通过三分支 GNN 和跨网络对比联合优化不同来源的表示。
7. **正负关系分别编码后再形成节点表示**：GCFormer 将正 token 和负 token 分开编码，采用 signed readout 形成节点表示；但训练使用真实标签。
8. **属性与拓扑表示保持独立并建立一致性**：FCC-TEN 让 AE 与 GAT 表示保留各自特点，再进行特征层和聚类分配层的一致性学习。
9. **局部节点表示与全局图表示的时间协同**：MSGCL 将 local-local 和 local-global 对比与动态时间建模结合。
10. **多视图结构位置与节点度数联合编码**：PDGNN 通过跨视图结构签名、degree encoding 和层次注意力形成统一表示。
11. **直接在关系矩阵上做跨层次学习**：MvCDSC 对浅层/深层自表达系数矩阵进行一致性约束和对比学习。
12. **部分视图对应关系下的簇级对齐**：PVA-CVGCL 保留视图特异表示，再建立跨视图簇级联系。

这些方法解决的并不是同一个问题：有的改变表示来源，有的改变学习单位，有的改变表示间约束方式，还有的改变不同粒度表示如何共同参与训练。不能只用“多视图融合”概括它们。

## 4. 与当前任务的接近程度

### 较直接或值得优先核查

- **SA-GCL**：一般图上的节点级 GCL，属性与结构形成四种视图；真实标签、负样本和冻结线性评价仍待核。
- **GL-GCL**：节点级自监督 GCL，局部节点、子图和全局结构共同参与；负样本和冻结线性协议待核。
- **SLGGCL**：节点级局部—全局多层次对比；作者声称无监督，但协议细节待核。
- **SR-CLIB**：节点级和图级任务都有实验，跨视图与全局—局部表示联合优化；预训练标签及负样本协议待核。
- **HetDualCL**：节点级自监督 GCL，但面向异构图。
- **CHMA-Net**：异构图节点级自监督 GCL，包含多视图、多分支和多尺度对比；传统节点负样本协议待核。

### 任务邻近，但不应直接视为当前方案

- **RoGAT、PDGNN**：多视图/异构图表示学习，任务或监督协议与一般同配属性图不同。
- **MSGCL**：动态图社区检测。
- **FCC-TEN、MvCDSC**：属性图或多视图图聚类，包含聚类分配或伪标签机制。
- **PVA-CVGCL**：部分对齐的多视图数据，不是单一属性图上的节点级 GCL。
- **GCFormer**：一般属性图节点分类，但使用真实标签联合训练，不符合无监督预训练约束。

## 5. 本轮仍缺少的覆盖

- 一般同构同配属性图中，**不依赖标签和类别数、保留传统节点级负样本、使用冻结线性评价**的多层次表示组织工作仍然较少。
- 多数局部—全局方法仍以增强和扩散构造视图为重要入口；不以增强为主要创新、但能让属性和结构表示自然交互的节点级方法仍需补充。
- 共享表示与视图特异表示如何在同一节点 embedding 中共同形成，除了 MGRD、HeCo++、FCC-TEN 等，仍需寻找更多不同机制。
- 关系矩阵、子图表示、节点表示、图级表示之间的联合学习方式值得继续补充；但必须区分这些目标是否真正回传并改变节点编码器。
- 异构图、多视图聚类、动态图和监督节点分类提供了大量相邻机制，但不能替代当前任务的直接证据。

以上是检索覆盖情况，不是创新空白判断，也不表示 A 路线已经饱和。

## 6. 已遇到但未作为新增候选登记的论文

- **FA-GCL**：已在索引 C1-031，2026 Neural Networks；本轮重新确认其主要贡献是动态 dropout 与 SVD 特征增强，不重复登记。
- **COIN**：已在索引 C1-126，2026；连续正交增强与信息平衡，不重复登记。
- **Structural entropy based GCL**：已在索引 C1-129，不重复登记。
- **MTGCL**：已在索引 C1-136/C1-163，不重复登记。
- **MHGCL-HA**：已在索引 C1-114，不重复登记。
- **Ada-View**：已在索引 C1-141，不重复登记。
- **GCL-JAM**：已在索引 C1-024，不重复登记。
- **MDGCL**：本轮检索到多视图扩散增强和局部—局部对比，但其主要机制与此前明确排除的图传播/扩散与对比学习协同路线重叠，因此不作为本轮新增候选推进。
- **GCVR**：主要是图级图分类，且核心包含 cross-view reconstruction；不作为本轮节点表示学习候选。

## 7. 本轮结论与仓库修改范围

- 新增 13 篇候选，临时编号 A-NEW-10 至 A-NEW-22。
- 新增工作涵盖四视图互补、局部—全局多尺度、跨视图信息瓶颈、双编码器、关系/元路径层次融合、正负 token 分离、聚类表示矩阵对比和部分视图对齐。
- 候选中有一般属性图节点级 GCL，也有异构图、动态网络、多视图聚类和监督节点分类邻近工作；已明确标记任务边界。
- 未进行系统全文精读、完整代码审计、A/B 交叉比较、研究空白判断或方法设计。
- 本轮仅新建本报告，未修改 `literature/INDEX.csv`、`STATE.md`、`LOG.md`、学习机制索引、main 或其他研究分支。
