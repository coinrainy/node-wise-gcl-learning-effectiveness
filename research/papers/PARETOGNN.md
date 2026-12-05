# PARETOGNN — Multi-Task Self-Supervised Graph Neural Networks Enable Stronger Task Generalization

## 身份与证据
Mingxuan Ju, Tong Zhao, Qianlong Wen, Wenhao Yu, Neil Shah, Yanfang Ye, Chuxu Zhang. ICLR 2023，[正式OpenReview论文](https://openreview.net/forum?id=1x3Lfb6wRn)、[PDF](https://openreview.net/pdf?id=1x3Lfb6wRn)；[作者代码固定提交e6092b0a](https://github.com/jumxglhf/ParetoGNN/tree/e6092b0a3db0b93342482cfcc295162ae284d0c3)。已核原文§2.1–2.3、Eq1–5、Table1/2、§3.1–3.2及Appendix B/G，并静态检查代码pretrain_model_pareto.py、src/model.py、data_train.py、options.py、evaluator.py和homophilic数据脚本。**正式原文及作者主要任务/梯度代码已核；未运行。** 这是一般图多任务SSL框架，含一项真正节点级对比任务，不是完整单一GCL方法。

## 五个预训练任务与完整框架
一张图输入，共享一个GNN encoder θ_g，各任务有自己的数据采样/增强和task-specific projection/decoder θ_k；所有任务在同一训练过程中作用于共享表示。作者将五任务分成三种SSL philosophy：
1. **FeatRec**：遮蔽一批节点特征，经GNN和局部子图表示重建被遮蔽特征。预测/重建，不是GCL。
2. **TopoRec**：对真实边与采样非边进行边存在性预测。是edge-level负样本，不是node identity负样本。
3. **RepDecor**：两种观察中同节点表示拉近，并使节点特征协方差接近单位矩阵。无显式负样本。
4. **MI-NG**：节点与图级summary互信息，负例由打乱节点特征形成的corrupted nodes；不是其他真实节点身份负。
5. **MI-NSG**：同一采样子图的两个增强观察，节点/子图表示同ID对角为正，其他真实节点在同视图和跨视图相似矩阵中竞争。它是五任务中与传统节点级GCL最直接的任务，公开代码实际保留真实异节点负候选。
作者公开的homophilic配置脚本使用五任务都启用；不是只用MI-NSG。图加载还会读取Metis node_assignment，但上述五个任务路径没有使用真实类别标签；parser默认任务列表含p_gm与脚本覆盖不一致，按正式复现脚本而非parser默认解释。

## MGDA任务协调：协调什么、不协调什么
作者指出固定加权和可能提高多任务泛化，但仍可能落后于某个单任务专家，存在目标冲突或梯度尺度不一致。将问题写为多目标优化，在共享encoder参数上求最小范数凸组合：
`min_{α} || Σ_k α_k ∇_{θ_g} L_k ||_2^2, s.t. α_k≥0, Σ_k α_k=1`
用Frank-Wolfe近似求最小范数凸组合，选择与当前组合下降方向相关性最低的任务并迭代调整权重。其目标是寻找Pareto descent direction，而不是按任务loss大小、伪同配性或下游标签加权。
- 论文Eq3的权重作用于共享encoder梯度。作者明确某些情况下最优解可为单个任务梯度（例如两梯度的一个范数小于其内积时，另一任务权重为0），所以“动态协调”不等于每个任务每一步都获得正权重。
- 固定代码pretrain_model_pareto.py先逐任务反传并只收集model.big_model共享encoder梯度，进行gradient normalizer和min-norm求解；随后重新计算各任务loss，以权重和反传更新共享encoder及task heads。故梯度冲突协调核心是共享encoder，task-specific heads没有独立执行MGDA，而随加权总loss更新。MGDA在每次训练迭代重算，不是固定全局任务权重、任务先后调度或逐节点任务路由。
- p_minsg实际从同一子图生成两个edge/feature dropout观察，节点同ID跨视图为正，所有其他真实节点（该采样子图范围内）同视图/跨视图进入分母；保留传统节点级负。p_ming用shuffle features做DGI腐化负；p_link用GlobalUniform采样非边；p_decor无显式负；p_recon是mask feature重建。不能把所有五个任务都说成节点负对比。
- 每个任务有各自采样数据路径，MGDA是对同一共享参数的任务梯度协调；不是保证不同任务的样本集合或语义完全互补。若梯度方向存在冲突，权重改变的是encoder更新方向，不会自动证明每任务的下游分类信息得到保存。

## 作者实验与实际适配
作者在11个图上评估4种下游任务（节点分类、聚类、链接预测、Metis分区预测），包含8同配与3异配图；作者报告冻结GNN encoder后用logistic regression（聚类用KMeans），非公开划分采用10/10/80，10个随机种子。Table1节点分类平均rank：PARETOGNN 1.9，vanilla weighted-sum的w/o Pareto 2.1；具体数据集有反例，如WikiCS 82.87 vs83.09、Computers90.75 vs90.81，PARETO并非每图优于普通加权和。其他任务差异更大：节点聚类平均rank 2.1 vs3.3，link prediction1.1 vs3.4，partition prediction1.3 vs2.4。作者证据支持多任务能改善多种下游任务泛化，MGDA相较简单加权和的主要增量不应被夸大为节点分类普遍大幅提升。
代码与论文评价协议存在边界：src/evaluator.py小图的fit_logistic_regression用20%训练/80%测试并在训练子集内5折选择weight decay，不是论文所述独立10/10/80；大图preset-split函数使用一层Linear logistic head及验证选择。此为固定公开代码与论文文字差异，不推定作者发表表格一定由此脚本直接产生。公开代码预训练任务loss不读取真实node label；加载Metis node_assignment用于分区相关数据，但五个主要预训练脚本没有启用p_gm。没有复现或修改代码。

## 与AutoSSL、GraphTCM及项目直接GCL任务的关系
- AutoSSL：共享encoder上的任务loss加权和，权重由伪同配性代理通过CMA-ES或元梯度决定；PARETOGNN的权重来自每步共享encoder梯度的Pareto最小范数组合。前者偏全局结构代理，后者偏任务梯度协调。PARETOGNN作者明确批评AutoSSL的同配先验不适用于所有图/下游任务；但这并不证明同配图上伪同配性没有价值。
- GraphTCM：先独立训练多项任务，测冻结表示跨任务线性迁移，再融合任务表示；它测的是transferability，不是当前任务梯度冲突或联合更新效果。
- MERIT、Contrast-Reg、POT、Str-GCL、FB-GCL、HAGCL、DNGCL、CurGL、ASP和AMPGCL等直接GCL方法提供了不同的任务组织与更新方式。PARETOGNN提供的是共享编码器上的梯度协调参考，但主任务池含feature reconstruction与edge prediction，且只有MI-NSG保留标准节点身份负，不能直接替换本项目的GCL框架，也不能将mask reconstruction作为核心预训练任务。它最有价值的证据是“固定加权联合任务有时能改善泛化，但可能不如单任务专家；按共享encoder梯度协调能改变多任务折中”，而非证明MGDA必然提高同配节点线性分类。
