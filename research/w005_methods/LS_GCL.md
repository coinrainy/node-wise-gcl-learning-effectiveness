# LS-GCL — Local Structure-aware Graph Contrastive Representation Learning
Kai Yang, Yuan Liu, Zijuan Zhao, Peijin Ding, Wenqian Zhao. Neural Networks 172 (2024) 106083, [DOI](https://doi.org/10.1016/j.neunet.2023.12.037)、[正式出版预览](https://www.sciencedirect.com/science/article/abs/pii/S089360802300744X)、[arXiv v1 2308.03271](https://arxiv.org/pdf/2308.03271)。W005-E R5。**部分已核：预印本核心机制、公式及作者消融已核；正式全文、实际训练代码、优化符号与最终冻结读出待核。** 复用[历史GL-GCL及LS-GCL研究§6](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/PHASE3_A_GLGCL_MECHANISM_REVIEW_2026-11-26.md)，本轮补核v1截图6、7、15页、正文及与[SUBG-CON](SUBG_CON.md)的直接比较；作者声明[代码库](https://github.com/LibertyAL/LS-GCL)再次404。正式版摘要六图、v1五图，不混合。未训练。
## 论文学习目的及完整组织（v1）
作者希望在中心节点区域结构学习基础上，同时保留完整原图的节点信息。PPR排序构造每个节点top-K（实验20）诱导子图；原图与各子图使用共享GNN编码体系（Eq4–7），获得全图编码后的节点向量g_i、独立局部子图编码后取中心l_i、该子图所有编码成员均值s_i。全图级节点是一个节点向量，不是整图pooling，也不代表无限跳全局信息。原图与子图编码可不同，群体不必为互斥分区或真实类。三个任务两两比较：
- L_NS: (l_i,s_i)正，对(l_i,s_j)负；
- L_NG: (l_i,g_i)正，对(l_i,g_j)负；
- L_SG: (g_i,s_i)正，对(g_i,s_j)负。
j为其他节点索引，g_j为真实异节点向量，另两项是群体摘要负；不是三项传统全图InfoNCE，也不是三个独立编码器。总损失三项均值、Adam共同更新共享GNN，Alg1返回encoder。若无detach，mean摘要梯度均分成员、三项共同影响两种编码路径；原文未明确梯度截断/最终三种表示如何选择融合，不能根据训练多对象直接认定最终拼接或冻结全图H。
## 公式与评价边界
v1 Eq8–10截图确认为max(σ(pos)-σ(neg)+margin,0)，若按最小化会压低正相对负，方向与通常margin ranking相反；正文说最大化共同信息但未给明确实际执行方向，不能擅自改写为已核作者实现。SUBG-CON原文也有符号疑点，但其实际MarginRankingLoss已核方向正确；不能据此替LS-GCL推断代码。v1不显示预训练真实类别数，K=20为子图规模；有真实异节点负（L_NG）但是否满足本项目传统实例目标需结合真实实现。§3.4说每类20标签fine-tune embeddings，冻结encoder、分类器类型、最终读出和验证/测试选择未确认；不能宣称严格冻结线性分类。链接预测为下游，非预训练核心预测。
## 作者实验
v1 Table2 SUBG-CON/LS-GCL（作者协议，十次）：Cora83.5±.5/84.4±.4、CiteSeer72.7±.6/73.0±.3、PubMed79.9±.4/81.5±.6、Cora_ML84.3±.1/86.9±.5、DBLP80.3±.5/80.9±.4；不是SUBG-CON原论文结果或项目复现。Table5 K-hop/K-RW/K-rank：Cora79.4/79.1/84.4、CiteSeer71.2/71.1/73.0、PubMed78.5/80.2/81.5。Fig4三项联合优于单独L_NG或L_NS，但缺逐项消融及完整评价实现，不证明三项各自独立贡献。Fig3规模>20趋平，非普适最优K。
## 与成熟方法的联系及发展
SUBG-CON已有PPR子图与中心—摘要对比；LS-GCL作者明确与其对照，增加全图中的同节点和全图—局部摘要关系，而不是仅修改聚类或pooling。GL-GCL（2025，同一共同作者）公开预览进一步加入KNN补结构、两图层级及四类对比对象，但未核完整原文，参见历史主报告，不说已确认直接代码继承。可继承完整多对象比较组织，特别是局部学习作用于最终全局节点表示的共享路径、不同粒度之间配合。不能把更多目标本身当贡献，不以改传播/增强为主；结合历史H/Z及成员辅助反例，在未来实际方法中明确保留的其他真实节点负样本、读出和简单对照。无新实验或选题。
