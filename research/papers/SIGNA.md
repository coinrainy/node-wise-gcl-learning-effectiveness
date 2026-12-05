# SIGNA — Single-View Graph Contrastive Learning with Soft Neighborhood Awareness

Qingqiang Sun, Chaoqi Chen, Ziyue Qiao, Xubin Zheng, Kai Wang. AAAI 2025 39(19):20708–20716. [正式论文](https://doi.org/10.1609/aaai.v39i19.34282)，[作者预印本v1](https://arxiv.org/html/2412.09261v1)，[固定作者代码3436157](https://github.com/sunisfighting/SIGNA/tree/34361570ea9a02dcc448e7e367dcb8872570f4aa)。历史索引C1-192及B路线曾研究，本次复用并补查主静态路径，非首次发现。论文参考文献直接引用PHASES，同第一作者；不能仅凭引用认定是直接算法扩展。它是对真假负关系处理有价值的近邻，不是专门的困难负topK或难度估计方法。

## 机制与实现

- 单视图原图输入，MLP/GCN编码，embedding dropout，投影归一化。静态公开main.py先执行z=model(x,edge_index)，再dropout_edge得到edge_ind，仅传入model.loss用于关系掩码，不是以随机删边重算第二个编码视图。
- model.py loss先L2归一投影h，r_ij=(h_i·h_j+1)/2。utils.py edgeindex2adj加入缺失自环。保留下来的邻接关系和自身为正掩码M，补集为负掩码（包括被随机遮蔽的邻居及非邻居真实节点），按每个anchor的正/负各自数量做归一：−[Σ M log(r+eps)/Σ M + Σ(1−M)log(1−r+eps)/Σ(1−M)]；对anchor平均。batch分支按行分块，同样全列候选。不是标准InfoNCE共同指数分母，也不是动态识别真假负。训练图边不等同最终语义关系。
- 每轮随机重采掩码，静态配置的neighbor_masking_prob依图固定（Wiki-CS .3、Photo .4、Computers .8、CS .95、Physics .8）。它决定原邻居转为负的概率；不是按相似度排序的hard negative，也不是渐进提高遮蔽范围。正/负各自均值意味着实际学习作用与被抽取数量非简单线性关系。
- AdamW优化；已核main/loss未使用真类标签、类别数或标签派生关系。最后test_cv以原图编码z而不是投影层输出，eval.py detach、L2 normalize、逻辑回归C由验证集选择。Wiki用给定split，引用图给定mask，其他20次10/10/80划分。未验证所有PPI/配置选择路径或重新运行。零负数、稠密/多重边、epsilon等数值边界须按具体图和运行核对，不额外断言普适性。
- 证据位置：[main.py](https://github.com/sunisfighting/SIGNA/blob/34361570ea9a02dcc448e7e367dcb8872570f4aa/main.py#L63-L85)、[model.py](https://github.com/sunisfighting/SIGNA/blob/34361570ea9a02dcc448e7e367dcb8872570f4aa/model.py#L209-L238)、utils.py、args.yaml及eval.py。主静态代码与作者方法核心一致性可查，但没有运行复现。

## 学习思想与边界

PHASES的遮蔽是把最相似候选移出负分母；SIGNA的遮蔽是让部分原邻居由正转负。两种mask的作用方向相反，不能按同名模块归类。SIGNA说明结构近邻并非必须永久承担正关系，也不证明随机转负识别了真实异类。Norm-JSD的正负独立归一是整体目标组织的重要差别。研究这种学习行为可借鉴真实节点的角色变化，不需要把它归入节点/边预测或以重构为核心的新研究方向；源方法的关系判别与边重构边界仍应明示。本项目未采用该框架，未新增实验或正式选题。

相关：[PHASES](PHASES.md)、[ProGCL](ProGCL.md)、[Node Similarity](Node_Similarity.md)。下一步假负专题中可调用，不应充数为直接困难负挖掘的已核论文。
