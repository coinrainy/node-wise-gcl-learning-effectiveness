# ImGCL — Revisiting Graph Contrastive Learning on Imbalanced Node Classification
Liang Zeng, Lanqing Li, Ziqi Gao, Peilin Zhao, Jian Li. AAAI 2023, 11138–11146. [DOI](https://doi.org/10.1609/aaai.v37i9.26319)、[正式PDF](https://ojs.aaai.org/index.php/AAAI/article/download/26319/26091)。**核心原文已核，官方实现与完整附录尚未核；训练使用真实类数，不直接适配项目。** §3.1–3.4 Eq2–5/Alg1/Fig2，§5.1/Table1，PDF截图索引3/4/5。B-R6以区域平衡直接相关思想纳入，与GRAIL负侧均衡比较，不是替代其缺失代码。历史索引已提到，非首次发现。

## 完整学习方式
作者针对训练图类别分布严重不平衡而测试平衡的场景。框架本身是GCL参与组织插件，不限定编码、增强或对比损失。每轮双观察，共享GNN（按所选base如GRACE等实际架构），先获取全图两视图节点表示U/V；每B轮用当前表示做带最小簇大小约束的K-means生成伪标签，K明确等于真实下游类别数。逐渐由按伪簇规模比例抽样过渡到簇均衡抽样：p_j^PB=α n_j/N+(1−α)/K，α=1−t/T。预计算原图PageRank节点重要性，Eq5按簇抽样率乘归一中心性并设概率下限，归一后选取参与节点m（Alg1要求||m||=N*l，默认l=10%，正文称独立采样，与严格固定数的实现需核）。
用选中节点的表示U⊙m和V⊙m计算原base目标并更新GNN，下一次重聚类再调整m；原图全节点仍进入编码过程，选中节点接受直接学习；不像E2Neg先构造较小训练图。对GRACE式实例目标，若按论文“only selected representations”取子集，则anchor/正及真实负候选同时受m影响；Alg1未说明具体PyGCL掩码是在编码后真正切片还是零化、key池是否保留，需代码，不断言确切分母实现。其他base如BGRL/GBT本身无传统节点负，不能把整个ImGCL称必有传统负。预训练完成以原base encoder表示作线性评价。非主要预测或重建；真实类数作为预训练K已违反本项目硬约束。

## 作者证据及适用边界
Table1在Exp imbalance factor100且下游valid/test按类平衡的特殊数据设定：GRACE→ImGCL+GRACE，Computers41.54→77.54，Photo45.24→68.89，WikiCS54.20→73.86，DBLP44.48→63.61；作者20runs不同划分，具体独立encoder seed及测试隔离未核。GBT+ImGCL等也获积极结果，但GBT负机制不同，不能归因负样本。作者在附录有消融/超参，本次未得完整核查；Proposition1的双高斯二分类收敛分析不能直接推广到任意图。该数据构造/目标分布/预训练K与本项目自然分布无标签任务不一致，严禁直接将绝对增益当一般同配图证据。

## 可继承思想
GRAIL平衡每个anchor的负样本区域；ImGCL平衡直接参与原学习任务的节点分布并定期刷新；E2Neg固定代表节点并改变消息图；AdNGCL管理每个anchor的负key参与。这些区别重要，不能统一叫“平衡负采样”。可研究不同区域节点的训练机会和负竞争分别如何组织，并保留无真实类别数和传统真实负的要求。仅作为学习资产，不默认研究类不均衡、真实K或重采样方法，不宣称项目效果。