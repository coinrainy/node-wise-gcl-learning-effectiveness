# W005-F R29 — 定向覆盖补强与阶段重新评估

日期：2026-11-28  
状态：**部分完成（覆盖补强目标基本完成；MSCH细节仍待新来源）**。新增HALO（2026）和CGWD（2026）单篇主文档，新增MSCH（2026）部分证据文档；完成对F当前阶段、C1–C6覆盖与后续研究方式的重新判断。未开展方法构思、完整F方向综合、选题或实验。

## 1. 本轮为什么不再做宽泛论文搜索

F已经完成R1–R28。R14建立C1–C6专项覆盖地图，R15–R17补强C1/C2，R18–R22扩大节点/邻域/子图/群体/全局对象任务，R23–R26补充逐节点样本选择、任务分配、表示职责和训练动态，R27–R28进一步研究节点身份任务与群体任务的共同组织。

重新检查main AGENTS、W005整体路线、F STATE、F覆盖审查和R23–R28报告后，判断：
- F不是刚开始文献研究；已有大量不同学习组织的直接/邻近证据和完整论文文档。
- F还没有完成方向内部知识整合，不能说C1–C6已充分覆盖，也不能直接进入W005跨方向整合。
- 继续无边界增加论文会延续“论文越多、但整体认识没有转化”的风险。
- 目前最值得补强的是：群体关系如何实际改变节点比较（C5），不同粒度任务如何在训练过程中加入/协作（C6），以及这些机制与最终节点表示的联系（C2/C3/C4）。

因此R29采用**定向补强 + 阶段检查**：只补入对上述缺口有实质增量的2026年方法，不重新搜索“未知K+真实节点负”宽泛组合，也不以新增论文数量作为目标。

## 2. 新增方法一：HALO（IJAR 2026）

新增[HALO单篇方法文档](w005_methods/HALO_IJAR2026.md)。

**论文：** Yuchen Zhu et al., *HALO: Hardness-Aware Bilevel-Inspired Contrastive Graph Clustering*, International Journal of Approximate Reasoning 193 (2026), 109657. [DOI](https://doi.org/10.1016/j.ijar.2026.109657) · [作者代码](https://github.com/H1nkik/HALO)。

### 2.1 实际学习组织

作者代码包含两种图观察：一条使用PPR/diffusion邻接，另一条使用随机删边邻接；两种观察均加入Gaussian feature noise。共享编码器输出节点表示z1/z2，cluster head输出软分配c1/c2。

节点级对比目标的实际计算：
1. 计算所有跨视图节点表示的cosine similarity矩阵。
2. 计算每一对节点的cluster assignment向量L1差异。
3. 将assignment差异和节点相似度组合成pair weight。
4. pair weight作用于节点相似度logit。
5. 同一节点跨视图为正，其他真实节点跨视图表示仍进入负样本分母。

因此HALO**保留传统真实节点负样本**，但不再把所有负节点以同样的相似度贡献进入分母。群体分配关系改变的是节点对比较的实际贡献，而不是把同群节点全部屏蔽，也不是用cluster centroid替代节点负样本。

此外，Sinkhorn处理后的两视图分配通过swapped assignment consistency loss共同训练。该项是分配一致性目标，不是第二个node-to-prototype InfoNCE。

### 2.2 适配边界

- 作者代码按数据集手动设置n_clusters，属于已知类别数配置，不满足项目未知真实类别数要求。
- 训练每轮计算ACC/NMI/ARI/F1，但代码返回最后一轮聚类结果；没有冻结线性分类。
- 代码中assignment pair weighting与swapped assignment consistency的职责可以核实，但不能将其称为两个独立的节点/群体对比任务。

**F方向价值：** HALO补足C2/C5：群体分配关系可以改变传统节点负样本的pair contribution，而不必改变负对象身份。这与S3-CL按伪原型过滤负候选、DPCAC对负样本加权、IGCL-CS替换节点负样本的机制均不同。

## 3. 新增方法二：CGWD（KBS 2026）

新增[CGWD单篇方法文档](w005_methods/CGWD_KBS2026.md)。

**论文：** Shengxing Bai et al., *Cluster-Guided and Weight-Decorrelated Contrastive Network for Graph Clustering*, Knowledge-Based Systems 347 (2026), 116322. [DOI](https://doi.org/10.1016/j.knosys.2026.116322) · [作者代码](https://github.com/shengxingbai/CGWD)。

### 3.1 两种不同粒度的对比任务

论文和代码确认：
- node-level：同一节点跨原图视图/特征kNN视图为正；其他伪簇中心作为负样本。
- cluster-level：同一高置信群体中心跨视图为正，不同群体中心在同视图和跨视图中作为负样本。
- 两项任务共享节点编码器；另加encoder weight decorrelation正则。

这是真正的双对象级对比任务，但需要准确说明：**它的node-level负对象是群体centroid，而不是其他真实节点embedding**。因此不满足项目保留传统节点负样本的要求。

### 3.2 公开代码与项目边界

- \`paramData.py\`按数据集预设cluster_num（Cora=7、CiteSeer=6、AMAP=8、BAT=4、EAT=4、UAT=4），对应真实类别数；不满足无真实类别数要求。
- 代码每轮使用真实标签聚类ACC更新best结果，存在标签指标参与checkpoint/结果选择；最终为聚类评价，不是冻结线性分类。
- 公开代码在高置信节点选择处存在严重静态疑点：\`np.argwhere(high_confidence < threshold)[0]\`只取第一个匹配索引；随后\`len(class_num)<2\`时跳过该轮更新。根据当前函数返回形状，high_confidence为每个节点一个距离值，因此该语句会只选一个节点，后续意图中的多群体高置信集合很可能无法形成。未运行，且作者代码提交早于期刊正式发表；不据此推断最终论文实验必然使用该缺陷代码。

**F方向价值：** CGWD补足C2/C3/C4，提供节点与群体承担不同anchor/negative对象、共享编码器共同更新的清楚例子，同时作为“群体任务存在但传统节点负样本被替代”的重要反例。

## 4. 新增方法三：MSCH（Applied Soft Computing 2026，部分证据）

新增[MSCH单篇方法文档](w005_methods/MSCH_ASOC2026.md)。

**论文：** Lijuan Zhou et al., *Multi-scale Contrastive Learning with Cluster-aware Hard Sample Mining for Attributed Graph Clustering*, Applied Soft Computing 193 (2026), 114758. [DOI](https://doi.org/10.1016/j.asoc.2026.114758) · [出版社页面](https://www.sciencedirect.com/science/article/pii/S1568494626002061)。

### 4.1 已确认的任务组织

出版社摘要、Highlights和Introduction确认：
- graph-to-node contrast：比较局部节点表示与全局图表示；
- node-to-node contrast：节点之间的对比；
- self-supervised clustering：生成高置信伪簇；
- 高置信伪簇指导正负样本选择，cluster difficulty用于调节pair weight；
- 训练先只执行graph-to-node contrast，之后加入node-to-node contrast与self-supervised clustering，以减少早期伪标签噪声影响。

这为C4/C5/C6补充了一个新的组合：不同粒度的比较对象并存，群体信息参与样本选择，且不同目标按阶段加入。

### 4.2 仍未核实

出版社页面全文/PDF本轮返回403，未找到可确认作者代码。以下内容不能补猜：
- graph-to-node任务的精确anchor、positive和negative对象；
- node-to-node任务的分母是否保留全部其他真实节点embedding；
- “different cluster centers as negatives”具体作用于哪个目标；
- K-means/伪簇数量是否使用真实类别数；
- 训练阶段切换的具体epoch/触发条件；
- 最终冻结读出。

作者报告六个属性图聚类数据集，平均ACC较最强对比方法提高1.2%；这是聚类结果，不是冻结节点分类结果。

**判断：** MSCH是C4/C6的部分证据资产，暂不计作保留传统节点负样本的直接合规方法。只有获得新全文/补充材料/代码时才继续补核，不重复尝试受限页面。

## 5. R29最重要的横向认识

本轮进一步区分了三种此前容易混为一谈的群体参与方式：

| 方法 | 群体信息实际作用 | 节点真实负样本 | 是否独立群体对比任务 |
|---|---|---|---|
| **HALO** | cluster assignment关系调节节点对logit贡献；另有assignment consistency | 保留，其他跨视图真实节点均进入分母 | 没有独立centroid contrastive loss |
| **CGWD** | 节点与群体中心、群体中心彼此承担不同对比任务 | 不保留，node-level negative由centroid替代 | 是，node-level与cluster-level两项 |
| **MSCH** | 高置信伪簇指导样本选择/难度权重；graph-to-node与node-to-node分阶段加入 | 未核 | 有不同粒度任务，精确损失关系待核 |
| **S3-CL（E复用）** | 伪原型筛选节点负候选，另有node-to-prototype语义对比 | 保留，按不同伪原型筛选 | 是，独立语义目标 |
| **RGC（R28）** | 群体状态/奖励参与K选择，cluster KL影响encoder | 保留 | 没有独立node-to-prototype InfoNCE |
| **MHGC（R28）** | node/node-subgraph/subgraph-subgraph三个对象任务共同训练 | 保留节点级负，但另两任务使用子图对象 | 是，多对象对比 |

这张表的关键不是评选哪篇最好，而是揭示：群体关系可以改变候选集合、改变每个节点对的贡献、成为新的比较对象、形成独立群体任务，或仅控制训练阶段。它们对应不同的梯度路径和表示学习要求。

## 6. 重新评估F方向当前阶段

### 6.1 当前阶段定位

依据W005整体路线，F目前仍属于A部分：分方向理解成熟方法及其内在联系，尚未完成F方向内部知识整合；更没有进入W005跨方向整体整合、方法选题或实验阶段。

但R29之后，F的研究状态应从“开放式论文拓展”转为“方向内部知识整合准备/启动”，不再以每轮继续扩大论文池为默认工作方式。

### 6.2 C1–C6当前覆盖判断

| 专题 | 当前证据基础 | 还存在的问题 | 是否足以进入方向内整合 |
|---|---|---|---|
| C1 学习任务及比较要求 | RELGCL、RGRL、C2F、SimGRL、Local-GCL、ML²-GCL、UGCL等 | 不同目标与基础GCL任务的整体联系尚未形成统一认识 | 是，未覆盖部分留在地图 |
| C2 多任务协作 | FB-GCL、MERIT、Contrast-Reg、POT、MUL、C-AFGCL、MS-CIA、S3-CL、HALO等 | 直接GCL作者消融与真实梯度作用证据不对称 | 是，需要区分强弱证据 |
| C3 表示职责与最终读出 | 多表示空间、训练参照、在线/目标编码器、最终读出已有较广证据 | 仍有部分论文公式/实现和读出缺口 | 是 |
| C4 多粒度对象 | node、neighbor、subgraph、community、global、prototype已有多种案例 | 部分论文仅摘要证据，任务对象定义不完整 | 是 |
| C5 逐节点组织 | NHGMI样本选择、CurGL任务分配、ML²-GCL/UGCL关系组织、HALO pair weighting | 普通同配属性图中符合全部约束的直接实例仍少 | 是，但需明确证据不足 |
| C6 训练动态 | CaliGCL、CurGL、DiGCL、AutoSSL、MSCH等 | 课程、目标渐进加入、任务权重和增强日程的实现证据不对称 | 是，但不能宣称充分 |

### 6.3 我的独立判断

F的研究积累已经足以支撑一次方向内部知识整合。

理由：
1. 六个专题均已存在多个实质不同的学习方式，而非只依赖某一两篇代表论文。
2. 关键概念边界已经形成，例如样本选择不等于任务分配，群体辅助不等于群体独立对比，训练参照不等于最终读出。
3. 已经积累了足够多的直接方法、邻近方法、实现反例和项目历史证据。
4. 当前剩余缺口主要是部分论文的精确实现/消融，以及少量C5/C6直接方法不足。这些应保留为整合中的证据缺口，而不是继续无限扩大搜索的理由。

**这不代表F方向覆盖充分，也不代表已经找到了值得实现的方法。** 进入内部整合是为了理解现有知识及发展空间，不是提前确定方向或候选。

## 7. 下一阶段建议：F方向内部知识整合

下一轮不再默认开展R30式泛化论文拓展，而是进入F方向内部整合第一轮。建议按以下顺序组织：

### F-S3.1：建立统一学习任务地图

将现有C1–C6证据放到一张端到端GCL学习过程地图中。地图不是按论文名分类，而是按实际学习行为组织：

- 节点身份及不同比较要求；
- 正负样本候选与实际参与；
- 节点、群体、子图、全局等不同比较对象；
- 不同表示空间与训练参照；
- 多个任务的共享编码器、梯度作用及最终读出；
- 任务在训练过程中的加入、退出、交替和动态反馈。

每个机制必须说明anchor、positive、negative、分母、作用表示和最终读出；证据不全处保留未知。

### F-S3.2：比较不同学习方式的实际差别

重点比较：
- 相同节点身份目标在不同表示空间执行；
- 节点身份目标与群体/子图目标共同训练；
- 群体关系直接改变节点负样本的候选或权重；
- 多个对象层次分别建立对比任务；
- 逐节点任务分配与训练时间课程；
- 训练参照与最终节点表示的分工。

不仅比较公式，还要理解梯度实际流向、作者消融和项目历史结果。

### F-S3.3：整理发展空间与证据缺口

在真实机制地图基础上，提出多个可继续发展的学习问题和成熟方法入口。区分：
- 已有方法充分覆盖的学习方式；
- 有先例但仍可继续发展的宽泛方向；
- 证据不足、需要补核的具体方法；
- 有实际价值但不符合项目任务约束的邻近方法。

不把某篇论文的局部创新点直接包装成我们的新方法，也不因已有先例就排除整个方向。

### F-S3.4：方向内阶段复盘

判断F方向的知识是否达到交给W005总协调整合的质量。若某个关键专题仍明显缺少证据，再开展定向补核；否则结束无边界论文拓展，转入W005跨方向整合。

**建议：下一轮启动F-S3.1，不再继续泛化搜索。** 用户仍可要求回到某个专题补充论文，但不把论文覆盖本身作为默认目标。

## 8. 仓库更新

R29新增：
- [HALO_IJAR2026.md](w005_methods/HALO_IJAR2026.md)
- [CGWD_KBS2026.md](w005_methods/CGWD_KBS2026.md)
- [MSCH_ASOC2026.md](w005_methods/MSCH_ASOC2026.md)

同步更新F方法索引、C1–C6覆盖审查、STATE、LOG及main共同研究基础、W005总协调状态。

本轮没有修改B/E研究状态，没有开展Suitable实验或训练，没有正式选题。
