# SUBG-CON — Sub-graph Contrast for Scalable Self-Supervised Graph Representation Learning

Yizhu Jiao, Yun Xiong, Jiawei Zhang, Yao Zhang, Tianqi Zhang, Yangyong Zhu. ICDM 2020. [原文 arXiv:2009.10273](https://arxiv.org/pdf/2009.10273)、[作者正式会议稿](https://par.nsf.gov/servlets/purl/10228177)、[作者代码@8b66f25](https://github.com/yzjiao/Subg-Con/tree/8b66f2527bf565f1f7b65d0fea54cb02661e153b)。2026-11-28整理。**完整核心机制已核（原文§III–IV、Fig2、Eq1–2、Alg1、Table IV–V；公开Planetoid主训练/采样/模型/评价路径）。** PDF截图索引3、4、5、7实核；未运行代码，未审大图其他版本及期刊扩展。传统节点实例对比中的其他真实节点负样本机制缺失，邻近机制参照而非项目合规底座。

## 学习目的及完整流程
作者希望在不编码完整大图的条件下，利用中心节点和区域结构的关联训练共享编码器。固定PPR相关性排序预取每个中心节点的top-k相关节点及诱导子图（k为规模而非类别数），各子图可重叠。每轮抽取一批中心及其子图，分别编码；取中心向量h_i、子图成员平均摘要s_i。同中心(h_i,s_i)为正，其他中心对应摘要作为负。对比以sigmoid点积和margin组织，考虑不同子图可能重叠，无须将每个异子图无限排斥。中心端与成员平均端都可反传至共享GNN；一个实际节点在不同子图出现时经不同局部编码共同训练参数。最终读取各节点自身子图中的中心表示，子图摘要不直接拼接读出；冻结后逻辑回归。论文Alg1无真实标签或类别数用于预训练；负候选为摘要，不能等同真实节点实例负。不是普通节点级InfoNCE附加群体项。

## 作者实现、公式差异及任务边界
静态核查[utils_mp.py](https://github.com/yzjiao/Subg-Con/blob/8b66f2527bf565f1f7b65d0fea54cb02661e153b/utils_mp.py)、[train.py](https://github.com/yzjiao/Subg-Con/blob/8b66f2527bf565f1f7b65d0fea54cb02661e153b/train.py)、[model.py](https://github.com/yzjiao/Subg-Con/blob/8b66f2527bf565f1f7b65d0fea54cb02661e153b/model.py)、[subgcon.py](https://github.com/yzjiao/Subg-Con/blob/8b66f2527bf565f1f7b65d0fea54cb02661e153b/subgcon.py)。
- 实际PPR使用列L1归一化邻接P，以r为中心one-hot，x←(1-0.85)r+0.85Px，默认10步；再按x_j/(degree_j+1e-9)排序，强制中心索引第0，最多20（可变，稀疏区域可更小）节点诱导子图，离线缓存。论文Eq1截图印刷为alpha*(I-(1-alpha)Abar)，未写逆；与实际迭代不同，不能把字面式当标准PPR实现。代码缓存路径仅数据集名，改子图规模/阶数须处理缓存，否则可能复用旧子图。
- 代码Encoder一层GCNConv+PReLU，无论文小图报告的显式skip分支；1024维，Pool默认global_mean_pool（另有max/sum/SAG候选），Scorer虽注册但实际loss直接点积而不使用可学scorer矩阵。每轮无放回抽中心，默认500，独立子图batch，成员重复可参与多次。Adam lr=.001。
- 论文Eq2/Alg1印刷的-max(positive-negative+margin,0)并称最大化有方向疑点（不能靠符号直接复现）。实际torch.nn.MarginRankingLoss(margin=.5)正标签1，优化relu(margin-positive+negative)，方向明确；论文实验描述margin=.75。对随机排列π：p_i=σ(h_i·s_i)，n_ab=σ(h_i·s_π(i))、n_ba=σ(h_π(i)·s_i)。代码loss=mean[relu(.5-p_i+n_ba)]+mean[relu(.5-p_π(i)+n_ab)]。实际每项固定摘要、比较不同中心，和文字“固定中心比较不同摘要”有区别（随机配对两向均参与）；不是严格双向两类任务。randperm可能固定点或相互重叠子图，不做排除；固定点对应常数margin且对该差值的梯度抵消。未实测影响，不称作者训练无效。
- train.py固定Planetoid划分、模型eval+no_grad、各中心子图单独批量编码、LogisticRegression对冻结H训练；每epoch打印val/test、用val>=max_val决定记录best_acc_from_val及patience=20；还报告独立最高test，最终打印val对应test，不能误说外层必用test early stopping。为项目适配要预定验证选择/平局并测试隔离；代码未核作者发表表格生成版本。预训练未使用y/真实类别数（num_classes读取但模型不使用）；子图负不是本项目要求的传统真实异节点负。

## 作者证据及可发展思想
Table IV GCN/GCN+skip：Cora82.1/83.5、CiteSeer72.4/73.2、PubMed79.2/81.1；说明编码架构也影响性能。Table V margin/logistic/BPR：Cora83.5/82.4/81.7、CiteSeer73.2/72.2/72.0、PubMed81.0/79.8/79.9（论文表间PubMed81.0/81.1不同，按各表保留）。作者对各loss重新调参，不是仅固定loss的独立因果效应。Fig3作者发现有限子图即可训练，非本项目复现。可继承：中心节点及与其相关的区域成员可以共同训练共享编码器，群体重叠使全部子图强排斥不一定合理；对比对象和最终读出明确区分。与[N2N历史](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/direction-2/research/phase2/direction-2/MECHANISM_COMPARISON.md)节点—邻域聚合、[LS-GCL](LS_GCL.md)局部/全图三对象及[GSC](GSC.md)/[FOSSIL](FOSSIL.md)整体成员匹配相联系。研究本项目方法时保留传统节点负，不以子图替代整个实例任务、不默认采样/增强为创新。无新训练、未定题。
