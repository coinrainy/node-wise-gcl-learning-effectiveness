# W005-F R23：逐节点样本/任务分配与训练动态组织拓展（2026-11-28）

## 0. 本轮定位与完成程度

R23延续R22的单图节点级跨尺度学习拓展，同时补查C3–C6，尤其关注：
- 每个节点使用什么正负样本；
- 每个节点当前执行哪一种学习任务；
- 不同学习任务在训练时间轴上如何调度；
- 多个任务如何共享表示、共享参数或只在训练后组合；
- 训练状态反馈究竟改变任务、样本、权重还是图增强。

**本轮取得实质进展，但R23部分完成。** 新增NHGMI、DiGCL、AdaGCL+三份单篇文档；复用CurGL、AutoSSL、GraphTCM已有完整文档，不重复建档。补充核查AdaGCL+作者代码，发现其公开训练路径明确使用真实标签监督。MS-CIA、DCLN、HeGCL完整正文仍未取得，不能把R22的证据缺口标成已解决。未训练、未复现、未构思方法、未进入整体综合或选题。

## 1. 逐节点样本选择：NHGMI（2024）

论文：Qing Li, Hang Ni, Yuanchun Wang, *NHGMI: Heterogeneous Graph Multi-view Infomax with Node-wise Contrasting Samples Selection*, Knowledge-Based Systems 289 (2024), 111520. [DOI](https://doi.org/10.1016/j.knosys.2024.111520)，[作者代码](https://github.com/Frederick-the-Fox/NHGMI)。

### 已确认的实际组织

- Meta-path视图：每条meta-path由独立GCN编码，semantic attention得到聚合meta-path表示；
- Network-schema视图：通过邻居类型内attention和类型间attention形成schema表示；
- 训练同时比较每条meta-path局部表示与聚合meta-path表示，以及schema表示与聚合meta-path表示；
- 每个节点根据相似度矩阵独立生成positive mask和negative mask；
- 代码中对角线被置为最大相似度，因此同一节点必在正样本集合；top-num_pos相似节点可成为额外正样本；相似度非正的其他真实节点进入负样本集合；
- denominator同时使用跨视图与同视图负相似度，两个方向对称优化。

### 重要辨析

NHGMI没有像CurGL那样给不同节点分配不同任务。它仍在同一个多视图对比目标内，**按节点分别决定哪些节点作为正样本、哪些节点作为负样本**。因此这是逐节点样本集合选择，不是逐节点任务路由。

作者代码的边界：
- get_hybrid_sim来自本机HeCo路径，公开NHGMI仓库未包含该模块，无法核实相似度矩阵的完整构成；
- rank_ratio、num_real_neg、gamma和neg_mask_random_add在当前主路径没有实际发挥其命名暗示的作用；旧rank负样本实现被注释，当前负掩码使用sim_mat>0阈值；
- 数据加载的pos矩阵在当前MultiContrast.cal路径没有被实际使用；
- 最终get_embeds只返回meta-path聚合表示，schema分支只参与训练；
- 预训练loss未直接使用标签，但验证函数每个epoch计算test指标，主脚本用包含test指标的metric.sum()选择checkpoint，存在测试集泄漏。

### 项目关系

它使用其他真实节点表示作为筛选后的负样本，较纯corruption目标更接近真实节点负关系要求；但它是异构信息网络方法，且负池只包含相似度非正的候选，不是传统全量其他节点负池。它不能直接作为普通同配属性图基线。

单篇文档：[NHGMI.md](w005_methods/NHGMI.md)。

## 2. 逐节点任务分配：CurGL（IJCAI 2025，复用F-R4）

复用：[CurGL.md](w005_methods/CurGL.md)。

CurGL根据每个节点当前聚类分配熵，将节点分配到两种实际目标：
- 低熵节点：执行节点—增强视图身份和簇中心对比；
- 其余节点：执行同身份跨视图InfoNCE，其他真实节点进入负样本池。

每轮增加聚类任务配额并重新按熵排序，因此节点当前执行哪一种任务会随训练状态改变。它不是单纯对两个loss设置动态权重，而是改变不同节点参与的比较对象。

但必须保留：
- 聚类任务中的负对象是其他簇中心，不是其他真实节点；
- 随配额增长，后期可能所有节点都进入聚类任务，传统真实节点负样本任务可能完全退出；
- k-means聚类数k的来源未明确证明与真实类别数无关；
- 作者没有冻结线性分类评价；
- 原文Eq13与Eq14/§4.3的alpha/beta对应顺序不一致，官方实现未取得。

因此CurGL是C5逐节点任务分配的直接例子，但不满足本项目完整训练约束。

## 3. 训练时间轴上的任务调度：DiGCL（NeurIPS 2021）

论文：Zekun Tong et al., *Directed Graph Contrastive Learning*, NeurIPS 2021. [正式全文](https://proceedings.neurips.cc/paper/2021/file/a3048e47310d6efaa4b1eaf55227bc92-Paper.pdf)，[作者代码](https://github.com/flyingtango/DiGCL)。

DiGCL以Laplacian perturbation改变有向图近似Laplacian的teleport probability，不直接删除原图节点/边。作者把不同扰动强度的视图对定义为多个contrastive sub-tasks，并用pacing function从容易到困难逐步切换。

关键区别：
- 每个子任务的目标始终是同一节点跨视图身份对比；
- 任务之间只改变视图扰动强度，不改变正负样本语义；
- 一个视图固定，另一个视图随任务变化；
- 同一encoder按时间顺序学习各任务，前一任务的参数延续到后一任务；
- 不是多个loss同时加权，也不是逐节点任务分配。

论文Eq12将另一视图中的其他真实节点作为负样本；但默认作者代码的semi_loss实际使用anchor同一视图中的其他节点作负样本，跨视图只保留同一节点正样本。代码注释明确写有no inter negative loss。默认训练调用semi_loss而非batched_semi_loss，故存在论文与公开实现的负池差异。

它是C6全局时间轴课程调度的节点级GCL例子，预训练无标签、下游冻结Logistic Regression；但目标为有向图，且作者代码/论文负池不一致，不直接适配普通无向同配图。

单篇文档：[DiGCL.md](w005_methods/DiGCL.md)。

## 4. 全局任务权重与任务关系：复用AutoSSL、GraphTCM

本轮重新核对F已有主文档，确认两者与CurGL、DiGCL、NHGMI承担不同的协调层次：

### AutoSSL（ICLR 2022）

复用：[AutoSSL.md](w005_methods/AutoSSL.md)。

五项自监督任务共享一个GCN encoder，各自拥有任务头；任务loss加权更新共享encoder。ES版本通过CMA-ES搜索全局任务权重，DS版本通过元梯度在线调整权重。外层使用伪同配性代理，而不是下游真实标签。它是**全局任务权重选择**，不是逐节点任务分配或时间课程。其任务包含DGI、图划分、伪聚类、节点对距离/属性关系预测；没有传统同身份节点InfoNCE负池，不能作为当前负样本约束下的直接方法。

### GraphTCM（ICML 2024）

复用：[GraphTCM.md](w005_methods/GraphTCM.md)。

GraphTCM先独立训练多种自监督任务，再用跨任务迁移损失比估计有方向的任务相关性，最后通过学习到的线性组合融合各任务固定表示。它没有共同训练所有任务的共享encoder，也不等于梯度冲突协调。它是**任务关系估计和训练后表示组合**，不是逐节点任务分配或epoch级任务调度。任务池包含重建、预测、DGI和SubgCon等，不是全部GCL；公开代码的Combiner还有未定义agg_weight的实现问题，不能把论文结果直接归因于当前仓库代码。

## 5. 动态增强参数：AdaGCL+（TPAMI 2025）

论文：Yili Wang et al., *AdaGCL+: An Adaptive Subgraph Contrastive Learning Toward Tackling Topological Bias*, TPAMI 47(9):8073–8087 (2025). [DOI](https://doi.org/10.1109/TPAMI.2025.3574354)，[正式摘要](https://pubmed.ncbi.nlm.nih.gov/40471729/)，[作者代码](https://github.com/YL-wang/AdaGCL_Plus)。

本轮找到并检查了作者公开SAINT/GraphSAGE和Cluster-GCN代码。它针对mini-batch子图采样造成的topological bias，论文摘要提出subgraph-granularity contrastive loss、Node-IB及根据downstream loss调整扰动参数。

但作者代码明确：
- 使用真实节点标签计算训练分类交叉熵；
- SAINT路径通过label equality构造positive mask、label inequality构造negative mask；
- 对比项与分类CE共同端到端更新encoder；
- 根据batch总loss变化调整edge-drop rate。

因此它是**监督节点分类中的动态增强强度调整**，不是无监督预训练，不是逐节点任务分配，也不是多个学习任务间的调度。公开代码的par参数被用于加权JSD-style对比项；没有足够证据将其等同于论文完整Node-IB公式。AdaGCL+不能计入本项目合规方法集合。

单篇文档：[AdaGCL_Plus.md](w005_methods/AdaGCL_Plus.md)。

## 6. 本轮形成的任务组织区分

| 组织层次 | 代表方法 | 实际改变什么 | 是否逐节点 |
|---|---|---|---|
| 节点级样本选择 | NHGMI | 每个节点的正/负候选集合 | 是 |
| 节点级任务分配 | CurGL | 每个节点当前执行实例判别还是聚类判别 | 是 |
| 全局时间课程 | DiGCL | 每个训练阶段采用哪种扰动强度的同一对比目标 | 否 |
| 全局任务权重 | AutoSSL | 不同自监督任务对共享encoder的权重 | 否 |
| 任务关系/后融合 | GraphTCM | 不同任务表示之间的迁移关系及训练后组合 | 否 |
| 动态视图参数 | AdaGCL+ | 根据监督训练loss调整图增强强度 | 否 |

这些机制不应笼统称为“动态多任务学习”。它们分别控制候选样本、节点任务、训练阶段、任务权重、任务表示关系和增强参数。

## 7. 对C1–C6覆盖的影响与本轮质量判断

- **C1/C2**：AutoSSL、GraphTCM已有完整文档，本轮确认全局任务权重与训练后任务相关性估计的差异；NHGMI、DiGCL补充节点级对比关系与负样本池的不同组织。
- **C3**：NHGMI的schema训练分支不进入最终读出；AutoSSL共享encoder多任务头；GraphTCM独立任务encoder后融合；DiGCL同一encoder跨阶段更新。这些是不同的表示职责组织。
- **C4**：CurGL的节点—簇中心关系、NHGMI的meta-path/schema视图补充了一些群体/结构层次证据，但不能据此宣布成员与群体学习覆盖充分。
- **C5**：本轮新增/复核两种不同逐节点机制：NHGMI按节点选样本，CurGL按节点分配任务。两者不可混为一谈。
- **C6**：DiGCL是时间轴上的任务课程；AutoSSL是任务权重元优化；CurGL是节点任务配额渐进变化；AdaGCL+是增强参数随监督loss变化。它们改变的对象不同。

**本轮质量判断：** C5/C6的覆盖得到实质补充，但仍缺少更多满足普通同配属性图、无标签预训练和传统真实节点负样本约束的直接方法。NHGMI是异构图，CurGL会让真实节点负任务在后期退出，DiGCL是有向图且论文/代码负池不一致，AdaGCL+是监督方法。不能把它们简单计作合规候选，也不能因这些边界否定逐节点样本选择或任务分配这一宽泛研究空间。

R23部分完成。MS-CIA、DCLN、HeGCL完整正文仍未取得；AdaGCL+只取得正式摘要与作者代码，未取得全文。没有进入整体综合、方法构思、选题或实验。

## 8. 下一轮 R24

继续拓展，不因本轮出现CurGL、NHGMI、DiGCL而收敛。优先：
1. 寻找普通同配属性图上的逐节点任务分配、逐节点样本集合选择或任务参与差异方法，尤其检查整个训练过程中是否保留真实节点负样本；
2. 继续补C3/C4：不同表示来源如何分工、共享、互补，训练参照与最终读出不一致的成熟方法，以及节点/群体表示之间是否有真正独立的判别任务；
3. 对MS-CIA、DCLN、HeGCL、AdaGCL+若出现可访问新来源再补核，不重复访问已确认不可读页面；
4. 继续区分任务选择、样本选择、任务权重、课程调度、增强参数更新，不将它们合并成一个“动态机制”类别。

仍处于论文覆盖与完整机制研究阶段，不进入整体综合、方法构思、选题或训练。
