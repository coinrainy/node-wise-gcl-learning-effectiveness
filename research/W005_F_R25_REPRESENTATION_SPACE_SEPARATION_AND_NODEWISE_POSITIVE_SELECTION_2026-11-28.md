# W005-F R25 — 表示空间分工、群体原型任务与逐节点正样本组织的开放拓展

日期：2026-11-28  
状态：**部分完成**。本轮新增1篇完整原文方法文档和1篇摘要/图示级方法文档；复用E分支MCGRL及F分支LCN、MUX-GCL、C-AFGCL等已有资产。未进入方法构思、整体综合或实验。

## 1. 本轮任务

R25承接R24，继续以论文覆盖为主，重点拓展C3/C4，同时保持C5/C6开放。搜索没有限定为node-subgraph或跨层比较，而是继续区分：

1. 不同表示空间分别承担什么学习职责；
2. 节点表示、群体原型和群体分配是否构成不同的学习对象；
3. 每个节点如何选择参与比较的邻居，以及图增强动态究竟改变了什么。

本轮继续复用已有方法，不重复建立MCGRL、LCN、MUX-GCL、C-AFGCL等文档。

## 2. 新增单篇方法资产

| 论文 | 证据状态 | 主要关联 |
|---|---|---|
| [MLG-CPC](w005_methods/MLG_CPC.md)（IJCAI 2023） | 完整论文、公式、算法、实验与消融已核；未找到作者代码 | C3、C4（聚类邻近） |
| [GCL-GATH](w005_methods/GCL_GATH.md)（IJMLC 2025） | Springer摘要、Figure 1/2、Algorithm 1预览已核；作者仓库仅见ZIP，源代码未检查 | C5、C6（部分证据） |

### 2.1 MLG-CPC：把不同粒度放进不同表示空间，而非同一空间里堆损失

MLG-CPC针对图聚类，提出三种不同表示空间及各自目标：

- **Feature-level H：** 同一节点跨视图MSE，同时通过协方差/正交约束减少特征冗余。
- **Prototypical-level Z/M：** 由节点软分配构造cluster prototype；同一prototype跨视图为正，其他cluster prototype（同视图和跨视图）为负。
- **Cluster-level P/Q：** P是节点的cluster assignment，Q是cluster statistics。P空间比较同一节点跨视图分配，其他节点assignment为负；Q空间比较对应cluster statistics，其他cluster statistics为负。

总目标为L=L_fl+L_pl+L_cl。三项损失在各自表示空间定义，但共享编码器和投影/预测模块进行联合优化。作者将这种分空间组织解释为减少不同粒度目标之间的冲突。

**独立分析：** 这比“把几个loss加起来”更明确地分配了表示职责，但分空间并不等于梯度完全独立。共享编码器仍接收三项损失的梯度；论文没有提供共享编码器梯度冲突被消除的直接证据。因此更准确的描述是“分空间定义目标、共享参数联合训练”，而不是“彻底解决多任务冲突”。

**项目边界：**
- 论文的cluster predictor输出维度K等于真实类别数，K也是算法输入，因此违反预训练未知真实类别数的约束。
- 原型负对象是其他cluster prototypes；cluster-level负对象是其他节点的assignment向量及其他cluster statistics；并没有标准的其他真实节点embedding InfoNCE负池。
- 最终输出是两视图cluster assignments的平均，用于图聚类评价，不是冻结节点embedding线性分类。
- 因此MLG-CPC是C3/C4的邻近参考，不是直接合规方法。

作者Table 4的消融显示三个目标在其聚类设置中均有作用。例如ACM的ACC：完整93.20，去除L_fl为70.02，去除L_pl为90.53，去除L_cl为73.75；DBLP完整82.13，去除L_cl为59.30。它们支持该聚类框架内部的组件作用，不能外推为冻结节点分类收益。

### 2.2 GCL-GATH：邻居正样本选择与边级增强是两个不同改变

GCL-GATH针对随机删边可能产生孤立节点的问题，提出：

- 对边赋予不同权重进行自适应图增强，尽量保留全局拓扑；
- 同时使用结构与属性信息，从邻居中选择正样本。

出版社Figure 2展示了element-wise view consistency、intra-view/inter-view positive pairs和negative pairs等关系类别；Figure 1展示选择性删边。它是值得保留的C5/C6入口：一方面改变节点参与正比较的邻居，另一方面改变图视图中的边保留方式。

但当前只有摘要、图示和算法预览。具体正样本选择公式、负样本池、各项损失的组合、预训练标签/类别数使用及冻结读出均未核实。作者GitHub仓库当前目录只有GCL-GATH.zip，未能对其中源码做静态核查。

**本轮判断：** GCL-GATH可以作为逐节点邻居正样本组织和增强参数组织的候选证据，但不能据此声称它保留传统真实节点负样本或符合项目完整评价协议。

## 3. 复用MCGRL：与新文献的关系

[MCGRL（E分支主文档）](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MCGRL.md)已经在E-R5完成完整论文核查，本轮不重复建档。它对C3/C4仍然很重要：

- 每个拓扑分别学习global node representation和local node representation；
- 以SIoU匹配不同拓扑中成员重叠度最高的cluster，并通过共享SGNN形成局部表示；
- 将global/local节点表示加权融合成multi-granularity node representation；
- MP1使用跨拓扑的EMA global node targets；MP2分别使用同拓扑和跨拓扑的其他真实节点作为负样本；
- SIoU群体关系目标与节点级MP1/MP2共同优化。

但MCGRL的K-means簇数使用真实类别数，作者下游评价为每类使用20个标注节点的半监督分类；因此不能作为项目直接合规方法。

### 与本轮新旧方法的区别

| 方法 | 不同表示/对象 | 主要学习组织 | 项目边界 |
|---|---|---|---|
| LCN（F-R9） | 同一编码链浅层/深层表示 | 同节点身份跨层比较 | 保留真实节点负；冻结LR |
| MUX-GCL（R24） | 最终层与多层effective patch表示 | 跨增强视图的最终层—各层身份比较；真实负样本软加权 | 论文协议较接近，但代码快照有缺口 |
| MCGRL（E-R5复用） | global/local节点表示、cluster群体表示 | 跨拓扑节点对比与群体匹配共同训练 | 真实类别数参与预训练K-means；半监督读出 |
| MLG-CPC（R25新） | feature、prototype、cluster assignment三个空间 | 不同空间各自定义目标、共享参数联合训练 | 真实类别数K；最终聚类assignment；无传统节点embedding负池 |
| h-GCL（R24复用） | online/target、node/local/global层次 | target提供训练参照，多层次目标 | 核心负池和冻结读出仍待核 |
| GCL-GATH（R25新） | 节点与邻居正样本、两个增强视图 | 拓扑/属性共同选邻居正样本，并调节边保留 | 负池、类数与读出待核 |

这组方法不能统称为“多尺度GCL”：LCN/MUX-GCL主要改变同一节点的表示来源；MCGRL把节点、局部与群体关系共同组织；MLG-CPC把不同粒度放在不同表示空间；GCL-GATH主要改变正样本参与和边级增强。

## 4. C3–C6覆盖变化

| 主题 | R25增量 | 当前判断 |
|---|---|---|
| C3 表示职责、共享与互补 | MLG-CPC明确区分feature/prototype/cluster三个表示空间；复用MCGRL的global/local/cluster职责及MUX-GCL的中间层训练参照 | 有实质补强，但新增完整证据主要来自聚类邻近方法，普通节点分类GCL仍需更多直接证据 |
| C4 节点与多层次对象 | MLG-CPC的prototype/cluster对象；MCGRL的global/local节点表示与群体对象 | 进一步区分了群体prototype、cluster assignment、local node embedding和global node embedding，不应混为同一种群体表示 |
| C5 逐节点样本/任务组织 | GCL-GATH从邻居中选择拓扑—属性正样本；复用NHGMI的逐节点候选集合选择 | 有新增候选，但GCL-GATH的精确选择规则及负池未核；没有新发现已完整核实的逐节点任务类型路由 |
| C6 训练动态组织 | GCL-GATH改变边权与增强视图构造；复用CGDS的样本集合课程、DiGCL的epoch课程及h-GCL的target更新 | 继续区分图增强动态、样本参与动态、任务调度和训练参照更新；GCL-GATH不是已核实的时间课程方法 |

## 5. 本轮质量判断

R25有两项不同的研究增量：

1. MLG-CPC提供完整证据，说明不同粒度可以在feature、prototype、cluster assignment等独立表示空间中承担不同目标，而不只是把多种loss压在同一节点embedding上。它的真实类别数K和聚类读出使其只能作为邻近参考。
2. GCL-GATH补充了普通属性图GCL中拓扑—属性联合选择邻居正样本，以及边级自适应增强的近期入口；但当前仍是部分证据，不能推断其真实节点负池或冻结评价。

同时复用E分支MCGRL，不重复建档。MCGRL与MLG-CPC虽然都涉及cluster-level学习，但前者把cluster匹配与节点global/local对比耦合，后者把feature/prototype/assignment目标放在不同表示空间，机制并不相同。

本轮没有发现新的、已完整核实且同时满足普通同配属性图、无标签/未知类数预训练、传统真实节点负样本和冻结线性分类的多任务方法。该结论表示当前新增论文的证据与项目约束之间存在边界，不代表C3/C4方向已经穷尽。

## 6. 下一项建议 R26

继续开放论文拓展，优先寻找普通同配属性图上同时保留真实节点embedding负样本、又让节点与局部/群体/全局表示承担不同学习职责的完整GCL。继续补核GCL-GATH源码及h-GCL、UGT、USAF-GCL的关键缺口；复用MCGRL、MLG-CPC、MUX-GCL、LCN、MLGCL和C-AFGCL等已有资产，不重复建档。C5/C6继续开放，但不把边增强、样本选择、任务分配和时间调度混为一谈。

本轮未开展方法构思、整体综合、选题、训练或Suitable修改。
