# W005-F S3.1 R3 — 统一学习任务地图反向压力审查

日期：2026-11-28  
状态：**完成。** R1七环节地图和R2全量资产矩阵经代表机制反向审查；已将发现的任务标签、控制机制和表示融合误分类修订回R2矩阵。未新增论文、未重新映射84份资产、未进入方法构思或实验。

正式依据：
- [R1统一学习任务地图与压力测试](W005_F_S3_1_R1_MAP_SKELETON_AND_PRESSURE_TEST_2026-11-28.md)
- [R2全量学习任务—机制映射（已含R3修订）](W005_F_S3_1_R2_FULL_TASK_MECHANISM_MAP_2026-11-28.md)
- [R2映射复核报告](W005_F_S3_1_R2_MAPPING_REVIEW_2026-11-28.md)
- [F单篇方法与项目资产目录](w005_methods/README.md)

## 1. 审查范围

R3不扩大论文池，不重复精读全部84份本地资产。重点是反向检查：从论文实际训练目标和参数更新出发，R2是否混淆了任务类型、任务条件、控制位置、表示来源、负对象和最终readout。

本轮定向复核的代表方法包括：
- 表示来源与任务职责：MUL、COIN、ASPECT、FB-GCL、Sp2GCL、GTCA、MASS、MLG-CPC、MHGCL-HA、MUX-GCL、GraphTCM；
- node-context对象及负样本：DGI、MVGRL、G-Zoom、SUBG-CON、LS-GCL、HCHSM、PARETOGNN、ControlG；
- 节点关系与逐节点候选：NHGMI、NCLA、GTCA、ML²-GCL、DCLN、MTGCL、SPGCL、HomoGCL；
- 群体与节点任务共同组织：S3-CL、HALO、DCMSL、CGWD、MHGC、gCooL；
- 训练过程协调：AutoSSL、PARETOGNN、ControlG、GraphTCM、CurGL、DiGCL。

使用既有单篇文档的原文、作者实验和代码静态证据；没有运行作者代码、没有重跑作者实验、没有新增论文。

## 2. 关键分类修正

### 2.1 任务类型与负对象必须正交

R2有几处把“分母里有其他真实节点”误当成“节点身份任务”的依据。R3修正为：T标签按正关系、比较对象和优化要求判定；N标签独立描述负对象。

| 方法 | 实际学习要求 | 正确任务标签 | 负对象边界 |
|---|---|---|---|
| PARETOGNN | MI-NG node-global、MI-NSG node-subgraph；另有表示去相关与重建/预测 | T3、T6、T7 | MI-NSG含真实节点负，但不是身份InfoNCE；MI-NG使用corruption |
| DCLN | 高阶邻居为正、rank-selected真实节点为负；另有DGI及特征维度比较 | T2、T3、T5 | 节点负是真实节点；DGI负是corruption；维度负不是节点负 |
| MASS | 特征/结构两路同一节点匹配；node-prototype、分配一致性和图边平滑 | T1、T4、T6、T7 | 特征—结构任务含其他真实节点负；原型任务不是节点embedding负 |
| UGCL（ICDM2022） | 节点与自身n-hop上下文表示比较 | T3 | 其他真实节点是竞争对象，但正对象是上下文表示 |
| DNGCL | 原始/增强观察判别、节点变化比例约束、node-global MI | T3、T6、T7 | 节点级观察判别不是同节点跨视图InfoNCE；global MI负为corruption |
| CDLG | 同节点同通道跨视图身份比较，以及固定节点、置换通道的通道区分 | T1、T5 | 节点置换负属于身份任务；通道置换负是表示通道对象 |
| MLG-CPC | 同节点跨视图MSE/去相关、prototype contrast、assignment/statistics consistency | T1、T4、T6 | feature-level协方差不是node-attribute任务，也没有传统节点负池 |
| RCLG | node identity InfoNCE、cluster assignment alignment、邻接/邻居关系BCE | T1、T6、T7 | prototype attention只是表示上下文，不是独立node-to-prototype对比 |
| AutoSSL | PAIRSIM/PAIRDIS节点对关系、DGI node-global、伪标签预测 | T2、T3、T7 | 节点对关系分类不等同节点身份InfoNCE；DGI负为corruption |
| GraphTCM | DGI/SubG-Con上下文任务及重建/预测任务，任务独立预训练后做迁移估计与融合 | T3、T7、T8 | T8是元层任务关系估计/后融合，不是一个预训练loss |
| ControlG | node-subgraph、表示去相关、链接/属性/分区任务 | T3、T6、T7 | node-subgraph负对象是子图；没有标准真实节点身份负任务 |

### 2.2 多正样本中可以同时存在身份关系和邻居关系

- **NHGMI**：同节点跨meta-path/schema属于T1；每节点额外选取相似真实节点作为正关系属于T2。
- **NCLA**：同一节点跨头匹配属于T1；原图邻居正关系属于T2；非邻居真实节点进入负向比较。它不是完整保留所有其他节点作为负的普通实例目标。
- **GTCA**：跨编码器同节点正属于T1；拓扑与两路近邻交集带来的额外真实节点正关系属于T2。
- **ML²-GCL**：单一anchor—邻居关系任务属于T2；k-hop邻居是候选集合，LLE权重进一步改变已选正pair贡献。

因此不能将NHGMI、NCLA、GTCA、ML²-GCL全部笼统称为“多正样本方法”：身份正、邻居正、候选选择和pair权重必须分别记录。

### 2.3 多粒度任务按实际比较对象区分

- **DGI**：node-global；corruption负。
- **MVGRL**：双扩散视图中的local-global互信息；corruption负。
- **G-Zoom**：micro node-node身份比较（真实节点负）；meso node-neighborhood和macro node-sampled-subgraph（corruption负）。三个任务共享GNN，但只有micro保留传统真实节点embedding负。
- **PARETOGNN**：node-global与node-subgraph任务均属于T3；其中MI-NSG保留真实节点负。RepDecor是T6，FeatRec/TopoRec是T7。
- **ControlG**：node-subgraph任务之外还有去相关和重建/预测目标；block调度不是新增比较对象。
- **HCHSM**：node-global、node-subgraph属于T3；node-level corrupted-view判别属于T7。它逐级筛选困难节点/任务参与对象，不是选择困难真实节点负。
- **LS-GCL**：node-subgraph、node-global和subgraph-global对象间的triplet/ranking比较属于T3，不应只因用了triplet就归为普通节点关系任务。

### 2.4 群体关系的不同作用位置保持分开

- **S3-CL**：伪原型关系筛选真实节点负候选（C1a），另有node-to-prototype目标（T4）。
- **HALO**：真实节点负仍在节点分母；assignment差异改变pair logits贡献（C2），另有assignment consistency（T6），没有独立node-to-prototype对比。
- **DCMSL**：节点身份对比中群体关系改变pair贡献（C2），另有社区中心目标（T4）。固定配置delta小于1，实际减弱异社区负的指数贡献；不能概括为普遍强化异社区负。
- **CGWD**：节点层以群体centroid作为负对象，并有cluster-level比较（T4）；它不保留传统其他真实节点embedding负。
- **MHGC**：node-node（T1）、node-subgraph/subgraph-subgraph（T3），另有cluster assignment KL（T6）；BMM调节多个对象层次pair贡献（C2）。
- **gCooL**：节点身份、node-community及DeCA群体分配分别记录为T1、T4、T6。
- **HomoGCL**：身份对比（T1）、邻居正关系贡献调整（T2）和软分配同配一致性（T6）共同作用；其分配反馈路径与gCooL不同。

### 2.5 任务协调、节点路由、时间调度与表示融合不是同一控制

- **AutoSSL**：全局任务权重搜索/元梯度，C5。
- **PARETOGNN**：依据共享encoder梯度方向协调多目标，C5。
- **ControlG**：按block分配任务执行时间，C4；SENSE测量梯度冲突不等于实际合成多个任务梯度。
- **CurGL**：不同节点执行不同学习目标，C3。
- **DiGCL**：全体节点执行同一身份任务，但epoch级改变扰动条件，C4。
- **GraphTCM**：独立预训练任务的迁移测量与后融合，T8/R-fusion，不是共享encoder联合多任务。
- **SAGCL**：NodeMoE按节点混合不同来源专家表示，属于R-fusion，不是C3任务路由。

## 3. R2矩阵正式修订

R3已将修订写回[R2全量任务—机制矩阵](W005_F_S3_1_R2_FULL_TASK_MECHANISM_MAP_2026-11-28.md)：

1. T3细分node-neighborhood、node-subgraph、node-global/graph；T6细分assignment、分布匹配、表示统计/低秩和稳定性约束；T7细分重建/预测、节点对关系分类和腐化观察判别；T8明确为元层任务关系估计/后融合。
2. 明确T1/T2/T3由正关系和比较对象判定，N-real、N-context、N-corrupt、N-mismatch等负对象标签与任务标签正交。
3. C1细分C1a正负key候选选择和C1b直接训练anchor/代表节点子集；C3只表示不同节点执行不同任务。
4. 增加R-fusion，记录concat、sum/mean、attention/gate、NodeMoE及独立任务后融合，并区分是否可学习、是否接受联合梯度及是否进入最终readout。
5. 修正DNGCL、CDLG、DCLN、MASS、MLG-CPC、RCLG、AutoSSL、PARETOGNN、ControlG、GraphTCM、NHGMI、NCLA、GTCA、UGCL(ICDM2022)、HCHSM、LS-GCL、MTGCL、HomoGCL、gCooL、MHGC、SPGCL等资产的任务或控制标签。
6. 修正ControlG为C4时间调度；ML²-GCL同时记录C1a候选集合和C2 pair权重；SAGCL的NodeMoE改记R-fusion。

负对象索引也增加N-edge（非边/错误边关系对象）和N-feature（属性、特征维度或表示通道对象），避免将它们误认为其他真实节点embedding。

## 4. 统一地图是否需要重建？

**不需要。R1七环节骨架通过R3反向审查。** 但地图必须被理解为带反馈边的多维过程图，不是单向流水线或互斥任务树。

后续统一分析需要同时保留四类单位：
- 学习任务：身份、节点关系、node-context、node-group、node-attribute及非P/N目标；
- 任务条件：视图、传播范围、增强强度、候选预算和训练阶段；
- 控制机制：key候选、anchor子集、pair贡献、节点任务路由、时间调度、任务权重/梯度协调和关系反馈；
- 表示来源与职责：shared/independent/target/intermediate/readout及fusion方式。

多视图、多个loss或多个表示来源本身不自动构成多个学习任务；反之，同一损失也可能同时包含身份正和邻居正两种关系。

## 5. 质量与证据边界

- R3是代表方法的反向压力审查，不是重新精读全部84份资产或GCL领域穷尽证明。
- 摘要级、预览级、代码未核及跨W共享资产继续保留原证据等级。
- 论文方法、作者公开代码、作者实验与项目适配判断分别记录；静态代码检查不等于运行或复现。
- 任务标签修正不意味着方法有效，也不意味着整篇方法符合无标签、未知类别数、传统真实节点负和冻结线性分类的全部项目约束。
- 本轮未新增论文、未提出方法、未选择方向、未修改Suitable或启动训练。

## 6. 下一步：F-S3.2不同学习组织方式的实质比较

F-S3.1 R1–R3完成。下一轮不再扩展论文池，围绕已核实的完整方法比较：
1. 同一身份任务跨表示/观察执行，与多个不同对象任务共同训练的差别；
2. 关系信息改变候选集合、pair贡献、独立目标或节点任务路由时，对anchor、key和共享梯度分别造成什么变化；
3. 共享encoder联合反传、交替更新、teacher/target参照、分时block执行和独立预训练后融合的实际区别；
4. node/group/subgraph/global等训练参照如何进入或不进入最终冻结节点表示；
5. 作者消融与B/E/F历史实验支持哪些任务协作判断，哪些仍是待验证假设。

只比较机制上真正不同的完整方法组；对影响结论的关键证据缺口定向补核。继续遵守项目无标签预训练、不使用真实类别数、保留传统真实节点负样本、以冻结线性分类为主评的约束。暂不进入方法构思、选题或实验。
