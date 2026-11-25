# 候选一第二阶段：方向三——修订后的研究空间核查

- 日期：2026-11-25
- 工作分支：phase2/direction-3
- 本轮起始 HEAD：ffe599b77dde65ff13ba95b8e551897e02557754
- 前序文档：
  - PHASE2_DIRECTION3_RESEARCH.md
  - PHASE2_DIRECTION3_LEARNING_PROGRESS_REVIEW.md
  - PHASE2_DIRECTION3_HISTORICAL_FEEDBACK.md
  - PHASE2_DIRECTION3_GCL_BOUNDARY_REVIEW.md
  - PHASE2_DIRECTION3_NODE_PROGRESS_IDENTIFIABILITY.md
  - RESEARCH_TOPIC.md、STATE.md、DECISIONS.md、AGENTS.md
- 本轮范围：在不要求节点学习状态必须是独立内在属性的前提下，重新核查当前状态反馈、历史动态反馈及其对后续节点学习方式的作用；不设计方法、不运行实验。

## 一、结论先行

**方向三不宜整体结束，但需要比上一轮修订定义更聚焦。**

本轮发现两件会实质改变研究判断的事情：

1. 当前节点状态反馈在 GCL 中已经覆盖了相当多的作用位置。尤其是 NeurIPS 2026 的 MIRAGE，直接提出节点特定的 MI 对齐目标和分支级目标跟踪。不能再把“根据节点状态改变对齐压力”作为宽泛的待研究空间。
2. 节点级历史训练轨迹用于改变后续训练参与或学习任务的方式，在本轮核查的静态节点级 GCL 工作中仍缺少直接、充分核实的代表。但跨领域自监督学习已有 DySCoF：它使用无标签代理模型评估当前模型尚未充分学习的样本，并动态调整后续训练子集。它提供了比直接替换 DoCL 残差更贴近无监督对比学习的参考机制。

因此，当前最值得保留的研究空间不是“寻找一个更准确的节点自身学习进展指标”，而是：

**研究节点在训练过程中形成的状态轨迹，是否能提供当前状态快照之外的决策信息，并据此改变节点后续参与 GCL 的方式或承担的学习任务。**

这只是一个值得继续核查的候选空间，不是已经证明的创新空白。若进一步研究只能落到节点 InfoNCE loss 的 EMA/差分，或只能带来训练计算量下降而不能改善冻结表示分类，则不应继续保留为核心研究方向。

## 二、对上一轮结论的修正

### 2.1 哪些结论仍然成立

前一轮的机制分析仍然成立：

- 节点级 InfoNCE 中，节点同时作为 anchor、positive 和其他 anchor 的 negative。
- 节点 anchor loss 不是该节点在整个对比目标中的完整优化贡献。
- 其他节点表示、负样本集合、视图变化及共享 GNN 参数都会影响节点损失和表示。
- 梯度归因可以衡量某个损失项对指定目标的优化影响，但不等于节点自身的语义改善。
- 自监督目标下降不能直接推出冻结节点分类性能提高。

这些结论说明节点训练状态是关系性、系统性状态，而不是脱离其他节点的固有属性。

### 2.2 哪一步不应再作为方向三的前提

此前从“不能唯一识别节点自身的独立学习进展”推到“方向三整体不值得研究”，推论范围过大。

自适应训练并不必然要求先识别一个节点独立的因果贡献。一个状态信号可以受到其他节点影响，但仍然可能对后续训练决策有用。需要验证的是：

- 它是否包含当前状态快照之外的信息；
- 它是否能改变后续训练决策；
- 这种改变是否有益于最终冻结节点表示。

因此，本轮不再将“剥离其他节点影响”作为硬性条件，也不把节点损失差分自动解释为节点自身进展。

### 2.3 方向三的边界

方向三研究的是节点状态及其变化如何改变后续学习方式，不要求状态必须独立于其他节点。

- 如果主要改变节点之间的正负关系、关系权重或正样本集合，主要属于方向二。
- 如果主要根据节点对整体训练的贡献组织节点共同参与、代表节点或协同结构，主要属于方向四。
- 如果主要研究消息传播与 InfoNCE 的冲突或协调，属于已按 D001 排除的方向一。
- 如果根据节点状态改变其后续训练参与、学习任务或训练目标作用方式，则仍属于方向三。

边界按核心研究问题判断，不按是否使用节点分数、采样或损失权重判断。

## 三、GCL 当前状态反馈：已有覆盖比前序报告更广

现有工作不能只按“是否使用节点分数”比较，需要看状态来源和它改变了 GCL 的哪个环节。

| 反馈位置 | 代表工作 | 状态来源与实际作用 | 当前判断 |
|---|---|---|---|
| 节点级约束 | POT | 节点紧致度进入正则目标 | 已有明确先例 |
| 正负关系与负样本 | AdaS、UGCL | 当前相似度或不确定性改变负样本权重/采样 | 已有多种实现 |
| 正负关系校准 | IFL-GCL、CaliGCL | 当前表示或一致性判别结果更新节点对关系 | 已有直接先例，且与方向二重叠 |
| 困难节点任务分配 | HCHSM | 当前正负 MI 判别差异决定困难节点是否承担额外任务 | 已有直接先例 |
| 实例/聚类任务切换 | CurGL | 当前聚类熵决定节点任务，任务名额另由预定课程控制 | 已有直接先例，但聚类数和中心目标限制任务适配 |
| 表示形成路径 | ASPECT | 节点在不同表示通道上的当前对比代价决定融合门控 | 已有直接先例 |
| 节点特定对齐目标 | MIRAGE | 为不同 anchor 分配有界 MI 对齐目标，并稳定两个视图分支的 MI 估计 | 新发现的强直接先例 |
| 静态节点选择 | E2Neg | 谱聚类与中心性选择代表节点计算对比损失 | 已有静态参与组织先例，不是训练状态反馈 |

### 3.1 MIRAGE：本轮最重要的新相关工作

论文：Qi Teng, Xueer Wang, *MIRAGE: Hierarchical MI-Surrogate Regulation for Graph Contrastive Learning*, NeurIPS 2026。

官方 NeurIPS 2026 下载列表确认收录该论文。OpenReview 原始页面在本轮访问时触发验证限制，未能直接取得论文 PDF；未找到可确认的作者官方代码。本轮对其机制的核查依据包括公开摘要、审稿意见及作者 rebuttal 摘录，因此应将其视为**已确认的重要直接先例，但不是已完成全文和代码审计的工作**。

从可访问材料可确认：

- MIRAGE 将 InfoNCE 相关量作为 MI surrogate。
- Anchor-wise MI setpoints 为不同节点设置有界的对齐目标，即不同节点不必承受完全相同的对齐压力。
- Dual-view MI stabilization 对分支级 surrogate 的均值偏离和 anchor 间离散程度施加约束。
- 另有延迟启用、依赖结构可靠性门控的高阶结构补偿路径；本轮不把该路径作为方向三候选，也不重新开启方向一。

这项工作对方向三的影响很直接：**节点状态反馈不只是调权、筛选困难节点或改变表示门控；节点特定的对齐目标本身已经进入 GCL。** 因而，简单提出另一种节点级目标强度或对齐预算分配，不足以构成有说服力的研究空间。

还需要准确理解作者对机制的限定：

- 作者在 rebuttal 中明确说明，节点 setpoint 是 bounded alignment operating point，不是节点可靠性概率，也不要求它恢复一个独立的 oracle difficulty 标签。
- 作者报告的匹配控制中，adaptive、random-fixed、shuffled 和 fixed setpoint 在 ACM 上分别为 91.79、91.50、91.01 和 89.90；这支持节点到 setpoint 的对应关系具有作用，但不证明 setpoint 等于真实节点学习质量。
- 核心调节部分的下游收益并非在所有数据集都一致。公开 rebuttal 的逐步消融中，Citeseer 的 core-only 优于 base，而 ACM 的 core-only 低于 base；完整模型在 ACM 上则有所改善。
- 作者承认，完整实现中有两个辅助的标签派生选项；他们提供了关闭这些选项后的更严格路径结果。分支级参考目标、MI 权重和 warmup 等全局超参数使用带标签验证集进行选择。按本项目协议，验证集用于透明报告的模型/超参数选择可以接受，但必须与预训练监督信号区分。
- MI surrogate 与 InfoNCE 及其负样本池大小、温度有关；绝对 setpoint 不应脱离这些设置理解。作者补充了 WikiCS 上不同估计池大小的实验，但目前证据仍集中在小中规模图。
- 作者报告的 full-graph 估计有二次相似度计算成本，并将采样估计作为缓解方式；没有证据支持其已经在大规模图上充分验证。

**研究边界：** MIRAGE 直接覆盖了“节点状态决定对齐目标/压力”这一机制族，但它没有覆盖“节点跨多个训练阶段的轨迹决定后续训练参与或任务转换”。其 anchor-wise setpoint 是由当前预调节表示产生的节点目标，不等于 per-node historical trajectory；分支级 MI tracking 是全局分支轨迹，也不等于节点历史状态反馈。

### 3.2 GSSCL：图自监督课程学习的邻近先例

论文：Fu et al., *GSSCL: A framework for Graph Self-Supervised Curriculum Learning based on clustering label smoothing*, Neural Networks 2025。

从出版商预览和 PubMed 摘要可确认：

- 对节点特征进行 K-means 聚类，产生聚类伪标签；
- 用 Silhouette Coefficient 估计聚类置信度，选择较可信节点；
- 在特征 KNN 图上进行迭代 Laplacian clustering-label smoothing；
- 将不同平滑程度组织成从容易到困难的课程。

它说明图自监督中已有节点置信度筛选和课程式任务组织，但不是本项目的直接 GCL 先例：其核心依赖聚类伪标签和平滑标签，使用聚类数 K；现有材料没有显示它保留传统节点级 InfoNCE 负样本，也没有显示它根据同一节点的历史训练轨迹调整任务。

### 3.3 SR-SPG：图聚类中的历史目标稳定

论文：Ding et al., *Contrastive Graph Clustering with Structure-Robust learning and stable prototype guidance*, Neural Networks 2026。

出版商摘要及预览显示：

- 使用邻域一致性、Fisher 判别和 adaptive-learning priors 做节点自适应特征门控；
- 使用 EMA 更新的 prototypes 构造 temporally smoothed self-training targets，以减轻聚类分配波动和 prototype drift；
- 任务是 attributed graph clustering，文中显式使用 cluster number K。

它说明图对比聚类中已经出现历史信息稳定伪目标的机制，但它并非节点级训练轨迹反馈：EMA 平滑的是聚类 prototype/assignment 目标，而不是根据每个节点的历史训练变化决定后续参与或任务。由于本轮只取得出版商预览，具体负样本协议、K 的设定是否与真实类别数绑定及官方代码均未充分核实，不能将其视为符合本项目约束的直接基线。

### 3.4 其他容易被误称为历史反馈的工作

- **IFL-GCL：** 周期性根据当前表示重新估计潜在正样本，更新时刻虽跨 epoch，但核心依据仍是当前表示快照，不等于利用节点历史轨迹。
- **CurGL：** 节点任务由当前聚类熵决定，任务名额由预定课程 pace 控制；不是节点自身历史进展反馈。
- **CGDS：** 依据结构/属性先验预先划分正负和模糊样本，再按预定课程扩展参与范围；不应仅凭 dynamic/curriculum 名称归为训练状态反馈。
- **MERIT：** 以方向三 GCL boundary review 的后续更正为准。MERIT 的完整框架确实包含节点级负样本；它使用单一 EMA target encoder，不是多阶段 per-node trajectory feedback。此前历史反馈文档中将其概括为不保留负样本的表述不准确。
- **TKC：** 多阶段历史教师/History Bank 继续暂停，本轮不重新研究。
- **G2CL：** 其滑动窗口梯度变化涉及传播—对比冲突，属于已排除的方向一，不纳入本轮候选，也不重新讨论。

## 四、跨领域参考：DySCoF 比 DoCL 更接近无监督对比学习的动态参与机制

论文：Tripathi et al., *Dynamic Data Selection for Efficient SSL via Coarse-to-Fine Refinement*, ECCV 2024。

本轮阅读了原论文和补充材料。该方法是图像领域的自监督对比学习工作，使用 SimCLR/InfoNCE，训练数据选择不依赖真实标签。

### 4.1 实际机制

DySCoF 维护一个较小的、预训练的 contrastive proxy model，并持续训练 target model。对一个样本，方法计算 target model 当前的正视图一致性与负样本区分表现，再用 proxy model 的 score 近似该样本的参考/可达到 score。两者差距形成重要性分数：

- 差距较大：target model 相对于 proxy 仍未充分学习该样本；
- 差距较小：target model 已达到接近 proxy 的表现。

方法周期性更新训练子集，使 target model 后续更多参与当前相对未充分学习的样本。选择比例从较大值逐渐下降到较小值，采用预定 cosine schedule；选择频率也随训练阶段变化。除此之外，作者加入 proxy-guided training regularizer，将 target 表示与 proxy 表示对齐，以加速训练初期学习。

### 4.2 它真正提供了什么启发？

它不是 DoCL 式“真实目标残差 + 学习速度”，也不是简单的历史 loss EMA。

它提供的是一种**相对于无标签参考模型的当前学习状态比较**：不要求知道真实类别，也不要求将一个样本的损失变化归因到该样本自身。

它还说明，自监督对比学习中的样本训练参与可以随着 target model 的状态变化而更新，而不必在训练开始前固定整个样本子集。

作者在 CIFAR-10/100、STL-10 和 Tiny ImageNet 上报告了计算—准确率权衡。例如，CIFAR-10 上 Ours (L) 相比 SAS (20%) 报告约 31.6% 的计算量节省；Tiny ImageNet 上 Ours (L) 相比 SAS (60%) 的 FLOPs 约低 9.05%，准确率为 29.04% 对 28.11%。其主要目标是计算效率，不是证明这种动态选择能普遍提升表示分类质量。

### 4.3 对节点级 GCL 的边界

DySCoF 是当前最值得保留的跨领域参考，但不能直接替换数据对象：

- 图中节点表示依赖共享 GNN 和邻域，proxy 与 target 的差异可能同时反映编码器容量、邻域结构和训练阶段，而非简单的节点学习程度。
- 选择节点作为 anchor、保留节点作为 negatives、保留节点作为消息传播来源，是不同的训练参与方式；DySCoF 的图像样本子集选择没有处理这些图特有角色。
- 其收益主要是计算效率。当前没有证据证明在静态同配属性图中，动态节点参与能提高冻结线性分类。
- 它使用 proxy-target alignment regularizer；这部分是否有必要迁移，尚无依据。
- 本轮没有找到可确认的作者官方代码仓库，依据原论文及补充材料进行机制分析。

因此，DySCoF 的价值不是直接提供一个 GCL 方法，而是给出了一个值得继续研究的机制族：**用无标签参考状态衡量当前模型对样本/节点的相对学习状态，再动态调整后续训练参与。**

## 五、当前状态反馈与历史动态反馈的区别

| 信息类型 | 代表工作 | 实际反馈 | 是否提供 per-node history trajectory |
|---|---|---|---|
| 当前损失/相似度/不确定性 | POT、AdaS、UGCL、IFL-GCL | 当前正则、负样本或关系更新 | 否 |
| 当前节点状态决定任务 | HCHSM、CurGL、GSSCL | 节点任务/参与筛选 | 否；CurGL 另有预定名额 |
| 当前节点状态决定表示/目标 | ASPECT、MIRAGE、SR-SPG | 表示门控、对齐目标或聚类目标 | MIRAGE 有全局分支轨迹；SR-SPG 有 EMA 聚类目标，但都不是 per-node trajectory |
| 历史损失/学习进展 | DIHCL、DoCL、LeDAS | 历史难度或目标进展驱动数据选择 | 有，但主要是监督任务 |
| 当前模型相对 proxy 的动态差异 | DySCoF | 动态选择后续训练子集 | 不是显式历史轨迹，但随着 target 状态变化而刷新 |
| 多阶段历史表示 | TKC | 历史表示参与当前目标 | 本项目明确暂停，不重启 |

本轮没有证据支持“GCL 完全没有利用训练历史”。更准确的结论是：

- 当前状态反馈已经覆盖正负关系、负样本、节点任务、表示路径、节点正则和 anchor 对齐目标。
- 图聚类领域已有 EMA prototype 历史目标稳定，但不等于节点历史训练进展反馈。
- GCL 中已有全局分支目标跟踪和周期性状态刷新，但本轮尚未确认一个直接使用同一节点跨阶段训练轨迹，动态改变其后续 anchor 参与或学习任务的成熟节点级方法。
- 这个检索判断有明确范围，不是对全部 2026 文献的穷尽性证明。NeurIPS 2026 的 Uncertainty-Aware Fuzzy Graph Contrastive Learning 已确认录用，但本轮未取得足以核实其机制的全文和代码，因此不根据标题推断它是否属于节点状态反馈先例。

## 六、修订后仍值得研究的空间

### A. 当前状态驱动的节点对齐/约束

- 代表：POT、ASPECT、MIRAGE。
- 已有覆盖：较充分；MIRAGE 尤其直接覆盖节点特定对齐目标和分支级 MI 目标跟踪。
- 判断：不建议再从“不同节点需要不同对齐强度”这一宽泛动机出发构思方法。只有当学习目标和作用机制与这些工作实质不同，并有明确证据说明剩余问题时才值得重开。

### B. 当前状态驱动的节点任务分配

- 代表：HCHSM、CurGL；邻近参考 GSSCL。
- 已有覆盖：已有不同形式的任务切换和可信节点筛选。
- 判断：仅换一个状态分数或阈值，再做任务分配，不足以形成核心贡献。历史变化能否改变节点任务转换时机，仍有待研究，但不能只是给当前分数加 EMA。

### C. 历史目标稳定

- 代表：SR-SPG 的 EMA prototype；MERIT 的单一 EMA target。
- 已有覆盖：图聚类和节点表示学习中都有相邻机制。
- 判断：不建议把历史目标平滑本身作为方向三的新主线；TKC 多阶段历史表示继续暂停。

### D. 历史轨迹驱动的节点训练参与/任务转换

这是目前最值得保留、但尚未证实的候选空间。

它关注的不是节点自身独立的真实学习进展，而是节点在完整 GCL 训练系统中形成的状态轨迹，是否能够决定后续：

- 该节点是否继续作为 anchor 高频参与训练；
- 该节点是否应该切换或承担另一种已有学习任务；
- 哪些节点的当前状态虽然相近，但由于历史变化不同，后续训练决策是否应不同。

已有基础：

- HCHSM、CurGL 说明根据节点状态改变学习任务具有 GCL 先例，但主要使用当前状态。
- E2Neg 说明只让部分节点直接承担 anchor 对比目标已有静态先例，但它依据代表性/中心性，不依据训练状态轨迹。
- DySCoF 说明无标签对比学习中可以使用随 target model 状态更新的 proxy-relative score 动态调整训练样本参与，但它是图像任务，目标主要是计算效率。
- MIRAGE 说明当前状态可以影响每个 anchor 的目标设定，但没有使用 per-node history trajectory 决定后续参与。

因此，剩余差异不应表述成“首次按节点动态选择”，而应准确表述为：**在节点级 GCL 中，利用节点训练轨迹而非单次状态快照，改变后续训练参与或任务转换，是否能带来当前状态反馈无法实现的表示收益？**

主要风险：

1. 如果信号只是节点 InfoNCE loss 的 EMA/差分，仍然没有解决它受负样本和其他节点表示变化影响的问题。
2. 如果选择只减少 anchor 计算，方法可能只带来效率收益，未必提高冻结节点分类。
3. 如果节点被选中/移除后仍作为 negatives 和消息来源，必须明确这种训练参与方式如何改变完整 GCL 目标；不能将其当成普通独立样本采样。
4. 如果任务切换依赖新的正负关系定义，容易与方向二重叠。
5. 如果节点选择依据它对其他节点/整体目标的贡献，则容易与方向四重叠。
6. 如果最后只得到一个历史分数，再接入损失权重，研究贡献可能不足。

## 七、独立判断与下一步建议

### 7.1 是否保留方向三？

**建议暂时保留方向三，但不再广泛探索当前状态反馈。**

理由：

- 当前状态反馈的主要作用位置已有充分先例，尤其 MIRAGE 是必须承认的直接工作。
- 历史目标稳定、EMA 教师、聚类目标平滑也有相关工作，不应声称 GCL 没有历史机制。
- 但“per-node trajectory → future training participation/task transition”仍有一定空间，且 DySCoF 提供了无标签对比学习中的相邻机制。
- 目前还不能证明这个空间有足够的节点级 GCL 价值；因此不应直接进入方法设计。

### 7.2 下一轮应做什么？

建议下一轮只围绕一个具体问题开展深入比较：

**在保留传统节点级负样本的前提下，能否利用节点训练轨迹或无标签参考模型，动态调整节点后续作为 anchor 的参与方式或学习任务？这种反馈是否比当前状态快照提供实质不同的决策信息，并有望改善冻结节点分类，而不只是减少计算量？**

下一轮应重点：

1. 深入核查 DySCoF 的 proxy-relative score、动态子集更新、固定课程比例及其真实收益边界。
2. 与 E2Neg 的静态代表节点选择、HCHSM/CurGL 的当前状态任务分配、MIRAGE 的 anchor setpoint 进行机制比较。
3. 判断图节点的 proxy-relative state 或历史轨迹如何受到负样本、共享编码器和邻域耦合影响；不要求完全剥离这些影响，但要确认其对决策是否稳定有用。
4. 明确动态改变 anchor 参与、保留 negative pool 与图消息来源时，完整 GCL 训练目标如何变化。
5. 如果剩余思路只是 loss EMA、难样本采样或计算加速，则结束方向三，不继续堆叠指标和模块。

本轮不设计方法、不运行实验。方向三是否最终关闭由后续证据和用户决定。

## 八、参考文献与证据边界

### 直接或邻近 GCL/图自监督

1. POT, NeurIPS 2023: https://arxiv.org/abs/2309.13944
2. HCHSM, IEEE TNNLS 2024: https://doi.org/10.1109/TNNLS.2023.3297607
3. IFL-GCL, SIGIR 2025: https://arxiv.org/abs/2505.06282
4. ASPECT, 2026: https://arxiv.org/html/2604.01878v2
5. CurGL, IJCAI 2025: https://www.ijcai.org/proceedings/2025/0773.pdf
6. CaliGCL, NeurIPS 2025: https://proceedings.neurips.cc/paper_files/paper/2025/hash/b84cbefc3bebbb88811e2ead03c9ef0c-Abstract-Conference.html
7. AdaS, IEEE TNNLS 2024: https://doi.org/10.1109/TNNLS.2023.3291358
8. E2Neg, AAAI 2025: https://arxiv.org/html/2503.17908v1
9. MIRAGE, NeurIPS 2026: https://neurips.cc/Downloads/2026 (official listing); public review/rebuttal details: https://acceptodds.com/papers/neurips2026-151455
10. GSSCL, Neural Networks 2025: https://doi.org/10.1016/j.neunet.2024.106787
11. SR-SPG, Neural Networks 2026: https://doi.org/10.1016/j.neunet.2026.109056

### 跨领域自监督训练动态

12. DySCoF, ECCV 2024, original paper: https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/07587.pdf
13. DySCoF supplementary: https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/07587-supp.pdf
14. DIHCL, NeurIPS 2020: https://proceedings.neurips.cc/paper_files/paper/2020/file/62000dee5a05a6a71de3a6127a68778a-Paper.pdf
15. DoCL, AISTATS 2021: https://proceedings.mlr.press/v130/zhou21a.html
16. LeDAS, arXiv 2026: https://arxiv.org/abs/2611.27656

### 证据级别说明

- MIRAGE：NeurIPS 官方列表确认收录；OpenReview 原文访问触发验证，本轮未取得原始 PDF 或官方代码。机制细节主要依据公开摘要、审稿意见和作者 rebuttal 摘录。其任务约束与完整实现仍需全文/代码复核。
- DySCoF：已阅读 ECCV 原论文和补充材料；未找到可确认的作者官方代码仓库。
- SR-SPG：已取得出版商摘要和方法预览；全文/代码及负样本协议尚未充分核实，不能当作符合本项目约束的直接基线。
- GSSCL：已取得出版商预览和 PubMed 摘要；它是图自监督课程学习，不是标准节点级 InfoNCE 方法。
- Uncertainty-Aware Fuzzy Graph Contrastive Learning：NeurIPS 2026 收录已确认，但本轮未取得全文和代码，未对其机制作推断。
- 其他 GCL 工作沿用仓库前序报告中的原文/代码核查记录，不重复声称本轮重新审计。

## 九、GitHub 操作记录

- 已恢复 phase2/direction-3，起始 HEAD 为 ffe599b77dde65ff13ba95b8e551897e02557754。
- 已读取研究主题、当前状态、协作规则、决策文件和方向三前序研究文档。
- 本轮新增独立研究文档 PHASE2_DIRECTION3_REVISED_SCOPE_REVIEW.md。
- 不修改 main、research/STATE.md、research/LOG.md、research/DECISIONS.md 或 literature/INDEX.csv。
- 不创建新分支、不合并、不运行实验、不设计方法。
- 本轮提交 SHA 在提交完成后核验并记录。
