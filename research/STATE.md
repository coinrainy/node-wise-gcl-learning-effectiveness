# Current Research State — W005-B 负样本学习

> 2026-11-28，W005子工作，已完成16轮实质关联研究（R3初步综合后重新开放；第14轮为B10-F3，第15轮补充训练动态负样本调整，第16轮补充不同负比较任务协同）。已进入阶段3“方向内部知识整合”；B-S3.1统一学习过程地图已完成，主题一、主题二、主题三均已阶段性收束；主题四已完成三轮比较，当前进入第四轮。第一轮比较GraphACL（NeurIPS2023）、gCooL、GraphECL、LCN、DNGCL、HCHSM、RELGCL、ArieL、SP-AGCL及R16已有SUGRL/C2F/NCLA，区分独立目标共享表示、共同分母、多视图复用同类目标、同一负集合多参照和替代目标。第二轮形成目标—表示—梯度作用矩阵，明确共同分母与独立loss、stop-gradient/EMA、共享编码器梯度累积及节点角色变化。第三轮核查作者消融、代码日程和最终读出；gCooL、GraphECL、SUGRL、C2F、NCLA等有特定协议下组合收益，LCN呈数据集差异；ArieL信息正则数据集依赖，SP-AGCL多视图收益主要在结构攻击场景；DNGCL/HCHSM为邻近腐化负任务。第三轮报告已补充LCN、SUGRL、C2F、NCLA、DNGCL、HCHSM、ArieL、SP-AGCL精确表格/证据边界，并更新DNGCL/HCHSM/ArieL/SP-AGCL单篇文档。当前第四轮从E/F已有资产中定向补充真正不同的多目标组织：MUSE/ASP多来源节点对比与融合、FOSSIL节点—子图不同粒度目标及门控分步更新、PARETOGNN共享编码器梯度协调（仅作邻近参考）；GraphTCM作为独立训练后任务关系/表示融合的对照。不得复制或改写E/F主文档，B报告只登记固定来源和交叉认识。从W005共同快照50fb6de6d738c8fcf6787e6767039d5c2f78202c建立；继承的W005 R1–R4为历史成果，不计本子工作。无训练授权、未正式选题。

## 研究定位及恢复入口
- [W005整体研究路线](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/W005_RESEARCH_ROADMAP.md) 与 [总协调STATE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/STATE.md)：总过程、并行/汇合、用户判断及其他子工作。
- [main共同指导](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/AGENTS.md)、[共同研究基础](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/SHARED_METHOD_DEVELOPMENT.md)、[任务定义](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/RESEARCH_TOPIC.md) 始终读最新。
- 本入口：假负识别与利用、有效困难负、多负对象竞争及参与组织。可独立或交叉，不将负学习强制转化为群体学习，不预设底座。始终服务真实同配属性图的完整无监督节点级GCL、真实节点负样本和冻结线性分类；训练不用真实标签/类别数。

## 单篇方法研究资产（2026-11-28，当前生效）
用户确认三个子工作同步采用[W005共同方法资产规范](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/W005_METHOD_ASSET_GUIDE.md)。恢复任务时先读[本分支单篇方法目录](w005_methods/README.md)及总指南的其他子分支最新目录；重要相关论文维护一份主文档，已存在则复用，证据缺口按研究价值补核。开展下一项关联研究时同步积累/修订单篇文档，关联报告引用主文档并比较完整学习方式；每轮更新目录、STATE、LOG。其他分支资产的新证据按归属提交待整合，不并发改写对方文件。
已整理首轮资产：[固定目录](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/3dee571bfea6cb308522f54b7bd98530529a0aa1/research/w005_methods/README.md)，ProGCL、Node Similarity、AUGCL、GRAPE、NML-GCL（5篇）。本次复用首轮及既有原文/代码记录，保留未核部分，不新增文献研究轮次、训练或选题；本次组织调整不改变研究轮次。不是要求先整理全库再开始研究。
第二轮已新增PNS、NegAmplify独立文档并登记[AdNGCL v2历史完整主文档](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/7943c98e6b2883c64dff2f4187be8ca58832d9aa/research/PHASE3_B_ADNGCL_V2_MECHANISM_REVIEW_2026-11-26.md)，现本目录有8个核心论文入口（7份本分支文件、1份共享既有专篇）。具体证据范围见索引及报告。
第三轮新增M-Mix、ID-MixGCL、HNGCL独立主文档，登记共享DropMix主文档并复用ProGCL。R3时12个方法入口（本分支10份，共享2份，含DropMix邻近方法），证据状态不同，不将代码核查等同复现，不将邻近任务当合规实现。
第四轮新增FD4GCL、IFL-GCL、DGCL-PU、GDCL独立主文档。R4时16个入口（本分支14份、共享2份；含部分核实和不完全合规/邻近方法），证据详见主文档。

第五轮新增AdaS、SGCL、NeRS、UGCL四份主文档，复用F的CaliGCL主文档（固定536857ff）。R5时21个方法入口（本分支18份、共享3份；证据级别不一），详见目录；不等于21篇完整复现或均已严格合规。

第六轮新增E2Neg、GraphTP、ImGCL核心原文方法资产及GRAIL、B2-Sampling两份部分已核主文档；共享登记E/F的DPCAC、DCMSL、RELGCL（DCMSL只计一次，E/F归属待总协调）。R6时29个入口（23本分支、6共享），含部分已核/邻近/不合规方法，不等同29篇完整机制或实验底座。


第七轮新增HiTCo-GCL、WLGCL、GALE、Hafidi节点级GraphCL四份主文档。R7时33个入口（27本分支、6共享），部分证据及邻近框架均保留边界；DCGCL只登记报告线索，不计为主文档。


第八轮新增CGDS（部分）、MDGCL（匿名审稿稿）、AGE（邻近图表示）、FNC/IFND（跨领域视觉SSL）五份单篇主文档。R8时38个方法入口（32本分支、6共享），非38篇完整适配GCL或已复现论文。


第九轮新增SUGRL核心机制/代码主文档、GCL-GT部分已核主文档，共享登记E的NCLA及F的GraphECL、SimGRL、C2F四项（RELGCL此前已登记）。当前44个入口（34本分支、10共享），含部分/邻近/跨域及不完全合规方法，不等同44篇完整适配或复现。

第10轮（B10-H1）新增PHASES独立资产、PyGCL困难负基准证据资产及SIGNA历史近邻资产；当前47入口（37本分支、10共享），非47篇直接困难负或假负论文，也非47篇完整合规/复现。

## 当前部分及关联组进度
总体路线第一部分A：分方向深入理解相互关联的成熟方法。已有main共同基础、W001负关系/负集合实验、W003/W004负样本研究、W005 R1/R3。轻量地图见[R1报告](W005_B_R1_NEGATIVE_SUITABILITY_HARDNESS_UTILIZATION_2026-11-28.md) §1。
- 第一组（负关系适合性、困难程度及实际利用）：已完成首轮关联研究，见下节。其内部若干实现/原文仍可按方法发展需要补核。
- 第二组（多负对象竞争与集合组织）：已完成首轮关联研究，PNS、NegAmplify、AdNGCL v2为主组；E2Neg仅作节点角色参照。
- 第三组（负对象构造及实际学习作用）：已完成关联研究。ProGCL、M-Mix、ID-MixGCL、HNGCL及DropMix邻近实现覆盖附加负、改变query/身份目标、替换负与可学习负对象的不同组织；非全部成熟方法穷尽。
- 第四组（潜在假负与不确定关系角色）：首轮关联研究取得实质进展，四份主文档；LocWGCL、CGDS、PMGCL/LAD原文/实现缺口及暂缓角色机制仍开放，非充分覆盖。
- 第五组（负目标与困难响应）：AdaS非单调采样与极化、SGCL平方相似目标、NeRS带符号关系目标、CaliGCL分块与关系校准、UGCL观察关系和负权协调，首轮研究已达可接续质量；PUGCL及实际实现边界仍开放。
- 第六组（多真实负竞争、区域均衡及参与）：首轮研究完成到可接续程度；E2Neg、GraphTP、ImGCL及E/F三项共享证据，GRAIL迁移仓库核心代码缺失、B2全文/代码访问受限，保留实际均衡目标/多任务组织缺口。
- 第七组（关系形成/反馈/非混合负对象）：完成首轮，核HiTCo公开ZIP、WLGCL稿/代码、GALE原图关系比较及Hafidi GraphCL真实负采样；DCGCL仍为摘要证据。
- 第八组（不确定关系的保留、暂缓及重新组织）：部分完成；CGDS预排序扩参与、AGE在线重排收缩、MDGCL去偏消除/缩放、FNC/IFND不同关系使用及日程；直接GCL全文与实际反馈缺口仍在。
- 第九组（多真实负的不同判别要求）：SUGRL完整主路径、GCL-GT部分及NCLA/GraphECL/SimGRL/C2F/RELGCL共享比较；区分同负不同要求、不同表示/参照的负分区及真实负集合相对任务，实际多负互补机制仍需发展或补核。
- 第十组（训练过程中的动态负样本调整，R15）：补充PHASES、AdNGCL、ConCur、CGDS、AdaS、GRAPE、IFL、ProGCL等动态变化机制；新增DCGCL部分证据、HCHSM多粒度选择及HSAN周期性pair权重更新。HSAN使用真实簇数和标签指标选checkpoint，作为图聚类邻近参考。区分候选身份、参与数量、权重、角色及负对象生成，区分当前模型反馈与预设课程日程。HSAN使用真实簇数和标签指标选checkpoint，作为图聚类邻近参考；ConCur/CGDS/DCGCL等关键实现仍待核。
- 第十一组（不同负样本比较任务协同，R16）：复用GraphECL、SUGRL、NCLA、C2F、RELGCL、SimGRL等共享资产，新增LCN直接节点级案例及HCHSM多层次邻近案例。区分多负来源共同分母、同一负集合承担不同要求、关系角色变化和多粒度任务。已形成可接续的协同方式地图，但不同论文的任务适配性不同。
- B七轮后及R15/R16后均已进行覆盖检查：困难负/假负、动态调整、比较任务协同已有较广实质机制和代表证据，仍有原文/实现缺口；不将入口数视为穷尽，不默认选题或训练。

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

## 第4轮成果与质量（2026-11-28）
[固定关联报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/59846150f0899c419c15b9b4802118753b93ee99/research/W005_B_R4_FALSE_NEGATIVE_ROLE_AND_RELATION_FEEDBACK_2026-11-28.md)。恢复FD4GCL、IFL等历史证据与当前B/E/F目录，新增DGCL-PU/GDCL两个直接相关方式，补核FD4GCL同作者中文文本及IFL固定代码。四份单篇方法文档；对比硬转正、软减负/权重、完整竞争分母中的额外匹配、联合聚类及负池反馈。
- IFL真实节点全竞争分母不变、额外加权逐项匹配；全局入选项数均值、固定权梯度T_i p_ij−w_ij，不等于硬消除负样本。新发现双方向缓存文件共享及分块正项范围/索引差异；公开线性评估的全部标签class_weight与划分边界。
- DGCL-PU原图一次PU估计与在线难度融合，非硬转正或额外正例；K、§4.2标记样本指称、非负保护、权重梯度和严格评价未认证。GDCL作者联合学习目标与公开代码存在边界，后者预设真实簇数、真实标签聚类准确率用于checkpoint/停止、test选probe最高，不合规。FD4GCL阈值方向文字/公式矛盾及中文/英文差异待核，未取得完整多正分母实现。
- LocWGCL正确DOI修为3370149，依旧只得历史原作者后续GA-GCC复述；CGDS全文403、PMGCL仅算法片段、LAD摘要/片段。不创建无实质内容的主文档或认证完整机制；B4仍开放补核。现有阶段仅达到继续相关方式研究的程度，不转入默认总整合。没有新训练、正式选题或证实新增分类收益。

## 第5轮成果与质量（2026-11-28）
[固定关联报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/299a77303e78aa2fff38f16a4f1e44ae41a4538e/research/W005_B_R5_NEGATIVE_OBJECTIVES_AND_DIFFICULTY_RESPONSE_2026-11-28.md)。按计划研究AdaS、SGCL、CaliGCL、NeRS，额外核UGCL正式主文作为不同机制的关联补充。新增四份独立主文档，复用F的CaliGCL，不重复建档。
- AdaS非单调采样+PoR+PU去偏：PoR并非直接推远负样本，简化w×exp(D)峰值不同于采样重要性；先验/源码/严格协议待核。SGCL实际两个独立GCN、平方掩码目标；固定单对score最优不等于关系权，公开代码标准化内积、掩码平方、方向及批更新与论文有差异。直接查Suitable固定SGCL pilot：CiteSeer 70.5708%，1 encoder seed/10下游划分，encoder1，历史test-guided，不等于发表分数复现或方向否定。
- NeRS实际signed target使非邻居获得额外排斥，不是置信权；两MLP对应不同关系任务，跨视图真实节点实例竞争。作者Table9负平滑有明确消融证据，但Eq10不含融合α，更新、r/K选参和严格线性待核。CaliGCL复用F原文/实现边界，分块指数聚合不是独立语义头，也不必降低假负score；关系判别与表示学习反馈有研究价值。UGCL同U通过1−U参与边选择、U参与真实负项，主文已核，附录/源码/K/读出/更新待核；不以增强为主线。
- 实质增量：区分选择/估计关系、负比较要求、当前学习对后续负作用反馈、不同关系任务配合。联系W001真实复杂负集合反例、W003统一鲁棒对照和W004辅助/读出差异。保留不同发展入口，不预设组合、新公式或底座。PUGCL仅摘要/题录，保留缺口，不建空壳文档。第五组达到可继续其他相关方式的质量，未穷尽覆盖/未认证新分类增益，未运行新实验或选题。

## 第6轮成果与质量（2026-11-28）
[固定关联报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/3068cc44fb3d9f3887d193c5ad155e10bac89767/research/W005_B_R6_MULTI_NEGATIVE_COMPETITION_AND_REGIONAL_BALANCE_2026-11-28.md)。恢复并复核E2Neg原文/059c5baa固定主源码、GraphTP v1完整原文、ImGCL正式原文，发现GRAIL官方仓库迁移至ccxu0226/GRAIL@a1e1f24d并实际检查外围训练/模型/评价；B2-Sampling正式摘要、作者主页与会议报告描述，完整ACM/Drive代码受限。新增五份单篇主文档（其中GRAIL/B2明确部分已核），共享登记E/F DPCAC/DCMSL/RELGCL三项。
- E2Neg固定谱中心承担anchor/正/异中心负，邻居作为message source，训练图和负池同时变化，最终原图H。代码svds默认最大奇异值，augment原地改sub_x使两个观察alias，中心交换的实际正是槽位，不能当论文精确复现。ImGCL是先全图编码、后动态选参与表示的区域均衡方式，真实K和特殊不均衡测试协议不符合本项目直接底座；具体key掩码实现待核。
- GraphTP用浓度调节的全局原型相对匹配概率做Bernoulli筛选，全部anchor和身份正保留，K固定100；不是等簇配额/原型key学习。原文消融拓扑增强收益较大，负筛选有额外依据；源码/实际分母与刷新/读出待核。GRAIL公开sel_pos/sel_neg空文件、loss.py调用未定义bal_loss、eval缺导入函数；不能认证实际组平衡损失，默认K10独立于真实类数也未证。B2确认拓扑与表示距离覆盖、关系纠正的联系，但精确分桶/反馈/负池未知。
- 跨方向实际联系：DPCAC双同组降负及阶段性节点—社区辅助；DCMSL实际delta均<1、真实节点竞争及可微社区均值任务；RELGCL真实节点按结构距离承担多个相对比较任务，不等于原身份目标。区别数量覆盖与梯度/实际判别贡献；W001固定报告R25三seed同预算随机82.7654、质量83.0000、简单去重复83.0864、facility82.9012，复杂覆盖未证独立增量，不否定宽泛多负组织。
- B6取得可接续实质成果，累计29个资产入口（23本分支/6共享），证据等级不同；GRAIL/B2全文和实际实现、GraphTP、ImGCL等重要缺口继续保留，不以数量或当前名单结束研究。无新训练、效果验证、正式选题或修改他分支。

## 第7轮成果与质量（2026-11-28）
[固定关联报告及七轮覆盖检查](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/f36750d7cc0530ce77ce59cb50606db5b93f90c8/research/W005_B_R7_RELATION_FORMATION_AND_NON_MIXED_NEGATIVES_2026-11-28.md)。按B7恢复历史研究，实际补核HiTCo、WLGCL、GALE及Hafidi GraphCL，新增四份独立主文档（HiTCo论文部分已核；其公开关键代码已核）。DCGCL/AGCL/AD-RGCL等保留证据缺口。
- HiTCo作者ZIP固定9bbfc049内的关键文件已成功解压、验证长度/CRC32；main为真实两观察+随机属性置换/二值生成两观察，邻居位置索引选正及额外负，真实其余负仍参与；多正分子与分母不一致，1.py构造拓扑未使用、2.py预训练属性矩阵实际目标/梯度不同，不能拼接成作者正式算法。全文与消融仍未得，未执行pickle/代码。
- WLGCL可读匿名稿与作者标注TMLR2026的固定7cd958dc代码不完全一致：默认交集额外正未生效，XOR候选用于detach合成负，保留原负池；PyGCL实际shape、有效负padding、未使用分类头真实类数输入及最终稿待核。GALE正式ICML2025原文与b2fd32bf节点代码，原图GCN、结构属性等价交集正及补集真实负，独立softplus而非普通身份分母。Hafidi GraphCL作者稿、图结构/属性区间采样及表3核查，作者一阶/二阶/三阶结果31.4/84.6/80.8；Eq2/3聚合与源码待核，不将作者数字当项目增益。
- 比较固定关系、在线关系选择、原始/构造槽位不同学习职责、生成梯度与独立真实对比目标。联系W001真实负集合反例与W003统一鲁棒对照，不只寻找权重或混合变化；不默认底座。
- 覆盖检查见报告§4：33个入口（27本分支、6共享），有较广实质证据，非33篇完整合规复现，未宣布穷尽。B4暂缓/后续重新组织、PUGCL、GRAIL/B2关键机制、近期反馈/非混合对象仍有实际缺口。可先共享已完成部分，不自动结束或正式选题。未训练、无新分类结果。

## 第8轮成果与质量（2026-11-28）
[固定关联报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/f31c989a53a8517c24928657b565bbe91d77cb8f/research/W005_B_R8_UNCERTAIN_NEGATIVE_ROLE_AND_REASSESSMENT_2026-11-28.md)。CGDS可见预览补核预处理排序及动态参与边界；MDGCL匿名审稿稿原文Eq6–10、Alg1/作者表；AGE正式KDD2020原文及f5ee4195主代码；FNC WACV2022正式原文及adf5da5d objective.py/run/README；IFND ICLR2022原文/消融，代码入口404。新增五份独立方法文档，区分直接GCL、部分证据、未确认发表、邻近图表示及跨领域。
- 实际学习职责：CGDS模糊区的延迟参与与AGE全局在线重新排序/收缩高低端pair池不同；AGE代码独立BCE logits而非论文概率BCE记法，真实簇数用于下游聚类/DBI，非冻结身份GCL。MDGCL按Eq9/10同分数/同F子集且0<M<N−1时，去偏负项恰为删除F并统一缩放剩余真实负，不含直接吸引；两模型判断也混有增强差异，实际双视图/读出/实现和发表均待核。
- FNC原文elimination/attraction有实际不同目标，固定adf5da5d公开objective主路径为attraction+multi-crop，不能代替作者消除消融；IFND未接受伪标签者仍作普通实例负，不是暂停节点学习。CIFAR100同线性接受0→100%消除74.0、吸引70.2，原71.5；真实K边界、视觉任务，非图效果。联系IFL、GRAPE等原池竞争和额外匹配、共享C2F/CurGL/RGRL及历史真实反例，不把直接logit梯度等同全局表示变化。
- R8部分达成：实际不同关系职责与反馈有实质比较；CGDS完整公式、LocWGCL/PMGCL/LAD/PUGCL/AGCL完整目标/源码仍未得；保留按需补核，不反复只搜受限链接。38个入口（32本分支、6共享，含非直接GCL），未认定方向充分/新颖候选/分类收益，未运行作者代码。

## 第9轮成果与质量（2026-11-28）
[固定关联报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/0c5d7f1c1672c11e7a16417a7b9d20fdf2fdd9da/research/W005_B_R9_MULTI_NEGATIVE_COMPARISON_REQUIREMENTS_2026-11-28.md)。正式SUGRL原文Eq1–12/消融与固定367271f7主训练/模型/参数/读出静态核查；GCL-GT 2026在线全文部分证据；NCLA已由E-R9核完，复用E主文档并比较F的GraphECL、SimGRL、C2F、RELGCL。新增2主文档、4共享入口（RELGCL已登记），累计44入口（34本分支/10共享）。
- SUGRL真实节点行置换，同一批负参与结构正、邻居正triplet及相对上界；公开小图是一次MLP后传播/邻居循环均值，非原文逐层GCN，使用非平方L2，上界stopgrad结构正距、过远负直接缩短；两个下界K求和节点mean，上界K平均节点sum。Photo公开K=1，不能称负间互补实证。最终原图A_norm MLP(X)归一detach；训练前标签分层划分随机流和严格评价需隔离。原文Table3两下界→完整Cora78.5→83.4、CiteSeer71.9→73.0、Photo91.6→93.2。固定距离三目标零值条件不总相容，相对上界不等于绝对距上限；独立分析，不是实验失败。
- NCLA多头同/跨真实负与联合邻居正指数质量、固定m为加性常数、实际head0 pivot及concat读出；GraphECL两负分区不同模型及参照但在同一log分母、最终MLP；SimGRL单triplet有限要求；RELGCL实际集合相对任务；C2F同负不同关系目标及Eq12实现未核。三类学习思想分别可发展，不把多头/多正/额外loss或统一加权当真实负之间互补的证明。复核W001同预算facility反例及已有项目读出对照。
- GCL-GT公式/表值与评估缺口、ConCur全文403/代码入口404、CGEN两类混合负且聚类、GRASS节点—属性目标，保留实际证据边界。目标部分覆盖：计划SUGRL/NCLA关联完成到可接续质量，但不同真实负真正互补的判别要求未充分覆盖。无新实验、正式选题或认定项目增益。

## R9后困难负与假负专项文献覆盖复核（2026-11-28，当前有效）
用户质疑两个专题的论文收集是否合格。核B44入口、历史索引、定向外部检索与引用链，形成[专项覆盖复核](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/5bb1124c466c5b9a403efffd9444835ab5952e13/research/W005_B_HARD_FALSE_NEGATIVE_COVERAGE_AUDIT_2026-11-28.md)。结论：**尚未达到支撑后续方法发展的专项覆盖质量**；44入口混有邻近/跨域/部分与其他学习问题，不代表两个专题充分。具体新遗漏PHASES（TKDE2023；已读NML-GCL参考文献直接引用，原B目录及实际检查历史索引无此项）、An Empirical Study of GCL（NeurIPS D&B2021，原文§3.3 Fig6已核四类负挖掘统一图上比较）；已有LocWGCL、GRAIL、B2、ConCur、CGDS、PUGCL、AGCL、PMGCL、LAD、AD-RGCL等关键机制仍不全。历史ReGCL/PiGCL/G2CL/HEATS等按真实负机制与项目边界调用，不重启已暂停传播—对比冲突。确认DGCL旧arXiv:2110.02027为ProGCL早期版本，避免重复计数。
本次仅审查覆盖与修订任务，不新增第十轮实质精读或主文档计数，保留R1–R9实际成果及研究入口。原B10方向内发展综合暂缓，先做两个专项；非正式排除方向。

## 第10轮成果与质量（B10-H1，2026-11-28）
[固定关联报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/1ff3cfa0df6a0deeb4a1037abf0d96c50f59adb5/research/W005_B10_H1_HARD_NEGATIVE_PROGRESSIVE_MASKING_AND_BENCHMARK_2026-11-28.md)。补PHASES TKDE2023正式题录/2022作者预印本§3–4/表2–5可读文字，正式全文及官方代码未确认；NML参考文献直接引用。恢复NeurIPS D&B2021正文及补充材料、早期/当前PyGCL固定代码，区分论文统一对照与公开实现的实际维度/负计数/符号/掩码疑点，未确认发表实验确切代码，不称复现、不否定论文。沿PHASES引用链核SIGNA原文及3436157主代码，随机邻居转负/Norm-JSD与渐进hard negative屏蔽不同（历史C1-192，非新发现或直接难负挖掘）。PHASES预印本Eq17–18独立代数核查：固定logit/mask下剩余负直接梯度增强而正梯度绝对值减小，非原文文字两者增强；不外推到共享参数或正式版。联系ProGCL和AdaS作者对照、W001真实反例，明确困难度、适合性、实际梯度和训练时序。三份新资产含基准/近邻，ConCur/B2/GRAIL/LocWGCL/PUGCL等关键机制仍不全，未宣布覆盖充分，无新训练/选题。

## 第11轮成果与质量（B10-H2，2026-11-28）
[固定关联报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/248b805b88e7eba58a7049f29459203f507f02fc/research/W005_B10_H2_HARD_NEGATIVE_RELATION_AND_DYNAMIC_SELECTION_2026-11-28.md)。GRAPE作者WWW2024全文可读，核多层elastic-net自表达、残差支持更新、两种实际对比职责及Table1/2，更新原主文档；核公开代码同R1 blob，明确最后一层detach/非平方残差、软mask与论文Bernoulli及pos分母差异。LocWGCL原文受限，复核同作者GA-GCC 2026 Eq3–5与截图的局部一/二阶证据，明确后续整体K先验不合规且不代替原法。ConCur出版社摘要/引言补证课程与记忆库，全文/核心实现仍未得。新增2份部分主文档，B2主文档补作者PDF路径及超时；GRAIL/PUGCL仍部分/线索。累计49研究入口（39本分支/10共享，含基准、部分、邻近、不合规等），不是49篇精读。图级/异构/其他任务不混作直接证据。H2实质补深但目标部分完成，困难负覆盖尚不充分；无训练、无正式选题。

## 第12轮成果与质量（B10-F1，2026-11-28）
[固定关联报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/360ca68757792082368fb7b215f16f0cb355380b/research/W005_B10_F1_FALSE_NEGATIVE_ROLE_AND_FINITE_COMPARISON_2026-11-28.md)。GraphRank arXiv:2310.14525v2有限排序目标/真实负/表及margin已核，正式身份、源码与严格读出未核；首页DOI为DeepXML，不认作KDD2024。Node Similarity正式KDD2024题录、早期预印本Eq16–19/Table4、作者主页官方SimEnhancedGCL固定38bc4549的GRACE+/GCA+主训练/读出已核；原图身份PPR+属性固定双权、实际dense为先汇聚正logit后指数化、真实负加权分母及batched对角处理差异；早期稿与代码不同，正式全文仍受限，训练内测试及NNI选择隔离待核。PMGCL正式2026算法图+同名匿名审稿稿Eq1–12/Alg1正文补核：一次BMM拟合与warm-up、联合正质量/其余真实负；稿件与正式版及关系刷新、读出/实现尚未确认。新增2主文档（PMGCL部分，GraphRank预印本），更新Node Similarity；51资产入口（41本分支/10共享，含邻近、部分及不合规），非51篇精读。AGCL、CGDS、AD-RGCL、LAD、PUGCL等关键缺口仍在。F1部分达成，未训练、未正式选题。
 
## 第13轮成果与质量（B10-F2，2026-11-28）
[固定关联报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/a2d6acbe63ab546f6ec6fd88d157f8fb8b46e483/research/W005_B10_F2_FALSE_NEGATIVE_DEBIASING_AND_STRUCTURE_FEEDBACK_2026-11-28.md)。DCL NeurIPS2020与HBNM ICLR2021原文及固定作者代码7d6345f6、7b4647fa实核：DCL整体去偏不改变固定logit下的相对负梯度比例（未clamp），HBNM可微归一困难权存在低分负直接梯度变号的数学条件；β=0匹配DCL，HBNM原图实验为InfoGraph图级，非节点分类。补旧库C1-077未读的Unsupervised Structure-Adaptive Graph Contrastive Learning（TNNLS2024）作者高校PDF正文Eq1–10/Alg1，继承GDCL伪簇筛真实负、两层对比和伪结构反馈；截图受限、作者代码/真实K独立性和严格冻结协议未确认。更新FD4GCL中文80/10/10协议、额外正分母缺口及DGCL-PU估计标签歧义/协议，未认证完整合规。AGCL新增SSRN入口仍403；CGDS、AD-RGCL、LAD、PUGCL、PMGCL原目标/实现仍缺。ECLA在线2026为直接新线索，未核全文不建主文档。新增3份（1直接/2跨域基础）、更新2份，54资产入口（44本分支/10共享，含部分、跨域及不合规），非54篇精读。F2部分完成，无训练/正式选题。

## 第14轮成果与质量（B10-F3，2026-11-28）
[固定专项覆盖复核与方法比较](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/4824a14f295766a1e57799dd2a0ba5f22ccc9241/research/W005_B10_F3_FALSE_NEGATIVE_COVERAGE_REASSESSMENT_2026-11-28.md)。本轮整合B1–B9、H1/H2、F1/F2和W001历史资产，补核PNS的main W001 R25历史来源并登记B本地目录（不是全项目新发现），AUGCL原文节点机制及官方代码图级/节点代码缺失差异，GCNSS作者固定3886bd43代码确认监督CE+top-k伪类别选负，NDSCL正式全文确认半监督伪标签，NegAmplify作者“假负未必总要清除”的反向观点，FD4GCL两个独立编码器/阈值矛盾/InfoNCE多正分母缺口。新增3份方法资产（PNS复用W001，GCNSS/NDSCL为不合规边界）、2份部分方法文档（LAD/AD-RGCL）、4份研究线索文档（AGCL/PUGCL/ECLA/DAENS）；更新AUGCL/NegAmplify/FD4GCL，63研究资产入口（53本分支、10共享，含跨域/部分/不合规/线索，不等于63篇完整适配或复现）。
- 假负专项已掌握PNS、ProGCL、GDCL、FD4GCL、DGCL-PU、GRAPE、Node Similarity、IFL、AUGCL、PMGCL（部分）、PHASES等不同实际职责；GCNSS/NDSCL半监督明确排除，ECLA任务标签边界未知。困难负专项掌握ProGCL、AUGCL、AdaS、PHASES、NegAmplify、PNS、GRAPE、NML、Hafidi GraphCL及统一基准等。ConCur/B2/GRAIL/LocWGCL/AD-RGCL/LAD/AGCL/PUGCL/ECLA等仍有部分缺口。
- 判断：已有证据足以开始开放方法发展，不需要等所有受限全文；仍不能声称最新论文已穷尽。继续文献补证应按候选实际需要定向进行，不能无限扩张题录。未训练、无新实验、无正式选题。

## 第15轮成果与质量（R15：训练过程中的动态负样本调整，2026-11-28）
[固定关联报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/e153e40bb2393a67b504469088fa453f86fb3c77/research/W005_B_R15_DYNAMIC_NEGATIVE_ADJUSTMENT_2026-11-28.md)。复用ProGCL、PHASES、AdNGCL、AdaS、GRAPE、IFL等已核资产，重新按动态变化对象比较：候选身份、实际参与数量、负权重、正负角色和负对象生成。补核ConCur出版社完整引言/章节摘要并修订其主文档，确认节点级三路网络、easy-to-hard负记忆库，但难度公式、刷新和分母仍未核；CGDS明确是预排序后的课程边界扩展，不等同当前表示在线重估。新增DCGCL正式在线题录/摘要及章节预览部分主文档，确认双通道扰动生成和后期注入，但负对象粒度/传统节点负关系未知；新增HCHSM论文与公开训练/模型/判别器代码静态核查，确认动态困难节点选择和嵌套三层任务，但负样本是corrupted views，不符合传统真实节点负池，作为邻近参考；新增HSAN原文及官方代码核查，确认每10 epoch按伪簇关系和属性—结构相似度更新正负pair权重，但作者代码使用真实类别数并用真实标签ACC选checkpoint，作为图聚类邻近参考。跨领域curricular weighting、HBSAN、UDGCL摘要线索及temporal CurNM只作边界参考。动态机制地图达到可支持方法发展的质量，不等于穷尽或全部代码已核；未训练、未正式选题。

## 第16轮成果与质量（R16：不同负样本比较任务的协同，2026-11-28）
[固定关联报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/b0a9ca3cf761d03e685ea7ffbe01b2c88924d8c4/research/W005_B_R16_NEGATIVE_COMPARISON_TASK_COORDINATION_2026-11-28.md)。复用GraphECL、SUGRL、NCLA、C2F、RELGCL、SimGRL完整共享方法资产；新增LCN（Neurocomputing2026）论文核心目标、作者消融及官方主要训练代码核查。LCN以浅/深层表示为视图，层内与跨层真实节点负进入同一分母；作者消融在Cora/CiteSeer/DBLP支持完整双来源版本，在PubMed有反例。新增HCHSM邻近主文档，说明其节点—图/子图/节点三层BCE任务与动态嵌套选择，但corrupted负并非真实节点负。建立共同分母的多负来源、同一负集合的多比较要求、不同关系角色切换、多粒度任务四类组织方式；明确多loss不自动等于互补，需看负身份重叠、归一化、实际梯度及最终读出。协同方式地图达到可接续方法研究的质量，不代表文献穷尽或项目分类收益；未训练、未正式选题。

## B-S3.1 已完成：统一学习过程地图（2026-11-28）
[第一版工作底图](W005_B_STAGE3_LEARNING_PROCESS_MAP_2026-11-28.md)。恢复main共同指导、任务定义、SHARED_METHOD_DEVELOPMENT、W005总路线/STATE、B STATE/阶段3计划、B单篇方法目录及R1–R16报告。以单篇方法文档核具体机制，以关联报告恢复方法间联系；对关键共享资产（GraphECL、SUGRL、NCLA、C2F、RELGCL、CaliGCL、DPCAC、DCMSL、AdNGCL等）按原归属读取，未修改其他分支。

地图把方法放回完整GCL过程，当前覆盖：关系证据与负角色、候选池/anchor参与、负对象构造、比较目标与任务协同、动态更新、共享参数优化及最终冻结读出；同时区分直接节点级机制、部分证据、邻近/跨域/不合规方法与基准资产。特别明确候选容量、active负集合、直接学习anchor集合和消息提供者不是同一个集合；可靠性、困难程度、权重和实际梯度不是同一量；多个loss不自动构成互补任务。地图还记录了DPCAC/GRAIL/SAGCL的真实K独立性缺口、DPCAC/DCMSL公开评价路径的测试驱动停止/选择风险及其他论文代码/读出边界。

**目标达成：完成第一版可核对底图；尚未完成方向内知识综合。** 仍未统一比较各方法的公式/梯度、作者消融与Suitable正反证据；不对67个入口做同等深读，不声称文献穷尽，不提出新方法或启动训练。

## 当前下一步：B-S3.2 主题四第四轮——补充机制上真正不同的成熟多目标GCL组织

[阶段3整合计划](W005_B_STAGE3_INTEGRATION_PLAN_2026-11-28.md)、[统一学习过程地图](W005_B_STAGE3_LEARNING_PROCESS_MAP_2026-11-28.md)采用四个比较主题与三个贯穿维度。

**主题一、主题二已阶段性收束；主题三已完成三轮比较及定向覆盖检查，阶段性收束。**

**主题四前三轮已完成：**
1. [多个比较目标如何共同影响节点表示](W005_B_S3_2_THEME4_MULTI_OBJECTIVES_AND_SHARED_NODE_REPRESENTATIONS_2026-11-28.md)：目标类型地图。
2. [比较目标之间的梯度相互作用与节点角色变化](W005_B_S3_2_THEME4_GRADIENT_INTERACTIONS_AND_NODE_ROLE_CHANGES_2026-11-28.md)：共同分母、独立loss、stop-gradient/EMA、共享参数和最终读出。
3. [作者消融、训练日程与最终冻结读出证据](W005_B_S3_2_THEME4_ABLATION_SCHEDULE_AND_FROZEN_READOUT_EVIDENCE_2026-11-28.md)：作者组合消融、代码日程和读出。第三轮报告已追加精确数值补充；DNGCL/HCHSM/ArieL/SP-AGCL单篇文档同步补充相应消融证据。核心判断：有具体配方的组合收益证据，但没有多目标普遍互补或普遍冲突的证据。

**下一项：主题四第四轮——补充机制上真正不同的成熟多目标GCL组织。**
本轮不泛搜、不重复单篇机制，优先复用E/F已完整核实的跨分支资产，并仅在B报告中记录固定来源、机制差异和适配边界，不改写E/F主文档。

优先检查：
1. **MUSE（E分支）**：属性、结构和融合表示的三个节点级对比目标；融合控制器交替更新。重点确认最终融合表示是否本身接受对比训练、控制器目标与表示目标是否分步更新，以及它与ASP/ArieL/SP-AGCL多视图同类InfoNCE的实质区别。
2. **ASP 2023（E分支）**：属性保持、结构保持、跨模块协调三项节点身份对比；不同分支的参数共享、真实节点负样本、最终求和读出是否直接受训练目标约束。与MUSE、AMPGCL及ASP-adaptive区分，不把同名方法混为一篇。
3. **FOSSIL（E分支）**：节点级真实负InfoNCE与子图级FGWD匹配共同训练；核查两种粒度目标、融合门控、分步梯度更新及最终冻结融合表示。重点判断它是否提供“节点实例竞争+子图结构匹配”而不是简单增加一个视图pair。
4. **PARETOGNN（F分支）**：五种自监督任务共享GNN encoder，以MGDA协调共享encoder梯度；其中仅MI-NSG是标准真实节点身份对比，其他任务包括特征重建、边预测、节点—图互信息等。只作为梯度协调的邻近参考，不能把预测/重建任务带入本项目主方向，也不能将其认作完整合规GCL。
5. **GraphTCM（F分支）**：多个任务独立预训练、通过冻结表示线性迁移估计任务关系，再组合任务表示；它与共享encoder联合优化不同。仅作为“独立任务—迁移评估—表示融合”的对照，不将其作为直接GCL底座。

定向排除或仅作简短边界记录：
- **AMPGCL**：与ASP结构相近，但额外Jaccard预测头和作者代码广播/读出问题不构成新的合规核心机制。
- **SMDGCL/CDLG**：多通道/多子空间主要共享关系或复用节点对比目标；若没有不同任务职责或不同梯度路径，不因通道数多而计作新多目标组织。
- **G-Zoom/HCHSM/MVGRL/HDMI/DGI**：节点—子图/节点—图或腐化负任务已在E/F/B资产中有完整边界；只在发现此前未覆盖的直接真实节点负机制时补充。
- **RGC/DKGCCL/MHGC/RCLG/SCGAT/FCGL**：群体/聚类目标虽有多任务，但存在真实类别数K、非冻结线性评价、腐化负或证据不完整等边界；不作为项目直接合规底座。

输出第四轮比较报告，回答：
- 哪些是多个相同节点InfoNCE任务在不同表示来源上重复，哪些是不同粒度/不同任务目标真正共同训练；
- 哪些目标在共享encoder上联合更新，哪些分步/交替更新，哪些通过MGDA协调；
- 原有真实节点负样本是否保留，是否还有其他任务对象；
- 最终冻结表示由哪些目标直接更新；
- 作者消融是否支持多目标收益，协议和项目适配边界是什么。

第四轮完成后再做主题四覆盖检查，判断是否还缺一类有价值的多目标组织方式；若无新机制，则主题四阶段性收束并进入B-S3.3作者证据与项目历史实验整合。**不在第四轮提前写最终综合报告，不提出新方法，不启动训练。**

**本分支不自动定题、不自动启动训练**；B方向阶段3成果待W005总协调吸收。
## 待总体整合/共享成果
未整合：R1固定证据 [报告提交4819ef29](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/4819ef29015c0f2407ccb4c31e794acf03d2b6d2/research/W005_B_R1_NEGATIVE_SUITABILITY_HARDNESS_UTILIZATION_2026-11-28.md) §3.3–3.5、§4–6。GRAPE实际两种角色学习及软mask纠正、AUGCL图级/节点边界、NML学习反馈和适合性/困难性/实际作用的统一认识可供E/F与其他W调用。总协调按实际读取版本核实后写入共同知识；本轮仅写B分支，不并发修改main或W005总分支，不改Suitable。

未整合：R2 [固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/d149f697879e6ed2cd7cbbf927ff2174d6fc5b2d/research/W005_B_R2_NEGATIVE_SET_ORGANIZATION_2026-11-28.md) §2–5，PNS的真实子图表示及集合多样性、NegAmplify的论文/实现差异、AdNGCL v2候选容量与实际参与/固定预算组内刷新、三种多样性及实际负梯度的区别。共享主文档AdNGCL位于历史整合分支，B仅登记，不修改其他分支；总协调按证据版本吸收。

未整合：R3 [固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/37ce5242f1af24f89cecb56b7b26afe410d86e78/research/W005_B_R3_NEGATIVE_OBJECT_CONSTRUCTION_2026-11-28.md) 及[三轮阶段综合](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/7a19d99003df402287f0201368626ef5f4ae8115/research/W005_B_PHASE_SYNTHESIS_2026-11-28.md)。M-Mix论文与节点实现区别、ID-MixGCL混合身份、HNGCL共享生成库和梯度/交替更新边界、DropMix邻近任务，以及三组间相互联系、W001/W003/W004反例与三个可发展入口。B前三组可作为部分成果，待W005总协调按最新覆盖复核读取并结合E/F研究吸收；本轮未写main、总分支、E/F或Suitable，不代替用户选择。

未整合：R3后[覆盖复核](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/713b9e7d55e21f969fc52de0696326dd1a710903/research/W005_B_COVERAGE_REASSESSMENT_2026-11-28.md)，当前B研究重新开放，前三组不是整体充分覆盖；总协调应读取本节最新判断，不沿用旧的默认收束建议。

未整合：R4 [固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/59846150f0899c419c15b9b4802118753b93ee99/research/W005_B_R4_FALSE_NEGATIVE_ROLE_AND_RELATION_FEEDBACK_2026-11-28.md)及四份独立主文档。IFL额外匹配与竞争分母、方向缓存/评价差异，DGCL-PU原图与在线负作用，GDCL标签与测试选择不合规，FD4GCL中文/英文证据与阈值差异。B4不足仍开放；下一项B5，不把R4视为整体覆盖完成。仅B更新。

未整合：R5 [固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/299a77303e78aa2fff38f16a4f1e44ae41a4538e/research/W005_B_R5_NEGATIVE_OBJECTIVES_AND_DIFFICULTY_RESPONSE_2026-11-28.md)，AdaS/SGCL/NeRS/UGCL新主文档和CaliGCL F主文档共享登记。实际负梯度/目标/反馈区别、SGCL源码和项目历史pilot、NeRS signed目标及融合边界、UGCL观察/负权协调等可供总协调吸收。仅B分支更新。

未整合：R6 [固定关联报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/3068cc44fb3d9f3887d193c5ad155e10bac89767/research/W005_B_R6_MULTI_NEGATIVE_COMPETITION_AND_REGIONAL_BALANCE_2026-11-28.md)，E2Neg实际节点参与/谱与增强代码边界、GraphTP原型相对筛选、GRAIL迁移地址及关键实现缺失、B2有限证据、ImGCL真实类数/不均衡协议、E/F成熟共享任务和区域贡献区别。仅B更新，待总协调吸收；DCMSL重复主文档待协调归并，不新建副本。

未整合：R7 [固定关联报告及阶段覆盖检查](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/f36750d7cc0530ce77ce59cb50606db5b93f90c8/research/W005_B_R7_RELATION_FORMATION_AND_NON_MIXED_NEGATIVES_2026-11-28.md)，HiTCo真实ZIP代码/原文边界、WLGCL异或与默认交集不生效/合成路径、GALE等价实际目标及Hafidi GraphCL成熟负关系采样；七组覆盖与B8任务。仅B更新，待总协调吸收。

未整合：R8 [固定关联报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/f31c989a53a8517c24928657b565bbe91d77cb8f/research/W005_B_R8_UNCERTAIN_NEGATIVE_ROLE_AND_REASSESSMENT_2026-11-28.md)，CGDS预排序边界、MDGCL条件化简/稿件边界、AGE邻近pair学习/FNC与IFND跨域实证及实际角色；共享C2F/CurGL/RGRL比较和B9接续。仅B分支更新，待总协调吸收。

未整合：R9 [固定关联报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/0c5d7f1c1672c11e7a16417a7b9d20fdf2fdd9da/research/W005_B_R9_MULTI_NEGATIVE_COMPARISON_REQUIREMENTS_2026-11-28.md)，SUGRL原文/代码的不同要求、非平方距与stopgrad/归一及读出边界，GCL-GT部分证据，NCLA/GraphECL/SimGRL/C2F/RELGCL学习职责比较与B10方向内综合入口。仅B更新，待总体吸收。

未整合：R9后[困难负/假负专项覆盖复核](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/5bb1124c466c5b9a403efffd9444835ab5952e13/research/W005_B_HARD_FALSE_NEGATIVE_COVERAGE_AUDIT_2026-11-28.md)，暂缓原B10综合，先B10-H、后B10-F专项补强。PHASES、统一GCL负挖掘对照及直接候选缺口；不新增实质轮次/44入口计数。仅B更新，待总协调吸收。

未整合：B10-H1 [固定关联报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/1ff3cfa0df6a0deeb4a1037abf0d96c50f59adb5/research/W005_B10_H1_HARD_NEGATIVE_PROGRESSIVE_MASKING_AND_BENCHMARK_2026-11-28.md)，PHASES渐进屏蔽与作者预印本梯度文字边界、PyGCL基准及静态代码可复现性边界、SIGNA历史近邻的随机角色转换。第10轮实质研究，专项继续H2，不据47入口判断覆盖充分；仅B更新，待总协调吸收。

未整合：B10-H2 [固定关联报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/248b805b88e7eba58a7049f29459203f507f02fc/research/W005_B10_H2_HARD_NEGATIVE_RELATION_AND_DYNAMIC_SELECTION_2026-11-28.md)，GRAPE全文与R1代码差异/真实标签oracle证据边界，LocWGCL作者后续局部机制的部分证据，ConCur与B2恢复路径；第11轮，先继续F1、H缺口保持开放。仅B更新，待总协调吸收。

未整合：B10-F1 [固定关联报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/360ca68757792082368fb7b215f16f0cb355380b/research/W005_B10_F1_FALSE_NEGATIVE_ROLE_AND_FINITE_COMPARISON_2026-11-28.md)。GraphRank有限排序及退化边界；Node Similarity作者主实现、早期稿/代码差异与评价隔离；PMGCL正式算法及同名匿名稿分层证据。第12轮，F2继续，H/F缺口开放，仅B更新。

未整合：B10-F2 [固定关联报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/a2d6acbe63ab546f6ec6fd88d157f8fb8b46e483/research/W005_B10_F2_FALSE_NEGATIVE_DEBIASING_AND_STRUCTURE_FEEDBACK_2026-11-28.md)；DCL/HBNM整体去偏及可微权边界、GDCL直接后续结构自适应框架、FD4GCL/DGCL-PU协议补核。F2部分完成，F3定向补证与两专项覆盖复查。仅B更新。

未整合：B10-F3 [固定专项覆盖复核](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/4824a14f295766a1e57799dd2a0ba5f22ccc9241/research/W005_B10_F3_FALSE_NEGATIVE_COVERAGE_REASSESSMENT_2026-11-28.md)。PNS既有W001 R25资产的B归档、AUGCL节点论文/图级代码差异、GCNSS/NDSCL半监督边界、NegAmplify反向观点、FD4GCL两编码器与损失不一致。F3完成；B核心证据足以进入开放方法发展但未穷尽，等待用户决定。仅B更新。


未整合：R15 [动态负样本调整固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/8503b5dd007e2a1b06bec1489ca37c74bdddf264/research/W005_B_R15_DYNAMIC_NEGATIVE_ADJUSTMENT_2026-11-28.md)，动态变化对象（候选身份、参与数量、权重、角色、生成）及反馈来源比较；DCGCL部分主文档、HCHSM邻近资产、ConCur主文档修订。仅B更新，待总协调吸收。

未整合：R16 [不同负样本比较任务协同固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/b0a9ca3cf761d03e685ea7ffbe01b2c88924d8c4/research/W005_B_R16_NEGATIVE_COMPARISON_TASK_COORDINATION_2026-11-28.md)，LCN新直接节点级负来源协同资产、HCHSM多粒度邻近任务、GraphECL/SUGRL/NCLA/C2F/RELGCL/SimGRL共享机制的统一比较。LCN文档新增于B，HCHSM为邻近参考；仅B更新，待总协调吸收。


未整合：B-S3.1 [统一学习过程地图](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/W005_B_STAGE3_LEARNING_PROCESS_MAP_2026-11-28.md)。该地图综合B单篇方法文档和R1–R16报告，记录完整GCL流程、方法交叉位置、任务适配/证据边界及S3.2比较入口。仅B分支工作底图，尚未进入main共同知识或W005跨方向整合。


未整合：B-S3.2主题一第一轮[关系证据与节点学习角色报告](W005_B_S3_2_THEME1_RELATION_EVIDENCE_TO_LEARNING_ROLE_2026-11-28.md)。本轮将关系证据来源（固定属性/结构、相似度分布/不确定性、表示反馈、学习负度量）与实际作用（软权、mask、额外正匹配、角色重分配、采样分布）对应；仅B分支工作，待总协调评估后吸收。

未整合：B-S3.2主题一第二轮[关系处置方式与梯度比较报告](W005_B_S3_2_THEME1_TREATMENT_GRADIENT_COMPARISON_2026-11-28.md)。本报告区分软降权、mask、额外正匹配、硬角色重分配和采样分布改变对分母、logit梯度、归一化与反馈路径的影响；仅B分支更新，待总协调按实际复用需要吸收。


未整合：主题一覆盖检查[固定报告](W005_B_S3_2_THEME1_RELATION_SOURCE_COVERAGE_CHECK_2026-11-28.md)。确认PU/伪簇、局部结构/邻居、模型间差异和群体/社区关系主要提供新的关系证据来源或跨任务耦合；新增分布级负质量去偏与模糊关系渐进参与两个边界子类型。主题一阶段性收束，转入主题二。仅B分支更新，待W005总协调吸收。


未整合：主题二第一轮[候选集合、实际参与集合与Anchor/Key角色比较](W005_B_S3_2_THEME2_CANDIDATE_ACTIVE_ANCHOR_KEY_COMPARISON_2026-11-28.md)。明确PNS集合级选择、NegAmplify难度覆盖、AdNGCL v2候选容量/全局预算/跨epoch刷新、E2Neg全局中心anchor/key缩减的差异；仅B分支，待总协调后续吸收。


未整合：主题二第二轮[动态参与日程、候选刷新与区域/代表性组织](W005_B_S3_2_THEME2_DYNAMIC_SCHEDULE_REGION_ORGANIZATION_2026-11-28.md)。比较PHASES动态屏蔽、CGDS正负集合课程扩边、ConCur有序memory bank、GraphTP原型条件过滤、GRAIL伪簇区域配额/平衡损失、B²代表性覆盖/关系纠正。补充修订PHASES、CGDS、ConCur、GRAIL、B²单篇资产。仅B分支，待W005总协调吸收。


未整合：主题二第三轮[多个负样本在对比损失中的组织与梯度作用](W005_B_S3_2_THEME2_NEGATIVE_SET_OBJECTIVE_INTERACTION_2026-11-28.md)。明确共同InfoNCE分母的归一化耦合不等于负样本间直接对比；PNS DPP选择层与损失层边界、GRAIL balanced loss证据缺口、B² pair关系标记边界已写入报告。同步修订PNS、GRAIL、B²-Sampling、NegAmplify单篇文档。主题二阶段性收束，转入主题三。仅B分支，待W005总协调吸收。


未整合：主题三第一轮[负样本表示的构造方式及其在GCL中的实际角色](W005_B_S3_2_THEME3_NEGATIVE_REPRESENTATION_CONSTRUCTION_AND_ROLE_2026-11-28.md)。区分ProGCL-mix/HNGCL/WLGCL额外负样本key、M-Mix混合anchor、ID-MixGCL混合anchor与身份目标、HiTCo-GCL扰动输入后重新编码、DropMix节点—图摘要BCE及DCGCL对象粒度未知。仅B分支，待W005总协调吸收。


未整合：主题三第二轮[非混合式图/特征扰动与生成视图的节点级学习作用](W005_B_S3_2_THEME3_NONMIXED_GRAPH_PERTURBATION_AND_GENERATED_VIEW_COMPARISON_2026-11-28.md)。新增ArieL、ACGA、DNGCL、CGC、CCGC、BalanceGCL单篇文档；main共同研究基础同步ArieL/ACGA等可复用机制。主题三继续开放，转入第三轮节点级负对象实际参与比较。仅B分支，待W005总协调吸收。


未整合：主题三第三轮[节点级负对象的身份与实际参与](W005_B_S3_2_THEME3_NODE_NEGATIVE_OBJECT_IDENTITY_AND_PARTICIPATION_2026-11-28.md)。DAENS单篇文档已建立，原lead文档改为指针；LAD、AD-RGCL、DCGCL单篇文档更新证据边界。DAENS只用跨视图真实节点负项；LAD/AD-RGCL具体分母未核；DCGCL对象粒度未核。下一步先做主题三覆盖检查，再决定是否转主题四。仅B分支，待W005总协调吸收。


未整合：主题三定向覆盖检查[报告](W005_B_S3_2_THEME3_TARGETED_COVERAGE_CHECK_2026-11-28.md)。补入GROC和SP-AGCL单篇文档；NeurIPS2023 GraphACL转入主题四入口。主题三阶段性收束，当前进入主题四第一轮。仅B分支，待W005总协调吸收。


未整合：主题四第一轮[多个比较目标如何共同影响节点表示](W005_B_S3_2_THEME4_MULTI_OBJECTIVES_AND_SHARED_NODE_REPRESENTATIONS_2026-11-28.md)。新增GraphACL_NeurIPS2023与gCooL单篇文档；主题四第二轮继续核查梯度相互作用和最终冻结读出。仅B分支，待W005总协调吸收。


未整合：主题四第二轮[比较目标之间的梯度相互作用与节点角色变化](W005_B_S3_2_THEME4_GRADIENT_INTERACTIONS_AND_NODE_ROLE_CHANGES_2026-11-28.md)。形成目标—表示—梯度作用矩阵，下一轮检查作者消融、目标互补/冲突、训练日程和最终冻结读出。仅B分支，待W005总协调吸收。


未整合：主题四第三轮[作者消融、训练日程与最终冻结读出证据](W005_B_S3_2_THEME4_ABLATION_SCHEDULE_AND_FROZEN_READOUT_EVIDENCE_2026-11-28.md)及其数值补充。下一项主题四第四轮定向比较MUSE/ASP/FOSSIL/PARETOGNN/GraphTCM等跨分支完整资产，之后做主题四覆盖检查。仅B分支，待W005总协调吸收。
