# MEDC — Community-Enhanced Contrastive Siamese Networks for Graph Representation Learning

Yafang Li, Wenbo Wang, Guixiang Ma, Baokai Zu. KSEM 2023, LNCS 14117, pp.300–314. [DOI](https://doi.org/10.1007/978-3-031-40283-8_26)、[Springer正式章节页](https://link.springer.com/chapter/10.1007/978-3-031-40283-8_26)。E14-M3。**仅正式出版摘要及参考文献表可读，正文付费；未取得代码。** 这是普通图节点表示学习的社区引导样本选择邻近候选，当前机制证据不足。

## 已确认的摘要机制
作者提出MEDC（Community-enhanced Contrastive Siamese Networks），Siamese网络对比原图两个增强视图中的节点表示；加入deep clustering layer，利用模型感知的潜在community structure指导positive/negative node sample selection。作者在三个真实数据集上进行实验。
Springer正式摘要的英文描述“minimizing the similarity of positive sample nodes and negative sample nodes”语义有歧义，不能据此断言优化方向或确切损失。全文未读，以下问题均待核：
- deep clustering layer的分配、community数量是否由真实类数指定、是否交替/联合更新；
- 正/负节点如何根据community membership确定，是否包含所有真实异节点、是否把潜在同群异ID节点从负池移除；
- 是否有独立community-level loss，还是只用于样本选择；
- 预训练是否完全无标签、最终冻结读出及三个数据集名称；
- 作者是否提供匹配的node-only/无community消融与官方代码。
## 与已研究方法的关系
MEDC参考文献明确引用MERIT（Jin et al., 2021），所以可视为Siamese节点GCL与社区引导正负样本选择的直接交叉线索；与GGD/DGD的原图/腐化来源组判别不同，MEDC摘要明确谈node samples和community-guided selection。但尚不能说它学习多个真实成员之间的集合关系或群体间对比。后续需先获得全文，再决定归入群体形成A/E还是多成员关系B/C；不以摘要替代机制覆盖。
