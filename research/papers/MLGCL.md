# MLGCL — Multi-level graph contrastive learning

Pengpeng Shao, Jianhua Tao. Neurocomputing 570 (2024), Article 127101. [DOI](https://doi.org/10.1016/j.neucom.2023.127101)、[正式预印本全文 arXiv:2107.02639](https://arxiv.org/pdf/2107.02639)。补充核查。**预印本v1全文（§3–5、Eq4–15、Tables3–5）与出版社2024正式题录/摘要已核；未找到可确认作者代码，未运行。** 预印本2021、正式期刊2024，未逐字对照出版社最终全文，版本差异待核。

## 1. 完整学习框架
作者从单一拓扑图之外构造一个feature-space kNN graph。先对原图G(A,X)编码得到节点embedding Z，再按Z间cosine相似度选每节点top-k连接，形成G_f(A_f,X)。这里作者称其具有community structure，但具体机制是feature kNN建图，**没有显式社区检测/社区成员分配/群体原型**。k是近邻数，不是类别数。论文没有清楚说明A_f在每轮是否重算、top-k对称化、自环及阈值等实现细节。
两种图共享两层GCN编码器，分别产生节点表示Z^a/Z^b；节点MLP投影头进入节点对比空间。两种视图分别mean pooling后sigmoid成图向量，再经图级MLP投影头进入图对比空间。最终下游只使用GNN encoder节点表示，投影头与图向量读出不保留。
- **节点级L_node**：同一节点跨原图/feature-kNN图为正；batch内其他真实节点在anchor视图内及另一视图中的表示均为负，两个方向对称。作者文字明确是2(K−1)个其他真实节点负样本，因此保留传统节点实例对比中的其他真实节点负样本。Eq4在第一组求和的指数项里印刷成反复使用同一个正对z_i^a·z_i^b，而后文文字明确其余z_j^a/z_j^b才是负对象；与数学上的NCE分母逻辑不一致，属于公式索引/排印疑点。期刊最终版和代码未核，不能代替作者实现纠正公式。
- **图级L_graph**：mean pooling的原图和feature-kNN图表示互为正；通过随机打乱节点特征，分别构造两种腐化图表示作为负。图级负是corrupted graph，不是其他真实图，也不是多个节点组成的语义群体向量。
- 总目标L=L_node+λL_graph，共享GNN编码器由两项共同更新。节点级真实负和图级腐化负承担不同作用，不能将后一项说成取代前者。

## 2. 作者证据
作者7个节点分类数据集和3个图分类数据集。Table3 ACC% Cora/CiteSeer/PubMed：MLGCL84.4±.4/73.5±.5/81.3±.5；Table4 WikiCS/CoauthorCS/Cornell/Actor：78.63±.05/92.86±.01/61.89±6.2/30.74±.7。预训练输入表列A,X，不用Y；Logistic Regression下游评价。作者称early stop patience20，但何种验证集选classifier及是否严格隔离test，预印本文字不充分，不能认证严格test隔离。论文包含异配数据，不能把所有数据结果视为同配优势。
Table5节点/图级目标消融（ACC%）：
|设置|Cora|CiteSeer|PubMed|
|---|---:|---:|---:|
|node vs node|80.9|70.7|77.5|
|graph vs graph|80.4|71.8|78.2|
|MLGCL|84.4|73.5|80.5|
注意Table3 PubMed为81.3±.5，Table5完整变体为80.5±.5；不混为同一组结果。作者仅证明其配置下联合任务优于单项任务，不是同容量、同读出、独立因果机制的最终证明。另有增强消融：edge-only/feature-mask/graph diffusion在Cora、CiteSeer、PubMed均明显低于完整配置，表明feature-space图的构造也同时改变了框架，不能将Table5收益全归因多层loss。

## 3. 项目关联与限制
**直接节点级相关**：预训练无标签/未知类数，真实异节点负明确保留，冻结节点LR读出，普通同配数据包括Cora/CiteSeer/PubMed/Amazon等相关数据中的Cora/CiteSeer/PubMed。是值得比较的节点级成熟方法。
但它不是本次核查所称“多个成员构成群体并共同学习”的直接证据：feature kNN是另一个图关系视图，图级目标比较的是pooling后的全图向量与腐化图；没有独立的群体成员集合任务。其真正价值是一个**节点实例任务与全局图任务联合训练**的例子，且两种负对象不同。与MERIT（训练组织相关研究已有主文档）比较：MERIT是局部/扩散两视图及cross-network/cross-view节点任务；MLGCL是拓扑/kNN两图、节点实例对比任务＋图级全局任务。与MUSE三项节点目标不同，MLGCL确有图级目标，但不单独学习社区语义。无作者代码，公式Eq4疑点、kNN更新策略、严格评估待核。/复现。
