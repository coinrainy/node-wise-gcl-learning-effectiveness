# GGD — Rethinking and Scaling Up Graph Contrastive Learning: An Extremely Efficient Approach with Group Discrimination

Yizhen Zheng, Shirui Pan, Vincent CS Lee, Yu Zheng, Philip S. Yu. NeurIPS 2022. [正式论文PDF](https://proceedings.neurips.cc/paper_files/paper/2022/file/46027e3de0db3617a911f1a647def3bf-Paper-Conference.pdf)、[arXiv:2206.01535](https://arxiv.org/abs/2206.01535)、[作者官方代码固定7cf72db](https://github.com/zyzisastudyreallyhardguy/Graph-Group-Discrimination/tree/7cf72db392a758f041031c24207c747a496a5683)。E14-M2。**原文§2–3、§5–6、关键公式和表格已核；官方citation实现主要训练/推理代码已静态核。** 未运行。该方法是重要的group-discrimination先例，但不是语义社区成员共同学习，也不保留传统真实节点实例负样本。

## 1. 作者提出的“group”究竟是什么
GGD重审DGI/MVGRL中summary向量经sigmoid后接近常数的问题，并提出Group Discrimination（GD）。这里positive group表示从原始/增强图得到的节点样本集合，negative group表示从节点特征置换/图腐化得到的节点样本集合。**group指样本来源的二元集合，不是社区、群体语义、多个真实节点的聚合表示，也不是群体之间相似度比较。**
论文Fig1的每个节点样本都映射为一个标量分数；Figure3/Algorithm的BCE对2N个节点样本逐个判别其来自positive还是negative group。没有把N个节点池化成一个全局group vector后再比较，也没有节点A与真实节点B/C/D之间的pairwise负相似度。故不能仅凭论文名称把GGD计作E14的“成员集合共同学习”直接证据。

## 2. 完整训练及目标
输入普通属性图G=(X,A)。可选GraphCL式edge/feature augmentation得到(Ghat,Xhat)；再对Xhat的节点行做随机置换得到Xtilde，与图结构共同形成corrupted view。共享Siamese GNN encoder与projector分别处理正、腐化分支，得到H+和H−。每个节点向量经相同aggregation映射为标量ŷ_i，正分支样本标签1、腐化分支样本标签0：
L_GD=-(1/(2N)) sum_{i=1}^{2N}[y_i log sigmoid(ŷ_i)+(1-y_i)log(1-sigmoid(ŷ_i))].
原文Eq3是BCE分类，作者证明该组别分布判别对应分离P_pos与P_neg的Jensen–Shannon divergence。负样本不是图中其他真实节点，而是**节点特征被重新分配到错误拓扑位置后形成的腐化样本**。该损失通过两组样本共同更新共享encoder及projector，不存在同一节点跨视图正样本对、传统节点实例对比中的其他真实节点负样本池或组内/组间成员相似度竞争。
作者称augmentation可选，主要用于增加任务难度；与传统GCL用增强构造同语义两视图的动机不同。该目标关注正确拓扑来源与错误拓扑来源的区分，而不是识别语义社区或多个真实成员之间的关系。

## 3. 推理与节点表示
训练后冻结GNN encoder，原图得到局部H；作者另用n-hop adjacency propagation得到H_global=A^n H，最终H_final=H+H_global，做Logistic Regression节点分类。投影器与BCE判别头不用于最终读出。这个推理期全局传播是额外表示增强，不能把作者全部分类收益只归因于GD损失。真实标签/类别数只用于下游分类头，不输入预训练BCE；符合无标签预训练，但因未保留真实节点实例负，仍不符合本项目完整任务边界。

## 4. 官方citation实现核查
固定[execute.py](https://github.com/zyzisastudyreallyhardguy/Graph-Group-Discrimination/blob/7cf72db392a758f041031c24207c747a496a5683/GGD-citation/execute.py)、[layers/gcn.py](https://github.com/zyzisastudyreallyhardguy/Graph-Group-Discrimination/blob/7cf72db392a758f041031c24207c747a496a5683/GGD-citation/layers/gcn.py)、[models/logreg.py](https://github.com/zyzisastudyreallyhardguy/Graph-Group-Discrimination/blob/7cf72db392a758f041031c24207c747a496a5683/GGD-citation/models/logreg.py)、[utils/process.py](https://github.com/zyzisastudyreallyhardguy/Graph-Group-Discrimination/blob/7cf72db392a758f041031c24207c747a496a5683/GGD-citation/utils/process.py)：
- citation encoder是一次Linear、稀疏归一邻接传播、PReLU；projector为Linear(hid,hid)，每节点logit是projected embedding各维sum。BCEWithLogitsLoss输入长度2N，标签N个1再N个0。positive/corrupted分支共享同一GCN和Linear。
- 每epoch先做feature-column dropout，再randperm节点行生成shuf_fts。代码计算aug_adj，但实际forward对两个分支都传同一sp_adj；aug_random_edge未在主训练调用。故这一固定citation路径实际使用特征mask+特征行置换，未使用作者描述的可选edge dropout。
- 预训练early stop按无标签BCE；label及nb_classes仅用于下游LogReg。citation代码的idx_val未用于LogReg选择；线性头固定训练100 epoch，重复50次并报告test。没有发现test-max挑选encoder，但测试被重复报告；不把该固定脚本评价描述成严格项目10seed协议。Amazon/Coauthor、OGB目录是不同代码路径，未逐项审计。
- embed先取H，再循环5次adj@H，返回detach后的H和H_global，最终相加；实际最终表示不只预训练的局部H。邻接为A+I对称归一化。未运行。
- 论文说aggregation可用sum/mean/min/max/linear；当前citation代码实际为learned Linear后sum，故标量头可学习维度组合。这个aggregation仍是**每节点单独输出一个标量**，并非将群体成员聚成共同向量。

## 5. 作者结果及研究边界
原文Table5节点分类ACC（作者报告）：GGD Cora83.9±0.4、CiteSeer73.0±0.6、PubMed81.3±0.8、Amazon Computers90.1±0.9、Photo92.5±0.6；GRACE对应80.0±0.4、71.7±0.6、79.5±1.1、71.8±0.4、81.8±1.0。作者说明部分基线来自先前工作，Amazon使用10/10/80随机划分；不能视为同一代码统一复现。大图OGB上作者报告极快训练和较高分类性能，研究目标主要是效率/规模化，不是群体语义成员关系。
作者§7明确将“二元GD扩展到多组”作为未来问题，反而说明本论文没有研究多个真实语义群体之间的竞争。可继承的只是：通过不同来源的整组样本形成廉价的自监督判别任务；若未来借鉴，必须另行保留真实节点实例负并明确group代表真实成员关系，而不是照搬原/腐化来源分类。无新训练或选题。
