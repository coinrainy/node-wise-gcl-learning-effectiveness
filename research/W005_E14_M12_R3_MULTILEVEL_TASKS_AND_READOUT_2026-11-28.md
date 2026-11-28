# E14-M12 第三轮补充：多层次任务单位与负样本比较

> **当前GCL术语说明（2026-11-29）：** 本报告保留当轮研究记录。涉及节点级跨视图同一实例匹配时，当前统一称“节点实例对比”；“其他真实节点负样本”不表示已知语义异类。多视图、多尺度、多粒度和层次化按具体对象与结构分别理解，统一规则见[GCL术语与研究内容全面复审](W005_E_GCL_TERMINOLOGY_AND_CONTENT_AUDIT_2026-11-29.md)。

日期：2026-11-28  
分支：phase2/w005-e-group-learning  
性质：原E14-M12第三轮的证据补充，不新增研究轮次  
主题：E4 多层次表示与读出；同时连接E2已完成的成员共同学习地图。  
范围：复用E分支已有LS-GCL、MLGCL、S3-CL、MTGCL、MGDRL、GSC/FOSSIL、HCL/HPoolGCL、CGKS、M3SGCL、Injective、SLGGCL等资产，并复用F分支G-Zoom。补核S3-CL、MLGCL、G-Zoom及2026年tree-guided MTGCL原文/证据。未新增独立论文主文档；未运行代码、复现或训练。

## 1. 本轮的判断对象

E4不能只按“单尺度/多尺度”“局部/全局”来分类。至少要分别问四件事：

1. **表示从哪里来：** 同一节点的多跳传播表示、原图节点表示、局部子图表示、邻域池化表示、图级/批次级摘要、聚类原型或粗化图表示。
2. **谁与谁比较：** 节点—节点、节点—邻域、节点—子图、节点—图、子图—子图、节点—原型、不同层次节点表示之间。
3. **正负关系如何组织：** 真实异节点、非成员节点、非重叠子图、腐化节点/图、不同伪簇节点、结构邻接/非邻接节点。不能将所有“negative”视为同一种竞争。
4. **训练信号最终落在哪里：** 哪些表示/参数接收梯度，哪些表示在推理时保留，最终节点向量是单视图、融合视图、混合传播、原图编码还是局部/全局拼接。

尤其需要区分：**多尺度表示不一定意味着多个尺度分别承担学习任务；多个尺度损失也不一定意味着最终读出保留多个尺度。**

## 2. 具有代表性的完整学习组织

### 2.1 G-Zoom：节点、邻域与采样子图三种比较对象

复用F分支 R21 主文档 [G-Zoom](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/G_Zoom.md)，本轮重新对照[arXiv全文](https://arxiv.org/abs/2111.10698) §IV–VI。

- **Micro：** 同一目标节点的两视图表示为正，batch中其他目标节点在两视图中的真实表示为负。保留传统节点实例负，但候选池大小为目标节点batch B，不是全图所有节点。
- **Meso：** 目标节点表示与另一视图中top-k重要邻居的池化表示为正；负对象是从随机打乱特征得到的腐化目标节点表示，不是其他真实节点。
- **Macro：** 目标节点表示与另一视图的采样子图摘要为正；该子图由B个目标节点、top-k邻居和补充随机节点组成。负对象仍是腐化目标节点表示，而非其他真实子图。
- 三项损失每轮同时计算并更新共享GNN及判别器，不是从micro到macro的阶段式课程；“progressive zooming”指比较对象的粒度。
- 推理表示为原图采样视图和PPR扩散视图的节点表示相加。论文报告linear node classification，10次运行；严格冻结实现及test隔离细节未全部展开。
- PPR top-k由固定邻居注册表提供，属于预先确定的邻域范围超参，并非训练中学习出的动态尺度。

作者Table IV：Cora Micro-only 77.3、Meso-only 83.7、Macro-only 83.4、完整84.7；去Micro 83.7、去Meso84.4、去Macro84.3。Coauthor-CS完整94.9，去Micro92.8、去Meso94.0、去Macro93.9。ogbn-arxiv完整70.1，去Meso70.2、去Macro70.1。作者结果说明多任务联合在多数数据上有增量，但各任务贡献大小并不一致，不能将三项任务都描述成稳定、同等重要。

**关键机制判断：** G-Zoom的macro是“节点—一个batch采样子图摘要”，不是子图—子图；meso是“节点—邻域摘要”，不是逐个邻居的多正样本InfoNCE。只有micro明确保留真实节点负样本，meso/macro使用腐化目标节点作为负对象。

### 2.2 MLGCL：节点实例对比任务与全图摘要任务联合

复用E分支 [MLGCL](w005_methods/MLGCL.md)，本轮核对[arXiv全文](https://arxiv.org/abs/2107.02639) §4–5。

- 先从原图拓扑结构得到节点表示，再构造feature-space kNN图作为第二种关系视图；两视图共享GCN。
- 节点级目标：跨视图同一节点为正，batch内其他真实节点为负，文字明确为两视图中的2(K−1)个真实节点负。
- 图级目标：对每个视图做mean pooling，原图与kNN图摘要为正；随机打乱节点特征得到两种腐化图摘要作为负。
- 总目标是节点级InfoNCE与图级摘要对比相加；推理只保留GNN节点表示，图pooling和投影头不用于最终节点读出。
- kNN中的k是邻居数，不是类别数；图级负是腐化图摘要，不是同一图中的真实节点或社区成员集合。

作者报告下游使用logistic regression，但early stopping如何选择最终分类器的细节不充分；预印本Eq.(11)节点InfoNCE分母的正项索引存在重复疑点，需保留公式边界。作者Table5节点+图目标优于单独节点或单独图目标（Cora84.4 vs node-only80.9、graph-only80.4），但数据增强本身也明显改变结果，不能将全部增益归因于多层目标。

**与G-Zoom的区别：** MLGCL比较节点—节点和图—图；G-Zoom比较节点—节点、节点—邻域和节点—采样子图。两者都保留真实节点级负，但全局/局部对象不同。

### 2.3 LS-GCL：同一目标节点的局部中心、局部摘要和全图节点

复用E分支 [LS-GCL](w005_methods/LS_GCL.md)，原文摘要及历史预印本已核。

对每个目标节点形成三个表示：
- 全图编码中的节点向量 \(g_i\)；
- 以该节点为中心的语义子图独立编码后的中心向量 \(l_i\)；
- 同一语义子图成员池化得到的摘要 \(s_i\)。

三个比较任务分别是局部中心—局部摘要、局部中心—全图节点、全图节点—局部摘要。不同任务的负对象既有其他真实节点，也有其他节点对应的子图摘要。

它不是三个独立encoder，也不等于把三个表示拼接。三种表示共同来自共享编码体系，但最终读出究竟采用哪一种或怎样融合，现有原文/代码证据仍不充分。v1公式的margin方向有印刷/优化方向疑点，作者代码仓库不可用，冻结线性协议未完全核实。

**价值：** 它比G-Zoom更直接地让同一个目标节点在局部与全图两个范围之间建立三角关系；但公式、读出及实现缺口限制了它作为直接项目底座的证据强度。

### 2.4 S3-CL：多跳节点表示与全局语义原型共同训练

复用E分支 [S3-CL](w005_methods/S3_CL.md)，本轮对照[AAAI 2023正式全文](https://ojs.aaai.org/index.php/AAAI/article/download/25898/25670)。

- Structural contrast：对同一节点的局部视图与多个高阶传播视图做InfoNCE。一个节点可对应多个跨尺度正表示，负样本从其他节点的增强视图中采样；语义伪标签还用于将负样本限制在不同推断原型的节点中。
- Semantic contrast：通过Dirichlet Process Mixture Model推断原型数量与节点伪标签，节点向其原型聚集；K由数据推断，不使用真实类别数。
- 两项损失共同更新简单共享encoder；原型分配通过EM式交替过程更新，推断使用momentum encoder。
- 最终节点表示使用混合阶传播特征得到的encoder输出，不是简单把所有高阶视图embedding拼接。作者报告独立linear evaluation，使用logistic regression。

作者Table3消融：Cora完整84.5，去structural83.3，去semantic82.2；CiteSeer完整74.6，去structural73.1，去semantic71.9；PubMed完整80.8，去structural80.0，去semantic79.3。作者配方中结构与语义任务互补有消融依据。

**重要区别：** S3-CL的“多尺度”主要是同一节点在不同传播范围的特征视图之间做节点级对比，再加原型语义任务；它没有显式构造node-subgraph或subgraph-subgraph对比对象。它是E3/E4交叉方法，不应被归为普通子图池化方法。

### 2.5 2026 tree-guided MTGCL：全局节点一致性与局部结构节点竞争

复用E分支 [MTGCL](w005_methods/MTGCL.md)，本轮补核[Springer正式全文](https://link.springer.com/article/10.1007/s40747-025-02219-7)。

- 全局路径：两个增强视图之间同身份节点为正，其他真实节点为负，标准双向节点InfoNCE。
- 局部路径：构造多跳BFS tree view，在树结构上以节点对为单位建立正负关系；非成员/非邻接真实节点作为负候选。该路径不是node-subgraph摘要对比，而是结构视图上的节点—节点局部判别。
- 两条路径共同更新共享GCN及投影头；树结构的hop数是超参，不是类别数。
- 论文采用L2 logistic regression进行节点分类，10% train、10% validation、80% test，超参用validation选择，未见test参与超参选择的描述。

**必须保留的原文定义疑点：** Eq.(2)把多尺度邻域边写成根节点到所有已访问节点的连接，但后文Eq.(15)又将树视图邻接节点作为正、把hop distance≥2的节点作为负。若Eq.(2)按字面构造，二者并不完全一致。局部损失的权重 \(w_{ij}=(p_i+p_j)/2\) 中，正文未充分解释 \(p_i\) 来源。故可以确认“全局真实节点负＋局部结构真实节点负”两条任务，但不能将其局部正负范围当作完全无歧义的实现定义。

另需注意：该论文题名缩写MTGCL与其他工作缩写可能重合；本分支 MTGCL.md 指的是 Du et al. 的 tree-guided 方法，不是跨拓扑的MCGRL。

### 2.6 其他已研究方法的定位

- **MGDRL：** 重叠ego-subgraph模糊聚合后做node-subgraph与subgraph-subgraph任务；非成员真实节点作为node-subgraph负，但没有独立node-node InfoNCE。E2/E4交叉参照。
- **GSC/FOSSIL：** 保留子图成员特征/内部结构并做运输匹配；FOSSIL额外加入真实节点InfoNCE，但负池和评价实现边界已记录。
- **HCL/HPoolGCL：** 多层池化/层次图表示与摘要判别；主要使用腐化或被舍弃节点等负对象，不等于完整传统node-node负池。
- **CGKS：** 图金字塔与粗粒度图之间pairwise contrastive，但原文损失、节点读出和负对象仍未核。
- **M3SGCL、Injective Multi-Scale GCL、SLGGCL：** 分别有多尺度子图Siamese、subgraph/graph/node三粒度目标、local-local/local-global目标的论文线索；但公式、实际负池、梯度或最终读出仍不完整。保留部分核查，不升级为完整证据。

## 3. 关键差别：尺度、对象与任务不能混为一谈

| 方法 | 主要比较对象 | 真实节点负样本 | 最终节点表示 |
|---|---|---|---|
| G-Zoom | node-node；node-neighborhood；node-sampled-subgraph | micro保留，meso/macro使用corruption | 原图与扩散图节点表示相加 |
| MLGCL | node-node；graph-graph | node任务保留，graph任务用腐化图 | GNN节点表示，丢弃graph readout |
| LS-GCL | local-center/local-summary/global-node三角关系 | 至少全图节点任务含真实节点负；其余为摘要负 | 具体最终读出未核 |
| S3-CL | 同节点多跳视图；node-prototype | 多视图InfoNCE保留其他真实节点负，并按伪簇过滤 | 混合阶传播后的节点表示 |
| tree-guided MTGCL | cross-view node-node；tree-view局部node-node | 两条路径均有真实节点负，但局部范围定义有歧义 | LR评价使用的具体输出表示仍需核 |
| MGDRL | node-subgraph；subgraph-subgraph | node-subgraph中有非成员节点负；无node-node InfoNCE | 冻结embedding+LR，具体视图输出需进一步核 |

从这些方法可以看出，至少存在三种不同的“多层次”：
1. **对象尺度变化：** 节点、邻域摘要、子图摘要、图摘要；
2. **关系范围变化：** 原图一阶边、多跳树结构、跨视图全局身份；
3. **语义组织变化：** 节点实例竞争、局部成员集合、全局原型/伪簇。

它们不是同一种创新，也不能只用“多尺度融合”概括。

## 4. 作者证据的共同限制与实际启示

- 多层次目标不自动带来独立收益。G-Zoom在不同数据集上的meso/macro增量大小不一；S3-CL结构/语义消融较稳定，但仍是作者配方；MLGCL图级任务的结果与feature-kNN视图构造同时变化；MTGCL树视图的消融在PubMed上甚至略降。
- 不同任务的负样本单位差异很大。G-Zoom只有micro保留传统真实节点负；S3-CL和MLGCL保留节点级真实负并另外加入原型/图级任务；tree-guided MTGCL的两条路径都使用真实节点负，但局部正负定义需澄清；MGDRL没有传统node-node任务。
- 不能将局部摘要、图摘要和社区原型当作同一类“global representation”。它们的形成对象、成员范围、正负对象和梯度分配均不同。
- 线性评价也要区分：论文报告LR不必然说明每个输出分支都被冻结、没有test选择或使用同一最终读出。具体边界保留在各方法主文档。

## 5. 当前E4判断与下一轮

**本轮完成了E4主要学习对象和任务单位的第一版比较地图，但E4尚未完成。**

当前已有充分代表证据说明E4并非简单的多尺度传播或多分支融合：节点—邻域、节点—采样子图、节点—图摘要、局部中心—子图摘要—全图节点、多跳节点视图、节点—原型、tree-view局部节点判别等学习方式均有真实先例。

仍需下一轮进一步检查：
1. 不同层次目标如何共同塑造最终节点表示：哪些分支只参与训练，哪些进入最终读出；是否有节点级信息被池化/融合后丢失。
2. 层次池化方法中，粗层对象是否真正形成独立学习任务，还是只改变编码器/节点采样；HCL、HPoolGCL、DCMSL及F分支MHGCL-HA/ASPECT/LCN/Str-GCL需要在同一维度比较。
3. 对于保留传统node-node负的完整方法，局部/全局辅助任务是否提供了可归因的额外收益；尤其要利用G-Zoom、S3-CL、MLGCL、tree-guided MTGCL的消融和已知反例，不把“更多损失”直接等同于更好的表示。

本补充与原[E14-M12第三轮报告](W005_E14_M12_R3_E4_MULTIGRANULAR_TASKS_2026-11-28.md)合并理解。E4的层次表示形成、跨层梯度和最终读出缺口将在方向内部整合时明确保留，不再另开E14-M12第四轮或继续无边界扩展。当前按STATE进入E方向内部知识整合。
