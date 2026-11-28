# MVMI-FT — Maximizing Mutual Information Across Feature and Topology Views for Learning Graph Representations

## 文献与实现

- Xiaolong Fan, Maoguo Gong, Yue Wu, Hao Li, *Maximizing Mutual Information Across Feature and Topology Views for Learning Graph Representations*, arXiv 2021, arXiv:2105.06715.
- 原文：[arXiv HTML](https://arxiv.org/abs/2105.06715)。
- 作者实现：[xiaolongo/MaxMIAcrossFT](https://github.com/xiaolongo/MaxMIAcrossFT)，已静态核对模型、损失与训练评价代码。
- 证据状态：完整预印本及公开代码核心路径已核；未确认后续正式发表版本。

## 完整学习框架

MVMI-FT 先构造两个输入来源：

- feature view：根据节点属性余弦相似度构造 KNN 图；
- topology view：原始图结构。

两种视图分别经过独立 GCN encoder，得到节点表示 \(Z_f,Z_t\)，并各自 mean-pool 得到全局摘要 \(s_f,s_t\)。第一组目标是跨视图 local-global MI：

\[
L_{mmi}=\frac1n\sum_i
\left[I(z_f^{(i)};s_t)+I(z_t^{(i)};s_f)\right].
\]

随后作者构造 common representation：

1. 使用参数共享的 GCN 分别编码 feature graph 和 topology graph；
2. 将两组结果拼接后通过 MLP 得到 \(Z_c\)；
3. 计算 common node representation 与 common global summary 的 MI；
4. 从 common representation 重构 feature/topology 两个邻接矩阵；
5. 用负余弦相似度约束同一输入来源的 view representation 与 common representation 保持差异。

总目标由 multi-view MI、common MI、邻接重构和 disagreement regularization 四部分组成。推理时最终节点表示是 \(Z_f,Z_t,Z_c\) 的逐节点平均，而不是只使用 common branch。

## 负样本对象必须区分

- MI 判别项：使用 corruption function 产生的 shuffled feature representations，作为 joint 与 product-of-marginals 的区分样本；不是传统真实节点实例负样本。
- 邻接重构项：邻居节点对作为正样本，随机非邻居节点对作为负样本。这些非边负样本服务于 edge reconstruction，不等同于标准节点级 InfoNCE 负样本。

因此，不能因为重构项使用真实非边节点对，就将 MVMI-FT 归类为保留传统节点级负样本的 GCL。

## 评价与代码边界

- 论文声称无监督表示学习后进行线性评价；下游分类使用每类 20 个标注节点。
- 公开代码的预训练损失没有使用真实标签，但训练脚本在每个 epoch 都用 test accuracy 选择最佳 checkpoint，且未使用独立 validation 进行该选择；代码还只运行单次循环，而论文报告 50 次实验。
- 因此公开代码评价路径存在 test-selection 问题，不能把该实现的结果当作严格测试隔离的冻结线性评价证据。
- 代码推理阶段取 feature、topology、common 三种节点表示的平均，与论文公式一致。

## 对 W005-F 的意义

MVMI-FT 是一个多任务组织实例：两种来源的跨视图 local-global MI、common representation 的 local-global MI、邻接重构和表示差异约束共同训练，最后再把三种节点表示融合。

它说明多个任务可以分别约束不同来源的节点表示，并共同塑造最终节点表示。但重构项是重要组成，MI 负样本来自 corruption，且公开代码存在 test-selection 问题，因此它是有价值的邻近参考，不是当前项目的直接合规方法。