# W005：开放式方法候选的完整学习过程审查（第一轮）

- 日期：2026-12-01
- 分支：phase2/w005-open-gcl
- 工作性质：两个候选的完整学习过程审查、机制修订与方法发展
- 状态：候选一保留并修订；候选二的原始二分路由形式不保留，改写为待核查的节点自适应成员集合比较方式。均未确认新颖性或分类收益。
- 直接前序：[W005第一轮开放式方法发展](W005_OPEN_METHOD_DEVELOPMENT_ROUND1_2026-12-01.md)

## 一、本轮恢复范围与判断口径

### 1.1 恢复的研究资产

本轮恢复并使用：

- main：AGENTS、RESEARCH_TOPIC、DECISIONS、SHARED_METHOD_DEVELOPMENT、STATE；
- W005：STATE、README、RESEARCH_GUIDE、W005_RESEARCH_ROADMAP、LOG；
- W005阶段1及后续：R1六项共同GCL研究问题地图、202篇论文问题重组、R2-01/R2-02/R2-03及跨问题校准、B/E/F深入比较与遗漏补充、R3-04、MD-01/02/03；
- 第一轮两个方法候选及其首轮近邻方法核查；
- W001：成员支持节点对比、群体竞争、负样本重复竞争、代表集合选择等相关方法发展记录；
- W003：成熟GCL方法发展与完整学习过程比较记录；
- W004：R7共同特征共享与节点竞争、R8共同判别驱动的成员学习，以及179组实验阶段复盘；
- Suitable：2026-11-27《已有GCL实验的现象梳理》及W004历史实验复盘中已核实的结果和边界。

本轮没有重读全部202篇论文，也没有重新审计Suitable的全部179组训练条件或全部代码。主要复用已有完整方法文档、代码静态核查记录和实验复盘；材料未覆盖的细节仍标记为待核，不以概括补齐。

### 1.2 项目任务边界

继续面向真实同配属性图上的无监督节点级GCL；预训练不使用真实标签、真实类别数或标签派生监督；保留传统真实节点级负样本机制；主要评价冻结编码器后的线性分类。不预设GRACE为默认底座，不把预测、遮蔽重建或图传播与对比学习协同作为核心研究方向。本轮未获Suitable训练授权。

### 1.3 历史实验的使用原则

W001—W004和Suitable历史结果只作为研究线索，不作为方向级结论。每项历史证据分开检查：

1. 方法设计：原本希望改变什么关系、比较对象或学习行为；
2. 实现正确性：实际候选、损失、分母、梯度、参数更新和读出是否符合设计；
3. 实验设置：基线、模型容量、训练配置、独立编码器种子、数据划分、选参和测试隔离；
4. 结果解释：消融是否隔离核心机制，是否存在简单替代，结果能支持到什么程度。

不能把历史低分直接归因于方法思想，也不能把历史提升直接归因于某个模块。未核实处标记为证据不足。正面与负面结果采用相同标准。

## 二、总体审查结论

两个候选在第一轮报告中都写出了训练步骤，但原始描述还没有充分确定比较对象和学习目标。

- **候选一的核心想法可以保留，但“两个关系排序任务直接使用同一相似度空间”的版本存在来源冲突。** 若属性与结构对同一节点对给出相反顺序，一个共享相似度不可能同时满足两种严格排序。节点身份对比与关系排序也会对同一节点对产生方向不同的梯度。更合理的后续比较是：是否需要关系来源各自的比较空间，以及这些空间是否直接进入最终冻结表示。
- **候选二的原始二分路由形式需要修订。** “成员关系不一致就把所有成员逐个作为正样本”没有充分依据；“其他节点对应的群体表示作为负样本”也没有处理重叠成员集合造成的群体负样本问题。原方案不宜原样保留。
- 候选二中仍有一个可发展的具体问题：同一节点的局部成员集合，究竟应该先形成一个整体表示再与节点比较，还是先逐个比较成员、再汇总成员相似度？这与N2N、NCLA的成熟学习方式直接相关。更自然的修订是研究节点条件下的成员集合相似度聚合，而不是把群体整体和成员逐项定义成两个含糊的损失。
- 两个候选的学习对象不同：候选一改变不同关系来源如何组织节点间比较；候选二改变节点与局部成员集合之间的比较粒度。它们目前没有必须合并的理由。

本轮不选择最终主线，也不因历史实验表现对候选作方向级否定。

## 三、候选一：分来源的相对关系学习与节点身份对比

### 3.1 原始构思的实际学习要求

设属性关系为 \(r^x_{ij}\)，结构关系为 \(r^a_{ij}\)。对中心节点A：

- 属性关系认为B比D更接近A；
- 结构关系认为C比D更接近A；
- 节点身份对比仍然把A、B、C、D看作不同节点，其他真实节点继续参与负向比较。

这里不是把B或C直接转成身份正样本，而是希望在保留节点身份区分的同时，让节点表示反映不同来源支持的相对关系。

这一想法与R1的RQ1（节点间关系如何转化为正向联系和负向区分）及C1（多种学习要求怎样共同训练）直接相关，属于B×F交叉。它不是单独的负样本筛选，也不是简单增加邻居正样本。

### 3.2 关系来源与候选比较对象

属性关系可以由原始属性表示计算，例如归一化属性向量余弦相似度。结构关系可由原图结构接近程度计算，例如PPR行之间的相似度。二者是关系依据，不是标签，也不是已校准的同类概率。

不能对全图所有节点三元组直接排序。每个节点的候选范围需要有限、可解释，并且对两个关系来源尽量采用可比较的候选覆盖：

1. 从属性关系和结构关系各自较接近的节点中形成候选并集；
2. 为每个节点保留一个有限候选集合，必要时加入少量背景节点，以免候选只覆盖极相似区域；
3. 对每个来源分别计算节点在该中心候选集合中的相对顺序，而不是直接比较属性余弦与PPR数值的绝对尺度；
4. 只对关系顺序差异足够明确的节点对形成比较要求；关系分数接近、排序不稳定的节点对不应强行产生硬排序；
5. 每个中心节点抽取有限数量的比较对，避免所有三元组带来过大计算量及高连接节点的过度参与。

例如，对节点A，属性关系任务可形成“B比D更接近A”的比较；结构关系任务可形成“C比D更接近A”的比较。若属性和结构对B、C的顺序相反，则应保留这种来源差异，而不是提前合并成一个关系分数。

### 3.3 节点身份对比与相对关系排序是否冲突

需要区分两类冲突。

**第一类：身份区分与相对排序的梯度方向不同。**

普通节点身份InfoNCE中，A的跨观察同身份表示是正样本，其他真实节点是负样本。对B而言，身份任务会降低A与B的相似度。

但属性关系任务可能要求A与B的相似度高于A与D。它会提高A-B相对于A-D的分数。

这两种要求并非逻辑上必然不相容：身份任务要求同身份正样本优于其他节点，并不要求所有负节点之间具有相同相似度；相对排序可以在不超过身份正样本的前提下重新组织负节点之间的相对距离。

但在同一表示空间中，B的身份负向梯度与其属性关系排序梯度可能方向相反。其净作用取决于两类目标、温度、候选数量及梯度尺度，不能仅凭两个目标都合理就断言能够互补。

**第二类：属性排序与结构排序本身相互矛盾。**

若属性要求：

\[
s(A,B)>s(A,C)
\]

而结构要求：

\[
s(A,C)>s(A,B)
\]

那么同一个相似度函数不可能同时满足两项严格排序。这不是简单调节两个损失权重就能消除的逻辑冲突。

因此，原始候选不能把两种来源的排序无条件放入同一个相似度空间。

### 3.4 三种训练组织方式的比较

| 组织方式 | 实际学习过程 | 主要问题 |
|---|---|---|
| 共同表示空间 | 身份对比、属性排序和结构排序都使用同一节点表示及相似度 | 来源顺序冲突时存在直接目标冲突；适合作为最简单的比较版本 |
| 独立辅助投影 | 身份、属性和结构分别使用投影头，底层编码器共享 | 如果投影头不进入最终读出，关系任务可能主要改善辅助空间，最终节点表示未必获得对应收益 |
| 来源特定子空间进入最终读出 | 身份、属性、结构分别形成表示空间，各自承担对应任务，最终冻结表示由这些空间共同组成 | 可以保留不一致的关系顺序，但会增加表示维度和参数，需要证明不是单纯增加模型容量 |

当前更值得具体发展的，是第三种组织方式，而不是直接假设它一定最好。

一个可供继续研究的完整版本是：

- 两个常规图观察经共享GNN得到节点表示；
- 身份表示空间执行标准节点级InfoNCE，所有其他真实节点继续作为负样本；
- 属性关系表示空间执行属性关系支持的相对排序；
- 结构关系表示空间执行结构关系支持的相对排序；
- 三个表示空间共同构成最终冻结节点向量，训练结束后不丢弃关系表示空间。

可写为：

\[
z_i^{id}=g_{id}(h_i),\quad
z_i^x=g_x(h_i),\quad
z_i^a=g_a(h_i)
\]

\[
\mathcal{L}
=
\mathcal{L}_{id}
+\lambda_x\mathcal{L}_{rank}^{x}
+\lambda_a\mathcal{L}_{rank}^{a}
\]

其中，身份任务使用传统真实节点负样本；来源特定排序任务只比较其关系依据支持的节点顺序。所有任务共享底层编码器，各自的投影输出都进入最终节点表示：

\[
R_i=
\operatorname{Concat}
\left(
\operatorname{Norm}(z_i^{id}),
\operatorname{Norm}(z_i^x),
\operatorname{Norm}(z_i^a)
\right)
\]

这只是当前较完整的一种可发展组织，不是已确定公式或最终架构。各部分维度、归一化和是否需要三个独立投影仍需比较。尤其不能默认三个空间独立、正交或分别对应真实语义。

来源排序任务可以采用跨观察的相对比较。例如，当关系来源s支持节点j比k更接近i时：

\[
\mathcal{L}_{rank}^{s}
=
\sum_{(i,j,k)\in\mathcal{T}_s}
\operatorname{softplus}
\left(
\gamma_s-
[
\operatorname{sim}(z_i^{s,1},z_j^{s,2})
-
\operatorname{sim}(z_i^{s,1},z_k^{s,2})
]
\right)
\]

并对两个观察方向作对称处理。这里的排序只表达来源特定的相对关系，不把j认定为真实同类，也不把k认定为真实异类。

### 3.5 最终表示和参数更新

如果来源特定投影只是训练辅助头，最终只读取底层H，那么存在一个重要风险：关系任务可以在投影头中吸收关系要求，而底层H及其冻结线性读出没有获得足够的收益。

因此，如果采用来源特定子空间，最初的完整方案应让这些子空间进入最终冻结表示。所有任务通过共享GNN更新底层节点编码器；各投影头也参与更新。

但共享编码器仍可能收到不同方向的梯度。即使关系排序被分配到不同子空间，也不能保证共享编码器的梯度完全协调。需要分别观察各任务对编码器和最终表示的作用，而不是只看各自损失下降。

### 3.6 与已有方法的实质比较

| 方法 | 已有完整机制 | 与候选一的区别 |
|---|---|---|
| Node Similarity | 属性与PPR结构关系共同形成节点正负作用权重 | 主要将多来源关系合并为anchor条件的正负权重，不是分别保留来源特定的相对顺序 |
| FD4GCL | 属性与结构关系共同判断潜在假负，满足双条件的节点改变正负角色 | 采用关系条件转正，不等于保留两个独立排序任务 |
| WLGCL | 特征与WL结构相似关系的交集/对称差参与正负组织，并有困难负样本插值 | 关系不一致部分承担困难负来源，而不是各来源分别保留排序 |
| GTCA | 多种关系依据的交集形成额外正关系，两个编码器共同训练 | 交集筛选和跨编码器身份比较，不是来源特定相对排序 |
| CAMEL | 原生多视图图中各视图自己的局部邻居分别进入跨视图比较 | 多视图成员关系各自参与比较已有先例；候选一是普通单图中原始属性和结构关系分别形成排序要求 |
| AMPGCL | 属性/拓扑多视图编码、局部/全局及跨来源节点比较，并有关系重叠辅助目标 | 已覆盖多来源表示和跨分支训练；候选一不能以“同时学习属性与结构”作为贡献 |
| GraphECL、MUSE、FB-GCL | 属性/结构表示或分支分别承担节点/邻域/融合任务，部分目标直接影响最终读出 | 已覆盖多表示与多任务训练；候选一的潜在差异必须落在来源特定相对节点顺序 |
| RELGCL、GraphRank、SUGRL、C2F | 结构距离集合、排序、多参照及同候选矩阵上的多种关系要求 | 已有相对比较机制；候选一不是首次把排序用于GCL，而是研究不同原始关系来源是否应保留不同排序空间 |

此外，W004 R7/R8已经研究共同/个体表示及不同负向比较职责；CDLG、SMDGCL已经研究多通道表示和不同通道学习任务。候选一若采用多个最终子空间，必须说明它们的实际关系来源和比较职责，而不能把多头或多通道本身当作贡献。

**当前判断：** 候选一的核心问题仍值得发展，但原始单空间排序版本不应直接保留。来源特定子空间进入最终表示是目前较完整的修订方向；其相对于AMPGCL、MUSE、CDLG、SMDGCL等的实质差异仍未核实，不能宣称新颖性。

## 四、候选二：节点自适应的群体与成员比较粒度

### 4.1 原始方案存在的关键缺口

原始方案提出：成员关系一致时使用群体整体比较，不一致时逐个比较成员。

这个想法有直观动机，但原描述有四个问题：

1. **成员一致性不等于中心节点与成员集合的关系可靠。** 成员之间彼此相似，不意味着它们与中心节点相似；中心节点与成员相似，也不意味着成员彼此一致。
2. **成员不一致不意味着每个成员都应该成为正向对象。** 直接把所有成员逐项作为正样本，可能将不相关成员也拉近中心节点。
3. **其他节点的群体表示不能直接视为可靠负样本。** 不同节点的成员集合可能重叠，群体表示也可能高度相似；将所有其他群体表示作为负样本会引入新的群体级假负问题。
4. **中心节点可能进入自己的成员集合。** 若不排除中心节点，群体表示可能包含自身，导致节点—群体比较产生自我信息重复。

因此，原始的“群体整体比较 vs 成员逐项比较”不能原样作为完整方法。

### 4.2 与成熟方法的实际联系

| 方法 | 实际学习方式 | 与候选二的关系 |
|---|---|---|
| N2N | 先聚合邻域成员表示，再将节点与邻域整体表示比较 | 群体/集合整体比较的直接先例 |
| NCLA | 保留多个邻居的逐项相似度，并以多正关系共同参与节点对比 | 成员逐项比较的直接先例 |
| gCooL | 保留节点级对比并增加节点—社区表示学习 | 节点和群体共同学习已有先例，但并非逐节点选择聚合粒度 |
| DCMSL | 节点个体对比与群体层次对比共同训练 | 群体任务和节点任务并存已有先例 |
| G-Zoom | Micro节点、Meso邻域、Macro子图等不同粒度任务共同训练 | 多粒度对象学习已有先例，但不是按每个节点的成员关系选择比较方式 |
| FOSSIL | 子图成员匹配与节点身份InfoNCE共同训练，最终读取融合节点表示 | 成员集合任务与节点身份任务共同训练已有先例；成员比较方式相对固定 |
| H²CL | 调整超图成员贡献，并保留节点、群体及成员相关任务 | 成员贡献调整已有先例，但不等于比较粒度选择 |
| CurGL | 根据节点条件分配不同学习任务 | 逐节点任务分配已有先例，但其部分任务改变传统节点负样本的直接参与方式 |
| MUSE | 根据节点条件组合属性和邻域表示，并对融合表示训练节点对比 | 节点条件表示融合已有先例，不是群体/成员比较对象的选择 |

因此候选二不能主张首次使用群体表示、成员逐项比较或逐节点任务分配。它必须说明：不同节点的成员集合为什么需要不同的比较粒度，以及这种差异是否真正改变最终节点表示。

### 4.3 更自然的修订：节点自适应的成员集合相似度聚合

与其硬性规定“群体损失”和“成员损失”两个任务，不如把它们统一理解为：**一个节点与其局部成员集合之间的比较，究竟应先聚合成员表示，还是先逐个比较成员，再汇总相似度？**

这对应N2N与NCLA两种成熟学习方式的实际差异：

- 聚合后比较：先把成员表示形成一个集合表示，再计算节点与集合的相似程度；
- 比较后聚合：先计算节点与每个成员的相似程度，再把这些分数汇总成一个集合级分数。

两者不是简单的损失系数不同，而是成员信息进入比较目标的顺序不同。

一个更统一的成员集合相似度可以写为：

\[
s_i^{set}
=
\tau_i
\log
\left(
\frac{1}{|M_i|}
\sum_{j\in M_i}
\exp
\left[
\frac{\operatorname{sim}(h_i^1,h_j^2)}{\tau_i}
\right]
\right)
\]

其中 \(M_i\) 是节点i的局部成员集合，不包含i自身。

当 \(\tau_i\) 较大时，该分数更接近成员相似度的平均，体现集合整体关系；当 \(\tau_i\) 较小时，更接近最相似成员的分数，体现成员逐项比较中较强成员的作用。

这给出了一个连续的聚合方式，而不是简单地在两个损失之间切换。

### 4.4 成员集合与关系一致程度

成员集合需要先有明确来源。一个可供继续发展的起点是：

- 根据原图结构关系，为每个节点形成固定预算的局部成员集合，例如PPR结构接近节点；
- 允许不同节点的成员集合重叠；
- 排除中心节点自身；
- 不使用真实标签、类别数或标签派生关系。

但结构接近不代表每个成员都适合提供相同的上下文信息，因此还需要分析成员关系分布。

设原始属性关系分数为 \(r_{ij}^x\)，其中 \(j\in M_i\)。可分别观察：

\[
\mu_i=\frac{1}{|M_i|}\sum_{j\in M_i}r_{ij}^x
\]

\[
v_i=\frac{1}{|M_i|}
\sum_{j\in M_i}(r_{ij}^x-\mu_i)^2
\]

\(\mu_i\)反映中心节点与成员的平均属性关系，\(v_i\)反映成员关系分布的离散程度。

它们的作用应区分：

- 平均关系很弱时，不应因为存在一个结构邻居集合，就强制增加上下文学习；
- 平均关系较强、成员关系分布集中时，集合整体比较可能保留有效的共同信息；
- 平均关系较强、但成员关系分布明显分散时，逐成员比较或低温度集合聚合可能更适合，避免整体聚合掩盖较强成员。

这只是一个待验证的无标签关系依据，不是已确定的任务路由算法。属性关系分布、成员之间的相互关系以及其他来源是否能更好地描述集合一致性，还需继续比较。

### 4.5 完整训练组织

一个可分析的完整训练过程是：

1. 两个常规图观察经共享GNN得到节点表示；
2. 所有节点执行节点身份对比，同一节点跨观察为正，其他真实节点继续作为负样本；
3. 每个节点根据原图形成自己的局部成员集合；
4. 根据成员关系的支持程度和分布，形成节点条件的集合比较方式；
5. 以集合级正向分数与其他真实节点进行上下文比较；
6. 节点身份任务与上下文任务共同更新共享编码器；
7. 训练完成后读取原图节点表示，冻结后进行线性分类。

上下文任务可用同一组实际负节点进行公平比较：对节点i，从 \(V\setminus(\{i\}\cup M_i)\) 中选择固定预算的真实节点作为上下文任务负样本；身份任务仍保留完整的其他真实节点负样本机制。这样，成员在上下文任务中提供正向关系，但在节点身份任务中仍然是不同节点。

对于集合整体比较，可以直接先聚合成员表示：

\[
g_i^2=
\operatorname{Norm}
\left(
\frac{1}{|M_i|}
\sum_{j\in M_i}h_j^2
\right)
\]

再计算节点与集合表示的相似度。

对于成员逐项比较，则使用前述集合级log-mean-exp分数。两种方式共享同一节点编码器和同一负样本预算，不引入其他群体表示作为负样本，避免重叠成员集合之间产生不必要的群体级负向关系。

上下文任务的一种目标形式为：

\[
\mathcal{L}_{ctx}
=
-\frac{1}{|\mathcal{I}_{ctx}|}
\sum_{i\in\mathcal{I}_{ctx}}
\log
\frac{\exp(s_i^{set}/\tau)}
{\exp(s_i^{set}/\tau)+
\sum_{k\in N_i}\exp(\operatorname{sim}(h_i^1,h_k^2)/\tau)}
\]

其中 \(N_i\) 是实际参与比较的其他真实节点，\(\mathcal{I}_{ctx}\) 是具有有效成员集合的节点集合。两个图观察方向对称。

总目标可以先写为：

\[
\mathcal{L}
=
\mathcal{L}_{id}
+\lambda_{ctx}\mathcal{L}_{ctx}
\]

这一组织仍有一个重要问题：身份任务和上下文任务使用相同节点表示时，成员在身份任务中作为负样本、在上下文任务中提供正向关系，会产生不同的梯度要求。它们可能互补，也可能冲突。使用独立投影头可能减轻直接冲突，但若投影头不进入最终读出，又可能出现辅助空间改善而冻结节点表示未改善的问题。

因此，是否使用共享表示、独立比较空间，或将两个空间都纳入最终节点表示，仍需比较，不能直接增加一个独立上下文分支就结束。

### 4.6 是否只是改变损失权重？

如果只根据节点一致程度调整 \(\lambda_{ctx,i}\)，而所有节点始终使用相同的群体平均或成员逐项比较方式，那么它主要是逐节点调整上下文任务强度，不能仅凭这种权重变化主张新的比较机制。

本轮修订的重点不是简单调整 \(\lambda_{ctx,i}\)，而是让不同节点的成员集合采用不同的相似度聚合方式：

- 聚合成员表示后再比较；
- 逐个比较成员，再汇总成员相似度；
- 必要时对缺乏成员关系支持的节点不启用上下文任务。

这改变的是成员信息如何进入正向比较目标，而不是只改变同一损失的系数。

但这是否构成有价值的独立方法贡献，仍取决于它能否优于N2N、NCLA及两者的固定组合。不能因为聚合顺序不同，就直接认定具有足够创新性。

### 4.7 候选二的当前判断

候选二原始的“群体整体比较/成员逐项比较二分路由”不再原样保留。

更值得继续研究的是节点条件下的成员集合比较方式，特别是成员关系分布能否合理决定聚合前比较还是聚合后比较。它有明确的GCL学习对象和完整训练过程，也有N2N/NCLA等成熟方法作为直接比较。

当前主要风险：

- 成员集合来源不可靠；
- 成员关系一致程度不能准确反映聚合方式的适合性；
- log-mean-exp在低温度下可能过度依赖单个高相似成员；
- 局部成员集合重叠会让部分节点反复参与上下文任务；
- 身份任务与上下文任务可能存在梯度冲突；
- 自适应聚合可能只是N2N和NCLA之间的节点级选择，额外贡献有限。

因此保留的是修订后的集合比较问题，不是原始二分路由方案已经成立。

## 五、两个候选的统一比较

| 比较维度 | 候选一：来源特定相对关系 | 候选二：节点自适应集合比较 |
|---|---|---|
| 核心对象 | 不同节点及其关系顺序 | 节点与局部成员集合 |
| 关系依据 | 属性关系、结构关系 | 局部成员集合及成员关系分布 |
| 主要改变 | 不同关系来源分别形成相对比较要求 | 成员先聚合还是逐个比较后汇总 |
| 节点身份任务 | 保留全部真实节点负样本 | 保留全部真实节点负样本 |
| 额外比较对象 | 关系来源支持的节点比较对 | 集合整体或集合成员相似度 |
| 主要训练组织 | 身份、属性排序、结构排序共同更新共享编码器 | 身份对比与节点—集合比较共同更新共享编码器 |
| 最终表示 | 候选采用多个来源特定表示共同读出 | 候选优先读取共享编码器的原图节点表示 |
| 主要近邻 | Node Similarity、FD4GCL、WLGCL、AMPGCL、CAMEL、RELGCL、C2F | N2N、NCLA、gCooL、DCMSL、G-Zoom、FOSSIL、CurGL |
| 主要风险 | 关系顺序冲突、关系噪声、表示空间冗余 | 成员集合不可靠、聚合方式选择不当、任务冲突 |
| 当前状态 | 保留并修订，需进一步核查来源特定排序空间 | 原始二分路由撤回，保留集合级自适应比较作为修订候选 |

二者不必合并。候选一处理的是多个关系来源如何分别塑造节点间比较；候选二处理的是节点与局部成员集合之间如何组织比较。若后续发现候选一的关系来源可以自然形成候选二的成员集合，再判断是否有必要交叉，不提前组合。

## 六、W001—W004及Suitable历史研究的重新定位

### 6.1 W001的群体与负样本研究

- W001 R15已经发展成员支持的跨群体节点对应。群体成员提供的是实际节点关系的支持，不是把整个群体均值替代节点表示。候选二不能主张首次让成员关系参与节点学习。
- W001 R19已经研究群体间共同性和竞争关系如何形成互补节点比较任务。候选一不能把“属性和结构差异产生不同比较要求”作为未经比较的独立贡献。
- W001 R24/R25已经研究负节点间的重复竞争、代表集合选择及真实负样本共同参与。它们不等于本轮两个候选，但说明不能把简单的候选筛选或集合多样性重新包装成方法贡献。

这些是方法发展史和近邻机制证据，不是对当前候选的实验否定。

### 6.2 W003的研究资产

W003 R8等记录已经比较成熟GCL中的节点关系、互补正向关系和完整任务组织。它们说明关系依据、正负角色和最终表示需要一起分析；不能只改变某个关系指标或正样本构造就认为形成新方法。

### 6.3 W004的共同/个体学习方法

W004 R7/R8已经深入研究共同部分与个体部分如何参与真实节点竞争、共同参照怎样影响多个相关成员，以及共同和个体比较要求是否需要同一分母。

它与候选一的来源特定子空间、候选二的节点与成员集合比较都存在近邻关系。不同之处需要具体落在关系来源、比较对象和最终训练行为上，而不能以多头、共享表示或联合损失本身作为贡献。

### 6.4 Suitable历史证据

Suitable的现象梳理报告保留了几类有用线索：

- Cora的上下文正目标在若干配方中出现重复正向结果；
- CiteSeer的目标与属性视图存在可重复交互，但收益很小；
- 同一关系来源在正目标、负样本库、消息传递和最终读出中的作用并不相同；
- 简单结构/属性近邻、交集、屏蔽及局部均值替代并没有稳定优势；
- 关系排序更准确、关系支持更高或梯度冲突更小，不保证冻结节点表示改善。

例如，20种子上下文配方在Cora比身份配方高0.3893个百分点，但两组同时存在增强率、H权重和图消息权重差异，不能将其归因于上下文目标本身。CiteSeer差异只有0.0353个百分点。

W004实验复盘记录了179组训练/续训条件，但其中存在共享前缀、中点和续训，不能视为179次独立初始化。V12等成员相关学习的结果提供了一些正向线索，也存在CiteSeer反例；成员逐对辅助相对自身属性辅助的Cora三种子平均差仅约0.0864个百分点。它不足以证明成员特异性的独立分类价值，但也不能证明成员学习方向无效。

本轮不依据这些数字决定候选去留。它们只帮助确定后续需要核查哪些实现、配置、简单替代及跨图表现。

## 七、当前研究判断

### 7.1 候选一

- 原始同空间双排序版本存在明确的关系冲突问题，不直接保留；
- 关系来源特定比较空间可以缓解不同来源排序互相矛盾的问题；
- 关系表示是否进入最终冻结向量，是候选一完整方法成立的关键；
- 需要继续确认来源特定相对排序与现有多视图、多通道及相对比较方法的实质差异；
- 尚未确认其新颖性和分类价值。

### 7.2 候选二

- 原始群体负样本及成员正样本定义不够清楚，原始二分路由方案撤回；
- 节点自适应的成员集合聚合仍有合理的学习依据；
- 更自然的方向是比较成员表示先聚合与成员相似度先聚合两种完整方式；
- N2N和NCLA是必须面对的直接先例，逐节点选择是否带来独立价值尚未证明；
- 尚未确认其新颖性和分类价值。

### 7.3 当前不作出的结论

- 不确定候选一一定优于候选二；
- 不因为历史实验结果不理想就撤回某个宽泛方向；
- 不因为候选已经具有完整公式就认为它已经具备发表价值；
- 不强行将两个候选组合；
- 不启动Suitable训练，不确定最终选题。

## 八、下一步实际研究

下一轮不需要重新收集202篇论文。应当围绕本轮修订后的具体训练行为，进行最接近方法的原文、公式、作者代码和消融直接对照：

1. **候选一：** 重点核查Node Similarity、AMPGCL、CAMEL、CDLG/SMDGCL、RELGCL和C2F，确认是否已有方法在同一普通单图节点级GCL中分别保留属性与结构的相对节点顺序，并让来源特定比较空间共同进入最终冻结表示。
2. **候选二：** 重点核查N2N、NCLA、CurGL、G-Zoom、FOSSIL及相关集合对比方法，确认是否已有节点条件的聚合前/聚合后比较方式，尤其核对成员正向质量、实际负样本池和最终读出。
3. **比较简单替代：** 候选一比较单一合并关系、来源交集/差异及单来源排序；候选二比较固定集合平均、固定成员log-mean-exp及两者共同使用。判断自适应机制是否真正必要。
4. **继续修订或撤回：** 若成熟方法已经实现相同训练行为，或者当前候选没有足够合理的关系依据，则修改或撤回，不通过更换名称保留。
5. **实验授权：** 只有当完整方法、近邻方法差异和可区分的研究假设足够明确，并得到用户授权后，才进入Suitable实验。

## 九、本轮完成情况与边界

- 已恢复项目约束、W005状态、R1六项问题、202篇论文资料及W001—W004/Suitable相关历史研究；
- 已分别审查两个候选的关系依据、节点和比较对象、正负样本、任务目标、参数更新及最终读出；
- 已发现并修订候选一的来源排序冲突问题；
- 已撤回候选二原始的群体负样本二分路由形式，形成更明确的节点自适应集合比较修订；
- 已将N2N/NCLA、Node Similarity、AMPGCL、CAMEL、RELGCL、C2F、FOSSIL、CurGL等放入对应的近邻比较范围；
- 历史实验只作为线索，未据此作方向级否定；
- 未确定最终研究方向，未修改Suitable，未启动训练。

本轮成果是两个候选的完整学习过程审查和实质修订，不是最终方法或新颖性证明。

## 十、主要研究资料与证据边界

### 10.1 W005共同研究基础

- [R1共同GCL研究问题地图](paperwise_problem_collection/common-gcl-research-problem-map-r1-2026-12-01.md)
- [R2-01节点关系角色与负样本集合组织](paperwise_problem_collection/R2-01-node-relation-roles-and-negative-set-organization-2026-12-01.md)
- [R2-02群体成员共同学习与多粒度对象](paperwise_problem_collection/R2-02-group-member-and-multigranular-learning-comparison-2026-12-01.md)
- [R2-03不同表示来源与最终节点表示](paperwise_problem_collection/R2-03-representation-sources-and-final-node-readout-comparison-2026-12-01.md)
- [R3-04剩余共同问题与跨问题维度复核](paperwise_problem_collection/R3-04-review-of-remaining-common-problems-and-next-research-mode-2026-12-01.md)
- [W005第一轮开放式方法发展](W005_OPEN_METHOD_DEVELOPMENT_ROUND1_2026-12-01.md)

### 10.2 候选一近邻方法资产

- [Node Similarity](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/Node_Similarity.md)
- [FD4GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/FD4GCL.md)
- [WLGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/WLGCL.md)
- [CAMEL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CAMEL.md)
- [AMPGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/AMPGCL.md)
- [GTCA](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GTCA.md)
- [RELGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/RELGCL.md)
- [SUGRL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/SUGRL.md)
- [C2F](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/C2F.md)
- [GraphECL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GraphECL.md)
- [MUSE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MUSE.md)
- [FB-GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/FB_GCL.md)
- [CDLG](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/CDLG.md)
- [SMDGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/SMDGCL.md)

### 10.3 候选二近邻方法资产

- [N2N](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/N2N.md)
- [NCLA](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/NCLA.md)
- [gCooL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/gCooL.md)
- [DCMSL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/DCMSL.md)
- [G-Zoom](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/G_Zoom.md)
- [CurGL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/CurGL.md)
- [FOSSIL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/FOSSIL.md)
- [H²CL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/H2CL.md)

### 10.4 W001—W004与Suitable历史资产

- [W001成员支持节点对比](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/W001_MEMBER_SUPPORTED_NODE_CONTRAST_2026-11-27.md)
- [W001群体竞争学习发展](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/W001_GROUP_COMPETITION_LEARNING_DEVELOPMENT_2026-11-27.md)
- [W001负样本重复竞争](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/W001_NEGATIVE_REDUNDANCY_COMPETITION_2026-11-28.md)
- [W001代表负样本集合学习](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/W001_REPRESENTATIVE_NEGATIVE_SET_LEARNING_2026-11-28.md)
- [W003 R8证据与比较](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w003-open-gcl/research/W003_R8_EVIDENCE_AND_COMPARISON_2026-11-27.md)
- [W004 R7共同特征共享与实际节点竞争](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w004-open-gcl/research/W004_SHARED_MEMBER_CONTRAST_DEVELOPMENT_R7_2026-11-28.md)
- [W004 R8共同判别驱动的成员学习](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w004-open-gcl/research/W004_COMPETITION_SHARED_FEATURE_DEVELOPMENT_R8_2026-11-28.md)
- [W004实验阶段复盘](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w004-open-gcl/research/W004_EXPERIMENT_PHASE_REVIEW_2026-11-28.md)
- [Suitable已有GCL实验现象梳理](https://github.com/coinrainy/Suitable/blob/2c519a1f04bc9b41e054fa1d569b95c4fd30f2c8/reports/experiment_phenomena/README.md)

上述W001—W004和Suitable资料用于恢复历史方法、实现与实验线索；其中作者代码的静态检查不等于运行复现，Suitable历史结果也不等于严格匹配的统一对照。所有未核实的实现和评价细节均保留证据边界。
