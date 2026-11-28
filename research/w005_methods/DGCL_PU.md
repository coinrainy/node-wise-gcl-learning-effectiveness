# DGCL-PU：Debiased graph contrastive learning based on positive and unlabeled learning
## 来源及范围
Zhiqiang Li, Jie Wang, Jiye Liang, International Journal of Machine Learning and Cybernetics 15:2527–2538 (2024；2023在线)。[DOI](https://doi.org/10.1007/s13042-023-02046-7)，[大学作者全文](https://cicip.sxu.edu.cn/docs/2025-03/61ca6ef5520b42009a6a2ba18673975d.pdf)。本轮新纳入，核 Fig1、§3.2 Eq3–14、Algorithm1、§4.2–4.8 Table2/Fig3（正文与页图）。未确认公开官方代码。方法主要机制已核，严格任务合规待核。
## 问题与完整框架
作者认为仅按增强视图相似度选难负不能区分潜在同类。保留随机删边和特征掩蔽、共享两层GCN、投影与对称节点实例对比。与 ProGCL 的当前表示 BMM 相比，作者先在原始视图进行 K-means（Algorithm1 显示在训练循环之前只做一次），把 anchor 所在伪簇的节点当作已知正关系、其他簇作为未标注候选，逐簇使用 PU SVM 概率估计器得到负倾向 e=1−p(y=1|x)。这个标记服务于负度量估计，不等于对比损失增加跨节点正例。在线增强视图计算 anchor 与其它节点的余弦相似度 s；与原视图倾向融合、归一化再赋给真实负对象。对比目标优化编码器，Algorithm1 输出 f(X,A)，即原图 H。
## 具体目标与更新
Eq7–9 采用只有真正正例才被标记及 SCAR（正例随机标记）假设；伪簇可能错误或选择有偏，不能据此声称 e 是真实同类后验。Eq10 是按伪簇产生二元标记。Eq12：m_ik=[αe_ik+(1−α)s_ik]/[(1/(N−1))sum_(k≠i)(αe_ik+(1−α)s_ik)]。Eq13–14 将 m 乘于真实同/跨视图异节点的指数项，身份正项不变，双向平均优化。页图确认第二个负分区是 intra-view。e 预计算，s/m 随训练变化。代码缺失，未确定 m 是否 detach；公式未明确所有负余弦情况下的非负处理及分母接近零的保护，不能补造。即便 m 非负且行均值为1，也不等于维持指数负总质量；这与 R1/R2 的实际竞争作用分析相符。对固定权重，负 logit 梯度为 m_j exp(l_j)/(exp(l_pos)+sum_k m_k exp(l_k))；若权重可微则还存在相应导数。
## 作者实验与合规边界
Table2 ACC：GCA 在 Cora/CiteSeer/PubMed/Computers/Photo 为84.1/72.5/86.8/87.5/92.2%，ProGCL 为83.7/72.7/85.9/88.1/93.2%，DGCL-PU 为85.7/73.5/87.7/88.3/93.3%。Fig3 比较原图计算倾向、增强表示后计算倾向和去掉倾向的版本，作者报告完整方案更优；不是本项目实验。作者用 learned embeddings 与 logistic regression 分类，Algorithm1 输出 H；未核严格冻结脚本及独立 encoder 种子。§4.2 提及20% labeled samples in the labeled data set；与前文伪标记构造相容但指称不够清晰，是否真实标签、K 选择是否依赖真实类数尚未确认。不能认证为满足本项目硬约束的方法。
## 可复用认识
原图预计算负倾向与训练中的实际难度是两个不同量，保留真实负样本的角色、改变其作用。相比 GDCL 的伪簇硬排除，DGCL-PU 将簇信息用于学习倾向；相比 IFL 的额外匹配，直接重分配负分母。对 B 是直接方法资产，但不将重统计推导/PU 算法设为研究默认方向。未来只在实际需要时补实现、标签/类数边界及公平对照，不声称新颖性或项目增益。
