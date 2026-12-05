# Dual-Kernel GCCL（DKGCCL）：个体与群体双粒度关系学习

## 身份、来源与证据状态
Xiang Chen, Kun Yue, Wenjie Liu, Zhenyu Zhang, Liang Duan. AAAI 2026, 40(17):14583–14591, DOI 10.1609/aaai.v40i17.38476。[正式 PDF](https://ojs.aaai.org/index.php/AAAI/article/download/38476/42438)；[扩展稿及附录](https://arxiv.org/html/2511.08287v1)；[固定公开代码](https://github.com/chenx-hi/DKGCCL/tree/992ba40a8c1c3c0fc43fdf39d753fe8f38038f85)。R10 核查原文公式、表格、附录和关键页图，核查同配图主代码，未执行实验。作者附录 C.1 明确将 StructComp 作为群体压缩先例并讨论纯群体信息损失；不推断两者存在直接代码继承。与 IGCL-CS 同一团队。

## 完整原文机制
固定 METIS 社区划分，编码节点自身特征及社区成员均值；节点核使用 sigmoid 特征内积，社区核使用归一化社区向量的指数相似度。式(6)节点与社区投影 W_G、W_P；式(8)/(9)乘积与加和组合。在群体结构相邻关系指导下，比较 anchor 与相关群体成员的个体核、群体核；分母计算全体候选群体所包含的成员贡献（含正关系）；不是两项完全独立节点/社区 InfoNCE。核分解使个体真实成员的相似度贡献可以在不显式构造全部 NxN 矩阵的情况下计算。原文后续将特征编码与图传播结果联系起来，式(12)含原始表示及多跳均值；式(13)蒸馏 MLP 逼近传播表示；式(14)残差 V+MLP(V) 为快速推理。α=0 的群体核特例是作者意义上的概括，不能认作与 StructComp 的 GRACE 实现严格相同；附录一处端点文字与公式、代码相反，以公式和实际代码为准。

## 固定公开实现（同配图路径）
[modules/gcl.py](https://github.com/chenx-hi/DKGCCL/blob/992ba40a8c1c3c0fc43fdf39d753fe8f38038f85/modules/gcl.py)、[main.py](https://github.com/chenx-hi/DKGCCL/blob/992ba40a8c1c3c0fc43fdf39d753fe8f38038f85/main.py)、[model.py](https://github.com/chenx-hi/DKGCCL/blob/992ba40a8c1c3c0fc43fdf39d753fe8f38038f85/model.py)、[utils/data_utils.py](https://github.com/chenx-hi/DKGCCL/blob/992ba40a8c1c3c0fc43fdf39d753fe8f38038f85/utils/data_utils.py)、[params.py](https://github.com/chenx-hi/DKGCCL/blob/992ba40a8c1c3c0fc43fdf39d753fe8f38038f85/params.py)。
- P_{ig}=1/|g|（属于g时），固定分区数 round(cluster*N)；B=P^T A_norm P，稠密粗图。单 Linear(X) + dropout + 可选 LN/BN 得 x；n_linear/p_linear 初始化但未用于该路径，论文独立投影与代码有差异。
- q=sigmoid(x)，M=P^T q，C=normalize(P^T x)，K=exp(CC^T/τ)。乘积版的每节点分子 q_i^T[(K⊙B)M]_{g(i)}，分母 q_i^T(KM)_{g(i)}。展开后每个真实成员有相似度贡献，按社区大小归一；正向质量由群体结构关系决定，不是纯“社区向量作为所有负对象”。
- 同配图 args.homogeneous=True 实际选加和版及蒸馏：p_n=q_i·M_{g(i)}，d_n=q_i·sum_all(q)；p_g=sum_h B_gh K_gh，d_g=sum_h K_gh。每节点损失 −log[α p_n+(1−α)p_g]+log[α d_n+(1−α)d_g]。个体正项仅所属群体（区别论文式(9)邻接群体的求和表述），分母全节点（含自身）。个体正项均值 vs 分母总和，尺度并非相同；群体项在同社区共享，anchor 平均按社区规模间接加权。Cora α=.6、τ=.09、width1024、epochs15（实际 range+1）、k=10、kd_epochs500。
- 原图 adj_embed_add 为 ReLU(.05*x+mean_k A^k x)（k=0 单独处理）；蒸馏阶段固定训练好的 encoder embedding 和传播 target，用 SmoothL1 学两层 ReLU Distiller，而非原文 MSE/最终显式残差；最终 kd_embed 直接 Distiller 输出。非蒸馏路径直接传播 embedding；products 取末次传播。分别优化，不把蒸馏梯度当成前阶段对比梯度。
- 真实节点在核质量中确实分别贡献，但无传统同一节点跨视图正样本对及其他真实节点负样本的实例对比组织，因此不能作为严格合规底座。代码分区比率和模型宽度不直接读标签；扩展稿 D.3 提及按节点/类别数调整社区数、最优尺度为真实类别数数十倍，未知类别数条件下选参不能认证。实际一 encoder 后10划分线性头，验证准确率及loss联合选择时 final_test=max(acc_test,final_test)，存在 test 参与结果保留。冻结并不等价严格测试隔离。

## 作者证据
Table 1 同作者协议 StructComp→DKGCCL：Cora81.28→83.77、CiteSeer71.46→72.68、PubMed80.47→82.56、Photo92.62→93.86。附录 Table 6 全方法 vs 去图传播 vs 去蒸馏：Cora83.77/74.79/83.58，CiteSeer72.68/70.22/71.82，PubMed82.56/75.35/81.45，Photo93.86/89.33/93.77；Physics 去蒸馏96.14略高于全方法96.12。Figure 3 作者核消融支持个体核信息有价值，不能将全部提升归因于双粒度目标；图传播及蒸馏也贡献。未运行；不跨论文协议比较绝对水平。

## 可发展认识（不是新候选）
区别群体共享信息与成员独有判别信息：两粒度在同一个比较中共同决定关系，而非简单在节点 InfoNCE 外加一个群体 loss。保留这个组织思路，不照搬核分解、传播替代或蒸馏。此前仅称“社区负样本”的概括需细化：实际核分母可含真实个体贡献，但其任务仍不是传统节点级实例对比。与 DCMSL 双任务、FOSSIL 成员集合、TriCL 三粒度关系的区别值得后续调用；D001 约束不变。
