# AdaGCL+ — An Adaptive Subgraph Contrastive Learning Toward Tackling Topological Bias

Yili Wang, Yaohua Liu, Ninghao Liu, Rui Miao, Ying Wang, Xin Wang. *IEEE Transactions on Pattern Analysis and Machine Intelligence* 47(9):8073–8087 (2025). [DOI: 10.1109/TPAMI.2025.3574354](https://doi.org/10.1109/TPAMI.2025.3574354)；[正式摘要](https://pubmed.ncbi.nlm.nih.gov/40471729/)；[作者代码](https://github.com/YL-wang/AdaGCL_Plus)。

**证据状态：正式摘要/题录与作者公开的 SAINT/GraphSAGE、Cluster-GCN 训练代码已静态核查；未取得可读的完整论文正文，未运行。** 该方法是重要的子图对比与动态增强邻近工作，但作者代码是监督节点分类，不是无监督节点级GCL预训练。

## 1. 论文提出的问题与方法主张

作者针对大图 mini-batch 子图采样引入的 topological bias：局部 batch 可能遗漏节点特征或边结构，导致训练时的局部图与完整图不一致。论文摘要称：
- 根据采样 batch 构造增强图；
- 使用 subgraph-granularity contrastive loss，令不完整增强图中的节点表示保持一定一致性；
- 引入 node-centric information bottleneck（Node-IB）控制原图与增强图的相似性/多样性；
- AdaGCL+进一步根据 downstream loss 动态调整图扰动参数（如 edge dropping rate）。

因此，论文中的动态变量主要是**图增强参数**，不是为不同节点分配不同的学习任务，也不是在多个不同对比目标之间切换。

## 2. 作者公开代码的实际训练目标

作者代码提供 SAINT/GraphSAGE 和 Cluster-GCN 两种训练路径。以 saint_graph.py 为例：
- 原图和增强图分别经过同一个 GraphSAGE 模型；
- 从节点表示和采样邻域聚合得到节点/局部表示；
- 使用标签构造 pos_mask = (label_i == label_j) 和 neg_mask = 1-pos_mask；
- 两个方向的 JSD-style subgraph contrastive loss 通过这两个 mask 计算；
- 同时使用训练节点真实标签计算分类交叉熵。

实际总损失为：

\[
L=L_{\mathrm{classification}}+\mu L_{\mathrm{contrast}}.
\]

因此，正负样本掩码依赖真实类别标签；分类交叉熵也直接监督 encoder。Cluster-GCN 路径同样使用真实标签分类损失，并加入 JSD-style 对比项。不能将这些代码视为无标签预训练或仅下游线性读出。

## 3. 动态增强参数不是任务调度

代码在每个 batch 计算总损失后，根据当前 batch 与前一 batch 的损失变化调整 edge-drop rate：
- 当前损失下降时，提高 rate；
- 当前损失上升时，降低 rate；
- 调整幅度由 limt 控制，并通过 sigmoid 缩放。

这是一种基于训练反馈的增强强度更新，不是不同任务之间的切换，也不是节点级任务分配。README 将 par 描述为 Node-IB loss ratio，但公开训练文件中 par 直接乘以 JSD-style contrastive loss；当前代码没有提供一个可独立识别的 Node-IB 模块来完整验证其与论文公式的对应关系。完整论文不可读时，不进一步推断。

## 4. 对 W005-F 的定位

AdaGCL+可以作为以下问题的邻近参考：
- 子图粒度对比如何与节点分类目标共同训练；
- 训练状态如何反馈到图增强强度；
- 增强策略是否应随下游目标变化。

但它不满足项目的无监督预训练约束：作者代码直接使用真实标签构造正负样本掩码并优化分类交叉熵。因此它不能计为严格无监督节点级GCL，也不能作为保留传统真实节点负样本的合规方法。它在 C6 中属于**增强参数动态调整**，不是任务动态组织。
