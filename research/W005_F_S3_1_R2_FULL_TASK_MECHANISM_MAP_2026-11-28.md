# W005-F S3.1 R2：全量已有资产的学习任务—机制映射

日期：2026-11-28  
分支：phase2/w005-f-task-organization  
状态：**F本地84份方法/项目资产完成首轮映射；跨W复用资产按F已有研究实际调用范围补入。** 本文件是F-S3.1 R1统一地图的全量资产映射版本，不是新论文综述，也不代表84份资产都已完整核验或满足项目全部约束。

配套文件：
- [R1统一学习任务地图与压力测试](W005_F_S3_1_R1_MAP_SKELETON_AND_PRESSURE_TEST_2026-11-28.md)
- [R2全量映射复核报告](W005_F_S3_1_R2_MAPPING_REVIEW_2026-11-28.md)
- [F单篇方法资产目录](w005_methods/README.md)
- [F专项覆盖审查](W005_F_COVERAGE_AUDIT_2026-11-28.md)

---

## 1. 映射口径：任务、条件、控制机制、表示来源分开

本轮继续使用R1的七个环节：图信息/观察、表示生成、学习要求与比较对象、候选与实际参与、目标函数与任务组合、训练组织与参数更新、最终表示与读出。为方便全量检索，给任务和控制机制加上索引代码。代码只是导航，不表示互斥类别；一篇论文可以有多个任务、多个控制机制和多种表示角色。

### 1.1 学习任务索引

| 代码 | 实际学习要求 | 判断时必须记录的内容 |
|---|---|---|
| T1 | 节点身份比较 | 同一节点跨视图/编码器/层/阶段构成身份正关系；其他真实节点是否进入分母是独立的负对象信息，不单独决定任务属于T1 |
| T2 | 节点—节点关系比较 | 邻居/非邻居、由图关系或属性关系确定的其他节点正关系、近/远集合、节点对关系或triplet；即使负对象也是其他真实节点，也不自动变成身份InfoNCE |
| T3 | 节点与上下文对象比较 | T3a node-neighborhood；T3b node-subgraph；T3c node-global/node-graph。分别记录上下文对象如何产生、是否共享成员及负对象单位 |
| T4 | 节点与群体/原型比较 | node-community、node-prototype、node-centroid，以及community-community；区分成员正关系和中心间竞争 |
| T5 | 节点与属性/特征对象比较 | node-attribute、feature center、原始属性维度或学习表示通道；不把属性中心/通道称为真实类别原型 |
| T6 | 分配、分布或表示约束 | T6a assignment/cluster consistency；T6b关系或概率分布匹配；T6c方差、协方差、去相关、低秩等表示统计约束；T6d稳定性/差异比例约束。通常不应强行套P/N字段 |
| T7 | 结构、属性或其他辅助目标 | T7a edge/feature reconstruction与prediction；T7b节点对关系分类；T7c原始/腐化观察判别等非身份对比目标；明确是否属于项目核心任务边界 |
| T8 | 任务关系估计与任务后组合（元层过程） | 独立任务预训练后的迁移测量、任务关系估计和表示后融合；T8不是一个与T1–T7同层的节点预训练loss，也不等同共享编码器联合优化 |

### 1.2 控制机制索引

| 代码 | 控制位置 | 实际改变什么 | 不应混称为 |
|---|---|---|---|
| C1 | 候选与直接参与控制 | C1a：每个anchor可使用哪些positive/negative key候选；C1b：哪些节点被选为直接计算loss的anchor/代表节点 | 新增独立对比任务 |
| C2 | pair贡献控制 | 已进入比较的节点对在logit、权重或分母中贡献多少 | 删除候选、改变正负身份 |
| C3 | 节点级任务分配 | 不同节点当前执行哪一种学习目标 | 逐节点正负样本选择 |
| C4 | 时间/阶段组织 | 任务条件、任务加入/退出、课程顺序或阶段切换 | 单纯动态loss权重 |
| C5 | 任务权重/梯度协调 | 多任务loss权重、共享参数梯度组合或分时更新 | 每个节点的任务路由 |
| C6 | 关系估计/反馈 | 关系由固定结构、当前表示、伪群体或教师目标产生并更新 | 真实标签语义或真实类别概率 |

### 1.3 表示与读出索引

- **R-shared**：多个任务共享同一编码器或共享部分参数。
- **R-independent**：独立编码器/分支分别产生表示；是否共同训练需另核。
- **R-target**：在线/目标编码器、EMA教师或停止梯度参照。
- **R-intermediate**：中间层、辅助分支或训练参照参与loss，但未必进入最终表示。
- **R-fusion**：多个表示来源如何组合（concat、sum/mean、attention/gate、训练后任务融合）；记录融合是否可学习、是否接受训练梯度，以及融合结果是否进入最终readout。
- **R-readout**：最终节点表示来自哪一层/分支/融合方式；是否冻结及下游分类器必须单独记录。

### 1.4 负样本与候选证据标记

- **N-real**：其他真实节点表示参与负向比较；再区分全量、采样、筛选或加权。
- **N-group**：负对象是群体中心、原型或其他群体表示，不等同其他真实节点embedding。
- **N-context**：负对象是子图、邻域或全局摘要；继续区分node-neighborhood、node-subgraph、node-global/graph-summary。
- **N-corrupt**：负对象由特征打乱、腐化图或product-of-marginals构造。
- **N-mismatch**：真实节点与错误子图/图摘要错配形成负对。
- **N-edge**：负对象是非边/错误边等节点对关系，不是其他真实节点embedding。
- **N-feature**：负对象是属性、特征维度或学习表示通道，不是其他真实节点embedding。
- **N-none/unknown**：没有传统节点负样本，或现有证据不足以判断。

以上标记描述的是实际任务中的对象，不是论文整体的合规标签。N标签与T任务标签正交：node-subgraph任务即使使用真实节点负仍是T3；邻居正关系即使把其他真实节点作为负仍是T2；“存在真实节点负”不能单独推出任务属于T1，也不能推出整篇方法满足项目约束。某篇方法的一个任务保留N-real，不代表它的所有任务都保留传统节点负样本。

---

## 2. F本地84份资产映射

以下按已有研究记录的形成脉络分组，便于追溯R1–R29。每行描述资产中已经核实或目前可支持的实际任务；“待核/部分”明确保留，不用常见GCL实现补写论文缺失的公式。一个资产出现多个T代码时，表示它确有多个不同学习要求，或存在一个主任务加辅助目标。

### 2.1 F-R1–R8：表示来源、关系比较、共同/个体学习及互补任务

| 资产 | 任务映射 | 控制/表示组织 | 读出与证据边界 |
|---|---|---|---|
| [GraphECL](w005_methods/GraphECL.md) | T2：跨模型邻域关系比较；不同参照产生不同真实节点竞争项 | R-independent：GNN结构表示与MLP属性表示共同进入一个广义邻域目标；不是各自独立学完再融合 | 冻结投影前MLP；论文和主代码已核，采样实现与论文等价性待核 |
| [Sp2GCL](w005_methods/Sp2GCL.md) | T1：空间与谱来源的同节点跨来源比较 | R-independent；作者节点代码以mean/sum式平均融合两路表示作为readout，仍由同一身份任务联合更新 | 作者节点代码平均两路表示，原文投影与代码路径有差异；原文和既有节点代码已核 |
| [FB-GCL](w005_methods/FB_GCL.md) | T2：原图/属性KNN图/融合表示上的邻接关系目标；T5：节点—属性中心比较 | R-independent/R-fusion：两路GCN通过attention融合；分支任务与融合表示任务同时优化 | 冻结融合表示；接受稿公式和核心代码已核。非邻居真实节点负存在，但不是标准身份InfoNCE，属性中心也不是类别原型 |
| [H/Z项目资产](w005_methods/HZ_project_asset.md) | T1：投影表示Z的身份对比；T1：同一编码链H上的直接跨视图目标 | R-shared；H目标与Z目标作用位置不同，历史positive-only只替换H正对角，保留非对角真实节点负 | 按历史配方读取H、Z或组合读出；代码和匹配对照已核，配方间不能合并成一个固定模型；项目资产而非外部论文 |
| [RGRL](w005_methods/RGRL.md) | T6：在线表示与目标表示的全局/局部参考分布匹配 | R-target：在线预测网络与EMA目标网络；全局/局部参考集合是两个目标，不是标准身份正负任务 | 冻结在线GCN表示；原文及同配图主代码已核，代码KL方向与原文符号不同，项目教师干预有分类反例 |
| [RELGCL](w005_methods/RELGCL.md) | T2：按结构距离壳层做Pair或List近/远集合相对比较；两者为替代目标 | 单GCN；集合内部先聚合指数相似度，再进行集合级比较；不应强行填写普通InfoNCE分母 | 冻结原图GCN表示；原文核心公式和消融已核，代码/实际采样待核；真实节点参与但不等于传统身份负库 |
| [STAR](w005_methods/STAR.md) | T1：节点身份InfoNCE；T2：检索成员集合之间的set-level对比 | R-shared；节点检索选择集合成员，集合函数把多个成员变成比较对象 | 最终拼接节点表示与集合表示；原文和核心代码已核，但少样本query依赖、测试协议与一般冻结线性分类不同 |
| [DCMSL](w005_methods/DCMSL.md) | T1：节点身份对比；T4：节点—社区中心及社区间比较 | R-shared；固定Leiden社区同时调节节点pair贡献并产生社区目标，节点与社区目标共同更新同一表示 | 最终读取原图节点H；核心代码已核，原文全文/作者消融缺失，实际增强索引和test上报边界需保留 |
| [CaliGCL](w005_methods/CaliGCL.md) | T1：分块相似度下的节点身份比较；T2：结构/特征关系判断及关系更新后的节点比较 | C6：关系判断器与节点编码器交替更新；后期关系重新组织比较对象 | 原图编码器表示用于线性评价；原文核心机制已核，作者代码ZIP未读，Eq12–14和实际候选处理有歧义 |
| [CurGL](w005_methods/CurGL.md) | T1：实例身份判别；T4：节点—所属簇中心及其他中心比较 | C3：按节点熵和配额在两种任务间分配anchor；共享GCN，不同节点同一时刻可执行不同任务 | 作者主要做聚类评价；后期聚类任务不再保留其他真实节点embedding负，K来源/代码待核 |
| [WCL](w005_methods/WCL.md) | T1：图像实例身份对比；负样本按两个编码器的相对难度调整 | R-independent双编码器，辅助编码器学习偏容易负的距离，主编码器使用相对难度权重 | 冻结主编码器线性探针；跨领域方法，不能作为GCL作者证据或直接图方法 |
| [TS（Temperature Schedules）](w005_methods/Temperature_Schedules.md) | T1：同一实例对比任务在不同温度下执行 | C4：全局温度日程改变同一任务条件，不增加新的语义比较对象 | 冻结图像表示线性评价；跨领域方法，SimCLR主代码已核，MoCo及评价实现待核 |
| [ASPECT](w005_methods/ASPECT.md) | T1：最终融合节点表示的身份对比；T6：节点级通道代价形成软融合目标并训练门控 | R-shared/R-fusion：低/高频通道通过逐节点可学习gate形成融合表示，代价目标停止梯度，policy loss与标准NCE共同训练 | 冻结原图融合表示；arXiv v2核心已核，源码、门控输入梯度及采样实现待核 |
| [MHGCL-HA](w005_methods/MHGCL_HA.md) | T1：首头与其余传播头之间的同身份对比；多头不是多个语义任务 | R-shared/R-fusion：不同传播范围产生多个表示，最终拼接readout；默认loss_type2仍是首头对其他头的身份比较 | 冻结拼接多头输出；出版社预览与核心代码已核，正式全文及作者消融未得 |
| [IFM](w005_methods/IFM.md) | T1：原始身份InfoNCE + 同一logits上的对抗扰动版本 | 同一任务保留原目标并改变正负logit要求；不是新增编码器或节点关系估计 | 冻结在线query backbone；跨领域方法，原文和MoCo核心代码已核；统一扰动在特定条件下可能只整体缩放单行梯度，不是独立GCL创新 |
| [MUL](w005_methods/MUL.md) | T1：图内与跨图来源的同节点身份比较；T7：无标签特征选择/图关系拟合辅助目标 | 多视图编码器与属性关系构造共同训练；原文存在图内和图间目标，具体图内公式及梯度仍有歧义 | 作者称多路表示组合；读出/冻结协议和源码待核，不能把属性选择或重构项改写为纯对比 |
| [SimGRL](w005_methods/SimGRL.md) | T2：单视图anchor—邻居正样本—随机真实节点负样本triplet | 单编码器、无两增强身份正；triplet hinge达到margin后该比较停止产生梯度 | 单一节点表示冻结后线性评价；原文和实验已核，代码、负样本是否排除自身/正例及协议待核 |
| [C2F](w005_methods/C2F.md) | T1：同节点跨视图正、其他真实节点负；T6：coarse排序目标与fine关系分布目标 | R-shared；粗细目标共用同一候选矩阵/分母并联合优化，不是独立任务池简单相加 | 冻结原图节点表示；作者稿核心和实验已核，Eq12目标方向及梯度路径待核 |

### 2.2 F-R9–R17：辅助任务、训练参照、任务权重及任务协调

| 资产 | 任务映射 | 控制/表示组织 | 读出与证据边界 |
|---|---|---|---|
| [LCN](w005_methods/LCN.md) | T1：同节点浅层—深层身份对比；T1：输入属性—浅层节点辅助比较 | R-shared同一编码链；辅助任务可经共享编码器影响深层表示 | 最终只读深层节点H；正式论文与固定代码主路径已核，Wide LCN另有增强及单向代码差异 |
| [Str-GCL](w005_methods/Str_GCL.md) | T1：主分支身份InfoNCE；T1：规则辅助分支自身对比；T6：主/辅表示矩统计匹配 | R-shared主GCN + 训练辅助MLP；辅助分支不进入最终读出，但分布匹配可回传主表示 | 最终只读原图主GCN；全文和主要代码已核，规则尺度在归一化自对比中相消，不能误说直接逐节点加权 |
| [COIN](w005_methods/COIN.md) | T1：原图/增强图节点身份对比；T6/T7：输入充分性、增强差异与谱系数约束 | R-fusion：公开代码平均原图与增强图主表示作为读出；生成器/主/辅助路径分阶段优化，但实际detach与缺失依赖使代码不能认证论文协作路径 | 代码读取原图与增强图主表示平均；正式全文及部分代码已核，公开脚本不能认证完整作者训练路径 |
| [E²GCL](w005_methods/E2GCL.md) | T1：代表节点的局部子图观察对比；训练节点集合由代表性选择产生 | C1b：选择直接计算loss的代表anchor子集；未选节点仍可能通过图传播/代表关系影响学习 | 训练后在原图对全体节点编码并做线性分类；原文和消融已核，实际负池、每anchor预算及权重插入分母待核 | 训练后在原图对全体节点编码并做线性分类；原文和消融已核，实际负池、每anchor预算及权重插入分母待核 |
| [GCL-LRR](w005_methods/GCL_LRR.md) | T1：节点实例对比；T4：节点—原型对比；T6：整体低秩约束 | R-shared节点与原型任务共同作用；低秩项不是新的节点对比对象 | GCL-LRR读原图H，LR-Attention是训练后另行变换的读出；原文v2与公开代码不一致，类数及联合实现待核 |
| [SMHCL](w005_methods/SMHCL.md) | T1：不同hop视图的同节点身份对比；T7：真实标签分类CE | 多hop观察由同一编码路径生成；监督CE与自监督项联合训练 | 不是严格无监督预训练；作者原文核心已核，标签使用和实验描述存在内部矛盾 |
| [GradGCL](w005_methods/GradGCL.md) | T1：基础GCL节点比较；T6：节点表示对应的梯度向量比较 | 梯度向量是由当前表示目标产生的另一比较对象，不是参数梯度/训练历史；二阶可微路径未核 | 基础编码器读出继承原方法；原文已核，代码和实际梯度回传待核 |
| [DNGCL](w005_methods/DNGCL.md) | T3：节点—图摘要互信息；T6：不同节点的观察变化比例约束；T7：原始节点与增强观察的判别（非节点身份InfoNCE） | 差异约束与global MI共同塑造表示；负对象包含corruption，不是全部传统真实节点负 | 原图节点表示用于作者分类；原文正文/代码不完整，MI符号和完整训练目标待核 |
| [HAGCL](w005_methods/HAGCL.md) | T1：GRACE式节点身份对比；T6：表示方差、跨视图相关/协方差约束 | R-shared；学习掩码生成观察，属性恢复项虽计算但不进入主encoder loss | 最终读原图编码器；固定代码核心路径已核，正式全文/作者主表及掩码梯度边界待核 |
| [MASS](w005_methods/MASS.md) | T1：特征/结构两种表示中的同节点匹配，其他真实节点为负；T4：节点—语义原型置信度目标；T6：语义分配一致性；T7：图边平滑约束 | R-fusion：最终拼接特征与结构表示；多投影头、codebook、结构MLP和GCN联合训练；代码按真实多标签类别数设置语义头 | 最终拼接特征表示与结构表示；原文和代码已核，但真类数进入预训练且下游是非线性MLP，属于邻近方法 |
| [CDLG](w005_methods/CDLG.md) | T1：同节点同通道跨视图身份比较，节点置换负属于该身份任务；T5：固定节点索引、置换通道的通道区分目标 | 节点身份与通道区分共同训练共享DisenGCN；负对象含真实节点和通道维度 | 最终拼接所有通道，冻结线性分类；预印本和代码已核，代码负损失、置换固定点及读出协议边界保留 |
| [GTCA](w005_methods/GTCA.md) | T1：GCN/NodeFormer跨编码器同节点正；T2：拓扑与两路近邻交集形成额外真实节点正关系；C1a：逐节点选择额外正候选 | R-independent/R-fusion：两编码器共同承担一个多正节点对比目标，最终按权重和融合；关系选择本身离散，不直接求导 | 两路原图归一表示加权和后冻结；原文及代码已核，分块索引差异和有效anchor数影响待核 |
| [Local-GCL](w005_methods/Local_GCL.md) | T2：anchor与图邻居的局部正关系；全图节点提供全局竞争质量 | C1：随机Fourier特征近似全体节点核竞争；不是负样本筛选/删除 | 原图节点表示冻结线性评价；全文已核，源码/核参数及严格协议待核；不等同普通跨视图身份InfoNCE |
| [MERIT](w005_methods/MERIT.md) | T1：跨视图身份比较；T1：同视图/跨视图及跨网络真实节点竞争 | R-target：online/EMA target；cross-view和cross-network任务共同更新online，target停止梯度 | 原图与扩散图online pre-projector表示相加；原文与代码已核，论文分母与代码合并分母不同，公开test-guided选checkpoint |
| [SSD](w005_methods/SSD.md) | T1：同节点在线—目标匹配；T2：原图邻居正关系及其他真实节点竞争；T6：在线两观察MSE | R-target：共享online encoder + EMA target；MSE与对比路径对在线表示作用不对称 | 按数据集读取原图online GCN或self-loop GCN；摘要和代码已核，正式全文/消融及评价模式待核，异配图动机不直接推广 |
| [IDEAL](w005_methods/IDEAL.md) | T2/T7：两视图共同保留边为正、非共同边为负的二元关系判别 | R-shared；主路径为跨视图边关系BCE，不是普通同ID InfoNCE；其他定义loss不在默认路径 | 冻结原图encoder节点H；摘要和主代码已核，结构重构式目标属于邻近机制，正式全文/消融待核 |
| [Contrast-Reg](w005_methods/Contrast_Reg.md) | T1：基础GCL身份对比；T7：原始/腐化表示相对随机参照的二元判别 | 辅助判别与原NCE共享GNN；腐化样本不是传统真实节点身份负，但基础GCL负池保留 | 作者冻结节点表示分类；正式全文与消融已核，官方实现/具体基础配方集成待核 |
| [POT](w005_methods/POT.md) | T1：基础GCL身份InfoNCE；T6：同一节点正与平均真实负差向量的鲁棒稳定判别 | R-shared；NCE作用于投影Z，POT作用于编码表示H；不改变负候选身份 | 原图encoder冻结线性读出；原文及GRACE核心代码已核，理论下界及公开评估split顺序有问题 |
| [ControlG](w005_methods/ControlG.md) | T3：node-subgraph局部对比；T6：跨视图表示相关/去相关约束；T7：链接预测、属性恢复及分区分类等任务 | C4：SENSE/PLAN/CONTROL将共享编码器的任务更新分配到不同训练block；这是时间调度，不是共享梯度加权或逐节点路由 | 冻结共享GCN节点表示；作者稿及消融已核，无普通节点身份负任务，属于一般图SSL邻近方法 |
| [Architecture Matters](w005_methods/Architecture_Matters.md) | T1：GRACE身份对比的正项/负项作用消融；NO Pos仍保留分母中的跨视图同ID项 | 这是对基础目标隐式机制的拆解，不是提出一套新的多任务方法 | 冻结原图H线性分类；原文和代码已核，构造时传入真实类别数但预训练loss未用，消融配置不是完全单变量 |
| [UGCL（ICDM2022）](w005_methods/UGCL_2022.md) | T3：anchor节点与自身n-hop上下文表示比较，其他真实节点为竞争对象 | 主/辅助编码器提供不同传播参照；训练与最终传播读出算子存在差异 | 原图主H与A^n传播表示平均；作者稿和代码已核，正式最终版、测试隔离和参数选择未认证 |
| [GraphTCM](w005_methods/GraphTCM.md) | T3：任务池中的DGI/node-global与SubG-Con/node-subgraph目标；T7：其他重建/预测任务；T8：八项任务独立训练、迁移可访问性测量与后融合（元层过程） | R-independent/R-fusion：任务表示独立预训练，迁移探头估计可访问性，combiner在任务后融合；不是共享encoder联合多任务GCL | 多任务表示组合；作者稿和代码已核但默认实现有缺口，任务池含预测/重建，不是直接合规GCL |
| [AutoSSL](w005_methods/AutoSSL.md) | T2：PAIRSIM/PAIRDIS节点对关系目标；T3：DGI节点—全局互信息；T7：图划分/属性聚类伪标签预测及节点对关系分类形式 | C5：ES或元梯度根据伪同配性代理调整全局任务权重；不是逐节点路由或时间课程 | 共享GCN输出；论文和代码已核，真实标签/类别数不用于任务搜索，但不含传统节点身份负样本任务 |
| [PARETOGNN](w005_methods/PARETOGNN.md) | T3：MI-NG节点—全局与MI-NSG节点—子图比较（后者保留真实节点负）；T6：RepDecor表示去相关；T7：特征重建与边预测 | C5：MGDA每步协调共享encoder梯度，任务头按各自目标更新；权重可能为零 | 共享GNN节点表示；论文和主要代码已核，只有五项任务中的一项是传统节点负对比，且任务池含重建/预测 |
| [C-AFGCL](w005_methods/C_AFGCL.md) | T2：一阶邻居正/其他真实节点负的局部对比；T3：全局传播信息补全；T7：属性重建 | 三分支任务组织可确认，但参数共享、负池和联合梯度细节未知 | 最终读出和冻结线性协议未核；出版社摘要/框架片段，部分证据 |
| [MS-CIA](w005_methods/MS_CIA.md) | T1/T3：node、subgraph、graph三种粒度任务 | 任务是否独立、各自正负对象、共享梯度及是否使用InfoNCE均未知 | 最终节点读出、负池、K和冻结线性均未核；作者摘要/二级索引线索，不计已核多任务机制 |

### 2.3 F-R18–R22：节点—全局、邻域、子图及多粒度对象

| 资产 | 任务映射 | 控制/表示组织 | 读出与证据边界 |
|---|---|---|---|
| [HyperGCL](w005_methods/HyperGCL.md) | T1：三个不同超图视图间的跨视图节点级对比任务；T7：真实标签CE | 三项NetCL任务共享部分模型并共同优化；每项均有节点正负集合 | 节点表示用于下游；完整原文已核，但总目标含真实标签分类CE，不是严格无监督方法 |
| [MDGCL（Multiple Graph Diffusion）](w005_methods/MDGCL_MULTIPLE_DIFFUSION.md) | T1：PPR/Markov扩散视图中的同节点跨视图身份InfoNCE | 扩散改变节点可接触的结构范围，但没有独立global/global或node/global任务 | 冻结原图节点表示Logistic Regression；完整原文和消融已核，属于“多视图+单一任务” |
| [MHVGCL](w005_methods/MHVGCL.md) | T1：不同hop view中的同节点跨视图正关系 | 多跳传播范围形成不同观察；目前无证据证明增加独立群体/图级任务 | 负池、标签协议、冻结读出未核；摘要和后续论文引用级证据 |
| [Topology-Preserving Hypergraph GCL](w005_methods/Topology_Preserving_Hypergraph_GCL.md) | T1：图/超图结构视图间的节点身份对比；T6：结构敏感梯度修正 | 一个节点级对比任务加结构修正，不是图级和超图级两项独立对比 | 负样本在可见附录中为节点表示；主文、完整标签协议和冻结读出仍部分待核 |
| [DGI](w005_methods/DGI.md) | T3：节点patch表示—全图summary互信息判别 | 单图负样本来自特征行打乱后的corrupted patch；不是其他真实节点干净embedding | 冻结节点patch表示Logistic Regression；原文和作者代码已核 |
| [MVGRL](w005_methods/MVGRL.md) | T3：两视图间对称local-global互信息任务 | 两个独立GNN编码器分别产生节点表示与全局summary；单图负对象来自corruption | 最终两视图节点表示相加后线性分类；原文和作者node代码已核 |
| [DIMP](w005_methods/DIMP.md) | T3：DGI式节点—全局summary任务 | 编码器用互动式/通道差异消息传递，但没有独立community对比任务 | 继承DGI式腐化负；论文与公开实现部分核 |
| [DGSI](w005_methods/DGSI.md) | T3：node-global、node-local-neighborhood；T6/T7：结构互信息与边关系约束 | 多个互信息目标联合；负样本主要来自corrupted graph，不是传统真实节点负 | 完整原文已核，代码未取得；含边预测/重构，不属于项目核心合规方案 |
| [SPAN](w005_methods/SPAN.md) | T3：谱增强视图中的local-global MI | 两视图编码后与全局summary比较；作者代码负分支为corruption | 最终两视图节点表示拼接；原文与代码已核，主要贡献是谱增强而非新任务 |
| [MVMI-FT](w005_methods/MVMI_FT.md) | T3：跨视图local-global及common local-global；T7：邻接重构；T6：差异约束 | 多个编码器/表示分支共同学习；MI负为corruption，重构非边负服务于边目标 | 最终多个节点分支平均；完整预印本和代码已核，但test-selection问题和重构任务边界明显 |
| [GMI / GMI++](w005_methods/GMI.md) | T3：节点表示—局部support graph互信息；T6/T7：结构关系与重构约束 | GMI++用PPMI影响局部support权重，不是额外DGI式全局summary任务；负样本为corruption近似 | Logistic Regression读节点表示；论文与GMI-mean代码已核，代码test-selection及重构边界保留 |
| [SubG-Con](w005_methods/SubG_Con.md) | T3：中心节点—自身context subgraph摘要的triplet/ranking比较 | N-mismatch：负对象为错配的真实子图摘要，不是其他真实节点embedding InfoNCE | 冻结节点表示用于节点分类；原文和作者代码已核 |
| [G-Zoom](w005_methods/G_Zoom.md) | T1：micro节点身份对比；T3：meso节点—邻域、macro节点—采样子图 | 三项任务共享GNN；micro使用真实节点负，meso/macro用corrupted目标节点；对象层次不同 | 作者节点分类结果，冻结/测试隔离细节仍需核；原文和消融已核 |
| [HDMI](w005_methods/HDMI.md) | T3：node-global；T5：node-attribute；T3/T5联合对象的node-summary-feature目标 | 三类MI估计任务，负样本由corruption构造；multiplex版本再融合不同关系层 | 多层attention融合；原文与作者主要代码已核，非传统真实节点负方法 |
| [DCLN](w005_methods/DCLN.md) | T2：高阶邻居为正、按当前相似度rank选择真实节点负的节点关系目标；T3：DGI式node-global corruption；T5：特征维度间比较 | C1/C4：按当前节点相似度rank区间逐步改变实际负候选，代码有课程安排 | 原文全文缺失，主要依据作者代码；负池和读出细节按代码证据，不冒充完整论文核验 |
| [HeGCL](w005_methods/HeGCL.md) | T1：异构outline-node与meta-path-node的同节点跨视图匹配 | 负对象是随机错配的其他真实节点表示；多个meta-path分数拼接进入一个BCE目标，不是图级独立对比 | 图级readout主要用于下游图分类，不是额外graph contrast；摘要和作者ACM/Molecule代码已核，正式全文待补 |
| [InfoGraph](w005_methods/InfoGraph.md) | T3：多图场景的local node patch—所属graph summary互信息 | 负对象是batch中其他真实图summary，不是单图中其他节点 | 图级表示用于图分类；原文和代码已核，数据任务与单图节点GCL不同 |
| [SUGAR](w005_methods/SUGAR.md) | T3：子图—整图summary互信息；另有监督图分类和RL pooling | 负对象是其他图的子图summary；真实标签进入分类CE和pooling reward | 图级监督读出，不是无监督节点级GCL；原文和代码已核 |
| [GraphLoG](w005_methods/GraphLoG.md) | T3：graph-instance、node-centered subgraph-instance；T4：层次prototype语义比较 | 多图数据集上的层次对象任务与在线EM；不同层次负对象单位不同 | 下游微调GNN而非冻结节点线性；原文和代码已核，不是单图节点方法 |
| [MUX-GCL](w005_methods/MUX_GCL.md) | T1：最终层节点表示与另一视图不同GNN层表示跨层比较 | 多层表示是同一节点身份任务的不同参照；C2按拓扑patch affinity软化真实节点负贡献 | 最终只读最后一层节点表示；原文、消融和代码静态核查已做，缺失依赖/配置及test-selection边界保留 |
| [h-GCL](w005_methods/h_GCL.md) | T1/T3：node、local、global不同层次正向对应；online/target表示承担不同参照角色 | R-target；摘要/算法预览可见多层次目标和L_OC/L_MI，但不能从预览推断完整负池或梯度 | 最终读出和冻结协议待核；正式摘要/引言及算法预览级证据 |
| [UGT-GCL](w005_methods/UGT_GCL.md) | T2：nearest-neighbor正样本构造与多尺度表示参与 | C1：邻居正样本选择；摘要未说明具体负对象单位、候选池或不同尺度是否构成独立任务 | 最终读出、标签/类别数与负池均待核；TKDE摘要级证据 |
| [USAF-GCL](w005_methods/USAF_GCL.md) | T3：global/local语义来源形成结构正与邻居正；T6：pseudo-homology一致性 | 全局/局部语义表示共同参与；pseudo-homology的target究竟如何生成仍有标签措辞歧义 | 负池、真标签/类数边界和冻结读出未核；出版社摘要级证据 |

### 2.4 F-R23–R29：逐节点组织、跨层表示、群体任务与阶段组织

| 资产 | 任务映射 | 控制/表示组织 | 读出与证据边界 |
|---|---|---|---|
| [NHGMI](w005_methods/NHGMI.md) | T1：meta-path/schema跨视图同节点匹配；T2：每个节点另选多个相似真实节点作为正关系，并筛选真实节点负候选 | C1：按节点相似度生成positive/negative mask；同时有inter-view和intra-view目标 | 最终只读meta-path聚合表示，schema分支只训练不读出；异构图，外部相似度依赖缺失，test-selection泄漏 |
| [DiGCL](w005_methods/DiGCL.md) | T1：不同Laplacian扰动强度下重复同一节点身份InfoNCE | C4：全局epoch-level pacing改变任务条件，不改变任务语义；同一encoder顺序训练 | 冻结表示Logistic Regression；论文和代码负池不一致，研究对象为有向图 |
| [AdaGCL+](w005_methods/AdaGCL_Plus.md) | T1：监督标签正负节点分类/对比；T7：根据batch loss调整edge-drop rate | C4/C6：监督训练loss反馈改变增强强度，不是无监督GCL任务调度 | 监督节点分类；摘要和SAINT/Cluster-GCN代码已核，不计无监督方法 |
| [MLG-CPC](w005_methods/MLG_CPC.md) | T1：feature-level同节点跨视图MSE；T4：prototype-level对比；T6：feature covariance/orthogonality及cluster assignment/statistics consistency | 多表示空间分别优化，但共享整体模型参数；不等同节点InfoNCE加两个辅助loss | 最终cluster assignment；原文与消融已核，K依赖真实类别数，聚类邻近 |
| [GCL-GATH](w005_methods/GCL_GATH.md) | T1/T2：结合拓扑和属性选择邻居正样本；边级自适应增强改变观察 | C1：逐节点positive-neighbor选择；现有预览没有证明逐节点任务路由 | 负池、标签/K及冻结读出未核；摘要/图示/算法预览级 |
| [ML²-GCL](w005_methods/ML2_GCL.md) | T2：单图中anchor与k-hop邻居为正，其他真实节点为负；正样本按LLE权重 | C1a：确定k-hop正候选；C2：LLE权重改变已选正pair的贡献；负候选均匀，单一任务 | 冻结节点Logistic Regression；原文和作者代码静态核查，存在负对角线/零权重补集和checkpoint问题 |
| [UGCL（IJCAI2025）](w005_methods/UGCL_IJCAI2025.md) | T1：同节点跨视图身份对比；其他真实节点同/跨视图负 | C2/C6：同一pair uncertainty同时控制增强边保留与真实节点负权重；不新增独立语义任务 | 冻结读出与K-means超参需进一步核；原文已核，U_ij公式/文字有不一致 |
| [M3P-GCL](w005_methods/M3P_GCL.md) | T1：priority/supporting两种表示的同节点跨视图身份对比，其他真实节点负 | 表示角色由label-derived edge homophily选择，违反项目无标签预训练要求 | 冻结节点表示分类；原文和代码已核，但view-role选择不合规 |
| [SAGCL](w005_methods/SAGCL_AAAI2026.md) | T1：FT/FP/LLM不同阶段表示间同节点匹配；shuffle真实节点形成负关系 | R-fusion：NodeMoE逐节点混合不同来源专家表示；不同阶段表示作为训练参照，不是逐节点任务路由 | 最终读取GNN feature-propagation表示，LLM/专家表示不直接读出；论文和部分代码已核，TAG专用 |
| [GRASS](w005_methods/GRASS.md) | T5：node-attribute inclusion/non-inclusion比较 | 节点—属性二部关系构成正负对象；不是node-node InfoNCE，也无传统其他节点embedding负池 | 下游节点表示读出与公开代码差异需保留；原文/代码已核 |
| [SCGAT](w005_methods/SCGAT_2026.md) | T1：ICP/ICD同节点InfoNCE；T4：ICD节点—ICP社区中心CE；T6：hub-aware正则 | 群体中心是额外学习对象；具体K、真实节点负池和损失公式未核 | 最终社区检测，不是冻结线性节点分类；出版社摘要/框架片段 |
| [RCLG](w005_methods/RCLG_IJCAI2026.md) | T1：节点身份InfoNCE；T6：cluster assignment对齐；T7：邻接/邻居关系BCE。prototype attention仅是表示上下文来源，不是独立对比任务 | 原型主要作为global attention的key/value上下文，不是独立node-to-prototype对比 | 代码K依赖真实类别数，含邻接BCE，最终聚类评价；正式论文和代码已核 |
| [MSCH](w005_methods/MSCH_ASOC2026.md) | T3：graph-to-node；T1/T2：node-to-node；另有self-supervised clustering | C4：先执行graph-to-node，后加入node-to-node和clustering；伪簇指导样本选择与难度权重 | 负池、K和冻结读出待核；出版社摘要/Highlights/引言片段 |
| [CGWD](w005_methods/CGWD_KBS2026.md) | T1：节点跨视图同身份正，负对象为其他伪簇centroids；T4：cluster-centroid跨视图对比 | R-shared node/cluster双层目标；节点负对象被centroid替代，不保留传统真实节点embedding负 | K依赖真实类别数，最终聚类；代码有高置信索引严重疑点 |
| [HALO](w005_methods/HALO_IJAR2026.md) | T1：同节点跨视图正，其他真实节点进入分母；T6：swapped assignment consistency | C2：cluster assignment差异改变节点pair logits贡献；不是过滤同群负或新增centroid NCE | K预设真实类别数，聚类读出；摘要/Highlights与作者代码静态核查 |
| [MHGC](w005_methods/MHGC_IPM2025.md) | T1：node-node；T3：node-subgraph与subgraph-subgraph；T6：cluster assignment KL | C2：BMM/伪簇关系调节不同对象层次pair贡献；三个任务共享模型 | node-node任务保留真实节点负，另两任务负对象为子图；K取真实类别数、聚类评价，代码路径与正式版对应待核 |
| [RGC](w005_methods/RGC_MM2023.md) | T1：节点身份InfoNCE与其他真实节点负；T4/T6：cluster KL、群体状态和奖励 | C5/C6：RL在有界候选K范围选择群体数；群体状态训练Q网络，不是独立node-to-prototype InfoNCE | 最终聚类评价且代码用NMI选best K；论文和代码已核 |

---

## 3. 跨W复用资产：纳入F地图但不复制主文档

下列方法在F的关联报告中被实际调用或对C1–C6判断有直接作用。主文档仍属于原分支；F这里只记录与学习任务地图有关的作用，避免把“被引用”当作F新发现。

### 3.1 E分支：群体、成员及多层次任务

| 资产 | 对F地图的任务增量 | 重要边界 |
|---|---|---|
| [gCooL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/gCooL.md) | T1节点身份InfoNCE + T4节点—社区中心目标 + T6社区分配DeCA；节点真实负持续保留 | 共享GCN；原配置K接近真实类别数，代码中分配/中心路径存在detach，不能与HomoGCL的可微关系反馈混为一谈 |
| [HomoGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/HomoGCL.md) | T1身份对比 + T2邻居正关系贡献调整 + T6原图软分配同配一致性目标 | 同组/邻居筛选改变实际负候选；分配从当前表示在线重算，代码可微路径与gCooL不同 |
| [CSGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CSGCL.md) | T1节点身份InfoNCE；固定社区强度加到候选pair logits | 真实节点竞争保留；不是独立community contrast，固定社区不等于在线任务反馈 |
| [DPCAC](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/DPCAC.md) | T1节点身份对比 + T4双分区node-community目标；同组负项降权 | 多种群体关系同时组织节点负与群体目标；公开配置K依赖真实类别数，需保留项目适配边界 |
| [S3-CL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/S3_CL.md) | T1多尺度节点身份结构对比，真实节点负按不同DPMM伪原型筛选；T4 node-to-prototype语义softmax | 论文层面未知K、真实节点负和原型任务并存，最接近F的交叉条件；公开main代码未实现论文完整路径 |
| [IGCL-CS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/IGCL_CS.md) | T4节点—群体成员对齐及community-centroid竞争 | METIS分区比例不依赖真类数，但以centroid替代传统节点负；作者代码EMA方向与论文相反 |
| [NCLA](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/NCLA.md) | T1同节点跨头匹配 + T2真实邻居多正关系；非邻居真实节点进入负向比较 | 多头/邻居权重不能自动称独立语义任务；最终拼接表示 |
| [MTGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MTGCL.md) | T1全局同节点跨视图身份任务 + T2树邻接节点正关系任务 | 两任务都保留真实节点负；局部树任务消融跨数据集有反例 |
| [MLGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MLGCL.md) | T1节点身份真实负对比 + T3图级summary对比 | 图级负由corruption构造；最终仍读节点表示 |
| [M3SGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/M3SGCL.md) | T3多结构视图、sampled subgraph及online/target多路径对比 | 真实负池、EMA/stop-gradient和最终读出仍有缺口 |
| [LS-GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/LS_GCL.md) | T3：node-subgraph、node-global与subgraph-global对象间的triplet/ranking比较 | 三组负对象均为其他真实节点对应表示；作者下游有少量标签微调，不等同冻结线性 |
| [ASP2023](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/ASP_2023.md) / [AMPGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/AMPGCL.md) | 多种节点级任务/分支共同更新表示，含真实节点比较及辅助关系目标 | 具体每项任务、负池和最终读出按E主文档核验；不把模块数量直接算作独立任务数量 |
| [SPGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/SPGCL.md) | T2：原图邻边中按低能量特征相似度采样邻居正关系，其他真实节点为负；无同节点跨视图身份正 | 正样本质量选择与群体成员可靠性不同；代码评价与论文有差异 |
| [CAP](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CAP.md) | C1社区代表子图筛选正样本，异社区真实节点为负 | 论文无标签预训练，但下游监督微调，不是严格冻结线性 |
| [HCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/HCL.md) / [HPoolGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/HPoolGCL.md) | T3多尺度节点—图summary；池化层次中保留节点与原图目标/被舍弃节点的比较 | 负对象多为corruption或池化节点，不自动等于传统全量节点负 |
| [MUSE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MUSE.md) / [Community-CL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/Community_CL.md) | 节点身份、社区分配或社区层次目标在不同方法中承担不同作用 | 需按各自主文档区分社区检测、聚类数和最终读出，不把同名“community task”统一处理 |

### 3.2 B分支：负样本集合和关系组织对F的补充

| 资产 | 对F地图的任务增量 | 重要边界 |
|---|---|---|
| [ProGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/ProGCL.md) | T1原身份对比不变；C1a选择额外混合负表示，C2按可靠性后验与相似度权重化真实负 | 不删除原有负样本；可靠性后验不是真实类别概率 |
| [GRAPE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GRAPE.md) | 学习节点对关系矩阵，并将关系用于不同方案的负样本屏蔽或正样本增加 | 关系矩阵估计与群体分配不同；论文/代码方案需分开 |
| [NML-GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/NML_GCL.md) | T1真实节点对比，另学习负度量网络并交替更新 | 负度量是训练系统中的可学习对象，不是预先固定的语义标签 |
| [PNS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/PNS.md) | T1身份正项保留；C1a先过滤并用DPP选择负key集合，C2按anchor—key分数调节被选负项贡献 | DPP作用于负集合选择，不等于InfoNCE分母中存在负—负直接比较 |
| [NegAmplify / AdNGCL v2](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/NegAmplify.md) | T1身份对比；C1a按难度池组织负key候选并动态改变参与数量 | 多个难度池可共同进入同一分母，不自动等于独立对比任务 |
| [E2Neg](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/E2Neg.md) | C1b从全图选择代表中心节点作为直接训练anchor，并围绕中心构造局部结构观察 | 代表选择、子图构造与真实负样本机制需拆开；不能用中心数替代负池证据 |
| [SGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/SGCL.md) | T1节点跨视图关系用结构平滑的正/负mask形成平方误差目标 | 真实节点对保留，但不是普通InfoNCE分母 |
| [NeRS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/NeRS.md) | T2一阶/二阶结构关系形成带符号的节点目标，并与跨视图身份对齐共同训练 | 负关系可具有负目标质量，不能当普通非负权重 |
| [CGDS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/CGDS.md) | C1每个节点的正、负、fuzzy候选集合随课程边界扩展 | 样本集合变化不等于CurGL式逐节点任务路由；标签使用和实际loss仍待核 |
| [HCHSM](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/HCHSM.md) | T3 node-global与node-subgraph上下文任务；T7 node-level corrupted-view判别；逐级筛选困难节点 | 负样本主要是corrupted views，不是传统真实节点负；筛选改变任务参与节点 |
| NCLA（E主文档） | T1同节点跨头匹配 + T2邻居多正关系与真实节点负 | 同时作为B/E/F交叉资产，唯一主文档归E |

---

## 4. 全量映射后的关键辨析

1. **多视图不自动构成多任务。** Sp2GCL、LCN、MUX-GCL、MHGCL-HA、MDGCL、DiGCL等可在多个来源/尺度上执行同一节点身份目标；应记录为任务条件或表示来源变化，而非按视图数量计loss任务。
2. **多个loss不自动等于多个对比任务。** HALO的assignment consistency、ASPECT的门控BCE、HAGCL的方差/协方差、POT的稳定性目标都不是新的节点身份InfoNCE；需要按被约束对象和梯度路径记录。
3. **群体信息进入学习的地方不同。** S3-CL筛选真实节点负候选并增加node-to-prototype任务；HALO改变节点pair logits贡献；DCMSL同时调节节点负项并增加community contrast；CurGL改变节点当前执行的任务；CGWD以centroid替代节点负。这些不能统一称为community contrastive。
4. **节点—上下文任务的负对象不一样。** DGI/MVGRL等常用corruption negatives；SubG-Con用错配node-subgraph；InfoGraph用其他图summary；MHGC的subgraph任务用其他子图表示。不能把它们统一计作传统真实节点负样本。
5. **样本选择、pair权重和任务路由是三个不同控制位置。** NHGMI/ML²-GCL/GCL-GATH主要改变候选或正样本参与；HALO/UGCL/DCMSL/MUX-GCL改变pair贡献；CurGL按节点分配任务。
6. **时间变化也不是一种机制。** DiGCL改变同一身份任务的视图条件；CurGL改变节点任务；MSCH分阶段加入任务；AutoSSL改变全局任务权重；PARETOGNN协调共享梯度；ControlG分配任务block时间；这些不能合并成“动态课程”。
7. **共享编码器不保证所有任务都有效影响最终表示。** 需核对detach、EMA、离散检索、目标网络、分支optimizer和最终readout。辅助分支不进入最终输出，也可能经共享编码器或分布匹配影响主表示；反之，代码中被detach的目标不一定产生参数梯度。
8. **最终读出必须独立记录。** 融合表示、最后一层、投影前H、两路平均、拼接、聚类assignment和后融合表示是不同结果。作者“linear evaluation”也不自动意味着符合本项目测试隔离和固定encoder协议。

## 5. 本轮未完成事项

- 本轮未重新阅读84份文档中的每篇原文/代码；映射复用了既有主文档和R1–R29报告。单篇证据缺口仍按各主文档标记。
- C-AFGCL、MS-CIA、h-GCL、UGT、USAF、GCL-GATH、MSCH等摘要/预览级证据不因进入地图而升级。
- F分支存在与E分支重复或共享归属的DCMSL、LCN、Str-GCL等资产，仍待W005总协调确认唯一主文档和合并策略；本轮不修改E/B分支。
- 这份矩阵覆盖F本地84份资产及F实际复用的一组B/E资产，不等于整个B/E方法库全量映射。


---

## R3反向压力审查补充：任务角色、目标梯度与负对象细分（2026-11-28）

R3反向检查了本矩阵T1–T8、C1–C6、R-shared/R-independent/R-target/R-intermediate/R-readout及N-real/N-group/N-context/N-corrupt/N-mismatch标记。原索引能够表达现有84份本地资产的主要学习方式，不需要新增互斥任务类别或改变T/C代码定义。

后续使用矩阵时，显式补充以下字段：

1. **节点角色与参与范围：** 当前任务的anchor集合、positive/negative key集合、子图/群体上下文成员、仅通过消息传播影响表示的节点，以及代表anchor子集。C1候选选择、C3逐节点任务分配、代表anchor选择和key池筛选不可混为一谈。
2. **目标来源与梯度路径：** 目标来自固定图关系、online表示、EMA/teacher、伪原型、assignment、corruption或其他任务输出；是否stop-gradient、哪些参数接收梯度、是否交替更新。R-target需与具体目标来源和更新方向一起记录。
3. **任务耦合方式：** 多个anchor—negative项共享同一分母、独立loss联合反传、共享候选但使用不同目标分布、pair权重调节、逐节点路由、时间/阶段调度、独立预训练后融合。

### 负对象标记补充

现有N-context继续细分node-subgraph、node-global和graph-summary等对象。新增两个描述子类：
- **N-edge：** 非边节点对在edge existence/reconstruction等边级目标中的负关系；不是传统节点身份InfoNCE负。
- **N-feature：** 特征边缘分布样本或feature-dimension竞争对象；不是其他真实节点embedding负。

以上是矩阵字段的精化，不改变R2已完成的84份资产映射，也不表示C1–C6文献穷尽。


---

## F-S3.1 R3反向压力审查修订（2026-11-28）

R3针对高风险方法回查后，修订了上述任务标签和控制机制。关键原则：

1. T标签按**正关系/实际比较对象及优化要求**判断；N-real/N-corrupt/N-context/N-mismatch描述负对象单位，二者正交。节点—子图任务即使使用真实节点负，仍属于T3；邻居正关系即使以其他真实节点作负，仍属于T2。不能仅凭“分母里有其他真实节点”将任务归为T1。
2. T3细分node-neighborhood、node-subgraph、node-global/graph；T6区分assignment、分布匹配、表示统计/低秩与稳定性约束；T7区分重建/预测、节点对关系分类和腐化观察判别。T8是独立任务预训练后的迁移估计/后融合等元层过程，不是一个预训练loss。
3. C1细分正负候选/key选择与直接训练anchor子集；C3只表示不同节点执行不同任务。E²GCL/E2Neg代表anchor子集，CurGL代表任务路由，不能混称。
4. 另增R-fusion表示职责：区分concat、sum/mean、attention/gate和独立任务预训练后融合，并记录是否可学习、是否参与联合梯度及是否进入最终readout。
5. ControlG按block分配任务执行时间，属于C4；不是C5共享梯度组合。ML²-GCL同时包含候选正邻居集合（C1a）与LLE pair贡献权重（C2）。

具体纠正详见[W005-F S3.1 R3反向压力审查报告](W005_F_S3_1_R3_REVERSE_PRESSURE_AUDIT_2026-11-28.md)。


### R3补充：负对象单位与表示融合示例

- **N-edge**用于非边/错误边等节点对关系负对象；它不等同N-real节点embedding负。
- **N-feature**用于属性、特征维度或学习通道负对象；它不等同N-real。
- **R-fusion**应记录实际算子及训练位置：Sp2GCL平均、FB-GCL attention、ASPECT逐节点gate、GTCA加权和、MASS拼接、SAGCL NodeMoE、GraphTCM任务后融合等。融合算子是否可学习、是否接受loss梯度以及是否进入最终readout必须分别记录。
