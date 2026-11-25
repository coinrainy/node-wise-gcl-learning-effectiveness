# 候选一第二阶段：方向三——动态状态反馈机制的深入比较

**日期：** 2026-11-25  
**仓库：** coinrainy/node-wise-gcl-learning-effectiveness  
**分支：** phase2/direction-3  
**研究基线 HEAD：** f2c239a752d5273dc6d7c91b6593e6c2ec1b4013

## 0. 本轮结论

本轮按修订后的方向三定义开展：研究节点在 GCL 训练过程中形成的不同状态及其变化，判断这些信息如何改变后续学习方式，以及是否有望改善冻结节点表示。

三个反馈依据必须分开：

1. **当前状态反馈**：由当前模型的节点表示、对比损失、MI 得分、聚类熵或通道效用决定当前训练方式。
2. **参考状态比较**：将当前模型的状态与另一个独立参考模型比较。DySCoF 属于这一类。
3. **历史动态反馈**：将当前模型对某个样本的输出与该样本自身过去的输出比较。DISSect 属于这一类，但它保存的是逐样本得分，不是历史 encoder。

核心判断：

- 当前状态反馈已经在 GCL 中覆盖了节点级目标调节、困难节点附加任务、节点任务转换和节点级表示融合。泛泛地提出“按节点当前状态调整损失或任务”没有足够空间。
- 独立 proxy 与 target 的得分比较已经由 DySCoF 直接研究。其主要收益指向数据筛选和训练效率，且同时使用 proxy-target 表示正则，不能把收益全部归因于样本选择。
- DISSect 证明历史得分变化在图文配对噪声场景中有实际价值，但其机制是逐样本 CLIPScore 的历史记忆与当前分数之差，不是历史模型表示比较。直接迁移为“节点 InfoNCE loss 与 EMA loss 的差值，再做难样本筛选”，不足以构成有说服力的新 GCL 方法。
- 动态 anchor 参与可以与完整负样本池和原图消息传播分离；但 E2Neg 并没有同时保留全部节点作为负样本和完整原图传播。角色分离的可行性不等于研究贡献。
- **本轮不建议进入方法设计。** 方向三可暂时保留为有条件的研究空间，但只有在能够证明历史变化提供当前状态快照之外的决策信息，并且这种信息能改变 GCL 的实际优化、改善冻结线性分类时，才值得继续。若最后只剩损失 EMA、普通难样本采样或动态计算量控制，应结束方向三。

本轮不重启 DoCL 变体、TKC 多阶段历史表示和 History Bank；方向一继续排除。

---

## 1. 三种反馈依据的定义

设节点 \(i\) 在训练时刻 \(t\) 的当前状态为 \(q_i^t\)。

### 1.1 当前状态反馈

\[
a_i^t = F(q_i^t)
\]

模型只根据当前前向计算可得到的状态调整训练。例如，节点当前的跨视图对齐程度、当前正负 MI 得分差、聚类熵或不同表示通道的对比损失。

它回答的是：**节点现在呈现出什么状态？**

当前状态不等于节点学习进展。高损失可以表示当前困难，但不能单凭一个时刻的损失判断它正在变好、变差，还是已经停滞。

### 1.2 参考状态比较

\[
d_i^t = q_{i,\mathrm{ref}} - q_{i,\mathrm{target}}^t
\]

参考状态来自另一个独立模型或预训练模型，而不是 target 自身过去的状态。

它回答的是：**当前模型相对于一个外部参考处于什么位置？**

参考模型提供额外参照，但比较结果会同时受到参考模型能力、架构、训练数据和训练目标的影响。参考模型并不天然等于最优模型。

### 1.3 历史动态反馈

\[
d_i^t = q_{i,\mathrm{hist}}^{t-1} - q_{i,\mathrm{current}}^t
\]

历史状态来自同一模型对同一样本的过去输出，可以是预热阶段快照，也可以是逐样本 EMA。

它回答的是：**当前状态相对于自身过去发生了什么变化？**

历史反馈可能区分当前得分相似、但变化方向不同的样本。不过，历史变化不自动等于学习进步；它也可能来自负样本集合、增强视图或共享参数更新造成的变化。

---

## 2. 当前状态反馈：GCL 已覆盖的机制

### 2.1 MIRAGE：节点级 MI 目标调节与分支级反馈

**论文：** MIRAGE: Hierarchical MI-Surrogate Regulation for Graph Contrastive Learning，NeurIPS 2026。

MIRAGE 不只是给节点损失加权。公开作者回复区分了两个控制层次：

- anchor-wise setpoint \(\mu_i^{(b)}\)：为不同节点设置有界、节点特定的对齐操作点；
- branch-level reference \(\mu^\star\)：调节整个属性或结构分支的 MI surrogate 均值轨迹。

作者回复给出的 MI surrogate 为：

\[
\widehat I_i = \log |B|-\ell_i
              = \log(|B|p_i^+)
\]

其中 \(\ell_i\) 是跨视图 InfoNCE 损失，\(p_i^+\) 是正样本在 cross-view softmax 中的概率。提交版本使用全图估计池 \(|B|=N\)。因此，其反馈不是普通的损失 EMA，而是对节点正样本相对于均匀候选池基准的对齐程度进行目标调节。

完整方法还包括：

- 双视图 MI 稳定机制，控制分支级 surrogate 及 anchor 间差异；
- 面向弱 anchor 的条件结构补充路径；
- 结构路径由当前特征/表示一致性及邻居相似性等可靠性信号门控，并在 warm-up 后才允许参与。

**作者实验能支持的结论：**

- ACM 上，Adaptive、Random-fixed、Shuffled、Fixed 四种 anchor-wise target 分配准确率分别为 91.79、91.50、91.01、89.90。Adaptive 比 Shuffled 高 0.78 个百分点，说明节点与目标的对应关系有作用，不只是目标值分布有作用。
- 核心调节机制的独立收益具有数据集差异。作者回复中的 core-only 与 gated supplement 结果显示，ACM 上核心部分为 91.32，完整门控结构补充为 92.26；Citeseer 上二者均为 73.95。
- 这说明节点级当前状态调节已经可以改变优化目标，而不是单纯减少计算。

**证据边界：**

本轮未取得 MIRAGE 完整论文 PDF 和作者官方代码。上述机制细节来自公开论文页面、审稿意见及作者回复，不能视为已经通过原文和代码逐行审计。作者回复还明确承认，提交版本的全局模型选择使用带标签的 validation accuracy 来选择 \(\mu^\star\)、\(\lambda_{\mathrm{MI}}\) 和 warm-up 设置；另有两个标签派生的辅助实现选项，作者随后报告了关闭它们后的更严格检查结果。因此应区分“预训练目标不使用标签”和“整个模型选择过程完全不使用标签”。

**边界判断：** 节点特定 MI setpoint、分支级 MI 反馈以及当前状态下的结构可靠性门控，已经是直接的 GCL 先例。不能再把“按节点当前对齐程度分配不同目标”作为空白方向。

来源：[OpenReview forum](https://openreview.net/forum?id=aXCNPugdA3)（本轮可访问的是公开审稿与作者回复；未取得完整 PDF/官方代码）。

### 2.2 HCHSM：当前困难程度决定额外学习任务

**论文：** Hierarchically Contrastive Hard Sample Mining for Graph Self-Supervised Pretraining，IEEE TNNLS 2024。

HCHSM 先计算节点正、负样本对的多视图 MI 一致性得分：

\[
h_i = s_{\mathrm{neg},i}-s_{\mathrm{pos},i}
\]

得分越大，节点越困难。模型按当前得分选出 hard nodes，再让这些节点参与额外的层次学习：

\[
\mathcal L =
\underbrace{\mathcal L_{\mathrm{Graph}}}_{\text{全部节点}}
+
\lambda\underbrace{\mathcal L_{\mathrm{Subgraph}}}_{\text{困难节点}}
+
\gamma\underbrace{\mathcal L_{\mathrm{Node}}}_{\text{困难节点}}
\]

这不是从图中删除容易节点：

- 所有节点都参与基础 node-to-graph MI 目标；
- 选出的困难节点额外参与 node-to-subgraph 和 node-to-node 目标；
- 第二次筛选进一步缩小参与最后一层辅助任务的节点集合；
- 官方代码中困难节点比例随训练逐渐下降。

**负样本边界：** HCHSM 的正负样本主要由原始图和特征扰动/腐化图构造，使用 MI discriminator 区分正负配对；它不是 GRACE 式“其他节点表示进入 InfoNCE 分母”的传统跨节点负样本机制。因此，HCHSM 是当前状态驱动任务分配的先例，但不能作为保留传统节点级 InfoNCE 负样本的直接证据。

**评价：** 论文进行了下游节点分类和聚类；官方实现包含基于冻结表示的 logistic-regression 评价，但其预训练目标与标准节点级 InfoNCE 不同。

**边界判断：** “困难节点承担额外学习目标，而容易节点仍保留基础任务”已经有明确先例。若未来考虑动态 anchor 参与，不能只把 HCHSM 的 hard-node selection 改成另一种筛选分数。

来源：[论文 PDF](https://lab-ant.github.io/Papers/2024/Hierarchically_Contrastive_Hard_Sample_Mining_for_Graph_Self-Supervised_Pretraining.pdf)；[作者代码](https://github.com/WxTu/HCHSM)。

### 2.3 CurGL：根据当前聚类熵动态转换节点任务

**论文：** Multi-Task Curriculum Graph Contrastive Learning with Clustering Entropy Guidance，IJCAI 2025。

CurGL 通过当前聚类熵判断节点的聚类置信程度，再把节点分配给两种任务：

- **Discrimination task（DT）**：同一节点跨视图表示为正样本，其他节点为负样本；
- **Clustering task（CT）**：节点与自己的聚类中心构成正关系，其他聚类中心构成负关系。

当前聚类熵低的节点优先进入 CT；每轮按课程安排扩大 CT 的节点预算，剩余节点继续执行 DT。

这意味着 CurGL 已经直接研究了“根据当前节点状态改变它承担的对比任务”。但它与本项目约束存在差别：

- CT 中的负样本是其他聚类中心，不是完整节点级负样本池；
- 随着节点逐渐转入 CT，传统节点级 InfoNCE 负样本不再覆盖全部节点；
- 方法依赖 K-means 的聚类数 \(k\)，需要额外确定聚类规模；
- 论文主要评价聚类 ACC、NMI、ARI，不是冻结表示线性节点分类；
- 其主要目标是图聚类，不是一般节点表示分类。

**边界判断：** 动态任务转换并非空白；但 CurGL 不能证明在保留全部传统节点级负样本的情况下，动态改变节点任务也已被解决。

来源：[IJCAI 2025 论文](https://www.ijcai.org/proceedings/2025/0773.pdf)。

### 2.4 ASPECT：当前通道损失决定节点表示融合

**论文：** ASPECT: Node-Level Adaptive Spectral Fusion for Graph Contrastive Learning，arXiv 2026。

ASPECT 将节点表示分为低频和高频通道。每个节点的 policy 根据当前节点表示及两通道的对比损失，学习节点特定的融合比例。其 utility-aware regularizer 使用通道级对比证据引导融合策略。

它改变的是节点表示形成路径，而不是 anchor 集合：

- 标准 InfoNCE 仍然作用于全部节点；
- 所有节点仍然作为对比候选；
- 节点特定状态决定低频/高频表示在最终融合中的相对作用；
- 不使用历史轨迹来决定 policy。

作者报告冻结 encoder 后训练线性分类器，在九个数据集上取得八个最佳、一个次佳；Cora、Citeseer、PubMed 的准确率分别为 88.94、81.82、87.75。

**边界判断：** 当前状态不仅能改变损失强度和任务分配，也能改变节点表示的构成。若未来方案只是“根据节点当前损失自适应调整两类表示/信息的权重”，ASPECT 已是直接先例。

来源：[arXiv 全文](https://arxiv.org/abs/2604.01878)。

### 2.5 当前状态反馈的整体覆盖

| 工作 | 当前反馈信号 | 具体改变 | 基础节点级负样本 |
|---|---|---|---|
| MIRAGE | 节点 MI surrogate、分支 MI 轨迹 | 节点对齐目标及分支调节 | 作者回复显示使用全图 InfoNCE 估计池；代码未核实 |
| HCHSM | 正负 MI 得分差 | 困难节点额外承担子图/节点任务 | 否，使用腐化样本 MI 判别 |
| CurGL | 聚类熵 | 节点在实例判别与聚类任务间转换 | 只在 DT 中保留 |
| ASPECT | 节点的通道级 InfoNCE 损失 | 节点特定表示融合 | 是，标准 InfoNCE 全节点参与 |

当前状态反馈已经覆盖多个作用位置。其共同点是从当前模型输出获得决策依据；区别在于改变的是目标、任务还是表示构成。

---

## 3. 参考状态比较：DySCoF

**论文：** Dynamic Data Selection for Efficient SSL via Coarse-to-Fine Refinement，ECCV 2024。

DySCoF 使用一个独立预训练的较小 proxy model 作为参考，目标模型则继续训练。对同一个样本分别计算 proxy 与 target 的对比得分：

\[
S_i = s_{\mathrm{proxy}}(i)-s_{\mathrm{target}}(i)
\]

较大的差值意味着 target 相对于 proxy 的得分仍有较大差距。这里的 proxy 得分被作者当作近似的 optimal score，但它只是代理，不是真正的最优解，也没有保证 proxy 对每个样本都优于 target。

### 3.1 完整机制

DySCoF 并不只有一个筛选分数：

1. 在训练过程中周期性计算当前 mini-batch 中每个样本的 proxy-target 得分差。
2. 按差值选择一部分样本参与后续对比训练。
3. 样本保留比例按照预设 cosine schedule 逐渐降低，选择频率也随训练推进而调整。
4. 另外使用 Proxy-Guided Feature-Target Regularization（PGTR），约束 target 与 proxy 的特征表示差异。

因此，它同时改变训练样本参与方式，并通过表示正则让 target 向 proxy 的特征靠近。

### 3.2 真实收益与边界

DySCoF 使用冻结表示线性评价，实验显示在降低计算量的同时能够保持或改善部分数据集的分类表现。例如，论文报告 Tiny ImageNet 上 Ours (L) 相比 SAS (60%) 的 FLOPs 降低约 9.05%，准确率为 29.04% 对 28.11%。

但不能把这一结果全部归因于 proxy-target 样本选择：

- PGTR 本身也直接改变表示学习；
- proxy 的模型能力、训练方式和目标数据分布会影响参考分数的可靠性；
- 选择后的样本构成新的对比集合，未选样本不再作为当前 batch 的 anchor，也不再进入当前对比损失的负样本集合；
- 论文主要研究图像 SSL 的训练效率，不是图节点学习进展。

**与历史反馈的区别：** DySCoF 的 proxy 是独立参考模型；即使 target 训练很久，proxy 也不是 target 自身的历史状态。它提供的是外部相对标准，而不是同一节点的时间变化。

**证据边界：** 已取得论文和补充材料；本轮没有找到可确认的作者官方代码仓库。

来源：[ECCV 2024 论文](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/07587.pdf)；[补充材料](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/07587-supp.pdf)。

---

## 4. 历史动态反馈：DISSect

**论文：** Differential-informed Sample Selection Accelerates Multimodal Contrastive Learning，ICCV 2025。  
**官方代码：** https://github.com/MediaBrain-SJTU/DISSect

DISSect 研究图文配对噪声。作者观察到，干净配对可能在早期被学好，之后相关性得分下降；噪声配对可能在后期被模型逐渐记住，相关性得分反而上升。

它使用：

\[
\delta_i^t =
s_{i,\mathrm{hist}}^{t-1}
-
s_{i,\mathrm{curr}}^t
\]

其中得分是图像和文本表示的 CLIPScore。差值较大的样本被优先保留。

### 4.1 原论文和官方代码的核查

DISSect 有两种历史参考方式：

- **Warmup baseline**：记录预热阶段的样本得分，后续以预热阶段得分作为固定参考。
- **Temporal ensemble / historical baseline**：为每个样本维护历史得分 EMA。

官方代码中的 historical sampling 逻辑为：

\[
s_{i,\mathrm{hist}}^t =
0.9s_{i,\mathrm{hist}}^{t-1}
+
0.1s_{i,\mathrm{curr}}^t
\]

随后计算历史得分与当前得分的差值，并选择差值较大的样本。

**关键更正：DISSect 不保存历史 encoder 参数，也不把当前 encoder 与历史 encoder 逐一做表示比较。** 它保存的是逐样本历史 CLIPScore。论文中的历史状态是得分记忆，而不是历史网络或多阶段表示库。

### 4.2 它真正改变了什么

DISSect 对每个 mini-batch 选出 top-k 样本，并只在选中子集上计算对比损失。因此，未选中的图文配对同时失去：

- 当前 batch 中的 anchor 参与；
- 当前 batch 中作为其他样本负样本的参与。

这点对 GCL 迁移很重要：它不是只减少 anchor，而是一起改变了对比候选集合。

### 4.3 作者实验能支持什么

论文在 CC3M、CC12M 和 YFCC15M 上预训练 CLIP，并在 MS-COCO、Flickr30K 等任务上评价图文检索。CC3M 的 MS-COCO 实验中，DISSect-Warmup 在 30% 选择比例下接近全量训练；50% 选择比例下多个检索指标超过全量训练基线。CC3M 训练达到 DISSect 自身最佳表现时，30% 选择比例相比全量训练的时间减少约 63%。

因此，DISSect 的结果不只是“少算一些样本”，它在图文噪声场景下也改善了检索质量。但这些收益依赖图文配对噪声与记忆规律，不能直接归因于一般节点学习进展。

### 4.4 对 GCL 的迁移边界

DISSect 的关键假设是：干净图文配对和错误图文配对具有不同的历史得分变化规律。

无监督节点级 GCL 的正样本通常是同一节点在不同视图中的表示，并不存在同样定义的图文配对错误。节点 InfoNCE 的得分变化还受到其他节点负样本、温度、增强视图、共享参数和 GNN 消息传播的共同影响。

所以：

- 节点历史得分变化可能包含当前快照没有的时间信息；
- 但它不自动等于节点自身学习进展；
- 仅将 CLIPScore 换成节点 InfoNCE loss，再对 EMA 差值做 top-k，属于直接迁移样本筛选机制，研究贡献不足；
- 必须先确认历史变化是否改变了节点后续学习决策，并且这种改变能改善冻结表示，而不只是减少训练样本。

来源：[ICCV 2025 论文](https://openaccess.thecvf.com/content/ICCV2025/papers/Zhao_Differential-informed_Sample_Selection_Accelerates_Multimodal_Contrastive_Learning_ICCV_2025_paper.pdf)；[官方代码](https://github.com/MediaBrain-SJTU/DISSect)。

---

## 5. GCL 中动态节点选择、anchor 参与和任务分配的边界

### 5.1 CGDS：改变每个 anchor 的候选节点角色，不是筛除 anchor

**论文：** Curriculum-guided dynamic division strategy for graph contrastive learning，Knowledge-Based Systems 2024。

CGDS 对每个 anchor，根据结构相似性和属性相似性对候选节点排序，并把节点划分为正样本、负样本和暂不参与的 fuzzy zone。训练开始时只选取容易区分的一小部分正负样本，之后按照课程安排逐渐扩大正负集合、缩小 fuzzy zone。

重要区别：

- 其排序在训练前根据结构和属性完成；
- 训练中的动态变化主要来自预设的迭代课程，而不是当前模型预测或历史轨迹；
- 它改变的是相对于每个 anchor 的正、负、模糊角色；
- 论文描述的单位是每个 anchor 的候选集合，没有证据表明它通过全局动态筛选减少 anchor 数量；
- fuzzy-zone 节点不进入该 anchor 的正负候选，但仍然是图中的节点。

因此，CGDS 已经覆盖了动态调整节点正负角色和课程式样本分配。它不等于动态 anchor 选择，也不等于历史反馈。

**证据边界：** 本轮取得出版方页面的摘要和引言等可访问内容，但未能访问完整方法 PDF，也未找到作者官方代码。具体采样公式和训练实现不作超出可见证据的推断。

来源：[Knowledge-Based Systems 论文页面](https://doi.org/10.1016/j.knosys.2024.112163)。

### 5.2 E2Neg：代表节点作为 anchor 和负样本，其他节点提供局部消息

**论文：** Does GCL Need a Large Number of Negative Samples? Enhancing Graph Contrastive Learning with Effective and Efficient Negative Sampling，AAAI 2025。  
**官方代码：** https://github.com/hedongxiao-tju/E2Neg

E2Neg 通过谱聚类和中心性选出代表节点，并围绕代表节点构造局部重构子图。

官方代码与原论文共同确认：

- 代表节点是实际计算 InfoNCE 的 anchor；
- 正样本是代表节点跨视图的表示；
- 负样本也来自其他代表节点；
- 普通节点不作为 InfoNCE anchor，也不进入完整节点级负样本池；
- 普通节点通过被分配到代表节点的局部子图，为代表节点提供消息传播信息。

它还限制一个邻居最多连接到一个中心节点，并使用从邻居指向中心的重构边。因而，E2Neg 并不是“完整原图传播 + 只减少 anchor”；它同时改变了图传播结构和负样本集合。

E2Neg 的聚类数是独立配置的采样超参数，不是直接从真实标签读取类别数。其核心收益是减少负样本和训练成本，并在下游节点分类中验证表示质量。

**边界判断：** E2Neg 证明 anchor 与消息来源可以分离，但它没有证明在减少 anchor 的同时保留全部原始节点作为负样本、并保留完整原图消息传播。

来源：[AAAI 2025 论文](https://ojs.aaai.org/index.php/AAAI/article/download/33925/36080)；[官方代码](https://github.com/hedongxiao-tju/E2Neg)。

### 5.3 其他近期相邻工作

- **ASFS（2026）**：通过属性—结构融合和深度聚类自校正，迭代调整正样本选择。它属于正样本关系的动态修正，不是动态 anchor 筛选，也不是历史轨迹反馈。本轮仅取得出版方摘要，未取得完整实现。[论文页面](https://www.sciencedirect.com/science/article/pii/S2590005626001189)。
- **DAMR（2025）**：通过动态调整与互相校正处理多尺度图结构和邻居支持关系。它更接近动态调整结构关系及邻居贡献，不是节点历史状态反馈。[论文 DOI](https://doi.org/10.1016/j.knosys.2025.114482)。
- 这些工作说明，动态改变节点正样本关系、邻居关系和结构贡献已经有相关研究；但不能因此推导出所有历史反馈或 anchor 参与机制都已被覆盖。

### 5.4 MERIT 的负样本事实更正

MERIT 使用 EMA target network，并包含 cross-view 和 cross-network contrastiveness。其跨网络对比机制保留节点级负样本，并不是完全不使用负样本的纯自蒸馏方法。

此前研究记录中“MERIT 不保留节点级负样本”的判断已经更正。本轮以 TKC 深入研究和 GCL boundary review 的代码核查为准。

这意味着：

- EMA target network 与节点级负样本结合，已有 GCL 先例；
- DISSect 的逐样本历史得分 EMA 与 MERIT 的 EMA target representation 是不同机制；
- 不能把“使用历史 EMA 信息且保留负样本”直接作为新的 GCL 贡献。

来源：[MERIT 论文](https://arxiv.org/abs/2105.05682)；[代码仓库](https://github.com/GRAND-Lab/MERIT)。

---

## 6. Anchor、positive、negative、message source 必须分开分析

节点在标准节点级 InfoNCE 中至少承担四种不同作用：

| 角色 | 作用 | 是否必然与 anchor 选择绑定 |
|---|---|---|
| Anchor | 计算自身正样本对齐与负样本区分损失 | 是，直接决定该节点是否有自己的 anchor 损失 |
| Positive | 同一节点另一视图的表示，作为自身对齐目标 | 与该节点的 anchor 损失相关 |
| Negative | 其他节点的表示，进入当前 anchor 的分母 | 不必与 negative-key 集合绑定 |
| Message source | 通过原图邻接关系向其他节点提供信息 | 不必与 anchor 集合绑定 |

### 6.1 动态 anchor 选择能否保留传统负样本？

可以。设当前选择的 anchor 集合为 \(A_t\)，但保留所有节点 \(V\) 作为负样本候选：

\[
\mathcal L_t =
\frac{1}{|A_t|}
\sum_{i\in A_t}
\ell_{\mathrm{InfoNCE}}
\left(
z_i^{(1)},z_i^{(2)};
\{z_j^{(1)},z_j^{(2)}\}_{j\in V}
\right)
\]

此时：

- 只有 \(A_t\) 中的节点直接承担 anchor 损失；
- 全部节点仍然可以作为负样本；
- 全部节点仍然进入完整图的 GNN 消息传播；
- 未选中的节点仍可能通过作为其他 anchor 的负样本，以及通过邻域传播获得梯度；
- 未选中节点本轮没有自己的正样本对齐损失。

这在数学和实现机制上成立，并不需要删除节点、缩小负样本池或改变原图结构。

但它不是免费的：如果编码器仍然处理完整图，GNN 前向计算成本不会因为 anchor 减少而同步下降；主要减少的是对比损失中 query/anchor 对应的计算行数。更重要的是，不同节点直接获得正样本对齐梯度的频率会发生变化。

因此，若研究目标是冻结表示分类质量，动态 anchor 参与必须证明它改善了学习过程，而不是只证明它减少了计算量。

### 6.2 现有方法在四种角色上的位置

| 方法 | Anchor 参与 | Positive / Negative 参与 | Message source 参与 |
|---|---|---|---|
| MIRAGE | 全图 anchor 级调节；未报告筛除 anchor | 全图 InfoNCE 估计池（依据作者回复） | 图结构与条件结构路径 |
| HCHSM | 全部节点参与基础任务；困难节点参与额外任务 | 腐化图样本 MI 判别 | 全部基础图参与 |
| CurGL | 全部节点分配到 DT 或 CT | 从节点负样本逐步转向聚类中心负样本 | 图结构参与 |
| ASPECT | 全部节点 | 标准 InfoNCE 全节点参与 | 完整图 |
| CGDS | 每个 anchor 都有自己的候选划分 | 正、负、fuzzy 角色动态变化 | 原图仍在 |
| E2Neg | 只有代表节点 | 正负样本均来自代表节点 | 局部重构子图中的邻居 |
| DySCoF | 选择后的样本 | 选择后的样本共同构成对比集合 | 不涉及图结构 |
| DISSect | 选择后的图文配对 | 选择后的配对共同构成对比集合 | 不涉及图结构 |

---

## 7. 三种反馈机制的实质比较

| 维度 | 当前状态反馈 | 参考状态比较 | 历史动态反馈 |
|---|---|---|---|
| 信息来源 | 当前模型当前输出 | 当前模型 + 独立参考模型 | 同一模型过去输出 + 当前输出 |
| 主要含义 | 当前难度、对齐程度、通道效用或聚类置信度 | 相对于外部参照的差距 | 相对于自身过去的变化 |
| 是否有时间信息 | 没有，除非额外加入训练日程 | 参考本身通常固定 | 有 |
| 已有直接先例 | MIRAGE、HCHSM、CurGL、ASPECT | DySCoF | DISSect；GCL 中另有 EMA teacher 等相邻先例 |
| 常见作用位置 | 损失目标、表示融合、任务分配 | 样本筛选、表示正则 | 样本筛选 |
| 对负样本的影响 | 依方法而定 | DySCoF 选择后缩小 batch 对比集合 | DISSect 选择后缩小 batch 对比集合 |
| 已证明的主要收益 | 节点表示质量、任务分配效果 | 训练效率及部分线性评价收益 | 图文检索质量和训练效率 |
| 向 GCL 节点分类迁移的主要障碍 | 当前状态机制已有较多覆盖 | proxy 能力与节点状态可比性 | 图文噪声记忆规律不等于节点学习进展 |

### 7.1 历史信息是否提供当前快照之外的决策信息？

答案需要分两层：

**一般意义上，历史信息确实包含当前快照不具备的内容。** 两个节点在当前时刻可能具有相近的 InfoNCE 损失，但此前的变化方向和幅度不同。单一当前快照不能还原完整的变化过程。

**但 DISSect 只能证明这种差异在特定图文噪声任务中有价值。** 它不能证明 GCL 节点历史得分差可以识别节点的真实学习进展，更不能证明它会改善冻结节点分类。

此外，GCL 的节点状态是相互耦合的：

- 一个节点作为其他节点的 negative key，会影响其他 anchor 的损失；
- 其他节点通过共享参数和 GNN 消息传播影响该节点表示；
- 对比候选集合和增强视图的变化，会改变节点的当前得分。

因此，历史反馈应被理解为“同一节点在不断变化的图对比学习环境中，其状态输出如何变化”，而不是独立节点的内在学习进度。

### 7.2 参考状态是否比历史状态更有价值？

不一定。

- Proxy 能提供外部比较基准，但它的质量和 target 的可比性决定了差值的意义。DySCoF 的 proxy-target gap 是一个外部差距，不是节点历史。
- 历史 EMA 能提供变化趋势，但若只保存一个损失分数，可能只是普通难样本采样的另一种写法。
- 当前状态反馈已经能直接控制损失、表示融合和任务分配；如果历史信息没有改变任何当前状态不能决定的训练动作，就没有必要额外维护历史。

因此，三者的价值不取决于“动态”这个名称，而取决于反馈信息是否改变了实际学习过程，并产生冻结表示质量收益。

---

## 8. 剩余研究空间与独立判断

### 8.1 不建议继续的泛化构思

以下构思已有充分先例或证据不足：

1. 根据节点当前 InfoNCE loss 调整节点权重：属于当前状态反馈，MIRAGE、ASPECT 等已有直接机制。
2. 根据当前得分选择困难节点，让困难节点承担更多任务：HCHSM 已有明确先例。
3. 根据当前聚类置信度把节点分配给不同对比任务：CurGL 已有直接先例。
4. 根据 proxy 与 target 的分数差选择训练样本：DySCoF 已有直接先例。
5. 根据当前损失与 EMA 历史损失的差值做 top-k：容易退化为 DISSect 式历史难样本选择，不能直接视为新 GCL 学习机制。
6. 只减少 anchor 数量以降低计算：E2Neg 已经证明代表节点训练可以减少成本；若不改善表示质量，与当前研究目标不一致。

### 8.2 尚未完全封闭的空间

目前唯一值得保留的不是某个预设模块，而是一个更窄的判断：

**历史状态变化能否改变节点在后续 GCL 中承担的学习作用，并且这种改变是否比仅依据当前状态更有效？**

这里的学习作用不预设为 anchor 选择。它也可能位于目标强度、节点参与方式或不同学习任务的分配。关键在于：

- 历史变化必须提供当前状态快照之外的有效决策信息；
- 不能只是把当前损失做 EMA 平滑，再选择困难节点；
- 不应通过删除所有未选节点而破坏传统节点级负样本；
- 如果动态减少 anchor，应保留完整负样本池和原图结构参与，除非有充分证据说明改变这些机制本身有益；
- 最终收益应体现在冻结节点表示的线性分类，而不是仅仅减少 FLOPs。

这仍是待验证研究空间，不是已经成立的问题，更不是一个现成的方法方案。

### 8.3 是否进入方法设计？

**本轮结论：暂不进入方法设计。**

原因不是历史反馈已经被 GCL 完全研究，而是当前证据尚未建立以下两点：

1. DISSect 的历史得分差在 GCL 节点场景中能否反映具有决策价值的变化，而不是普通损失波动或难度变化；
2. 这种历史信息能否改变节点后续学习，并在保留传统负样本的条件下改善冻结表示分类。

如果后续只能找到损失 EMA、普通难样本选择或计算量调度，应结束方向三，而不是为了保留方向不断增加状态变量。

如果能从已有研究中找到更充分依据，说明历史变化会导致不同的后续学习需求，再考虑进入方法设计。当前不预设具体指标、模块、anchor 选择策略或任务转换方式。

---

## 9. 证据完整性记录

| 工作 | 原论文 | 作者官方代码 | 本轮可确认程度 |
|---|---|---|---|
| MIRAGE | 未取得完整 PDF | 未找到 | 公开审稿/作者回复可确认核心机制，细节保留边界 |
| HCHSM | 已取得 | 已检查 | 核心机制和困难节点任务分配已核查 |
| CurGL | 已取得 | 未找到 | 任务转换和聚类负样本机制已核查 |
| ASPECT | 已取得 arXiv 全文 | 未找到 | 当前通道损失反馈、InfoNCE 和线性评价已核查 |
| DySCoF | 已取得论文与补充材料 | 未找到可确认的作者仓库 | proxy-target 评分、PGTR、选择日程和线性评价已核查 |
| DISSect | 已取得 ICCV 全文 | 已检查 | 历史得分 EMA、warm-up 版本、top-k 选择和训练作用已核查 |
| CGDS | 出版方摘要及引言可访问，完整 PDF 未取得 | 未找到 | 动态正负角色与课程边界可确认，具体实现保留边界 |
| E2Neg | 已取得 AAAI 全文 | 已检查 | anchor、negative、message source 的分离已核查 |
| ASFS | 仅出版方摘要 | 未找到 | 仅作近期正样本动态修正的相邻工作 |
| DAMR | 仅摘要/元数据 | 未找到 | 仅作结构和邻居动态调整的相邻工作 |
| MERIT | 已有前轮原论文和代码核查 | 已有 | 采用此前更正：跨网络对比保留节点级负样本 |

## 10. 本轮参考资料

1. [MIRAGE — OpenReview forum](https://openreview.net/forum?id=aXCNPugdA3)
2. [HCHSM — TNNLS paper](https://lab-ant.github.io/Papers/2024/Hierarchically_Contrastive_Hard_Sample_Mining_for_Graph_Self-Supervised_Pretraining.pdf)
3. [HCHSM — official code](https://github.com/WxTu/HCHSM)
4. [CurGL — IJCAI 2025 paper](https://www.ijcai.org/proceedings/2025/0773.pdf)
5. [ASPECT — arXiv](https://arxiv.org/abs/2604.01878)
6. [DySCoF — ECCV 2024 paper](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/07587.pdf)
7. [DySCoF — supplementary](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/07587-supp.pdf)
8. [DISSect — ICCV 2025 paper](https://openaccess.thecvf.com/content/ICCV2025/papers/Zhao_Differential-informed_Sample_Selection_Accelerates_Multimodal_Contrastive_Learning_ICCV_2025_paper.pdf)
9. [DISSect — official code](https://github.com/MediaBrain-SJTU/DISSect)
10. [CGDS — Knowledge-Based Systems 2024](https://doi.org/10.1016/j.knosys.2024.112163)
11. [E2Neg — AAAI 2025 paper](https://ojs.aaai.org/index.php/AAAI/article/download/33925/36080)
12. [E2Neg — official code](https://github.com/hedongxiao-tju/E2Neg)
13. [ASFS — Knowledge-Based Systems 2026](https://www.sciencedirect.com/science/article/pii/S2590005626001189)
14. [DAMR — Knowledge-Based Systems 2025](https://doi.org/10.1016/j.knosys.2025.114482)
15. [MERIT — arXiv](https://arxiv.org/abs/2105.05682)
16. [MERIT — code](https://github.com/GRAND-Lab/MERIT)

---

**仓库操作约束：** 本文是独立研究报告。只新增本文件，不修改 main，不修改共享 STATE.md、LOG.md、DECISIONS.md、INDEX.csv，不创建新分支。
