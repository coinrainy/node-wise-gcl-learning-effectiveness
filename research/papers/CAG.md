# CAG — Community-Driven Contrastive Learning: Enhancing Global Representation in Graph Neural Networks

Wenhao Zhou, Zhenhua Huang, Shaojie Wang, Junfeng Fang, Zhaohong Jia, Linyuan Lv, Xiaohui Xie. *IEEE Transactions on Artificial Intelligence* 7(6), 3324–3334 (2026). Online publication: 2025-11-28. [DOI](https://doi.org/10.1109/TAI.2025.3638338) · [IEEE正式页面](https://ieeexplore.ieee.org/document/11271175/) · [摘要与引言索引](https://lacuna.tiptreesystems.com/work/community-driven-contrastive-learning-enhancing-global-representation-in-graph/wrk_3ac82c17ed9bb991e28d32533ac5d731)。

**证据状态：IEEE正式摘要与引言级信息已核；未取得可读全文、公式、补充材料或可确认作者代码。** 这是CAP的重要同团队关联论文，但当前不能把它当作CAP的完整复现或独立验证。

## 1. 作者研究问题与已确认框架

作者关注普通GNN消息传递主要捕获局部信息，扩大感受野会增加模型复杂度，难以有效获取长距离关系。CAG（Community-Aware Graph Neural Network）利用社区结构增强全局特征提取。

正式摘要确认：
- 社区信息用于揭示图的内在结构，并辅助全局特征提取；
- 为应对社区规模差异和成员噪声，提出MCTS引导的Community Subgraph Explorer；
- Explorer识别稠密子图，作为代表性结构，以减轻噪声；
- CAG结合contrastive learning增强global feature extraction；
- 作者在节点分类任务报告CAG-GCN在CiteSeer相对backbone GCN提高4.09%，并称额外计算开销可接受。

当前不能由摘要/引言确定CAG的完整端到端结构，尤其不能补猜：
- 社区由哪种算法产生、是否重叠、是否动态更新；
- MCTS搜索树状态、动作、奖励和终止条件；
- 代表性子图是用于节点正样本筛选、全局消息传递、结构视图生成，还是多种用途；
- contrastive loss的anchor、positive、negative及分母；
- 训练是否同时使用节点标签分类损失、是否先自监督预训练；
- 最终节点表示来自哪一层，是否冻结线性评价；
- 4.09%作者结果的完整数据集协议、种子和消融。

## 2. 与CAP的关系：相同研究团队，不等于相同方法

[CAP主文档](CAP.md)已核实：作者预印本使用Louvain/LPA形成社区，通过基础贪心或MCTS采样代表性子图，再用同社区代表子图成员作为节点正样本、其他社区真实节点作为负样本，优化节点级InfoNCE。

两篇论文有四位共同作者（Zhenhua Huang、Wenhao Zhou、Zhaohong Jia、Linyuan Lü/Lv），都将MCTS与代表性社区子图结合，但作者公开摘要强调的作用位置不同：
- CAP：社区代表子图用于筛选节点级正样本，其他社区真实节点作为负样本；
- CAG：摘要强调代表性稠密子图帮助增强全局特征提取，contrastive learning用于community-aware global modeling。

时间上，CAP作者预印本为2025-06，CAG在线发表为2025-11-28，CAP正式刊期为2026-04。两者有同团队方法脉络，但不能仅凭作者重合或MCTS名称推断算法、奖励函数、正负样本和损失完全相同；也不能把两篇作者结果算成两次独立验证。

## 3. 项目适配判断

CAG是值得继续取得全文的直接近邻：它可能把社区核心结构用于节点全局表示形成，而不只是筛选对比样本。若这一点成立，它将与CAP形成“代表成员筛选”与“全局表示增强”的不同作用位置。

但目前缺少证据确认其无真实标签预训练、传统节点实例对比中的其他真实节点负样本、类别数独立性和冻结线性读出。当前只作为部分核查资产，不称其满足本项目约束，不据4.09%单一结果推断冻结分类增益。

后续只在取得新全文、作者代码或补充材料入口时补核，不重复访问当前已受限的IEEE页面。
