# E2Neg — Does GCL Need a Large Number of Negative Samples? Enhancing Graph Contrastive Learning with Effective and Efficient Negative Sampling
Huang, Zhao, He, Jin, Huang, Wang. AAAI 2025, 17511–17518, DOI 10.1609/AAAI.V39I16.33925. **核心原文及固定公开实现已核，未运行。** [正式论文](https://ojs.aaai.org/index.php/AAAI/article/view/33925)、[arXiv v1正文](https://arxiv.org/html/2503.17908v1)、[官方源码059c5baa](https://github.com/hedongxiao-tju/E2Neg/tree/059c5baa19f5d1127a8da14c7159b55cf4f3ff1d)。B-R6恢复[历史参与比较](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/PHASE4_NODE_PARTICIPATION_MECHANISM_COMPARISON_E2NEG_ADNGCL_NEGAMPLIFY_2026-11-26.md)，定向核论文Eq11–15、Table1/3/4及训练、模型、采样、评价、run.sh。AAAI PDF正文可读、截图访问失败，使用作者HTML对应章节及表格核查；不称复现。

## 学习思想及完整框架
节点非独立实例，大量拓扑耦合节点参与全量对比可能使学习集中在重复区分。作者提出代表节点学习，不是逐anchor挑几个key。归一化Laplacian取k个最小特征值对应特征向量，按节点谱行做K-means，每簇取谱行范数最大的**实际节点**作为中心；按中心的多跳邻居构造邻居→中心星形子图（Eq13/14），并以交换中心构造第二观察。两个观察共享单层GCN和两层MLP投影；只有中心表示进入双向节点InfoNCE，原文Eq15两负项印为相同的跨视图项，实际代码见下。普通非中心邻居仅提供消息、没有自身损失行；未被选入子图的节点不参与本次训练图。最终在完整原图(A,X)用训练后GCN逐节点读取H并线性分类。因交换中心，论文对应正是中心槽位/子图的对应观察，不能把被交换属性来源仍当同一原始节点特征不变。保留中心集合中的真实异节点负，不是只与虚拟簇中心对比。

## 固定代码及关键边界
- utils.py spec_clustering（blob 5287c523…）对归一化Laplacian调用svds(norm_laplacian,k=k)未指定which='SM'，默认最大奇异值；反序不是把它变成最小特征值集合。MiniBatchKMeans输入StandardScaler后的谱行，中心按标准化前范数选择。实际实现与论文低频选择存在实质差异。
- construct_graph从2跳起扩展至至多10跳，至少50邻居时停止；超过num_neighbors随机抽取；先访问中心优先占用邻居，每邻居仅分给一个中心，未按谱簇成员限定，其他中心也可能成为邻居。重编号只保留选定边端点，自环补充；没有出现在端点中的中心丢弃。训练图及可用中心均非单纯从固定全图候选抽负。
- utils.augment原地x[centers]=shuffled_feat并return x；train.py（406d1830…）先sub_aug_x=augment(sub_x,new_centers)，之后才分别编码sub_x和sub_aug_x。因此两输入是同一张量，且中心属性随epoch累计置换，不是论文原观察与另一个独立中心交换观察。networks.py（045084cd…）一层GCN+PReLU，投影两层ELU，选z1/z2中心行后按归一余弦算标准GRACE式同/跨视图真实异中心负、跨视图对角正、扣同视图对角，双向均值。该路径无显式dropout；不称运行证明。
- train只用X/A与无标签预处理，run.sh谱簇数Photo/Computers30、CS/PubMed50、Physics/WikiCS15，非真实类别数；numpy随机邻居未见np.random.seed。全部epoch后no_grad原图H（代码没有调用eval()，所读GCN无BN/dropout）；eval.py（17e00952…）PyGCL LR，10次10/10/80划分，报告micro-F1，论文说10/90；未核外部PyGCL精确checkpoint选择及作者表生成协议。1个encoder seed的多个探针不等于独立encoder训练。

## 作者证据与价值
Table1 GRACE→E2Neg：PubMed85.80→86.72、CS92.70→93.48、Photo92.01→93.36、Computers88.17→88.72、WikiCS79.94→80.89，Physics GRACE OOM而E2Neg95.86；Computers GBT88.91高于E2Neg。Table4 Random/Full/NoAug/完整：Photo92.42/92.01/92.54/93.36，Computers87.83/88.17/88.18/88.72，WikiCS79.80/79.94/79.45/80.89。作者Table3每epoch内存/时间有大幅改善，不把谱预处理和最终编码成本自动计入此加速。消融同时涉及训练对象、子图拓扑与视图，不能归因为负数独立效应，未重跑代码差异。
可继承：真实节点中心可承担直接判别任务、成员提供结构信息，最终全图读出。区别AdNGCL/NegAmplify保留全节点anchor和只抽负key；与ImGCL在全图编码后动态选择参与节点对照。W001同预算facility反例并未测试E2Neg完整框架，也不证明中心机制一定提升分类。后续若用此思路比较相同训练图和anchor集合的随机/代表性选择、单独负池修改及全图读出，按实际问题选对照，不默认谱聚类或增强为新方向。