# GCL-LRR / GCL-LR-Attention — Graph Contrastive Learning with Low-Rank Regularization and Low-Rank Attention for Noisy Node Classification

- 正式题录：Yancheng Wang, Ping Li, Yingzhen Yang. UAI 2026, PMLR 337, 7200–7228. [正式页面](https://proceedings.mlr.press/v337/wang26h.html)。
- 机制与表格依据：[arXiv:2402.09600v2，2025-06-28](https://arxiv.org/html/2402.09600v2)（旧稿作者与正式题录有差异）。本轮正式全文下载未成功；不能把下列 v2 公式和实验数值直接当成 UAI 正式版本结果。
- [作者公开仓库固定版本 3d92b5c5](https://github.com/Statistical-Deep-Learning/GCL-LR-Attention/tree/3d92b5c5be5b2fb5a6ace2e1f0a25fb20286b67f)，检查 README、train.py、proto.py、execute.py、GNN.py、evaluation.py、process.py。
- 来源纠正：整合历史文献 C1-042 已收录，并在 W001_COMPOSITIONAL_NODE_LEARNING_ITERATION_2026-11-27.md 有相关核查；F-R9 的“旧库精确题名未确认”本轮已解决。是补深并形成 F 主文档，而非首次发现。

## 2026-12-01正式版本补核

PMLR正式页面已确认本文发表于UAI 2026，收录于PMLR 337，页码7200–7228，正式作者为Yancheng Wang、Ping Li、Yingzhen Yang。正式摘要确认第一阶段为prototypical contrastive learning与low-rank regularization，第二阶段使用linear transductive classifier预测未标注节点；改进版GCL-LR-Attention增加LR-Attention层。由于本轮未取得正式全文可读内容，以下详细公式、旧稿数值和旧稿代码差异仍明确标为arXiv v2证据，不自动升级为正式版最终机制。正式摘要还将任务定位为noisy node classification，并以图及标签的low-frequency property作为理论动机；第一阶段是否完全不使用标签、原型数如何设定及冻结线性协议，仍需正式全文核实。

## 原文完整学习组织（v2 §4.1–4.2）

面向噪声标签/节点属性的分类问题。原图及两个增强图经共享两层 GCN，得到原图节点表示 H 与 H_1、H_2，未确认另设独立投影头。作者组合节点对比、原型对比与低秩正则。

1. 节点任务：不同观察的同一节点匹配，其他真实节点承担区分作用。需注意 v2 印刷的相似度比值未写常见 exp，求和索引还可能重复正项；直接用带符号的余弦比值可能使 log 无定义。不能按常规 InfoNCE 擅自修复后称为原作者目标。
2. 原型任务：每轮在当前原图表示 H 上用 K-means 得到分组，均值原型 c_k；以所属原型为正，其他原型为负，计算温度控制的指数相似度对比。与节点任务共同训练共享 GCN。原型数的无标签选择依据尚未充分核实，不能确认符合本项目不用真实类别数的要求。
3. 全体表示约束：TNN 是 Gram 矩阵从 r_0 之后的特征值之和；等价于 H 的尾部奇异值平方和（非零谱下）。该项联合节点及原型目标，限制整体表示的谱能量分布，而非额外节点对的拉近/推远。原文 Gram 矩阵维度描述有 H^T H 与 H H^T 不一致处；两者非零谱相同，但实现与矩阵大小需按实确认。TNN 为零只要求秩至多 r_0；未必达到指定秩，也不是保留类别语义的充分条件。权重、秩比例采用作者超参/验证机制。
4. 两种读出：GCL-LRR 使用原图 H；LR-Attention 在训练完成后，以 K = HH^T、F = KH/λ_max 构造分类表示，再拟合分类器。这个谱变换不等同训练期间对边或邻居的可学习注意力；由代数 F = H(H^T H)/λ_max，奇异值从 σ 变为 σ³/σ_max²（非零情形）。没有新增特征子空间，但会改变既有方向的尺度。最终读出与编码器贡献必须区分。

## 公开代码证据边界

固定仓库的 train.py 主路径是有标签 GCN/交叉熵训练，读取标签并构造噪声标签，未呈现论文完整三目标无监督预训练流程。proto.py 还依赖未获得的 models/S3CL_Model 等实现，包含 K-means/DPMM 与仅原型训练、分类测试最大值选择等路径；execute.py 为另一原型训练框架，包含固定簇数/分类器与测试选择的相关实现。所检查入口没有核实完整节点对比、原型对比和 TNN 联合，以及实际 LR-Attention 评价流程。不能把这些片段当作正式论文已复现，也不能从不一致代码反向推断作者正式实验一定如何实现。原文任务是噪声条件下节点分类；适配到我们的纯无监督训练、传统真实节点负、冻结线性且独立测试协议，还需要核实正式全文和一致实现。

## 作者旧稿实验

以下为 v2 Table 3，百分数，非正式版核对值。

| 数据集/标签噪声设置 | GCL-LRR | LR-Attention |
|---|---:|---:|
| Cora clean |85.8|86.1|
| Cora 40% asymmetric |58.9|60.2|
| CiteSeer clean |75.7|76.2|
| CiteSeer 40% asymmetric |52.0|53.3|

作者 Table 6 给出秩比例对结果的影响，Cora clean 的 full rank 与较优秩比例差距约 0.4pp；不能认为低秩项单独带来全部提升。噪声标签评价与常规清洁数据冻结线性分类不是同一协议。注意力改读出也不是节点表示预训练提升的充分证据。

## F 关联认识

与 gCooL、HomoGCL 等节点—原型方式联系在于：实例任务和群体任务共享表示，但本方法另给整体表示施加约束，并区分训练约束与分类前变换。这里只补充成熟学习任务组织的覆盖，不延续历史方向性几何正则研究，不把低秩作为预设技术路线。仍需核实类数、损失实现与评价隔离，未运行实验。
