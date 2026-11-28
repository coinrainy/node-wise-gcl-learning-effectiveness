# W005-F R17 — C2直接节点级GCL多任务协作：局部/全局/自身信息与多粒度目标

日期：2026-11-28。继续R16确定的C2第三组，范围是**直接节点级GCL中不同任务对象如何协同**。恢复main共同指导、W005总路线、F STATE及B/E/F方法目录；复用已有方法主文档，不把多视图、多损失、多头自动等同多任务。不进行整体综合、方法构思、选题或实验。

## 1. 本轮新增/补深的论文证据

### 1.1 C-AFGCL：局部邻居、全局关系与节点自身信息三分支
[单篇方法文档](w005_methods/C_AFGCL.md)（[固定34f119cc](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/34f119cc6054aef442a7a03f0904bddf60f6bf82/research/w005_methods/C_AFGCL.md)）。

Xiaobao Wang et al., Expert Systems with Applications 268 (2025), 126129，[正式出版页](https://www.sciencedirect.com/science/article/pii/S0957417424029968)，DOI 10.1016/j.eswa.2024.126129。补核ScienceDirect索引全文的摘要、引言、preliminaries、overview、实验设置及结论片段。出版社完整页403，未获得方法公式、作者代码或完整数值表；GitHub题名/作者检索未找到可确认官方代码。**部分已核，不冒称完整机制已复现。**

作者把信息保留分为三种职责：
- **局部基础对比**：一阶邻居为正、其他节点为负；作者称采用InfoNCE等instance-discriminative loss。它明确保留真实其他节点负候选，但正关系由同ID变为邻居。精确分母、同ID是否同时作正、负样本排除规则未核。
- **全局信息补全**：使用global propagation matrix传播并聚合高阶信息。引言称前两个分支都用instance-discriminative losses，但传播矩阵、具体正负对象、与局部任务如何共享梯度均未知。
- **节点自身信息补全**：以attribute reconstruction缓解前两个分支过度分享邻居信息导致的自身信息损失。它是辅助重建任务，不是第三个已确认的对比损失；decoder、目标、权重及更新路径未知。
作者Preliminaries指定两层GCN；摘要报告六数据集，平均节点分类较GRACE高1.05pp、较AFGRL高1.06pp，并声称超过所比较监督方法。未核表格、种子、冻结线性/选参/测试隔离，不能把摘要性能当作项目冻结线性证据。

**项目边界判断**：它是直接节点级GCL多任务先例，基础任务确实保留真实节点负，但不等于保留传统同ID正/负InfoNCE；重建分支也是完整组织的重要部分。值得研究其局部与高阶关系任务如何协同，但不宜直接把整套属性重建当本项目主线。

### 1.2 MS-CIA：子图、图、节点三粒度对比
[单篇方法文档](w005_methods/MS_CIA.md)（[固定a7ffcbcd](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/a7ffcbcd9714c5a128bb06561b79e31d5c7d6b91/research/w005_methods/MS_CIA.md)）。

Haonan Zhang et al., IEEE TKDE 36(1), 261–274 (2024)，DOI 10.1109/TKDE.2023.3278463，[IEEE题录](https://ieeexplore.ieee.org/document/10130468)、[作者题录页](https://ryy980622.github.io/)。本轮获得作者摘要和正式题录，全文/公式/作者代码未取得；不以第三方方法索引代替原文机制。

作者摘要确认：
- 可训练、理论上injective的node augmentation，使用每个节点及其邻居组成的子图；
- subgraph-level objective：增强节点视图与原始节点视图之间；
- graph-level与node-level objectives：使用原图中的global与local information；
- 四个真实世界数据集节点分类实验，作者报告优于现有SOTA及部分监督方法。

这不是仅仅把多个hop输出拼接起来：作者明确提出三种粒度的训练目标。但具体正负对象、InfoNCE形式、共享/独立编码器、三项权重、最终读出、类别数依赖和冻结线性评价均未知。第三方目录把其主要任务标成node instance discrimination（InfoNCE），只作检索线索，不能据此断言三个粒度都采用同一InfoNCE或保留真实节点负。

### 1.3 EA-MGCL：出版页面的新证据增量（复用E资产，不另建重复文档）
复用E分支[EA-MGCL旧机制审查](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/direction-2/research/phase2/direction-2/EA_MGCL_AUDIT_AND_DIRECTION_DECISION_2026-11-25.md)及[E专题覆盖审查](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/W005_E_TOPIC_COVERAGE_AUDIT_2026-11-28.md)，不修改E分支。

本轮ScienceDirect正式出版页面可读摘要及更完整引言，确认：
- 数据增强模块用attribute masking和edge dropping生成两视图；
- encoder augmentation模块用multi-layer information weighting aggregation增加视图差异；
- multi-task GCL模块明确提出node-level、node-community-level、community-level三种contrastive strategies；作者将其定位为在gCooL的node/node-community学习之外增加community-level学习，并描述density-based及pooling community contrastive tasks。
这比此前仅有摘要的认识更清楚地确认了三任务结构和与gCooL的关系。但**不改变E旧审查中的未知项**：社区数量/生成算法、各层正负候选、节点身份负是否保留、三个loss的实际公式/梯度/权重、冻结读出与严格测试隔离仍未核。作者代码仓库仍只有ZIP，未取得可读源码；不推测补公式。EA-MGCL是重要直接多层级GCL候选，但当前仍不能认证任务适配。

## 2. 复用已核直接GCL方法：真正的任务差异在哪里？

本轮对照F/E已有主文档，重点不是重新介绍论文，而是区分它们改变了什么学习对象、是否保留真实节点负，以及额外目标如何进入最终表示。

| 方法/资产 | 实际任务组织 | 真实节点负与最终表示边界 |
|---|---|---|
| **MUSE**（E覆盖审查的原文核查） | 自身属性、邻域结构、融合表示三项节点对比；共享GNN，控制器与表示目标交替优化 | 三项均以同ID为正、其他真实节点为负；冻结线性评价已由E报告核。属于多来源/融合任务，但不是节点—社区对象任务。 |
| **ASP 2023 / ASP-adaptive / AMPGCL**（E主文档） | 多种属性/结构/跨模块表示之间组织多个同ID对比；AMPGCL另有邻接重叠预测辅助项 | 身份正与真实其他节点负保留；不同目标所在表示、最终求和读出和梯度交互不同。多个loss不代表每项学习不同正负关系对象。 |
| **MERIT**（F主文档） | cross-network对比与cross-view对比；online encoder、predictor和EMA target encoder承担不同职责 | 两项均保留真实异节点负，但候选池和目标表示不同；作者与代码的cross-view分母有差异，公开评价存在test-guided checkpoint问题。 |
| **Str-GCL**（F主文档） | 主身份InfoNCE + 辅助规则表示自对比 + 主/辅表示分布匹配 | 主任务及辅助自对比均有真实节点竞争；辅助分支不进入最终读出，经共享投影/矩匹配影响主表示。 |
| **Contrast-Reg**（F主文档） | 基础GCL + 原始/腐化观察对随机参照方向的二元判别 | 基础GCL真实负保留；辅助腐化负不是其他真实节点身份负。作者在GCA配方报告增益，但代码实现未核。 |
| **POT**（F主文档） | 基础NCE + 对正样本与平均真实负关系的稳定性/最坏情形辅助目标 | 原始真实节点负保留；辅助目标作用于另一表示位置，不是困难负采样或独立的第二个实例NCE。理论/代码界限需保留。 |
| **HAGCL**（F主文档） | 节点身份对比 + 方差/跨视图相关矩阵约束；另有可学习mask分支 | 主InfoNCE真实节点负保留；方差/相关约束不是独立对比任务，公开实现与论文预览差异待全文核。 |
| **CurGL**（F主文档） | 按节点当前聚类熵，在实例判别与聚类判别任务之间动态分配 | 聚类任务使用中心竞争，真实实例负可随节点任务切换而退出；不符合本项目要求的持续保留真实节点负，作为任务分配机制参照而非直接方案。 |
| **MHGCL-HA**（F主文档） | 多hop/多head输出之间使用同一个节点身份InfoNCE；默认代码是首头对其余头的star配对 | 其他真实节点同/跨头进入分母。它是“多视图/多表示重复执行同一任务”，不等于多种不同学习任务。 |
| **AutoSSL / PARETOGNN**（F-R16） | 全局伪同配性代理搜任务权重；每step对共享encoder梯度做MGDA | 一般图SSL邻近证据；任务池含预测/重建等，不能替代直接节点级GCL协作证据。 |

## 3. 本轮形成的关键研究认识

### 3.1 “多任务”至少有四种不同情况
1. **同一节点身份任务作用于不同表示来源**：MUSE、ASP、AMPGCL、MHGCL-HA。比较对象仍是同一节点，主要变化在视图/表示来源及这些任务如何共同更新。
2. **不同层次/关系对象承担不同对比任务**：EA-MGCL主张的node/node-community/community，MS-CIA的subgraph/graph/node，C-AFGCL的local/global两个instance-discriminative分支。它们更接近不同学习对象，但正负池和任务之间的关系必须逐项核实。
3. **主对比 + 不同性质的辅助目标**：C-AFGCL的attribute reconstruction、Str-GCL的辅助表示自对比/矩匹配、Contrast-Reg的腐化判别、POT的稳定性目标。不能因为有多个loss就称多个对比任务。
4. **同一训练过程中任务的参与方式改变**：CurGL逐节点切换；AutoSSL全局任务权重；PARETOGNN共享参数梯度协调；ControlG按训练block分配时间。这些控制不同层面，不能相互替代。

### 3.2 不能只看“有没有真实负样本”，还要看正对象和负池是否在不同任务间保持一致
C-AFGCL明确保留其他真实节点负，但其基础正对象是邻居而非同ID；EA-MGCL摘要确认node-level任务，却尚未确认它的真实负池及社区任务是否也有真实节点负；MS-CIA只确认三粒度目标，负池未核。相反，MUSE/ASP/MHGCL-HA保留传统身份正负，但多个目标可能只是对同一节点身份任务在不同表示间重复执行。两类方法不能简单归为同一种“保留负样本的多任务GCL”。

### 3.3 当前直接证据的强弱
- **机制较清楚、可直接比较**：MUSE、ASP两代、AMPGCL、MERIT、Str-GCL、Contrast-Reg、POT、MHGCL-HA。它们提供多来源任务、不同对比候选、辅助目标和任务协调的完整机制参照，但各自有任务适配/评价边界。
- **多粒度/多关系任务值得补证**：C-AFGCL、EA-MGCL、MS-CIA。当前都没有足够完整的正负池、联合更新和冻结线性证据，不能据摘要判断谁更适合本项目，也不能据此声称这个问题已有完整解决方案。
- **不能作为直接合规证据**：CurGL后期可能放弃实例负；PARETOGNN/AutoSSL的任务池不是纯节点身份GCL；DNGCL的主要判别负例来自腐化观察而非传统真实节点负。

本轮没有形成新方法候选，也没有判断C2已充分。最重要的增量是把“同一对比目标的多视图执行”“不同学习对象的多任务”“主对比加辅助任务”“动态任务参与/协调”分开，避免下一步又把多头/多loss误当作多任务贡献。

## 4. 本轮质量与待完成事项
- 新建两份部分已核方法资产：C-AFGCL、MS-CIA；均明确原文/代码/负池/读出缺口。
- EA-MGCL使用E既有审查，补充出版社可读摘要/引言/框架信息，不重复建档、不修改E分支。
- 复用MUSE、ASP、AMPGCL、MERIT、Str-GCL、Contrast-Reg、POT、CurGL、MHGCL-HA及R16方法资产，不重复建文档。
- 未运行任何代码或实验，未声称复现；未使用真实标签/测试结果指导本轮方法选择。

## 5. 下一项具体任务 — R18：直接GCL局部/全局/多尺度任务的引用脉络与完整负池补强
**目的：** 继续补足C2直接节点级GCL任务协作证据，不循环重试已确认受限的同一PDF/ZIP入口。
**实施：**
1. 复用本轮C-AFGCL、MS-CIA、EA-MGCL及F-R9的MHVGCL、SLGGCL、MTGCL等入口，检查其引用链、后续工作及同团队不同论文，特别核实“local/global”“multi-scale”“subgraph/node”到底是不同任务对象、同一身份InfoNCE跨视图，还是辅助重建/预测。
2. 复用E的M3SGCL（摘要/局部片段状态）及F的MHGCL-HA，重点找可读作者全文/代码的新入口；不要因简称相似将MHVGCL、MHGCL-HA、M3SGCL合并。
3. 对每个新增方法核：anchor/positive/negative对象、真实异节点是否在每项任务中保留、社区/子图数量是否依赖真实类数、各任务是否共享encoder与实际梯度、最终读出、冻结线性分类和验证/测试隔离。原文或代码不可得时保留“部分/线索”，不补公式。
4. 用少量代表完整方法比较局部/全局任务、子图/节点任务、同ID多视图任务和辅助自监督任务；保留正反作者消融，不做只按摘要堆论文的覆盖计数。
**成果：** 形成R18关联报告；按证据需要新增/补充单篇文档；更新C2覆盖地图、STATE、LOG及目录。C1和C3–C6仍开放；不转整体综合、方法构思、选题或实验。仅写F分支。
