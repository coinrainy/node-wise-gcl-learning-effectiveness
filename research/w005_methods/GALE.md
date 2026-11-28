# GALE — Equivalence is All: A Unified View for Self-supervised Graph Learning

## 来源
ICML 2025，[PMLR 267](https://proceedings.mlr.press/v267/wang25ez.html)，[可读论文PDF](https://openreview.net/pdf?id=ZAlII9wL5i)，[固定官方实现 b2fd32bf](https://github.com/fulowl/GALE/tree/b2fd32bf2a10261fda47c98af6cec50ba1a5736d)。B-R7读论文核心定义、Eq4–6及§8、Table6/8，正式网页确认发表，截图验证受阻但正文可读；核Run_Net.py、utils/loss.py及评价路径。不运行。

## 学习思想与完整节点级实现
用结构等价及属性等价决定应该对齐的对象，而非把数据增强后的同一实例作为唯一正。结构等价为图自同构orbit；近似方案PageRank相等并不是自同构等价的充要条件。原始属性距离阈值在非零epsilon下不必传递，不能把所有阈值邻近关系叫严格等价。正关系取两条件交集，其余节点对作负。论文主推单原图GNN与带符号内积比较，后续softplus版本调整直接线性目标；并非一个标准InfoNCE。
- Run_Net.py的add_pr_orbit以pynauty.autgrp取得无向图orbits，同时计算PageRank（damp .85）。实际loss调用use_pr=False，用orbit标签相等（差<1e-12）及原始归一X欧氏距离<1e-8的交集，包括自身；负是补集。关系固定，代码每epoch重新计算固定关系掩码，不是在线正负反馈。
- 原图单个两层256 GCN，PReLU，Adam .001，5000轮；原始H直接进入loss，无实际投影。S=H H^T。Epos=sum(log2-softplus(-S*pos))/num_pos；Eneg=sum(softplus(S*neg)-log2)/num_neg；L=Eneg-Epos。两项按各自关系总数归一；不是逐anchor归一化，也没有负之间softmax共享分母。真实异节点中非等价者持续承担负向判别，可能含同类节点。自项内积和正负数量不均衡是应检查的真实目标性质。
- 预训练读取A/X/结构等价，不见真实标签/类数进入优化。原图H冻结detach后LR，10/10/80随机split；代码每5epoch重新评价，probe validation选对应test。不能认证发表表格的encoder选择协议和精确epsilon/实际正对比例。

## 证据与边界
论文Table6（作者协议）GRACE Cora/CiteSeer/PubMed 81.88/71.13/80.88，GALE 85.36/74.58/85.06，GALE-APR 85.14/75.35/84.57；Table8 union 77.21/64.37/83.22，intersection为主方案结果。不是本项目复现；交并集改变正负数量与任务，作者消融不等于数量匹配下孤立机制因果。结构属性等价也不等于语义同类。
## 可发展认识
GALE保留真实异节点对的负向约束，但不是双视图身份竞争；不能无条件认作本项目直接底座，也不以没有augmentation排除其研究价值。与FD4GCL、WLGCL不同证据组合的对象利用、NeRS/SGCL独立关系目标以及RELGCL真实集合任务具有实质联系。可考虑原本节点负竞争与额外关系判别要求的自然配合，不预设组合。关键是哪个节点对、何种关系、什么比较任务，以及对冻结H形成的实际影响，而不只更换结构相似分数。
