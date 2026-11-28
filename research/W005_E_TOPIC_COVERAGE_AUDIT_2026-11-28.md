# W005-E 专题与文献覆盖审查（R13后）

> **当前GCL术语说明（2026-11-29）：** 本报告保留当轮研究记录。涉及节点级跨视图同一实例匹配时，当前统一称“节点实例对比”；“其他真实节点负样本”不表示已知语义异类。多视图、多尺度、多粒度和层次化按具体对象与结构分别理解，统一规则见[GCL术语与研究内容全面复审](W005_E_GCL_TERMINOLOGY_AND_CONTENT_AUDIT_2026-11-29.md)。

日期：2026-11-28。依据用户提出的“像负样本方向一样检查各专项的覆盖”，暂缓原定R14的开放关联研究，先做覆盖审查。**本报告不是第14轮实质关联研究，不是方向内正式综合，不是选题，不授权训练。** 已有13轮、36份本地方法主文档保留（其中有邻近任务、跨域及部分核查资产，非36个合规方法）。

## 1. 实际审查范围、证据口径与结论

### 审查范围
- [E当前STATE](STATE.md)审查前blob `ca7713104885de090dd44412e1af3e9cf86cb025`；[E方法目录](w005_methods/README.md)审查前blob `e1d7d581b23a1c8e28adb0b20bd306b960c0db91`，R1–R13关联报告及待整合项。
- [B覆盖审查](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/5bb1124c466c5b9a403efffd9444835ab5952e13/research/W005_B_HARD_FALSE_NEGATIVE_COVERAGE_AUDIT_2026-11-28.md)的做法：不以累计论文数推断专题覆盖；分别核实重要缺失文献、证据等级、机制覆盖与实际实验。交叉查[B方法目录](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/README.md) blob `b44ca8902c41554c743f2f3b216c110177bf1cf5`、[F方法目录](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/README.md) blob `2d0f93a5a31ed4b40d922a31ea5c10c1781d0ff5`，复用而非复制已有主文档。
- [历史文献索引](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/literature/INDEX.csv) blob `095b97574e9a643df38a24608ec6094af16353ab`（210行含200条C1-编号记录；不是210篇已读论文）；[历史机制索引](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/LEARNING_MECHANISM_INDEX.md) blob `22b6e747dc8cb73cf3444b9860c601a6dd061261`；[旧方向二EA-MGCL核查](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/direction-2/research/phase2/direction-2/EA_MGCL_AUDIT_AND_DIRECTION_DECISION_2026-11-25.md)、[POT/HCHSM/GRADE报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/PHASE4_NODE_TRAINING_SIGNAL_COMPARISON_POT_HCHSM_GRADE_2026-11-26.md)。
- 外部定向检索覆盖 node/community/prototype、group/group discrimination、subgraph/member/set、multi-scale/hierarchy/cross-scale、semantic/contextual/shared-complementary representations、structural role/equivalence/ranking 等关键词与2023–2026文献；必要时回查早期重要基准。沿FOSSIL参考文献及比较实验追MUSE；核EA-MGCL出版预览中gCooL的关联；查GSCL的正式作者稿、M3SGCL/GLPACO/DAMR等题录与预览，并区分图级、异构、超图、聚类、半监督和普通节点级任务。MUSE实际读到作者预印本§4–5、关键页截图（索引3–5）；FOSSIL相关工作页截图核实MUSE。不是对所有检索引擎或全部引用的穷尽普查。
- 检索遗漏判定：逐项查论文简称、题名、DOI/arXiv标识在上述索引的出现情况，区分**在已审查目录中未登记**与**已登记但未深入**。不声称在所有历史分支、聊天或外部数据库从未出现。F新增成果仍可能并发变化；以已查快照为准。

### 证据判断规则
按三个独立维度记录：①是否确实属于该学习问题（主要机制／相关机制／邻近）；②是否核到全文核心、代码与作者消融（已核／部分／线索，区别论文主张和实际实现）；③是否与普通真实同配图、无标签与未知类数预训练、传统真实节点负样本、冻结线性评价相容。任务边界不因论文知名、数量多或报告准确率高而消失。邻近方法可借鉴，不计为直接任务覆盖；访问受限不表示无效，也不持续重复失败的链接。没有新训练、代码运行或复现。

### 核心判断
已有研究覆盖了多种组织方式，但**六个重要学习问题还没有足够证据支持“覆盖充分”**。相对充分的是跨来源多表示框架的机制对照；最薄弱的是把多个成员作为共同学习对象、把群体间关系用作真实比较任务，以及这两者与个体实例区别的协同；真实层级结构、群体形成与学习之间的闭环及节点语义原型亦有明显缺口。过去每轮三篇与关联入口推进帮助拓展视野，但可能绕开重点文献的核心缺口，并出现不同任务文章替代直接GCL证据的现象。36份不是覆盖率，更不是36篇合规基线。

## 2. 六个核心专题的覆盖地图

六项是审查入口，不是互斥分类、固定论文题目或六个必做模块；同一方法可有多个真实作用。

| 专项 | 已有实际研究方式及主要证据 | 需要补的直接机制与代表入口 | 当前判断 |
|---|---|---|---|
| A 群体怎样形成、怎样参与节点学习 | gCooL密度/中心任务，HomoGCL软关系，CSGCL固定Leiden与强度，DPCAC双聚类，DCMSL固定社区，MCGRL在线多拓扑，IGCL-CS/StructComp粗化，ROSEN局部成员关系；B的GRAPE/GALE/GDCL等按实际关系复用 | EA-MGCL真实社区形成/更新与类数，AUAR节点到中心及其分配，CAG仅预览需判任务；区分原图社区、属性关系群体、表示形成的软/重叠群体、动态关系反馈，核实它们对哪个目标有效，而不是比较更多聚类算法 | 形成方式有基础；作用反馈和完整任务覆盖不足 |
| B 多成员怎样共同学习、集合内部关系怎样参加比较 | GSC/FOSSIL保留子图成员、N2N先聚合、NCLA逐邻居比较、PASCAL结构计数、QARe跨域集合结构；F的STAR集合学习；TriCL/H²CL超图；InfoMotif半监督、SUBG-CON区域摘要、ROSEN成员整体推断 | 新登记M3SGCL（真实负和多路径任务待核）；GSCL/RELGCL相对关系与成员组织对照；GCLPS节点/子图学习、GL-GCL局部子图—子图、STAR真实负与少样本读出；GroupCL/GroupIG只作邻近集合组织；关注重叠成员、联合关系、不同成员子集及整体比较，不把多正求和、均值池化或传播层增加当作充分覆盖 | **高优先缺口**：独立群体对象任务及有真实实例负的普通图证据仍薄 |
| C 群体与群体的关系及共同竞争如何组织 | DCMSL独立社区目标+节点负；MCGRL跨拓扑群体匹配；gCooL/DPCAC节点—中心；DKGCCL双核比较、IGCL-CS/CL-GCL社区负替代；F RELGCL相对关系、STAR集合；B E2Neg/PNS等是真实负选择/组织近邻 | EA-MGCL作者主张三层任务但全文/代码缺口；CGKS粗化视图间比较；补群体之间相似、重叠、差异/竞争关系是否进入同一目标、各成员实际负贡献及anchor侧作用；区分群体中心竞争、多个真实成员共同作为负对象、群体关系指导个体竞争三种不同问题；不把所有方法强行归为竞争 | **高优先缺口**：相关方法有，但以真实节点负同时组织群体间任务的证据较少，不能假定尚无人研究 |
| D 多尺度/层级及不同结构范围如何协同 | HCL/HPoolGCL、MTGCL、LS-GCL、S3-CL、MCGRL、CTAug，F的MHGCL-HA/E²GCL/MERIT、历史HCHSM | CGKS、结构熵编码树GCL、TKDE多尺度注入、GL-GCL/SLGGCL/MLGCL、M3SGCL、GLPACO、DAMR；同一节点不同hop与独立群体层级、图粗化和表示深度并不等价；MVGRL早期多尺度/多视图比较反证需明确 | 有基础；嵌套层级、跨尺度不同对象关系及普通图完整证据未充分 |
| E 群体语义形成与个体判别怎样协同 | gCooL/S3-CL/DPCAC/MCGRL、DCMSL、HomoGCL；F的GCL-LRR、STAR、MASS/CurGL、历史H/Z | 原定R14的实质问题保留；EA-MGCL、AUAR以及真实节点负+群体原型联合的直接近邻；核训练真实类数依赖、固定原型/在线成员是否可微、节点读出、消融；MLG-CPC、Community-CL、GPCL和近期图聚类仅在任务匹配后作邻近 | 证据不足：已有多种原型/群体语义学习先例，不可据此关闭方向；真类数依赖和评价边界尤其重要 |
| F 共同/个体语义、多来源表示分工与最终读出 | FOSSIL、LCN、Str-GCL、ASP2023/2025、AMPGCL、CDLG/SMDGCL、PASCAL、CAMEL、图级DGCL；F共享FB-GCL/MUL/ASPECT/COIN/GTCA、GCL-LRR等 | **MUSE**原文已确认的自身/邻域/融合三任务及交替控制；MGRD共享互补仍缺可靠正文，ML²-GCL/AUAR旧记录应按价值恢复；GCHL/GCLPS/LineGCL/GLPACO仍按证据补核；区分来源内部任务、跨来源任务、实际融合目标、融合后是否仍有独立个体区别 | 相对较丰富，但重要直接比较遗漏与共享互补的证据缺口仍存在 |

横向检查：**结构角色、位置与等价性**。旧机制索引已有此主题；此前E更多研究邻域同质、社区、motif或聚合，不应将结构角色自动等同社区语义。GALE (ICML2025) 在B已有主资产，[作者论文](https://proceedings.mlr.press/v267/wang25ez.html)涉及结构/属性等价关系；可与PASCAL、InfoMotif、ROSEN及GCHL旧线索比较实际学习对象。先作为贯穿A–F的覆盖问题而非新增第七条强制主线；不把异配/纯结构角色识别当本项目默认任务。

## 3. 实际发现的缺失或长期缺证条目

| 方法及来源 | 审查前状态 | 本次新增证据及实际关联 | 后续优先判断 |
|---|---|---|---|
| MUSE，CIKM2023，[arXiv:2307.16026](https://arxiv.org/abs/2307.16026)，[作者稿PDF](https://arxiv.org/pdf/2307.16026) | E/B/F方法目录、旧CSV/机制索引按简称、题名和arXiv号未检出；FOSSIL全文明确将MUSE列为相关工作及比较对象 | §4 Fig2及Eq6–18、§5.1–2：共享GNN参数，两种来源为自身特征(I)及邻域结构(A)，分别对比，融合H_s+λ_i H_c后另做对比；控制器使用两来源表示及度，具有相似度和整体分布约束，并与表示目标交替训练。Eq6保留其他真实节点；作者用冻结表示线性分类。三个同配数据集不是全面优势（原文CiteSeer低于GRACE，PubMed强于GRACE），作者主要解决异配。聚类下游才明确使用真实K，不能据此说预训练使用K。§4–5已读关键原文，源码/正式最终版/完整选参尚未核，不冒称完整复现 | F专题重要遗漏，待正式建立主文档；不因此重启异配或传播方向 |
| M3SGCL，Applied Soft Computing 2025，[DOI](https://doi.org/10.1016/j.asoc.2025.113608) | 已审查目录/旧CSV未检出，不等于全仓库无记录 | 公开摘要/引言说明高阶及全局子图、多个对比路径及online/target编码器，节点分类任务；正文未取得。传统真实节点负、实际比较单位、读出、是否仅偏无负样本自蒸馏仍未知。区别MSSGCL图级及其他MHGCL缩写 | B/D专题候选，**不计已核机制** |
| EA-MGCL，Neurocomputing 2025，[DOI](https://doi.org/10.1016/j.neucom.2025.129650)，[作者预印本入口](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4633298)，[作者仓库](https://github.com/ZZY-GraphMiningLab/EA-MGCL) | 旧方向二已核摘要与出版预览，R3未获完整正文/损失代码，非新发现 | 再核出版预览：作者将gCooL的节点、节点—社区学习作为关联基础，EA-MGCL提出节点/节点—社区/社区三层对比；六数据集。仅这一证据不能确认其具体负池/社区数量和三项梯度；旧代码入口仅ZIP且未能读取 | A/C/E关键长期缺口，优先找新可靠来源或可读作者实现；未获取时原样保留，不循环访问/猜测 |
| GSCL，[Graph Soft-Contrastive Learning via Neighborhood Ranking](https://arxiv.org/abs/2209.13964) | 旧方向二曾列关联线索；不在已查E/B/F主目录及旧CSV/机制索引中按题名/简称检出 | 作者稿摘要明确pairwise/listwise gated ranking InfoNCE与邻域排序、采样；不是简单社区均值。和F的RELGCL可作同问题对照；真实传统身份负是否保留须核具体分母 | B/C优先完整研究；不混名、不把原文方法结论补猜为合规 |
| GLPACO，ESWA 2026，[DOI](https://doi.org/10.1016/j.eswa.2025.130898) | F-R12已留预览线索，E未深入 | 出版预览说明局部/全局对比、三通道子图与学习权重、六普通节点分类数据集线性评价；作者报告Computers未超过若干强基线。真实负、实际梯度与代码未知 | D/F与F共享待核，不称全新发现 |
| DAMR，KBS 2025，[DOI](https://doi.org/10.1016/j.knosys.2025.114482) | 旧C1-053，F-R13已留线索 | 预览明确关联NCLA，局部邻居贡献修正和全局图重建，既有相关问题又有项目核心重建边界 | B/D相关；有必要再核实际对比部分，不默认移植重建 |
| AUAR，WSDM2024，[DOI](https://doi.org/10.1145/3616855.3635789) | 旧C1-068、PHASE4_EXPERIMENT_LITERATURE_CROSS_INTEGRATION已有原文机制记录；当前E未单独深入 | 先复用旧节点—中心对齐、跨通道全节点对齐及中心均匀机制、真实类数依赖未完全确认记录；与gCooL/S3-CL、H/Z有实际交叉 | A/E有价值，不重复阅读已核部分，不恢复几何正则主线 |
| ML²-GCL，ICML2025，[原文](https://proceedings.mlr.press/v267/liang25h.html) | 旧C1-058 code_checked，F曾关联 | 先恢复原记录及实现，再判断真实与群体/多来源关系是否实质相关；不从流形题名推出群体比较 | A/F次优先，非新发现 |
| HCHSM，TNNLS2024，[DOI](https://doi.org/10.1109/TNNLS.2023.3297607) | 旧C1-002与完整旧报告/代码静态核查 | 基础全图目标+困难节点额外子图/节点任务；腐化负非真实实例池。可借鉴个体获得不同群体任务，但不能填补传统负任务直接证据 | D/E邻近共享，不重复建档 |
| AdaGCL+，TPAMI2025，[DOI](https://doi.org/10.1109/TPAMI.2025.3574354) | 已查索引未检出 | 作者摘要涉及子图批训练中的拓扑偏差；子图首先可能为计算组织，不保证集合级学习或群体负 | B/D外围候选，先判实际任务 |
| GGD，NeurIPS2022，[原文入口](https://arxiv.org/abs/2206.01535) | C1-086旧题录 | 用group discrimination区分真实/扰动节点，不能因group名将其当群体间语义竞争或标准节点负 | 邻近，低优先；不算直接漏读 |
| CGKS，KDD2023，[DOI](https://doi.org/10.1145/3580305.3599286)；编码树GCL，[DOI](https://doi.org/10.1177/1088467X251395501)；TKDE多尺度注入，[DOI](https://doi.org/10.1109/TKDE.2023.3278463) | R6/R10等持续待核 | CGKS摘要明确多层图金字塔及粗粒度视图间成对目标；其他此前题录/摘要证据不提升为机制核实。均需确认实际真实节点负、成员映射、层间任务、冻结节点分类 | C/D重点保留，得到原文/源码再精读 |

对检索产生的边界方法做独立筛选：HAUL（[DOI](https://doi.org/10.1016/j.neucom.2026.133691)，无负）、GGD（腐化组判别）、GroupCL/GroupIG（[TPAMI2023](https://doi.org/10.1109/TPAMI.2022.3177295)，图级多子空间）、GPCL（[DOI](https://doi.org/10.1016/j.ins.2022.09.013)，图级原型）、[Multi-Scale Subgraph Contrastive Learning](https://doi.org/10.24963/ijcai.2023/246)（IJCAI2023图级，区别M3SGCL）、Community-CL（社区检测及GAE）、GBGCL（[DOI](https://doi.org/10.1109/TPAMI.2026.3720194)，异构图）、CAG（[DOI](https://doi.org/10.1109/TAI.2025.3638338)，稠密代表子图、任务待核）、SCGAT（[DOI](https://doi.org/10.1016/j.chaos.2026.118293)，社区检测）。这些可在机制相关时参考，不当作普通属性图真实负GCL的充分覆盖。仍保留旧GL-GCL/SLGGCL/MLGCL、GCHL/MGRD/GCLPS/LineGCL等不同深度的入口。

## 4. 需要加强的不是论文数量，而是比较证据

- **成员共同任务**：FOSSIL的节点+子图目标是重要直接先例，但原文缺同架构纯节点的严格隔离对照，均值等简单替代在部分图有竞争力；STAR有真实实例项，但少样本评价与最终读出需匹配；GSC、SUBG-CON、NCLA、TriCL等各有负池/任务边界。不能把已有群体损失都当已证明“成员联合优于个体学习”。
- **群体竞争**：DCMSL实际节点负保留与社区目标、DPCAC实际节点—社区目标和双划分降权、CSGCL候选加权，不是同一种群体机制；MCGRL的群体匹配与真实类别数边界、DKGCCL/IGCL-CS/CL-GCL的替代性比较，需分别对待。B的PNS/E2Neg等候选集合组织可用于交叉比较，但负对象作为集合出现，不等于存在群体—群体比较目标。
- **多尺度与表示**：经典[MVGRL（ICML2020）](https://proceedings.mlr.press/v119/hassani20a.html)作者在其设置下报告增加到更多视图/多尺度编码对比未改善效果，不能推广为所有层级目标无效，却应成为重要历史比较边界。MUSE自身/邻域/融合任务有实证但同配优势不一致。不同来源的互补是否成立，必须看真实任务及冻结读出而非仅低相关、更多通道或加权和。
- **项目历史**：主共享基础中W001局部困难负集中反例、W004成员逐对85.0000与自身属性辅助84.9136接近且CiteSeer未超GRACE、同配置10seed Cora关系组合正目标+0.4746pp等，要求后续区别通用额外优化、成员/群体作用及最终判别收益。这里只恢复证据，不将旧失败理解成整个方向不可行。

## 5. 专项补强安排与验收

**先安排E14-M1（下一实质轮）：多成员共同学习与群体关系。** B/C是此次高优先缺口。优先沿GSC→FOSSIL及STAR、GSCL/RELGCL、gCooL→EA-MGCL主张、DCMSL/MCGRL的实际联系寻找可靠原文和作者代码；新M3SGCL先判真实负及学习单位；GCLPS/GL-GCL/EA-MGCL受限只在有新入口时补证。不是要求一轮读完，不把仅邻居多正/传播/群体均值作为唯一方案。可按证据再分M2等轮。核普通图中多个真实成员是否真正作为集合或比较对象、成员关系与群体关系怎样构成任务、真实节点负、重叠群体的学习作用、梯度、最终冻结表示及作者消融；比较相对、集合、个体+群体多任务等完整学习组织。避免重复主文档。

随后择需推进（并非封闭顺序，用户可调整）：
- 群体形成、语义与个体判别专项：A/E，保留原R14目标，AUAR/EA-MGCL/S3-CL/DPCAC/DCMSL及有证据的实际新方法。不能以固定真实类别数、节点聚类或预测作为默认。
- 跨尺度与层级专项：D，核CGKS/编码树/TKDE多尺度等有新入口的文献，结合HPoolGCL、HCL、LS-GCL、MTGCL、M3SGCL、GLPACO/MVGRL等真实学习对象和反例。
- 多表示分工与共同/个体语义专项：F，优先把MUSE实际原文补成可复用主文档，关联F已有FB-GCL/MUL/ASPECT及E ASP/AMPGCL/FOSSIL；MGRD等原文有新入口再核。结构角色/等价作为A–F交叉检查，不强制成为独立论文题。

每项完成度看：（1）主要学习组织是否有代表证据；（2）核心近邻、引用及比较方法有无关键遗漏；（3）完整机制、作者结果、消融、实际实现、负池、类数与冻结读出能否支持后续研究；（4）相反结果、已知反例及任务不匹配是否有记录。每次新增论文保持具体身份、来源、证据级别和归属；重要未获全文的论文不被误标完成。对某专题充分到可以形成研究认识时提交用户判断，**不因次数/篇数自动宣布覆盖完整或进入综合**，也不以必须穷尽所有论文阻塞发展。此轮只更新E报告、STATE、LOG及目录导航，13轮/36份主文档计数不变；不启动训练、选题、正式综合，不修改main、总协调、B、F或Suitable。


## E14-M3后补充（2026-11-28）
本节更新R13后六专题覆盖判断，不改变原始审查时间点的结论，也不把本轮候选视为完整覆盖。

- 新增直接节点级方法MLGCL（Neurocomputing2024，原文预印本全文已核）：节点级同身份真实异节点负与图级corrupted-view目标联合；feature-kNN是视图关系，不是社区成员检测。补充了F分支已有MERIT（不重复建档）作为Siamese真实节点负方法，明确它并非本轮新发现。
- 新增MSSGCL（IJCAI2023）完整图级子图关系方法：global-global/global-local/local-local三项任务有不同关系方向，local-local由regressor及encoder双层优化，图级负来自其他图；不计节点级直接证据。
- M3SGCL（2025）已从摘要推进到Highlights、引言、方法/实验/讨论片段，但全文及公式、真实负池、读出未核；GCL-CCSE仍只有作者主页/官方目录/摘要；MEDC（KSEM2023）是新发现的community引导节点正负选择Siamese方法，但正文受限；SLGGCL为同团队local-subgraph/global-diffusion节点方法，公式和负池未核。
- 更正研究脉络：MERIT与M3SGCL很可能有直接引用关系（M3SGCL引言写“MEIRT (Jin et al., 2021)”），但完整参考文献表未得；MSSGCL是独立IJCAI2023图级方法，不能称为M3SGCL直接前身。M3SGCL与SLGGCL共享作者团队，但不能据此推断相同损失。
- 更新后B/C仍为高优先缺口：MLGCL节点实例+图级整体任务不是成员集合；MSSGCL图级子图对象不适配节点任务；M3SGCL/GCL-CCSE/MEDC的关键损失和负池未核。D多尺度有了图级与节点+全图目标两个新对照，仍缺多尺度真实成员集合的完整节点级合规证据。F中MERIT、E中MUSE等只作多表示任务对照。
- 详见[E14-M3报告](W005_E14_M3_MULTISCALE_SUBGRAPH_AND_COMMUNITY_METHODS_2026-11-28.md)。E分支累计46份方法主文档（含邻近/部分核查，不等于46个合规方法）；专题仍不宣布覆盖充分。


## E14-M4补充（2026-11-28）
本次继续核查MEDC、GCL-CCSE、M3SGCL，并复用GSC全文/代码作为子图层级对照；不改变六专题的覆盖判断。

- **MEDC**：Springer正式摘要确认Siamese＋deep clustering layer，潜在community结构指导节点positive/negative选择；参考文献列出MERIT和GDCL。正文、样本选择公式、真实节点负池、类别数与冻结读出仍未核。MERIT（F）与GDCL（B）已是完整跨分支资产，不重复建档。
- **GCL-CCSE**：官方作者主页和IJCNN目录确认题录/页码；EurekaMag二手摘要称community partitioning和subgraph sampling参与正负样本生成，并引入node/community/subgraph信息。全文与作者代码未得，不能将其写成三个独立目标或声称保留传统节点负。
- **M3SGCL**：正式摘要/引言确认high-order/global subgraph views、sampled subgraph sets、online/target及subgraph-level multi-path loss；实际负池、视图生成、类别数与冻结读出未核。交叉核查MERIT发现Siamese与真实节点负可并存；MPGCL公开摘要/部分代码显示全局相似性引导正样本及节点对比，但其训练脚本导入缺失bgrl源文件。
- **GSC**已在E2有完整全文与代码主文档，本轮复用，不新增副本。其局部子图正负对比和WD/GWD可解释子图整体关系，但没有传统节点级InfoNCE负样本；公开代码还存在只配置Cora、按测试集选checkpoint等评价边界。
- **覆盖判断**：MEDC/GCL-CCSE/M3SGCL均未完成全文机制核查；GSC不满足真实节点负约束；GDCL/MERIT/MPGCL提供不同的交叉参照，但不等于community-subgraph联合学习已被充分覆盖。B/C仍是高优先缺口，E方向不进入正式综合。下一轮E14-M5沿Graph-CoRe、SaaN 2L-GRL、SOLA-GCL等子图引用链继续扩展，先核任务层级和完整学习对象。
详见[E14-M4固定报告](W005_E14_M4_COMMUNITY_GUIDED_NODE_SELECTION_AND_SUBGRAPH_CONTRAST_2026-11-28.md)。


## E14-M5补充（2026-11-28）
本轮沿Graph-CoRe、SaaN 2L-GRL、SOLA-GCL引用线索核对实际子图角色，并新增CAP完整预印本机制资产。此补充不改变六专题原始审查时点，也不宣布覆盖充分。

- **Graph-CoRe（2024）**：IEEE摘要确认子图替换＋监督式对比学习，目标为GNN可解释性、预测和鲁棒性；没有证据表明是无监督节点级预训练，全文/代码未得。任务邻近，不计直接合规方法。
- **SaaN 2L-GRL（TKDE 2024）**：摘要确认local GRL在子图内并行执行、global GRL在Subgraph-as-a-Node抽象图上执行；是计算/表示层级架构，没有证据表明使用GCL目标。它说明子图可以是计算与结构抽象单位，不等于子图成员共同对比。
- **SOLA-GCL（AAAI 2025）**：正式全文核实其子图主要作为增强策略学习单元，最终为图级NT-Xent；正负对象是图视图，不是节点。不能当作节点级群体学习证据。
- **CAP（Pattern Recognition 2026）**：新建[E分支CAP主文档](w005_methods/CAP.md)，作者预印本核心机制、算法和实验已核。Louvain/LPA产生社区，MCTS/基础采样选代表子图；节点为anchor，同社区代表子图中的真实节点为正，其他社区真实节点为负，单编码器InfoNCE。预训练无真实标签/类别数，保留节点级真实负；下游监督微调，非冻结线性。Eq8全局求和写法与逐anchor文字描述不完全一致，anchor记号也不清楚，代码未得。
- **机制定位**：CAP是目前E资产中较直接的“社区结构改变节点级正负样本集合”的完整新证据。它与GDCL的表示聚类、gCooL的节点—社区目标、DPCAC的双聚类/群体目标、CSGCL的候选强度重权不同；CAP没有独立社区表示或群体级对比任务。它补强A/C节点关系组织证据，但不直接填补B多成员整体比较，也不满足冻结线性协议。
- **新近邻线索**：CAG（同作者团队、MCTS社区子图探索）、CCCL（节点级/社区级跨视图对比，社区价值预测）、GraphAD-CMCL（节点—社区/节点—全图多粒度异常对比）进入E14-M6待核；不计已完成覆盖。
- 当前E分支47份方法主文档（46图相关＋1跨域视觉，含任务邻近/部分核查），不能据数量判定覆盖充分。B/C仍开放；CAP只证明存在一类成熟的社区引导节点对比方式，不排除其他成员、群体间或多尺度学习机制。
详见[E14-M5固定报告](W005_E14_M5_SUBGRAPH_ROLES_AND_COMMUNITY_GUIDED_NODE_CONTRAST_2026-11-28.md)。


## E14-M6补充（2026-11-28）
本轮新增CAG、CCCL、GraphAD-CMCL、CAGCL四份方法文档；不改变原始六专题审查时点，也不宣布覆盖充分。

- **CAG（IEEE TAI 2026）**：正式摘要/引言确认MCTS引导的Community Subgraph Explorer识别稠密代表子图，以增强全局特征提取；与CAP共享四位作者且均用MCTS代表子图，但CAG的具体搜索、正负对象、损失和读出未核，不能作为CAP的独立验证。
- **CCCL（Neural Networks 2026）**：正式预览确认预定义社区、edge-dropped node-level graph view、graph-coarsened community-level view和cross-view contrastive loss；目标为社区价值预测。它补充跨层图表示对齐证据，但正负分母、是否有传统节点实例负及作者代码未核。
- **GraphAD-CMCL（ESWA 2026）**：摘要/引言确认基于拓扑与节点特征发现社区，使用node-community和node-graph两个层级目标，并将synthetic anomalies作为负样本。任务为图异常检测，真实节点负池、精确损失和代码未核。
- **CAGCL（CIKM 2025）**：正式会议摘要及作者公开代码静态核查确认同社区真实节点为正、异社区真实节点为负；社区one-hot同时进入编码器输入，且同社区边获得额外消息增强。公开实现通过DANMF结构表示＋KMeans(2)产生社区，二分类类别数依赖；完整训练联合真实标签CE和对比损失，非无监督预训练/冻结线性。代码按test accuracy选择五个seed中最佳结果。
- **横向认识**：社区可以作为节点正负样本选择规则（CAP）、代表稠密子图的全局特征增强入口（CAG，具体细节未核）、输入/消息/节点对比共同条件（CAGCL）、粗化后的高层图视图（CCCL），或节点需要同时符合的局部/全局正常模式（GraphAD-CMCL）。不能把这些机制归为同一种社区对比。
- 当前E分支51份方法主文档（50图相关＋1跨域视觉，含邻近/部分核查），不等于51个合规方法。CAP最接近无标签节点级真实负预训练，但下游监督微调；本轮其他方法存在任务、类别数、负样本或读出边界。E方向仍不宣布覆盖充分。
详见[E14-M6固定报告](W005_E14_M6_CROSS_LEVEL_COMMUNITY_CONTRAST_AND_COMMUNITY_AWARE_GCL_2026-11-28.md)。


## E14-M7补充（2026-11-28）
本轮新增FCGL、Mazi、CL-OND三份方法资产，分别补充重叠成员、层次群体和动态非对齐多成员学习；不改变原始六专题审查时点，也不宣布覆盖充分。

- **FCGL（Chaos, Solitons & Fractals 2026）**：正式摘要/引言/框架片段确认GAT节点表示、模糊成员矩阵U、成员感知双视图、fuzzy Jaccard加权对比、聚类与拓扑重构多任务。全文公式、负样本分母、K选择、代码及冻结读出未核；目标是重叠社区检测。连续归属程度不等于成员可靠性。
- **Mazi（ECML-PKDD 2022）**：全文确认层次硬社区与节点表示双向优化。每层社区不重叠，节点跨层关联parent；使用Skip-gram邻居正负采样、节点—parent表示接近和模块度目标，按细到粗及粗到细交替更新。不是GCL、没有属性输入；层次成员不是同层重叠。
- **CL-OND（Neurocomputing 2025）**：全文确认相邻快照作为对比视图；同身份（若对齐）、同/跨视图邻居是多正样本，非邻居真实节点是负样本；结合社区结构成本。论文社区为非重叠划分，社区数按真实类别数设置；任务为动态社区检测，不符合静态未知类数/冻结线性约束。
- **既有机制交叉**：NCLA逐成员比较邻居，N2N先聚合邻域为一个对象，CL-OND在动态快照中构造非对齐多正样本；Mazi则通过跨层parent群体与节点表示共同更新。不能把它们压成同一种多成员学习。
- **覆盖判断**：本轮为重叠、层次、动态非对齐三类关系各增加一项成熟参照；但成员可靠性仍未被直接解决。FCGL的模糊成员值是归属程度，不等于校准置信度；Mazi无成员质量估计；CL-OND对邻居统一作为正样本。当前没有一篇本轮方法同时满足无标签、未知类别数、传统真实节点负样本、静态同配属性图和冻结线性评价。
- 当前E分支54份方法主文档（53图相关＋1跨域视觉，含任务邻近/部分核查），不等于54个合规方法。下一轮E14-M8优先寻找显式成员质量/可靠性进入多成员学习的成熟方法，并区分归属、置信度、节点相似度和困难度。
详见[E14-M7固定报告](W005_E14_M7_OVERLAPPING_HIERARCHICAL_AND_NONALIGNED_GROUP_LEARNING_2026-11-28.md)。


## E14-M8第一轮补充（2026-11-28）
本轮新增SPGCL完整方法资产，并复用HEATS、GPS、ASFS及B分支方法进行正样本质量/成员可靠性边界比较；不改变原始六专题审查时点，也不宣布覆盖充分。

- **SPGCL（ICML2026）**：全文确认pre-alignment effect、Dirichlet energy理论、EAP特征分工和EPS低能量特征引导原图边Bernoulli正样本；其他真实节点作为负样本，论文报告冻结线性评价。作者代码同配分支静态核查发现degree-normalized能量、逐epoch重采样/warm-up、额外高能量mask、Cora额外传播及probe划分/指标与论文不一致。未运行。它是pair-level positive relation quality，不是群体成员可靠性。
- **HEATS（CVPR2024，W001复用）**：全局自表达块对角矩阵、样本特异噪声E及交替对比更新；块内目标权重相等，k的搜索范围依赖真实类别数。它处理整体关系/离群样本，不是可直接迁移的成员可靠度方案。
- **GPS（TNNLS2025，main摘要级复用）**：中心性、拓扑距离、邻居重叠、语义距离四类指标选择counterpart，三个对比目标；负池、类别数、冻结读出未核。
- **ASFS（Array2026，main摘要级复用）**：属性自适应阈值、结构可靠性校验、深度聚类动态自校正；全文和代码未得，负池/类别数/冻结读出未核。
- **B分支复用**：HiTCo-GCL的PageRank/共同邻居是结构代表性；HSAN动态权重强调pair hardness；UGCL/ProGCL分别涉及负关系不确定性/负可靠度；这些都不能直接称为正成员可靠性。
- **概念边界**：成员归属（FCGL）、pair相似度、pair正关系质量（SPGCL）、结构代表性（HiTCo/CAP）、pair困难度（HSAN）、负关系不确定性（UGCL/ProGCL）是不同量。一个节点对某anchor的正关系可信，不自动意味着它对所有群体都具有相同成员贡献。
- **覆盖判断**：正样本关系质量已有多种直接先例，不能将“可靠正样本选择”宽泛表述为未覆盖方向；但当前已核资产尚未提供一篇同时估计群体成员贡献/实例质量、用于多成员或集合学习，并满足静态同配属性图、无标签/类别数、真实节点负和冻结线性要求的完整方法。此判断是当前证据范围内的状态，不是方向不存在的证明。
- 当前E分支55份方法主文档（54图相关＋1跨域视觉，含任务邻近/部分核查），不等于55个合规方法。E14-M8仍部分完成，下一轮继续寻找真正的群体成员贡献/实例质量学习，并补核ASFS/GPS新来源，不进入正式综合。
详见[E14-M8第一轮报告](W005_E14_M8_MEMBER_RELIABILITY_AND_POSITIVE_SAMPLE_QUALITY_2026-11-28.md)。


## E14-M8第二轮补充（2026-11-28）
本轮在第一轮SPGCL及GCL正样本关系质量比较基础上，补充跨领域实例级可靠性方法；不改变原始六专题审查时点，也不宣布覆盖充分。

- **Bayes-MIL（ICLR2023）**：新增跨域[Bayes-MIL主文档](w005_methods/Bayes_MIL.md)。正式全文确认概率化attention参数后验、每个patch的model/data uncertainty分解、bag标签条件SDPR和近似convolutional CRF。它将实例重要性（attention）与贡献不确定性分开，但依赖bag级弱监督标签，任务为WSI分类/定位，不是GCL或无监督节点学习。
- **UAMIPL（Neurocomputing 2026）**：正式摘要确认global Bayesian scoring uncertainty与local evidential instance uncertainty共同校准attention，形成uncertainty-aware aggregation coefficients；任务为multi-instance partial-label learning。全文公式、代码和实验细节未取得，仍为摘要级线索。
- **E2-MIL（Medical Image Analysis 2024）**：摘要/Highlights确认instance-level uncertainty用于过滤attention生成的噪声伪标签；任务为WSI监督分类，本轮未取得完整机制。
- **与图方法的关系**：SPGCL/HEATS/GPS/ASFS主要估计节点对正关系质量或整体正样本组织；Bayes-MIL/UAMIPL关注实例对bag表示的贡献及其可信度。它们的监督来源不同，不能直接把MIL的bag标签正则迁移到无标签GCL。
- **独立判断**：attention/成员重要性与成员可靠性是不同量。Bayes-MIL提供实例级不确定性机制；UAMIPL摘要进一步明确可靠性信号校准attention。当前已核图GCL仍未给出满足本项目所有硬约束的群体成员可靠性方法。此为证据状态，不是宣称没有其他研究。
- E14-M8两轮共新增2份主文档（SPGCL、Bayes-MIL），累计56份（54图相关＋2跨域资产，含邻近/部分核查）。下一项E14-M9转向多个真实成员如何共同形成群体表示与判别任务，继续比较逐成员、聚合、加权和成员关系建模。
详见[E14-M8固定报告](W005_E14_M8_MEMBER_RELIABILITY_AND_POSITIVE_SAMPLE_QUALITY_2026-11-28.md)。


## E14-M9第一轮补充（2026-11-28）
本轮围绕多成员整体学习之后的跨粒度节点—子图—粗图视图关系，补充三种不同的学习对象组织；不改变原始六专题审查时点，也不宣布覆盖充分。

- **GL-GCL（Physica A 2025）**：出版社摘要/预览和SSRN摘要确认原图/全局增强图两个层次，KNN形成global-structure graph，PPR构造局部子图；共享GNN得到局部目标节点表示，平均池化得到子图表示，global侧使用GNN+MLP；四种目标为global node-node、local node-node、node-subgraph、subgraph-subgraph。全文/公式/负池/标签类别数/冻结线性/代码未核。是直接GCL相关方法，但增强是核心，不能认定符合项目全部约束。
- **CGKS（KDD2023）**：官方KDD proceedings及作者/学校记录确认graph pyramid、拓扑感知coarsening扩展Laplacian Eigenmaps并使用negative sampling、任意两粗粒度图视图间pairwise contrastive synergy。ACM全文/代码未得；不能将coarsening负采样等同于节点级InfoNCE真实负，图/节点任务单位及读出未核。
- **TKDE Injective Multi-Scale GCL（2024）**：IEEE摘要确认injective node augmentation、每节点邻居子图、subgraph-level augmented/original view目标，以及原图graph-level/node-level上下文目标；四数据集node classification。全文公式、负池、类数、冻结读出和代码未核。
- **历史去重**：GSCL/RELGCL已在E14-M1完成Pairwise/Listwise相对排序、采样和作者实验对照；不在M9重读或另建文档。原计划重复安排已纠正。
- **与已有方法的关系**：GSC/FOSSIL以WD/GW/FGWD运输匹配子图成员；STAR用集合函数形成set embedding并进行set contrast；N2N先聚合邻域、NCLA逐成员比较；M3SGCL使用多尺度子图视图和online/target；GL-GCL的可见框架则增加node-subgraph和subgraph-subgraph目标；CGKS在coarse graph views间比较。它们的对象和目标不同。
- **覆盖判断**：E2的多成员对象学习与E4的跨粒度表示均获得新的研究入口，但三篇新论文均未核完整负池/真实类别数/冻结线性/作者代码。不能把它们计为项目合规方法或已验证收益。E2/E4仍未充分覆盖，E方向不进入正式综合。
- 当前E分支59份方法主文档（57图相关＋2跨域，含邻近/部分核查），不等于59个合规方法。下一轮E14-M9第二轮继续寻找全文/作者实现及更直接的普通属性图节点级证据。
详见[E14-M9第一轮固定报告](W005_E14_M9_CROSS_GRANULARITY_NODE_SUBGRAPH_GRAPH_LEARNING_2026-11-28.md)。


## E14-M9第一轮记录更正（2026-11-28）
恢复历史main分支[GL-GCL机制研究及LS-GCL发展脉络报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/PHASE3_A_GLGCL_MECHANISM_REVIEW_2026-11-26.md)后，确认GL-GCL已在2026-11-26被深入研究：根据出版社预览核查原图/KNN全局结构图两层、PPR子图、三种表示及四种对比对象，并补读LS-GCL v1全文比较其三种表示和三项目标。E分支已有LS-GCL主文档。因此GL-GCL在E14-M9应复用历史报告，不应重复建档或计作新论文。本轮已删除重复的GL_GCL.md，索引改为指向历史报告。M9本轮实际新增CGKS、TKDE Injective Multi-Scale GCL两份部分核查主文档，累计58份（56图相关＋2跨域）。GL-GCL全文、准确负池、冻结读出仍未核；没有新来源时不重复访问旧受限链接。


## E14-M9第二轮补充（2026-11-28）
本轮进一步区分子图作为对比对象与子图作为节点关系评分依据；不改变原始六专题审查时点，也不宣布覆盖充分。

- **SAMCL（IEEE TNNLS2025）**：新增[SAMCL主文档](w005_methods/SAMCL.md)。论文摘要确认inter-view subgraph-aligned contrastive（EMD考虑节点表示分布和拓扑）、intra-view node-subgraph contrast、masked target reconstruction，三项共同形成GAD异常分数。论文链接代码静态核查默认1-hop/2-hop两视图、target-conditioned Sinkhorn边缘、拓扑距离重标定、CoLa式节点—子图判别和重构。代码中transport plan no-grad、inter-view negative detach、升序取低相似负等是实现疑点，未运行。GAD任务、子图负对象、重构核心，不能作为项目直接节点GCL证据。
- **GCLPS（Applied Soft Computing2026）**：新增[GCLPS主文档](w005_methods/GCLPS.md)。出版社摘要/方法片段确认原图一跳拓扑邻居构成positive set，k-hop子图特征聚合和subgraph-level graph kernels形成feature positive set，最终取交集，剩余节点对作为负样本。它是node-node正样本筛选，不是node-subgraph/subgraph-subgraph对比；全文/代码、精确负分母、类别数和冻结读出未核。
- **ArieL（ACM TKDD2023/2024）边界**：全文确认graph-level任务将一个batch中多个独立图合并为block-diagonal graph，并将每个图实例视作super-node；图级正负对象是不同图实例，不等于单图内的局部子图或社区。其节点级目标则有传统真实节点负，但主要创新为对抗视图与信息正则，不作为本轮核心方法。
- **独立判断**：SAMCL把子图当作分布匹配对象；GCLPS把子图核当作node-pair质量评分器；ArieL的graph-level是独立图实例对比。三个方法使用相近术语但学习对象不同。不能因出现subgraph/kernel/graph-level就把它们归为同一跨粒度任务。
- **项目适配**：GCLPS比SAMCL更接近本项目的普通节点级GCL与真实节点负要求，但全文、类数、读出和代码证据仍不足；SAMCL仅作为非对齐子图与节点—子图机制的GAD邻近参考。
- 当前E分支60份方法主文档（58图相关＋2跨域，含任务邻近/部分核查），不等于60个合规方法。下一轮E14-M9第三轮优先补核GCLPS全文/代码新来源及寻找更直接的普通属性图node-subgraph/subgraph-subgraph方法。
详见[E14-M9第二轮固定报告](W005_E14_M9_SECOND_ROUND_SUBGRAPH_ALIGNMENT_AND_KERNEL_GUIDED_POSITIVES_2026-11-28.md)。


## E14-M9第三轮补充（2026-11-28）
本轮补充完整核查DCL-GFD，研究node-subgraph关系如何从对比目标进一步影响邻居成员组织；不改变原始六专题审查时点，也不宣布覆盖充分。

- **DCL-GFD（AAAI2025）**：新增[DCL-GFD主文档](w005_methods/DCL_GFD.md)。完整原文Eq2–13确认RWR采样局部子图、mask目标节点特征、GCN编码和mean pooling，目标节点经FFN，cosine相似度作为benign/fraud异常倾向；label-aware node-subgraph contrastive objective使用部分标注的benign/fraud集合，倾向分数再将邻居分为benign-like与fraud-like两路分别聚合，最后与ego表示拼接；联合监督weighted BCE。四个fraud数据集，4:2:4划分、5次运行。它是部分监督fraud detection，不是无监督GCL，标签直接进入训练目标。
- **与SAMCL/GCLPS/GL-GCL的区别**：SAMCL node-subgraph/EMD是GAD评分任务；GCLPS子图核只负责node-node正样本筛选；LS/GL-GCL把node-subgraph/subgraph-subgraph作为多粒度对比对象；DCL-GFD把node-subgraph相似度转为成员角色评分，直接改变邻居消息聚合。相似术语对应不同作用位置。
- **覆盖判断**：M9三轮已形成多个不同的跨粒度/成员关系组织实例，但多数直接方法证据仍部分或任务不匹配；DCL-GFD的完整机制依赖标签，不能满足无监督约束。E2/E4仍有缺口，不进入正式方向综合。
- 当前E分支61份方法主文档（59图相关＋2跨域，含任务邻近/部分核查），不等于61个合规方法。下一项E14-M10返回E3/E1群体形成与节点表示反馈，复用AUAR/EA-MGCL/DPCAC/MCGRL/gCooL，继续核实固定/在线/软群体、可微成员分配及其对最终节点表示的作用。
详见[E14-M9第三轮固定报告](W005_E14_M9_THIRD_ROUND_NODE_SUBGRAPH_GUIDED_NEIGHBOR_GROUPING_2026-11-28.md)。


## E14-M10第一轮补充（2026-11-28）
本轮围绕群体分配与节点表示之间的反馈路径，复用gCooL/HomoGCL/DPCAC/MCGRL已有机制，补充AUAR的完整方法资产；不改变原始六专题审查时点，也不宣布覆盖充分。

- **AUAR（WSDM2024）**：新增[AUAR主文档](w005_methods/AUAR.md)，复用main历史C1-068及[实验—文献交叉整合报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/PHASE4_EXPERIMENT_LITERATURE_CROSS_INTEGRATION_2026-11-26.md)。完整正文确认K-means初始化C个centroids，centroids被描述为反向传播更新；软分配P由node-centroid距离得到，argmax产生硬Q；Q决定AGSF低/高频信号混合比例；alignment/uniformity作用于节点和centroids。论文称without negative sampling，但Eq17 inter-alignment分母对所有真实节点表示求和，其他真实节点仍为隐式负候选，故AUAR不是完全negative-free。
- **待核边界**：C是否独立于真实类别数、Eq9 KL聚类目标是否纳入最终Eq20总目标、Eq16抽取文本中的负号与正文“缩小距离”解释是否一致、作者代码和冻结线性读出均未确认。
- **与既有方法的区别**：gCooL的硬分配输入detach、DeCA更新中心并重算成员；HomoGCL的K-means中心不训练但soft assignment可微并回传至原图表示；DPCAC双分配关系用于真实节点负权及节点—社区目标，社区loss早期退场而关系仍重算；MCGRL每拓扑K-means、跨拓扑SIoU群体匹配及图修订，真实类数直接用于K。AUAR的独特可核机制是learnable centroids＋soft P/硬Q＋Q控制频率信号混合。
- **独立判断**：群体分配反馈至少有梯度型软关系、硬成员重算、可学习中心和硬关系控制消息等不同路径。是否可微不是单独的优劣判断；需要同时核实节点表示如何改变后续分组、群体如何进入目标/消息，以及最终哪些参数和成员收到梯度。EA-MGCL全文/代码缺口沿用历史，不据摘要扩写。
- 当前E分支62份方法主文档（60图相关＋2跨域，含任务邻近/部分核查），不等于62个合规方法。下一轮E14-M10第二轮优先研究CEGCL完整方法及其群体形成—节点表示协同，必要时再补新来源的EA-MGCL。
详见[E14-M10第一轮固定报告](W005_E14_M10_R1_CLUSTER_ASSIGNMENT_NODE_REPRESENTATION_FEEDBACK_2026-11-28.md)。


## E14-M10第二轮补充（2026-11-28）

本轮研究同一 arXiv 编号的最新版本：v1 题名为 CEGCL，v2（2025-09-23）改题 CueGCL，按一个方法版本链处理，不重复计数。v2 架构图显示共享 GCN、基础节点级对比、PeST 与 Aligned Graph Clustering（AGC）四项目标共同训练。PeST 通过周期性 medoid 选择与增量采样引入群体伪监督；AGC 通过聚类头及对齐目标协调群体伪监督空间和聚类空间。与 gCooL 的 node-community 直接比较、HomoGCL 的软成员关系加权、DPCAC 的双群体负权、MCGRL 的跨拓扑群体匹配及 AUAR 的群体引导消息混合均有实质区别。

**证据边界：** 当前未取得 v2 正文 PDF 和作者官方代码；精确损失公式、PeST伪标签细节、K选择规则、节点负分母和冻结线性评价未核。当前只能认定 E1/E3 增加了“群体身份作为伪监督来源”的成熟方法入口，不能认定 CueGCL 已满足本项目全部硬约束。尤其 K 是否独立于真实类别数仍未通过核查；“缓解 class collision”不能直接等同显式屏蔽同群负样本。未运行代码、复现、训练或选题。详见 [E14-M10第二轮报告](W005_E14_M10_R2_CEGCL_CUEGCL_MECHANISM_2026-11-28.md) 与 [CueGCL主文档](w005_methods/CueGCL.md)。

下一项按顺序进行 E14-M11：重新检查 E1–E5 的专题覆盖和证据质量，决定哪些入口已足以整合、哪些仍需要有边界的定向补充；不以论文/文档数量宣布覆盖充分。


## E14-M11：E1–E5专题覆盖复查（2026-11-28）

本节是R13后六专题审查及E14-M1至M10补充后的当前判断，**不替代前文历史快照**。完整分析见[固定复查报告](W005_E14_M11_COVERAGE_REASSESSMENT_2026-11-28.md)。

- E1节点—群体协同：机制覆盖较广，已区分节点—群体目标、关系权重、消息/观察组织、跨拓扑群体匹配及medoid伪监督；当前重点是实际作用和项目适配，不再无边界增加社区对比变体。
- E2多成员共同学习：仍为高优先缺口。GSC/FOSSIL、N2N/NCLA、PASCAL/ROSEN、STAR及超图/跨域资产代表不同方式，但普通静态属性图中多个真实成员作为共同判别对象且保留节点级真实负的完整GCL证据仍薄。FOSSIL是重要直接参照，但负池范围和评价边界需如实保留。
- E3群体形成与利用：固定/在线硬分配、软成员、可学习中心、重叠/层次群体、跨拓扑匹配和medoid伪监督已有较广覆盖；K独立性、群体间比较及错误分配反馈仍未充分，可先局部整合。
- E4多层次表示：已有节点、邻域、子图、粗图、跨层和多来源任务，但普通节点图上的完整node-subgraph/subgraph-subgraph任务及真实负池/最终读出证据不均，需定向补强。
- E5高阶成员与结构模式：普通图motif/ego结构与超图方法均有入口，但严格直接合规方法不足；暂不单独无边界扩展。
- 多来源表示分工与共同/个体语义、结构角色/等价关系保留为跨专题问题，分别复用F/B资产。

下一项E14-M12定向补强E2与E4；E1/E3开始局部知识整合，E5保持开放。没有新增论文主文档、训练、选题或正式方向综合。


## E14-M12第一轮补充：MGDRL的重叠成员集合学习（2026-11-28）

新增[MGDRL主文档](w005_methods/MGDRL.md)与[第28轮研究报告](W005_E14_M12_R1_MGDRL_OVERLAPPING_SUBGRAPH_LEARNING_2026-11-28.md)。OpenReview ICLR 2026匿名审稿稿完整方法显示：三个解耦视图分别承担transition/readout/embedding职责；局部readout与成员prototype计算模糊成员权重，聚合一阶闭邻域节点表示为ego-subgraph embedding；随后联合node-subgraph与subgraph-subgraph对比。它补充了E2的重叠成员集合整体学习，也补充E4的两种跨粒度任务。预训练不访问标签，视图数K=3；作者使用无监督embedding后训练L2逻辑回归，20个随机划分，验证集只调LR超参数。

**项目边界：** node-subgraph任务中，子图外真实节点作为负对象；subgraph-subgraph任务中，不相交子图作为负对象。但没有独立传统node-node InfoNCE，不能算完全保留项目要求的传统节点级负样本。未找到可确认作者官方代码。论文的重叠子图关系定义与“聚合图邻接等于原图邻接”之间存在数学不一致，Eq6正样本集合与文字定义也需澄清。该方法是高价值近邻机制参照，不是已确认完全合规底座。

E2的机制覆盖因此得到实质补充，但最高优先缺口仍在：普通静态属性图中，多成员整体判别如何与传统node-node真实负共同训练。下一轮继续E2定向补强；完成后再单独转E4。


## E14-M12第二轮补充：E2多成员共同学习方式比较（2026-11-28）

E2现有资产已能形成多种实质不同的学习组织地图：Community-CL以成员分配矩阵列向量作为群体对象，并保留node-level真实负；FOSSIL以子图成员运输匹配并增加节点InfoNCE；MGDRL以重叠ego-subgraph模糊聚合形成整体与成员/整体与整体任务；CueGCL以medoid伪类别提供群体自训练；NCLA/N2N代表逐成员比较和邻域聚合，STAR复用F分支集合表示。它们的对象单位、负样本及项目边界不同，不能统称为group contrast。

项目适配交集仍然不足：Community-CL依赖真实类别数；FOSSIL负池/测试选择有实现边界；MGDRL无独立node-node InfoNCE；CueGCL的K与冻结读出未核。E2不再需要无边界找一般群体论文，已足以形成局部知识地图；尚未找到一个已核实同时满足未知类别数、传统node-node真实负、群体共同判别和冻结线性评价的完整方法。下一项按顺序转E4多层次表示与读出定向补强。详见[E14-M12第二轮报告](W005_E14_M12_R2_E2_MEMBER_OBJECT_COMPARISON_2026-11-28.md)。


## E14-M12第三轮补充：E4多层次表示与读出（2026-11-28）

E4补充MTGCL（2026开放全文）的负样本与读出分析，并新增GLPACO（ESWA2026）摘要级主文档。现有方法呈现不同学习组织：MTGCL全局node-node真实负＋局部非邻接结构负；G-Zoom micro真实节点负、meso/macro腐化负；MGDRL node-subgraph与subgraph-subgraph负样本但无独立node-node InfoNCE；GLPACO局部/全局表示与自适应loss calibration，负池尚未核。MTGCL局部多跳非邻接负可能在同配图上放大假负压力；原文树边定义、局部权重p_i及最终读出有待澄清。GLPACO摘要报告六数据集linear-probe、四个改善，Amazon-Computers低于部分基线；全文、真实负池、K、冻结协议与代码未核。E4机制覆盖足以进入方向内整合，未核缺口如实保留。详见[E14-M12第三轮报告](W005_E14_M12_R3_E4_MULTIGRANULAR_TASKS_2026-11-28.md)。


## E14-M12第三轮补充：E4多层次表示与任务对象（2026-11-28）

E4第一版学习对象地图见[第30轮固定报告](W005_E14_M12_R3_MULTILEVEL_TASKS_AND_READOUT_2026-11-28.md)。本轮重点复用F分支G-Zoom并对照MLGCL、LS-GCL、S3-CL、tree-guided MTGCL、MGDRL等完整资产，区分：node-node、node-neighborhood、node-sampled-subgraph、node-graph summary、local-center/local-subgraph/global-node三角关系、multi-hop node views、node-prototype、subgraph-subgraph。不同方法的负对象并不相同：G-Zoom只有micro使用真实节点负，S3-CL在结构InfoNCE中使用其他真实节点并按伪簇过滤，MLGCL node-level保留真实负而graph-level使用腐化图，tree-guided MTGCL的全局/局部路径都使用真实节点负但局部树边定义存在歧义。层次池化和最终读出尚需下一轮比较，不宣布E4覆盖完成。


## E14-M12第三轮最终状态：E4达到有边界整合条件（2026-11-28）

在原[E14-M12第三轮报告](W005_E14_M12_R3_E4_MULTIGRANULAR_TASKS_2026-11-28.md)基础上，补充[G-Zoom、MLGCL、S3-CL与tree-guided MTGCL任务单位比较](W005_E14_M12_R3_MULTILEVEL_TASKS_AND_READOUT_2026-11-28.md)。本补充不新增研究轮次。

E4现有证据已覆盖node-node、node-neighborhood、node-subgraph、node-graph summary、subgraph-subgraph、多跳node views、node-prototype、局部结构node-node及层次池化等实质不同学习组织。不同方法的真实节点负/腐化负/子图负和最终读出差异已经足以形成方向内部地图。层次池化梯度、跨层任务与最终节点读出仍有不确定性，但应作为统一地图中的开放证据缺口，不再自动触发第四轮无边界搜索。

**当前阶段：** E1–E5已达到有边界的方向内部知识整合条件。下一项进入E方向内部知识整合，形成统一学习过程地图；不构思新方法、不启动训练、不宣称文献穷尽。


## E14-M12第三轮最终状态：E4达到有边界整合条件（2026-11-28）

在原[E14-M12第三轮报告](W005_E14_M12_R3_E4_MULTIGRANULAR_TASKS_2026-11-28.md)基础上，补充[G-Zoom、MLGCL、S3-CL与tree-guided MTGCL任务单位比较](W005_E14_M12_R3_MULTILEVEL_TASKS_AND_READOUT_2026-11-28.md)。本补充不新增研究轮次。

E4现有证据已覆盖node-node、node-neighborhood、node-subgraph、node-graph summary、subgraph-subgraph、多跳node views、node-prototype、局部结构node-node及层次池化等实质不同学习组织。不同方法的真实节点负/腐化负/子图负和最终读出差异已经足以形成方向内部地图。层次池化梯度、跨层任务与最终节点读出仍有不确定性，但应作为统一地图中的开放证据缺口，不再自动触发第四轮无边界搜索。

**当前阶段：** E1–E5已达到有边界的方向内部知识整合条件。下一项进入E方向内部知识整合，形成统一学习过程地图；不构思新方法、不启动训练、不宣称文献穷尽。


## E方向内部整合第一轮（2026-11-28）

已形成[E1–E5统一学习过程地图](W005_E_INTEGRATION_R1_UNIFIED_LEARNING_PROCESS_MAP_2026-11-28.md)。E方向不再按论文目录理解，而是按完整过程整合：输入/关系来源、节点与多层次表示、群体/成员对象、正负关系和比较任务、梯度反馈、最终节点读出。E1–E5为相互交叉的观察入口，不是五个模型模块。与B的负样本候选/困难度/实际参与、F的任务协调/表示职责建立交叉链接。第一版地图已完成，但仍需第二轮用少量完整方法端到端校验对象、负池、反馈和读出，再交回W005总协调。


## E方向内部整合第二轮：完整框架端到端比较（2026-11-28）

已完成[代表性完整框架比较报告](W005_E_INTEGRATION_R2_END_TO_END_FRAMEWORK_COMPARISON_2026-11-28.md)。E方向内部整合不再按E1–E5分别罗列论文，而是比较群体/成员形成、作用位置、正负对象、反馈路径和最终读出。当前E内部整合达到可交回W005总协调的质量；未核论文与项目适配边界仍保留，不宣称文献穷尽或存在完全合规现成方法。下一项与B-S3.1和F最新任务地图交叉整合。


## W005-E阶段3启动：S3.2主题一第一轮（2026-11-28）

已建立[阶段3工作安排](W005_E_STAGE3_INTEGRATION_PLAN_2026-11-28.md)，并完成[主题一第一轮群体形成与成员关系比较](W005_E_S3_2_THEME1_GROUP_FORMATION_AND_MEMBERSHIP_R1_2026-11-28.md)。此前E内部整合R1/R2作为S3.1地图和初步端到端材料复用，不再视为完整阶段3已完成。

本轮将群体形成拆解为关系来源、成员表达、更新方式、梯度反馈和群体粒度/K五个维度；比较固定结构分区、在线表示聚类、可学习中心/软硬成员、medoid伪监督、重叠模糊成员、跨拓扑群体匹配和层次群体。明确固定群体的后续作用不同，在线分组不必然可微，重叠与层次成员不同，真实类别数依赖必须独立审查。当前部分完成；下一轮补成员关系质量/稳定性、K/粒度及其作者证据。无新论文资产、无训练或方法构思。


## W005-E阶段3 S3.2主题一第二轮：成员关系质量、稳定性与群体粒度（2026-11-28）

完成[主题一第二轮固定报告](W005_E_S3_2_THEME1_GROUP_QUALITY_STABILITY_GRANULARITY_R2_2026-11-28.md)，新增部分核查资产[SR-SPG](w005_methods/SR_SPG.md)。本轮区分成员归属、pair关系质量、群体结构强度、代表性、不确定性/置信度、跨视图一致和时间稳定；对照固定分区、在线重分配、跨视图匹配、周期medoid、交替更新及EMA时间平滑。SR-SPG公开摘要/预览明确提出EMA原型引导和时间平滑自训练目标，但全文公式、代码、负池、K及冻结读出未核。NS4GC原文与作者代码定向核查后，确认其学习pairwise node similarity matrix，不是群体成员分配；其目标不含传统node-node InfoNCE，最终K-means评估从Y读取簇数，作为邻近参照。结论：成员归属程度、关系质量、代表性和可靠性不能互相替代；固定稳定不等于正确，跨视图一致不等于时间稳定；K不是粒度的唯一维度。主题一两轮已达到进入主题二的比较质量；不宣称所有证据缺口已解决。


## W005-E阶段3 S3.2主题二第一轮：多个成员共同参与学习（2026-11-28）

已完成[主题二第一轮跨方法比较](W005_E_S3_2_THEME2_MEMBER_COLEARNING_R1_2026-11-28.md)。将多成员学习区分为逐成员比较、先聚合再比较、加权成员整体、集合函数、成员逐个匹配、成员组成向量、群体代表伪监督及结构成员聚合/关系调整。明确这些方式的正负对象、成员差异保留程度、节点级真实负池、梯度路径和最终读出不同，不能统称为多正样本或群体对比。

项目适配边界：GSC只有子图负；FOSSIL保留节点InfoNCE但v2负池限于采样成员并集；MGDRL使用非成员真实节点负但无独立传统node-node InfoNCE；STAR有节点/集合负但下游为少样本集合传输；Community-CL依赖真实类别数；CueGCL负池/K/冻结读出未核；PASCAL保留节点负但motif不是独立比较对象。FOSSIL作者消融也显示复杂匹配并非普遍优于简单池化。下一轮围绕成员差异保留、成员贡献分配和集合内部关系继续比较。


## W005-E阶段3 S3.2主题二第二轮：成员差异、贡献分配与集合内部关系（2026-11-28）

完成[主题二第二轮比较报告](W005_E_S3_2_THEME2_MEMBER_DIFFERENCES_CONTRIBUTION_AND_INTERNAL_RELATIONS_R2_2026-11-28.md)。本轮比较成员特征、成员组成和成员间连接三类信息在不同方法中如何保留；区分均值聚合、逐成员相似度、模糊成员权重、运输匹配、集合求和、代表成员筛选、motif出现次数及局部关系权重。主要认识：GSC/FOSSIL显式比较成员及内部结构；MGDRL/STAR主要比较合成后的整体；NCLA/N2N主要比较中心与成员；Community-CL比较全图成员组成；ROSEN估计局部成员间关系但主要用于中心—邻居正关系调整。

指出重叠集合会让同一节点参与多个训练任务，高连接度节点可能因此拥有更多梯度来源；这是机制推论/待验证风险，不是作者结果。再次强调群体任务必须通过共享编码器影响最终节点表示，群体表示变好不能代替冻结节点分类收益。结合main共同研究基础中的W004成员辅助与自身属性辅助差距很小、W001局部竞争集中损害全局节点区别的历史反例，避免把增加辅助目标直接当作有效贡献。

主题二两轮达到进入主题三的知识整合质量。下一项主题三第一轮，比较群体关系怎样进入节点正样本、真实负候选、负样本权重和实际分母，并与B分支负样本研究交叉对照。


## W005-E阶段3 S3.2主题三第一轮：群体关系怎样改变节点正负样本学习（2026-11-28）

已完成[主题三第一轮跨方法比较](W005_E_S3_2_THEME3_GROUP_RELATIONS_IN_NODE_CONTRAST_R1_2026-11-28.md)。比较CAP、HomoGCL、DPCAC、CSGCL、gCooL、CueGCL、ROSEN、AUAR、Community-CL等E资产，并与B分支GDCL、GRAPE、ProGCL、PNS、NegAmplify/AdNGCL交叉对照。

形成的主要机制区分：
- CAP：群体决定节点正负样本来源；HomoGCL：群体软关系改变邻居正项权重，同时邻居整体不再作为负样本；DPCAC：双分组共同归属只降低部分真实节点负权，仍保留全部跨视图异节点候选，并增加节点—群体任务。
- CSGCL：社区强度给所有候选logit增加偏置，不改变正负身份；gCooL：保留节点身份竞争并增加节点—群体比较；CueGCL：medoid伪监督与聚类对齐，是否过滤同群负样本未核。
- ROSEN：局部成员关系改变邻居正项；AUAR：群体分配先改变消息混合，节点对齐分母仍包含真实节点。
- B交叉：GDCL伪簇过滤负样本；GRAPE关系矩阵分别用于负项屏蔽或正项增加；ProGCL负可靠性加权；PNS负候选和集合选择；NegAmplify/AdNGCL难度分组改变active负集合但不形成独立组损失。

特别明确：难度分组不等于语义群体；真实节点负样本不等于已确认的语义异类节点；候选、实际参与和损失分母是三个不同环节。主题三第一轮达到进入第二轮的基础，但仍需比较群体目标与节点身份目标的相互作用、降权与移除的差别，以及群体关系更新对节点竞争的影响。


## W005-E阶段3 S3.2主题三第二轮：群体关系与节点真实负样本怎样共同作用（2026-11-28）

完成[主题三第二轮比较报告](W005_E_S3_2_THEME3_GROUP_NEGATIVE_INTERACTION_R2_2026-11-28.md)。本轮聚焦DPCAC、GDCL、gCooL、HomoGCL和GRAPE，复用CAP等已有机制作为边界参照。

主要结论：
- DPCAC保留真实节点负样本，对两种分组共同认定同群的节点降低权重；直接群体目标早期退场，群体关系对负权的影响继续。
- GDCL按伪群体过滤同群负候选，但不把这些节点自动变成正样本；公开代码K和检查点选择依赖真实标签，且有正样本构造问题。
- gCooL保留节点身份真实负样本并增加节点—群体中心任务；同群节点仍可能在节点任务中作为负样本。作者消融支持联合任务，但类别数和评价协议有边界。
- HomoGCL排除图邻居，而不是所有同群节点；同群非邻居仍可能作为负样本。邻居正项由软群体关系加权，代码的跨视图身份负项存在索引疑点。
- GRAPE关系矩阵的mask与positive是两种不同用法，论文与公开代码实现存在差异。
- 降低负权、移除负样本、增加正样本和增加群体中心目标是不同的训练作用，不得统称为“假负过滤”。
- W004成员辅助相对自身属性辅助差距很小，W001局部困难负集中曾损害全局节点区别；不默认群体约束越强越好。

主题三两轮达到进入主题四的知识整合质量。下一项主题四第一轮，研究不同粒度表示和任务如何共同塑造节点表示。


## W005-E阶段3 S3.2主题四第一轮：不同层次的表示和学习任务怎样共同塑造节点表示（2026-11-28）

完成[主题四第一轮比较报告](W005_E_S3_2_THEME4_MULTIGRANULAR_TASKS_AND_NODE_READOUT_R1_2026-11-28.md)。复用E分支S3-CL、MLGCL、MTGCL、LS-GCL、LCN、Str-GCL、HCL、HPoolGCL、Mazi、MGDRL、GSC/FOSSIL等方法，以及F分支G-Zoom、STAR等主文档和历史GL-GCL报告。

主要学习组织地图：
- **node-node＋node-neighborhood＋node-sampled-subgraph：** G-Zoom，只有micro使用真实节点负，meso/macro使用腐化表示。
- **node-node＋graph-graph：** MLGCL，节点任务用真实节点负，图任务用腐化图摘要；最终读节点编码器表示。
- **global node-node＋local structure node-node：** MTGCL，两项都用真实节点负；局部树边与读出仍有疑点。
- **node-subgraph center/subgraph summary/global node配对：** LS-GCL三种配对；真实节点负只明确出现在其中一项，公式方向与读出待核；GL-GCL仅预览级。
- **不同传播范围＋原型：** S3-CL，真实节点负按不同伪原型筛选，另有node-prototype语义任务。
- **不同GNN层：** LCN，同节点浅/深层为正、其他真实节点为负，最终读取最深层。
- **池化层次：** HCL逐层node-graph summary并使用腐化负；HPoolGCL粗层使用累计舍弃的真实节点作为负，但缺完整传统node-node实例任务，池化评分梯度和评价有边界。
- **辅助表示分支：** Str-GCL保留主节点InfoNCE及真实负，规则分支训练后舍弃，主表示通过共享编码器受影响。
- **非GCL邻近参考：** Mazi的嵌套社区树与节点表示交替更新，但使用Skip-gram负采样，不作为本项目GCL直接方法。

本轮纠正几个容易混淆的说法：全图节点向量不等于整图池化向量；采样子图摘要不等于整图摘要；不同GNN层、传播范围、池化图层次和局部群体不是同一种“多尺度”；一个任务保留真实节点负不代表其他粒度任务也保留。下一轮定向核对梯度路径、最终读出和作者消融，不扩大普通多尺度论文池。


## W005-E阶段3 S3.2主题四第二轮：梯度路径、最终读出与作者消融（2026-11-28）

完成[主题四第二轮固定报告](W005_E_S3_2_THEME4_GRADIENT_READOUT_ABLATION_R2_2026-11-28.md)，对G-Zoom、MLGCL、LCN、S3-CL、MTGCL、HCL、HPoolGCL、Str-GCL开展定向机制核查。

关键结论：
- G-Zoom的邻域/子图摘要损失可经成员聚合更新节点编码器，但真实节点负只在micro任务中出现。
- MLGCL的图级损失经mean pooling影响节点表示，最终只读节点编码器输出；节点/图任务联合有作者消融依据，但feature-kNN视图同时改变。
- LCN浅层—深层及输入—浅层任务共同更新同一编码链，最终读最深层；作者结果显示PubMed cross-only高于完整模型。
- S3-CL原型推断停止梯度，但语义目标直接更新节点表示；公开main脚本与论文机制不对应。
- MTGCL两项节点任务共同更新共享编码器，但树边和最终读出未核；PubMed去tree-view反而更好。
- HCL逐层node-summary任务使用腐化负；HPoolGCL最细层没有传统负分母、粗层负为累计舍弃节点，池化评分梯度和test选epoch有边界。
- Str-GCL规则辅助分支不进入最终读出，但整体匹配损失两端可微，能影响主编码器；规则自身损失独立增量小。

本轮强调：辅助分支不进入最终读出不等于没有影响；多任务联合不等于天然互补；必须核对真实梯度、最终读出及消融是否同时改变其他组件。主题四两轮完成，下一项S3.3作者实验与Suitable历史证据整合。


## W005-E阶段3 S3.3第一轮：作者实验与Suitable历史证据对照（2026-11-28）

完成[S3.3第一轮报告](W005_E_S3_3_AUTHOR_AND_SUITABLE_EVIDENCE_MAP_R1_2026-11-28.md)，综合四主题作者消融及Suitable experiment_phenomena、W001、W001负集合、W003、W004历史记录。

关键判断：
- 作者结果支持多种群体/成员/多粒度机制存在研究先例，但监督微调、少样本、真实类别数、腐化负、子图负、测试选优、代码差异和最终读出等限制必须逐项保留。
- Suitable中H/Z和上下文正目标有项目正面证据；W001成员关系在原配方有小幅线索但强GRACE上退步；W001负集合简单方法有小幅收益但复杂覆盖不占优；W003条件鲁棒不优于匹配统一鲁棒；W004成员辅助相对自身属性辅助只有0.0864个百分点，CiteSeer迁移低于GRACE H。
- 不能将作者完整模型提升归因于单一模块；不能把额外辅助任务、群体关系变化或多粒度任务数量当作独立贡献。
- 历史Cora测试曾参与开发，训练/续训条件数不是独立编码器种子数；不同作者协议不能横向排名。

S3.3第一轮完成，第二轮将对作者消融归因和Suitable历史结果进行逐项映射，保留正面与反例的适用范围。


## W005-E阶段3 S3.4：方向整体综合与发展入口（2026-11-28）

完成[E方向阶段3整体综合报告](W005_E_STAGE3_SYNTHESIS_2026-11-28.md)。综合S3.1、S3.2四主题八轮比较、S3.3作者实验与Suitable历史证据两轮整合。

E方向的中心不是社区检测或增加群体loss，而是群体、成员和不同层次信息如何进入节点级GCL完整学习过程，并最终改变冻结节点表示。四主题分别是群体形成、成员共同学习、群体关系进入节点对比、多粒度表示与任务。

形成四个有证据的发展入口：群体关系参与节点真实负样本竞争；节点身份区别与群体共同信息共同学习；成员集合内部关系与节点表示共同学习；多粒度任务共同塑造冻结节点表示。群体形成与更新作为贯穿各入口的关系来源/反馈机制。

关键结论：群体关系来源、实际使用位置、正负样本作用、任务梯度和最终读出必须分开；真实节点负、原型负、子图负、腐化负和池化舍弃节点负不能互换；作者完整模型增益不等于单个机制独立贡献；Suitable历史存在成员辅助收益接近自身属性辅助、局部负集中受损、条件q不优于统一鲁棒、复杂负集合不优于简单质量/多样性等反例。

E方向阶段3完成，尚未确定正式选题或启动训练；下一项交W005总协调，与B/F最新证据汇合。
