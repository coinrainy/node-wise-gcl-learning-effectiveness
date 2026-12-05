# GCL-GT — A Graph Contrastive Learning Algorithm Integrating Graph Transformer

Dongming Chen, Ruiguo Hu, Tianqi Du, Dongqi Wang. CECNet 2025论文集（2026-06-16在线），[DOI](https://doi.org/10.3233/FAIA251521)、[全文](https://journals.sagepub.com/doi/full/10.3233/FAIA251521)。W005-B R9，2026-11-28。**部分已核：全文框架/损失意图、作者表2/3；准确目标、完整实现与评估未证。** 作为SUGRL相关局部/全局多参照的直接后续邻近方式，不声称论文直接继承SUGRL或为成熟可复现底座。未定位可确认官方源码。

## 学习方式与边界
原始X经MLP形成anchor H，简化Transformer全局聚合与GCN结构特征经权重β线性融合成全局结构正H+（Eq3）；Fig1图注称concat，与公式加权和有差异。另一局部正从一阶邻居以反log(degree+1)概率有放回采样形成，实际采样数量/聚合公式未详。§3.2称无直接连接的节点为负，摘要称行置换，不确认二者确切结合。目标采用局部/全局两个triplet及额外边界L_p，实际非邻接真实异节点负的文字机制有证据。Eq5印作max(sim(anchor,pos)−sim(anchor,neg)+ψ)，没有明确0及sim为距离还是相似度；网页Eq6重复Eq5，未展示额外边界/总目标公式。不能假设与SUGRL上界等价、相同负池或特定梯度。编码参数共享细节、最终冻结读出（称H+最终输出）、具体线性分类训练/选参/种子、类数独立性均未核。
Table2 Cora/CiteSeer/PubMed/Photo/Computers 84.1/73.5/82.3/93.0/89.1；Table3完整L_G+L_L+L_p Cora/PubMed/Photo/Computers 84.1/85.6/92.3/88.1，两目标81.7/84.9/91.5/87.3。主表与消融完整值不一致，未说明协议差异，不合并为可归因增益；无作者源码、严格冻结与测试隔离认证。
## 可继承认识
全局/局部学习参照不同，可以使同一真实负承担不同比较要求；原文目标不足以证明负之间真正互补。仅作为同类研究脉络和证据缺口，不把Transformer或margin视为新颖性，不从此强行设计新候选。SUGRL、GraphECL、C2F等更充分证据优先。