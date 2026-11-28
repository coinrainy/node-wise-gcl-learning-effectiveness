# W005-F R28 — 未知群体数量下的节点负样本与多层次任务组织

日期：2026-11-28  
状态：**部分完成**。复用E分支S3-CL并补核其伪原型过滤负样本；新增RGC、RCLG、MHGC三份单篇方法文档；补充检索MSCH、HALO、CGEN等2025–2026近邻方法。未进入方法构思、整体综合、选题或实验。

## 1. 本轮任务

承接R27，重点寻找：
- 群体/原型数量不依赖真实类别数；
- 同时保留真实节点embedding负样本；
- 群体、原型或局部结构对象确实承担不同学习职责；
- 尽量有普通属性图节点表示学习及线性评价证据。

本轮特别区分：
1. 群体原型作为对比目标；
2. 群体归属用于筛选真实节点负样本；
3. 群体中心作为注意力上下文；
4. 群体状态/奖励用于选择K；
5. 节点—子图、子图—子图等不同对象之间的对比。

这些机制都可能出现在同一论文中，但不能统一称为“群体对比”。

## 2. 最重要的既有资产交叉发现：S3-CL（AAAI 2023）

复用[E分支S3-CL主文档](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/S3_CL.md)，不重复建档。本轮重新对照AAAI正式PDF §3.2–3.3、§4.1–4.2，补充确认其负样本机制的精确条件。

### 2.1 未知K与节点身份负样本同时存在

S3-CL使用DPMM进行Bayesian non-parametric prototype inference：
- 由节点表示和当前原型中心迭代推断成员分配；
- 当节点到最近已有中心的距离超过阈值时创建新原型；
- 原型数量由推断结果决定，不预先输入真实类别数。

结构对比项Lstr在不同传播尺度之间对同一节点建立正关系，负对象是其他真实节点的增强表示。论文§4.1进一步明确：**每个节点的负样本从被分配到不同原型的节点中选择**，而不是无差别使用所有其他节点。

因此它保留了真实节点embedding负样本，但候选池受当前伪原型分配过滤：
- 不同原型节点参与负向竞争；
- 同原型节点不进入该anchor的结构负池；
- 伪原型错误可能造成负样本误排除或错误纳入，不能把伪分配视为真实类别。

### 2.2 独立的节点—原型语义目标

语义项Lsem将节点表示与其所属原型作为正向关系，所有推断原型进入softmax分母。它直接更新共享encoder，与Lstr共同优化：

\[
L=\gamma L_{\mathrm{str}}+(1-\gamma)L_{\mathrm{sem}}.
\]

因此S3-CL同时具有：
- 真实节点之间的实例负样本竞争；
- 节点与群体原型之间的语义判别；
- 数据驱动、未知K的原型形成。

这比“先聚类再将伪标签用于样本选择”多了一项独立的node-to-prototype语义目标。

### 2.3 作者评价与实现边界

论文使用独立Logistic Regression开展linear evaluation，报告Cora 84.5±0.4、CiteSeer 74.6±0.4、PubMed 80.8±0.3、Amazon Photo 89.0±0.5、Coauthor CS 93.1±0.4、ogbn-arxiv 72.8±0.3。这些是作者结果，不是本项目复现；论文文字说明linear evaluation，但所有冻结/验证/测试选参细节并未在本轮重新认证。

E分支已有代码审计发现作者公开main路径与论文不一致：
- main路径的结构loss将同一embedding传入两侧，未执行论文的跨尺度/跨视图结构对比；
- main路径使用固定KMeans，默认K=3，没有调用论文DPMM动态推断；
- 动量encoder与动态原型代码存在于其他模块，但没有在主脚本中形成论文Algorithm 1的完整执行路径；
- 未找到完整对应的冻结线性分类代码路径。

**本轮判断：** S3-CL是当前已核论文中最接近R28目标的完整方法之一；它在论文层面同时满足未知K、真实节点负样本、node-to-prototype独立语义目标和linear evaluation四项核心特征。但作者公开主脚本不能忠实复现该论文方法，因此不能将其代码当成已验证实现，也不能直接当作项目合规基线。

### 2.4 对R27的修正

R27曾写“目前没有找到已确认同时满足未知类别数与真实节点负样本的完整方法”。这一表述过宽：S3-CL已在E分支研究，但R27没有把它重新放入F的这一交叉问题中比较。**这是跨分支知识调用遗漏，不是文献领域没有先例。** R28已修正这一判断，并补回E分支S3-CL主文档的负样本过滤细节。

## 3. 新增方法一：RGC（ACM Multimedia 2023）

新增[RGC单篇方法文档](w005_methods/RGC_MM2023.md)。

**论文：** Yue Liu et al., *Reinforcement Graph Clustering with Unknown Cluster Number*, ACM Multimedia 2023. [DOI](https://doi.org/10.1145/3581783.3612155) · [论文](https://arxiv.org/abs/2308.06827) · [作者代码](https://github.com/yueliu1999/RGC)。

### 3.1 学习过程

- 两个节点视图经编码后，同一节点跨视图为正，其他真实节点embedding为负。
- encoder目标还包含cluster assignment sharpening loss，使用当前聚类分配引导节点表示。
- K-means得到群体中心，节点表示和群体中心共同构成强化学习状态。
- Q网络选择下一轮K；奖励同时鼓励群体内部紧凑和群体中心之间分离。
- Q网络通过经验回放学习K选择策略。

RGC的群体机制不是独立的node-to-prototype InfoNCE，而是“节点/群体状态—K选择—群体质量奖励”闭环；cluster KL项则直接更新encoder。

### 3.2 代码核查

- 官方代码的InfoNCE构造2N×2N真实节点embedding相似度矩阵，仅屏蔽对角线，跨视图同节点为正，其他节点为负。
- K由Q网络在2–10的候选范围内选择；因此它不是无限制的非参数聚类，而是有界K动作空间。
- K策略的奖励不使用真实标签；但代码每轮计算NMI/ARI，并在多个策略选择的K中按NMI更新best_cluster。最终报告的K受到真实标签指标选择影响，存在test-guided选择问题。
- 代码中数据集特定初始K会在训练前被随机K覆盖，之后由策略选择；不能只看到初始参数就判断训练依赖真实类别数。
- RGC仅报告聚类指标，没有冻结编码器后的线性节点分类。

**判断：** RGC是“未知K + 真实节点负样本 + 群体状态/奖励”的第二个重要论文先例。它补充了S3-CL没有的动态K决策机制，但不提供独立的群体对比目标，也没有项目所需的冻结线性评价。

## 4. 新增方法二：MHGC（Information Processing & Management 2025）

新增[MHGC单篇方法文档](w005_methods/MHGC_IPM2025.md)。

**论文：** Tao Ren et al., *MHGC: Multi-scale hard sample mining for contrastive deep graph clustering*, IPM 62(4), 104084 (2025). [DOI](https://doi.org/10.1016/j.ipm.2025.104084) · [作者代码](https://github.com/sodarin/MHGC)。

### 4.1 三种不同对象的对比任务

作者代码的较新train_v2路径构造原图与边修改图两个视图，并为每个anchor通过RWR采样局部子图。模型联合计算：

- **node-node：** 同一真实节点跨视图为正，其他真实节点为负；
- **node-subgraph：** anchor节点与其对应子图表示跨视图为正，其他子图表示为负；
- **subgraph-subgraph：** 同一anchor的子图表示跨视图为正，其他子图表示为负。

三项任务共享同一模型/encoder并联合更新。BMM根据聚类损失估计样本置信度，再通过伪簇关系与相似度差异调整三种对象层次的pair权重。

这是真正改变比较对象单位的多任务组织，不只是把多层节点表示拼接或重复执行同一个node-node InfoNCE。

### 4.2 适配边界

作者代码的cluster_num由\`len(unique(label))\`取得，cluster layer直接使用该维度；因此使用真实类别数。公开脚本每个epoch按聚类ACC选择最佳结果，没有冻结线性分类评价。仓库包含train.py和train_v2.py两个不完全相同的路径，且最后代码提交早于2025期刊发表，不能假设它们与最终论文表格完全一致。

**判断：** MHGC是C4/C5很有价值的多对象任务先例，但不是未知K或项目合规方法。

## 5. 新增方法三：RCLG（IJCAI 2026）

新增[RCLG单篇方法文档](w005_methods/RCLG_IJCAI2026.md)。

**论文：** Lei Zhang et al., *Robust Contrastive Graph Clustering with Adaptive Local-Global Integration*, IJCAI 2026. [正式论文](https://www.ijcai.org/proceedings/2026/357) · [作者代码](https://github.com/vege12138/w2)。

### 5.1 表示职责

- 多传播深度的局部节点表示由attention自适应融合；
- 动态群体中心作为global attention的key/value，为节点表示提供全局语义上下文；
- 节点InfoNCE和邻居关系目标共同训练，并加cluster assignment alignment。

**重要区分：** RCLG的群体中心是表示路径中的注意力上下文，不是独立的node-to-prototype contrastive loss，也不是community-community contrastive task。

### 5.2 代码边界

- 作者代码从真实标签直接设置\`opt.num_classes\`，以此确定群体中心数量；公开K-means也使用这一K。
- 代码的InfoNCE保留其他真实节点负样本。
- 论文描述neighbor-supervised loss；公开Train.py则使用BCEWithLogitsLoss对原图邻接进行监督，属于邻接重建/预测式目标，与项目排除的核心预测/重建任务冲突。
- 全局中心参数注册/更新与论文所述jointly learned centers存在实现差异。
- 评价每轮使用真实标签聚类指标并追踪最佳结果，没有冻结线性节点分类协议。
- 代码最后提交时间为2025-05，早于IJCAI 2026正式版，需区分论文和公开实现。

**判断：** RCLG是多尺度局部表示与全局原型上下文协同的近年案例，但不能作为未知K、无预测任务或冻结线性节点分类的直接证据。

## 6. 2025–2026其他相关线索

本轮还补充了以下出版页面证据，但尚未取得足以还原全部损失/负池/K选择的完整实现，不将它们计为已核完整方法：

| 方法 | 已确认的学习组织 | 当前未知/边界 |
|---|---|---|
| **MSCH**（Applied Soft Computing 2026） | 高置信伪簇指导样本选择；graph-to-node与node-to-node多尺度对比；按聚类难度调节pair权重 | 不同簇中心被列为负样本；真实节点负池是否同时保留、K如何确定、冻结读出未核 |
| **HALO**（International Journal of Approximate Reasoning 2026） | 两种cluster-level structural signals与instance-level similarity共同构造bilevel hardness；使用OT对齐assignment | 实际负样本单位、K规则、是否保留传统真实节点负和冻结读出未核 |
| **CGEN**（2026） | local/global双视图；attribute-confused与inter-cluster prototype-confused两类hard negatives | 是否另有传统真实节点embedding负池、群体数是否依赖真实类别数、冻结读出未核 |

这些线索显示，2025–2026的图聚类研究持续在发展cluster-aware sample selection、multi-scale object comparison和cluster-level uncertainty，但不能只凭摘要把它们归为满足项目要求的节点级GCL。

## 7. 横向比较：当前真正覆盖到的不同机制

| 方法 | K来源 | 真实节点负样本 | 群体/多层次任务的实际作用 | 评价边界 |
|---|---|---|---|---|
| **S3-CL**（E复用） | DPMM推断未知K | 保留，但仅从不同伪原型节点采样 | node-to-prototype语义softmax，直接更新encoder | 论文linear evaluation；公开main代码不对应论文完整机制 |
| **RGC** | RL在2–10范围选择 | 保留，其他真实节点进入InfoNCE | cluster KL更新encoder；cluster state/reward训练K策略 | 聚类评价；代码用NMI选择best K |
| **gCooL**（E复用） | 原配方K接近真实类别数 | 保留 | node-to-community对比 | 原始K边界不合规 |
| **DPCAC**（E复用） | 公开配置K等于真实类别数 | 保留 | 双分区node-to-community中心任务 | 原始K及测试选择边界 |
| **MHGC** | 从真实标签读取K | 保留；另有真实子图负对象 | node-node、node-subgraph、subgraph-subgraph三任务共同训练 | 聚类评价、测试指标选轮次 |
| **RCLG** | 代码使用真实类别数 | 保留 | prototype仅作global attention上下文，另有邻接BCE和cluster KL | 预测/重建及K边界，不是直接方案 |
| **IGCL-CS**（E复用） | METIS partition ratio×N | 不保留节点负，改为群体中心负 | node-to-community成员对齐及community关系 | 无真实K，但节点负样本被替代 |

### 7.1 本轮最重要的研究认识

1. **未知K与真实节点负样本并非互斥。** S3-CL和RGC已经提供论文级先例，不能再把这一交集称为未被研究。
2. **未知K并不自动意味着群体任务真正参与节点表示学习。** RGC的K奖励主要训练Q网络；S3-CL的Lsem则直接对节点表示产生语义梯度，两者机制不同。
3. **真实节点负样本可以受群体关系约束。** S3-CL按不同伪原型筛选真实节点负样本；这与IGCL-CS把节点负样本整体替换为群体中心负样本有本质区别。
4. **多层次任务的对象单位必须说清楚。** MHGC的node-node、node-subgraph、subgraph-subgraph是三个不同对象关系；RCLG的prototype attention只是节点表示上下文，不应误称prototype contrastive task。
5. **公开代码忠实度和任务适配必须分别判断。** S3-CL论文层面非常接近目标，但主脚本不对应完整论文；RGC代码有真实节点负与K策略，但测试NMI参与K选择；MHGC/RCLG则有真实类别数或预测/重建边界。

## 8. 对R27结论的修正

R27“没有找到同时满足未知K与真实节点负样本的完整方法”是跨分支资产调用不充分造成的过宽结论。S3-CL已经在E分支，R28把它重新放入F的交叉问题中，确认其论文层面有：
- DPMM未知K；
- 按不同伪原型筛选的真实节点负样本；
- node-to-prototype语义对比；
- linear evaluation。

RGC进一步提供RL未知K与真实节点InfoNCE并存的另一种机制。因此，R28不再将“未知K+真实节点负”视作研究空白。接下来的研究需要更精确地比较：群体关系怎样参与节点表示更新、怎样改变真实负样本候选，以及最终读出是否仍服务于节点分类。

## 9. 本轮质量判断与下一项R29

R28部分完成。相较R27，本轮的主要增量是：
- 纠正了跨分支S3-CL遗漏，明确其论文级完整机制与代码不一致边界；
- 新增RGC，补充动态K策略与真实节点InfoNCE的共同组织；
- 新增MHGC，补充node/node-subgraph/subgraph-subgraph三种对象级联合训练；
- 新增RCLG，区分原型注意力上下文与独立原型对比目标，并核查其K和邻接BCE代码边界；
- 补充MSCH、HALO、CGEN等近年研究入口。

尚未完成：
- S3-CL和RGC的作者实现/评价边界仍阻止它们直接作为项目基线；
- MSCH、HALO、CGEN的完整负池和K规则未核；
- 还没有发现同时满足所有项目硬约束、且作者实现和冻结线性评价均充分可信的新方法。

**R29建议：** 不再重复搜索“unknown K + node negatives”这一宽泛组合。继续沿S3-CL、RGC、MSCH、HALO的引用链查找更具体的学习组织：伪原型如何改变真实负样本池、不同粒度对象是否各自形成独立目标、群体关系是否通过共享encoder直接反馈到节点表示，以及它们是否以节点分类而非聚类作为下游目标。对无法获得全文/代码的候选保持部分证据，不进入方法构思、整体综合或实验。
