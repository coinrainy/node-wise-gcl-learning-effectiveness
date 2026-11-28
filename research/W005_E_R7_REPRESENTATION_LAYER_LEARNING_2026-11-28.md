# W005-E R7 — 不同编码层与实际表示学习职责
2026-11-28，W005路线A。根据R6后STATE和R4后用户反馈，继续成熟方法研究、暂不正式综合。恢复main AGENTS/SHARED_METHOD_DEVELOPMENT、W005路线/资产规范、E STATE、B/E/F最新目录；恢复历史[机制索引](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/LEARNING_MECHANISM_INDEX.md)、[A路线综合](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/PHASE3_A_SYNTHESIS_2026-11-26.md)、[属性结构协同](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/PHASE2_ATTRIBUTE_STRUCTURE_COLLABORATION_2026-11-25.md)和[关系组织比较](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/PHASE2_RELATION_ORGANIZATION_COMPARISON_2026-11-25.md)。LCN与Str-GCL为本轮核心，ASP-adaptive作为直接机制对照；三篇均有历史积累，本轮贡献是落实可复用主文档、定向证据补核与学习组织比较，不声称三个全新发现。MUL已由F R7建档，按规范直接复用。未训练、未定题。

> **当前GCL术语说明（2026-11-29）：** 本报告保留当轮研究记录。涉及节点级跨视图同一实例匹配时，当前统一称“节点实例对比”；“其他真实节点负样本”不表示已知语义异类。多视图、多尺度、多粒度和层次化按具体对象与结构分别理解，统一规则见[GCL术语与研究内容全面复审](W005_E_GCL_TERMINOLOGY_AND_CONTENT_AUDIT_2026-11-29.md)。

## 1. 已核资产
- [LCN](w005_methods/LCN.md)（[固定ca839e5](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/ca839e5316bdb4a116d798528a704f2e90dedcfd/research/w005_methods/LCN.md)）：[正式HTML](https://doi.org/10.1016/j.neucom.2026.132736)§3 Eq1–5,11–12、§4.3/4.5、Tables5/6/8；[代码5639096](https://github.com/XiangluZhu/LCN/tree/56390966b668ec4b46e6301435e56b0852133598)普通及Wide训练、损失、配置与冻结线性评价。历史已核普通主路径；本轮明确Wide单向条件错误、实际残差及两类负对照。未审归纳实现/重跑。
- [Str-GCL](w005_methods/Str_GCL.md)（[固定81dc461](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/81dc46163bd1932b29afa9d54ae7de10bc1ae1af/research/w005_methods/Str_GCL.md)）：[WWW2025原文](https://arxiv.org/pdf/2507.07141)§4 Eq3–11/Fig3/Table2–3、截图3/4/6；[代码ff89406](https://github.com/yqhuang722/Str-GCL/tree/ff89406d9e87ff4f405fdaaa19439cfaa2d75141)规则、两分支、共享投影、训练、评价与Cora实际脚本。复用历史权重相消认识，补核实际规则统计边界、无逐节点对应的行重排性质、同一encoder下游重复。
- [ASP-adaptive](w005_methods/ASP_adaptive.md)（[固定078a278](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/078a278d799d164c21665580aa739a3fa239ee05/research/w005_methods/ASP_adaptive.md)）：[正式题录/摘要](https://pubmed.ncbi.nlm.nih.gov/40117148/)与历史全文机制/实验，复核[代码a6db067](https://github.com/JialuChenChina/ASP-adaptive/tree/a6db067fb972e5ea4b75c2ce241105db1a68e1e4)实际两任务、参数、读出和评价缺口。本轮未重获2025全文/完整消融，不补猜数值。ASP 2023作为历史前序对照，尚非本轮新增独立主文档。
- 复用F分支最新[MUL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MUL.md)（blob 53e9594）、[ASPECT](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/ASPECT.md)（a396b7c）、[MHGCL-HA](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MHGCL_HA.md)（0cbdf7a）、[FB-GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/FB_GCL.md)（c374515）、[H/Z项目资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/HZ_project_asset.md)（ec31b69）。沿用各自主文档证据状态，不重复建档。

## 2. 真正不同的学习组织
| 方法 | 表示形成和任务作用 | 主表示实际接受的梯度 | 最终读出 |
|---|---|---|---|
| LCN | 单图GCN不同计算层；X-H1及H1-HL真实身份NCE | 浅层既是直接学习对象又在深层计算链上；两端可微 | 原图最深层HL |
| Str-GCL | GNN双视图实例任务；规则MLP自身真实节点对比；分支整体匹配 | 主节点NCE及共享投影的匹配目标；非逐节点教师 | 原图GNN，舍弃辅助表示 |
| ASP-adaptive | 属性/结构模块内分别先组合再比较，两模块独立任务 | 各模块内部梯度，最终相加没有额外融合目标 | h0+h1+z1 |
| MHGCL-HA（F） | 多hop分块；默认2V首/末头身份对比 | 各头/共享输入的实际配对任务，非独立语义约束 | 头拼接，非默认8个实际头 |
| MUL（F） | 动态属性关系与原图、图内和图间任务 | 两图编码器通过跨图及各自任务更新 | 原文均值/拼接描述，具体式和冻结未核 |
| FB-GCL（F） | 独立两图编码、注意力融合、各分支关系及最终融合任务 | 各分支自身及融合目标 | 训练过的融合表示（非传统身份负，邻近） |
| ASPECT（F预印本） | 两频率通道、节点门控融合，通道对比代价为detached门控依据 | 融合NCE，policy对gate及可能的输入路径梯度 | 原图融合，源码待核 |
与R5的原图/局部子图多对象、R6的不同池化结构范围不同，本轮关注同一节点计算层、独立辅助任务、实际融合与读出；不把多层传播和多层表示职责混同。

例如A的浅层有较多自身属性，深层包含较广结构关系。LCN令A的两层表示在真实节点竞争下相互识别；不要求最终拼接H1。Str-GCL另学辅助向量，保持主任务且通过匹配改变主编码器；它不要求A与自己辅助向量一一对应。ASP模块内的两个比较对象已经含有部分共同来源，最后读出来自两种任务的结果。FB-GCL则直接训练实际最终融合。ASPECT的通道代价作为融合依据而非两路独立直接loss。以上是机制例示，不是类别信息或作者实测分工；任务是否真的保留分类特征仍未知。

## 3. 本轮增量和实际证据
### LCN
普通代码两项任务及真实层内/跨层负池清晰，H1与HL均回传；残差在每次append之后加给后续层，最后输出不显式再加H1。新增Wide路径：`if dataset == 'PubMed' or 'DBLP':` 恒真，全部三项用half_CL_loss（仅h2 anchor方向），两端仍可微。原文双向与公开Wide实际区别，不认为所有论文表格必然运行此脚本。作者Table5对比1–6到5–6的最终层准确率84.2/81.5/80.3/76.4/75.7（Cora）；各层读出不是随深度单调改善。Table6完整在3/4图同时优于两种删减负池，PubMed仅cross 85.5 > full85.2。Table8 6层GRACE/加残差/LCN Cora80.3/83.8/84.2、CiteSeer67.2/70.1/72.5、PubMed81.8/86.1/85.2、DBLP82.6/84.1/84.4。合理网络组织本身重要，作者匹配残差后仍有3/4图收益，非普遍增益。公开10%标签LR在训练子集CV、重复3次下游划分、固定SSL轮数，无见test选择encoder。原文10 trials不等于当前实现3划分。原图无图增强但仍dropout。
### Str-GCL
规则初始化可学习alpha/beta、MLP sigmoid标量在归一余弦自身loss中相消（旧已核，非本轮首创），通过共享投影的匹配影响主分支。实际规则MLP接收增强原属性，而非论文PCA输入；LGTC固定8维PCA、均值包含自身并剔除零相似邻居，与论文细节不同。新增分析：分支整体均值与协方差在成员行重排时不变，因此匹配并不提供逐成员对应的识别信号；不能从作者提升直接推断具体节点规则已精确传递。不以统计推导为主，关注辅助任务真正如何进入主学习。Table2 Cora/CiteSeer/Photo/Computers：两项均去83.96/71.97/91.92/88.19，仅规则83.73/72.19/93.16/89.23，仅匹配84.76/73.07/93.49/89.88，完整84.89/73.58/93.90/90.19。作者配方支持匹配及辅助学习组织；Cora仅规则不优于两项均去；未核同架构无规则辅助的匹配控制，不把全部收益归因结构规则。Cora实际loss权1/100/1，hidden1024，README明确附录超参排版错误；最终只读原图主GNN，非加大最终向量。固定预训练后10%训练LR、train CV，十次下游划分而非十次独立encoder；完整超参开发流程未核。
### ASP-adaptive及跨分支资产
2025论文从2023跨模块一致性转向聚合后模块内比较；代码w无sigmoid，传播尺度权sigmoid未归一。loss形参与调用错序导致l1实际加权属性，两项tau1，semi_loss分母含两侧内部负和一个跨侧项，非标准双向式；最终h0+h1+z1直接相加、无跨模块对齐。历史发现与本轮代码一致。若两模块内部目标在各自正交变换下保持不变，最后相加一般受相对坐标影响；只说明任务与读出必须共同考虑，非实测失败。公开eval非法语法且embed前未eval，不能原样复现。F的MUL/ASPECT/MHGCL-HA/FB-GCL及H/Z是实质相关比较，不重新读取全部原文；特别是ASPECT通道成本不等于直接优化通道、MHGCL-HA默认2V及固定拼接、MUL原文图内和读出疑点保留。

## 4. 局部研究认识与历史联系
1. **训练阶段的辅助表示和最终表示组成可以分别研究。** LCN中间层与Str-GCL辅助分支有实际训练职责，后者最终不增加表示维度。历史W004自身辅助逐对84.9136接近成员逐对85.0000且CiteSeer未超GRACE，故不能认为任何辅助分支或成员关系天然有效。
2. **不同任务怎样影响共享编码链、以及共同表示是否承受不同粒度任务。** LCN同链层间直接目标与历史H/Z直接H+Z间接任务有真实联系但不是等价，后者在特定配方Cora匹配10seed关系正目标+0.4746pp，不能把这一正面证据外推为任意层间目标收益。与R1/R3社区目标在H/投影的位置、R2/FOSSIL实际融合直接训练可交叉。已有真实负保留及无标签要求不变。
3. **多来源学习不等于所有表示必须直接一致。** ASP先聚合、Str-GCL非逐节点匹配、FB-GCL融合直接训练、MUL同时图内/图间、ASPECT根据成本形成融合，均为不同完整方法。不要以更复杂融合权、更大读出、更多头或更深传播为默认创新；后续可比较真实共同/个体职责及成员组的多对象关系。不预设重统计、传播或增强为主。作者表之间协议不可排名，未新增项目实验。

## 5. 定向扩展线索（本轮不是精读完成）
- [CGKS, KDD 2023](https://doi.org/10.1145/3580305.3599286)：Str-GCL原文相关工作引用；[作者机构题录摘要](https://research-information.bris.ac.uk/en/publications/contrastive-cross-scale-graph-knowledge-synergy/)确认图金字塔、跨尺度两两对比；R6的层次结构组织遗漏此直接近邻。全文、实际对比单位、真实节点负、读出与任务适配待核，不能据摘要写成普通节点级GCL。
- [MLGCL, Neurocomputing 2024](https://doi.org/10.1016/j.neucom.2023.127101)：历史C1-164，重新检索摘要，space view及多层学习，全文仍缺；未升级证据。
- [G-MLP, IEEE Access 2024](https://doi.org/10.1109/ACCESS.2024.3432583)：拓扑与属性拼接输入MLP、节点对比目标；摘要级新线索，监督/真实负/冻结待核，不默认改变编码器/传播。
- [GCL-LRR/LR-Attention, UAI 2026](https://proceedings.mlr.press/v337/wang26h.html)：正式摘要确认原型对比、低秩及线性转导评价，噪声图任务；实际类别数/标签/真实节点负待核，不作为新合规方法，不重启几何/重理论主线。
- [MLVCGCL, Information Sciences](https://doi.org/10.1016/j.ins.2026.124242)：已检索到2027-02-15卷期预排、当前可见出版社预览（2026-11-28）；明确图级任务、多层视图与聚类引导的跨层组织，仅邻近思想，不算2026正式节点级研究或已精读。
- 继续保留历史CDLG（arXiv:2306.11344）、MGRD、ASP2023及E1 N2N/TKDE多尺度注入、E2 QARe/集合关系、E5 TriCL/H²CL等未覆盖入口。F新增资产直接调用。本轮定向检索的新线索不计为主文档，避免把主要工作变成重复历史代码核查。

## 6. 质量及下一项
R7基本完成指定关联研究，新增3份独立主文档，共18份；LCN/Str-GCL主要为已有研究重用和关键补核，ASP为历史机制加当前固定代码，2025全文/消融未在本轮重获。新知识增量主要是Wide实际条件、规则/匹配真实作用及读出组织比较，非新增三篇全新发现。重要后续覆盖仍缺成员及高阶群体的实质比较、普通图多对象学习、CGKS及其他近邻、N2N期刊版本；不按篇数/轮次自动启动正式综合。所有代码静态核查，无新训练、选题或整体路线变更。
**R8：高阶成员关系与跨粒度交互（E5及E2的横向拓宽）**。恢复TriCL和H²CL历史原文/代码记录，沿其明确方法联系研究实际节点、群体、成员三类目标，核成员是否真实负、群体与节点的梯度及最终读出；主动寻找2023–2026普通同配属性图中相关的成员与群体共同学习，按真实证据选一组（可用TriCL/H²CL作为邻近参照，也可优先更直接普通图方法）。超图/异构/图级工作只取可发展学习组织，不称直接适配，不以传播或增强为主，不据名称推断可移植。保留CGKS作为层次结构直接待补入口，以及N2N负样本版、QARe/集合关系、TKDE多尺度注入及不同表示学习。按用户要求继续关联研究；正式综合由用户共同判断。仅写E分支，待总协调共享。
