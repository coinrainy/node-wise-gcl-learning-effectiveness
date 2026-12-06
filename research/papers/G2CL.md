# G2CL：Gradient-guided Graph Contrastive Learning for Eliminating the Message Contrastive Conflict

## 基本信息

- 作者：Shuai Zhang, Shan Yang, Wenyu Zhang, Jiahao Nie, Shan Ji
- 发表：Neural Networks, 198 (2026), 108605
- DOI：[10.1016/j.neunet.2026.108605](https://doi.org/10.1016/j.neunet.2026.108605)
- 出版社页面：[ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0893608026005257)
- 证据状态：已核对出版社摘要、引言及可见的方法介绍片段；未能访问完整正文，具体公式、算法细节、实现和完整实验设置尚未核实。

## 研究动机

G2CL 延续了 GCL 中消息传递与对比目标之间的冲突研究。论文将 Message Contrastive Conflict（MCC）和 Long-tail Conflict Effect（LCE）作为需要处理的两个问题，并关注训练过程中哪些负样本会触发冲突。

## 摘要与可见正文确认的方法内容

论文摘要和可见介绍提到三个组成部分：

1. **Gradient-guided Dynamic Capturer**：根据正、负样本梯度变化设计动态捕获机制，并使用滑动窗口追踪训练过程中触发 MCC 的负样本。
2. **False Negative Strategy**：结合语义信息与拓扑信息处理假负样本。
3. **Pheromone-based Message Passing**：通过信息素机制处理长尾冲突效应。

作者报告在 11 个图数据集上进行了节点分类、节点聚类和重叠社区检测实验，并称方法优于所比较的基线。

## 对当前研究的意义

- 梯度变化驱动的动态负样本捕获、结合语义与拓扑信息处理假负样本，已经出现在 2026 年的 GCL 研究中。
- 后续不能仅把“动态追踪梯度冲突”或“语义与拓扑共同识别假负样本”作为未经核查的新方向。
- 由于完整正文尚不可访问，目前不能确认其负样本集合、损失分母、群体成员参与方式、是否使用类别数，以及冻结节点表示评估协议。不能据摘要推断这些细节。
- 后续若发展相关方法，应先取得完整正文或可靠的作者实现，再判断与 G2CL 的实际差异。

## 证据边界

本记录严格区分出版社摘要/可见介绍与尚未核实的完整方法。当前不对其公式、训练流程细节、代码实现或各数据集具体结果作进一步推断。
