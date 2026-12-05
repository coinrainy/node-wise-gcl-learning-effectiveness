# Neg-MMIOT-CL — Multi-Marginal Inverse Optimal Transport for Contrastive Learning Via Explicit Anchor-Positive-Negative Coupling

Ngoc-Hai Nguyen, Thuan Nguyen, Prakash Ishwar, Shuchin Aeron. arXiv:2609.33741, 2026-09-27. [arXiv 原文](https://arxiv.org/abs/2609.33741) · [PDF](https://arxiv.org/pdf/2609.33741)。状态：完整 arXiv HTML 的方法、算法、UCL 设置及主要实验已核；未找到原文页面提供的官方代码链接；没有图节点级实验。2026-12-05 整理。

## 1. 研究动机与定位

论文从 IOT-CL（Inverse Optimal Transport for Contrastive Learning）出发。IOT-CL 通过全局最优传输耦合对齐正样本，但没有显式引入负样本排斥。作者认为，仅匹配正样本可能无法形成足够的区分性表示，因此将 anchor-positive-negative 三元组纳入全局耦合。

本文不是 GCL 论文，也不是负样本采样方法。其核心是改变多个样本角色共同参与对比学习的组织方式：优化对象不再是每个 anchor 独立归一化的负样本项，而是跨样本的联合传输耦合。

## 2. 完整学习过程：Neg-MMIOT-CL

1. 编码器将输入样本映射到单位球面上的归一化表示 (z_i=f_\theta(x_i))。
2. 构造 admissible triplets ((i,j,k))：anchor (i)、positive (j)、negative (k) 互不相同；在无监督对比学习（UCL）中，(r(i)=r(j))，且 (r(i)\ne r(k))，其中 (r(\cdot)) 表示增强视图所来自的原始实例。
3. 对每个三元组定义代价：
   [
   C^\theta_{ijk}=\psi\left(\frac{\langle z_i,z_j\rangle-\langle z_i,z_k\rangle}{\tau}\right)
   \]
   对不满足互异条件的三元组，代价设为 (+\infty)。\(\psi\) 为严格递减的代价函数。
4. 将目标耦合 \(\widetilde P\) 定义为在所有 admissible triplets 上均匀分配质量；通过带熵正则的三边缘最优传输求得学习耦合 \(P^{C^\theta}\)，其三个边缘分别对应 anchor、positive、negative 角色，均为均匀边缘。
5. 最小化 \(\mathrm{KL}(\widetilde P\|P^{C^\theta})\)，以共享编码器参数为优化对象。

在 UCL 设置中，训练使用两种增强视图，同一原始实例的两个视图构成正关系，其他实例构成负关系；训练目标不使用真实类别标签或类别数。论文的理论分析另采用类别平衡潜在类别模型及类别数等假设，不能将理论假设误认为 UCL 训练输入。

## 3. 高效变体：Neg-IOT-CL-PushPull

作者指出，完整三边缘传输需要在三维代价张量上求解 Sinkhorn，复杂度为 \(O(N^3\varepsilon^{-2})\)，大规模计算代价较高。

PushPull 将正向匹配和负向排斥拆为两个二维耦合：

- 正样本耦合：对正样本对进行熵正则最优传输，最小化传输代价。
- 负样本耦合：对负样本对进行 anti-transport，最大化传输代价。
- 目标分别是所有正样本对和所有负样本对上的全局均匀耦合；最终最小化两个目标耦合与学习耦合之间的 KL 散度之和。

负向耦合的梯度与 \(P_-^C-\widetilde P_-\) 成正比。因此，不同负样本对获得的更新并不相同；学习耦合根据当前相似度分配质量，而均匀目标提供整体覆盖约束。它不是给所有负样本施加相同排斥力。

PushPull 的效率来自将正向匹配与负向排斥分开；相应地，它不再保留完整三元组耦合中 anchor-positive-negative 三者的显式联合关系。这一取舍对节点级 GCL 设计很重要。

## 4. 作者实验与证据边界

- UCL 实验使用两视图增强，在 MNIST、SVHN、CIFAR-10/100 和 TinyImageNet 上评估线性探针及 k-NN；也有监督对比和 CLIP 实验。
- 论文主结果采用 \(\psi(t)=-t\)，并报告负 log-sigmoid 代价的补充实验。
- UCL 结果在多个视觉数据设置中有改善，但并非所有数据集和骨干都一致领先；不能将作者的视觉实验视为图节点实验依据。
- 论文没有报告 Cora、CiteSeer、Amazon Photo 等图节点数据上的实验，也没有提供图结构编码器适配结果。
- 原文理论部分的类别平衡、潜在类别及维度假设属于理论分析条件；UCL 训练本身使用视图来源关系，不需要真实标签或类别数。

## 5. 对节点级 GCL 研究的价值

**可借鉴的核心不是“负样本之间相似所以冗余”，而是跨 anchor 的负样本参与可以由一个全局耦合共同决定。** 这与逐 anchor 的独立负样本归一化、权重估计或候选筛选有实质区别。

与论文库中已核方法的关系：

- ProGCL、NML-GCL、PNS、NegAmplify 等主要改变每个 anchor 内部的候选质量、权重或集合组成。
- C2F、RELGCL、SGCL 等改变节点关系分布、集合比较或正负目标，但不等同于跨 anchor 的三元组全局耦合。
- RGRL 使用全局/局部参考节点分布，但不保留传统同节点身份正负对比目标。
- FOSSIL 使用最优传输比较子图，不是节点级真实负样本的全局耦合。

因此，值得继续研究的是：能否把全局联合耦合自然地改造成适用于单图节点级 GCL 的训练过程，并在可计算性、真实负样本参与及冻结节点表示方面保留其核心价值。完整三元组方案的计算成本、PushPull 的解耦损失，以及图节点之间本身存在的依赖关系，都是必须解决的问题。

**研究状态：** 外部方法启发，尚未形成正式 GCL 方法候选；不将其直接移植或视为已经验证有效的方案。
