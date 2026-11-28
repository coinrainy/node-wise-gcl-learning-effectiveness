# SGCL — Smoothed Graph Contrastive Learning via Seamless Proximity Integration

证据状态：作者v2原文核心机制、公开实现及项目单seed历史试运行已核。Maysam Behmanesh, Maks Ovsjanikov，LoG 2024，PMLR 269 (2025)，[正式题录](https://proceedings.mlr.press/v269/behmanesh25a.html)、[arXiv v2](https://arxiv.org/pdf/2402.15270)。正式PDF下载入口octet-stream未得，读取2024-11-26作者v2、Eq5–6、图示和Table1。复用历史PHASE1_INITIAL_SURVEY并复核[公开源码338e3646](https://github.com/maysambehmanesh/SGCL/tree/338e3646081448d6b9486a450de7c77390c5c4ad)。不与其他SGCL同简称论文混淆。

## 完整学习方式
随机游走/局部子图批次，两种边删/特征掩蔽观察，各自独立GCN（默认两层）；比较实际节点跨视图表示。传统单位正掩码I经对应图结构平滑得到P，N=1−P。三种选择：Taubin滤波(T=(I+τL)(I+μL))、双边滤波（结构/关系差异）、扩散。平滑后部分节点对同时有匹配和分离要求，而不是先筛一批负或多正再套普通InfoNCE。Eq5–6令C=(cos+1)/2，L=sum_ij [P_ij²(1−C_ij)²+λ N_ij² C_ij²]，双向使用图结构相应掩码，训练两独立编码器。最终原图一侧编码器用于分类。实际节点负保留，但其学习为独立平方误差，不是全库softmax竞争。

## 源码与论文差别
- SGCL.py（blob d4b5507a…）、GCL_models.py（73563965…）：独立GConv，存在未调用project；默认Ego loader，双向L2L，不含intraview negatives。Taubin的L从各自增强图取得，源码方向使用anchor图而论文描述为target图；Bilateral/Diffusion的edge_index实际来自原批次子图。训练累加批损失后一轮backward/step，非每个batch独立更新。
- loss_function.py（07108856…）bt_loss：按特征维在节点间标准化H，再用H1_n H2_n^T/d（无batch norm选项则直接内积/d），不是论文的shifted cosine；掩码乘入误差后平方再求和，λ默认1/batch_size。Taubin每次先两次矩阵乘、恢复原I、低于.02置0，无明确上截断；双边为一跳空间常数Gaussian与关系值差的Gaussian，扩散为顺序in-place更新。不能将代码数值视为与理论平滑逐项相同。
- evaluate只读encoder1原图输出、不拼接或平均；logistic_regression.py（3263317…）detach表示，按val micro严格改进选择对应test指标，确实计算/打印test但该选择条件不是test；划分与论文全部设置对应待核。原主训练路径不使用真标签或类数，类别数用于下游。
- 独立分析：若固定a=P∈[0,1]、忽略表示的相互约束，单对score最优为a²/[a²+λ(1−a)²]，并非a本身。λ很小可显著改变相似目标。真实矩阵中节点共享表示与批标准化，不能把该标量解当可达embedding。代码c若为负，负项平方会使其上升趋于0；“负样本排斥”不能简单描述为始终降低余弦。作者论文c=0对应cos=−1，代码目标不同。

## 结果和项目证据
作者v2 Table1 Cora/CiteSeer/PubMed/Computers/Photo：GRACE 83.3/72.1/73.63/89.53/92.78，SGCL-T 84.33/74.94/84.25/87.21/93.12，SGCL-B 84.78/74.30/84.1/89.75/93.72，SGCL-D 84.17/75.72/85.12/86.11/92.87。基线来源与各图设置不同，200 encoder epochs、Adam1e−3、logistic；论文5000 runs字样与实现classifier epochs/重复数不可直接等同。并非所有图所有版本优于GRACE。

项目固定[历史试运行](https://github.com/coinrainy/Suitable/blob/2c519a1f04bc9b41e054fa1d569b95c4fd30f2c8/runs/sgcl_pilot/results.json)及[详细记录](https://github.com/coinrainy/Suitable/blob/2c519a1f04bc9b41e054fa1d569b95c4fd30f2c8/runs/sgcl_pilot/CiteSeer_T_seed0/test.json)：CiteSeer encoder seed0，Taubin K2、τ=.3、μ=−.4、隐藏512、两独立GCN、200epoch、encoder1读出、10个332/332/2663划分，平均70.5708%，split std1.1225%，validation选logistic C。记录标签/真实类数未用于训练，两个最终GCN输出与初始化可重构；历史test-guided development、一次encoder训练、未等量调参，不是作者发表结果复现或方法无效证明。

## 可发展认识
SGCL将关系依据用于设定对比要求本身，区别于DGCL-PU权重、FD4GCL硬转正及IFL全库竞争的加权匹配；与NeRS的带符号目标同为改变学习目标、但实际梯度和归一化不同。可研究负向学习应达到何种程度、不同关系要求如何共同影响真实节点表示；不能凭soft mask或新的目标必然提升分类，不恢复旧的多正/权重变体作为默认。