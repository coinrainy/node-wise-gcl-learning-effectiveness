# M-Mix — Generating Hard Negatives via Multi-sample Mixing for Contrastive Learning
KDD 2022，DOI 10.1145/3534678.3539248。状态：完整核心原文和作者node主路径静态核查；论文与公开代码训练组织不同，其他数据集/GRACE适配入口和实验复现待核。2026-11-28 B-R3新增作者代码核查，继承W005历史R1/R2。
来源：[正式PDF](https://sherrylone.github.io/assets/KDD22_M-Mix.pdf) §3.2–3.3 Eq2、5–10，§4.1/4.4 Table2/7/8，截图索引3/4/5/7；[作者仓库固定版本](https://github.com/Sherrylone/m-mix/tree/f853f4845d3bde3f77c93e4afa6c7e503d9107ef)，node/model.py blob 9f3cf70779ac29c0e5943b56e0ee1e70b2d3c9f5，node/main.py blob 265fc1b3387320a52f5ae97d177daa0bf88cced3。未运行。历史[W005 R1](../W005_R1_NEGATIVE_GROUP_MIXING_2026-11-28.md)、[R2](../W005_R2_SHARED_COMPETITOR_TASKS_2026-11-28.md)。

## 学习问题与作者方法
作者希望以更少但具有挑战性的负对象改善对比学习。与随机双节点插值不同，M-Mix按当前表示相似度选多成员并决定系数；mo-mix使用原表示归一化点积的行softmax，并限制中心节点自身份额C（默认.2），mp-mix使用两组可学习线性变换计算相似度，以负平方距离的diversity目标促使两个变换后的同节点向量不同、降低自混合倾向。wp利用邻接关系限制候选，op无拓扑先验而用相似度阈值。原文系数式(7)和候选屏蔽后的归一细节有排版/解释边界，不据此补写源码。
输入A/X→两个观察（GRACE式删边/特征或MVGRL式扩散）→GNN节点表示Z^a,Z^b→混合节点表示hat Z^a→MLP g。Eq9以g(hat z_i^a)为query、另一视图原z_i^b为唯一正；同侧其他混合表示与跨侧其他真实节点为负，分母含原正。另一方向类似，Eq10加L_div。混合对象也作为query，不只是新增key；原文未要求同时额外保留一套完全未混合的原始身份loss。作者讨论可去独立非线性投影头，不能把混合后的MLP与普通两路projection混同。作者节点任务采用线性分类评价，§4.1说单层GCN、2000轮/early stopping、50次结果；具体协议和每次独立编码器训练须区分。

## 实际公开node路径（新增证据）
node/model.py中局部GCN与扩散GCN参数独立，各自处理原X。局部先线性投影及邻接聚合out，再以归一化to_q/out和to_k/out的点积算注意力；用adj>0掩码、softmax、0.1 dropout，to_v两层MLP作用于加权聚合结果，再PReLU；div_loss=mean squared distance(q,k)。扩散路仅线性传播/PReLU。模型forward返回h1（已混合）、h2、DIS跨路余弦矩阵与div_loss；图级摘要c_1计算但未进该目标，shuffled seq2亦未使用。node/main.py的实际loss为行/列两个N类CE平均减div_loss，默认projection=False且没有显式温度缩放。**没有Eq9的同侧其他混合key分区**；也没有额外原身份目标，跨路真实不同身份仍是负。混合已成为局部表示本身的一部分，联合更新两路及注意力；测试时局部注意力仍计算（dropout关），最终读(h1+h2).detach()，而不是训练时混合、推理去掉混合。这里应保留论文与代码两版，不把该路径称为原MVGRL节点—摘要BCE，也不能把节点分类表全部归为此版。
主脚本默认PubMed、batch4、连续10000节点子图切片、2000轮；与任意图上的全图训练不等价。node目录所见未包含main导入的dataset.py，数据装载/划分及其他适配入口未证可直接运行。标签/类别数虽被加载和计算，已读预训练CE仅使用批内身份，最终LogReg才用真标签。eval每次50个线性探针训练，返回max/mean/min；每10轮也计算test，最后加载最低预训练loss检查点。不能把50探针当50独立编码器，也不照搬历史test跟踪。未运行任何版本。

## 作者证据及独立评价
Table7 MVGRL、binary-mix、mo-mix-op、mo-mix-wp依次：Cora84.3/84.9/85.4/85.9，CiteSeer73.1/74.1/75.1/75.8，PubMed80.1/81.4/82.6/82.9。Table8 DBLP GRACE复现83.8、i-mix84.6、mp-mix w/o div85.2、mp-mix85.6。Table2原MVGRL Cora86.8、复现84.1、mp-mix85.9，不能把不同表协议的数字合成同一增益。原作者比较支持多成员与图先验，但未证明共同语义提取或新负对象独立收益。
可继承的学习方式：改变节点表示形成而非只加合成负，混合表示可以承担身份query/其他节点的key职责。与ProGCL额外负分母、ID-MixGCL软身份、HNGCL可学习共享负库、F的跨表示任务对照。历史W005群混合方案并无新实验；不能把多成员/邻接先验/注意力本身当创新。若发展，以普通GCL及同容量简单聚合、不同读出/任务的匹配控制判断具体价值，不默认沿用旧候选。