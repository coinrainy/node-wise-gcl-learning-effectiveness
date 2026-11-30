# W005阶段1 R3：主要前序关系与论文贡献边界审计（R1）

日期：2026-11-30  
分支：phase2/w005-open-gcl  
状态：**代表性发展关系第一轮核查完成；不是202项论文的全部前序关系审计。**

> **历史工作说明：** R3-1至R3-6的代表性前序关系与贡献边界审计已形成连续记录；R3-6 R1—R10后续定向核查均已完成，阶段1已于2026-11-30正式关闭。本报告中“下一步”只表示当时的研究安排，不是当前待办。

## 0. 本轮目标与核查口径

R1交叉整合和R2剩余资产核对完成后，阶段1进入主要前序关系与贡献边界审计。

本轮不再按专题重讲方法，而是回到“论文之间究竟是什么关系”：
- 后续论文是否明确继承某个前序方法？
- 继承的是模型框架、比较对象、损失、关系来源，还是训练组织？
- 后续论文实际改变了什么，保留了什么？
- 它的新增机制是否改变了节点表示学习？
- 作者证据能够支持到什么程度？

本轮优先审查现有发展脉络中证据较明确、能说明不同贡献形成方式的案例，复用单篇文档和原始论文/作者代码核查：
- ASP 2023与ASP-adaptive 2025；
- GSC与FOSSIL；
- GMI与GMI++；
- N2N CVPR 2022与TPAMI 2024；
- DGI相关方法分支；
- GRACE基础框架上的不同局部扩展；
- gCooL、CSGCL等社区学习方法；
- AutoSSL、PARETOGNN、ControlG与GraphTCM；
- ProGCL与HomoGCL等相近问题下的不同解释。

**关系判定口径：**
- **明确直接发展：** 论文、版本或作者说明明确继承前序方法/框架，并且可以指出实际保留和改变的机制；
- **同一研究的版本扩展：** 会议版/期刊版或同一方法的扩展版本，不作为两次独立机制验证；
- **问题递进/同主题细化：** 后续工作继续处理相近问题，但不能证明它是前作算法的直接继承；
- **并行路线/共享基础：** 论文采用相同经典框架或讨论相似问题，但没有直接继承证据；
- **机制关联：** 两篇论文在某个环节相似，不能据此建立发展链。

不根据发表年份、论文标题、模块名称或作者团队相同就推断直接继承。未取得全文/代码的地方明确保留证据缺口。

本轮继续遵循阶段0资料边界：不使用W001–W004历史研究或Suitable实验，不重读全部论文全文，不扩大原始202项论文池，不提出项目方法或实验。

---

## 1. 明确的方法发展关系

### 1.1 ASP 2023 → ASP-adaptive 2025

**明确直接发展**

**前序方法：ASP（AAAI 2023）**

ASP已经包含属性保持与结构保持两个学习模块：
- 属性模块先把原图局部表示与属性图信息组合，再进行同节点跨表示比较；
- 结构模块比较局部结构表示与高阶结构表示；
- 另外设置跨模块节点表示比较；
- 三项共同训练，保留真实异节点负样本。

因此，2025年工作并不是第一次进行属性/结构表示组合，也不是第一次建立多项节点身份比较。

**后续方法：ASP-adaptive（TNNLS 2025）**

实际变化集中在三个位置：
1. 属性/结构组合由固定方式发展为节点自适应组合；
2. 结构表示由固定高阶结构来源发展为多尺度传播组合；
3. 去掉2023年的跨模块直接对齐目标，保留属性模块和结构模块各自的节点级比较。

**保留机制：**
- 属性与结构两个表示模块；
- 各模块内部同节点跨表示正关系；
- 真实节点负向比较；
- 多来源节点表示共同形成最终读出。

**真正改变：** 不是增加一个融合权重，而是改变“不同来源表示在何时组合、哪些表示需要直接对齐、不同节点怎样组合结构与属性信息”。

**作者证据边界：**
- ASP 2023正式全文、作者表格和固定代码主路径已核；
- ASP-adaptive 2025正式摘要、历史原文记录和固定作者代码已核，但本轮未重新取得完整出版社PDF和逐项消融表；
- ASP-adaptive公开代码存在参数形参错序、未使用参数、未进入forward的分支及评估脚本问题；
- 代码静态问题不否定论文学习思想，也不能把代码路径与论文表格当成已复现的一致实现；
- 作者关于共享信息与性能非单调关系的实验只支持其特定数据与配置，不是所有同配图的普遍规律。

**贡献判断：** 这是保留成熟双模块结构、针对模块间关系和多尺度组合方式进行集中修改的典型案例。它的贡献不能简化成“增加自适应权重”，也不能将全部性能变化归因于该权重。

单篇依据：[ASP 2023](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/ASP_2023.md)、[ASP-adaptive 2025](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/ASP_adaptive.md)。

### 1.2 GSC → FOSSIL

**明确直接发展**

**前序方法：GSC（ECCV 2022）**

GSC的完整学习方式包括：
- 从原图中为中心节点采样局部子图；
- 使用可学习生成器形成对应的生成子图；
- 对原始子图与生成子图进行特征/结构匹配；
- 通过子图级正负比较训练编码器和生成器；
- 最终冻结原图编码器表示做节点分类。

GSC的负对象是错配子图，不是普通的其他真实节点embedding负样本。

**后续方法：FOSSIL（TMLR 2025）**

FOSSIL明确继承局部子图采样、可学习生成和子图匹配，但将完整训练组织进一步发展为：
1. 保留子图级FGWD匹配；
2. 增加节点级跨视图实例InfoNCE，使用其他真实节点表示作为负样本；
3. 将属性和结构表示分开编码，再通过节点门控形成融合表示；
4. 对编码器/生成器与融合门控采用分步参数更新；
5. 最终读取原图融合节点表示，而不是把生成子图或运输匹配结果直接作为推理输出。

**保留机制：**
- 局部成员集合及其内部结构；
- 原始子图和生成子图的对应关系；
- 子图级匹配任务；
- 可学习生成器参与训练。

**真正改变：** FOSSIL不是简单把GSC损失旁边再加一个InfoNCE。它重新安排了节点级和子图级任务的关系、表示融合职责以及参数更新路径，使节点身份竞争与成员结构匹配共同影响节点表示。

**作者证据边界：**
- GSC正式全文、补充材料及固定作者代码核心路径已核；
- FOSSIL正式全文、主要训练/模型/损失/评价代码已核，未运行；
- GSC公开代码与论文公式在BCE输入、OT计划及结构代价等方面有差异；
- FOSSIL代码与论文在邻接归一化、FGWD成本、子图采样和评估选择上也存在边界；
- FOSSIL作者Table3缺少同架构node-only关键对照，部分简单pooling+node配置在某些数据集优于完整FGWD+node；
- FOSSIL公开评估代码存在test指标参与线性分类器结果选择的问题，不能作为本项目严格测试隔离协议。

**贡献判断：** GSC→FOSSIL说明，一篇后续论文可以保留前作的核心对象和匹配机制，但通过增加一个不同层次的节点任务、重新组织表示和参数更新形成实质发展。作者证据支持的是完整配方，而不是每个新增组件都独立有效。

单篇依据：[GSC](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/GSC.md)、[FOSSIL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/FOSSIL.md)。

### 1.3 GMI → GMI++：同一研究的扩展，不是两篇独立方法验证

**明确版本/方法扩展**

GMI以节点与其局部support graph之间的图互信息为核心，将节点与邻域属性的信息分解为局部项，并根据节点关系确定邻居贡献权重。

GMI++进一步把随机游走产生的PPMI共现关系纳入局部权重，使节点关系不仅受局部连接影响，也能体现更远距离的拓扑共现。

**保留：**
- 节点—support graph的局部信息学习；
- 邻居贡献权重；
- 结构关系参与互信息估计。

**改变：**
- 关系权重由局部表示相似和结构信息，进一步引入更远距离的PPMI共现。

**不能夸大：**
- GMI++的global主要通过PPMI影响局部权重，不等于增加DGI式全图summary对比任务；
- 已核的公开GMI-mean代码不能直接视为TPAMI扩展GMI++的完整实现；
- 该方法的负对象主要服务于互信息边缘分布估计，不等于传统节点身份InfoNCE负样本池；
- 代码还包含结构重构目标，不能只描述为一个局部互信息损失。

**贡献判断：** 这是在已有局部关系估计基础上增加更远距离关系依据的集中扩展；不能把它包装成“首次使用全局信息”。

单篇依据：[GMI/GMI++](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GMI.md)。

### 1.4 N2N CVPR 2022 → TPAMI 2024

**同一研究的版本发展**

CVPR 2022会议版与TPAMI 2024期刊版是同一研究脉络的前身与正式扩展，不应计作两篇独立机制验证。

其核心学习方式是将中心节点与邻域成员聚合后的表示进行对齐，并通过真实节点候选形成对比目标。它与NCLA的主要区别在于：
- N2N先形成邻域表示，再与中心节点比较；
- NCLA让多个真实邻居分别参与节点比较。

N2N的TAPS-1、TAPS-k和全邻域也不是三个独立的研究范式，而是邻域成员选择范围不同。

期刊版还包含NF-N2N等无负样本扩展，不能把它们与保留传统节点负向比较的URL路径混为一谈。公开旧URL代码还存在真实类别数进入输出维度、下游分类标签使用及实现与论文表述差异，不能直接作为项目合规实现。

**贡献判断：** 同一研究的期刊扩展不能被当作两次独立实验支持；版本新增内容需要与会议版原始贡献分开核对。

单篇依据：[N2N](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/N2N.md)。

---

## 2. DGI相关方法：一个基础目标可以向多个方向发展，但不是一条单线升级链

DGI的基础任务是节点patch与全图summary之间的JS/BCE判别，单图负对象来自特征行打乱后的corruption patch，而不是其他真实节点的干净embedding。

后续相关工作改变的位置不同：

| 方法 | 相对DGI的主要变化 | 仍然保留/新增的任务 | 关系性质 |
|---|---|---|---|
| MVGRL | 从单图local-global扩展到原图/扩散图跨视图local-global | 跨视图节点—全局summary判别 | 明确共享DGI式目标思想，但不等于节点身份InfoNCE |
| DIMP | 改变消息传递方式，让消息依赖源/目标节点交互和通道权重 | 仍然只有DGI式node-global任务 | 编码器机制变化，不是目标任务扩展 |
| DGSI | 增加局部邻域summary及结构信息目标 | global MI、local MI、结构预测/分布约束 | 从单一global目标扩展到多种对象/结构任务 |
| HDMI | 增加节点—属性、节点—全局与属性联合对象判别 | extrinsic、intrinsic、joint三种MI判别 | 多目标扩展；实际目标不严格等同高阶MI公式推导 |

### 2.1 这组方法说明什么？

1. 改变图视图，不一定改变互信息估计器或比较任务；
2. 改变编码器，不一定改变训练目标；
3. 增加比较对象，可以形成新的学习要求，但需要检查各目标是否真正更新最终节点表示；
4. 同样使用JS/BCE，不代表比较对象和负对象相同；
5. DGI类corruption负对象不能与真实节点身份负样本混为一谈。

**贡献边界：** MVGRL、DIMP、DGSI、HDMI是围绕DGI式自监督判别发展出的不同方向，不应排列成“DGI→MVGRL→DIMP→DGSI→HDMI”的算法升级链。

单篇依据：[DGI](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/DGI.md)、[MVGRL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MVGRL.md)、[DIMP](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/DIMP.md)、[DGSI](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/DGSI.md)、[HDMI](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/HDMI.md)。

---

## 3. GRACE基础框架上的局部发展：共同底座不等于共同问题

IFL-GCL、POT、Contrast-Reg和Architecture Matters都围绕GRACE/GCA等成熟GCL机制展开，但改变位置不同。

| 方法 | 保留的原有机制 | 实际新增/改变 | 关系性质 |
|---|---|---|---|
| IFL-GCL | 双视图、同ID正样本、真实节点候选和原InfoNCE分母 | 周期性发现额外正关系，加入逐项正向学习要求 | 原对比目标内部扩展 |
| POT | GRACE节点身份InfoNCE和真实节点负样本 | 增加节点级margin/compactness辅助约束 | 原目标加辅助判别目标 |
| Contrast-Reg | 基础GCL真实节点负向比较 | 增加原始与corruption观察相对于共同参照方向的辅助判别 | 原GCL加辅助任务 |
| Architecture Matters | 对GRACE等已有模型进行目标/编码器拆解 | 分析显式正向、负向目标与编码器隐式机制 | 机制分析，不是新的GCL方法 |

### 3.1 这些方法为什么不能被归为同一种“GRACE改进”？

- IFL-GCL改变了哪些节点对作为额外正向要求进入原候选分母；
- POT改变了节点表示还需要满足的辅助判别要求；
- Contrast-Reg增加了一个corruption来源的二元判别任务；
- Architecture Matters主要帮助理解原有框架中显式和隐式机制的作用。

它们都可能保留GRACE的节点实例竞争，但不是同一研究问题，也不能把它们的效果简单相加或互相替代。

### 3.2 贡献边界

- IFL-GCL的公开实现存在双向缓存、分块路径与论文目标不完全一致的问题；
- POT的理论下界和公开评价路径存在已记录疑点；
- Contrast-Reg的辅助判别对象不是其他真实节点embedding，且其标签诊断不等于标签参与无监督目标；
- Architecture Matters的消融配置并非所有数据集均保持完全相同的增强条件，不能把全部结果解释为单一目标的因果效应。

**贡献判断：** 使用同一个成熟底座不意味着贡献重复。关键是实际改变的学习要求、比较对象和梯度路径是否不同，以及作者证据是否支持该具体变化。

单篇依据：[IFL-GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/IFL_GCL.md)、[POT](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/POT.md)、[Contrast-Reg](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/Contrast_Reg.md)、[Architecture Matters](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/Architecture_Matters.md)。

---

## 4. 同主题研究并不自动构成直接继承

### 4.1 gCooL与CSGCL：问题递进，不确认严格直接后续

gCooL已经将社区结构引入节点表示学习：
- 学习社区分配；
- 保留节点身份对比；
- 增加节点—社区比较。

CSGCL进一步关注社区强度及不同社区对节点比较的影响差异。它与gCooL处于相近社区感知GCL问题脉络，但现有证据支持的是问题递进/同主题细化，不足以称为严格直接算法继承。

两者实际机制不同：
- gCooL学习社区分配并增加节点—社区目标；
- CSGCL主要以固定社区强度影响图观察和节点pair贡献。

不能把“社区进入GCL”本身称为CSGCL的新贡献，也不能把CSGCL的所有收益归于Team-up。

### 4.2 ProGCL与HomoGCL：相近现象，不同原因解释

ProGCL关注高相似节点不一定是真正有价值的困难负样本，因此调整负样本贡献。

HomoGCL关注图同配关系可能已经提供正向学习依据，因此扩展邻居正样本。

二者都涉及图结构与节点关系，但一个主要改变负向贡献，另一个主要增加正向学习要求。不能把HomoGCL视为ProGCL的简单后续，也不能将两者统一称为假负样本筛选。

### 4.3 AutoSSL、PARETOGNN与ControlG：并行的任务协调方案

- AutoSSL：调整全局任务权重；
- PARETOGNN：协调共享编码器的多任务梯度；
- ControlG：分配任务训练时间。

三者分别改变任务权重、参数更新方向和训练时间预算。现有证据支持并行解决方案，不支持直接算法升级链。

GraphTCM又是不同问题：它独立训练任务，再测量任务表示间迁移关系并融合，不是另一种梯度协调器。

---

## 5. 本轮对“为什么小幅改动也能形成论文贡献”的进一步判断

本轮确认了四种常见但不同的贡献形成方式：

1. **在成熟框架中改变一个关键学习环节。** ProGCL、IFL-GCL、POT等保留原有节点实例学习，但分别改变负样本可靠性、正向关系要求或辅助判别。
2. **重新解释原问题，改变学习方向。** HomoGCL不是单纯增加邻居，而是从图同配关系解释正向学习依据。
3. **在已有机制上细化一个重要假设。** ASP-adaptive改变属性/结构组合和跨模块对齐假设；CSGCL研究社区强度差异，但不等于首次使用社区。
4. **改变比较对象或训练组织。** GSC→FOSSIL保留子图任务并增加节点身份目标；ControlG从每步任务梯度组合转向任务训练时间安排。

这些案例支持一个更严格的判断：

**论文的改动可以很小，但它所针对的学习问题、与最接近前序方法的区别、实际梯度行为和作者证据必须足够具体。**

仅仅换一个损失、权重、聚类算法或融合模块，不足以自动构成研究贡献。反过来，也不能因为方法只改了一个环节，就认定它没有价值。

---

## 6. 当前R3完成范围与未完成内容

### 已完成
- 核查4组证据较明确的直接发展/版本关系；
- 梳理DGI与GRACE两类基础框架周围的不同发展分支；
- 区分直接继承、同一研究版本扩展、问题递进、并行路线和机制关联；
- 重新审查gCooL/CSGCL、ProGCL/HomoGCL、AutoSSL/PARETOGNN/ControlG等容易被误判为线性发展链的关系；
- 将每个案例的保留机制、实际变化、作者证据和不能夸大的结论分开。

### 尚未完成
- 对202项台账中其他主要论文逐一核实最接近的前序工作；
- 对负样本可靠性、候选集合、负对象构造、群体/成员、多粒度和表示来源等其他发展脉络补齐直接/并行关系；
- 对所有论文的作者消融与代码差异进行统一的贡献边界复核；
- N专题R7-6严格盲审；
- 阶段1总体独立反向审查。

因此，本报告只是R3第一轮代表性前序关系审计，不是全部论文前序关系审计，也不关闭阶段1。

---

## 7. 下一步

建议继续R3，下一轮重点审查尚未充分核对的几条发展脉络：
1. 负样本可靠性、困难程度、集合组成和训练参与日程之间的前序关系；
2. 邻居/群体/原型/子图等不同比较对象的前序关系；
3. 多视图、多表示和跨层学习中的直接继承与并行路线；
4. 相同目标函数在不同对象、候选和分母下形成的贡献边界。

继续优先使用已有单篇资产和原文证据，不重新扩大论文池，不进入项目方法构思或实验。


---

## 8. R3后续轮次接续记录（2026-11-30）

**R3-2已完成：** [W005阶段1 R3-2：负样本学习发展关系与贡献边界审计](W005_STAGE1_R3_PREDECESSOR_AND_CONTRIBUTION_AUDIT_R2_2026-11-30.md)。

R3-2进一步核查：
- DCL/HBNM作为跨领域前序思想如何在ProGCL中被图特有地重述；
- GDCL→SAGCL-Zhao的明确伪簇筛负继承，以及后续结构学习新增内容；
- PHASES与NML-GCL的引用关系和算法机制差异；
- PHASES与SIGNA的同作者/引用关系，以及两种掩码作用方向的区别；
- ProGCL、AUGCL、AdaS、DGCL-PU、MDGCL和NML-GCL不同的负关系估计方式；
- PNS、GRAIL、NegAmplify、AdNGCL v2、ConCur、PHASES等不同的负集合与参与组织；
- E2Neg/E²GCL改变直接训练节点范围，与普通负key选择的区别。

**当前R3进度：** 已完成R3-1代表性基础框架/跨方向关系审计，以及R3-2负样本学习关系审计。全部论文前序关系仍未穷尽。

**当时下一步（已完成）：** 上述对象路线已在R3-3完成第一轮审计，详见[W005阶段1 R3-3报告](W005_STAGE1_R3_PREDECESSOR_AND_CONTRIBUTION_AUDIT_R3_2026-11-30.md)。当前下一步为R3-4：多视图、表示来源及跨层学习的发展关系审计。


---

## 9. R3-3后续轮次接续记录（2026-11-30）

**R3-3已完成：** [W005阶段1 R3-3：群体、邻居、原型、子图与多粒度比较对象的发展关系审计](W005_STAGE1_R3_PREDECESSOR_AND_CONTRIBUTION_AUDIT_R3_2026-11-30.md)。

本轮完成：
- 区分N2N邻域聚合与NCLA逐成员比较；
- 区分gCooL、HomoGCL、CSGCL、DCMSL、DPCAC的群体职责；
- 核查CSGCL→DCMSL的发展联系；
- 区分节点—原型、群体—群体特征池化、成员分配向量比较；
- 核查GSC→FOSSIL直接发展关系；
- 比较SUBG-CON、LS-GCL、STAR、MGDRL等子图/集合任务；
- 比较G-Zoom、MTGCL、HCL、HPoolGCL、LCN、MLGCL、Str-GCL等多粒度/跨层对象。

**当前R3进度：** R3-1基础框架及跨方向关系、R3-2负样本学习、R3-3群体/邻居/原型/子图/多粒度对象三轮代表性审计已完成。全部论文前序关系仍未穷尽。

**下一步：** R3-4转向多视图、表示来源及跨层学习的发展关系；区分图观察来源、表示来源、比较任务、参数共享/梯度路径和最终节点读出。


---

## 10. R3-4后续轮次接续记录（2026-11-30）

**R3-4已完成：** [W005阶段1 R3-4：多视图、表示来源与跨层学习的发展关系审计](W005_STAGE1_R3_PREDECESSOR_AND_CONTRIBUTION_AUDIT_R4_2026-11-30.md)。

本轮完成：
- 区分图观察来源、表示来源、学习关系、参数更新角色和最终读出；
- 比较GraphECL、Sp²GCL、FB-GCL等不同来源表示的任务组织；
- 核查ASP 2023→ASP-adaptive 2025直接发展关系；
- 比较LCN、MUX-GCL、MHGCL-HA和H/Z的跨层/多跳任务；
- 区分FOSSIL、Str-GCL、ASPECT、MERIT中的融合、辅助表示和online-target角色；
- 将作者证据、公开代码差异及读出边界分开。

**当前R3进度：** R3-1基础框架及跨方向关系、R3-2负样本学习、R3-3群体/邻居/原型/子图/多粒度对象、R3-4多视图/表示来源/跨层学习四轮代表性审计已完成。全部论文前序关系仍未穷尽。

**下一步：** R3-5对R3-1至R3-4整体发展关系与贡献边界进行复核，检查重复、遗漏、错误的直接继承判断和证据等级，并建立未核关系台账。

---

## 11. R3-5整体复核补充：GMI/GMI++关系口径（2026-11-30）

GMI与GMI++属于同一篇TPAMI论文内部的标准形式与扩展形式：GMI++在GMI局部support-graph权重中加入随机游走PPMI共现信息。它们不是两篇独立论文之间的前序关系，也不能计为两次独立作者实证。后续总表统一将其标为“同一论文内部的方法扩展”。

此外，R3-1中ASP、GSC/FOSSIL和N2N版本等案例与既有VIEWREL、GROUPREL、POSREL及总发展脉络存在重叠；本报告用于对这些关系作代表性核查，不替代已有专题覆盖，也不将重复案例计作新增发现。


---

## 12. R3-5整体复核完成与下一步（2026-11-30）

**R3-5已完成：** [W005阶段1 R3-5：R3-1至R3-4整体发展关系与贡献边界复核](W005_STAGE1_R3_PREDECESSOR_AND_CONTRIBUTION_AUDIT_R5_2026-11-30.md)。

本轮将R3四轮审计与DEVLINE、POSREL、NEGREL、GROUPREL、TASKREL、VIEWREL及202篇论文身份台账对照，统一关系分类并处理重要边界：
- GMI/GMI++为同一TPAMI论文内部扩展；
- HCL/HBNM为同一篇ICLR 2021论文，HBNM/HCL只是B资产文件索引名；
- CSGCL→DCMSL属于作者明确的问题递进与机制发展，不声称代码直接继承；
- TriCL→H²CL补入为原生超图的代码/实现继承；
- MUX-GCL与DGI/InfoGraph/MVGRL属于明确跨尺度相关工作脉络，不是直接算法继承。

**当前R3进度：** R3-1至R3-4代表性关系审计及R3-5整体复核完成。R3不是202篇论文的逐篇前序关系审计，也不替代五份专题发展关系报告。

**下一步：** 以202篇论文身份台账为唯一清单，逐项对照前序关系、解决方式、实际新增、作者证据和贡献边界；复用现有单篇资产和专题报告，只对未核、资料冲突或证据不足处定向回到原文/代码。随后完成N专题R7-6严格盲审及阶段1总体独立反向审查。


---

## 13. R3-6 R5接续：P021/P038/P048/P050及P090补充（2026-11-30）

**固定报告：** [W005阶段1：202篇论文前序关系与贡献覆盖台账对照（R3-6 R5）](W005_STAGE1_R3_REGISTER_RECONCILIATION_R5_2026-11-30.md)。

本轮主要核查：
- GALE：结构等价理论、AE-GNN/GRAPE/Autobahn及GCL身份对比背景；不确认直接GCL算法继承。
- IFL-GCL：NaP→IFL-GCL为同团队明确发展；DGCL-PU是已存在的PU-GCL前序；Node Similarity是更早但未在可读参考文献中发现的近邻。
- NeRS：signed relational target与SGCL、Node Similarity、IFL-GCL等关系目标并行，不确认直接继承。
- Node Similarity：属性/PPR anchor条件正负分布与GRACE/GCA目标层扩展；正式KDD版全文仍受限。
- GCLPS：恢复NCLA、GDCL、GCA/JOAO等引用前序；发现CN119202713A早期公开的高度相似技术流程，保留prior-art核查边界。

**当前R3-6进度：** R1–R4及R5第一、第二部分已完成；P021/P038/P048主要前序关系已核，P050预印本层面已核但正式版差异未解决，P090论文自身引用链已恢复但专利差异/公式/代码仍待核。P052、P062继续受正式版本/审稿稿资料限制。

**下一步：** 定向处理P052/P062和P050正式版差异、P090专利逐项对照；随后检查其他专题中尚未完成前序关系覆盖的论文。阶段1保持开放。


---

## 14. R3-6 R6接续：P052 PMGCL与P062 WLGCL（2026-11-30）

**固定报告：** [W005阶段1：202篇论文前序关系与贡献覆盖台账对照（R3-6 R6）](W005_STAGE1_R3_REGISTER_RECONCILIATION_R6_2026-11-30.md)。

本轮完成：
- P052 PMGCL正式IJMLC 2026发表身份和ProGCL/NCLA引用前序核查；明确ProGCL的BMM可靠负估计与PMGCL的BMM正关系识别是估计器作用方向的扩展，正式正文公式仍受限。
- P062 WLGCL正式TMLR 2026发表身份、MoCHi困难负插值前序及WL结构关系来源核查。
- 发现WLGCL与P090 GCLPS在特征/结构关系交集正样本方面的近邻关系，并明确两者集合公式不同。
- 逐文件比较WLGCL当前官方main与固定旧提交，发现论文定义的P_v和P_inter额外正样本未进入默认代码损失；保留论文—代码差异。

**下一步：** P050正式KDD版与预印本差异、P090专利逐项技术对照；随后继续其他专题未完成的前序关系覆盖。阶段1保持开放。
