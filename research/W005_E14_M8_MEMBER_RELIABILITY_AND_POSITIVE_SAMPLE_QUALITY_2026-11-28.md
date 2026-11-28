# E14-M8 第一轮：成员可靠性与正样本关系质量

> **当前GCL术语说明（2026-11-29）：** 本报告保留当轮研究记录。涉及节点级跨视图同一实例匹配时，当前统一称“节点实例对比”；“其他真实节点负样本”不表示已知语义异类。多视图、多尺度、多粒度和层次化按具体对象与结构分别理解，统一规则见[GCL术语与研究内容全面复审](W005_E_GCL_TERMINOLOGY_AND_CONTENT_AUDIT_2026-11-29.md)。

日期：2026-11-28  
分支：phase2/w005-e-group-learning  
轮次：第21轮（E14-M8第一轮，部分完成）  
状态：新增SPGCL完整方法资产，复用HEATS/GPS/ASFS及B分支方法完成关系质量机制对照；成员级可靠性仍未充分覆盖。本轮不进入正式综合、不启动训练或选题。

## 1. 本轮研究目标

接续E14-M7，研究真正估计成员质量/可靠性并影响多成员对比或群体表示的成熟方法。重点区分：
- 节点对之间的正关系是否可信；
- 节点作为某个群体成员是否可靠；
- 节点对当前目标是否困难；
- 节点在图结构中是否具有代表性；
- 节点对某个社区的归属程度。

本轮先利用已研究资产，避免重复搜索和重复建档，再补充一篇2026年ICML节点级GCL方法SPGCL及其公开实现静态核查。

## 2. 新增完整方法：SPGCL

新增[SPGCL主文档](w005_methods/SPGCL.md)。

论文：Lianze Shan et al., *Revisiting Positive Samples in Graph Contrastive Learning: From the Perspective of Message Passing*, ICML 2026, PMLR 306。作者公开代码固定检查版本为'2e265f8770bb3b192fbba27fca26caa2c67c2baf'。

### 2.1 完整学习方式

作者提出GNN message passing可能在对比优化前先提高正样本相似度（pre-alignment effect）。其理论分析将正样本学习有效性与特征维度的Dirichlet energy联系起来。

- 高能量特征：经GCN传播，保留图上局部变化；
- 低能量特征：经MLP独立映射，不进行图传播；
- 两路表示相加得到节点表示；
- 低能量特征的节点间余弦相似度只用于原图边上的Bernoulli正样本选择，p=min(αS,1)；
- 采样得到的真实邻边为正样本，其他真实节点为负样本；
- 最终优化标准多正样本InfoNCE，不增加独立聚类/重构损失。

### 2.2 项目适配与边界

论文方法不依赖真实标签/类别数，保留真实节点负样本，包含六个同配属性图，并采用冻结表示线性评价。它是本轮任务适配度较高的成熟方法。

但它不是群体成员可靠性估计：它根据低能量特征估计**pair-level positive relation**，不产生一个节点在群体中的member confidence；候选正样本也限于原图已有边。未被采样的边进入剩余节点负集合。

### 2.3 作者结果与消融

作者Table1在Cora/CiteSeer/PubMed/Photo/CS/Computers报告85.44/73.49/87.19/94.83/95.03/91.04；对照GRACE为84.23/70.77/86.02/92.57/93.05/88.78。作者称十次随机实验；Appendix B.3写同配图按1:1:8划分、冻结表示线性评价，且文字称报告F1。

Table4中去除EAP对Cora/Photo/CS影响分别为−1.34/−1.62/−2.04；去除EPS分别为−0.53/−0.84/−0.36。由此不能把完整方法收益单独归因于正样本筛选，EAP在同配图上贡献更大。

### 2.4 公开代码差异

同配分支静态核查发现：
- 代码的Dirichlet energy使用degree-normalized feature difference，与论文Eq13/14原始差异公式不同；
- 代码用低能量维度余弦生成Bernoulli保边概率，'drop_prob'变量名实际表示keep probability；
- 代码逐epoch重新抽边，且前'edepoch'轮使用原图完整边；论文Algorithm 1未描述相同warm-up/重抽样；
- 代码额外mask高能量特征；
- Cora脚本在冻结表示后额外做3轮归一化邻接传播，论文方法最终表示没有描述这一步；
- 代码probe使用20%训练、80%测试、'accuracy_score'，每次预训练内3次划分；论文写1:1:8、十次随机、F1。公开代码未能作为论文表格的精确复现。

没有运行代码或作者实验。

## 3. 复用的成熟方法：正样本关系质量与成员可靠性不是一回事

### 3.1 HEATS（CVPR 2024，复用W001既有研究）

原文§3.1–3.2 Eq3–7、§4.1/4.3已在W001的[重叠成员关系报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/W001_OVERLAPPING_MEMBER_RELATION_DEVELOPMENT_2026-11-27.md)中核查。

- 使用全局自表达矩阵形成块对角正样本集合；
- \(H=ZH+E\)并对E使用\(\ell_{2,1}\)正则，以表示sample-specific outliers；
- 正样本集合由矩阵非零项确定，矩阵数值同时作为正关系权重；
- 对比目标仍保留跨视图身份正与剩余真实节点负；
- 矩阵构造与对比优化交替更新。

HEATS不是逐成员可靠度估计：其理想块内关系权重相等，E用于样本离群；而且块数k的搜索上界依赖真实类别数，不符合本项目约束。它是群体/整体关系矩阵如何形成正样本的成熟先例，不重复建档。

### 3.2 GPS与ASFS（复用main摘要级资产）

main既有[关系组织比较报告§3.2–3.4](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/PHASE2_RELATION_ORGANIZATION_COMPARISON_2026-11-25.md)已记录：
- GPS：中心性、拓扑距离、邻居重叠和语义距离四指标选正样本counterpart，三个对比目标；摘要声称不依赖真实标签，但负池、类别数、精确公式和冻结读出未核。
- ASFS：属性自适应阈值、结构可靠性确认正样本、深度聚类动态自校正；ScienceDirect页面403，全文和作者代码未取得，类别数、负样本和冻结读出未知。

两者已是正样本关系组织的直接先例，不能把“多指标选正”或“属性+结构筛选”当作未被研究；但证据不能升级为完整机制。

### 3.3 B分支方法复用

- **HiTCo-GCL**：PageRank和共同邻居等拓扑指标选代表邻居；公开main路径实际'num=1'。这是结构代表性，不是语义可靠性。
- **HSAN**：基于伪聚类关系与属性/结构相似度周期性更新pair权重；强调高置信节点对中的困难正、负样本。权重反映pair hardness，不等于可信度。
- **UGCL**：不确定性同时参与视图结构与负样本对比权重；本分支B文档指出它更直接作用于负关系，不是正成员可靠性。
- **ProGCL**：可靠度×困难度用于负样本权重/混合，原真实节点负池保留；不等于正样本成员质量估计。
- **B²-Sampling**：部分证据显示balanced覆盖与biased关系修正结合；全文/公式/代码仍未得，暂不把它写成已核成员可靠性方法。

以上均复用B/W001既有资产，不重复建档。

## 4. 关系质量概念区分

| 量 | 代表方法 | 实际回答的问题 | 不等于 |
|---|---|---|---|
| 模糊成员归属 | FCGL | 节点对多个群体分别属于多少 | 节点信息可靠性 |
| pair正关系质量 | SPGCL、GPS、ASFS | 两个节点是否适合作为正关系 | 单个节点的全局质量 |
| 群体/全局关系结构 | HEATS | 哪些节点形成共同正样本块 | 块内成员贡献差异 |
| 结构代表性 | HiTCo-GCL、CAP | 哪些节点在拓扑/子图中更具代表性 | 语义正确性 |
| pair困难度 | HSAN、ProGCL | 当前关系对模型是否难 | 关系是否可信 |
| 负关系不确定性 | UGCL、ProGCL | 某个负样本是否可能并非真负 | 正样本成员可靠性 |

## 5. 本轮独立判断

1. **正样本关系质量已经有直接GCL先例。** HEATS、GPS、ASFS、SPGCL分别覆盖全局自表达、四指标counterpart、属性/结构/聚类动态校正、低能量特征引导的邻边概率采样。不能再把宽泛的“估计可靠正样本”作为新颖性主张。
2. **这些方法多在pair层面工作。** SPGCL的p_ij、GPS的counterpart、ASFS的结构确认都围绕节点对；它们不自动回答一个节点作为某个群体成员对群体表示贡献多少。
3. **HEATS是群体层面矩阵，但不是成员贡献分配。** 块内权重相等，E处理样本离群；k依赖真实类别数。
4. **结构代表性、成员归属和可靠性不同。** 高PageRank、处于代表性子图或具有高模糊成员度，不代表其属性/关系一定可信。
5. **困难度与可靠性不同。** HSAN高权重强调难样本，ProGCL将可靠度与困难度相乘；不能把难样本权重解释为正关系可信概率。
6. 当前仍缺少一篇完整核实、直接估计“节点在某个群体/成员集合中的贡献质量”，并在静态普通属性图节点级GCL中保留真实节点负、未知类别数及冻结线性读出的成熟方法。本轮不能据此宣布研究空白，只能说现有已核资产尚未提供完整答案。

## 6. 本轮质量与下一步

本轮目标**部分完成**：新增SPGCL完整资产和代码静态审计，复用HEATS/GPS/ASFS及B分支方法建立了关系质量机制图；但ASFS/GPS仍是摘要级，成员级可靠性没有得到完整方法证据。

下一轮继续E14-M8第二轮：
- 优先寻找显式估计群体成员贡献/实例质量、并用于集合表示或多成员对比的成熟方法；
- 允许从多实例学习、集合表示、鲁棒聚合等领域借鉴，但核清其可靠性来自标签、注意力、模型不确定性还是数据结构；
- 继续尝试获取ASFS/GPS全文或作者实现，不重复访问已确认受限入口；
- 不把普通节点相似度、群体归属或困难度重新命名为成员可靠性；
- 暂不构思新方法、不启动训练、不进入方向综合。

本轮新增1份方法主文档（SPGCL），复用HEATS/GPS/ASFS及B分支资产；无代码运行、无复现、无训练、无正式选题。

## 7. E14-M8第二轮：跨领域成员贡献与可靠性校准

在GCL直接方法之外，本轮补充完整核查Bayes-MIL，并核对2026年UAMIPL摘要，目的是寻找真正将“成员重要性”和“成员可靠性”区分开的成熟机制。

### 7.1 Bayes-MIL（ICLR 2023）：实例重要性与实例不确定性分开

新增跨领域主文档[Bayes-MIL](w005_methods/Bayes_MIL.md)。作者在WSI多实例学习中发现，确定性attention权重并不可靠地对应真实阳性patch。Bayes-MIL将attention参数概率化，学习参数后验，并为每个patch的attention建立随机分布；将不确定性拆为model uncertainty和data uncertainty。

它还通过slide-dependent patch regularizer（SDPR）把bag标签和MIL逻辑写入训练：
- 负bag中的所有patch都应为负，attention分布被约束在接近0的一侧；
- 正bag中允许部分patch获得高attention、其余保持低attention，并要求这些选择具有较高置信度；
- 通过logit-normal先验和KL正则约束每个patch的attention后验；
- 近似convolutional CRF进一步利用patch空间邻接关系平滑attention后验。

作者在CAMELYON16/17做bag分类和patch定位；CAMELYON16 Bayes-MIL-APCRF报告patch precision0.8107、FROC0.4919、AUROC0.9129及slide accuracy0.9000±0.04、AUC0.9479±0.05、ECE0.122±0.04。它是完整的实例级不确定性机制参照，但依赖bag级弱监督标签，且没有GCL节点负样本。

### 7.2 UAMIPL（Neurocomputing 2026）：可靠性校准attention

*Uncertainty-aware Multi-Instance Partial-Label Learning via Evidential Deep Model*, Gaowen Jie et al., Neurocomputing 701 (2026), Article 134578。

正式摘要确认：
- global uncertainty：对instance-scoring参数进行Bayesian建模；
- local uncertainty：通过evidential机制估计每个instance的局部不确定性；
- 组合形成可靠性信号，用来校准原始attention score，得到uncertainty-aware aggregation coefficients。

这比Bayes-MIL的“输出attention不确定性并用于解释/定位”更直接地把可靠性信号用于成员聚合权重。但当前只能核正式摘要/引言片段，完整方法公式、监督目标、代码和作者消融未取得。其任务是multi-instance partial-label learning，仍属于弱监督bag学习，不是无监督GCL。

### 7.3 E2-MIL（Medical Image Analysis 2024）补充线索

正式摘要/Highlights称其使用attention distillation与structure-aware attention refinement产生patch伪标签，再以uncertainty-aware instance classifier估计实例预测不确定性，并过滤带噪伪标签。它提供“实例可靠性用于筛选训练监督”的另一种作用位置；但任务是WSI监督分类，本轮未取得完整全文/代码，不升级为完整主文档。

## 8. 两轮研究后的独立判断

1. GCL中的SPGCL、HEATS、GPS、ASFS主要提供pair级正关系质量或整体正样本组织；它们不能直接证明一个节点作为某个群体成员的贡献有多可靠。
2. Bayes-MIL和UAMIPL提供更直接的实例级贡献不确定性：attention表示贡献/重要性，uncertainty表示模型对该贡献的信任程度。它们都依赖bag级弱监督或partial-label任务，不能直接满足本项目无标签预训练要求。
3. 因此“成员可靠性”至少需要明确两个层次：成员对当前群体/anchor的贡献大小，以及对该贡献估计的可信程度。节点全局置信度、模糊成员归属、节点相似度和pair困难度都不能自动代替这两者。
4. 当前已核的GCL文献中，仍未找到完整满足静态同配属性图、无真实标签/类别数、保留真实节点负、冻结线性评价，同时显式估计群体成员贡献可靠性的完整方法。此结论仅限当前已核资产，不宣布研究空白或否定其他实现可能。

## 9. E14-M8阶段状态与下一步

E14-M8两轮研究已形成有用的证据边界，**方向覆盖仍然部分完成**：
- 正样本pair质量：已有SPGCL、HEATS、GPS、ASFS等直接或摘要级先例；
- 群体成员贡献可靠性：Bayes-MIL/UAMIPL提供跨领域实例级不确定性机制，但监督任务不同；图GCL中尚未找到满足项目全部约束的完整方法；
- 成员归属、结构代表性、pair hardness、负不确定性与成员可靠性已明确区分。

下一项E14-M9：继续研究“多个真实成员怎样共同形成群体表示/判别任务”，比较逐成员独立比较、加权聚合、集合函数、可靠性校准和成员间关系建模。优先从静态普通图节点级GCL与已研究的NCLA/N2N/STAR/FOSSIL/DCMSL等完整资产出发，必要时调用Bayes-MIL/UAMIPL的跨领域思想；不把注意力权重直接称为可靠性，也不预设要增加一个attention模块。本轮无训练、无方法选题、无正式方向综合。
