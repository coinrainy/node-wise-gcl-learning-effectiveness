# W005-E R11 — 潜在语义因素与多表示分工

> **当前GCL术语说明（2026-11-29）：** 本报告保留当轮研究记录。涉及节点级跨视图同一实例匹配时，当前统一称“节点实例对比”；“其他真实节点负样本”不表示已知语义异类。多视图、多尺度、多粒度和层次化按具体对象与结构分别理解，统一规则见[GCL术语与研究内容全面复审](W005_E_GCL_TERMINOLOGY_AND_CONTENT_AUDIT_2026-11-29.md)。

2026-11-28。依据本分支STATE R11，恢复main共同指导/历史实验边界、W005路线及单篇资产规范、B/E/F最新目录、历史A路线机制索引和MGRD报告。用户要求继续扩大研究范围、暂不正式综合，无新训练/选题授权。

## 1. 实际研究对象与证据
本轮选CDLG（普通图通道负）、SMDGCL（近期普通图语义匹配解耦）和DGCL（图级实例条件因素学习邻近参照），不将三者视为同一方法谱系或全部合规节点级方法。
- [CDLG](w005_methods/CDLG.md)（[固定6feaffd](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/6feaffd93a541f0de7776ccff164443bd1cc0051/research/w005_methods/CDLG.md)）：IEEE CYBER2023正式题录、arXiv:2306.11344 v1关键截图及固定32b1c1f公开代码。历史已核，补主路径、作者表及CI损失实际展开；未单独取得出版社全文。 
- [SMDGCL](w005_methods/SMDGCL.md)（[固定48cf38f](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/48cf38f38e8891611145655dc706b6da21ce19bd/research/w005_methods/SMDGCL.md)）：[软件学报正式题录](https://rjxb.alljournals.cn/jos/article/abstract/7722)，2026-09-18在线；原文17页与关键截图、作者消融新核。未找到可确认作者源码；GCLPS参考文献错配、实际匹配与严格冻结协议待核。
- [DGCL图级](w005_methods/DGCL_graph.md)（[固定e0d7b7b](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/e0d7b7be8512f102664210a576cab3dbbec8bde1/research/w005_methods/DGCL_graph.md)）：NeurIPS2021正式全文关键机制/消融，未找到可确认代码；个别表格页截图受限、使用正文表值。图级邻近思想，非合规节点级证据。
- 复用F的[ASPECT](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/ASPECT.md)（blob a396b7c）、[COIN](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/COIN.md)（3b97b83）、[E²GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/E2GCL.md)（42f8521）及历史[MGRD报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/PHASE3_A_MGRD_MECHANISM_REVIEW_2026-11-26.md)（7d3ab9c）。ASPECT通道比较成本指导融合；COIN实际辅助分支/生成器梯度、真类数与test选择有缺口；E²GCL是代表真实节点参与学习而非语义子空间。MGRD原文再次访问受限，沿用摘要/审稿及作者回复的历史证据，不编造公式或另建重复主文档。无新项目结果。

## 2. 关联学习组织
| 方法 | 表示怎样形成 | 不同因素怎样参与学习 | 实际最终读出 |
|---|---|---|---|
| CDLG | 同原图各通道路由，逐关系softmax | 同身份同通道正，节点置换负，通道置换负 | 原图全部通道拼接 |
| SMDGCL | 两层解耦编码/各通道投影 | 各通道对同一套语义匹配关系分别比较，平均目标；无显式跨通道负 | 原图通道拼接，实际freeze/分类器待核 |
| DGCL图级 | 各图因素通道及可学习因素原型 | 因素先验p随实例变化，结合比较证据构成q，分配因素目标作用 | 图表示拼接/SVM，非节点任务 |
| ASPECT（F） | 两频率通道 | 通道成本构造停止梯度的融合指导，直接训练融合实例目标 | 门控融合节点表示 |
| MGRD（历史部分核） | 共享表示及残差互补表示 | 不同分支承担共享局部关系及稳定残差等任务，精确损失未得 | 共享/互补拼接 |

对节点i，具有两种不同关系来源的表示不等于已恢复真实语义因素。CDLG在同节点通道间引入区别要求；SMDGCL按通道分别学习，但实际共享正负关系；DGCL通过实例及任务证据调整因素参与，区别于要求各因素一律独立。ASPECT以通道任务作为融合依据，实际训练路径与DGCL不同。对完整GCL研究，需要分别看通道形成、比较关系、实际梯度和最终分类读出，而非把所有“解耦/多头/融合”视为同一机制。真实节点负样本及无真类数边界保持，不要求恢复已暂停的传播/几何或重理论方向。

## 3. 关键机制核查、作者证据及反例
### CDLG
共享DisenEncoder在每条边上按通道相似度softmax并迭代聚合。代码两视图只在训练前生成，路由后续累加前次c而非每次初始自身项。原文Eq5/6字面1−log D与标准BCE不同。实际cos_loss采用sigmoid(cos)，m次节点置换负、n次通道置换负（均可能碰撞），真实异节点保留但非全量池。CI代码每次覆盖通道项并混入最后一次节点负，最终仅(CI_last+NS_last)/n，不能称CI完全没有梯度或原论文完整CI已验证。默认K5、d32，真实类数只用于LogReg；按无标签训练loss选encoder，val选冻结线性头，10次头训练非独立encoder。作者预印本TableII Cora/CiteSeer/PubMed CDLG82.5/73.6/81.5，GRACE80.0/71.7/79.5，MVGRL82.9/72.6/79.4；未提供NS、CI各自的匹配消融。不能据结果证明通道排斥的独立贡献。

### SMDGCL
两种增强、两层解耦encoder、各通道投影，按多跳属性和局部拓扑语义匹配构造2N×2N关系矩阵。所有通道共用Pos/Neg矩阵，非逐因素样本匹配。对各正对分别计算正项/正项加负总质量，再平均有效对与通道；不是NCLA先聚合正质量，也没有未调整的额外原始身份任务。部分原负成为正，仍存在真实节点负但不原样保留全部传统实例负。K不是真实类别数，原文未见预训练标签输入。GCLPS出处[38]实际为DNGCL，另检索到题名匹配论文DOI 10.1016/j.asoc.2026.114773，全文受限，不能确认详细关系规则。原始h用于分类，冻结/选参及源码待核。
Table3相比GCLPS（作者协议）Cora84.2→84.6、CiteSeer73.9→74.2、PubMed81.0→81.0、Computers89.6→89.2、Photo93.1→93.2、CS92.8→93.2，增益并非普适，不能把相对GRACE的全部提升归于解耦。Table5去解耦/去匹配/完整 Cora81.8/81.2/84.6、CiteSeer71.4/71.9/74.2；无去两项匹配对照。Table6 CiteSeer去匹配到完整NMI30.07→36.28、PCA分量相关绝对值0.8471→0.8741，分类71.9→74.2。独立性代理更低并未带来更高分类。不存在“各通道必须尽量不相关”的作者证据。

### DGCL图级
GraphCL式增强与共享GIN，因素原型构成实例条件p，再结合各因素身份比较质量估计q，联合目标含加权因素对比及q/p约束；Eq5与Eq8分母不同，未核代码/真实梯度截断。学习权重进入训练目标，区别ASPECT门控最终融合。Table2均匀p/单因素/完整（%）MUTAG89.3/86.5/92.1、NCI1 78.5/77.7/81.9、COLLAB77.5/71.5/81.2；均匀先验不等于所有因素权重相等（q仍随比较证据变化）。图级SVM、其他真实图负，不能当节点级冻结分类结果。保留实例条件学习分工思路，不默认迁移ELBO或因素原型。

## 4. 局部研究认识（不是正式方向综合）
- 多个通道可以承担不同职责，不等于仅靠低相关、通道排斥、更多分支即可学出有用语义。原有关系池相同的多通道对比、真正不同关系学习及最终融合指导，应分开考察。
- SMDGCL的GCLPS对照提示关系质量与分工共同作用，通道增量有限/存在数据反例；CDLG缺关键匹配消融、实际CI未按设计；DGCL跨任务证据不能直接外推。后续若进入方案阶段，优先检验实际学习职责、最终表示和同容量/同任务对照，不把实现修复或代理指标作为新贡献。
- 与main共享历史W001 R21（H128成员关系提升、H256成员关系下降）、W004 V12（成员逐对85.0000与自身属性辅助84.9136接近，CiteSeer不升）、同配置10seed Cora关系组合正目标+0.4746pp等实证联系：某关系是否有助于分类取决于实际进入学习的位置、组织和配方。不推导出只能做正样本或整个潜在因素方向无效。无新实验。
- 本轮达到R11潜在因素入口的局部研究目的，但缺真正按因素组织不同节点群体关系、共享/互补表示的可靠普通节点级完整证据；MGRD全文缺口仍保留。11轮30份本地方法资产（含QARe跨域、DGCL图级邻近及超图/部分核查），不是30篇合规论文，也非自动进入正式综合。

## 5. 扩展相关入口与下一项 R12
定向核题录/摘要的新增或待核入口：
- CTAug (*Graph Contrastive Learning with Cohesive Subgraph Awareness*, The Web Conference2024)，[arXiv:2401.17580](https://arxiv.org/abs/2401.17580)、[作者代码入口](https://github.com/wuyucheng2002/CTAug)。作者公开目录有节点分类GRACE/GCA插件与图级版本，实际结构模式保留、编码器增强及负池需分路径核查；不以拓扑增强为默认创新。
- MHGCL (*Combining Motif and Homogeneity in graph contrastive learning*, World Wide Web journal 28(4):47,2025)，[DOI](https://doi.org/10.1007/s11280-025-01361-z)。题录及摘要指向motif与homophily、聚类任务；真类数、真实负与冻结节点任务需核，不直接当合规方法，不与F的MHGCL-HA或同名医学方法混淆。
- GCHL (*Graph contrastive high-order structure representation learning*, Neurocomputing2026)，[DOI](https://doi.org/10.1016/j.neucom.2025.132566)。正式预览确认高阶结构编码与最终节点表示拼接；具体结构对象、实际对比、读出及真类数待核，非已精读。其他保留CGKS、结构熵编码树、TKDE多尺度注入、ASP2023及旧E组入口。
- GCLPS DOI 10.1016/j.asoc.2026.114773（来源匹配及全文待核）；GAS-GCL DOI 10.1016/j.neucom.2026.132686（异配取向，摘要/预览，邻近），MREGDN DOI 10.1016/j.eswa.2024.123973（半监督邻近）。不因题名定实际学习机制，不自动另建空主文档。
**下一项 R12：结构模式所形成的成员群体与实际学习任务。** 从“表示子空间分工”返回不同关系/结构模式下成员共同学习，优先核CTAug节点路径、GCHL，以及真正具有关联证据的普通属性图成熟方法；MHGCL先核任务与类数，若不直接适配只作邻近参照，必要时换有充分证据的方法。重点比较结构模式是编码来源、群体/关系学习对象，还是比较任务依据，实际是否保留真实节点身份负、如何影响最终读出及作者消融；联系PASCAL、FOSSIL、R11分工与已有反例。避免重复传播/增强路线，不局限motif，继续主动扩展有实际价值的学习组织。仍由用户决定正式综合/选题时机，无新实验授权。只更新E分支，共享认识待总协调。
