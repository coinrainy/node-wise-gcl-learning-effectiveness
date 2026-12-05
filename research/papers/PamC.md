# PamC / PamCGC — Efficient Block Contrastive Learning via Parameter-Free Meta-Node Approximation

Gayan K. Kulatilleke, Marius Portmann, Shekhar S. Chandra. *Neurocomputing* 561 (2023), 126850. [正式出版页](https://doi.org/10.1016/j.neucom.2023.126850) · [arXiv:2209.14067](https://arxiv.org/abs/2209.14067) · [正式出版摘要](https://www.sciencedirect.com/science/article/pii/S0925231223009736) · [作者代码](https://github.com/gayanku/PAMC)，固定检查提交 `f33a8b347b23945194f1425227243fe6b8745ffc)。**正式论文主要方法、算法和作者代码训练路径已核；未运行。** 2026-12-05 新增。

## 1. 研究问题与完整训练方式

PamC 不是通过随机抽取少量负样本来近似 InfoNCE，而是用多个节点的聚合表示作为负样本代理，近似所有节点负样本组合。

完整 PamCGC 包含：
1. 使用预训练自编码器获得节点初始表示；该阶段包含属性重构。
2. 通过 K-means 初始化聚类中心，再用 Student-t 分布得到节点对聚类中心的软分配。
3. 使用软分配构造更可信的目标分布，并通过 KL 散度训练节点聚类分配。
4. 将同一聚类中的节点表示聚合成 meta-node（论文称真实聚类中心/负样本代理）。
5. 正向比较仍由图中的真实边提供；负向比较不再枚举所有其他节点，而是比较不同 meta-node 之间的相似度。
6. 联合优化图对比目标与聚类分配目标。

## 2. 多个负样本如何共同参与

论文的核心代理损失为：

\[
\ell_{proxy}
=
\log\sum_{a=1}^{C}\sum_{b=1}^{C}
\mathbf 1[a\ne b]
\exp(\operatorname{sim}(\hat\mu_a,\hat\mu_b)\tau)
\]

其中 \(\hat\mu_a\) 是由属于第 \(a\) 个软聚类的多个节点表示聚合得到的 meta-node。

原本需要比较的负样本是大量节点对；PamC 将它们近似为不同 meta-node 之间的比较。其主要效果是：
- 不需要逐个抽取负样本节点；
- 不需要枚举所有节点对；
- 同一 meta-node 汇集多个节点的表示，负向信号可以通过聚合结果影响其成员节点；
- 负样本比较由节点级转为聚类代理级，复杂度从节点数平方降低到聚类数平方。

论文将其称为 block-contrastive learning，并证明在给定条件下，代理损失与节点级对比损失存在上界关系。

## 3. 作者实验与证据边界

- 作者在 USPS、HHAR、Reuters、ACM、CiteSeer 和 DBLP 六个聚类基准上评价。
- 论文报告最高约 2–3 倍训练速度提升和超过 5 倍的 GPU 内存节省，并在若干图聚类任务上取得竞争性结果。
- 作者还报告将嵌入与一个线性变换结合，可用于 CiteSeer 节点分类。
- 该方法主要面向图聚类，而不是本项目的冻结节点表示分类任务。

## 4. 固定作者代码的实际训练路径

固定提交的 `train.py` 中，`train_scgc_trimPOS_CCSP` 路径：
- 从预训练 AE 加载模型，使用 AE 表示运行 K-means 初始化聚类中心；
- 每轮更新软分配 (Q)，构造 sharpened target (P)，用 KL(P||Q) 训练聚类分配；
- 用当前节点表示和硬化分配 `argmax(Q)` 聚合 meta-node；
- 正向项使用稀疏图边上的节点相似度；
- 负向项使用所有 meta-node 之间的相似度矩阵；
- 最终损失为 `beta * KL + alpha * NcontrastCCSP`。该路径没有在每轮损失中继续加入 AE 重构项，但依赖预训练 AE 初始化。
- 代码用硬分配 `argmax(Q)` 聚合 meta-node，与论文中软分配代理的描述不完全相同。
- 数据集的 `n_clusters` 在脚本中按数据集手动设置，ACM=3、CiteSeer=6、DBLP=4，分别对应数据集类别数；因此不能视为完全未知类别数的节点级预训练方案。
- 代码未运行，以上为静态路径核查。

## 5. 对本项目的贡献边界

PamC 已经明确提出：**用多个节点形成的聚类代理共同近似完整负样本集合**。因此，后续不能仅以“将多个负样本聚合成 meta-node”“使用负样本块代替节点级负样本”或“避免负样本随机采样偏差”作为新贡献。

但 PamC 的限制也很明确：
- 依赖聚类中心和聚类分配；
- 预训练初始化依赖 AE；
- 实验主要是图聚类；
- 公开代码的聚类数按数据集预设，与真实类别数一致；
- 它将负样本比较单位改为聚类代理，不是直接保留所有真实节点作为独立负样本的节点级 GCL。

**研究状态：** 重要的 block-contrastive 负样本代理先例；不满足项目当前的完整方法要求，不直接移植。
