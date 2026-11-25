# 候选一第二阶段：方向三——节点级学习进展的可识别性研究

- 日期：2026-11-25
- 工作分支：phase2/direction-3
- 本轮起始 HEAD：605aa1f6ae66c9fb3a4000853bd4e6a3e326d494
- 前序文档：
  - [方向三学习进展机制复核](PHASE2_DIRECTION3_LEARNING_PROGRESS_REVIEW.md)
  - [方向三 GCL 相关工作边界](PHASE2_DIRECTION3_GCL_BOUNDARY_REVIEW.md)
  - [方向三历史反馈研究](PHASE2_DIRECTION3_HISTORICAL_FEEDBACK.md)
  - [研究决策](DECISIONS.md)，尤其 D001
- 本轮范围：分析节点级学习进展能否从节点自身、其他节点、负样本和 GNN 共享参数/邻域影响中可靠识别；不设计方法、不运行实验。

## 一、结论先行

**本轮建议结束“识别节点自身学习进展，并据此改变 GCL 训练过程”这条研究线。**

原因不是节点级损失、梯度或优化贡献无法计算，而是它们对应不同对象：

1. 节点 anchor 损失可以计算，但它不是该节点在整个目标中的完整贡献。
2. 节点表示梯度和 anchor/positive/negative 角色梯度可以分解，但它们表示当前优化压力，不等于表示质量改善。
3. 可以借助梯度对齐、TracIn 或反事实估值，衡量一个节点/损失项对指定训练目标的影响；但结果依赖所选目标、更新规则和归因约定，不是节点自身固有的学习进展。
4. 标准无监督节点级 GCL 没有独立于其他节点的真实语义目标。InfoNCE 进展只能表示对当前实例判别任务的改善，不能直接说明冻结表示的分类能力提高。

因此，**“节点自身学习进展”在标准节点级 GCL 中没有自然、唯一且已被证明与冻结分类质量相关的定义**。如果把它改写成“对整体 InfoNCE 的优化贡献”，虽可计算，但研究对象已经变成目标贡献归因，不再是 DoCL 意义上的节点自身学习进展；目前也没有足够依据证明这种归因可以改善冻结节点分类。

这是一项针对当前研究问题和任务约束的研究建议，不是数学上证明所有无监督节点级训练进展都不可识别。若未来出现独立、稳定、无需标签的节点目标，并且其变化与冻结分类质量有可信联系，可以重新评估。

## 二、节点级 InfoNCE 的完整角色关系

### 2.1 单向节点对比目标

以 GRACE 的节点级对比目标为例。令两个视图的节点表示为 U 和 V。对节点 i：

- u_i 是视图一中的 anchor；
- v_i 是同一节点在视图二中的 positive；
- 其他节点在两个视图中的表示构成 negatives。

先写一个便于分析的单向形式：

\[
\ell_i=-\log
\frac{\exp(u_i^\top v_i/\tau)}
{\sum_{j=1}^{N}\exp(u_i^\top v_j/\tau)}.
\]

GRACE 的原始目标还把其他节点的同视图表示加入分母，因而同时包含 inter-view 和 intra-view negatives，并对两个视图采用对称目标。其整体目标是对所有节点的双向 pairwise objective 求平均。

这不是“每个节点只计算自己的一个独立损失”：同一个节点会作为自己的 anchor、自己的 positive，也会进入其他节点的负样本集合。

来源：Zhu et al., *Deep Graph Contrastive Representation Learning*（GRACE），原论文第 2.2 节：
https://sxkdz.github.io/files/publications/GRL%2B-ICML/GRACE/GRACE.pdf

### 2.2 Anchor、positive 和 negative 的梯度作用

定义：

\[
p_{ij}=
\frac{\exp(u_i^\top v_j/\tau)}
{\sum_k\exp(u_i^\top v_k/\tau)}.
\]

对未归一化点积相似度，有：

\[
\frac{\partial\ell_i}{\partial u_i}
=\frac{1}{\tau}\left(\sum_jp_{ij}v_j-v_i\right),
\]

\[
\frac{\partial\ell_i}{\partial v_i}
=\frac{p_{ii}-1}{\tau}u_i,
\]

\[
\frac{\partial\ell_i}{\partial v_j}
=\frac{p_{ij}}{\tau}u_i,\quad j\ne i.
\]

如果使用 cosine similarity 和 L2 normalization，还需经过归一化的 Jacobian；但 positive 与 negative 的作用方向及 softmax 权重关系不变。

- **Anchor：** 同时接收 positive 吸引和负样本排斥，更新方向由正样本及加权负样本共同决定。
- **Positive：** 接收对应 anchor 的吸引作用。positive 已容易区分时，系数 1-p_ii 会变小。
- **Negative：** 接收 anchor 的排斥作用，权重为 p_ij。越难区分的负样本通常得到越大的梯度。

这也意味着一个节点作为 negative 时，不只是影响另一个节点的损失数值；在候选表示参与反向传播的实现中，它还会收到来自其他 anchor 损失的梯度。

需要保留实现边界：某些 momentum encoder 或 memory queue 会对 key/negative 使用 stop-gradient。此时负样本值仍影响 anchor 的损失和梯度，但不会在当前步骤沿 key 路径反向更新其编码器；其表示变化由对应的在线编码器、教师更新或队列刷新决定。不能把所有 GCL 实现都视为梯度完全相同。

相关通用 InfoNCE 正负样本表示梯度推导也见 Robinson et al., *Can Contrastive Learning Avoid Shortcut Solutions?*：
https://pmc.ncbi.nlm.nih.gov/articles/PMC9089441/

### 2.3 节点 anchor 损失不是节点的完整优化贡献

以单向目标 \(\mathcal L_{U\rightarrow V}=\sum_i\ell_i\) 为例，节点 j 的 V 视图表示既是自身 pair 的 positive，也是其他 anchor 的 negative：

\[
\frac{\partial\mathcal L_{U\rightarrow V}}{\partial v_j}
=
\underbrace{\frac{\partial\ell_j}{\partial v_j}}_{\text{作为自身 positive}}
+
\underbrace{\sum_{i\ne j}\frac{\partial\ell_i}{\partial v_j}}_{\text{作为其他 anchor 的 negative}}.
\]

对称目标还会加入节点 j 在另一方向作为 anchor，以及在其他损失中作为候选负样本的作用。GRACE 的 intra-view negatives 也带来对应的候选角色梯度。

所以：

**节点级 anchor loss 是“以该节点为 anchor 的目标项”，不是“该节点参与整个 GCL 目标的完整贡献”。**

一个节点的 anchor loss 下降，不意味着该节点收到的总梯度减小，也不意味着它对整体目标的作用变小。反过来，节点自身 anchor loss 较高，也不代表它是对整体训练有害或无用的节点。

## 三、节点损失变化为什么混合了自身与外部影响

### 3.1 负样本表示变化可以单独改变节点损失

把节点 i 的 anchor 和 positive 表示分别记为 q_i、k_i，其他候选表示记为 k_j。对固定的当前目标作一阶展开：

\[
\Delta\ell_i \approx
\left(\frac{\partial\ell_i}{\partial q_i}\right)^\top\Delta q_i
+
\left(\frac{\partial\ell_i}{\partial k_i}\right)^\top\Delta k_i
+
\sum_{j\ne i}
\left(\frac{\partial\ell_i}{\partial k_j}\right)^\top\Delta k_j.
\]

这三个部分分别对应 anchor、positive 和 negative 表示变化。

由此可以构造直接反例：

- 如果 q_i、k_i 完全不变，而其他负样本逐渐远离 q_i，那么 \ell_i 仍然会下降。损失看起来改善了，但节点 i 自身表示没有变化。
- 如果 q_i、k_i 的正样本关系有所改善，但某个负样本变得更难区分，\ell_i 仍可能上升。损失看起来恶化了，但节点自身的正样本关系可能在改善。

因此，节点级 InfoNCE loss 的时间差分并不等于节点自身表示的改善量。如果训练过程中重新采样图视图、改变负样本集合或采样邻域，时间差分还会额外混入输入图、增强和候选集合变化的影响。

### 3.2 共享参数使不同 anchor 的更新相互影响

令总损失为 \(\mathcal L=\sum_r\ell_r\)，考虑固定视图和负样本集合下的全批量 SGD：

\[
\theta_{t+1}=\theta_t-\eta\sum_r\nabla_\theta\ell_r.
\]

则对节点 i 的 anchor 损失：

\[
\Delta\ell_i
\approx
-\eta\sum_r
\left\langle
\nabla_\theta\ell_i,\nabla_\theta\ell_r
\right\rangle.
\]

可写成：

\[
\Delta\ell_i
\approx
-\eta\underbrace{\|\nabla_\theta\ell_i\|^2}_{\text{自身 anchor 损失项的更新作用}}
-\eta\underbrace{\sum_{r\ne i}
\langle\nabla_\theta\ell_i,\nabla_\theta\ell_r\rangle}_{\text{其他 anchor 损失项的交叉作用}}.
\]

这个分解比直接看 loss 差分更清楚：自身 anchor 项的梯度会推动自己的损失下降；其他 anchor 项的梯度可能与它一致，也可能相冲突。

但不能把第一项称为“节点 i 自身的纯学习改善”。原因是 \(\nabla_\theta\ell_i\) 本身已经包含了该 anchor 对所有 positive/negative 候选表示的梯度，并经过共享 GNN 编码器反向传播。它是一个 anchor 损失项的参数梯度，不是只作用于节点 i 的独立参数更新。

以上公式是固定目标、全批量 SGD 和小步长条件下的一阶分析。使用 Adam、mini-batch、动量、stop-gradient 或每轮重采样视图时，具体更新表达式需要相应调整，但交叉影响并不会因此自动消失。

## 四、GNN 共享参数和邻域传播带来的进一步耦合

令所有视图中的节点表示堆叠为：

\[
Z=F_\theta(X,A),\qquad J=\frac{\partial Z}{\partial\theta}.
\]

假设目标仅通过 Z 依赖参数，并暂时忽略权重衰减等直接参数正则项。在梯度流下：

\[
\frac{dZ}{dt}
=
-\eta JJ^\top\nabla_Z\mathcal L.
\]

令 \(\Theta=JJ^\top\)，其不同节点之间的非对角块描述参数更新如何在节点表示之间产生交叉影响。非对角块可以非零，但不意味着任意节点对都必然具有显著影响；具体大小取决于共享参数、节点特征和对应 Jacobian。

对 GCL 而言，\nabla_Z\mathcal L 本身就不是节点独立的：InfoNCE 的 anchor、positive、negative 关系已经让一个损失项对多个节点表示产生梯度。随后，这些梯度又通过 GNN 的共享参数和消息传播改变其他节点的表示。

需要区分两个来源：

1. **共享参数：** 即使两个节点没有直接边连接，共享编码器参数也使一个节点相关的损失更新有可能改变另一个节点的输出；但具体影响大小取决于对应 Jacobian 的交叉块，不意味着任意节点对的影响都必然显著。
2. **邻域依赖：** 多层 GNN 的节点表示依赖其多跳邻域；邻域重叠使不同节点表示的 Jacobian 进一步耦合。节点特征或结构变化也可能影响其他节点的表示。

Yang et al., *How Graph Neural Networks Learn: Lessons from Training Dynamics*（ICML 2024），从函数空间研究 GNN 的训练动态，提出并分析 kernel-graph alignment，说明 GNN 的神经切线核会受到图消息传播结构的影响。该论文的主要推导和实验围绕监督训练；这里的 \(JJ^\top\) 链式关系用于说明一般可微 GNN 编码器在 GCL 目标下的跨节点参数耦合，是本轮的机制推导扩展，不应误称为该论文已经验证了 GCL 节点学习进展。
https://proceedings.mlr.press/v235/yang24ae.html

本节只分析学习进展归因所面对的共享参数和邻域依赖，不提出改变消息传播或协调传播与对比目标的方案，不重新开启 D001 已排除的方向一。

## 五、其他 GCL 目标是否能解决这个问题

InfoNCE 不是唯一存在跨节点依赖的节点级目标。

- **局部—全局互信息目标（如 DGI）：** 节点级判别项依赖图级 summary，而 summary 由所有节点表示经过 readout 得到。因此，一个节点的损失也会受到其他节点通过全局表示产生的影响。GRACE 原论文在介绍 DGI 时明确描述了局部节点表示与全局图表示的判别机制。
- **多正样本、群体或聚类目标：** 一个节点可能参与多个节点或群体的目标项，正样本和群体表示会引入更多跨节点依赖；不能仅按某个节点的局部损失判断它在整体训练中的作用。
- **无显式负样本的 bootstrap 目标：** 即使去掉负样本候选梯度，共享编码器、目标网络和邻域传播仍会产生跨节点依赖。但这类方法不替代本项目保留传统节点级负样本的任务要求，本轮也不把它们作为替代路线。

因此，跨节点依赖不是 GRACE 公式中的偶然细节，而是节点级 GCL 采用共享图编码器和关系式学习目标时普遍需要面对的机制问题。

## 六、已有研究覆盖：当前状态、优化贡献、跨节点影响和历史进展必须分开

### 6.1 GCL 已有节点状态反馈

前序 [GCL 相关工作边界复核](PHASE2_DIRECTION3_GCL_BOUNDARY_REVIEW.md) 已覆盖 POT、HCHSM、IFL-GCL、ASPECT、CurGL、CaliGCL、UGCL、CGDS 等工作。

它们主要依据当前节点表示、损失、互信息判别差距、聚类不确定性或关系状态，调整节点的正负关系、任务分配、权重或表示融合方式。

这些方法说明节点状态可以参与 GCL 的自适应训练，但**当前状态反馈不等于识别节点自身学习进展**。本轮不重新逐篇展开这些已阅读工作。

### 6.2 GCL 中的梯度分析不是节点学习进展分析

已有 GCL 梯度分析研究过正负样本梯度、表示梯度及其与消息传播的关系。相关研究已经记录在 D001 和方向一历史材料中；由于方向一已排除，本轮不重新检索或比较传播—对比协同方案。

本轮只需区分：梯度分析可以揭示优化作用方向，但它本身不等于节点自身的历史学习进展，也没有自动给出与冻结节点分类质量相关的无标签节点指标。

### 6.3 GCL 中的历史信息也不等于学习进展

前序历史反馈研究已经区分：
- DIHCL：历史难度/稳定性；
- DoCL：目标残差与学习速度驱动的 learning frontier；
- TKC：历史表示知识；
- MERIT：节点级 EMA target；
- ConCur：负样本课程和 memory bank。

本轮不重新研究 TKC、History Bank 或多阶段历史表示，也不设计 DoCL 变体。这里只保留概念边界：历史损失、历史表示、历史负样本和历史梯度都不能仅因包含时间信息，就被称为节点自身学习进展。

### 6.4 相关领域的优化贡献分析

**TracIn — NeurIPS 2020**

TracIn 衡量训练样本在训练过程中对指定目标样本损失的影响。其一阶近似为：

\[
I(i,j)\approx
\sum_t\eta_t
\left\langle
\nabla_\theta\ell_j(\theta_t),
\nabla_\theta\ell_i(\theta_t)
\right\rangle.
\]

这类梯度内积可以提供比当前 loss 更多的方向信息：训练样本 i 的更新是否帮助目标 j 的损失下降。

但它的目标是“训练样本对指定目标的贡献”，而不是“训练样本自身是否学得更好”。原论文还指出，mini-batch 的整体损失变化没有天然唯一的样本分配方式，实际使用一阶近似分摊。

来源：
https://proceedings.neurips.cc/paper/2020/file/e6385d39ec9394f2f3a354d9d2b88eec-Paper.pdf

**Characterizing the Influence of Graph Elements — ICLR 2023**

该工作针对 SGC 推导节点/边移除对模型参数和测试表现的影响估计，明确指出图节点和边在 GNN 中存在相互依赖。它属于图数据元素的反事实影响分析，不是无监督节点级 GCL 的训练进展反馈。

来源：
https://openreview.net/pdf?id=51GXyzOKOp

**Node-Level Data Valuation on Graphs — TMLR 2025**

该工作在半监督传导式图学习中研究节点的数据价值，以节点加入/移除后的效用变化衡量边际贡献，并区分 learning influence 和 overall influence。它指出节点不仅能通过监督损失影响训练，也能通过图结构影响其他节点表示；实验观察到节点影响存在集中性和同步性。

但其效用评估依赖真实标签和分类表现。它证明了图节点影响需要考虑关系与图结构，却没有给出符合本项目预训练要求的无标签节点学习进展指标。

来源：
https://openreview.net/pdf?id=tNyApIqDSJ

### 6.5 InfoNCE 改善不保证下游分类改善

Robinson et al., *Can Contrastive Learning Avoid Shortcut Solutions?*（NeurIPS 2021）从理论和实验上表明，InfoNCE 可能偏向某些易于区分的特征并抑制其他有预测价值的特征；作者观察到，降低 InfoNCE loss 可能同时伴随某些下游任务性能下降。

这不是节点级 GCL 的直接实验，但它足以否定一个过强假设：只要节点对比目标改善，就能推出该节点的分类表示质量改善。

来源：
https://pmc.ncbi.nlm.nih.gov/articles/PMC9089441/

## 七、候选学习进展信号的可识别性与可靠性

| 候选信号 | 可以识别什么 | 不能证明什么 | 判断 |
|---|---|---|---|
| 当前节点 InfoNCE loss、正负相似度、margin | 当前 anchor 的对比难度与状态 | 节点自身的独立学习进展 | 已有状态指标 |
| loss 差分、EMA、历史排名 | 某个节点的对比目标随时间如何变化 | 变化是节点自身造成，还是负样本/其他表示造成 | 不可靠的独立进展指标 |
| 节点表示变化量、梯度范数 | 表示变化幅度、当前优化压力 | 变化方向是否提高语义/分类质量 | 不是学习质量指标 |
| Anchor/positive/negative 角色梯度分解 | 不同对比角色分别对表示产生什么优化作用 | 哪个角色使节点分类能力真正改善 | 有诊断价值，不是进展指标 |
| 节点梯度与全局梯度的内积 | 某个 anchor 损失项对整体 InfoNCE 更新的方向贡献 | 节点自身是否学得更好 | 可计算的目标贡献归因 |
| TracIn 式节点间梯度内积 | 使用一个 anchor 损失更新后，另一个 anchor 目标可能如何变化 | 目标节点的语义改善 | 依赖所选目标的影响估计 |
| 节点移除/加入后的反事实效用 | 节点对指定效用的边际贡献 | 无标签条件下的固有学习进展 | 研究工具，不是在线训练信号 |
| 固定参考负样本下的损失变化 | 相对于特定固定候选集合的对比目标变化 | 对真实语义目标的改善 | 可控诊断，但参考集合具有任意性 |

### 7.1 是否存在超出当前状态指标的信息？

存在，但需要准确命名。

- 梯度方向、梯度对齐和 TracIn 式影响可以提供当前损失值与相似度之外的信息。
- 它们描述不同 anchor 损失项之间的优化协同或冲突，以及一个损失项对指定目标的影响。
- 这种信息属于**优化贡献和目标间影响**，不属于节点自身的学习进展。

如果把这些指标用于训练样本选择或权重调整，实际上是在改变哪些损失项对全局自监督目标的贡献，而不是识别某个节点是否正在获得更好的表示。

这可能是一个独立的优化研究问题，但本轮没有证据证明它能够提升冻结节点分类，也不应为了保留方向三而把它重新包装成“学习进展反馈”。

### 7.2 DoCL 的 learning frontier 能否自然成立？

DoCL 的核心分数由目标残差和模型输出沿训练过程的变化共同决定。它选择当前仍有目标差距、同时正在较快接近真实目标的样本。

在标准节点级 GCL 中：
- 同一节点的两个视图提供已知正样本关系，但正样本表示本身也由当前模型产生并持续变化；
- InfoNCE 的节点损失依赖当前负样本集合；
- 一个节点的输出变化可能由其他节点的损失梯度、共享参数和邻域传播共同产生。

因此，\(1-p_{ii}\) 或节点 InfoNCE loss 不能直接视为 DoCL 的真实目标残差。它们是当前实例判别任务的相对难度指标，包含负样本状态；其时间变化也不是节点自身输出朝固定目标移动的速度。

本轮没有找到一个无需真实标签、类别数或历史教师，就能在标准节点级 GCL 中自然替代 DoCL 目标残差，同时还能将节点自身改善与外部影响区分开的信号。

这不是说自监督目标不能提供任何训练反馈，而是说**当前没有依据把它解释为 DoCL 意义上的节点自身学习进展**。

## 八、最终研究判断

### 8.1 已经能够确定的事实

1. 节点级 InfoNCE 中，节点同时作为 anchor、positive 和其他 anchor 的 negative；节点 anchor loss 不是节点的完整优化贡献。
2. 其他节点表示变化可以在自身表示不变时改变节点损失。
3. GNN 共享参数和消息传播使一个损失项的参数更新能够影响其他节点的表示。
4. 梯度归因方法可以衡量节点/损失项对指定目标的优化贡献，但结果依赖目标和归因约定。
5. 现有图数据估值研究已经处理图节点的训练和推理影响，但主要使用监督效用，不符合无标签预训练反馈的要求。
6. InfoNCE 目标改善不保证所有下游任务表现同步改善。

### 8.2 研究判断

当前最接近的可计算量包括节点损失、角色梯度、全局梯度对齐和跨节点影响分数。但它们分别对应：
- 当前对比状态；
- 当前优化压力；
- 对整体自监督目标的贡献；
- 对其他节点目标的影响。

没有哪一个在现有证据下能够被可靠解释为“该节点自身的学习改善”，更没有足够依据说明它能作为训练反馈提升冻结线性节点分类。

如果继续推进，极容易回到以下几类工作：
- 对节点 InfoNCE loss 做差分或 EMA；
- 用梯度范数或梯度变化表示节点进展；
- 用梯度内积重新命名节点贡献；
- 用当前负样本难度或历史相似度改变节点权重。

这些量都可能有诊断价值，但它们没有解决本轮的核心可识别性问题。

### 8.3 建议

**建议结束方向三当前这条“节点级学习进展识别与反馈”研究线，不再继续设计 DoCL 迁移、loss 差分、梯度变化或其他历史进展指标的变体。**

结束理由是研究对象缺乏独立、稳定的无标签定义，现有可计算替代量又主要衡量相对对比状态或优化贡献，尚无可信证据连接到冻结节点分类收益。

这项建议只针对方向三当前的问题，不否定：
- 节点级梯度分析作为机制诊断工具；
- 图数据节点贡献/影响估值作为独立研究领域；
- GCL 中其他有明确学习目标的训练组织研究；
- 未来出现独立自监督目标后重新研究节点学习进展的可能性。

若要重新考虑本方向，至少需要出现两类新证据：一是一个不依赖真实标签和类别数、且能在控制负样本与视图变化后识别节点自身改善的独立目标；二是该信号在控制当前损失、相似度和梯度规模后，仍能预测或带来更好的冻结节点分类表现。当前没有这样的证据。

## 九、研究边界与执行记录

- 本轮恢复 phase2/direction-3 最新状态，并阅读 STATE.md、RESEARCH_TOPIC.md、DECISIONS.md、AGENTS.md 及方向三前序研究文档。
- 本轮对 GCL InfoNCE 角色梯度、共享参数和图编码器训练动态进行机制分析；补充核查 TracIn、图数据估值、GNN training dynamics 及 InfoNCE 下游特征抑制相关研究。
- DoCL 只用于说明“真实目标残差 + 学习速度”的概念边界；不设计其变体。
- TKC 直接迁移、History Bank、多阶段历史表示不在本轮范围内。
- 方向一已按 D001 排除；本轮不重新研究传播—对比协同。
- 未设计方法、未运行实验、未修改任何共享状态文件。
- 本轮只新增本独立研究文档；不修改 main、research/STATE.md、research/LOG.md、research/DECISIONS.md 或 literature/INDEX.csv。
- 本轮结论为独立研究建议；方向三是否正式关闭，仍由用户最终决定。

## 十、参考文献

1. Zhu et al. *Deep Graph Contrastive Representation Learning*. GRACE. https://sxkdz.github.io/files/publications/GRL%2B-ICML/GRACE/GRACE.pdf
2. Yang et al. *How Graph Neural Networks Learn: Lessons from Training Dynamics*. ICML 2024. https://proceedings.mlr.press/v235/yang24ae.html
3. Pruthi et al. *Estimating Training Data Influence by Tracing Gradient Descent*. NeurIPS 2020. https://proceedings.neurips.cc/paper/2020/file/e6385d39ec9394f2f3a354d9d2b88eec-Paper.pdf
4. Antonelli & Bojchevski. *Node-Level Data Valuation on Graphs*. TMLR 2025. https://openreview.net/pdf?id=tNyApIqDSJ
5. Chen et al. *Characterizing the Influence of Graph Elements*. ICLR 2023. https://openreview.net/pdf?id=51GXyzOKOp
6. Robinson et al. *Can Contrastive Learning Avoid Shortcut Solutions?* NeurIPS 2021. https://pmc.ncbi.nlm.nih.gov/articles/PMC9089441/
7. Zhou et al. *Curriculum Learning by Optimizing Learning Dynamics*. AISTATS 2021. https://proceedings.mlr.press/v130/zhou21a.html
8. Pruthi et al. *Estimating Training Data Influence by Tracing Gradient Descent*. NeurIPS 2020. https://proceedings.neurips.cc/paper/2020/file/e6385d39ec9394f2f3a354d9d2b88eec-Paper.pdf
