# M3SGCL — Multi-Scale Sub-graph View Generation and Siamese Contrastive Learning for Graph Representations

Rende Hong, Kaibiao Lin, Binsheng Hong, Zhaori Guo, Fan Yang. *Applied Soft Computing* 182 (2025), Article 113608. [DOI](https://doi.org/10.1016/j.asoc.2025.113608) · [ScienceDirect文章页](https://www.sciencedirect.com/science/article/abs/pii/S1568494625009196) · [ResearchGate元数据页](https://www.researchgate.net/publication/393955020_Multi-Scale_Sub-graph_View_Generation_and_Siamese_Contrastive_Learning_for_Graph_Representations)。

**证据状态：正式题录、摘要、Highlights、引言及方法/实验/讨论的部分章节片段已核；全文、公式、完整表格、附录和可确认作者代码未取得。** 当前可还原框架组成和作者动机，不能还原各路径的精确样本与损失。

## 1. 已确认的整体框架

作者将方法组织为三个模块：

1. **Multi-scale sub-graph view generation**：从原图形成多个结构视图和sampled subgraph sets，提出high-order subgraph与global subgraph视图，目标是同时利用不同范围的结构信息并尽量保留原图结构。
2. **Siamese network**：online encoder与target encoder处理不同subgraph views，形成多尺度表示。
3. **Multi-scale contrastive module**：建立多个contrastive paths，并以subgraph-level embeddings构造multi-scale loss。作者称该组织可形成更丰富的positive/negative sample pairs，并降低对传统negative sample pairs的依赖。

作者报告在五个真实数据集上做node classification，与10个基线比较；讨论特别提到Wisconsin，并报告相对第二名提升19.76%。这属于作者论文中的结果陈述，不代表19.76个百分点，也不能外推为同配属性图上的稳定收益。摘要/片段没有给出足够信息确认五个数据集、训练协议和冻结线性读出。

## 2. 关键机制边界

目前不能确认：
- high-order subgraph和global subgraph具体怎样构造；subgraph set是每个节点的ego成员集合、固定hop子图、随机子图，还是多种对象混合。
- 节点、子图及不同尺度之间分别如何确定anchor、positive和negative；各路径是否使用同一负样本池。
- 是否保留传统其他真实节点作为负样本，还是主要使用online/target间的自举对齐及子图级竞争。
- target network是否EMA更新、stop-gradient覆盖范围、预测头及各路径梯度如何组织。
- 标签或真实类别数是否影响子图构造、采样或损失；最终是否冻结原图节点表示后进行线性分类。
- 论文的逐路径消融是否能区分视图生成、target网络和多尺度损失的独立贡献。

所以当前应称为“多尺度子图视图＋Siamese＋子图级多路径对比”，不能进一步推断为community detection、固定成员集合对比或negative-free方法。

## 3. 对MERIT与MPGCL的引用交叉核查

M3SGCL引言把Jin et al. (2021)的Siamese工作写作“MEIRT”，很可能指[MERIT](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MERIT.md)；但完整参考文献表未取得，暂记为高置信度对应，而非已核实排印错误。

**MERIT（IJCAI 2021）**的完整原文已在F分支研究。它使用online/target Siamese结构，但并非完全去除负样本：跨网络InfoNCE和跨视图对比仍包含其他真实节点作为负样本。Siamese自举路径与真实节点负样本竞争可以并存。M3SGCL对MERIT的描述强调了减少对负样本的依赖，但不能把这句话读成MERIT不使用负样本。M3SGCL对target网络“信息过时/被忽略”的批评属于作者动机，MERIT原文实际直接使用target表示作为对比目标，是否存在作者所说的问题须结合完整公式和消融判断。

M3SGCL还提到**MPGCL: Multi-perspective Graph Contrastive Learning**（DASFAA 2023）。[Springer正式章节页](https://link.springer.com/chapter/10.1007/978-3-031-30675-4_25)确认其通过相似性全局信息构建higher-order network，结合adaptive与random augmentation形成两个视图，并用全局信息识别positive samples。作者公开代码位于[GitHub](https://github.com/asfdd3/-miao/tree/src/MPGCL)。对可见文件的静态核查发现：
- 训练脚本的图构造路径结合PPR/GDC扩散关系与feature-KNN关系，将二者交集补入原图；
- 可见模型文件通过online/target表示相似度取Top-k节点，增加额外正样本对齐；
- 可见损失路径包含跨节点对比项及Top-k正样本余弦对齐，不能据此称为完全negative-free；
- 但训练脚本导入的bgrl.bgrl源文件不在当前跟踪目录中，公开仓库不完整，无法确认脚本实际使用的模型类与可见MPGCL.py完全一致。

MPGCL因此是“全局相似性引导正样本选择”的重要引用背景，不是社区/子图成员学习方法，也不能把其代码片段当作M3SGCL的实现证据。

## 4. 当前定位

M3SGCL是多尺度子图视图与节点表示学习之间的直接候选。它的价值不只是多增加一个视图，而在于不同尺度的子图表示是否共同承担了节点判别任务，以及节点、子图和target表示之间如何分配正负关系。

目前最重要的未知仍是实际负样本对象和多路径损失。获得全文或作者实现前，不判断它是否满足传统节点负样本、无真实类别数和冻结线性评价约束；也不把Wisconsin结果直接外推到本项目的同配属性图。