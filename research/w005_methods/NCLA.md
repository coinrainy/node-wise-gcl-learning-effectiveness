# NCLA — Neighbor Contrastive Learning on Learnable Graph Augmentation
Xiao Shen, Dewang Sun, Shirui Pan, Xi Zhou, Laurence T. Yang. AAAI 2023, 37(8), 9782–9791. [正式全文](https://ojs.aaai.org/index.php/AAAI/article/download/26168/25940)、[DOI](https://doi.org/10.1609/aaai.v37i8.26168)、[预印本](https://arxiv.org/pdf/2301.01404)、[固定代码 f60de4b](https://github.com/shenxiaocam/NCLA/tree/f60de4b5bced9b05636a691285dee1514f573720)。
W005-E R9。**原文核心机制、消融、主要实际train/loss/GAT及冻结读出已核；未运行。** 预印本截图索引3/6/7核表，正式全文文本复核。与[N2N](N2N.md)形成普通图成员比较组织对照；不声称直接继承，也不因作者增强动机默认重启增强研究。
## 端到端机制
原始属性图X/A，经K头GAT（每头独立特征变换及边attention）形成同一节点K个表示；attention作用在真实边/自环、非新增拓扑，feature/attention dropout产生随机性。单层典型，ELU。原文将这些头作为学习到的视图，不需要独立随机删边/属性列的两个图。
- Eq4邻居对比：对于某头u中的节点i，正项包含另一头v中同一节点实例i、本头所有真实邻居、另一头所有真实邻居；每个成员单独计算cos和exp。令m_i=2d_i+1，P_i为上述exp总质量，D_i为同头全部（扣自身）及跨头全部exp质量，L_i=−log(P_i/(m_i D_i))。双方向平均；其他真实非邻居节点作为负样本。邻接节点虽仍在分母，却同时是分子正关系，**不是完整传统实例负样本池**，不能说仅增加辅助项而保持原身份NCE。
- 固定A时log m_i是加性常数，不改变该anchor对表示的梯度；不是按邻居数进行梯度均衡，也不是逐成员CE的算术均值。对分子log-sum-exp的梯度自然随成员相似度变化，成员不必等权。和N2N在exp前聚合一个向量不同，NCLA在每个比较exp后组合。
- 原文Eq6以随机选取pivot头和其他头配对，目标共享图输入，联合更新全部实际头，最后拼接各头表示用于分类，无额外投影和最终拼接独立目标。没有独立群体表示或群体之间比较。
## 公开实现
[train.py](https://github.com/shenxiaocam/NCLA/blob/f60de4b5bced9b05636a691285dee1514f573720/train.py)、[loss.py](https://github.com/shenxiaocam/NCLA/blob/f60de4b5bced9b05636a691285dee1514f573720/loss.py)、[gat.py](https://github.com/shenxiaocam/NCLA/blob/f60de4b5bced9b05636a691285dee1514f573720/gat.py)、[run.sh](https://github.com/shenxiaocam/NCLA/blob/f60de4b5bced9b05636a691285dee1514f573720/run.sh)。
- 正属性二值化；DGL原图加自环用于GAT；loss对原adj扣对角并把正元素设为1，m=2d+1。真实同/跨头余弦指数、双向loss。代码固定heads[0]为pivot，对所有其他头求1/(K−1)平均，非原文随机pivot/1/K字面式。Cora/CS/CiteSeer四头、PubMed/Photo两头，单层hidden32（最终128/64维）；Adam共享训练，所有头参与损失，无stopgrad。不能把attention权重直接解释为可靠成员的已证估计。
- 预训练每epoch eval后用无标签训练loss择最小、patience100；读冻结eval全图各头concat。类数/标签虽在script读取但仅用于下游划分/分类，没有进入预训练损失、模型宽度或头数。每个预训练默认seed1，20次下游随机划分；每类1/2/3/4/20标签，20-shot用验证选择LR C，其余默认C。无见主路径按test选encoder，但完整超参开发过程未核。非项目统一10%方案，不将20划分当20独立预训练。
## 作者结果与独立判断
Table4数值对应Table3每类1标签设置；Cora/CiteSeer/PubMed/CS/Photo NCL=63.1/52.2/60.2/83.0/75.6，InfoNCE=60.9/48.5/59.7/80.4/75.3；NT-Xent=60.1/51.6/60.0/80.5/75.2；去同头邻居=62.4/51.0/59.6/82.7/72.5；去跨头邻居=62.3/49.5/59.4/81.4/71.2。作者20/class Table3 NCLA=82.2/71.7/82.0/91.5/90.2，GRACE=79.6/67.0/74.6/90.0/87.9。支持作者配方中的邻居比较及多头学习，不能把结果直接外推普通10%线性分类，或证明聚合比分别比较差。真实异节点负存在但原有全部实例负关系被修改，不完全满足项目硬边界。
与N2N单/多成员聚合、HomoGCL加权邻居对比、STAR集合级比较不同。值得保留成员分别比较再形成共同目标的学习组织，未来若继承必须另行明确保留的传统实例负；不把多正样本、attention或多头本身当创新。无新实验/选题。
