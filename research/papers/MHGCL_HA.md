# MHGCL-HA — Multi-head graph contrastive learning with hop augmentation for node classification
Zou, Wang, Meng, Gan, Guan, Leng. Pattern Recognition 170 (2026-02) 112055，DOI [10.1016/j.patcog.2025.112055](https://doi.org/10.1016/j.patcog.2025.112055)，[正式出版社预览](https://www.sciencedirect.com/science/article/pii/S0031320325007150)，[作者公开代码@bb86fc6c](https://github.com/MinhZou/MHGCL-HA/tree/bb86fc6cf17347f8540dfb54a2c611e2fad677ff)。**部分已核：出版社摘要、引言和方法开头；完整公开主代码、训练及冻结评价路径已核；正式全文和作者数值消融未取得（出版社403）**。未运行；不将代码路径等同论文每项实验。

## 真实完整训练流程（以固定公开代码为准）
作者主张以多跳传播形成不同观察，减少对原始输入图的随机扰动。下文区分论文主张与公开代码的实际实现。
- [train_mhgcl.py](https://github.com/MinhZou/MHGCL-HA/blob/bb86fc6cf17347f8540dfb54a2c611e2fad677ff/train_mhgcl.py)读原图A/X，所有正属性二值化。默认adj_type0通过[unigencoder.py](https://github.com/MinhZou/MHGCL-HA/blob/bb86fc6cf17347f8540dfb54a2c611e2fad677ff/unigencoder.py)把边转换为二元超边、加单点超边、固定关联矩阵归一后P_v^T P_v生成传播算子；其他配置可使用带自环邻接或对称归一邻接。实际默认转dense，不把复杂度或无图结构改变的作者宣传直接当代码事实。
- [mhgcl.py](https://github.com/MinhZou/MHGCL-HA/blob/bb86fc6cf17347f8540dfb54a2c611e2fad677ff/mhgcl.py)：MV(hop)单线性层X→h*d，ELU/dropout，按头切块，各自用P^(i+1)传播并ELU/dropout，输出每个H_i。权重矩阵块可视作不同参数，不是attention头，不保证学习不同语义；各头共享同一原始输入。2V(hop_2v，默认)只输出2d线性维度，两块：第一块做一次P传播，第二块先做两跳传播，随后递推P、ELU/dropout直至指定末跳；保留首、末结果，**num_heads控制传播范围，并非默认真的输出num_heads个不同表示**。例如默认Cora num_heads=8、hidden32，2V最终拼接64维，不是256维。中间结果不是独立比较对象；非线性/随机dropout使末块并非简单线性P^8X。
- [loss.py](https://github.com/MinhZou/MHGCL-HA/blob/bb86fc6cf17347f8540dfb54a2c611e2fad677ff/loss.py)：实际节点目标GRACE式双向semi_loss，同ID跨头正、其他实际节点同/跨头负、去同侧自身；归一余弦，无单独投影头。默认loss_type2以首头与每个其余头配对求均值，即star型比较；2V只一项两端头对比。其他loss_type0/1/20/30/3是可选配对，不能将原文摘要MV“all views”推定为代码默认所有无序头对两两比较；nei_con_loss存在但默认train路径未调用，不能说实际以邻居多正。所有参数同一Adam由该多头身份目标更新。它改变观察/表示及任务连接，而不是为每个头设置不同语义正负规则。
- 预训练用model.train前向、节点对比、Adam更新；每epoch eval模式重新计算无dropout训练损失，取最小自监督损失checkpoint，100轮不改善则停；固定读取该模型所有输出head并拼接、detach，不再加融合训练。实际优化目标与最终读出相关但不等价于直接训练拼接表示。训练脚本读取标签及n_classes但MHGCL初始化、传播和loss不使用这些字段；下游20个随机划分1/2/3/4/20每类标签。20-shot验证选C，其他无验证用默认LogReg；不是少样本episode或全程端到端监督。训练仅一个encoder seed默认1，20个划分不等于20独立encoder训练。配置按数据集硬编码，论文全局超参选取过程待核。公开代码未运行，未验证所有分支/设备兼容。
## 证据与可发展认识
正式预览报告了Cora、CiteSeer、PubMed、Coauthor-CS和Amazon Photo上的少标签分类结果，并讨论MV/2V及多头对比；未取得正式表格和消融数字，不补写猜测值。AdNGCL v2中的MHGCL-HA数值来自其他论文的横向比较，不能冒充MHGCL-HA自身作者表格。本项目尚无MHGCL-HA复现实验。
与F1 Sp2GCL不同：两路来自同一X的不同传播范围而非空间/纯结构谱来源；与FB-GCL不同：所有实际配对均以相同节点身份为正，不设置各路独有关系任务，也不直接优化拼接；与ASPECT不同：固定拼接而非按当前通道代价决定各节点融合。可继承多种表示之间的真实节点竞争和配对组织作为成熟方式；不能把多头数量、更多传播步数、拼接维度或多个相同NCE称作已证互补学习。默认2V及简单同容量/读出、单路对比、星形与全配对的匹配预算比较是自然参照。对本项目而言，增强和传播形式本身不构成方法贡献；需要说明它们如何改变节点比较目标及最终冻结表示。是否保留或改变基础身份负目标，应由完整方法设计和研究依据决定。无标签预训练和冻结节点表示评价约束仍然适用。

## 补充核查：正式发表身份与前序关系证据边界（2026-11-30）

ScienceDirect正式页面确认该文发表于*Pattern Recognition*，Volume 170 (2026), Article 112055，DOI 10.1016/j.patcog.2025.112055。正式摘要强调hop augmentation、多头输出空间中的多视图，以及少标签节点分类。

但当前可访问正式正文片段未包含完整Related Work，故不能仅凭其采用多跳表示就断言直接继承LCN、Sp2GCL或其他多视图GCL方法。当前前序关系只能作以下保守判断：
- 它属于GRACE式节点实例对比与多视图增强的研究脉络；
- 论文作者将hop augmentation定位为新的表示/视图生成方式，避免直接扰动原始特征和边；
- 公开代码默认2V路径只输出首、末两种hop表示，并以同一节点跨头为正、其他真实节点为负；不是每个hop都承担独立语义任务；
- 其最终表示拼接不同输出头，训练中的多头身份对比与最终拼接读出需要分开分析。

**未解决：** 正式全文的Related Work、完整方法公式和消融仍未取得；不将LCN、Sp2GCL或其他多层GCL标为直接前序。公开代码静态路径已记录，但未运行。
