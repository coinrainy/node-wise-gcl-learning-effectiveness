# W005-E R6 — 多尺度结构、层次化选择及实际节点学习职责
2026-11-28，W005路线A。遵循R4后用户反馈，不启动正式E方向综合；按R5后STATE开展层次结构研究。恢复main AGENTS、RESEARCH_TOPIC、SHARED_METHOD_DEVELOPMENT、W005整体路线、E STATE及B/E/F最新资产目录和历史机制索引。R6选择HPoolGCL、其真实相关前序HCL、以及保持节点实例任务的MTGCL；论文选择依据实际学习组织而非均为近年或名字包含hierarchy。结构熵编码树节点GCL（C1-129）正式预览仍受限，保留为待核线索，没有编造损失。F已有MHGCL-HA、ASPECT资产，不重复建档。无训练或选题授权。

> **当前GCL术语说明（2026-11-29）：** 本报告保留当轮研究记录。涉及节点级跨视图同一实例匹配时，当前统一称“节点实例对比”；“其他真实节点负样本”不表示已知语义异类。多视图、多尺度、多粒度和层次化按具体对象与结构分别理解，统一规则见[GCL术语与研究内容全面复审](W005_E_GCL_TERMINOLOGY_AND_CONTENT_AUDIT_2026-11-29.md)。

## 1. 本轮实核证据
- [HPoolGCL主文档](w005_methods/HPoolGCL.md)（[固定15c341a](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/15c341a443886c9a8d60d1eec87c4451ba7ad8df/research/w005_methods/HPoolGCL.md)）：[2026正式HTML全文](https://doi.org/10.1049/cit2.70096) §3.3–3.5 Eq1–8、Fig2说明、Tables3/4/8、§4.7作者消融描述；[固定作者代码ab39573](https://github.com/Heycen/HPoolGCL/tree/ab3957358d359a686abb73c0aaf3ca69a42b3821)训练/损失/读出。公开自定义池化文件缺失、入口名不一致，静态核查不等于完整运行；未取得图4各条柱精确数值。
- [HCL主文档](w005_methods/HCL.md)（[固定b2f83fc](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/b2f83fc2f12f013a657f99e6ea14d498c8f71a3e/research/w005_methods/HCL.md)）：[ISWC2022正式稿](https://iswc2022.semanticweb.org/wp-content/uploads/2022/11/978-3-031-19433-7_7.pdf) §3 Eq1–5、§4 Tables2/5/6、截图索引3/4/6/7/8/9/11/12。HPoolGCL作者明确比较HCL，二者有实际机制联系，不称代码直接继承。未找到可确认官方实现，原文未充分澄清具体跨层参数共享/评分梯度/最终读出细节。
- [MTGCL主文档](w005_methods/MTGCL.md)（[固定e63dbef](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/e63dbef52483e28e75b92fa2ae0f56ce7fb1b46f/research/w005_methods/MTGCL.md)）：[2026正式HTML全文](https://link.springer.com/article/10.1007/s40747-025-02219-7) Eq1–20、实验设置/消融/数据可用性；恢复[历史机制索引](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/LEARNING_MECHANISM_INDEX.md)并补充明确实际任务组织、公式歧义及评价。未找到可确认官方代码；核心原文有传统真实跨视图负，但精确树边及冻结读出仍待核。
没有运行作者模型或新增实验；论文/公开实现/作者实验/独立分析分别记录。新增主文档3份（含历史MTGCL补核），不是全部新发现论文。

## 2. 实质关联研究：结构层次怎样进入学习
| 方法 | 层次对象如何构造 | 实际学习任务 | 最终读出/适配 |
|---|---|---|---|
| HCL | 在线拓扑增强注意力L2Pool逐层保留真实节点，正图和属性打乱图各尺度 | 同尺度节点—图摘要BCE，非共享权通道融合，各层加权联合 | 原图/扩散输入编码+线性；腐化负非真实节点实例负 |
| HPoolGCL | 共享GCN，SAGPool逐层选择原节点，按原特征与诱导边重编码 | 原图同身份无负匹配；每粗层保留节点匹配上一步原图自身，累计舍弃节点为负；HiCR相邻层约束 | 原图投影前H；粗层真实负不等于完整传统实例负，公开评分梯度与test选择问题 |
| MTGCL | 固定多根BFS树边并集形成结构视图，不删原始节点 | 原跨视图实例NCE+逐结构边邻接节点对比（非邻接真实节点负），共享投影及GCN | 作者线性分类，实际编码视图/投影前后待核；全局真实节点负保留 |
三者不是一种“多层群体学习”。HCL层次本身作为独立学习场景，Eq5每尺度内部判别；HPoolGCL明确跨层个体身份，层次选择决定节点角色；MTGCL通过树关系改变另一套真实节点学习目标，未显式形成群体摘要或学习层间群体对应。与R5 SUBG-CON/LS-GCL局部中心与摘要、MCGRL不同分区群体对应、R2 FOSSIL多个成员整体匹配、R4 IGCL-CS分区均值训练区别。层次化节点选择、聚类粗化、跨结构观察、表示深度不同是四种不同机制，不能把都叫multi-scale就视作同类先例。

## 3. 重要机制与作者证据
### HPoolGCL
论文Eq3等价log(N)−mean cos/tau，N非真实负候选；粗层Eq4真实负仅累计删除的节点，不含其他保留节点。上一迭代同encoder目标stop-gradient，非EMA。当前公开coarsen重新从原X按两级perm选取，不使用pool输出x_p1/x_p2；fitness作为loss参数传入但实际未用，只有整数perm/edge_index选择路径，因而在可见通常离散路径没有评分值/参数的直接可微loss梯度（缺models/layers_pyg.py，不能完成实际运行/确认特殊内部机制）；共享encoder改变下一轮选择不等于评分模块被loss训练。HiCR代码对H做中心化、归一化，lambda作用项与原文字面式不同；loss仍影响encoder。每epoch末eval不恢复train；test按20划分平均test最大选best_epoch，非20个encoder种子，不合规。原文Table8 CS/Computers/Photo/WikiCS random 93.23/88.74/92.55/78.67；TopKPool 93.37/89.77/93.17/79.81；+HiCR 93.53/89.92/93.35/79.84；完整SAGPool93.61/90.23/93.52/80.74。作者配置中随机选择也是有实绩的简单比较，不能认定复杂学习式打分才是收益来源；论文Fig4声称各删减下降，未读图精确数值，公开代码边界不倒推作者全部实验错误。
### HCL
论文以属性打乱产生负图，不是多个真实节点互为候选。节点选择的拓扑注意力及双通道有实质研究价值，跨尺度联合损失不等于显式跨层匹配。作者Table5（扩散输入）两组件均去/仅多尺度/仅多通道/完整 Cora81.9/83.4/83.0/83.7、CiteSeer71.8/72.9/72.4/73.3；Table6从1到4层有正面证据，L2Pool优于gPool/SAGPool在作者协议下成立。不把效果直接外推到普通节点身份负框架或同容量控制；实际评分梯度与读出待核。
### MTGCL
全局Eq12–14保留原跨视图真实实例竞争；结构Eq15–16在树视图中每邻边独立一正多负，按p_i,p_j加权，两任务联合。Eq2 root→邻域边、BFS文字及局部1-hop正/≥2-hop负存在歧义；Eq13反向分母疑重复原方向；Eq5树邻接和Eq7/8 A的写法不完全一致；作者概率是预设而不是已实现动态自适应。Table4去树/完整 Cora83.3/85.3、CiteSeer72.1/76.4、PubMed86.7/86.4、DBLP84.2/85.1。作者结果支持某些图的树视图完整组织，PubMed不支持普遍提升，未独立隔离结构目标，不能说多跳关系作为负一定有效。作者声明验证调参、固定epoch、L2 LR，精确最终表示/评价实现未得。保留学习职责而非默认增强/传播创新。

## 4. 可发展的学习思想（局部比较，非新方法或E整体综合）
- 节点在层次任务中的角色可以不同。举例A/B/C在较细层参与学习，粗层只有A/B；HPoolGCL中C转为粗层负而A/B互不竞争。若保留真实实例学习，仍可研究层次任务与原实例任务怎样互补；“被删=冗余或真负”未证，历史W001局部负集中反例不支持盲目改变竞争。不能直接复制原方法删负。
- 学习层次/群体形成与目标之间真正反馈是值得区分的设计问题。HCL作者声称端到端，HPoolGCL可见实现打分路径存在直接梯度缺口；HomoGCL soft membership可微、FOSSIL门控单独优化、DPCAC早期群体损失退场提供不同成熟组织。研究应理解实际梯度与离散更新，不把修复代码、增加打分网络或动态聚类作为天然创新。
- 全局区别与另一种粒度的实际任务协同。MTGCL保留全局实例，局部关系另行学习；DCMSL则群体均值间区别，FOSSIL成员集合关系，HCL每层摘要任务。不同职责可发展多个真实入口，不将它们统一为多正或更多loss。历史H/Z匹配Cora关系目标+0.4746pp、W004成员与自身辅助近似和CiteSeer反例仍提醒同架构/同读出控制。本轮调用main共同基础，未复查原始实验或新增运行。

## 5. 扩展入口与证据状态
| 论文 | 本轮检索证据及用途 |
|---|---|
| [Structural entropy based graph contrastive learning for node classification](https://doi.org/10.1177/1088467X251395501) (2025 online / Intelligent Data Analysis 30(4) 2026) | 历史C1-129，正式摘要/题录：最小结构熵编码树、边重加权及graph-tree loss，全文受限。真正层次社区关系有价值，留待取得完整证据，不称已核具体节点负或读出。 |
| [CGCL: Graph contrastive learning via coarsening](https://doi.org/10.1016/j.knosys.2025.113398), KBS 2025 | 本轮公开检索确认题录/摘要，出版社全文403。粗图训练和原图节点表示的计算效率，和IGCL-CS、HPoolGCL相关但具体真实节点负及读出未核；不默认从传播/效率切入主研究。 |
| [SEGA, ICML 2023](https://proceedings.mlr.press/v202/wu23a.html) | 历史结构熵线索复核正式摘要，编码树作为anchor view，主任务图级分类，邻近思想，不能作为节点级直接证据。 |
| [HAUL, Neurocomputing 2026](https://doi.org/10.1016/j.neucom.2026.133691) | 历史线索摘要复核，图/社区/节点三层对齐+uniformity，明确negative-free；学习任务组织可参考，非合规框架。 |
| [HCCH, ESWA 2026](https://doi.org/10.1016/j.eswa.2025.130173)、[ASHGCL, Information Fusion 2025](https://doi.org/10.1016/j.inffus.2025.103220) | 出版摘要确认异构图多层元路径/类型或多尺度属性结构，任务专用；仅邻近研究线索。 |
| [LCN, Neurocomputing 2026](https://doi.org/10.1016/j.neucom.2026.132736) | 历史已核机制，正式摘要复核不同网络层作为观察；这是不同表示层而非图粗化。下一轮优先恢复原研究和代码，不重复全量读。 |
F R6已经建立ASPECT/MHGCL-HA主文档，后续复用；原有N2N期刊、TKDE多尺度、QARe及高阶成员关系入口继续保留。新题录不计作已核主文档。没有通过搜索确认所有论文均符合项目任务，也不声称穷尽该方向。

## 6. 研究质量与下一项
R6本轮目标基本完成：研究层次节点选择、每层独立任务和结构关系任务的真实联系，核实一个重要代码反馈边界；HCL及MTGCL缺作者代码，结构熵论文全文不可得，HPoolGCL公开仓库不完整、实际运行未核。三篇证据不同，均不能据此宣称新方法或分类收益。研究覆盖持续拓宽，当前15份本地主文档不代表完备，用户要求暂缓正式综合仍生效。下一轮避免继续在池化/树增强局部收敛。
**R7：不同编码层与实际表示学习职责。** 恢复历史LCN、ASP 2023/2025、MUL、Str-GCL及相关原报告/代码证据，复用F的FB-GCL、H/Z、ASPECT、MHGCL-HA。优先LCN及一项与其真实关联或形成鲜明对照的多层表示成熟方法（如ASP或Str-GCL，依据证据选择）；主动定向拓展2023–2026不同层表示和跨层学习的新相关工作。理解实际层次编码、谁参与哪些对比、真实节点负、共享梯度、最终读出及作者消融，区别层间一致性、独立/共享职责、实际融合；不自动以加分支、改变传播或重建为主。仅补关键缺口、已核证据直接引用，更新重要主文档和关联报告，保留E2多成员、E5高阶、N2N等入口。正式综合由用户判断，不定轮数/篇数或自动定题。仅写E分支，待总协调共享；未训练。
