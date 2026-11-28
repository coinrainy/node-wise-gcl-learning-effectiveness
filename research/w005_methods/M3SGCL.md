# M3SGCL — Multi-Scale Sub-graph View Generation and Siamese Contrastive Learning for Graph Representations

Rende Hong, Kaibiao Lin, Binsheng Hong, Zhaori Guo, Fan Yang. Applied Soft Computing 182 (October 2025), Article 113608. [DOI](https://doi.org/10.1016/j.asoc.2025.113608)、[出版社文章页](https://www.sciencedirect.com/science/article/abs/pii/S1568494625009196)、[ResearchGate元数据页](https://www.researchgate.net/publication/393955020_Multi-Scale_Sub-graph_View_Generation_and_Siamese_Contrastive_Learning_for_Graph_Representations)。E14-M3。**部分核查：正式题录、作者、摘要、Highlights、引言及方法/实验/讨论章节片段可读；全文403，公式、表格、附录及可确认作者代码未取得。** 不将摘要/章节摘要冒充完整机制。

## 已确认的框架
作者描述三个模块：
1. View generation：从原图生成两种增强视图，结合多个结构视图与采样subgraph sets，提出high-order subgraph与global subgraph，目标是尽量保留原图结构、提供全局信息。
2. Siamese Network：online encoder和target encoder处理多个subgraph views，形成multi-scale representations，提供更丰富的正负样本对选择。
3. Multi-scale contrastive module：多个contrastive paths，基于subgraph-level embeddings构建multi-scale loss。
作者在五个真实数据集做node classification，对10个基线比较；文章报告Wisconsin比第二名提升19.76%，讨论称非同配数据增益突出，稀疏图提升有限。

## 必须保持的未核问题
- **负样本**：摘要一方面说多尺度表示用于选择高质量positive/negative sample pairs，另一方面引言又说Siamese network降低对negative sample pairs依赖。当前没有证据说明它是完全negative-free，也没有证据证明传统其他真实节点仍在分母。不能据此归类为保留/去除真实节点负。
- **对象**：subgraph set到底是每个节点的ego成员集合、整图随机采样的子图、不同hop的结构子图，还是混合；anchor是节点还是子图表示；多个尺度之间哪些是正/负，仍未知。
- **Siamese**：target网络是否EMA、stop-gradient范围、online/target对应哪些视图、各路径梯度和更新顺序未取得。
- **数据/协议**：五数据集具体名称、是否全部普通属性图、真实标签/类别数是否参与view构造或训练选择、最终是否冻结节点embedding后线性分类、test隔离均未确认。
- **引用**：引言把Jin et al. (2021)一项写作“MEIRT”，很可能指[MERIT](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MERIT.md)（IJCAI2021，F分支已完整研究），但当前无法读取M3SGCL完整参考文献表来确认是否排印错误。引言还提到MPGCL，身份及具体借鉴机制待核。
不另推导未见公式，不把19.76%异配提升外推同配图，也不因标题包含subgraph便算作真正的成员集合共同学习。当前是一项高度相关但证据未闭合的节点分类候选，优先补全文与代码。
