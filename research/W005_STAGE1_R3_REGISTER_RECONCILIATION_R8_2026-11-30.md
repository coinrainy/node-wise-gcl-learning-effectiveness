# W005阶段1 R3-6 R8：其他专题五项论文的前序关系与贡献边界核查

日期：2026-11-30  
分支：phase2/w005-open-gcl  
状态：**五项跨专题资产第一轮前序关系审查完成；不代表其他专题论文全部核实。**

> **历史批次说明：** 本报告记录R3-6该批次完成时的核查状态和交接安排；后续批次R3-6 R2—R10均已执行，阶段1已于2026-11-30通过最终验收并正式关闭。文末“下一步/下一批”仅表示当时计划，不是当前待办。当前总体结论以[阶段1总体GCL研究认识](W005_STAGE1_FINAL_OVERALL_GCL_UNDERSTANDING_2026-11-29.md)、[全量论文台账](W005_STAGE1_ALL_PAPERS_REVIEW_REGISTER_2026-11-29.md)和[最终验收意见](W005_STAGE1_FINAL_ACCEPTANCE_REVIEW_2026-11-30.md)为准。

## 0. 本轮目标与资料边界

R3-6 R6处理P050/P052/P062/P090正式版本和早期公开边界后，本轮转向其他专题中此前只完成第一轮专题综合、尚未完成同等级前序关系核查的论文。

本轮选取五项具有不同表示/任务组织特点的资产：
- P064 AMPGCL；
- P074 CDLG；
- P168 MDGCL（Graph Contrastive Learning Framework with Multiple Graph Diffusion Methods）；
- P177 MUX-GCL；
- P170 MHGCL-HA。

资料来源为W005-E/F单篇方法资产、原论文正式页面/可读原文及作者公开代码静态核查。没有使用W001–W004历史研究或Suitable实验，没有扩大202项论文池，没有运行作者代码或实验。CDLG单篇文档中保留的历史项目链接不作为本轮证据；本轮只使用原论文和作者代码。

关系类型区分：
- 明确直接机制继承；
- 明确引用/问题回应，但不是算法版本继承；
- 跨领域/不同任务的机制借鉴；
- 同主题并行路线；
- 证据不足，暂不判定。

---

## 1. P064 AMPGCL：明确回应ASP，但不是ASP的版本扩展

### 1.1 作者正式论文如何定位前序工作

AMPGCL（Mathematics 2024, 12(14):2277, DOI 10.3390/math12142277）在Related Work明确讨论ASP和HomoGCL：
- ASP通过两个对比模块学习不同层次的同配信息；
- HomoGCL通过同配关系扩展节点级正样本；
- AMPGCL认为feature与structural topology的独立学习仍未充分处理两种分布差异，因此提出多视图自适应组合。

这是明确的问题回应和正式比较，不是仅因架构相似而建立关系。

### 1.2 与ASP的真实差异

必须修正一种过度简化的说法：ASP并非完全没有feature/topology模块间交互。ASP 2023已经存在跨模块同节点表示比较。因此，AMPGCL不能把贡献写成“首次让属性与结构信息交互”。

实际差异在于：
- AMPGCL分别构造feature KNN view与h-hop topology view；
- 使用两套GCN和两套H-Transformer进行并行编码；
- 设置topology、feature、node及feature-topology四项损失；
- feature-topology loss进一步约束两种来源差异在表示中的对应关系。

所以它不是简单把ASP的融合权重换成自适应，也不是ASP-adaptive 2025的前一版本。它是ASP相关问题下的一条并行方法发展路线，且在时间上早于ASP-adaptive。

### 1.3 与HomoGCL的关系

作者将HomoGCL作为利用同配关系扩展节点正样本的相关工作，但AMPGCL并未沿用HomoGCL的在线软聚类、邻居正样本和负角色调整机制。它改变的是feature/topology观察、编码和跨来源目标，而不是HomoGCL的正负关系估计器。

### 1.4 贡献与证据边界

- 作者Table2比较完整方法，不能将性能增益单独归因于H-Transformer或feature-topology loss；
- 公开代码的feature-topology辅助MSE存在N×1预测与N维标签广播，实际变成跨节点广播误差；
- 下游存在按test表现选择多个线性头/融合权重的问题，不能当作严格测试隔离的冻结线性结果；
- 这些是当前公开实现静态路径的事实，不等于作者所有运行均使用相同错误路径。

**关系判断：** ASP→AMPGCL是明确的问题回应/同主题并行发展，不是直接算法继承。ASP→ASP-adaptive是另一条明确版本发展链，不能把AMPGCL插入其间形成单线升级。

---

## 2. P074 CDLG：直接继承DisenGCN的编码器机制，但不是GRACE/MVGRL的直接后续

### 2.1 原论文Related Work

CDLG（IEEE CYBER 2023, pp.23–28；arXiv:2306.11344）在Related Work明确区分：
- GCL代表：GRACE、MVGRL、GCA、DGI；
- 图解耦代表：DisenGCN及后续IPGDN、ADGCN等。

作者明确说明DisenGCN提出neighborhood routing用于节点解耦，CDLG沿用该路由机制。

### 2.2 继承与新增

**DisenGCN → CDLG：明确的编码器机制继承。**
- 继承按不同channel进行邻居路由和聚合；
- CDLG将K个channel表示放进两个增强图观察；
- 新增Node Specificity：同一节点同一channel跨视图为正，其他真实节点为负；
- 新增Channel Independence：同一节点不同channel之间作为负关系；
- 三类目标共同更新一个解耦编码器，最终拼接K个channel作为节点表示。

**GRACE/MVGRL/GCA/DGI → CDLG：GCL背景与比较基线，不是直接算法继承。**
CDLG采用BCE判别式的node specificity与channel independence，不是GRACE InfoNCE的简单改写，也没有继承MVGRL的local-global任务。

### 2.3 贡献与证据边界

- 预训练目标不使用真实标签；20 nodes per class等标签使用发生在下游节点分类；
- 论文Eq.5/6的1−log D排印与标准负样本BCE写法存在差异，不能擅自替作者修正；
- 作者公开代码的CI负项循环存在覆盖/累加问题，实际累计目标与论文逐项CI求和不同；
- 未运行代码，不能断言所有运行必然报错或具体性能影响。

**关系判断：** CDLG是“继承DisenGCN邻域路由编码器＋新增两类GCL自监督关系”的组合发展，不是GRACE、MVGRL或DGI的直接后续。

---

## 3. P168 MDGCL：借鉴MVGRL的扩散视图，但保留local-local节点任务

### 3.1 明确前序

MDGCL（Neural Processing Letters 2024, DOI 10.1007/s11063-024-11672-3）正式全文明确引用MVGRL，并说明MVGRL使用PPR diffusion形成增强图。MDGCL在此基础上增加Markov diffusion，与PPR diffusion共同形成两个确定性图观察。

### 3.2 保留与改变

- 保留GRACE式local-local节点实例InfoNCE；
- 同一节点在两个扩散视图间为正；
- 两视图中其他真实节点为负；
- 两个确定性扩散视图之后再施加FeatureDrop和EdgeDrop；
- 不增加图摘要、社区或子图级对比任务。

因此，MDGCL借鉴MVGRL的PPR扩散观察来源，并将Markov diffusion加入视图构造；它没有继承MVGRL的local-global任务。

### 3.3 贡献边界

作者在Cora/CiteSeer报告local-local版本优于其local-global变体，但这只支持相应数据和配置。不能推广为local-local普遍优于local-global。论文没有确认的作者代码，本轮只依据正式全文。

**关系判断：** MVGRL→MDGCL属于明确的扩散机制借鉴/适配，不是MVGRL完整方法的直接版本扩展。该方法说明全局结构信息可以进入图观察，而不必形成独立全局对比任务。

---

## 4. P177 MUX-GCL：跨尺度对象与软负样本两条研究脉络的结合

### 4.1 作者明确承认的前序路线

MUX-GCL（Electronics 2025, 14(2):396, DOI 10.3390/electronics14020396）将相关工作分成两条：

**跨尺度GCL：**
- DGI：节点patch与图summary；
- InfoGraph：不同尺度的子结构；
- MVGRL：通过扩散增强扩展patch-to-graph对比。

**负样本处理：**
- ProGCL：BMM估计负样本可靠性；
- AUGCL：基于不确定性建模的关系估计；
- HomoGCL：利用同配关系调整正样本。

作者认为跨尺度patch重叠会引入不一致信息，而已有同尺度负样本策略不能直接处理跨尺度patch的重叠关系。

### 4.2 实际新增的学习组织

- 将GCN每一层节点表示作为该节点中心的effective patch，而非显式池化的子图摘要；
- 最终层表示与另一增强视图的各中间层表示建立跨尺度正关系；
- 不同中心节点的跨层表示仍承担负向比较；
- 使用Node2Vec或VGAE得到的纯拓扑表示，对不同hop ego-net进行池化，再估计patch位置亲和度；
- 用亲和度权重调整负项贡献。

这不是增加节点—社区或节点—图摘要任务，而是把同一节点身份比较扩展到不同编码层次，并重新组织跨尺度负样本。

### 4.3 前序关系判断

- DGI/InfoGraph/MVGRL：明确的跨尺度研究先例；MUX-GCL发展的是patch对象构造和比较组织，不是MVGRL的直接算法版本。
- GRACE/GCA：同尺度节点InfoNCE基础参照；MUX-GCL扩展其比较尺度。
- ProGCL/AUGCL/HomoGCL：负样本可靠性/关系调整的相关前序；MUX-GCL将拓扑位置亲和度用于跨尺度patch负项，不是沿用其BMM或不确定性估计器。
- LCN：同主题不同组织；LCN在单图浅深层之间比较同一节点，MUX-GCL在两增强视图间由最终层对各中间层比较，并另设patch亲和度负权。不能因二者都使用层表示而认定直接继承。

### 4.4 贡献边界

MUX-GCL的ω=1−η是结构亲和度代理权重，不是经过校准的真实假负概率。作者代码快照缺依赖/配置并存在test-selection边界，未运行。作者结果不能证明该权重在所有同配图上都提升冻结分类。

**关系判断：** MUX-GCL是跨尺度表示学习与负样本处理两条脉络的明确结合，不是某一篇前序方法的简单升级。

---

## 5. P170 MHGCL-HA：正式论文已确认，但直接前序关系仍不能判定

Pattern Recognition正式页面确认MHGCL-HA发表于Volume 170 (2026), Article 112055，DOI 10.1016/j.patcog.2025.112055。正式摘要将其定位为利用多跳邻域信息在多头输出空间生成视图的GCL方法。

但当前可访问正式正文片段未包含完整Related Work，故不能仅凭多跳表示就认定其直接继承LCN、Sp2GCL或其他多层GCL方法。

当前可确认的作者代码行为：
- 默认2V路径只输出首、末两种hop表示，不是num_heads个独立语义视图；
- 默认损失以首头和其他头构成star型同节点跨视图正关系，其他真实节点为负；
- 各头没有独立语义关系目标；
- 最终拼接输出头作为节点表示。

因此，MHGCL-HA主要改变表示来源和hop增强方式，默认代码并没有为不同hop分配不同语义学习任务。其完整前序关系仍标记为证据不足。

---

## 6. 本轮跨论文综合认识

本轮五篇论文分别代表不同的贡献形成方式：

| 论文 | 前序关系性质 | 真正改变的位置 |
|---|---|---|
| AMPGCL | 明确回应ASP/HomoGCL，非直接版本继承 | feature/topology观察、并行编码及四项关系目标 |
| CDLG | 直接继承DisenGCN编码器机制 | 节点身份区别与通道区别两类自监督关系 |
| MDGCL | 明确借鉴MVGRL扩散机制 | PPR/Markov视图来源，保留local-local任务 |
| MUX-GCL | 结合DGI/InfoGraph/MVGRL跨尺度线与负样本线 | effective patches及拓扑软负权重 |
| MHGCL-HA | 前序证据不足 | 多跳表示生成；默认仍是同节点身份对比 |

### 本轮重要修正

1. ASP不是完全没有feature/topology模块交互；AMPGCL对ASP的批评应限定为分布差异和自适应协调不足。
2. CDLG继承的是DisenGCN的neighborhood routing，不是GRACE/MVGRL的完整目标。
3. MDGCL使用MVGRL的PPR扩散思想，但保留local-local节点目标；不能称为local-global方法。
4. MUX-GCL结合跨尺度表示与软负样本，不是增加一个独立社区或图级任务。
5. MHGCL-HA的多hop输出不等于多个独立语义任务，默认2V代码只形成两个输出头。

---

## 7. 本轮完成范围与未完成事项

**已完成：**
- 核查AMPGCL与ASP/HomoGCL的正式前序定位及真实机制差异；
- 核查CDLG与DisenGCN的编码器机制继承；
- 核查MDGCL对MVGRL PPR扩散机制的借鉴；
- 核查MUX-GCL对DGI/InfoGraph/MVGRL跨尺度线及ProGCL/AUGCL/HomoGCL负样本线的定位；
- 核查MHGCL-HA正式身份与作者代码默认任务组织；
- 将直接继承、问题回应、机制借鉴、同主题路线和证据不足分开。

**未完成：**
- 其他专题中仅完成第一轮综合或资料受限的论文；
- MHGCL-HA正式Related Work和完整消融；
- CDLG正式出版社全文与匿名预印本逐式差异；
- AMPGCL、CDLG、MUX-GCL等作者代码的运行复现；
- N专题R7-6严格盲审和阶段1总体独立反向审查。

本轮不是其他专题全部论文的前序关系穷尽，也不关闭阶段1。

**下一步：** 继续按202项台账检查其他专题尚未完成前序关系覆盖的资产，优先处理有正式全文或明确作者引用关系的论文；对证据不足的论文保留未解决状态，不用代表案例代替全量覆盖。


---

## 8. R3-6 R9后续批次接续（2026-11-30）

**R3-6 R9已完成：** [多任务自监督协调与梯度信号的前序关系核查](W005_STAGE1_R3_REGISTER_RECONCILIATION_R9_2026-11-30.md)。

本批核查P131 AutoSSL、P181 PARETOGNN、P156 GraphTCM、P138 ControlG和P153 GradGCL。主要区分：
- 伪同配性代理指导的任务权重搜索；
- 共享编码器上的MGDA参数梯度协调；
- 独立任务表示之间的相对迁移关系建模与后融合；
- 通过单任务时间块分配训练预算；
- 将样本/表示梯度作为额外学习对象的GCL扩展。

作者明确的关系包括AutoSSL→PARETOGNN的问题回应，以及ControlG对AutoSSL/PARETOGNN/GraphTCM的Related Work比较；这些关系不是代码或算法的直接继承。

**下一批建议：** R3-6 R10核查P085 DCLN与P092 GGD及其DGI/MVGRL前序关系，区分腐化来源组判别、真实节点负样本对比和多目标联合学习。
