# IOT-CL — Understanding and Generalizing Contrastive Learning from the Inverse Optimal Transport Perspective

Liangliang Shi, Gu Zhang, Haoyu Zhen, Jintao Fan, Junchi Yan. ICML 2023, PMLR 202:31408–31421. [正式论文页面](https://proceedings.mlr.press/v202/shi23j.html) · [PDF](https://proceedings.mlr.press/v202/shi23j/shi23j.pdf)。状态：正式全文§2–4、Eq.(1)–(25)、Algorithm 1、Table 1–4已核；未找到作者代码链接；未在图数据上实验。2026-12-05整理。

## 1. 研究问题与完整方法

作者不再只把对比学习理解为逐个 anchor 的正负样本比较，而是把一个 mini-batch 中两个视图的表示看作两个点集，通过匹配矩阵统一组织所有样本对。

给定两视图表示 (Z,Z')，构造代价矩阵 (C^\theta_{ij})，默认使用余弦距离。内层求解带熵正则的最优传输耦合：

\[
P^\theta=\arg\min_{P\in\mathcal U}\langle C^\theta,P\rangle-\epsilon H(P)
\]

外层以已知的跨视图同实例对应关系 \(\widetilde P\) 监督学习到的耦合：

\[
\mathcal L=\mathrm{KL}(\widetilde P\Vert P^\theta)
\]

表示编码器决定代价矩阵，最优传输根据代价和边缘约束决定整个 batch 的匹配分布；因此一个样本对的匹配质量受到其他样本对共同影响。

## 2. 三种边缘约束及其完整学习含义

论文通过改变耦合矩阵的约束，得到三种不同的对比目标：

1. **\(\mathcal U(a)\)：仅约束行边缘。** 每个 anchor 的总匹配质量固定，另一视图各候选的匹配质量由当前相似度决定。内层解为逐行 softmax，外层目标严格等价于 InfoNCE。论文还给出温度 \(\tau\) 与 OT 熵正则系数 \(\epsilon\) 的对应关系。
2. **\(\mathcal U(1)\)：只约束整个矩阵的总质量。** 内层解对整个代价矩阵做一次全局归一化，不再逐 anchor 独立归一化。每个匹配概率受到全矩阵所有样本对影响。
3. **\(\mathcal U(a,b)\)：同时约束行、列边缘。** 每个视图中的每个样本都获得固定的总匹配质量，内层通过 Sinkhorn 迭代求解。它形成跨 anchor、跨候选节点的双边全局匹配，而不只是逐行竞争。

在 SimCLR 设定下，作者将两个视图的 2N 个表示合并，禁止节点与自身匹配，跨视图同实例作为正匹配，其余样本对作为负匹配。Algorithm 1 使用 Sinkhorn 交替归一化行列，并以正匹配位置的耦合概率计算损失。

## 3. 负样本在 IOT-CL 中的作用

IOT-CL 的基础外层目标主要监督正匹配矩阵；负样本通过其他匹配位置参与内层耦合，但没有单独的负样本耦合目标。

作者进一步提出耦合矩阵上的 uniformity penalty：

- 保留正匹配位置当前的耦合概率；
- 将所有负匹配位置替换为其平均匹配概率，构成目标矩阵 \(\bar Q^\theta\)；
- 最小化 \(\mathrm{KL}(\bar Q^\theta\Vert P^\theta)\)。

该项直接要求负匹配概率低且彼此均匀，降低负匹配概率的波动。它已经是一个跨 anchor 的负匹配均匀化机制，不是逐 anchor 的负样本权重，也不是显式的 anchor-positive-negative 三元组损失。

## 4. 作者实验与证据边界

- 论文在 CIFAR-10、CIFAR-100、SVHN 和 ImageNet-100 上使用 SimCLR/ResNet-50 框架。
- 预训练使用图像增强、mini-batch 和 IOT-CL；下游冻结卷积编码器进行线性分类，也报告 k-NN。
- Table 1 比较 \(\mathcal U(1)\)、\(\mathcal U(a)\) 与不同 Sinkhorn 迭代次数的 \(\mathcal U(a,b)\)。
- Table 2 中，带 uniformity penalty 的 IOT-CL 在 CIFAR-10、CIFAR-100、SVHN 的线性分类分别为 90.98、67.59、93.22；对应 InfoNCE 为 90.61、66.34、91.64。ImageNet-100 的线性分类为 68.32，InfoNCE 为 67.35。
- 这些是作者视觉实验，不是图节点 GCL 证据；论文未报告 Cora、CiteSeer 或其他属性图上的节点分类。
- 本次未发现作者公开代码，未运行或复现。

## 5. 与 Neg-MMIOT-CL 的关系及对本项目的意义

Neg-MMIOT-CL（arXiv 2026）明确在 IOT-CL 的全局匹配视角上继续发展：它认为仅监督正匹配不足以显式表达负样本排斥，因此进一步将 anchor、positive、negative 三者纳入多边缘耦合，并提出 PushPull 作为较高效的正负分开耦合版本。

因此，**跨 anchor 的全局匹配、双边 Sinkhorn 约束，以及负匹配概率的全局均匀化，均不是本项目尚未有人提出的宽泛新方向**。Neg-MMIOT-CL 也已明确提出跨 anchor 的三元组联合比较。后续研究不能仅以“让不同 anchor 共同参与”或“给负样本加入 OT”作为创新点。

当前仍可研究的是这些成熟方法如何适配真实同配属性图：图节点并非独立同分布样本，节点之间存在结构依赖、正负关系不对称以及不同的负样本候选范围。统一的行列均匀边缘是否适合节点级 GCL，值得进一步检验；是否需要根据每个节点实际可参与的负样本集合定义非均匀边缘，也需要通过完整学习过程比较。

**方法定位：** 重要的跨领域对比学习基础方法和 Neg-MMIOT-CL 的直接前序；不是图节点 GCL 方法，也不是已验证适用于本项目的底座。
