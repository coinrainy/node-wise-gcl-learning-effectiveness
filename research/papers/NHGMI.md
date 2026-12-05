# NHGMI — Heterogeneous Graph Multi-view Infomax with Node-wise Contrasting Samples Selection

Qing Li, Hang Ni, Yuanchun Wang. *Knowledge-Based Systems* 289 (2024), 111520. [DOI: 10.1016/j.knosys.2024.111520](https://doi.org/10.1016/j.knosys.2024.111520)；[作者代码原仓库](https://github.com/Frederick-the-Fox/NHGMI)（当前仓库跳转至 [KennyNH/NHGMI](https://github.com/KennyNH/NHGMI)）。

**证据状态：正式摘要/可检索方法片段及作者代码的模型、样本掩码、训练和评价路径已核；未运行。代码引用的 property.get_hybrid_sim 外部模块未包含在公开仓库，故相似度矩阵的完整来源无法复现核实。** 本文是异构图的节点级多视图方法，适合作为节点级样本选择与视图协作的邻近参考，不是普通同配属性图直接基线。

## 1. 完整视图与表示组织

目标节点类型来自异构信息网络（HIN）。方法构造两类视图：

- **Meta-path view**：每条预定义 meta-path 对应一个目标节点图，使用独立 GCN 编码；随后通过 semantic attention 融合为 \(z_{mp}\)，同时保留每条路径的局部表示 \(z_{mp}^{(p)}\)。
- **Network-schema view**：从不同类型邻居采样，先在每种邻居类型内做 intra-type attention，再通过 inter-type attention 得到 \(z_{sc}\)。

作者的核心训练关系不是只做 meta-path 与 schema 的一次对齐，而是：
1. 每个 meta-path-specific 表示与聚合 meta-path 表示进行对比；
2. schema 表示与聚合 meta-path 表示进行对比。

作者代码中由同一个 MultiContrast 模块和投影头计算：

\[
L=L_{mp\leftrightarrow mp\_aggregate}+L_{sc\leftrightarrow mp\_aggregate}.
\]

每个 MultiContrast.cal 又同时使用 inter-view 与 intra-view 的相似度项，形成双向局部/聚合视图判别。两个视图分支共享同一个聚合 meta-path 表示作为参照。

## 2. Node-wise 正负样本选择

作者摘要称其根据节点相似度选择正负样本，避免把所有其他节点一律视为负样本。公开代码中的具体掩码如下：

- 先由 get_hybrid_sim(dataset, mps_path, isnorm=True) 得到节点相似矩阵 sim_mat。随后把对角线设为 1.1，保证同一节点相似度最大。
- **Positive mask**：对每个 anchor，按相似度取 top-num_pos 个节点。对角线因此必定在正样本集合中；当 num_pos>1 时，还会纳入若干其他高相似真实节点。
- **Negative mask**：代码当前实现为 sim_mat<=0 的节点对进入负样本集合；正相似节点不在 top-num_pos 时，也不会被当作负样本。
- 每个方向的分母同时包含跨视图负相似度和同视图负相似度；同视图对角线先被移除。正项则由跨视图相似矩阵与正掩码加权求和。

因此，NHGMI 的节点级负样本是**其他真实节点表示中经相似度筛选出的候选**，不是特征打乱的腐化节点；但也不是标准 InfoNCE 中“所有其他节点都作为负样本”的全量负池。每个节点的正负候选集合由其相似度行决定，属于 node-wise sample selection，而不是为不同节点分配不同任务类型。

### 必须保留的代码边界

1. get_hybrid_sim 从作者本机的 HeCo 路径导入，当前 NHGMI 仓库没有该模块；无法确认该相似度矩阵究竟由哪些属性/结构量构成，也无法完整验证其是否完全不依赖标签。
2. 代码计算了 num_real_neg = num // rank_ratio，但当前 neg_mask_init 没有使用该数量；旧的 rank-based 负样本选择被注释掉，实际使用 sim_mat>0 阈值掩码。neg_mask_random_add 也未在实际前向路径调用，gamma 未进入当前损失。
3. pos.npz 被数据加载并传入模型，但当前 MultiContrast.cal 使用的是初始化时的 self.pos，没有使用传入的 pos 矩阵。
4. 由于 get_hybrid_sim 缺失，不能把作者摘要中的“noise-free”直接升级为已验证的无假负保证。

数据集默认 num_pos 也不同：ACM=1、DBLP=3、AMiner=1、Freebase=21、IMDB=1；因此不同数据集上正样本中除同身份外的额外相似节点数量不同。

## 3. 训练职责与最终读出

- 预训练目标没有直接调用真实类别标签；标签在主脚本中被加载并用于下游分类器。nb_classes 由标签维度确定，用于评价头。
- Meta-path-specific 编码器、meta-path 聚合注意力、schema 编码器以及共享 MultiContrast 投影头共同训练。
- **最终 get_embeds 只返回聚合 meta-path 表示 \(z_{mp}\)**；schema 分支 \(z_{sc}\) 参与训练，但不进入最终 embedding 的拼接或求和。
- 下游分类器是对 detach 后 embedding 训练的线性 LogReg，形式上是冻结表示评价。

但公开代码的验证流程有明显测试集泄漏：validate 每个预训练 epoch 都计算 validation 和 test 指标；主脚本再用 metric.sum()（包含 test macro-F1、micro-F1 和 AUC）选择最佳预训练 epoch。故不能把该代码的结果当作严格 test-isolated 的冻结线性评价证据。

## 4. 对 W005-F 的价值与边界

NHGMI 对 F 的主要价值是提供一个明确的**节点级候选样本集合按节点相似度定制**的实例：
- 与 CurGL 不同，它没有把不同节点分配给不同训练任务，而是在同一对比目标中为每个节点分别选择正负样本；
- 与普通多视图对比不同，它把 meta-path-specific、聚合 meta-path 和 schema 表示放在同一 inter-intra 目标中；
- 训练时使用的 schema 分支与最终输出分支不对称，说明训练参照不必全部进入最终表示。

边界同样明确：它面向异构信息网络，样本选择矩阵的来源代码缺失，负池仅保留相似度非正的真实节点，且官方验证使用测试指标选 checkpoint。它不能作为普通同配属性图上的直接合规基线，也不能证明相似度阈值足以无噪声地划分正负样本。
