# W005-F R27 — 节点身份任务与群体级判别任务的共同组织

日期：2026-11-28  
状态：**部分完成**。新增SCGAT（2026）部分证据方法资产；复用E分支IGCL-CS、gCooL、DPCAC、GraphAD-CMCL、CCCL等完整主文档；重新核查cMLPs完整论文；补充IGCL-CS作者代码EMA更新方向问题。未进入方法构思、整体综合、选题或实验。

## 1. 本轮研究目标

R27承接R26，重点拓展：在同一节点级GCL中，节点身份比较与局部/群体/全局对象比较是否承担不同判别职责，以及这些目标如何共同影响最终节点表示。

本轮尤其区分：
- 节点—节点真实负样本竞争；
- 节点—群体中心成员一致性；
- 群体—群体竞争或邻接关系；
- 节点—全图/社区图跨层对比；
- 只有名称上叫node-level/global-level、但实际是shuffle惩罚或监督分类的目标。

不能仅凭论文同时出现node、community、global几个词就称为多任务GCL；需要查明每个目标的anchor、positive、negative、分母、共享参数与最终读出。

## 2. 新增方法资产：SCGAT（2026）

[SCGAT单篇文档](w005_methods/SCGAT_2026.md)。

**论文：** Pratibha Joshi et al., *SCGAT: A self-supervised contrastive graph attention framework for community detection in attributed networks*, Chaos, Solitons & Fractals 208 (2026), 118293. [DOI](https://doi.org/10.1016/j.chaos.2026.118293) · [出版社预览](https://www.sciencedirect.com/science/article/pii/S0960077926004340)。

当前证据为出版社摘要、Highlights、引言、框架说明及实验摘要；完整公式和可确认作者代码未取得。

### 2.1 作者描述的完整学习组织

1. 同一原图构造ICP和ICD两个观察，拓扑固定，分别使用轻度和较强特征dropout。
2. 两个观察分别经过两层GAT，生成归一化节点表示。
3. ICP表示经K-means获得社区分配和中心。
4. 联合三个组件：
   - ICP/ICD同一节点的InfoNCE一致性；
   - ICD节点表示与ICP社区中心之间的cross-entropy对齐；
   - 强调高degree hub一致性的role-aware regularizer。
5. 每个epoch重新采样两种观察；最终对学习到的节点表示再次K-means获得社区。

这里有两个明确不同的对象：节点跨观察身份，以及节点对所属社区中心的对齐。第三项是角色加权/正则，不能仅凭摘要称为独立的社区对比任务。

### 2.2 项目边界

- 作者将方法描述为不使用社区标签的self-supervised learning。
- K-means中心数如何确定没有在当前可读预览中说明，真实类别数依赖尚不能排除。
- InfoNCE被明确提及，但负样本分母和候选池未公开核实；不能据此认证其保留传统其他真实节点负样本。
- 最终任务是community detection，报告ACC/NMI/ARI/F1；不是冻结节点表示+线性分类。
- 未找到可确认作者代码。

**判断：** SCGAT是本轮新发现的C3/C4邻近方法。它提供“节点身份一致性+节点到群体中心对齐”的联合组织案例，概念上比只替换节点负样本的群体方法更接近我们的关注，但类数、负池和冻结读出都未过核查，不能算项目合规直接方法。

## 3. 重要跨分支复用：IGCL-CS（UAI 2025）

IGCL-CS已在E分支完整建档，本轮不重复建文档，复用[E分支主文档](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/IGCL_CS.md)。本轮重新阅读正式全文§3 Eq3–7/Algorithm 1及作者中型同配图代码，新增一项重要代码核查，已补回E分支主文档。

### 3.1 它如何组织节点与群体

- 用METIS对原图拓扑做固定互斥分区。
- 群体数由partition ratio×节点数决定，而不是真实类别数。作者Cora配置ratio=.02，约54个群体，真实类别数为7。
- 归一化分区矩阵P将节点映射到唯一群体；P^T聚合成员表示形成群体centroid。
- 由P^T A P构造群体粗图，描述群体之间的连接。

### 3.2 实际对比对象

- 正向：每个节点的target表示与所属群体centroid相似，随后按成员权重聚合成群体级正分数。
- 群体关系：相邻群体centroid的相似性被加入正向项。
- 负向：不同群体centroid之间进行uniformity/竞争。

因此，它用**群体中心作为比较和负向竞争单位**，而不是保留所有其他真实节点embedding作为负样本。节点与群体共同出现于同一个目标中，但没有传统node-node negative pool。

### 3.3 公开实现新增问题

- 论文Algorithm 1要求target encoder通过EMA跟随online PCN encoder。
- 代码将target encoder设置为requires_grad=False，但update_moving_average()实际把online encoder参数向target初始参数做EMA；target encoder本身没有被更新。这与论文所述EMA方向相反。
- 代码loss存在已有文档记录的广播差异：论文按相邻群体集合构造Eq.7，代码的(m,1)与(m,)广播产生(m,m)项，并对所有群体索引平均。
- coarse_g从带自环的图计算，代码未显式清除群体邻接对角项。
- 公开分类脚本跨多个validation合格轮次按test accuracy取最大，存在测试集参与轮次选择的问题。

完整细节和代码行路径已补充到E分支IGCL_CS.md的“R27跨方向补充核查”小节。代码静态检查，未运行。

**判断：** IGCL-CS展示了不依赖真实类别数的群体级竞争，但其代价是用群体负样本替代传统节点负样本。它是有价值的群体级对比参照，不符合本项目保留节点负样本的要求。

## 4. cMLPs：三种粒度的对比目标，但不是无监督GCL预训练

复用F-R13既有筛查，不新建重复论文文档。本轮重新检查Scientific Reports 2025正式全文，补充更精确的任务解释。

**论文：** Qi Bao et al., *Multi-grained contrastive-learning driven MLPs for node classification*, Scientific Reports 15 (2025), 35156. [DOI](https://doi.org/10.1038/s41598-025-19189-y) · [全文PDF](https://www.nature.com/articles/s41598-025-19189-y.pdf)。

作者用两层MLP而非GNN，将图结构信息通过三个对比正则项引入节点分类：

1. **Edge-level：** 用r-hop邻居关系作为正向权重，分母在batch候选节点中计算；这是局部图关系约束。
2. **Feature-level：** 对同一MLP隐藏表示使用不同dropout，最小化两次表示的Frobenius距离；没有独立负样本池。
3. **Node-level：** 对节点顺序shuffle，最小化原始与shuffle表示的相似度；作者区分inter-class和intra-class shuffle，后者需要真实类别信息。

最终目标是：

\[
L=L_{CE}+\alpha L_{edge}+\beta L_{feature}+\gamma L_{node}.
\]

因此：
- 三种目标共享同一个MLP，确实共同塑造节点表示；
- edge-level提供局部关系，feature-level稳定同节点表示，node-level通过shuffle控制节点间差异；
- 但整体训练明确包含真实标签交叉熵，node-level shuffle还使用类内/类间概念；
- node-level项不是标准全库node-node InfoNCE，也不是node-global summary对比。

**判断：** cMLPs是多粒度目标协同的监督邻近方法，不是项目所需的无监督预训练方法。它提醒我们“不同粒度”必须按真实比较对象判断，不能把node-level shuffle直接称为全局对比任务。

## 5. 已有跨层级方法复用与筛查

不重复建立E分支已有方法资产：

- **gCooL（E资产）：** 保留节点身份InfoNCE和其他真实节点负样本，同时增加节点—社区目标；原始K个可学习中心依赖真实类别数附近的设置。
- **DPCAC（E资产）：** 节点级跨视图真实节点竞争与双分区节点—社区中心目标共同训练；公开配置K与真实类别数一致，群体直接损失在训练早期逐渐退出。
- **GraphAD-CMCL（E资产）：** 节点—社区和节点—全图双层目标，但明确使用synthetic anomalies作为负样本，任务为异常检测。
- **CCCL（E资产）：** 节点级图视图与社区粗化图视图跨层对比，最终面向社区价值回归，属于预测任务。
- **GCL-MOEA（2025，筛查）：** 以节点跨视图对比学习得到表示，再通过多目标进化算法进行社区检测；当前可读摘要不足以证明存在独立的节点—群体联合对比目标，不作为新的多任务资产。
- **SCGAT（本轮新资产）：** 节点身份InfoNCE与节点—社区中心CE并存，但K-means簇数、负池和冻结读出未核。

## 6. 本轮最重要的横向认识

### 6.1 群体目标至少存在四种不同角色

| 群体承担的角色 | 代表方法 | 实际作用 |
|---|---|---|
| 节点的共同正向目标 | gCooL、DPCAC、SCGAT | 节点表示与所属群体中心/分配目标对齐 |
| 群体内部与群体之间的比较单位 | IGCL-CS | 成员节点对齐群体中心，群体中心彼此竞争/保持结构联系 |
| 节点的高层比较视图 | CCCL | 节点图表示与社区粗化图表示跨层对比 |
| 节点局部/全局符合性判断 | GraphAD-CMCL | 节点同时与社区原型、全图结构比较 |

这些不是同一种“加入社区信息”。它们的anchor、正负对象、目标空间和最终任务都不同。

### 6.2 出现一个值得持续追踪的设计取舍

目前已核查的方法呈现出如下现象：

- **保留传统节点负样本并增加群体任务：** gCooL、DPCAC提供直接实例，但其原始社区中心数/聚类数与真实类别数绑定或按真实类别数设置。
- **不依赖真实类别数、改用图分区：** IGCL-CS通过METIS和partition ratio决定群体数，但把节点负样本竞争替换成群体中心竞争。
- **节点InfoNCE与节点—社区对齐并存：** SCGAT在摘要层面提供新案例，但K-means簇数和实际负池尚未核实。
- **多粒度目标共享编码器：** cMLPs提供监督节点分类案例，但依赖真实标签和CE，不能视作无监督预训练。

这提示“未知真实类别数的群体学习”与“保留传统真实节点负样本”在已有方法中常被分开处理。但这只是当前已核方法的经验性观察，不能据此宣称整个领域不存在同时满足两者的方法。

### 6.3 对F方向覆盖的影响

- **C3：** 增加节点身份与群体目标共同训练、群体目标替代节点对比、训练目标与最终读出之间差异的实例。
- **C4：** 更清楚地区分节点、群体centroid、群体粗图、全图结构和节点—群体跨层关系。
- **C5：** 增加SCGAT节点—社区中心CE与IGCL-CS群体中心竞争的证据；仍需确认SCGAT真实负池及K。
- **C6：** SCGAT每epoch重新采样视图，但这是增强重采样，不是任务课程；IGCL-CS固定分区，不是在线群体更新；cMLPs三项损失共同训练，但不是时间调度。

## 7. 本轮质量判断

R27取得一项新的部分证据方法SCGAT，并对IGCL-CS完成重要的跨方向代码复核。cMLPs没有重复建档，而是把其三粒度目标的监督依赖和shuffle语义进一步厘清。E分支已有gCooL、DPCAC、IGCL-CS、GraphAD-CMCL、CCCL等资产已被复用。

**本轮没有找到已确认同时满足以下条件的新方法：**
- 普通同配属性图；
- 预训练不使用真实标签或真实类别数；
- 保留传统其他真实节点embedding负样本；
- 节点身份任务与群体/局部/全局任务承担不同判别对象；
- 最终冻结线性节点分类。

但这并不意味着方向不值得继续。SCGAT提供一个待补证的节点—群体共同学习实例；IGCL-CS揭示了群体负样本与节点负样本之间的替代关系；gCooL/DPCAC说明节点负任务与群体目标可以并存。下一轮应继续扩大论文覆盖并核实这些机制的组合方式，而不是提前进入方法设计。

本轮未开展方法构思、整体综合、选题、Suitable实验或训练。

## 8. 下一项具体任务 — R28

继续寻找普通同配属性图中，**群体数量不依赖真实类别数，同时保留传统节点级负样本，并存在独立节点—群体/群体间学习目标**的完整GCL。

优先方向：
1. 查找使用METIS/结构分区、非参数原型、自组织聚类或其他无标签粒度确定方式，同时仍保留节点实例负样本的GCL。
2. 继续核实SCGAT的完整损失公式、InfoNCE负池、K-means簇数规则和作者实现；若无新来源，保留部分证据，不反复访问403页面。
3. 沿gCooL、DPCAC、IGCL-CS和SCGAT的引用链扩展，但不重复阅读已经核实的基本机制。
4. 继续寻找不同层级对象共同优化而非单一节点损失加一个辅助正则的直接方法；异常检测、社区价值预测和监督节点分类继续作为邻近参考并明确边界。

仍以论文拓展为主，不进入方法构思、整体综合或实验，除非用户另行决定。
