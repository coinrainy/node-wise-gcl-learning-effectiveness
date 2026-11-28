# W005-E R8 — 高阶成员关系与跨粒度交互
2026-11-28。W005路线A，遵循R4后用户反馈继续关联研究，暂不正式E方向内综合。恢复main共同指导/共享研究基础、W005路线和方法资产规范、本分支STATE、B/E/F最新目录及[历史H²CL/TriCL对照](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/PHASE3_A_H2CL_MECHANISM_REVIEW_2026-11-26.md)。按R7记录选择有实际继承关系的TriCL与H²CL，并补普通属性图PASCAL作为不同学习方式对照。PASCAL虽2022较早，但正式全文明确保留GRACE真实节点对比，高阶结构组织有具体证据；不是已证TriCL方法谱系前身。不是把普通图重构为超图的提案。无新训练或选题授权。

> **当前GCL术语说明（2026-11-29）：** 本报告保留当轮研究记录。涉及节点级跨视图同一实例匹配时，当前统一称“节点实例对比”；“其他真实节点负样本”不表示已知语义异类。多视图、多尺度、多粒度和层次化按具体对象与结构分别理解，统一规则见[GCL术语与研究内容全面复审](W005_E_GCL_TERMINOLOGY_AND_CONTENT_AUDIT_2026-11-29.md)。

## 1. 本轮研究资产与实际证据
- [TriCL](w005_methods/TriCL.md)（[固定9e972d7](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/9e972d7347db6bf94fc26c6a852fdf1c53c289db/research/w005_methods/TriCL.md)）：[AAAI2023正式全文](https://ojs.aaai.org/index.php/AAAI/article/download/26019/25791) §3–4、Eq1–7、Fig1、Table2/3；截图索引2/3/6成功、5受阻（Table2正文可读）。固定[22ecbc2代码](https://github.com/wooner49/TriCL/tree/22ecbc2d9df59fd39cbc09d0f6dfa7d7f134a4c5) train/models/layers/evaluation/config主路径；复用历史核查，补作者各任务消融、成员负置换的条件性分析。
- [H²CL](w005_methods/H2CL.md)（[固定1e4cc9b](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/1e4cc9b84ef04bef70dda15203a06ca17717cdb5/research/w005_methods/H2CL.md)）：[PMLR2026](https://proceedings.mlr.press/v306/yao26e.html)正式摘要；原文PDF raw仍返回unsupported content-type，OpenReview浏览器验证，不能核原文表格/理论/消融。复用历史完整代码，重新核[809bc0b](https://github.com/sxu-yaokx/HHCL/tree/809bc0b7019a9c1f23ebba60a8fa8c3c14e336f5)关键训练及增强/编码机制。两仓库models.py从def f到末尾去首尾空白后5075字符完全相同，实际投影和三类loss继承，不把H²CL说成改了对比目标。
- [PASCAL](w005_methods/PASCAL.md)（[固定ca018c5](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/ca018c523b93af31317a1097bbbf222ce8b4dd29/research/w005_methods/PASCAL.md)）：本轮新核[Mathematics2022正式HTML](https://www.mdpi.com/2227-7390/10/17/3047) §4.1–4.5 Eq1–10、Alg1–4、Tables4–6及评价协议。未找到可确认作者代码，不能假定精确执行、严格冻结及选参。用户不以传播/增强为主，保留实际高阶成员组织，不默认重做其编码器。
三份新主文档，其中TriCL/H²CL主要利用历史并定向补核，PASCAL为本轮独立原文研究。无实际运行/新增实验。

## 2. 成员关系在完整学习中的三种作用
| 方法 | 群体如何形成 | 实际比较任务 | 最终读出 |
|---|---|---|---|
| TriCL | 原生可重叠超边（输入已有），双视图mask成员 | 节点-节点、群体-群体、节点-群体成员，三类目标共享encoder、分别投影 | 原始超图未投影节点P |
| H²CL | 原生超边，原属性决定选择性mask；在线当前隐藏表示决定具体关联贡献 | 保留TriCL全部目标，改变群体/节点表示形成，成员原正例未改 | 原始超图节点P |
| PASCAL | 普通图预统计每中心所属不同类型motif并汇集，固定计数 | 成员与类型聚合参与节点编码，只有真实节点实例对比 | 最终原图编码H，作者线性评价，实际实现待核 |
TriCL与gCooL直接关联（原文§2明确比较）：互斥社区原型匹配与原生重叠成员目标不等价。DCMSL社区均值对比保留个体任务但没有独立成员任务；FOSSIL比较整个保留成员关系的集合，STAR用同源不同成员集合并实际学习集合读出（F已有资产，少样本评价边界），均不同于把成员关系作为单独类型的比较对象。PASCAL真正与普通图适配在主目标，但其结构模式不是独立训练对象。不能因同称group或higher-order就直接认为机制相同。

例如A属于两个群体G1/G2，B仅属G1：TriCL既区分A/B，又匹配G1的两观察，另分别学习A与G1/G2、B与G1的成员关系；H²CL允许A对G1/G2的贡献不同而保持这三类任务。PASCAL在普通图将包含A的多个结构实例按类型聚合，再用节点实例对比任务共同训练。共同学习不等于简单拉近所有成员，也不要求群体等于真实类别。

## 3. 原文与实际代码关键认识
### TriCL
原文Eq4/5分别同身份跨视图全量真实节点/群体NCE，Eq6原始H的成员正，论文定义非成员负并随机取一个；Eq7加权。代码singleton groups只用于编码，原node_mask未入node loss，group loss仅双视图共同存活群体，member positive原H按目标侧存活群体筛选（非只保留增强后真实成员关系）。公开成员负是分别全局randperm节点/群体，可能取到真实成员或自身。**静态关系分析**：对节点i、目标侧可用群体集E'，群体随机负仍是成员的边际概率为i所属存活群体数/|E'|；固定群体e的节点随机负仍属该群体的边际概率为|e|/N。重叠及成员数使关系负的语义与普通节点身份负不同；置换各关系的随机事件不独立。不是实测问题或直接新候选，不能推出应统一删除这些真实节点。
Table2 Cora-C/CiteSeer/DBLP：仅节点80.23/70.28/90.88，节点+群体81.45/71.38/90.94，完整81.57/72.02/91.12；仅成员76.76/63.98/63.95；全三项7图中6图最佳（NTU2012 75.23<节点+群体75.25）。说明任务联合在作者配方中有正面证据、仅成员常较弱，但相较两项的增量不总大，不宣布任意成员目标都有效。Table3随机k=2平均性能下降0.65%（作者相对下降统计），不否定普通图困难负研究。默认5个encoder种子/20划分/固定SSL，原图节点表示detach及线性分类器；无见默认test选择，外部选参未核。数据为共引/共著等原生超图，普通图基线clique expansion，不能横向与普通Cora实验排名。
### H²CL
保持投影、三任务、负置换。固定原X/H成员余弦决定HAVG随机累计删除，p为目标数量比例并非逐关联概率，可能过删/在删除目标不可达时循环不终止（静态边界）；HAHE先均值群体e0算当前隐藏成员相似，再两方向分别按接收对象softmax、按a重聚合、按b回节点；b来自e0，beta=1，路径无detach，singleton参与传播。该改动改变成员信息贡献，未直接改变成员正负关系，原始被mask关系仍可能为正。已有精确实现事实可复用，但作者全文和消融仍缺，不填第三方数值、不将原摘要鲁棒/理论宣称当已核因果。旧import/路径及flag限制保留。该机制主要是增强/传播方向的邻近研究，不据此恢复D001或引导后续仅重加权。
### PASCAL
普通图每中心预统计motif，类型内单实例sum、同类实例mean、类型间mean/attention，再以原图邻接传播(concat)或替代邻接(replace)。实际Eq6计数P_tij/Q_ti，mean版可化为固定成员出现频次的加权线性聚合，并不显式保留所有motif内部关系或独立群体比较对象；零计数处理、预枚举复杂度待代码。Eq7所谓concat实际上先聚合再邻接传播，非特征拼接；Alg4名replace但写A S W与Eq8有差异。Eq9/10保留同身份跨视图正及两侧真实异节点负，无额外群体目标。作者Table4平均GRACE/concat/replace：ACMv9 69.17/75.03/52.94、DBLPv7 67.90/72.22/57.05、Citationv1 73.18/78.36/85.07、Computers 72.35/80.92/85.07、Photo82.21/88.71/89.75；正文称replace较弱不能外推所有图，Computers/Photo另有MVGRL更高。Table5不加degree权重，保留普通边在四图优于去边；结构聚合及增强改变同时存在，未控制相同结构感受范围/计算，不能单独归因高阶成员。作者10/90划分和20次平均，冻结/选参实现未得。

## 4. 局部研究认识及历史联系（非整体综合）
- 区别“群体作为表示来源”“群体作为独立比较对象”“具体成员关系作为独立比较对象”，不同目标通过实际encoder如何相互作用决定研究价值。三者可独立或协同，不默认要全部合并。TriCL成员任务作者正面联合证据和H²CL保留完整任务的实际发展关系是可继承的思路。
- 节点在多个群体中的实际角色可以不同；一项成员关系在群体形成、身份区别和成员学习中的用途不必一致。DPCAC多分区共现调节点负、MCGRL跨拓扑匹配群体、STAR不同成员同源集合等成熟机制各有不同。不能把超图专属incidence直接当普通图节点的真关系。
- main共同基础中W001局部竞争反例、W004成员辅助逐对85.0000 vs自身属性84.9136及CiteSeer未超GRACE、匹配10seed H关系目标Cora+0.4746pp，仍是后续判断边界。本轮未复查原始实验，没有新增结果。成员共同任务需真正提供作用于最终表示的学习组织，不能单靠增加群体、辅助分支或改聚合论证贡献。保留真实节点实例负、未知真类数、冻结线性及严格测试隔离。

## 5. 新增或复核线索（非完整精读）
| 论文 | 当前证据及研究用途 |
|---|---|
| [GCHL: Graph contrastive high-order structure representation learning](https://doi.org/10.1016/j.neucom.2025.132566), Neurocomputing 2026 | 正式摘要/题录，高阶结构编码及最终组合；完整任务、真实负、冻结待核，非默认RRWP/传播研究。 |
| [DualCL: Dual contrastive learning for hypergraphs](https://doi.org/10.1007/s44443-026-01156-w), 2026 | 正式公开正文预览确认原/对偶超图节点与群体身份互换的跨域匹配、两类任务和关联重建；邻近思想，重建边界，不当直接合规框架。未精读。 |
| [HyperDepth](https://proceedings.mlr.press/v306/zhao26x.html), ICML2026 | 正式摘要，层次语义与uniformity矛盾的作者主张；超图、谱/几何取向，不默认重新开启已结束几何方向；实际目标待核。 |
| [HyperCFN](https://doi.org/10.1038/s41598-026-51027-7), Sci Rep2026 | 正文Eq23明确真标签分类CE+重建+TriCL式三任务；并非本项目无监督预训练，不纳入直接论文资产；是具体边界而非因题名排除。 |
| [HAGCL](https://doi.org/10.1016/j.patcog.2026.113328), Pattern Recognition 2026 | 正式摘要：多关系与频率自适应、同/异配图；以增强/关系频率为主要机制之一，具体是否使用标签/真实负及读出待核，不与H²CL混同。 |
| [CGKS](https://www.kdd.org/kdd2023/research-track-papers/index.html), KDD2023 | R7已有线索复核正式会议题录；不同尺度对比，全文任务边界待核。 |
还保留历史N2N负样本版、QARe、TKDE多尺度注入、CDLG、ASP2023、结构熵编码树等；InfoMotif为半监督节点分类带motif正则，MCGC为聚类、其他超图/异构/推荐任务不自动当直接证据。未给题录批量建空文档，未穷尽文献。

## 6. 质量与下一项
R8达到跨粒度对象的关联机制比较、3份重要主文档和新线索扩展的局部目标。前两篇主要重用及补核，新增PASCAL普通图方法研究，但PASCAL不是直接成员对比，H²CL全文/数值消融与PASCAL代码缺失。普通图显式多成员/多对象学习仍有重要覆盖缺口，不称充分覆盖E2/E5，不按21份主文档、8轮直接综合。**下一项R9：回到普通属性图的节点—邻域与集合关系学习。** 恢复N2N CVPR2022与TPAMI期刊版的实际历史记录、区分负样本版及NF-N2N；优先定向补核N2N期刊负样本框架、QARe/其他真实关联的多对象比较方法（先核题名/任务，不据简称推断），必要时转证据充分的CGKS或TKDE多尺度注入等。优先可保留真实节点实例负的普通图工作，不继续自动扩充超图编码/增强。研究完整流程、不同实际比较对象及梯度/读出、作者实验/边界，与F的STAR/RELGCL和E2 FOSSIL等关联。按证据选择少量方法并同步主文档，继续拓展未覆盖近邻，不默认研究正样本或更复杂传播。保持E1–E5开放，正式综合由用户判断。仅更新E分支，待总协调吸收，无训练/选题。
