# MS-CIA — Multi-Scale Self-Supervised Graph Contrastive Learning With Injective Node Augmentation

## 身份与证据
Haonan Zhang, Yuyang Ren, Luoyi Fu, Xinbing Wang, Guihai Chen, Chenghu Zhou. IEEE Transactions on Knowledge and Data Engineering 36(1):261–274, January 2024，DOI [10.1109/TKDE.2023.3278463](https://doi.org/10.1109/TKDE.2023.3278463)，[IEEE Xplore](https://ieeexplore.ieee.org/document/10130468)，[ResearchGate作者/摘要页](https://www.researchgate.net/publication/370969527_Multi-Scale_Self-Supervised_Graph_Contrastive_Learning_With_Injective_Node_Augmentation)，[作者主页题录](https://ryy980622.github.io/)。F-R17，2026-11-28。旧F-R9只留题录/摘要线索，本轮补核作者摘要、正式题录和研究脉络。**证据状态：部分已核（摘要/作者公开题录）；未取得全文、公式、作者代码或数值消融，不冒称完整机制。** 定向GitHub题名/作者搜索未找到可确认官方实现。

## 作者提出的学习组织
作者针对随机增强可能生成相似视图、节点上下文不完整的问题，提出可训练的injective node augmentation：使用每个节点及其邻居组成的子图来增强节点视图的可区分性。作者称该增强方案具有injective性质；具体映射、定理条件、注入对象及是否共享参数需全文核实。
论文摘要明确提出multi-scale contrastive training，整合三种粒度：
1. **Subgraph-level**：在增强节点视图与原始节点视图之间建立对比目标，意图增强节点表示的区分性。
2. **Graph-level**：利用原图的global information建立图层次目标，意图改善表示泛化。
3. **Node-level**：利用原图的local information建立节点层次目标，意图改善表示泛化。
这比简单地增加多个hop视图更接近多粒度任务组织。但摘要没有说明三个目标的正负样本对象、是否都使用InfoNCE、是否共享节点身份负池、图级对象是全图summary还是局部结构表示、三项如何加权/交替、梯度及最终节点读出。不能从“multi-scale contrastive”或论文简称推断具体公式。
一个第三方GCL方法索引将该文的主要任务归为node instance discrimination（InfoNCE），只能作为检索线索，不能证明三个粒度的目标都采用InfoNCE，也不能证明其他真实节点负样本在每个目标中都保留。

## 作者证据与项目适配
作者摘要称在四个真实世界数据集上做节点分类，报告优于现有SOTA及若干监督方法；可读摘要没有列出数据集名称、具体数值、训练seed、消融或分类协议。
- 预训练是否完全不使用真实标签/类别数：摘要称self-supervised，但具体类数、伪标签及模型选择路径未知。
- 传统真实节点负样本是否保留：未核实。不同粒度目标可能有不同候选对象，不能仅凭主要目标的第三方分类作判断。
- 最终是否冻结encoder做线性分类、分类器/验证测试隔离：未核实。
- 是否与同配属性图适配：四个数据集及同配性证据未取得，不能把节点分类任务直接当作同配图证据。

## 与相近方法的区别及待核
- 与MHGCL-HA（F主文档）不同：MHGCL-HA公开代码的默认路径把同一节点身份InfoNCE应用于多个hop表示对，多个head并不自动构成不同学习任务；MS-CIA摘要明确提出subgraph、graph、node三种粒度的对比目标，任务对象可能不同，但需要全文确认。
- 与MUSE（E主文档）不同：MUSE三项目标均围绕节点自身、邻域和融合表示的同ID跨视图比较；MS-CIA明确引入子图级、图级、节点级粒度。
- 与M3SGCL（E主文档）不同：M3SGCL当前仅有online/target encoder、多尺度子图视图及多条对比路径的摘要线索，真实负池和学习单位未核；不能仅因标题相近就合并。
MS-CIA是值得继续补全文的直接节点级GCL候选，但目前只能确认三粒度目标的作者设计意图，不能判断是否满足传统节点负、未知类数和冻结线性评价。下一次若取得完整原文，应先还原三个目标各自的anchor/positive/negative、共享encoder及联合梯度，再判断它是否为真正多任务，而不是把多尺度视图数量当作任务数量。未训练、未复现、未选题。


## R19 补充：多目标类型的二级分类线索（2026-11-28）

本轮补查了 Newiz430 的 *A Survey on Self-Supervised Graph Foundation Models: Knowledge-Based Perspective* 配套公开文献表。该表在两个分类位置都列出 MS-CIA：
- 在 node instance discrimination 分类下标为 InfoNCE；
- 在 node-graph discrimination 分类下标为 JS（Jensen–Shannon）。

这与论文摘要提出的 subgraph-level、graph-level、node-level 三种训练粒度相呼应，提示 MS-CIA 可能并非三项完全相同的 InfoNCE，而是混合了节点实例对比与节点—图/全局表示判别。**但这仍是二级综述的分类，不是 MS-CIA 原文公式或作者代码证据。** 目前不能将 InfoNCE/JS 分别映射到三个目标，也不能确认哪些目标使用真实节点负样本、是否全图摘要作为负对象、各损失如何共同更新编码器。

因此修订上一段中“第三方索引将主要任务归为 node instance discrimination（InfoNCE）”的表述：现有二级分类存在至少两种任务标签，应记录为“InfoNCE 节点实例判别 + JS 节点—图判别的双类型线索”，但证据仍不足以还原具体目标分工。必须取得原文公式或作者实现后才能确认。

来源：<https://github.com/Newiz430/Pretext>（该项目的 survey taxonomy 与 paper table；属于二级分类，不是作者证据）。
