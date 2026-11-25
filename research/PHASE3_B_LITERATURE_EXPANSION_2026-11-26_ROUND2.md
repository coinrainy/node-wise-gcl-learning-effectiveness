# 候选一第三阶段：B 路线文献扩展（第二轮，2026-11-26）

## 0. 本轮范围

- 仓库：coinrainy/node-wise-gcl-learning-effectiveness
- 分支：phase2/integrated-review
- 前序报告：[PHASE3_B_LITERATURE_EXPANSION_2026-11-26.md](PHASE3_B_LITERATURE_EXPANSION_2026-11-26.md)
- 本轮新增临时编号：B-NEW-10 至 B-NEW-15。
- 本轮只创建本报告；不修改 literature/INDEX.csv、STATE、LOG 或 LEARNING_MECHANISM_INDEX。

本轮在前序报告基础上，继续检索节点级正样本关系、动态负样本组织、属性—结构联合关系、局部子图正对象，以及聚类/异构图中的邻近样本组织方式。已检查现有 INDEX.csv 和前序 B 路线报告，以下六篇均未在当前索引及前序 B-NEW-01 至 B-NEW-09 中登记。

### 本轮再次去重的已收录工作

- GPS（C1-011）、PUGCL（C1-019）、UAFGCL（C1-120）、DPCAC（C1-113）、SIGNA（C1-192）、ASFS（C1-030）、HAUL（C1-036）、CL-GCL（C1-034）、GBGCL（C1-133）等。
- Revisiting Positive Samples in Graph Contrastive Learning: From the Perspective of Message Passing 已收录为 C1-013，且其核心与此前明确排除的图传播—对比学习协同路线重叠，本轮不重新推进。
- Graph contrastive learning with virtual nodes for few-shot semi-supervised classification 本轮重新发现，但其标签引导虚拟节点和监督对比不符合无监督预训练要求，不列入直接候选。

---

## 1. 新增候选

### B-NEW-10 — AdNGCL: Adaptive Negative Scheduling for Graph Contrastive Learning（v2 版本复核）

- 当前依据：**arXiv:2605.03076v2（2026-10-13）**，[v2 PDF](https://arxiv.org/pdf/2605.03076v2)。
- 作者：Adnan Ali、Jinlong Li、Syed Muhammad Israr、Guanghua Yang、Ali Kashif Bashir、Mohammed Ameen。
- 当前发表状态：v2 首页标注“submitted to the IEEE for possible publication”；尚未确认正式发表 venue。
- 版本说明：本报告最初记录的是 v1。v2 不只是增加数据集或作者，而是重构了负样本管理框架；以下内容**取代本报告原 B-NEW-10 的 v1 机制描述**。
- 代码：此前报告指向的 `mhadnanali/AdNGCL` 当前仍无法访问（404）；v2 PDF 未发现可用官方代码链接。暂时无法完成代码核查。

**v2 的核心问题与机制**

v2 将负样本管理明确拆成两个不同数量：

1. 每个 anchor 可用的候选负样本池容量 (K)；
2. 当前实际参与 InfoNCE 优化的 active negative 数量 (B^{(t)})。

每个 anchor 维护固定容量 (K=256) 的候选池，其中 same-view 和 cross-view 候选各占一半。每个对比方向分别根据当前 anchor-candidate cosine similarity 将候选划分为 easy、intermediate、hard 三类，并随表示变化周期性重新排序。

HANS 为每类维护使用比例 (eta_c)，实际参与损失的数量为 (B_c^{(t)}=operatorname{round}(eta_c K_c))。其训练响应信号按 active 数量归一化，衡量该类负样本与正样本之间的相似度竞争；当最近窗口信号相对前一窗口下降不足阈值（(gamma=0.99)）时，增加该类别的 active exposure。

调度按 hard → intermediate → easy 轮换。实验配置为 1000 epoch，前 20% 为 bootstrap，20%—80% 允许 HANS 调整，每 20 epoch 一次调度机会，三类各有 10 次机会。所有类别从 (eta_0=0.05) 开始，比例只增加、不减少。

除 HANS 外，v2 还包括：
- **Reliability-aware Candidate Refresh（RCR）**：候选在两个对比方向中的负相似度都达到或超过正样本相似度时，才标记为 positive-like；尝试在同一难度类别、同一视图角色内替换，并尽量保持双向难度。
- **Within-category diversity refresh**：每隔若干调度间隔，在同一难度类别中交换部分 active candidate 身份，不改变该类别 active 数量。

最终使用标准对称节点级 InfoNCE，只有当前 active negatives 进入分母。HANS 的响应信号停止梯度，仅用于调度，不是新增的表示学习损失。

**样本角色与任务约束**

- Anchor：一个视图中的节点表示。
- Positive：同一节点在另一增强视图中的表示。
- Negative：其他节点在同视图或跨视图中的表示；每个 anchor 使用有界候选池，再由 HANS 控制实际参与损失的子集。
- 传统节点级负样本：保留标准节点级负样本和对称 InfoNCE；但不是每个 anchor 都使用全体 (N-1) 个节点，而是先维护固定容量 (K=256) 的候选池。
- 真实标签/类别数：论文将表示学习定位为完全无监督；HANS、难度分层和 RCR 均不使用真实标签或类别数。
- 评价：10 个图数据集；预训练后冻结 encoder，使用线性分类器，10%/10%/80% train/validation/test 划分。线性分类器每 20 epoch 用验证 Micro-F1 选择 checkpoint；常规 GCL 超参数也依据验证性能选择。验证标签用于下游模型/超参数选择，不用于预训练梯度、HANS 调度或 encoder 的验证集 early stopping；测试集只作最终评价。

**与 NegAmplify、ProGCL 的关系**

- 与 NegAmplify 一样，AdNGCL 管理 easy/intermediate/hard 三类负样本的数量；v2 的实质区别是将候选池容量和 active exposure 分开，并使用类别专属的训练响应信号决定是否增加每类参与优化的数量。
- 与 ProGCL 的负样本可靠性估计和渐进引入不同，AdNGCL 的核心是 active exposure 控制；RCR 是候选维护机制，不是 ProGCL 的 BMM 后验概率建模。
- 因此不能简单称它“重复 NegAmplify”，也不能忽略它与既有难度分层和负样本课程机制的连续关系。

**作者实验与当前证据边界**

v2 报告 10 个数据集，8 个数据集取得最高平均 Micro-F1，最多比第二名高 1.30 个百分点；并提供组件消融、敏感性、调度与可靠性诊断及计算分析。论文仍为提交 IEEE 的预印本；未找到可访问官方代码，故无法独立核实实现、训练脚本、数据划分和基线复现。

**后续阅读价值**

AdNGCL v2 值得深入研究。它直接保留节点级 InfoNCE，且研究对象从“选哪些负样本”进一步推进到“候选可用容量与实际训练曝光如何分离、如何随训练响应变化”。下一轮应重点核查 (D_c) 是否真正反映学习进展而不只是当前难度、单调增加的曝光是否合理、RCR 与多样性刷新是否必要，以及作者实验能否将 HANS 的贡献与其他机制区分开。当前不据此设计新方法或判断 B 路线饱和。

**正文深读更新（2026-11-26，C1-198）：** 见 [AdNGCL v2 完整机制研究](PHASE3_B_ADNGCL_V2_MECHANISM_REVIEW_2026-11-26.md)。HANS 的 D_c 跨全部节点/双方向平均，控制全图共享 E/I/H 利用率，并非逐节点调度；默认步长 .095 固定（非 v1 的动态步长）。RCR 同双向难度/角色替换，无合格替代时保留原候选；同组刷新保持 active 数量。Table III/IV 已读，No Gate 平均下降 .13 pp、No Swap .21 pp；门控效果与累计负样本数量未充分解耦。论文协议确认，代码未找到、S1 未取得。该条转入正式索引 C1-198，method_verified。

### B-NEW-11 — Graph Contrastive Learning with Multiple Information Fusion（C-AFGCL）

- 作者：Xiaobao Wang、Jun Yang、Zhiqiang Wang、Dongxiao He、Jitao Zhao、Yuxiao Huang、Di Jin
- 年份与 venue：2025，Expert Systems with Applications 268，126129
- 论文：[DOI 10.1016/j.eswa.2024.126129](https://doi.org/10.1016/j.eswa.2024.126129)
- 任务定位：一般属性图上的无监督节点级 GCL，直接相关。

**作者研究的问题**

作者认为增强式 GCL 可能破坏原始拓扑；而一些无增强方法通过 kNN 或聚类选择正样本，仍需人工设置相似节点数量或其他参数。论文尝试直接使用图中的局部连接关系形成对比样本。

**核心学习思想**

C-AFGCL 直接采用局部拓扑定义正负关系：

- 对每个 anchor，将其一阶邻居作为正样本；
- 将其他节点作为负样本；
- 不依赖随机图增强或额外的 kNN 正样本搜索。

在此基础上，作者增加全局传播矩阵补充高阶关系，并通过属性重建分支缓解节点自身信息损失。

**样本角色与任务约束**

- Anchor：目标节点。
- Positive：anchor 的一阶邻居节点。
- Negative：除 anchor 自身及正样本集合外的其他节点。
- 传统节点级负样本：保留，且论文摘要明确将其他节点直接作为负样本。
- 真实标签/类别数：作者将方法定位为无监督 GCL；样本关系由一阶邻接定义，没有发现训练正负样本构造使用真实标签或类别数的证据。
- 评价：6 个属性图上的节点分类；论文报告相对 GRACE 和 AFGRL 的性能结果。冻结编码器后具体使用何种线性分类器，本轮可访问材料尚未完全确认。

**与已有工作的关系及注意事项**

“一阶邻居作为正样本”并非新机制，LOCAL-GCL、NCLA 等工作已有直接先例。C-AFGCL 的推进重点是将该关系定义放入完全无增强框架，并与全局信息补充、节点属性重建共同组织。

属性重建是其辅助分支，不应将它作为本项目的核心候选机制；本轮只把它作为正负样本组织的直接相关工作记录。若后续阅读，重点应核查其对比目标与其他邻居多正样本方法究竟有何实质差异，而不是仅凭论文新发表就视为新的正样本定义。

### B-NEW-12 — Heterogeneous Graph Neural Networks using Self-supervised Reciprocally Contrastive Learning（HGCL）

- 作者：Cuiying Huo、Dongxiao He、Yawen Li、Di Jin、Jianwu Dang、Witold Pedrycz、Lingfei Wu、Weixiong Zhang
- 年份与 venue：2025，ACM Transactions on Intelligent Systems and Technology 16(1)，24:1–24:21
- 论文：[DOI 10.1145/3706115](https://doi.org/10.1145/3706115)
- 早期版本：[arXiv:2205.00256](https://arxiv.org/abs/2205.00256)，2022 年已公开；因此 2025 是期刊发表时间，不应将其核心思想误记为 2025 年首次提出。
- 任务定位：异构图上的自监督节点级 GCL，邻近参考。

**作者研究的问题**

异构图的节点属性和拓扑结构都可能包含噪声。仅依赖拓扑关系或仅依赖属性关系构造对比样本，可能无法识别可靠的节点关系。作者希望让属性相似性和元路径结构相关性共同参与正负样本选择。

**核心学习思想**

HGCL 构造属性引导视图和拓扑引导视图，并采用 reciprocal contrastive optimization 相互增强。

对目标节点 \(v_i\)，额外正样本必须同时满足：

1. 属性相似度达到阈值 \(\epsilon_a\)；
2. 元路径拓扑相关性达到阈值 \(\epsilon_t\)。

其正样本集合为：

\[
P(i)=\{v_j\mid s_{ij}\geq\epsilon_a
\land T_i(v_j)\geq\epsilon_t,\ j\neq i\}
\]

负样本集合则采用相反条件的并集：

\[
N(i)=\{v_j\mid s_{ij}<\epsilon_a
\lor T_i(v_j)<\epsilon_t,\ j\neq i\}
\]

同一节点在两个视图中的表示仍然构成基础正关系。

**样本角色与任务约束**

- Anchor：目标类型节点。
- Positive：同一节点的跨视图表示，以及同时满足属性相似和元路径拓扑相关阈值的其他节点。
- Negative：属性相似度或拓扑相关性至少有一项未达到阈值的其他节点。
- 传统节点级负样本：保留；除正样本集合外的节点仍作为负样本参与节点级对比。
- 真实标签/类别数：预训练样本选择由属性相似度、元路径相关性和阈值决定，没有发现真实标签或类别数进入预训练的证据。
- 评价：ACM、Yelp、DBLP、AMiner 等异构图节点分类与聚类。节点分类使用冻结表示上的线性 SVM；下游标签用于训练和测试分类器，而不是用于预训练样本选择。

**与已有工作的关系及注意事项**

这是一个值得保留的异构图直接先例。其关系定义是属性与结构条件的交集扩展正样本、并集定义负样本；它与 ASHGCL 的属性/结构正样本并集、FD4GCL 的双条件假负样本修正并不相同。

需要注意它依赖异构节点类型和预定义元路径，不能直接视为一般同配属性图方法。其 2022 年 arXiv 版本也说明，相关思想的实际出现时间早于期刊发表时间。

### B-NEW-13 — Granular Ball-Guided Negative Sample Selection for Graph Contrastive Learning（GBNS-GCL）

- 作者：M. Li、J. Wang、G. An
- 年份与 venue：2026，9th International Conference on Computer Information Science and Application Technology（CISAT 2026），495–500
- 论文：[DOI 10.1109/CISAT71030.2026.11682350](https://doi.org/10.1109/CISAT71030.2026.11682350)
- 任务定位：节点级 GCL 候选；目前仅有题录和摘要级证据。

**作者研究的问题**

随机负样本采样难以充分覆盖细粒度的语义边界，尤其难以针对相近语义区域中的困难负样本形成有效区分。

**核心学习思想**

论文提出 GBNS-GCL：

1. 通过聚类构造具有层次语义的 granular balls；
2. 同一 granular ball 中的节点形成正关系，不同 granular balls 之间形成负关系；
3. 在节点级对比中，根据节点与 granular-ball 中心的关系选择边界感知的困难负样本；
4. 同时使用跨视图 granular-ball 分布一致性约束。

**样本角色与任务约束**

- Anchor：目标节点。
- Positive：同一 granular ball 内的节点关系；更细粒度的节点级正样本公式尚未取得。
- Negative：不同 granular balls 的节点关系；节点级对比进一步选择远离 granular-ball 中心的边界困难负样本。
- 传统节点级负样本：存在节点级困难负样本选择，但是否完整保留原始全体节点负样本池尚未确认。
- 真实标签/类别数：摘要描述使用无监督聚类构造 granular balls，没有发现真实标签使用证据；granular-ball 数量、聚类数是否依赖真实类别数待核。
- 评价：摘要称在多个下游任务上实验；具体节点分类协议、冻结线性评价及数据集尚未核实。

**后续阅读价值与证据边界**

它提供了一种与普通相似度排序不同的负样本组织思路：先建立粒球语义区域，再从区域边界关系中选择困难负样本。但当前证据仅来自会议题录和二手摘要，发表质量、实现细节、负样本池和标签/类别数协议都需要原文核查。因此暂时只作为低证据等级候选，不宜据此判断其有效性或任务适配性。

### B-NEW-14 — Deep Graph Clustering Framework Based on Confidence-Guided Graph Enhancement and Dual-Negative Sample Contrastive Learning（CGEN）

- 作者：Qiuming Wang、Sheng Zhang、Bing Wu、Jiangnan Zhou、Chennan Wu、Yirong Zeng、Ka Sun、Chang Liu
- 年份与 venue：2026，Entropy 28(7)，763
- 论文：[DOI 10.3390/e28070763](https://doi.org/10.3390/e28070763)
- 任务定位：属性图无监督聚类，节点级样本机制邻近参考，不符合当前冻结线性分类主任务。

**作者研究的问题**

作者关注属性扰动与相邻簇边界混淆这两类困难样本，并认为只使用一种结构扰动负样本不足以同时处理它们。

**核心学习思想**

CGEN 构造两种不同的合成负样本，并通过课程权重动态调整：

1. attribute-confused negatives：将原始属性与随机排列后的属性进行 mixup；
2. inter-cluster-confused negatives：将节点属性与其第二近簇的代表节点属性进行 mixup。

训练早期主要使用属性混合负样本，随后逐渐增加跨簇原型负样本的权重，以强化相邻簇边界区分。

**样本角色与任务约束**

- Anchor：当前节点表示。
- Positive：损失中使用正样本得分 \(o_i^+\)；当前可见方法公式没有在该处完整展开正样本对象定义，不擅自补充。
- Negative：两类合成负样本——属性置换混合负样本、第二近簇原型混合负样本。
- 传统节点级负样本：不保留标准“其他所有节点”节点级负样本池；Eq. (20) 的分母仅显式包含一个正项和两种加权合成负项。因此不符合当前硬约束。
- 真实标签/类别数：不使用真实标签作为预训练监督，但算法将簇数 \(K\) 作为输入，并依赖 K-means 产生伪簇分配和簇原型；因此不符合未知类别数要求。
- 评价：Cora、Citeseer、ACM、Amazon Photo 上的聚类指标 ACC/NMI/ARI/F1；不是冻结线性分类。

**后续阅读价值**

它不是当前任务的直接候选，但其负样本设计值得作为邻近参考：同一模型中可以同时设置属性扰动型负样本和簇边界型负样本，并让二者承担不同训练阶段的作用。不能把这种机制直接迁移为当前方法，因为它依赖已知簇数和伪簇原型，且没有保留传统节点级负样本。

### B-NEW-15 — Multi-relational Graph Contrastive Learning with Learnable Graph Augmentation（MRGCL）

- 作者：Xian Mo、Jun Pang、Binyuan Wan、Rui Tang、Hao Liu、Shuyu Jiang
- 年份与 venue：2025，Neural Networks 181，106757
- 论文：[DOI 10.1016/j.neunet.2024.106757](https://doi.org/10.1016/j.neunet.2024.106757)
- 代码：[Legendary-L/MRGCL](https://github.com/Legendary-L/MRGCL)
- 任务定位：多关系知识图谱表示学习，邻近参考；不是一般属性图节点分类方法。

**作者研究的问题**

多关系知识图中的关系类型复杂，随机增强可能破坏任务相关结构；同时，只使用同一节点跨视图正样本，未充分利用 anchor 周围的高阶局部关系。

**核心学习思想**

MRGCL 使用多关系层次注意力网络学习两种自适应视图，并提出 subgraph contrastive loss：

- 对每个 anchor，收集同一视图中的 k-hop 邻居；
- 将这些邻居的表示聚合成 anchor 对应的局部子图表示；
- 以该子图表示作为 anchor 的正向监督对象。

其目标是让 anchor 的表示与其局部高阶结构表示保持一致，而不是仅依赖同一节点跨增强视图的正对齐。

**样本角色与任务约束**

- Anchor：知识图谱中的实体节点。
- Positive：anchor 的 k-hop 邻居聚合形成的局部子图表示。
- Negative：通过判别器区分主视图的 anchor—子图表示与增强视图节点/全局图表示；并非标准 InfoNCE 中其他节点组成的负样本池。
- 传统节点级负样本：没有证据表明其保留传统节点—节点负样本池；主要是判别式的主视图/增强视图对比。
- 真实标签/类别数：对比辅助目标本身不依赖真实节点类别标签，但整个框架同时优化多关系预测主任务 \(L_m\)，因此并非纯粹无监督节点预训练。
- 评价：推荐、药物相互作用预测和知识图谱多关系预测；不是冻结节点线性分类。

**后续阅读价值**

值得作为“anchor 与局部子图整体关系”这一学习对象的邻近参考。它展示了正样本不一定只能是另一个节点，也可以是由 anchor 周围多跳节点形成的整体表示。但其任务对象、主目标和负样本定义都与当前任务不同，不能当作直接节点级 GCL 方法。

---

## 2. 本轮新增研究脉络

本轮新增论文补充了以下不同学习方式：

1. **负样本预算与训练日程**：AdNGCL 将负样本难度分层、每类预算、损失平台期和动态步长结合起来。它与 NegAmplify 的关系最紧密，属于在既有负样本数量/难度控制上的进一步推进。
2. **直接由图关系定义正负样本**：C-AFGCL 采用一阶邻居为正、其他节点为负，不依赖增强视图；该正样本形式已有 LOCAL-GCL/NCLA 先例，但新增论文值得纳入发展脉络。
3. **属性与拓扑联合判定关系**：HGCL 通过属性相似和元路径相关性的交集选择正样本、并集定义负样本，是异构图中的直接节点级先例。
4. **粒球区域引导的负样本选择**：GBNS-GCL 从 granular-ball 区域边界选择困难负样本；当前证据有限，需原文核查。
5. **多种合成负样本协同**：CGEN 同时构造属性混合负样本和跨簇原型负样本，但依赖簇数且不保留传统节点级负样本，只作邻近参考。
6. **anchor—局部子图整体正关系**：MRGCL 将 anchor 的多跳邻居聚合为子图正对象，但采用知识图谱预测任务和判别式目标，不是标准节点级 InfoNCE。

---

## 3. 本轮发现但不列为直接候选的工作

- **Graph Contrastive Learning with Virtual Nodes for Few-Shot Semi-Supervised Classification（GCVN，2026）**：通过标签引导虚拟节点扩展正样本，解决少样本半监督设置中的正样本不足；使用真实标签和伪标签，不符合无监督预训练要求。仅作为“虚拟节点/类别原型扩展正关系”的邻近参考。
- **Revisiting Positive Samples in Graph Contrastive Learning: From the Perspective of Message Passing（SPGCL，ICML 2026）**：从消息传递对正样本学习信号的影响出发，利用 Dirichlet energy 构造正样本概率；与此前明确排除的图传播—对比学习协同路线重叠，且已在索引 C1-013 中，本轮不推进。
- **Multi-Granularity Graph Contrastive Learning Framework via Granular-Ball on Heterogeneous Graphs（GBGCL，TPAMI 2026）**：已收录为 C1-133，不重复登记。它与本轮 GBNS-GCL 是不同论文，但都涉及 granular-ball 关系组织。
- **HAUL、CL-GCL**：分别属于负样本免费框架，已经收录，且不符合保留传统节点级负样本的硬约束。

---

## 4. 后续值得继续阅读的候选

按任务相关性与机制差异，而非论文新旧或数量排序：

### 第一组：直接节点级 GCL

1. **AdNGCL**：重点核查 HANS 相较 NegAmplify 的真实机制增量、损失平台期判断和 per-anchor 预算更新；同时核对负样本池与代码实现。
2. **C-AFGCL**：重点核查一阶邻居正样本与其他节点负样本的具体 InfoNCE 形式，以及它与 LOCAL-GCL、NCLA 的实质差别。
3. **HGCL**：重点核查其属性—拓扑正样本交集、负样本并集规则，以及元路径阈值对正负关系的实际影响。虽然早期 arXiv 版本是 2022 年，但 2025 年正式发表，且前序索引未收录。

### 第二组：证据不足但值得核查

4. **GBNS-GCL**：需要获取会议全文，确认 granular-ball 数量、正负样本定义、是否使用真实类别数，以及节点级负样本池是否保留。

### 第三组：仅作机制参考

5. **CGEN**：双类型合成负样本与课程权重；任务和负样本约束不匹配。
6. **MRGCL**：anchor—局部子图正关系；任务和对比目标不匹配。

---

## 5. 本轮覆盖边界

本轮仍未发现足够多的、完全符合一般静态同配属性图、无监督预训练、未知类别数、传统节点级负样本保留和冻结线性分类评价的全新论文。新增候选中：

- AdNGCL 是当前最直接的负样本动态组织工作，但它与 NegAmplify 的发展关系需要深入理解；
- C-AFGCL 和 HGCL 分别代表直接邻居正样本、属性—结构联合正样本判定两条已有路径；
- 其余工作多来自异构图、聚类或知识图谱，主要作为不同学习思想的参考。

以上是当前文献覆盖情况，不是研究方向饱和或创新空间不足的结论。本轮没有进行方法设计、A/B 交叉分析或方向去留判断。

## 2026-11-26 内部综合后的版本及范围更正

以 [AdNGCL v2 完整机制核查](PHASE3_B_ADNGCL_V2_MECHANISM_REVIEW_2026-11-26.md) 为准：HANS 为全图各难度组共享利用率调度，不是逐节点独立预算；v2 固定步长，不沿用 v1 动态步长；保留 per-anchor 固定候选池与 active 真实节点负样本。已转 C1-198，无官方代码/S1。B 路线第一批及内部综合完成，见 [B 路线综合](PHASE3_B_SYNTHESIS_2026-11-26.md)；既有正关系、软关系与目标组织应进入综合，不能仅沿困难负样本推进。其余候选只在判断真正需要时补核，保留原任务/证据级别。
