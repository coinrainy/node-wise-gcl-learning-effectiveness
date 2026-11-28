# W005-F R20：节点—全局与节点—子图判别任务的论文拓展（2026-11-28）

## 0. 本轮定位与完成程度

本轮按 R19 的安排，继续覆盖节点—图/全局表示、节点—局部邻域、节点—子图等任务对象。不是只追踪 R20 初始列出的论文，也沿 DGI、GMI、SubG-Con 等原文的引用脉络补充重要先例。

**本轮完成了一个重要文献簇的系统补强，但不代表 F 方向整体覆盖完成。** 新增 8 份单篇方法文档：DGI、MVGRL、DIMP、DGSI、SPAN、MVMI-FT、GMI/GMI++、SubG-Con；HCHSM 复用 B 分支既有完整主文档，不重复建档。所有方法均区分原文事实、作者代码实现和任务适配判断。

本轮不进行方法构思、整体综合、正式选题或训练。

## 1. 这组论文覆盖了哪些真正不同的学习对象

### 1.1 DGI：节点 patch 与全图 summary

[DGI 单篇文档](w005_methods/DGI.md)。

DGI 将 GCN 输出的节点表示视为以节点为中心的 patch representation，再对所有节点表示做 mean readout 得到一个全图 summary。训练目标只有一个主要关系：原图节点 patch 与原图 summary 为正；corrupted graph 的节点 patch 与同一个原图 summary 为负。

单图 transductive 设置中，原文明确保留邻接矩阵、按行打乱节点属性。负样本因此是被打乱属性后的节点 patch，不是其他真实节点的干净表示。多图设置可以用其他图的 patch 作负样本，但这不能替代单图节点分类中的实际负样本定义。

DGI 的核心是 node-global 关系，不是 node-node InfoNCE，也没有单独的图级分类目标。下游使用冻结节点表示训练 Logistic Regression。

### 1.2 MVGRL：两种结构视图之间的对称 node-global 任务

[MVGRL 单篇文档](w005_methods/MVGRL.md)。

MVGRL 使用原始邻接视图与 PPR/heat diffusion 视图，分别通过 GNN 编码。训练目标是两个方向的跨视图 node-global MI：

- 视图1节点表示与视图2全局摘要；
- 视图2节点表示与视图1全局摘要。

这是同一类任务的对称计算，不是两个不同学习目标。node classification 的负样本仍由 shuffled feature corruption 产生，而非传统其他真实节点 embedding。最终节点表示由两个视图节点表示相加，冻结后进行 Logistic Regression。

作者比较了 local-global、global-global、local-local 和 multi-scale 等组织方式，并报告跨尺度 local-global 目标在其设置中表现较好；该结论属于作者实验，不是普遍规律。论文研究多个 MI estimator，作者 node 代码默认路径采用 BCE/JSD，不能把代码默认 estimator 与论文全部实验设置混为一谈。

B 分支已有 DropMix 报告中的 MVGRL 关联讨论，本轮新建 F 的主文档以服务 F 任务组织研究，不重复计为新发现。

### 1.3 DIMP：编码器变成社区感知消息传递，任务仍是 DGI

[DIMP 单篇文档](w005_methods/DIMP.md)。

DIMP 的消息由边两端节点表示的逐元素乘积生成，并对不同属性通道采用不同传播权重。作者从 EM 角度解释其与重叠社区检测的关系，节点表示可以呈现多社区软成员特征。

但其自监督目标明确沿用 DGI：节点 patch 与全图 summary 的正向关系，以及由随机打乱节点属性生成的负 patch。没有额外 community-level loss，也没有 node-community 对比任务。

因此，DIMP 是“编码器内部显式建模群体结构，但训练仍是单一 node-global 任务”的例子。公开实现未确认是作者官方代码，代码细节只作为公开实现线索。

### 1.4 DGSI：global、local-neighborhood 与 structural 三类约束联合

[DGSI 单篇文档](w005_methods/DGSI.md)。

DGSI 将目标分成 representational MI 和 structural MI：

- Global RMI：节点表示与全图 summary；
- Local RMI：节点表示与该节点的局部邻域 summary；
- Structural MI：边级结构预测及局部邻域结构分布约束。

global 和 local 两项都使用 corruption graph 产生的节点表示作为负样本；structural MI 则通过节点表示内积估计连接强度，并用原始邻接关系作为自监督目标。

这是真正同时使用 node-global、node-neighborhood 和结构目标的多目标框架。但结构预测/重构是完整目标的重要组成，而且没有传统真实节点级 InfoNCE 负样本，因此只能作为邻近任务组织参考。作者采用先自监督学习表示、再训练全连接分类器的两阶段流程；没有作者代码，严格冻结和线性分类细节仍保留不确定性。

### 1.5 SPAN：谱增强改变视图，训练任务仍是跨视图 node-global

[SPAN 单篇文档](w005_methods/SPAN.md)。

SPAN 通过最大化和最小化谱变化得到两种拓扑增强分布，之后使用两个 GNN encoder。其 GCL 实例与 MVGRL 相似，采用两个方向的 node-global MI：

\[
I(H_i^{(1)};s^{(2)})+I(H_i^{(2)};s^{(1)}).
\]

因此，谱增强本身不是新的对比任务。作者代码 node 路径通过 feature shuffling 构造负样本，并使用 G2L + JSD；论文公式以 InfoNCE 下界表述，二者应分别记录。最终表示是两个视图节点表示的拼接，使用 validation 选择 Logistic Regression 的权重衰减。

SPAN 的主要贡献是谱引导拓扑增强，不把它作为当前项目的默认创新入口。

### 1.6 MVMI-FT：多视图 local-global、common local-global、重构与差异约束

[MVMI-FT 单篇文档](w005_methods/MVMI_FT.md)。

MVMI-FT 构造 feature KNN view 与 topology view，分别编码后执行两项对称跨视图 local-global MI；另通过共享 GCN、拼接和 MLP 得到 common representation，再增加 common node-to-global-summary MI。

完整目标还包括：
- common representation 对 feature/topology adjacency 的重构；
- 同一输入来源的 view representation 与 common representation 之间的 disagreement regularization。

最终节点表示取 feature、topology、common 三种表示的平均。这是多种学习目标共同塑造最终节点表示的明确例子。

但 MI 负样本来自 corruption；邻接重构中的非邻居节点对负样本属于 edge reconstruction，不是传统节点级对比负样本。作者代码还存在 test accuracy 逐 epoch 选择 checkpoint 的问题，不能将公开实现结果当作严格测试隔离的冻结线性评价证据。

### 1.7 GMI / GMI++：节点与 support graph 的细粒度 MI

[GMI 单篇文档](w005_methods/GMI.md)。

GMI 与 DGI 不同：它不以全图 summary 为唯一目标，而是直接定义节点表示与该节点 support graph 的 graphical mutual information，并分解为中心节点表示与邻域节点特征之间的加权局部 MI，再用结构 MI 将权重与原图边关系联系起来。

GMI++ 在此基础上加入随机游走产生的 PPMI 共现关系，使权重同时反映局部连接和更远距离的全局拓扑。这里的 global information 主要改变节点对权重，并不是独立增加一个全图 summary 任务。

作者 GMI-mean 代码还包含邻域聚合 MI 和邻接矩阵重构。负样本从经验特征分布随机抽取，不是其他真实节点的干净 embedding；重构项的非边负样本也不能替代传统节点级 InfoNCE。代码使用 test set 选择 Logistic Regression 的训练 epoch，评价存在 test-selection 问题。

### 1.8 SubG-Con：中心节点与其 context subgraph 的直接对比

[SubG-Con 单篇文档](w005_methods/SubG_Con.md)。

SubG-Con 对每个中心节点使用 PPR 选择 top-k 相关邻居，形成 context subgraph；GNN 对该子图编码，得到中心节点表示 \(h_i\) 和子图 readout \(s_i\)。

- 正样本：中心节点与自身 context subgraph；
- 负样本：batch 内其他中心节点的子图摘要与当前中心节点错配；
- 损失：margin triplet/ranking loss。

作者使用 margin loss 的原因是不同中心节点的 context subgraphs 可能重叠，若强制 BCE 绝对区分正负对可能过于严格。最终下游使用中心节点表示 \(h_i\)，而不是子图 summary。

这是一个明确的 node-subgraph 任务，但其负关系是错配 node-subgraph pair，不是传统 node-node InfoNCE 负样本池。它对理解“子图如何作为节点的正向目标表示”很有价值。

### 1.9 HCHSM：复用 B 分支已有主文档

HCHSM 已在 B 分支建立完整方法资产：[HCHSM.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/HCHSM.md)。本轮不重复建档。

其层次任务包括 node-graph、node-subgraph 和 node-node，并结合困难节点选择组织训练。但其负样本来自 corrupted views，而非传统其他真实节点干净表示。这里复用 B 的原文/代码核查，不将其重复计入 F 新增文档。

## 2. 不同负样本必须严格区分

本轮最大的机制认识，是很多论文都称为 contrastive 或 negative samples，但它们的负关系并不是同一回事。

| 负关系类型 | 代表方法 | 实际含义 | 是否等于传统节点级负样本 |
|---|---|---|---|
| corruption / product-of-marginals | DGI、MVGRL、DIMP、DGSI、SPAN、MVMI-FT 的 MI 项、HCHSM | 打乱节点特征或使用 corrupted graph 得到负 patch | 否 |
| 节点—子图错配 | SubG-Con | 真实节点与其他中心节点的子图摘要错误配对 | 否；是 node-subgraph 负关系 |
| 特征边缘分布负样本 | GMI | 从节点特征经验分布抽样，估计 MI | 否；负对象是特征样本 |
| 非边节点对 | DGSI、MVMI-FT、GMI 的结构重构项 | 让模型区分真实边与非边，服务于邻接重构 | 否；属于结构预测/重构 |
| 其他真实节点 embedding | GRACE 等传统节点实例对比 | anchor 与其他真实节点表示进入节点级分母 | 是 |

因此，不能因为某篇论文使用了 BCE、JSD、triplet、negative samples 或 non-neighbor pairs，就直接说它保留了传统节点级负样本。

## 3. 本轮覆盖地图的实际增量

| 任务对象 | 本轮新增/复用证据 | 组织方式 |
|---|---|---|
| 节点—全图 summary | DGI、MVGRL、DIMP、SPAN、DGSI、MVMI-FT、HCHSM | 单图摘要或跨视图摘要作为节点的正向参照 |
| 节点—局部邻域 | GMI、DGSI | 节点与其 support graph / neighborhood summary 之间的 MI |
| 节点—子图 | SubG-Con、HCHSM、MVMI-FT 的 common representation 作为邻近 | 中心节点与局部子图表示、或节点与局部聚合表示 |
| 多任务共同更新 | DGSI、MVMI-FT、HCHSM | global/local/structural 或多视图/common/reconstruction 等目标共同更新 |
| 编码器内部形成群体结构 | DIMP | 群体结构由消息传递机制形成，不等于独立群体任务 |

这组方法补足了 F 之前对 node-global、node-neighborhood、node-subgraph 的基础覆盖，但它们大多使用 corruption 或 reconstruction 类型负关系。**本轮没有发现一篇能够据当前核查证据确认同时保留传统真实节点级负样本、无标签/未知类数预训练、并采用冻结线性分类的 node-global / node-subgraph 多任务方法。** 这只是本轮所覆盖文献簇的结论，不代表整个 GCL 文献中不存在此类方法，也不能据此宣布 C2 已完成。

## 4. 与其他已研究方法的联系

- DGI 是 node-global MI 的基础；MVGRL 将其扩展到跨视图 node-global；SPAN 主要改变视图增强，仍保留同类任务。
- DIMP 改变 encoder 的消息传递方式，但不改变 DGI 的 node-global 目标。
- DGSI 在 DGI 的 global summary 外加入 local neighborhood MI 和结构约束。
- GMI 将比较对象从全图 summary 改为节点 support graph，GMI++ 用 PPMI 把更远距离的全局关系写入局部权重。
- SubG-Con 将局部目标明确成每个中心节点的 context subgraph summary，负关系是错配的 node-subgraph pair。
- HCHSM 已有层次化任务组织与困难样本选择，复用 B 文档。
- MVMI-FT 将多视图 local-global、common representation 和结构重构联合起来，展示不同任务如何共同训练最终融合表示。

这些方法不能合并成一个“都是最大化互信息”的类别；它们的学习对象、正负关系、是否重构结构、最终读出均有差别。

## 5. 其他邻近入口与本轮未深读范围

- **InfoGraph**：graph-level representation learning 的 local-global MI，主要面向图级任务，不等于单图节点级 node-global 方法。
- **SUGAR**：利用强化式 pooling 形成子图/图级表示并做 MI 学习，主要是图级任务邻近，不直接计入本项目节点级覆盖。
- **G-Zoom、InfoMotif、HDMI、DCLN、HeGCL**：保留为后续引用与专题扩展入口。本轮未取得足以核实其完整节点任务、负池和冻结读出的证据，不根据题名计为已覆盖。
- **SDCL、MS-CIA、EA-MGCL、SLGGCL、M3SGCL**：R19 的缺口继续保留；本轮不重复访问同一受限来源。

## 6. 本轮质量判断

- 目标完成：R20 的 node-global / node-neighborhood / node-subgraph 代表性学习方式已形成一组可追溯的机制资产；新增 8 份单篇方法文档，复用 HCHSM 的 B 主文档。
- 覆盖增量：从单一 DGI 式全局目标，扩展到跨视图 global、局部邻域、中心节点—子图、结构约束、多任务融合及编码器内隐群体表示。
- 关键限制：这一组方法大多不保留传统真实节点级负样本；部分方法以 edge reconstruction 为重要目标；GMI 和 MVMI-FT 的公开代码有 test-selection 问题；DGSI 作者代码未取得。
- 不能得出的结论：不能说 F 已覆盖充分；不能说 node-global 或 node-subgraph 方向已被解决；不能把这批邻近方法计为当前项目的合规基线。
- 本轮未训练、未复现、未构思方法、未正式选题、未整体综合。

## 7. 下一轮 R21：继续扩大子图、全局与层次关系学习的文献覆盖

R21 不再重复深读本轮已核实的 DGI/MVGRL/DIMP/DGSI/SPAN/MVMI-FT/GMI/SubG-Con。优先沿 SubG-Con、InfoGraph、SUGAR 等引用与后续研究脉络，检查 G-Zoom、InfoMotif、HDMI、DCLN、HeGCL 及其他重要节点—子图/图级对比方法；区分图级任务、单图节点任务和多图节点任务。与此同时，主动寻找真正保留传统节点级负样本的跨尺度/局部—全局 GCL，不因本轮方法多采用 corruption 就缩小整个方向。

对每篇重要论文仍核对完整框架、实际 anchor/positive/negative、损失与梯度、标签/类别数边界、最终节点读出和作者实验。C1、C3–C6 仍开放，研究专题可以根据新证据调整。继续论文拓展，不进入整体综合、方法构思、选题或实验。

## 参考来源

- DGI：<https://openreview.net/pdf/67df6b5ffbf0ef252ee5f21442c63f5a1bab1023.pdf>
- MVGRL：<https://proceedings.mlr.press/v119/hassani20a.html>
- DIMP：<https://cdn.aaai.org/ojs/20353/20353-13-24366-1-2-20220628.pdf>
- DGSI：<https://ojs.aaai.org/index.php/AAAI/article/download/25618/25390>
- SPAN：<https://openreview.net/pdf?id=DjzBCrMBJ_p>
- MVMI-FT：<https://arxiv.org/abs/2105.06715>
- GMI/GMI++：<https://static.aminer.cn/upload/pdf/968/1171/1990/61fbb2085aee126c0fa1b9c4_0.pdf>
- SubG-Con：<https://par.nsf.gov/servlets/purl/10228177>
- HCHSM（B 主文档）：<https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/HCHSM.md>
