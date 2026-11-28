# HSAN — Hard Sample Aware Network for Contrastive Deep Graph Clustering（邻近方法）

Yue Liu et al. *Proceedings of the AAAI Conference on Artificial Intelligence* 37(7), 8914–8922 (2023). [正式论文](https://doi.org/10.1609/aaai.v37i7.26071)，[作者代码](https://github.com/yueliu1999/HSAN)。W005-B R15，2026-11-28。**原文Eq.(3)–(11)、算法1及官方训练/模型/损失代码已核；未运行。**

## 1. 完整学习框架

HSAN是无监督深度图聚类方法，不是标准冻结线性节点分类GCL底座。它以两路属性MLP编码器和两路结构MLP编码器形成两个视图：
- 属性输入先经过图Laplacian低通滤波；
- 结构编码器直接编码邻接矩阵；
- 两路属性/结构表示分别归一化；
- 用可学习系数\(\alpha\)融合属性相似度和结构相似度：
\[
S(i^j,k^l)=\alpha\langle Z_i^j,Z_k^l\rangle +(1-\alpha)\langle E_i^j,E_k^l\rangle.
\]

每轮先对当前共识节点表示执行K-means，得到伪簇标签P；按到簇中心的距离选出高置信节点集合H；由伪簇标签构造样本对关系Q：同簇为潜在正对，不同簇为潜在负对。Q是模型产生的伪关系，不是真实标签监督。

## 2. 动态权重机制

对两个节点都在高置信集合内的样本对，权重为：
\[
M_{ik}=|Q_{ik}-\operatorname{Norm}(S_{ik})|^{\beta};
\]
至少一个节点不在高置信集合时，权重保留为1。权重乘入相似度logit的指数项，进入InfoNCE分母；跨视图身份正对另有pos_weight。

因此：
- 对潜在正对（Q=1），相似度越低，权重越高，强调困难正样本；
- 对潜在负对（Q=0），相似度越高，权重越高，强调困难负样本；
- 对容易的高置信样本对，权重下降；
- 其他低置信节点对不按伪关系调节，保留原始权重。

这不是删除负样本，也不是只调整负样本数量；它以伪关系和当前属性—结构相似度，周期性改变正负样本对的logit权重。

## 3. 官方实现核查

- `train.py`：每个epoch更新编码器；每10个epoch重新编码、聚类、计算高置信集合与样本对权重，再更新`pos_weight`与`pos_neg_weight`。权重不是通过梯度学习的参数，而是按当前伪标签和相似度周期性重算。
- `model.py`：两路属性MLP、两路结构MLP参数不共享；维护正对权重向量和全pair权重矩阵。
- `utils.py`：`comprehensive_similarity`融合属性/结构相似度；`pseudo_matrix`按\(|Q-\operatorname{Norm}(S)|^\beta\)生成pair权重；`hard_sample_aware_infoNCE`将权重乘入指数相似度，仍保留全节点候选比较。
- 训练默认每400 epoch、10次随机种子；作者论文在六个数据集报告聚类ACC/NMI/ARI/F1。

## 4. 对本项目的关键限制

尽管论文将HSAN称为无监督图聚类，当前官方训练代码**不符合本项目的预训练约束**：
1. `load_graph_data`从真实标签计算`cluster_num=len(unique(label))`，并把它作为K-means簇数；真实类别数进入训练过程。
2. `train.py`每10 epoch调用`phi(Z,y,cluster_num)`，用真实标签计算聚类ACC/NMI/ARI/F1，并以ACC更新`args.acc`；因此真实标签参与模型/检查点选择。
3. 主要评价是聚类指标，不是冻结编码器后的线性分类。

因此HSAN不作为项目合规方法或直接底座。它的价值在于提供了一个代码可核的**周期性、模型反馈驱动的pair-level动态权重**实例：同一批真实节点候选可根据当前伪关系与表示相似度，同时调整困难正对和困难负对的贡献。若借鉴，必须重新处理无真实类别数、无标签模型选择及最终冻结线性评价等约束。

本轮仅静态核查原文和代码，不运行训练，不将聚类性能作为节点分类证据。
