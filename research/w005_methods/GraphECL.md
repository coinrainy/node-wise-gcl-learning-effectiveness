# GraphECL — 跨模型邻域对比与最终单路表示
ICML 2024。状态：完整原文、同配图主代码及主要消融已核；采样分支等价性未核。2026-11-28整理。
来源：[正式论文](https://proceedings.mlr.press/v235/xiao24g.html)、[作者PDF](https://faculty.ist.psu.edu/vhonavar/Papers/ICML2024-CGL.pdf) §4–5、Table4/5；[固定代码952f3868](https://github.com/tengxiao1/GraphECL/tree/952f38686caaca352bccb4f5bb56eafe8ea45cd5)、[W005 R4](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/W005_R4_MATURE_FRAMEWORK_DEVELOPMENT_2026-11-28.md)、[F-R1 §2.1](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/e66c64ce2d2e17b5a9e1665c64bf24c7fe2ce448/research/W005_F_R1_REPRESENTATION_TASK_ORGANIZATION_2026-11-28.md)。

## 研究思想与完整框架
从原图一次输入而非双增强：GNN(A,X)提供结构条件表示g，MLP(X)提供自身属性表示m。对中心v及邻居u，正分数m_v·g_u/tau；论文Eq4广义分母包含GNN内部与跨模型真实节点竞争（分别以g_u、m_v为参照，lambda控制），对邻居逐log平均。全图或随机真实候选，分母可能含正/自身，不能将所有分母项称互斥负。两个编码器共同Adam更新，无EMA教师；最终冻结投影前MLP。原结构与属性编码的职责由同一个学习目标连接，不是各自学完后拼接。
实际同配图model.py的全库负项是N_GG(v)=sum_k exp(g_v·g_k/tau)、N_GM(u)=sum_k exp(g_u·q_k/tau)，按边u→v平均log(N_GG(v)+lam*N_GM(u))，参照索引和方向与论文不同；lambda_loss还乘负分区项。MLP可投影后归一，get_embedding读投影前MLP。采样路径未证等价；不混写版本。

## 证据、边界与可发展资产
Table5固定跨模型架构普通InfoNCE→广义邻域对比：Cora74.55→84.25，CiteSeer67.15→73.15，Photo91.44→94.22。Table4 Flickr完整48.49，去cross/intra各42.34，两者去40.25；不是同配小图单负组件独立证明。原文未用真实标签/同配率作训练信号，保留实际节点负；公开代码冻结读出并验证选线性classifier轮次，也打印test，项目需隔离选参。
[Suitable固定结果](https://github.com/coinrainy/Suitable/blob/47050415e0d4b970416d46db27d668fba56a7a5f/runs/graphecl_reference/results.json) Cora MLP84.9216/GCN84.0360、CiteSeer MLP71.4983/GCN72.8577；每图单encoder seed、十划分、历史test-guided，不是作者复现，不可事后选择读出认作训练贡献。可继承跨模型真实关系与负职责、任务和读出共同设计，区别Sp2GCL跨来源同ID、FB-GCL融合训练；不默认教师、拼接或改邻居正为新贡献。