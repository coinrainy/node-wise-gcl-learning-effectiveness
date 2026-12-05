# Contrast-Reg — Calibrating and Improving Graph Contrastive Learning

## 身份与证据
Kaili Ma, Garry Yang, Han Yang, Yongqiang Chen, James Cheng. TMLR, 2023-07. [正式入口](https://openreview.net/forum?id=LdSP6cvTS4)，[正式PDF附件](https://openreview.net/notes/edits/attachment?id=zssPDzckAt&name=pdf)，[arXiv:2101.11525](https://arxiv.org/abs/2101.11525)。旧C1-075，F-R14补深。**正式原文核心框架、Eq7及作者节点分类/消融已核；实现未核。** 核§4.1–4.2/Fig1–2、§5/Alg1、§6/Table1/5/6及PDF截图6/8/9。OpenReview forum验证受限，正式PDF附件可读；未定位可确认官方实现，不称没有发布。非首次发现、未训练。

## 学习问题及完整机制
作者在自监督GCL中观察到训练NCE下降不必然对应真实关系正确率改善。定义用于诊断的ECE、正关系中真实同类比例q+与随机节点对sigmoid(dot)的均值；标签只用于作者后验校准/同类诊断，不把这些指标当作可直接用在项目预训练的信号。Claim4.1有随机负采样、基于表示距离采正等假设，不能直接泛化到所有GCL。

作者的核心插件Eq7：令h=f_theta(A,X)，h_noise=f_theta(受扰动输入)，r为元素在(0,1]的随机参考向量，W为可训练矩阵。L_reg=-E[log sigmoid(h_i^T W r)+log sigmoid(-h_noise_i^T W r)]。原始和腐化观察与同一参照方向分别做正/负二元判别。文首明确腐化例可由打乱节点属性构造，§4.2允许其他扰动；具体每个baseline实际腐化、r的刷新频率、损失权重、投影位置、W与encoder实际更新需代码确认。Alg1将原NCE与该项相加反传共享GNN。辅助腐化负并非真实异节点身份负；但GCA等基础方法的真实节点负仍保留。不能据此把整个插件称为去负方法。

作者用两种完整基础方式示例：
- LC：基于当前嵌入逐步扩充低熵种子节点，根据表示/社区相似关系选真实正节点与随机真实负节点，训练单GNN；不是CurGL按节点在两种任务之间转换。
- ML：所有节点参与，以f的输出为anchor、在f之上再加一层GNN g得到同节点正表示、随机其他节点的f输出为负。不同编码深度在比较中承担不同职责，与LCN的层间思想有关；最终分类主要用学得的节点表示，具体f/g读出在源码未确认处不臆断。
- GCA插件实验继承共享双观察GCN及节点级InfoNCE的真实负；原文报告将所得表示交给多类logistic regression。各基础配方具体投影前后读出、辅助项权重、真实负采样排除及选参待核。§6.2.4另做跨图预训练再微调，不能与Table1冻结表示分类混同。无真实类数或类标签作为上述插件的必要输入；LC聚类具体超参是否借类数未完全核，GCA路径是直接关联证据。

## 作者实证与独立认识
Table1准确率（%），GCA→GCA+Contrast-Reg：Cora82.51→83.90，CiteSeer70.83→72.39，PubMed85.69→87.06，Wiki76.38→77.71，Computers87.47→88.21，Photo92.07→93.13。引用图公开划分、10固定种子；Computers/Photo/Wiki每类20训练/30验证/其余测试，5划分×5次，不能以绝对分数横比其他协议。
Table5直接比较简单正则（ML：Cora/Wiki/Computers/Reddit）：无73.22/58.70/77.08/94.33；L2 normalization80.14/61.83/80.80/94.07；weight decay81.65/63.67/79.09/94.34；Contrast-Reg82.65/67.20/82.11/94.38。LC对应无79.73/65.14/79.80/94.42，L2 81.09/63.96/80.73/94.20，weight decay81.94/65.17/81.89/94.44，Contrast-Reg82.33/69.19/81.98/94.43。Reddit不是所有情况下胜weight decay；差异小。作者Fig1–2的ECE/q+属于指定LC/PubMed诊断；不能当任意GCA配置已证训练后期分类下降。作者理论范数结论有条件（附录A.3的投影和分数等假设），余弦对比本身对正缩放不敏感，因此不能把dot-product NCE中的范数解释无条件转给GCA，也不能称已有严格因果证明。
固定r非零时W r只是一个可学习判别方向，单次辅助项实质为线性真实/腐化判别；若r更新则不是同一固定方向。这个任务可能影响表示共享成分，但不直接识别真实类别关系，不能由辅助准确率推断分类特征互补。作者有简单正则比较，但未核匹配的原始属性辅助/其他腐化判别和GCA完整实现。与Str-GCL的辅助表示匹配、DNGCL观察差异判别、POT稳定margin、IFM整体行权有实际关联；继承成熟思想而非重启增强/重构或自动构思新插件。