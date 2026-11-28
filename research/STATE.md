# Current Research State — W005-B 负样本学习

> 2026-11-28，W005子工作，已完成3轮实质关联研究及初步阶段综合；R3后用户反馈覆盖不足，重新开放关联研究，下一项B-R4。从W005共同快照50fb6de6d738c8fcf6787e6767039d5c2f78202c建立；继承的W005 R1–R4为历史成果，不计本子工作。无训练授权、未正式选题。

## 研究定位及恢复入口
- [W005整体研究路线](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/W005_RESEARCH_ROADMAP.md) 与 [总协调STATE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/STATE.md)：总过程、并行/汇合、用户判断及其他子工作。
- [main共同指导](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/AGENTS.md)、[共同研究基础](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/SHARED_METHOD_DEVELOPMENT.md)、[任务定义](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/RESEARCH_TOPIC.md) 始终读最新。
- 本入口：假负识别与利用、有效困难负、多负对象竞争及参与组织。可独立或交叉，不将负学习强制转化为群体学习，不预设底座。始终服务真实同配属性图的完整无监督节点级GCL、真实节点负样本和冻结线性分类；训练不用真实标签/类别数。

## 单篇方法研究资产（2026-11-28，当前生效）
用户确认三个子工作同步采用[W005共同方法资产规范](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/W005_METHOD_ASSET_GUIDE.md)。恢复任务时先读[本分支单篇方法目录](w005_methods/README.md)及总指南的其他子分支最新目录；重要相关论文维护一份主文档，已存在则复用，证据缺口按研究价值补核。开展下一项关联研究时同步积累/修订单篇文档，关联报告引用主文档并比较完整学习方式；每轮更新目录、STATE、LOG。其他分支资产的新证据按归属提交待整合，不并发改写对方文件。
已整理首轮资产：[固定目录](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/3dee571bfea6cb308522f54b7bd98530529a0aa1/research/w005_methods/README.md)，ProGCL、Node Similarity、AUGCL、GRAPE、NML-GCL（5篇）。本次复用首轮及既有原文/代码记录，保留未核部分，不新增文献研究轮次、训练或选题；本次组织调整不改变研究轮次。不是要求先整理全库再开始研究。
第二轮已新增PNS、NegAmplify独立文档并登记[AdNGCL v2历史完整主文档](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/7943c98e6b2883c64dff2f4187be8ca58832d9aa/research/PHASE3_B_ADNGCL_V2_MECHANISM_REVIEW_2026-11-26.md)，现本目录有8个核心论文入口（7份本分支文件、1份共享既有专篇）。具体证据范围见索引及报告。
第三轮新增M-Mix、ID-MixGCL、HNGCL独立主文档，登记共享DropMix主文档并复用ProGCL。当前12个方法入口（本分支10份，共享2份，含DropMix邻近方法），证据状态不同，不将代码核查等同复现，不将邻近任务当合规实现。

## 当前部分及关联组进度
总体路线第一部分A：分方向深入理解相互关联的成熟方法。已有main共同基础、W001负关系/负集合实验、W003/W004负样本研究、W005 R1/R3。轻量地图见[R1报告](W005_B_R1_NEGATIVE_SUITABILITY_HARDNESS_UTILIZATION_2026-11-28.md) §1。
- 第一组（负关系适合性、困难程度及实际利用）：已完成首轮关联研究，见下节。其内部若干实现/原文仍可按方法发展需要补核。
- 第二组（多负对象竞争与集合组织）：已完成首轮关联研究，PNS、NegAmplify、AdNGCL v2为主组；E2Neg仅作节点角色参照。
- 第三组（负对象构造及实际学习作用）：已完成关联研究。ProGCL、M-Mix、ID-MixGCL、HNGCL及DropMix邻近实现覆盖附加负、改变query/身份目标、替换负与可学习负对象的不同组织；非全部成熟方法穷尽。
- B方向前三组成果可供部分汇合，但经用户反馈及覆盖复核，尚未达到整体充分展开的判断；恢复更多实质相关学习方式组，不默认进入总体整合或方法选择。

## 第1轮成果与质量（2026-11-28）
[详细报告（固定提交）](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/4819ef29015c0f2407ccb4c31e794acf03d2b6d2/research/W005_B_R1_NEGATIVE_SUITABILITY_HARDNESS_UTILIZATION_2026-11-28.md)
- 继承ProGCL、Node Similarity既有原文/实现记录；新核AUGCL v2完整方法及节点结果与图级公开代码边界、GRAPE官方四文件、NML-GCL正式PDF方法/算法/消融。三种新增理解是关系划分的不确定性困难权、潜在关系的正负角色利用、可学习负度量与编码器的交替优化。不是三种分数拼接或统一群体任务。
- 具体更正：GRAPE代码mask为软关系减负作用，weight增加同视图正项同时保留原负项；分母跨视图正分数存在重复计入边界；不把其默认当标准GRACE二值mask。AUGCL公开代码是GraphCL图级，不用作GCA节点实现认证。NML正式Table1支持负度量学习，但M参数冻结不必然意味着m对输入detach；源代码未核。
- 联结Suitable实际反例：W001同一可靠性估计转硬top在不同配方会产生不同曝光与效果，强配方seed0随机83.9630、质量81.8148（开发验证）；W003统一q冻结测试85.3429、条件85.3167（3编码器seed、锁定后测试），提示成熟普通学习已能处理部分困难关系。两者不否定宽泛负学习或作者软权。
- 研究增量：关系是否适合作为负、当前困难度、实际竞争作用和反馈是不同层次；对固定权的真实负梯度由权×指数相似度/总分母决定，权与学习作用不可混同。独立可发展入口为适合性/困难性与学习责任、同一关系不同角色利用、负度量与编码器协同，保留多负组织。没有新候选定稿、实验或分类提升结论。
- 目标达成：本轮地图与第一组关联研究达到可接续程度；对完整机制的理解有实质增量，非仅罗列。GRAPE原文403、原作者消融未新核；AUGCL节点级代码未找到，Node Similarity正式实现/读出、NML源码/补充协议仍有缺口；近期近邻未穷尽。总体方向覆盖未完成，不标记方向内综合完成。

## 第2轮成果与质量（2026-11-28）
[完整关联报告（固定提交）](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/d149f697879e6ed2cd7cbbf927ff2174d6fc5b2d/research/W005_B_R2_NEGATIVE_SET_ORGANIZATION_2026-11-28.md)
- 核PNS正式ECML PKDD 2021身份和公开稿§3–5/消融，子图GCN+mean/max读出、拟合S+与实际同ID正分子、DPP核/距离索引不完整。不是普通GRACE全图节点读出，未取得代码。
- 复核NegAmplify arXiv v1与固定6647e2ad主源码，论文难度分层采样/同跨视图负、公开代码确定性排序区间/仅跨视图负/正对角可能漏计/4pp日程与test选择差异；并非首次发现全部历史代码问题。AdNGCL无版本号PDF正文确认为v2，复核方法与TableIII/IV，截图服务部分错返v1不作v2证据；复用已有完整专篇，代码/S1未获。
- 实质研究增量：同轮负间多样性、不同困难度覆盖和跨轮身份多样性不同；候选池与实际参与、anchor/key/message source区别；负样本数量不等于实际负竞争贡献，计数增加会机械改变loss及旧负梯度。AdNGCL去组内刷新平均下降.21pp、去门控.13pp，不能证明唯一贡献；同预算身份轨迹与实际训练作用值得继续研究。
- 直接联系Suitable W001 R25反例：同K64/背景32/候选256三seed开发验证随机82.7654、质量83.0000、简单多样性83.0864、facility82.9012；DPP仅seed0不利，不是PNS复现。已有复杂选择未证稳定额外增益，但不否定多负学习。保留多种负关系互补比较、训练中身份参与组织及角色/任务配合三种发展入口。
- 质量：第二组达到可接续程度，两篇新增主文档、一篇历史主文档共享登记。PNS精确核/预算/推理与评价、NegAmplify正式版对应及AdNGCL实现缺口保留；未覆盖所有相关新论文，未训练或正式选择方案。B方向总体尚未完成，待第三组后阶段检查。

## 第3轮成果与质量（2026-11-28）
[关联研究固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/37ce5242f1af24f89cecb56b7b26afe410d86e78/research/W005_B_R3_NEGATIVE_OBJECT_CONSTRUCTION_2026-11-28.md)；[阶段综合固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/7a19d99003df402287f0201368626ef5f4ae8115/research/W005_B_PHASE_SYNTHESIS_2026-11-28.md)。
- 恢复main、W005历史混合方法及B/E/F资产目录。补核M-Mix作者论文与固定f853f484节点实现、ID-MixGCL v2正文及评价、HNGCL正式题录/摘要与固定f335acbb源码；复用ProGCL主文档和DropMix历史完整主文档，不重复建档。
- 实质研究增量：附加困难负、混合query与硬/软身份、实际表示改变、学习生成负库是不同训练职责；M-Mix公开节点代码的局部注意力/扩散双路与论文Eq9负分区不同，最终读出h1+h2且局部混合保留；ID-MixGCL同步修改混合对象和身份目标；HNGCL生成共享负库C^T Z1并交替训练，不是逐anchor生成，冻结ADNet参数亦不使在线Z1无梯度。DropMix实际节点—图摘要BCE只作邻近证据。
- 证据缺口：M-Mix公开目录数据加载依赖及论文/代码一致性，ID-MixGCL源码和严格冻结协议，HNGCL正式全文403/原作者消融、配置及测试选择边界；近期反事实近邻仅作线索。未运行代码、复现实验或穷尽新论文。
- 完成第三组研究和阶段检查。既有W001/R25、W003、W004以及历史W005的真实反例纳入综合；没有新训练、新候选定稿或正式选题。

## R3后覆盖复核与当前有效判断（2026-11-28）
用户指出仍有许多相关论文未充分研究。已重新核对历史索引、B综合及关联报告、E/F目录，定向检索相关论文。详见[覆盖复核与研究范围重新开放](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/713b9e7d55e21f969fc52de0696326dd1a710903/research/W005_B_COVERAGE_REASSESSMENT_2026-11-28.md)。前次三轮总结作为部分成果保留，撤回“现阶段默认进入总体整合”的建议；原A/B/C发展入口仍开放，但不预设优先选题。本次不增加实质关联研究轮次，不声称新增全文核查。
真实遗漏包括FD4GCL、LocWGCL、CGDS、PMGCL、IFL-GCL、AdaS、SGCL、CaliGCL、UGCL、PUGCL、NeRS、E2Neg、GRAIL、B2-Sampling、GraphTP、WLGCL等。部分已有历史原文/代码核查但没有系统纳入本阶段，部分仍是摘要/片段或访问受限；DPCAC等与E/F共享，不重复建档。具体证据状态、原文入口、任务边界和候选关联组见覆盖复核。近邻HiTCo/DCGCL/CCGC等按实际比较角色补核；不因上一组已经研究混合就忽略非混合方式，也不把图级/聚类/半监督当合规节点预训练。

## 下一项具体任务 — B入口第四轮（可自主接续）
**目的：** 从重要遗漏中先研究潜在假负样本和不确定负关系的实际学习角色，理解已有成熟方式如何减少错误排斥、转正、暂缓或动态调整真实节点关系，为什么与原任务协作。
**实施：** 按[覆盖复核](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/713b9e7d55e21f969fc52de0696326dd1a710903/research/W005_B_COVERAGE_REASSESSMENT_2026-11-28.md)恢复FD4GCL、LocWGCL、CGDS、PMGCL/IFL等历史证据，选择具有实质差异的相关完整方法，补关键原文和必要代码，缺失时明确并选可核实近邻。利用GRAPE、Node Similarity、ProGCL等已有主文档，必要时引用F的RELGCL；避免重复全文、单纯正样本挖掘和重启传播—对比冲突路线。记录完整表示形成、实际真实负和正/负/不确定职责、目标与更新、最终冻结读出、作者证据及发展空间。同步建立/完善重要单篇文档和关联比较。
**后续保留入口：** 不同负学习目标及困难响应/去偏平滑（AdaS、SGCL、CaliGCL、UGCL、PUGCL、NeRS等）；多负关系平衡、区域与参与（E2Neg、GRAIL、B2-Sampling、GraphTP、共享DPCAC/DCMSL等）；关系依据及训练状态反馈和非混合构造（WLGCL、HiTCo/DCGCL等）。按实际关联选择并多轮推进，不固定论文数量和轮次，不机械重建全库。阶段质量以实质不同学习方式覆盖、可靠完整机制及关联理解为准，而非三组完成或主文档数量；可随真实证据扩展。部分成果可共享，用户仍可提前选择方法发展。无新训练、正式选题授权。

## 待总体整合/共享成果
未整合：R1固定证据 [报告提交4819ef29](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/4819ef29015c0f2407ccb4c31e794acf03d2b6d2/research/W005_B_R1_NEGATIVE_SUITABILITY_HARDNESS_UTILIZATION_2026-11-28.md) §3.3–3.5、§4–6。GRAPE实际两种角色学习及软mask纠正、AUGCL图级/节点边界、NML学习反馈和适合性/困难性/实际作用的统一认识可供E/F与其他W调用。总协调按实际读取版本核实后写入共同知识；本轮仅写B分支，不并发修改main或W005总分支，不改Suitable。

未整合：R2 [固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/d149f697879e6ed2cd7cbbf927ff2174d6fc5b2d/research/W005_B_R2_NEGATIVE_SET_ORGANIZATION_2026-11-28.md) §2–5，PNS的真实子图表示及集合多样性、NegAmplify的论文/实现差异、AdNGCL v2候选容量与实际参与/固定预算组内刷新、三种多样性及实际负梯度的区别。共享主文档AdNGCL位于历史整合分支，B仅登记，不修改其他分支；总协调按证据版本吸收。

未整合：R3 [固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/37ce5242f1af24f89cecb56b7b26afe410d86e78/research/W005_B_R3_NEGATIVE_OBJECT_CONSTRUCTION_2026-11-28.md) 及[三轮阶段综合](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/7a19d99003df402287f0201368626ef5f4ae8115/research/W005_B_PHASE_SYNTHESIS_2026-11-28.md)。M-Mix论文与节点实现区别、ID-MixGCL混合身份、HNGCL共享生成库和梯度/交替更新边界、DropMix邻近任务，以及三组间相互联系、W001/W003/W004反例与三个可发展入口。B前三组可作为部分成果，待W005总协调按最新覆盖复核读取并结合E/F研究吸收；本轮未写main、总分支、E/F或Suitable，不代替用户选择。

未整合：R3后[覆盖复核](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/713b9e7d55e21f969fc52de0696326dd1a710903/research/W005_B_COVERAGE_REASSESSMENT_2026-11-28.md)，当前B研究重新开放，前三组不是整体充分覆盖；总协调应读取本节最新判断，不沿用旧的默认收束建议。
