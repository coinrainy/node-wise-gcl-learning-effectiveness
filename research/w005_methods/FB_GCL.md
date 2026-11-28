# FB-GCL — 分支关系学习与融合表示直接训练
IEEE TMM 2025，DOI 10.1109/TMM.2025.3542984。状态：接受稿核心机制、two_fusion_loss主代码及消融已核，其他批量入口未全面审计；非直接满足项目完整训练边界。2026-11-28整理。
来源：[接受稿](https://pure.manchester.ac.uk/ws/portalfiles/portal/359884454/tmm_Graph_Contrastive_Learning_with_Fusion_Assumption.pdf) Fig2 Eq8–16、Alg1、TableIV；[代码2c172a7b](https://github.com/graphlearning1/FB-GCL/tree/2c172a7b0f3d6678f320fc849c5c4d47c15c2523)、[F-R1 §2.3](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/e66c64ce2d2e17b5a9e1665c64bf24c7fe2ce448/research/W005_F_R1_REPRESENTATION_TASK_ORGANIZATION_2026-11-28.md)。

## 研究思想与端到端框架
原图A与按X构造的KNN属性图A'分别输入独立GCN（共享原属性），得到Z、Z'。共享attention评分后逐节点两路softmax加权得融合Zhat。分支各自的邻居/非邻居指数关系任务L_aug=L_adj(A,Z)+L_adj(A',Z')，原式L_adj=-mean log(sum邻居exp(dot)/sum非邻居exp(dot))；分母仅负，并非身份InfoNCE。融合表示同时学习原图L_adj和属性维度中心任务L_feat：c_j=sum X_ij*zhat_i/sum X_ij，以拥有属性的中心为正、其他属性中心为负，非真实类别。L=L_adj(A,Zhat)+alpha L_feat(X,Zhat)+beta L_aug，全部每轮共同优化；两阶段是表示计算层次，不是分支先冻结。最终冻结训练过的融合表示。
分支目标直接影响各自编码器，融合目标经attention到两GCN，在线属性中心未detach还影响组成节点。代码使用exp(归一化余弦)，该路径保存temp但未除temp，epsilon稳定；X>0属性正mask。无投影头。KNN逐行topk在所读函数未显式对称化或删除自身；原A标签矩阵对称对角1。

## 证据、边界与发展
TableIV w/o L_aug / w/o L_feat / full：Cora84.47/84.66/85.00，Computers88.63/88.96/89.61，Photo92.92/93.71/93.71。支持分支职责与融合任务，但未单独证明attention优于简单融合；部分属性任务无均值增量。真实非邻居负存在，但非传统节点身份负库，作者明确关联GAE重建；属性中心依赖属性语义。不能原样作为本项目合规完整方法。标签/类数在所读训练循环未进入目标；冻结线性验证并列取test，需改协议。
[Suitable v3结果](https://github.com/coinrainy/Suitable/blob/47050415e0d4b970416d46db27d668fba56a7a5f/runs/fb_gcl_reference_v3/results.json) Cora85.1199、CiteSeer72.7225，均单seed历史test-guided，不是作者协议。可继承分支独立任务与最终融合直接训练；以真实身份竞争的成熟GCL发展而非默认重建，比较简单融合、CoMM和H/Z直接H任务。