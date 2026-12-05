# SPAN — Spectral Augmentation for Self-Supervised Learning on Graphs

## 文献与实现

- Lu Lin, Jinghui Chen, Hongning Wang, *Spectral Augmentation for Self-Supervised Learning on Graphs*, ICLR 2023.
- 原文：[OpenReview PDF](https://openreview.net/pdf?id=DjzBCrMBJ_p)。
- 作者实现：[Louise-LuLin/GCL-SPAN](https://github.com/Louise-LuLin/GCL-SPAN)，已静态核对 node task、augmentor、contrastive mode 与 evaluator。
- 证据状态：完整原文及作者代码的节点任务路径已核。

## 完整学习框架与任务组织

SPAN 的主要贡献是通过图谱变化来设计拓扑增强概率：一条分支最大化谱变化，另一条分支最小化谱变化，先离线计算边扰动概率，再从两种分布采样视图。

其 GCL 实例采用两个 GNN encoder 得到两组节点表示 \(H^{(1)},H^{(2)}\)，再分别 mean-pool 成全图表示 \(s^{(1)},s^{(2)}\)。对比目标是跨视图 local-global：

\[
I(H_i^{(1)};s^{(2)})+I(H_i^{(2)};s^{(1)}).
\]

这是同一类 local-global 任务的两个对称方向，不是 node-node 与 node-graph 两种独立目标。

## 负样本与代码核查

- 论文将目标写为 InfoNCE 下界形式，并以 batch 中的负样本估计互信息。
- 作者 node 代码中，负分支具体通过随机打乱节点特征生成，随后经过对应视图 encoder；对比模块使用 G2L 模式和 JSD loss。
- 因此，代码路径的负对象是 corruption 生成的节点 patch，而不是传统其他真实节点干净表示。论文公式与代码默认 MI estimator 的具体实现也应分开记录：不能只依据论文公式就把代码默认路径写成 InfoNCE。

## 最终读出与评价

- 预训练不使用真实标签。
- 作者代码将两视图节点表示拼接后，训练 Logistic Regression。
- 代码划分为 10% train、10% validation、80% test；权重衰减由 validation 选择，test 指标在选定设置后报告。
- 论文的核心贡献是谱增强，不是提出新的 node-global 任务。

## 对节点级学习任务组织的启示

SPAN 表明，改变视图构造可以显著改变节点表示所观察的结构，但其对比任务仍然是 DGI/MVGRL 谱系中的跨视图 local-global MI。视图变多或谱信息进入编码器，不等于新增一种学习任务。

由于其负样本仍来自 corruption，且主要贡献是拓扑增强，它只作为任务组织和实现差异的参考，不作为当前项目的直接合规方法或默认发展路线。