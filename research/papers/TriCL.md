# TriCL — I'm Me, We're Us, and I'm Us: Tri-directional Contrastive Learning on Hypergraphs

Dongjin Lee, Kijung Shin. AAAI 2023, 37(7), 8456–8464. [正式原文](https://ojs.aaai.org/index.php/AAAI/article/download/26019/25791)、[DOI](https://doi.org/10.1609/aaai.v37i7.26019)、[固定作者代码22ecbc2](https://github.com/wooner49/TriCL/tree/22ecbc2d9df59fd39cbc09d0f6dfa7d7f134a4c5)。W005-E R8。**完整核心机制已核（正式原文§3–4、Eq1–7、Fig1、Table2–3与公开主训练、编码、投影、损失和冻结评价代码）；未运行。** 原文截图索引2/3/6成功，5受网页验证限制，Table2以可读正文核查；复用[历史H²CL/TriCL对照](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/PHASE3_A_H2CL_MECHANISM_REVIEW_2026-11-26.md)。与[H²CL](H2CL.md)有实际代码继承关系。超图任务是邻近机制，不把共引Cora-C当Planetoid Cora或直接外推普通图。

## 端到端机制
输入真实超图关联H、节点属性X。一个超边e是可以包含多个节点的原生群体；一个节点可以属于多个群体，非互斥社区。原文§2比较gCooL，指出社区划分与原生重叠群体的信息组织不同。两视图独立mask原始关联及属性维度；共享hypergraph encoder由节点→群体及群体→节点两次聚合形成P、Q，式2/3默认按接收对象均值、独立W_E/W_V、PReLU；默认单层。节点和群体分别经独立的两层ELU投影头得Z/Y。
1. Eq4 节点级：同一真实节点跨视图正，另一视图中的所有其他真实节点作为负样本，双向平均（不含同侧负）。
2. Eq5 群体级：同一超边跨视图正，其他超边负，双向平均。
3. Eq6 成员级：原始H_ij=1为正，从一侧节点Z_i匹配另一侧群体Y_j；论文定义不包含该节点的群体、不属于该群体的节点分别为负，实际每个方向各随机一个，评分D为判别器。每个原始成员关系承担两个anchor角色、两种观察方向，区别把同组所有节点直接做多正。
4. Eq7 L=L_n+ω_g L_g+ω_m L_m，共同AdamW更新共享encoder、两个投影、判别器。群体任务经群体聚合影响成员，节点任务经群体→节点路径也影响群体表示，成员任务两端可微。最终冻结原始超图节点P，群体Q与投影不拼接读出；线性分类。

## 实际实现与新增辨析
固定[train.py](https://github.com/wooner49/TriCL/blob/22ecbc2d9df59fd39cbc09d0f6dfa7d7f134a4c5/train.py)、[models.py](https://github.com/wooner49/TriCL/blob/22ecbc2d9df59fd39cbc09d0f6dfa7d7f134a4c5/TriCL/models.py)、[layers.py](https://github.com/wooner49/TriCL/blob/22ecbc2d9df59fd39cbc09d0f6dfa7d7f134a4c5/TriCL/layers.py)、[evaluation.py](https://github.com/wooner49/TriCL/blob/22ecbc2d9df59fd39cbc09d0f6dfa7d7f134a4c5/TriCL/evaluation.py)：
- 模型添加每个真实节点的单成员自环超边，仅用于编码、输出群体向量时切除；node_mask算了但节点loss不使用，默认所有真实节点参加。群体任务只用双视图均存活的原超边交集。分批只切anchor行，默认num_negs=None全量跨视图分母；子采样可选randperm，但不严格排除与anchor为同一节点实例的候选。
- 成员正例由原始hyperedge_index按目标侧非空超边mask筛选并重编号，不是增强侧保留成员交集。因此某原关联被mask，只要另一视图目标群体未消失，仍可能为正。实际两组负分别全局随机置换节点/群体，再按成员索引取key。双线性判别+sigmoid后指数温度，两项二分类式NCE分别计算，再和/平均，跨视图两方向平均；不是按真实非成员显式采样。**负例仍可能为原始真实成员，甚至固定点**。对于某节点i、当前可用群体集E'，均匀置换下群体负仍是真实成员的边际概率为|{e∈E':i∈e}|/|E'|；节点置换负属于固定群体的边际概率为该原群体规模/N。置换下不同关系的采样非独立。此为静态分析，不是作者实测或新方法；也不说明成员正/负必须等价真实类别。成员任务有自己的负关系，不改变节点InfoNCE完整跨视图池。
- 固定epochs、默认5个预训练seed，每encoder 20个划分；原始图model.eval、evaluation detach、独立线性头固定轮数并计算train/val/test，未见默认test选择预训练checkpoint；完整外部选参未核。真标签及类别数仅用于评价/聚类，训练仅X/H。作者§4普通图基线使用超图clique expansion，不能将其结果视为同一普通图原始数据比较。

## 作者实验、研究价值
正式稿Table2 Cora-C/CiteSeer/DBLP：仅节点80.23/70.28/90.88；仅群体79.69/71.02/88.60；仅成员76.76/63.98/63.95；节点+群体81.45/71.38/90.94；完整81.57/72.02/91.12。全三项在7图中6图最佳，NTU2012仅节点+群体75.25略优完整75.23；成员项增量有些较小，不称普遍显著。Table3 TriCL-Sub随机k=2平均性能下降0.65%（作者定义平均相对下降），仅此任务和配方证据，非一般困难负无价值。作者数据是超图。与gCooL节点到互斥社区中心、DCMSL固定组均值对比、FOSSIL子图整体匹配的实际区别：成员作为独立跨类型关系对象、可以重叠，群体经encoder参与节点表示，三种实际比较职责共同训练。不把额外成员目标或超图构造直接当项目新方法；历史W004自身辅助近似收益及局部竞争反例仍需保留，发展时明确实际任务互补和严格同读出对照。无新增训练。
