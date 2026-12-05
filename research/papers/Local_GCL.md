# Local-GCL — Localized Contrastive Learning on Graphs

## 证据身份
Hengrui Zhang, Qitian Wu, Yu Wang, Shaofeng Zhang, Junchi Yan, Philip S. Yu. [arXiv:2212.04604v1](https://arxiv.org/pdf/2212.04604v1), 2022-12-08（PDF 题名 Localized Graph Contrastive Learning）。正式同行评审发表情况未核实，不称已录用会议论文。核全文 §§3–4、Eq.3–12、Tables1/2/4/6；[OpenReview 关联入口](https://openreview.net/forum?id=dSYkYNNZkV) 仅保留，未定位可核实作者代码。本次核查建立 F 主文档，原文核心已核、实现未核。

## 完整学习方式
单图 A,X 输入共享编码器（GCN 或 MLP），不生成两增强视图。得到单位归一化 z_i；真实一阶邻居提供局部正关系，所有真实节点构成全局竞争质量。目标按 anchor 可写为
L_i = log(sum_j exp(z_i^T z_j/tau)) - log((1/|N(i)|)sum_{j in N(i)} exp(z_i^T z_j/tau)).
这里作者称第二种全局学习项为 negative 项，但分母还含自身及正邻居，真实其他节点参与竞争；不是传统同身份跨视图 InfoNCE。邻居正指数和在 log 内，高相似邻居对正项梯度贡献较大，非逐成员等权拉近。对于固定邻居集合，除以 |N(i)| 只增加 log-degree 常数。局部关系使用图边，不是假定潜在类别标签。
若对固定 anchor 的 logits 求导，两个归一化质量分别是全体分布和局部邻居分布，梯度为 p_all-q_neigh（共享表示时还需计入 key 及其他 anchor 的梯度）。没有证据认为所有邻居均为真实同类。孤立节点、是否加自环与实际默认计算需代码核实。

## 全局竞争的核近似
对单位向量，exp(dot/tau)=exp(1/tau) exp(-||zi-zj||²/(2tau))；借助 Gaussian kernel 的随机 Fourier 特征 psi(z)（cos/sin 块），将全体 key 的特征和 S=sum_j psi(z_j) 作为可复用计算。每个 anchor 的全局质量由 psi(z_i)^T S 近似，而非显式构造全部节点对矩阵。若按作者式联合可微计算，所有节点经 S 影响 anchor 的梯度；源码未得，不宣称实际无 detach。S 是在核特征空间的共享总量，不是原始表示空间的普通群体中心或类别原型。它改变计算组织，不是删除、筛选或替代真实节点负。
进一步采用 structured orthogonal random features (SORF) 的 Hadamard/随机符号变换，按带宽缩放，减少稠密投影计算。固定核特征维数时全局比较按 N 线性扩展（投影约 O(ND log d)，汇总约 O(ND)）。论文 Eq8 指数常数、Eq10 频率方差记载与标准 Gaussian 关系有尺度/参数歧义，固定常数不影响精确梯度但方差会改变近似核；有限随机特征内积可能非正，log 保护与真实实现未核。不能直接将近似精度等同训练效果或在所有图保证复杂度收益。
训练单一 encoder，最终原图冻结 z、训练 logistic regression。该目标无真实类数和标签作为训练信号，使用真实异节点竞争，但没有普通身份正项；是相邻节点型对比组织，需按项目传统真实负机制的实际含义判断适配而非只看名称。

## 作者实验及协议
Table1：
| 方法 | Cora | CiteSeer | PubMed | Computers | Photo | CS | Physics |
|---|---:|---:|---:|---:|---:|---:|---:|
| Local-GCL |84.5|73.6|82.1|88.81|93.25|94.90|96.33|
| GRACE |81.9|71.2|80.6|86.25|92.15|92.93|OOM|
Computers AFGRL89.88 更高；ogbn-arxiv Local-GCL71.34、BGRL71.54。不能跨不同协议排名。
Table6 局部学习：
| 类型 | Cora | CiteSeer | PubMed |
|---|---:|---:|---:|
| origin |84.5|73.6|82.1|
| max |83.6|73.7|81.7|
| weighted |84.9|73.7|82.2|
作者比较支持其局部关系组织，但并非所有数据集都更好，weighted 增益小，不据此确定正样本研究方向。
Table4 中 Cora 两层 GCN，表示维2048/核特征参数8192，CiteSeer一层2048/4096，PubMed两层1024/8192；CS/Physics 使用 MLP。实际 cos/sin 特征为两块。20–50 epoch，不同编码器、维度及训练预算不能把全表提升归于核近似。引文图公开划分、Amazon/coauthor 1:1:8，作者报告20次随机初始化；未核代码、确切独立 encoder 次数及验证测试隔离。

## F 关联认识
与代表节点采样 E²GCL、E2Neg 不同：真实节点仍经共享全局汇总参与任务，并非仅选部分节点。与 DCMSL/STAR 的群体对象及 C2F 的关系目标区别在于该汇总首先是同一全局竞争的计算重组织。可复用这一认识审查“参与”和“显式计算”的区别；不把核近似/效率或纯局部正样本当本项目指定主线。
后续相关工作 [C-AFGCL，ESWA 2025](https://doi.org/10.1016/j.eswa.2024.126129) 预览明确以 LOCAL-GCL 为基础，局部、全局、自身信息任务联合，其中自身信息涉及属性重建；全文/代码未获得，不将摘要当完整机制，且不是默认适配的研究路线。
