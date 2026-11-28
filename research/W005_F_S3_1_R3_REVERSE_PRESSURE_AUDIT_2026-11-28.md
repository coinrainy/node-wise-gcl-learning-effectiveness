# W005-F S3.1 R3 — 统一学习任务地图反向压力审查

日期：2026-11-28  
状态：**完成**。以既有R2全量映射为基础，对R1七环节地图和R2任务/控制索引进行反向审查；未新增论文、未重新映射84份资产、未进入方法构思或实验。

正式依据：
- [R1统一学习任务地图与压力测试](W005_F_S3_1_R1_MAP_SKELETON_AND_PRESSURE_TEST_2026-11-28.md)
- [R2全量学习任务—机制映射](W005_F_S3_1_R2_FULL_TASK_MECHANISM_MAP_2026-11-28.md)
- [R2映射复核报告](W005_F_S3_1_R2_MAPPING_REVIEW_2026-11-28.md)

## 1. 审查目的与方式

R2已经完成F本地84份方法/项目资产映射，并纳入F研究实际调用的B/E共享资产。本轮不重新建立第二套资产矩阵，而是从不同机制的论文反向检查：R1七环节地图和R2的T1–T8任务索引、C1–C6控制索引、R-shared/R-independent/R-target/R-intermediate/R-readout表示索引，以及N-real/N-group/N-context/N-corrupt/N-mismatch等负对象标记，是否能够准确表达真实学习过程。

采用的压力样本覆盖：
- MUL/COIN：多分支、表示来源、任务职责及交替更新；
- DGI/MVGRL/G-Zoom：node-global、node-neighborhood、node-subgraph及不同负对象；
- NHGMI/ML²-GCL/HALO：逐节点候选集合、pair贡献和assignment目标；
- S3-CL/DCMSL/CGWD：群体关系过滤真实节点负、调节pair贡献、形成独立原型目标或替代真实节点负；
- AutoSSL/PARETOGNN/ControlG：全局任务权重、共享encoder梯度协调和block级时间调度；
- GraphTCM/MHGCL-HA/MUX-GCL：独立任务后融合、多头同一任务与跨层同一任务。

## 2. 反向压力测试结果

### 2.1 任务、任务条件、控制机制、表示来源四种记录单位有效

- MHGCL-HA、MDGCL、DiGCL：多head、多扩散视图或不同扰动强度不自动增加独立语义任务；核心仍可能是T1节点身份比较。
- HALO：节点身份T1与assignment consistency T6并存；assignment consistency不是node-to-prototype T4对比。
- RCLG：prototype attention是节点表示生成时的上下文，不是独立node-to-prototype对比任务。
- GraphTCM：T8任务迁移估计和后融合，不等于共享encoder上的多任务联合反传。
- HAGCL、POT、Str-GCL等：矩约束、稳定性目标或辅助判别项必须按实际被约束对象和梯度记录，不能只因多一个loss就增加一个节点对比任务。

因此，R2的T1–T8任务索引应保留；不同loss项、不同view或不同表示来源不直接等同任务数量。

### 2.2 候选选择、pair贡献、任务路由和时间组织可以分开表达

- S3-CL按伪原型关系过滤真实节点负候选，属于C1；另有独立T4 node-to-prototype任务。
- NHGMI、ML²-GCL改变每个节点的正负样本集合/权重，属于候选或pair层控制，不是C3任务路由。
- HALO保留其他真实节点在节点分母中，通过assignment差异调节pair logits，属于C2；其assignment consistency是另一类目标。
- CurGL按节点熵让不同节点执行身份任务或聚类任务，才是C3逐节点任务分配。
- E²GCL/E2Neg选择部分代表节点作为直接训练anchor，不能与key池筛选或CurGL任务路由混为一谈。
- DiGCL改变全体节点在不同epoch执行的同一身份任务条件，属于C4；ControlG按block分配不同任务的执行时间，也属于时间组织，但粒度和目标不同。
- AutoSSL调整全局任务权重，PARETOGNN协调共享encoder的多任务梯度，分别属于C5的不同方式。

因此，R2的C1–C6控制索引有效，但C1/C3还需要显式区分anchor集合、key/candidate集合和上下文成员。

### 2.3 不同负对象单位不能被“负样本”一个字段压缩

审查再次确认：
- 其他真实节点embedding：N-real；
- 群体中心/原型：N-group；
- node-subgraph、node-global及其他上下文对象：N-context，但应继续注明具体对象单位；
- 特征打乱或corruption patch：N-corrupt；
- 错配node-subgraph/graph对象：N-mismatch；
- 非边节点对的edge reconstruction负例：不是传统节点InfoNCE负；
- feature marginal或feature dimension负对象：也不是传统真实节点embedding负。

建议在R2负对象索引中补充两个子类型：**N-edge**（非边/边存在性重建中的负关系）和**N-feature**（特征边缘分布或特征维度竞争）。N-context继续区分node-subgraph、node-global、graph-summary等对象。

### 2.4 共享编码器不足以说明任务如何耦合

MUL、COIN、FB-GCL、MERIT、S3-CL、PARETOGNN、ControlG和GraphTCM反向检验了参数组织边界。后续必须说明：
- 多个anchor—negative项是否共享同一个分母；
- 多个独立目标是否分别计算损失并共同反传；
- 多个目标是否共享候选矩阵但使用不同目标分布；
- 某个目标是否只改变另一个目标的pair权重；
- online/EMA/teacher/伪原型目标是否stop-gradient；
- 不同任务是同一步联合更新、交替更新、分时block执行，还是独立训练后融合。

这些机制不能简化为“共享encoder + 多loss”。

## 3. 地图修订结论

**R1七环节骨架通过本轮反向压力审查，不需要新增一个顺序阶段或重建流程。** 它应被理解为带反馈边的多维过程图，而不是单向流水线。

在R2已有索引基础上，后续矩阵/比较报告需明确补充三组字段：

1. **节点角色与参与范围：** 当前任务anchor、正/负key、子图/群体上下文成员、仅通过消息传播影响表示的节点、代表anchor子集。
2. **目标来源与梯度路径：** 固定图关系、online表示、EMA/teacher、伪原型、assignment、corruption或其他任务输出；是否stop-gradient、实际更新哪些参数、更新是否交替。
3. **任务耦合方式：** 共享分母、独立loss联合反传、共享候选但不同目标分布、pair贡献调节、逐节点路由、时间分配/交替、独立预训练后融合。

同时在负对象标记中补充N-edge和N-feature，并继续区分node-subgraph、node-global及graph-summary等N-context子类。这是对现有矩阵字段的精化，不改变R2的T1–T8/C1–C6主体定义。

## 4. C1–C6反向审查后的质量判断

| 专题 | 审查结论 |
|---|---|
| C1 学习任务与比较要求 | 身份、节点关系、node-context、node-group/prototype、node-attribute及任务关系估计均可表达；部分论文的具体负池和公式仍待核 |
| C2 多任务协作 | 联合反传、独立目标、共享分母、teacher/target、分时执行及后融合均有实例；作者消融的可归因证据不均衡 |
| C3 表示职责与最终读出 | 表示来源、目标参照、中间层和最终readout可表达；部分代码/冻结读出仍不完整 |
| C4 个体、共同及多粒度学习 | node、neighbor、group、subgraph、global和graph-level对象已覆盖；仍需防止将多视图误称多任务 |
| C5 逐节点组织 | 样本选择、负key选择、代表anchor选择和任务路由已明确区分；直接满足全部项目约束的实例较少 |
| C6 训练动态 | 同任务条件日程、任务加入/退出、任务权重、梯度协调、block调度及关系交替已区分；直接合规GCL实例仍少 |

**结论：** R1地图足以承载目前F已研究的主要学习组织方式，R2资产映射可以作为后续比较的统一入口；但C1–C6不宣称文献穷尽，C5/C6的项目直接适配证据仍较弱，部分方法证据仍为摘要/预览或未取得代码。

本轮未新增论文、未修改B/E主文档、未进行方法构思、未选题、未修改Suitable或启动训练。

## 5. 下一项：F-S3.2 不同学习组织方式的实质比较

F-S3.1 R1–R3至此完成。下一步不再增加论文池或重复地图分类，而是比较完整学习方式如何共同影响节点表示：
1. 同一身份任务跨表示/观察执行，与多个独立比较任务联合训练；
2. 关系信息改变候选集合、pair贡献、独立目标或节点任务路由时的梯度差异；
3. 共享encoder联合反传、交替更新、teacher/target参照、分时任务执行和独立任务后融合；
4. 节点/群体/子图/全局任务中，训练参照如何进入或不进入最终冻结表示；
5. 作者消融、B/E/F历史实验分别支持什么，哪些仍只是待验证解释。

继续调用R2唯一主矩阵和单篇方法文档，只对影响比较结论的关键证据缺口定向补核；暂不进入方法构思、正式选题或实验。
