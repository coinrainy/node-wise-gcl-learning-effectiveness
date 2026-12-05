# DGD — When decoupled GCN meets group discrimination: A special graph contrastive learning framework

Yinjie Gao, Yaxin Sun, Shan Jin, Dawei Zhang, Jinli Cao, Zhonglong Zheng. Neurocomputing 2024, Article 127952. [DOI](https://doi.org/10.1016/j.neucom.2024.127952)、[出版社摘要与引言预览](https://www.sciencedirect.com/science/article/abs/pii/S0925231224007239)。E14-M2。**部分核查：出版摘要、引言及方法章节结构片段可读；完整方法公式、实验表、附录及可确认作者代码未取得。** 不把摘要级信息冒充完整实现/作者复现。

## 已确认的学习组织
作者明确继承NeurIPS2022 GGD的Group Discrimination范式，认为pairwise节点正负比较计算较重。DGD将消息传递与特征变换解耦：用单层MLP作为特征encoder，结合多个hop的message-passing views；以partial corruption构造难度可变的负向group；再用一组可学习参数聚合节点表示，并通过BCE区分正、负组。作者声称在Cora、CiteSeer、PubMed、Amazon Computers/Photo、ogbn-arxiv、ogbn-products等节点分类数据上提升精度、降低时间和内存。
**目前无法确认** partial corruption的具体节点/边操作、不同hop view如何组合、可学习聚合的精确公式和维度、是否在线更新、每个节点/群体的实际loss、最终冻结读出与选参隔离。摘要称其替代pairwise comparison，故没有证据表明传统真实异节点负样本仍保留；不能将其标为符合本项目的直接方法。论文的“negative samples”目前只确认是为Group Discrimination生成的负组，不能擅自解释成原图其他真实节点。
## 与GGD的关系
GGD用原图样本组与节点特征置换腐化组做BCE；DGD声称改为部分腐化、多个hop message passing视图和可学习聚合，意在调节正负组判别难度并提升结构信息利用。两者的group仍是原始/腐化样本来源组，而不是已验证的语义社区或成员集合。需要完整原文/代码才能进一步判断其是否形成更有意义的成员关系学习任务。
## 本项目适配
这是值得记录的节点级自监督相邻工作，但当前证据不支持把它作为多成员语义学习方法或保留传统节点负样本的底座。它更适合帮助区分“group discrimination”与“semantic group/member contrast”，并作为未来检验多hop/负组构造思路的邻近参照。未运行代码、未复现、无新训练。
