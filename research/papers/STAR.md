# STAR — Enhancing Unsupervised Graph Few-shot Learning via Set Functions and Optimal Transport
Yonghao Liu et al., KDD 2025 pp.871–882, DOI 10.1145/3690624.3709208. [原文](https://arxiv.org/pdf/2501.05635) v1, [作者代码@ebae63ef](https://github.com/KEAML-JLU/STAR/tree/ebae63ef41d135aeb6042032531b7c5728b4fd38). F-R3 2026-11-28。**完整机制已核（原文§3–4、Algorithm1、Fig2/Table6、同图公开主训练/损失/集合函数/评价静态核查；未运行，完整发表配方和代码可运行性未核）**。PDF截图索引3、4、7。

## 学习目的及完整框架
针对图少样本分类中集合特征与support/query分布差异，作者继承普通双视图真实节点实例对比，额外以相似成员的两个子集作为对比对象。不是社区中心预测，也不是直接把近邻全部设成节点正样本。
1. 原图随机drop edge/feature得到两视图，共享SGC（Eq1）。两份H经实例投影phi及L2归一化，2N个节点视图对象按身份正、其他真实节点负（排同侧自身），Eq2普通双向InfoNCE。
2. 对视图1每个i用未投影H_i与视图2所有H_j的点积选top-k，分成两个等长集合Omega_i,Omega'_i（Fig2/Eq3–4）。两个集合来自同一检索集合，成员索引不同，不是同一成员跨图一一匹配。集合函数Psi=MLP(sum pool)，另有投影psi及L2归一化。两个同源集合正、其他anchor构造的集合负，2N集合InfoNCE；不同集合之间可能共享成员。L=L_ins+L_set，共同训练encoder、Psi及各自投影。没有真类数用于构造检索集合。
3. 冻结原图encoder与Psi，原图H检索top-k成员再得到S=Psi(set)，最终Z=[H||S]，投影舍弃。少样本meta-test基于真实novel类划分构建support/query，Eq5–7 Sinkhorn拟合传输，调整support表示再用支持标签拟合线性分类器。原文lambda^T Z_spt符号尺寸/标签对应存在解释疑点，不能推定与实际实现一致。此处不是标准冻结节点线性探针：支持表征显式依赖测试query特征。仅借鉴预训练任务和读出，不把OT作为本项目核心。
具体例：A检索B,C,D,E,F,G六节点，随机分两组{B,D,G},{C,E,F}；两个集合编码后互为正，其他中心的集合为竞争对象，原节点A仍与真实B...G竞争。集合对比作用于组成集合的成员，梯度不等同A直接对全部成员的吸引。

## 实际代码及关键边界
固定 [main.py](https://github.com/KEAML-JLU/STAR/blob/ebae63ef41d135aeb6042032531b7c5728b4fd38/main.py), [model_test.py](https://github.com/KEAML-JLU/STAR/blob/ebae63ef41d135aeb6042032531b7c5728b4fd38/model_test.py), [set_model.py](https://github.com/KEAML-JLU/STAR/blob/ebae63ef41d135aeb6042032531b7c5728b4fd38/set_model.py), [validation_concatenation.py](https://github.com/KEAML-JLU/STAR/blob/ebae63ef41d135aeb6042032531b7c5728b4fd38/validation_concatenation.py), [args.py](https://github.com/KEAML-JLU/STAR/blob/ebae63ef41d135aeb6042032531b7c5728b4fd38/args.py), data_split.py、fs_config.yaml。
- Encoder实际允许GCN或SGConv，默认sgc，逐层activation，前几层cached=True，区别论文Eq1单线性SGC；在变化的图输入上缓存可能复用旧结果，影响实际增强，未运行确认。两个投影分别用于节点/集合；semi_loss是GRACE式真实身份正、同跨侧真实异节点竞争。默认DeepSet=sum后Linear+ReLU，另有mean、RepSet、attention等候选；默认topk20、alpha1/beta0.1，代码加权与论文两项等权不同。
- train以z1.cpu() @ z2.cpu().T取topk，整批共享随机列置换并切半，未显式排除跨视图同ID；topk索引本身无梯度，取出的z2成员仍可微。集合任务直接梯度通过view2的成员、Psi和集合投影，非通过view1用于检索的相似分数；view1经实例loss训练。集合成员重叠可导致集合负冲突；不等于所有成员都变为正对。原文没有保证集合角色反映真实类。
- 实际训练在全图上运行；split/relabeling显式使用真实类别划分，生成contrast_labels但unsup分支未使用该变量；sup=True路径没有定义loss，未审其他版本。不声称全套程序无需真类信息；预训练损失可去标签运行，严格项目适配应删除relabeling和类划分驱动的预训练选参，按项目固定probe。fs_dev冻结并归一化H，未拼接S亦未做OT，按novel dev任务选encoder；fs_test才归一化H、原图topk（对角置0不严格保证排除自身）、Psi及拼接，再按行归一化运输计划乘query向量得到NK个support向量，使用支持标签拟合LogReg。不同于论文公式，且query特征影响分类器；不能当普通线性评价。main if (epoch-1)%10非等于0时评价，代码外层3次运行与原文5次不同；validation文件import from model Classifier但固定根目录未见model.py（存在model_test.py），静态可运行性疑点，不声称论文结果由此版本产生。
- 项目适配：核心实例和集合目标保留传统真实节点负、无标签loss；原完整少样本评价与真实类划分需替换。冻结encoder+set function读出可以另行研究，需同容量/同读出对照而非默认拼接。

## 作者实验与可发展资产
Table6 2way5shot Cora/CiteSeer/WikiCS：去实例85.07/74.03/85.87，去集合86.95/77.40/86.40，去OT87.17/78.50/87.02，完整88.87/79.43/87.93。作者协议只支持少样本完整框架中这些机制有价值，非普通全类冻结分类增益、非严格匹配读出/容量的独立证明；Fig3 top-k先升后降，不能认为更多成员更好。目前没有可确认的Suitable独立STAR实验结果。
可继承：同一encoder以个体与集合为两种实际比较单位；集合函数训练后进入最终读出（不同于DCMSL和FOSSIL子图匹配的辅助）。不同集合正不必成员逐一对应。与gCooL的节点—社区学习、FOSSIL的重叠子图任务及其他集合读出方式存在联系。既有成员辅助对照未显示其能稳定超过自身属性，提示需要区分集合特异学习与额外读出/辅助优化的收益。不能仅凭集合对比本身宣称原创；应与普通节点实例学习、简单集合聚合及匹配容量的读出进行比较。