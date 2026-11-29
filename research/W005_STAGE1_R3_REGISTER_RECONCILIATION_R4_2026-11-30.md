# W005阶段1：202篇论文前序关系与贡献覆盖台账对照（R3-6 R4）

日期：2026-11-30  
分支：phase2/w005-open-gcl  
状态：**P184、P194两项R主入口完成主要前序关系核查；Pair/List与Triplet两类相对比较目标已明确区分。**

## 0. 本轮目标

本轮核查P184 RELGCL和P194 SimGRL的论文自身前序工作、目标来源、实际新增和与其他相对比较方法的边界。

---

## 1. P184 RELGCL：结构距离上的集合相对比较

### 1.1 作者明确的研究定位

RELGCL从对比学习的绝对相似性约束出发，指出图增强视图可能破坏原始图语义，节点间绝对相似度也难以可靠验证。作者进一步分析结构距离上的标签一致性衰减，并据此提出Pairwise与Listwise两种集合相对相似度目标。

论文引言回顾：
- DGI、GRACE、BGRL等图自监督/对比框架；
- SimCLR、MoCo及监督对比学习等视觉领域对比学习研究；
- 图结构中的同配/异配及随机游走理论。

实验部分将SUGRL、AFGRL、GraphACL和AUTOSSL作为对照，并指出它们主要关注局部绝对相似关系或同配引导的任务搜索。作者没有将这些方法描述为自身的直接算法前序。

### 1.2 真实贡献边界

RELGCL的核心新增不是首次提出triplet、pairwise ranking或结构邻居学习，而是：
- 根据节点到anchor的结构距离形成多个真实节点集合；
- 以集合内指数相似度总量构造近距离集合与远距离集合之间的比例；
- 提出Pairwise与Listwise两种不同的集合比较方式；
- 用阈值控制继续施加相对相似约束的范围。

因此，其前序关系应标记为：
- 图GCL基础方法及视觉对比学习属于问题背景和相关方法；
- SUGRL/AFGRL/GraphACL/AUTOSSL是作者明确比较的局部关系/任务设计路线；
- 当前没有证据支持RELGCL直接继承其中某一图GCL方法的损失或实现。

**证据边界：** 作者代码未取得，空集合、采样、归一化及实际默认参数仍待核。论文作者实验及Pair/List消融已核，但不等同于项目复现。

来源：[RELGCL正式IJCAI论文](https://www.ijcai.org/proceedings/2025/0358.pdf)、[RELGCL单篇方法资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/RELGCL.md)。

---

## 2. P194 SimGRL：单编码器、单负样本的图Triplet学习

### 2.1 作者明确的前序工作

SimGRL正式论文Related Work明确梳理了：
- **DGI与InfoGraph：** 受Deep InfoMax启发，通过不同层次表示间的互信息学习图表示；
- **GRACE、GraphCL、GCA：** 受SimCLR启发，使用双编码器/双通道、图增强和节点负样本；
- **BGRL：** 通过非对称Siamese结构去除负样本，但仍需要图增强；
- **Triplet loss：** 传统上主要用于有监督视觉表示学习，SimGRL将其改造为基于图邻接关系的自监督目标。

### 2.2 真实贡献边界

SimGRL的新增不是首次使用Triplet loss，也不是首次使用邻居正样本。它的实际组合是：
- 单一GNN编码器；
- 由图邻接关系为anchor采样邻居正样本和真实节点负样本；
- 每个anchor使用一个负节点；
- 以triplet hinge目标取代双视图InfoNCE；
- 不需要双视图随机图增强。

因此，最准确的前序关系是**跨领域Triplet loss向图自监督学习的适配**，并以GRACE/GraphCL/GCA和BGRL作为明确比较的图GCL路线。没有证据表明SimGRL直接继承其中某一图GCL算法的完整目标。

**证据边界：** 作者源码未取得；原文对负采样集合是否排除anchor/正样本存在表达不充分，空邻域、采样排重和严格评价实现仍待核。

来源：[SimGRL正式Springer全文](https://link.springer.com/article/10.1007/s40747-023-00997-6)、[SimGRL单篇方法资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/SimGRL.md)。

---

## 3. RELGCL与SimGRL：同属相对比较，不构成直接继承链

两者都不是标准双视图InfoNCE的简单变体，但实际目标明显不同：

| 比较内容 | SimGRL | RELGCL |
|---|---|---|
| 比较对象 | 单个anchor、一个正节点、一个负节点 | 按结构距离形成的多个正/负节点集合 |
| 目标形式 | Triplet hinge，距离差达到margin后停止该项优化 | Pairwise/Listwise集合相似度比例，达到阈值后限制继续优化 |
| 负样本参与 | 每个anchor采样一个真实节点负样本 | 远距离真实节点作为集合负向成员 |
| 学习关系 | 逐对距离间隔 | 不同结构距离集合的整体相对相似度 |
| 图视图 | 单图单编码器 | 单图单编码器 |
| 直接关系 | 未发现引用或算法继承证据 | 未发现引用或算法继承证据 |

因此，两者可作为相对比较目标下的并行方法研究，但不能把RELGCL描述为SimGRL的集合化版本，也不能将SimGRL简化为RELGCL的Triplet特例。两者的候选组织、损失形式、停止条件和梯度作用范围均不同。

---

## 4. 本轮台账更新

P184 RELGCL与P194 SimGRL更新为“主要前序关系已核”：
- RELGCL：已追溯其图GCL/视觉对比背景和局部绝对关系比较路线，未发现直接继承某一图GCL方法；
- SimGRL：已追溯DGI/InfoGraph、GRACE/GraphCL/GCA、BGRL及视觉Triplet loss来源，明确其图上适配机制。

更新后，明确标记“前序关系仍需逐篇核验”的R主入口由9项减少为7项：
P021、P038、P048、P050、P052、P062、P090。

**这7项仍只是台账中明确标记的子集，不是全部未完成工作的总数。** 其他专题条目仍需按资料状态和贡献覆盖要求逐项核对。

---

## 5. 下一步

R主入口中明确待核的剩余项目为P021、P038、P048、P050、P052、P062、P090。接下来先处理其中有完整原文但自身相关工作尚未逐项追溯的P021、P038、P048、P050；对P052、P062、P090则保留正式版本/审稿稿或全文受限的证据状态。

完成这7项后，再检查202篇台账中其他专题状态标记为资料受限、相邻参照或仅纳入第一轮综合的论文，不能把R主入口清单当成全部剩余工作。

本轮没有提出项目方法或实验方案。阶段1保持开放。

---

## 6. P090 GCLPS补充核查：出版社相关工作与潜在早期专利公开（2026-11-30）

R3-6 R3原先因P090完整论文和引用链不可访问而保留待核。本轮取得出版社索引的Introduction/方法概述文本，补充确认：

1. 作者引用GCA、JOAO讨论图增强，引用GDCL讨论伪簇负样本，引用NCLA讨论邻居正样本，引用GIB的local-dependence assumption。
2. **NCLA是最接近的节点正关系前序。** NCLA逐个利用邻居作为额外正样本；GCLPS进一步要求拓扑一跳关系与k-hop子图图核特征/结构相似条件同时成立，再取交集形成正关系。该关系是作者明确的问题递进和筛选细化，不是代码或完整算法直接继承。
3. GIB的local-dependence assumption是条件独立建模假设，不能直接推出一跳邻居与中心节点具有相同语义；不能将其当作邻居正样本的语义保证。
4. 检索到公开专利CN119202713A《基于语义感知进行正样本采样的引文网络分类方法及系统》，公开日2024-12-27，早于GCLPS可访问的2025-06-14预印本。专利描述与GCLPS在“一跳拓扑候选＋k-hop子图图核特征相似度＋正关系交集＋其余节点对负关系”方面高度相似。当前未发现论文作者与专利发明人/申请主体的直接重合，也没有证据证明双方存在影响关系。
5. 由于出版社可读内容未提供完整公式、权利要求逐项对应和作者实现，现阶段只能标记为**高度相似的早期公开技术方案/潜在prior-art线索**；不推断抄袭，也不作法律新颖性或侵权判断。专利不是论文，不计入202篇身份台账。

**P090状态调整：** 论文自身主要引用前序已恢复；其核心技术贡献存在早期近似专利公开，仍需逐项技术差异和权利要求对照；全文公式、损失分母、作者代码及冻结读出仍受资料限制。

来源：[CN119202713A](https://patents.google.com/patent/CN119202713A/zh)、[GCLPS单篇方法资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/GCLPS.md)。
