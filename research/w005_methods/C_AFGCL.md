# C-AFGCL — Graph contrastive learning with multiple information fusion

## 身份与证据
Xiaobao Wang, Jun Yang, Zhiqiang Wang, Dongxiao He, Jitao Zhao, Yuxiao Huang, Di Jin. Expert Systems with Applications 268 (2025), Article 126129, DOI [10.1016/j.eswa.2024.126129](https://doi.org/10.1016/j.eswa.2024.126129)，[ScienceDirect正式出版页面](https://www.sciencedirect.com/science/article/pii/S0957417424029968)。F-R17，2026-11-28；旧C1-?线索及F-R10题录/摘要已存在，本轮补充正式出版方摘要、引言、框架概述、实验设置及结论索引片段，**不是首次发现**。ScienceDirect全文访问403；本轮未取得可读完整方法公式、作者算法代码或数值表，GitHub题名/作者定向检索未找到可确认官方代码。**证据状态：部分已核；不能将以下描述冒充完整方法复现。**

## 作者提出的完整框架意图
作者把传统GCL的信息损失分成三类：随机增强可能损失拓扑；仅用一阶邻居可能忽略高阶/全局关系；节点过度分享给正邻居可能损失自身信息。对应设计三个分支：
1. **基础局部对比**：两层GCN（论文Preliminaries给出的encoder）生成节点表示；以anchor的一阶邻居为正样本、其他节点为负样本，采用作者称为instance-discriminative的InfoNCE类目标。它直接保留真实其他节点作为负候选，但正关系不是GRACE的同ID跨视图，而是图中一阶邻居。出版页面没有暴露分母索引、正负排除规则及是否同时包含同ID正，故不补写标准公式。
2. **全局信息补全**：作者指出只把一阶邻居作为正样本会遗漏高阶关系，因此引入global propagation matrix进行信息传播和聚合。引言明确说前两个分支均使用instance-discriminative loss（如InfoNCE等），因此可确认它不是只有一个局部目标再简单加一层传播；但传播矩阵怎样构造、正负候选对象、loss公式、是否与基础分支共用投影/参数、梯度如何进入encoder，当前可读资料没有给出。
3. **节点自身信息补全**：作者称前两项对比任务强调anchor与一阶/高阶邻居的关系，可能损失节点自身信息，因此加入attribute reconstruction branch恢复节点属性。它是第三个不同学习目标，不是第三种已确认的对比损失。decoder、重建目标/损失、重建分支是否与主encoder完全共享梯度、训练权重和更新顺序均未核实。
作者将三分支概括为local / global / node-own information preservation。出版页面Preliminaries指定两层GCN；Overview片段说明先编码节点再进入三分支。分支参数、投影、完整联合损失和最终读出未取得，不假定三项只是简单加权和。

## 作者实验及任务适配边界
正式摘要称六个数据集：Cora、Citeseer、PubMed、Coauthor CS、Amazon Photo、Amazon Computers；作者报告平均节点分类结果较GRACE（增强类最佳基线）高1.05个百分点、较AFGRL（无增强类最佳基线）高1.06个百分点，并声称超过所比较网络上的监督方法。该数据是作者摘要级聚合结果，当前未获得表格逐数据值、标准差、训练种子、消融或具体分类协议；不能据此认定每个数据集都胜出，也不能确认冻结线性评价。
- **真实节点负样本**：作者明确称其他节点直接作为负样本；基础局部任务保留真实节点竞争。但全局分支的实际负池、两个分支是否共享同一负池及训练中是否始终保留普通身份负，仍未知。
- **正样本语义**：一阶邻居为正，与同ID正样本不同。对于同配属性图，这可能利用邻居同类倾向，但不是自动保证；不能把其结果等同标准身份InfoNCE。
- **标签/类别数**：论文称self-supervised，摘要/引言没有显示真实标签参与预训练；完整代码和社区/传播构造不可见，真实类数是否被任何超参使用仍待核。
- **重建边界**：节点属性重建是明确的辅助分支，不应把它忽略后称为纯对比多任务框架。它不是仅凭标题就能归为mask-reconstruction；当前可读内容只称attribute reconstruction，没有确认输入是否先mask、重建全部或部分属性。
- **冻结线性及测试隔离**：未核实。论文报告node classification不能替代冻结encoder+linear probe及val/test隔离证据。

## 与其他直接GCL方法的真实差别
- 与MUSE（E分支主文档）不同：MUSE的自身属性、邻域结构及融合表示都使用同ID正/真实异节点负的节点InfoNCE；C-AFGCL的基础正对象明确改成一阶邻居，并增加高阶传播分支与属性重建。
- 与ASP2023/AMPGCL不同：后者多个对比目标主要是不同表示之间的同ID节点比较，真实异节点负保留；C-AFGCL按local/global/self-information分工，正关系和辅助任务都发生变化。
- 与Str-GCL不同：Str-GCL有主身份InfoNCE、辅助表示自对比和矩匹配；C-AFGCL的节点自信息分支是属性重建，而不是已确认的辅助节点InfoNCE。
- 与MHGCL-HA不同：MHGCL-HA作者代码默认把同一个身份InfoNCE施加于多跳表示对，属于多视图/多表示下的同任务比较；C-AFGCL明确提出不同信息职责分支。
C-AFGCL是值得保留的直接节点级GCL多任务先例，尤其说明真实节点负可以与邻居正、全局关系补全及自身信息辅助共同出现；但它的完整任务权重、实际负池、重建路径及最终分类证据尚不足，当前不作为可直接移植的完整合规基线，也不以属性重建作为本项目主线。未运行、未复现、未设计新方法。
