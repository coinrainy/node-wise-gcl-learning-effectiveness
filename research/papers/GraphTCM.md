# GraphTCM — Exploring Correlations of Self-Supervised Tasks for Graphs
ICML 2024, [PMLR正式题录](https://proceedings.mlr.press/v235/fang24b.html)；[作者托管论文](https://yangy.org/works/gnn/ICML2024_Correlation_SSL.pdf)；[arXiv v1](https://arxiv.org/html/2405.04245v1)；[公开代码](https://github.com/zjunet/GraphTCM/tree/e742bda73b5ad4f80a2c2d1100e4dcb4e35fe38b)。PMLR列Wei Chow，作者稿列Wei Zhou，记录来源版本差异，不计两篇。补充核查作者稿核心§3–4/Table4–5/App A–B及核心代码静态核查，PMLR PDF直取失败，未运行。**图SSL邻近证据，非直接合规GCL框架**。

## 学习问题与完整过程
八项任务独立训练形成固定节点表示H_t：GraphComp/AttributeMask（属性重建），GAE/EdgeMask（结构重建/预测），NodeProp/DisCluster（属性性质/距离预测），DGI/SubgCon（跨粒度对比、腐化负）。普通GRACE不是主任务池，而是作者留出任务泛化检查之一（另有PairAttSim/GraphMAE）。不能把八项说成真实节点身份负GCL，也不建议重启预测/重建。
对任务i的冻结表示训练任务j的线性探头，定义Cor(i,j)=min_W L_j(H_iW)/min_W L_j(H_jW)。此为有方向的相对任务损失比，不是Pearson相关；分母依赖参考任务的实际优化质量，可能小于1，零/近零分母须处理。ATD_j为非对角进入j的比值平均，ARL_i为(ATD_i+其非对角出去比值和)/k。可以检查某表示中另一任务信息的可线性访问性；不能直接说明联合训练该任务有因果增益、梯度方向兼容或包含类别语义。任务难度/关联依数据变化。
作者使用两个学习线性映射及池化后的表示建立任务关系预测器，指数化点积，拟合预计算关联矩阵；估计器冻结后，通过可学习线性组合融合各固定任务表示，期望融合表示能解决所有任务（Eq10含1/ATD_j权）。按维或任务权重融合不是共享GNN多目标联合反传。均值池化预测器对节点排列不敏感，相同均值可有不同实际任务可解性；预测关系不是重新用实际探头验证的真实损失。作者报告拟合相对误差训练/验证6.04/8.97%、留出任务13.56%，不是跨新图保证。

## 作者实验和对照
Table5 Cora/CiteSeer/Photo：SubgCon77.28/68.57/87.33；直接多loss57.76/52.74/90.06；AutoSSL76.64/70.30/90.70；ParetoGNN52.03/59.73/84.50；独立训练拼接76.30/67.92/91.07；GraphTCM81.50/72.83/92.06。作者报告固定表示、线性分类、5 seeds；不同任务曝光、独立编码器训练预算及拼接维度不匹配，不能将表格差值全归于任务关联估计，也无主任务池普通GRACE直接对照。任务关联及不同组合策略均值得研究，数值不当作项目严格同配节点负、冻结线性证据。

## 公开实现和关键缺口
[module.py](https://github.com/zjunet/GraphTCM/blob/e742bda73b5ad4f80a2c2d1100e4dcb4e35fe38b/module.py)、[train_GraphTCM.py](https://github.com/zjunet/GraphTCM/blob/e742bda73b5ad4f80a2c2d1100e4dcb4e35fe38b/train_GraphTCM.py)、[train_emb.py](https://github.com/zjunet/GraphTCM/blob/e742bda73b5ad4f80a2c2d1100e4dcb4e35fe38b/train_emb.py)、[downstream/train.py](https://github.com/zjunet/GraphTCM/blob/e742bda73b5ad4f80a2c2d1100e4dcb4e35fe38b/downstream/train.py)。使用发布的八种pickle固定表示和硬编码预计算y关联值；上游任务生成及标签/类数依赖未认证。默认valid_rate=.1，与作者稿70/30条目划分不同。预测score-score.diag()为逐列广播减对应自任务score，exp后对角为1。MSE拟合，验证为相对比值MSE。Combiner定义self.p却forward读取未定义self.agg_weight，当前代码静态可见不一致，不认定作者表出自此代码；其预期softmax按任务归一后组合。train_emb用MSE逼近全零/全一关联向量，没有Eq10的1/ATD_j项；cor_model参数不在combiner optimizer（并非requires_grad明确关闭）。默认下游layer_num=2 MLP，且run.sh部分方案--enhance拼原始属性X，论文线性声明与所核公开默认路径不一致；不能认定可严格复现，未运行。验证选下游最佳，仍需具体实验协议核实。

## 与相关GCL方法的关系和适用边界
有价值的认识是将单任务能力、任务之间可迁移性与最终任务组合区分；多任务组合本身并不证明联合训练有效。与MERIT、Contrast-Reg、POT、Str-GCL和ASP等方法比较时，应核对各任务的实际学习对象、参数共享、梯度路径及最终读出。AutoSSL、ParetoGNN和ControlG也提供不同的任务组织方式。GraphTCM主要展示任务关系估计与独立任务表示融合，不能直接证明其八项任务联合训练能改善节点级GCL冻结表示；其中预测/重建任务也不符合本项目核心预训练边界。
