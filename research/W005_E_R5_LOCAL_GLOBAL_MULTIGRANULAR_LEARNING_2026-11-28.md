# W005-E R5 — 节点、局部群体与更大范围结构的联合学习
2026-11-28。W005总体路线A部分。依据R4后用户反馈，继续拓展关联成熟方法，暂不进行正式E方向内综合。恢复E STATE、main AGENTS、W005总体路线及方法资产规范、B/E/F最新方法索引和历史LS-GCL/GL-GCL研究。未授权新训练/正式选题。

> **当前GCL术语说明（2026-11-29）：** 本报告保留当轮研究记录。涉及节点级跨视图同一实例匹配时，当前统一称“节点实例对比”；“其他真实节点负样本”不表示已知语义异类。多视图、多尺度、多粒度和层次化按具体对象与结构分别理解，统一规则见[GCL术语与研究内容全面复审](W005_E_GCL_TERMINOLOGY_AND_CONTENT_AUDIT_2026-11-29.md)。

## 1. 本轮实际研究范围
定向检索节点—邻域、子图—全图、多拓扑及跨粒度GCL，选择经典SUBG-CON、直接相关LS-GCL及近期MCGRL三种实质关联组织。N2N保留后续入口，未假称完成负样本期刊版核查。优先普通属性图节点分类；邻近方法另标任务边界。已建三篇方法主文档：
- [SUBG-CON](w005_methods/SUBG_CON.md)（[固定fb2ccdd](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/fb2ccdd4651aed347ba388fe2915d9fb99347514/research/w005_methods/SUBG_CON.md)）：[原文](https://arxiv.org/pdf/2009.10273)§III–IV、Fig2、Eq1–2、Alg1、Table IV–V、PDF截图索引3/4/5/7；[代码@8b66f25](https://github.com/yzjiao/Subg-Con/tree/8b66f2527bf565f1f7b65d0fea54cb02661e153b)Planetoid完整路径静态核查。缺传统真实节点负，邻近资产。
- [LS-GCL](w005_methods/LS_GCL.md)（[固定79036db](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/79036db3a537a73789627c2064c7cb22a3a87737/research/w005_methods/LS_GCL.md)）：恢复[旧GL-GCL及LS-GCL研究§6](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/PHASE3_A_GLGCL_MECHANISM_REVIEW_2026-11-26.md)，补核[arXiv v1](https://arxiv.org/pdf/2308.03271)§2–4、截图6/7/15、[正式版预览](https://www.sciencedirect.com/science/article/abs/pii/S089360802300744X)，作者声明仓库再次404。v1核心机制已核；正式全文/代码/读出与实际训练方向仍待核。
- [MCGRL](w005_methods/MCGRL.md)（[固定ae31f55](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/ae31f55f0879f6de47d0775e5a6b66e095be944f/research/w005_methods/MCGRL.md)）：新核[2026正式PDF](https://files.sciengine.com/pdfs/1674-733X/F6C03DD2381C499DBBD5A88D4B115304.pdf)§3 Eq1–16/Fig1–2及§4 Tables2–3、Fig3–6、截图2–5/7–8。正文核心机制明确保留节点负、同时直接使用真实类别数定K；官方代码未找到，附录入口未取得，最终聚合与冻结/选参细节待核。
三者不都可作为本项目完整合规方法，区分原文、实际代码、作者实验及分析；没有重跑或新实验。

## 2. 实质关联：群体作为学习对象、节点的另一种观察或形成表示的结构
| 方法 | 不同对象如何产生 | 实际任务及真实节点负 | 最终读出 |
|---|---|---|---|
| SUBG-CON | 每节点固定PPR排序子图，局部编码的中心及成员均值 | 中心与自身摘要匹配，其他中心摘要为负；公开代码以摘要固定比较中心的margin ranking，不是传统节点身份负 | 各自子图中心H，冻结LR |
| LS-GCL | 原图编码节点g_i、子图中心l_i、子图摘要s_i，同一共享编码器 | 三种对象两两margin任务，l_i/g_j含真实异节点负，其他两项摘要负；v1符号疑点 | 最终选择/聚合未核，论文fine-tune embeddings表述，冻结不确认 |
| MCGRL | 不同拓扑整图H→各自在线聚类及局部图→Htilde→融合Z；另有EMA全局目标 | MP1融合对EMA全局目标，MP2同/跨拓扑真实节点任务，SIoU以成员重叠匹配不同拓扑群体（其他群体竞争） | 聚合各拓扑多粒度节点表示，线性分类；精确聚合/冻结待核 |
三者有研究上的机制联系，不称MCGRL直接继承LS-GCL。SUBG-CON→LS-GCL是有原文比较依据的相关方法发展：从区域中心—摘要任务扩展到完整原图中的节点表示及三种配对。MCGRL提供另一种组织：群体不仅提供摘要对比对象，还参与产生新的逐节点局部表示，再与全局表示形成实际对比表示。既不是所有成员直接平均后读出，也不是简单另加群体loss。

以A为中心，PPR得到包含B/C/D的子图。SUBG-CON让A匹配该子图摘要，而不是把B/C/D分别当普通正节点；LS-GCL在此基础上让A的局部和全图表示也相互识别，并让全图A与区域摘要比较。MCGRL中不同拓扑可分别产生{A,B,C,D}和{A,B,E}，成员重叠可以为整个群体建立对应，而原节点A仍对其他真实节点竞争。最后一个例子是机制示意，不是论文实测。群体匹配并不保证真实类别正确，同一节点的成员关系用于局部表示、群体目标和节点实例对比任务是不同职责。

## 3. 本轮新核查和证据
SUBG-CON实际PPR代码有限步迭代、度归一排序及固定缓存；实际GCN无论文小图skip，margin=.5区别论文.75；原文符号方向存疑，实际MarginRankingLoss按正确方向，随机排列可能固定点。代码固定摘要比较中心，与论文文字固定中心比较摘要有所不同，均不是传统真实节点级负。作者Table V各loss重新调参，margin优于logistic/BPR（Cora83.5/82.4/81.7、CiteSeer73.2/72.2/72.0、PubMed81.0/79.8/79.9），不能当严格固定其他参数因果证据。代码根据val选择及停止，同时打印独立max test；不能夸大为必然test停止。
LS-GCL v1 Eq8–10正负差符号确实反常，未获真实实现，不据此宣称作者实验错误，也不自动按SUBG-CON代码替代。Table5三图PPR构造比K-hop/随机游走好，Fig4三任务优于单项L_NG/L_NS；没有逐项消融。正式版六图与v1五图区分。无真实类别数输入迹象但严格读出仍待核。
MCGRL Eq6–9按IoU最大匹配另一拓扑簇，群体摘要来自online全局H而非最终融合Z；群体匹配可能多对一，非严格一致双向分配。Eq7 dist变换未定义清楚，若用原始距离优化方向有疑点，未核作者实现。MP1/MP2分别保留实际异节点目标负、同与跨拓扑真实异节点负，MP2是两个分母而非合并分母。真实类数直接参与预训练K-means（§4.2）；论文线性分类、20重复不等于20独立encoder seed或严格盲测。作者Table3去SGNN/SIoU→仅去SIoU→完整 Cora83.5/83.8/84.6、CiteSeer74.1/74.6/75.2、PubMed81.4/81.8/82.5。支持作者完整配方中的群体目标及局部表示组织，但依赖真实类数且无同容量/无标签粒度对照，不能直接认定项目收益。不同方法作者协议不可横向分数排名。

## 4. 继续扩展的研究线索（不是新增精读数量）
本轮除三篇核心研究外，沿原论文引用、题名及多尺度/跨粒度研究检索，补充以下可追溯线索；部分已在历史索引/STATE，标明新核层级而非全算新论文：
| 论文及出处 | 下一步研究价值及证据层级 |
|---|---|
| [N2N CVPR2022](https://openaccess.thecvf.com/content/CVPR2022/html/Dong_Node_Representation_Learning_in_Graph_via_Node-to-Neighbourhood_Mutual_Information_Maximization_CVPR_2022_paper.html) / [TPAMI2024](https://doi.org/10.1109/TPAMI.2024.3358541) | 历史机制已核，重核题录/摘要；区分TAPS-1、多个邻居聚合、传统负样本版及NF-N2N，期刊完整版与读出/类数代码待补；与本轮三者有关但未精读新版本。 |
| [Multi-Scale Self-Supervised Graph Contrastive Learning With Injective Node Augmentation, TKDE2024](https://doi.org/10.1109/TKDE.2023.3278463) | 历史线索本轮复核正式摘要；三粒度任务（节点、图、子图）可能具有真实相关性，全文/具体负/读出仍待核；不以注入增强本身为主。 |
| [GL-GCL, Physica A2025](https://doi.org/10.1016/j.physa.2025.130685) / [SLGGCL, EAAI2025](https://doi.org/10.1016/j.engappai.2025.110203) | 历史线索；本轮核出版预览：前者两图层及四类对比对象，后者局部子图与全局扩散图；未取得完整目标和评价，不猜负样本/公式。 |
| [MHVGCL, Applied Soft Computing2025](https://doi.org/10.1016/j.asoc.2025.112783) | 历史线索本轮核摘要，多跳视图和多跳损失；偏增强/传播，按真实任务价值选择，非新精读。 |
| [SR-CLIB, Applied Soft Computing2026](https://doi.org/10.1016/j.asoc.2026.115148) | 本轮发现的近期线索；出版摘要多层跨视图、全局及未采样子图、信息瓶颈，具体任务类型/传统节点负/线性读出待核；不以复杂IB为默认。 |
| [Multi-grained contrastive-learning driven MLPs for node classification, Scientific Reports2025](https://doi.org/10.1038/s41598-025-19189-y) | 本轮题录线索，正文访问受限；可能关联多粒度任务，监督性质和真实负待核，不直接归作无监督。 |
| [MLG-CPC, IJCAI2023](https://www.ijcai.org/proceedings/2023/513) | MCGRL原文相关工作引用；特征、原型、聚类三个空间分别学习，作者主任务为图聚类，邻近思想。后续E4可与S3-CL/LCN等比较但需核任务边界。 |
| [GBGCL, TPAMI2026](https://doi.org/10.1109/TPAMI.2026.3720194) | 历史异构图线索，本轮核最新正式题录/摘要，多粒度粒球群体和组间关系；异构图专用，不直接当普通同配图证据。 |
补充检索也见MDGCL (2024, DOI 10.1007/s11063-024-11672-3) 主要以扩散视图保持节点级对比、MSCH (2026, DOI 10.1016/j.asoc.2026.114758) 主要属性图聚类、MSSGCL (arXiv:2403.02719) 主要图级分类。根据任务/用户兴趣保留为较外围参照，不将其纳入已实核完整节点级资产。题录线索不批量创建空文件。

## 5. 关联认识及后续可发展空间（局部比较，不是E方向正式综合）
- 群体共同学习不一定需要互斥全图聚类：区域子图与中心节点存在多层关系，与R2集合匹配、STAR重叠集合有联系；不同中心群体可能高度重叠，普通全部群体负并非唯一组织。SUBG-CON的margin是成熟替代，而不是要重启旧困难负变体。
- 需要明确群体在训练中的作用位置：辅助目标（中心—摘要）、提供另一种个体观察（局部中心）、参与形成最终节点表示（局部结构融合）、跨不同观察的对应群体对比。MCGRL与DPCAC共同使用多个群体划分但作用不等价；与DCMSL同一固定分组跨视图的群体任务也有实质差别。不能从某一先例覆盖就否定其他学习方式。
- 历史H/Z直接任务及同配方H关系正目标匹配10seed +0.4746pp(Cora)，W001局部负集中反例、W004自身属性辅助与成员逐对差异很小且跨图不足，仍是解释边界（见main共同基础；本轮未重查原始结果）。将已有真正有效机制保留于完整学习框架，后续研究实际学习职责和最终读出，不默认更多层次/更多损失/更大读出就有效。未定新候选。

## 6. 质量与下一项
本轮R5实际完成非社区局部/全图组织的关联研究，增加3个可复用方法主文档，其中LS-GCL是旧核查复用及补正，SUBG-CON为完整原文/代码新核，MCGRL为近期正式原文新核（实现缺失）。拓展线索另记，不等同精读完成。未覆盖N2N期刊完整版本、TKDE多尺度注入、其他层次/编码层学习；未穷尽重要方法。R5后保持用户明确的继续扩展要求，不能因5轮或12份主文档直接转正式综合。
**下一项R6：进一步研究多尺度/层次结构与成员关系如何组织完整节点级学习。** 优先恢复历史MTGCL及结构熵编码树、HPoolGCL证据，沿真实论文及关联方法寻找2023–2026近邻；选有证据且实质不同的少量方法深入，核实际层次结构是固定/在线、节点与群体/跨层对象、传统真实节点负、最终表示与作者消融。原方法缺真实节点负或以传播/增强为主，仅在学习思想确有价值时作邻近参考，不重新开启D001。保留N2N负样本版/TKDE多尺度及跨层LCN/ASP、多对象、E5等未完入口；不把R6设为最后一轮。正式方向内综合由用户判断。仅更新E分支、无新实验或选题。
