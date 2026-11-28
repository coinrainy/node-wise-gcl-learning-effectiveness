# HeGCL — Advance Self-Supervised Learning in Heterogeneous Graph-Level Representation

Gen Shi, Yifan Zhu, Jian K. Liu, Xuesong Li. *IEEE Transactions on Neural Networks and Learning Systems*, 35(10):13914–13925 (2024). [DOI: 10.1109/TNNLS.2023.3273255](https://doi.org/10.1109/TNNLS.2023.3273255)；[作者代码](https://github.com/shigen97/HeGCL)。

**证据状态：正式题录/摘要和作者公开代码的 ACM 节点分类、Molecule 图分类模型及训练路径已静态核查；完整正式论文正文未取得，未运行。以下任务对象以作者代码实现为主，并明确区分论文术语和代码计算。**

## 1. 两种视图

HeGCL 面向异构图，建立两类表示：

- **Outline view**：使用异构关系图上的 RGCN 形成节点表示，再通过 SALayer。代码中的 SALayer 在目标节点类型内部构造全连接关系，并用 GAT 聚合非局部节点信息。因此它产生的是带全局交互信息的**节点表示**，不是一个池化后的整图 summary vector。
- **Meta-path view**：对多个 meta-path 图分别使用 GCN，形成对应节点的语义表示。

两条路径共享初始节点类型特征变换；meta-path 路径还具有各自的图编码参数。

## 2. 实际对比对象

对目标节点 v：
- Anchor：outline view 的节点表示 h_anchor^v；
- Positive：meta-path view 中同一节点的表示 h_pos,m^v；
- Negative：将该 meta-path 的节点表示按节点索引随机置换后，取其他节点的表示 h_neg,m^v。

判别器为双线性评分，并使用 BCE 目标区分同节点跨视图匹配与错配节点表示。

代码会将多个 meta-path 产生的正负分数拼接，再使用同一个 BCE 目标优化；不是每条 meta-path 都独立拥有一套完全独立的损失和判别器。

因此，HeGCL 的主要预训练关系是**outline 节点表示—meta-path 节点表示的跨视图节点匹配**。这里的负样本是其他真实节点的 meta-path 表示，不是特征打乱产生的腐化节点。

## 3. 节点任务与图任务的区别

### ACM 节点分类设置

- 每个目标节点对应一个 anchor；
- 多个 meta-path 节点表示提供正样本；
- 随机置换的其他节点表示提供负样本；
- 推理时，代码只返回 outline view 的 h_anchor 作为节点表示，meta-path 分支不直接参与最终 embedding 拼接或求和。

因此，meta-path 分支在训练中提供跨视图监督，但最终节点读出采用 outline 分支。

### Molecule 图分类设置

训练仍然对图内节点执行上述跨视图匹配。对于每个分子图，负样本置换在各自图内部进行。完成节点级预训练后，代码对 outline 节点表示按节点类型求和，得到图级 embedding，再用于下游图分类。

因此，**图级的是下游读出与评价，不是一个独立的 graph-to-graph 预训练对比任务**。不能仅凭 HeGCL 的 graph-level title 或图分类实验，将它归类为图级正负样本对比。

## 4. 任务适配边界

- 预训练使用异构图结构、节点特征和 meta-path，不需要真实类别标签参与对比损失。
- 负样本来自其他真实节点的 meta-path 表示，保留了真实节点身份错配机制。
- 它是异构图方法，不是面向普通同配属性图的直接合规基线。
- 代码中的“global/outline”指全局结构交互视图，不等于 DGI 中的单个图级 summary。
- 对图分类任务，图级 readout 是预训练节点表示之后的 sum pooling；没有证据支持其另有独立 graph-level contrastive loss。

**研究价值判断：** HeGCL 有助于区分“全局结构视图参与的节点级跨视图任务”和“节点—图摘要互信息任务”。它还提供了一个重要实现案例：某个分支可以在训练中作为节点表示的语义参照，但不直接进入最终读出。其异构图和下游任务边界决定了它只能作为邻近参考。
