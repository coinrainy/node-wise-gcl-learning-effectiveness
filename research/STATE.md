# Current Research State — W005-F 学习任务组织

> 2026-11-29，W005子工作ACTIVE，已完成F-R1–R29关联研究及F-S3.1 R1–R3、F-S3.2 R1–R3；F方向内部知识整合达到可汇合质量。W005总体整合R2已完成B/E/F阶段性交叉综合；下一项由B完成S3.3作者证据与Suitable历史实验整合，再由W005总协调开展总体R3。F当前没有新的独立论文扩展任务，后续是否深入四个发展入口由用户决定。B/E共享资产按唯一主文档复用。C1–C6不宣称覆盖充分，尤其C5/C6直接满足项目全部约束的实例仍较少；无训练授权、未选题。继承的W005 R1–R4为历史成果，不计入本子工作轮次。

## 研究定位及恢复入口
- [W005 整体研究路线](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/W005_RESEARCH_ROADMAP.md) 与 [总协调 STATE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/STATE.md)：总过程、并行/汇合、用户判断与其他子工作。
- [main 共同指导](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/AGENTS.md)、[共同研究基础](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/SHARED_METHOD_DEVELOPMENT.md)、[任务定义](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/RESEARCH_TOPIC.md) 始终读最新。
- F入口：不同学习对象与目标、不同表示承担的任务、任务间协作、共同与个体语义、训练过程组织；不等同多头、额外损失、群体辅助。不预设论文题目或基础框架，完整无监督节点级GCL、真实传统节点负、冻结线性分类等共同边界保持。

## 单篇方法研究资产（2026-11-28，当前生效）
用户确认三个子工作同步采用[W005共同方法资产规范](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/W005_METHOD_ASSET_GUIDE.md)。恢复任务时先读[本分支单篇方法目录](w005_methods/README.md)及总指南的其他子分支最新目录；重要相关论文维护一份主文档，已存在则复用，证据缺口按研究价值补核。开展下一项关联研究时同步积累/修订单篇文档，关联报告引用主文档并比较完整学习方式；每轮更新目录、STATE、LOG。其他分支资产的新证据按归属提交待整合，不并发改写对方文件。
已整理首轮资产：[固定目录](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/4bc67c2667d598f36366ad904b1e421793baf484/research/w005_methods/README.md)，GraphECL、Sp2GCL、FB-GCL（3篇），另H/Z项目内部资产（非论文）。本次复用首轮及既有原文/代码记录，保留未核部分，不新增文献研究轮次、训练或选题；此后F-R2新增RGRL、RELGCL主文档，F-R3新增STAR、DCMSL，F-R4新增CaliGCL、CurGL，F-R5新增WCL/TS两篇跨域资产，F-R6新增ASPECT/MHGCL-HA，F-R7新增MUL/IFM，F-R8新增SimGRL/C2F，F-R9新增LCN/Str-GCL/COIN三份历史论文主文档，F-R10新增E²GCL/GCL-LRR及SMHCL（半监督邻近方法），F-R11新增GradGCL/DNGCL/HAGCL/MASS四份主文档，F-R12新增CDLG/GTCA/Local-GCL三份主文档，F-R13新增MERIT/SSD/IDEAL三份主文档，F-R14新增Contrast-Reg/POT/ControlG三份主文档，F-R15新增Architecture Matters/UGCL(ICDM2022)/GraphTCM三份主文档，补充共享PyGCL目标实验（不重复计数）；F-R16新增AutoSSL/PARETOGNN两份邻近图SSL主文档，F-R16以后继续新增多粒度、局部/全局、跨层与动态任务相关资产；当前论文证据数量和适配边界以最新方法索引为准，不以文档数量代表合规方法数量（DCMSL、LCN、Str-GCL、CDLG与E并行重复记录待归并）；开放入口保持。不是要求先整理全库再开始研究。

## 当前部分、轻量研究地图与进展
总体路线 A：分方向深入理解相互关联的成熟方法。仍未达到F方向内综合完成，不预先收敛到第一组候选。
| 关联研究组 | 入口与实际状态 |
|---|---|
| F1 表示与学习职责 | GraphECL、Sp2GCL、FB-GCL、H/Z已完成首组关联研究，CoMM等历史资产可按需复用。未穷尽近邻，保留必要补核。 |
| F2 关系与学习目标 | RGRL、RELGCL完整原文及关联研究完成首轮；RGRL代码/项目反例已核，RELGCL代码待核；GraphECL/H/Z复用。 |
| F3 共同与个体学习 | 首轮完成；STAR、DCMSL及E共享gCooL/HomoGCL/CSGCL/FOSSIL等，DCMSL原文消融待核。 |
| F4 训练过程组织 | 两组完成；CaliGCL/CurGL、WCL/TS及既有GCL资产关联，代码缺口保留。 |
| 互补能力、特征与比较要求 | 三组完成；ASPECT/MHGCL-HA、IFM/MUL、SimGRL/C2F，复用Xue、RELGCL/RGRL、SGCL/NeRS及历史H/Z。保留近邻拓展入口。 |
| 开放式关联论文拓展 | F-R9补深LCN/Str-GCL/COIN；F-R10补深E²GCL/GCL-LRR，新增SMHCL半监督邻近研究；F-R11补深GradGCL/DNGCL/HAGCL，新增MASS多标签邻近研究；F-R12拓展CDLG/GTCA/Local-GCL；F-R13补深MERIT/SSD/IDEAL，完成轻量覆盖检查；F-R14补深Contrast-Reg/POT及邻近ControlG；F-R15补强C1/C2基础任务比较与任务迁移；F-R16补深AutoSSL/PARETOGNN的全局任务权重和共享梯度协调；F-R17补强C-AFGCL/MS-CIA/EA-MGCL多粒度任务证据；F-R18补充HyperGCL、MDGCL-Multiple Diffusion、MHVGCL、UniGCL及同组多跳研究线，并纠正SMHCL标签使用矛盾；F-R19补充SLGGCL、M3SGCL、MS-CIA、EA-MGCL多粒度任务证据和SDCL题录，关键负池/梯度/读出仍待核；F-R20补强DGI、MVGRL、DIMP、DGSI、SPAN、MVMI-FT、GMI/GMI++、SubG-Con节点—全局/邻域/子图任务，复用B的HCHSM；其余入口按各自证据等级保留，不固定下一轮范围。 |
组可调整、交叉、增加或先发展其中特定研究思想，不是固定论文列表与顺序。

## 已完成 F-R1 与质量
[第一轮报告](W005_F_R1_REPRESENTATION_TASK_ORGANIZATION_2026-11-28.md)（固定证据[e66c64ce](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/e66c64ce2d2e17b5a9e1665c64bf24c7fe2ce448/research/W005_F_R1_REPRESENTATION_TASK_ORGANIZATION_2026-11-28.md)）。恢复main和总路线、W005 R4及W002证据；复核Sp2GCL原文/消融，新增FB-GCL完整原文图/式/消融与作者固定代码2c172a7b，重读Suitable H/Z关键损失及FB-GCL历史结果，继承已核GraphECL、Sp2GCL代码及CoMM证据。
- 四种实质不同的完整学习组织：GraphECL跨模型邻域任务与两类真实负、最终单MLP；Sp2GCL跨来源真实实例对比，作者节点代码平均读出；FB-GCL分支关系任务+直接训练融合表示，结构/属性目标共同反向；H/Z不同层目标共同训练一个编码器。不是相同的双路框架或额外损失变体。
- FB-GCL作者TableIV Cora84.47（去分支任务）/84.66（去融合属性任务）/85.00，Computers88.63/88.96/89.61，Photo92.92/93.71/93.71。实际代码归一化余弦指数且该路径无temp、在线属性中心可微、融合及分支联合更新，验证并列取test；非邻居负不等同传统实例负，作者明确与GAE结构重建相关。不能直接作为本项目完整合规训练；保留真实学习职责和直接训练联合表示的思想。
- H/Z特定配方对齐消融两图结果不同且权重/图/读出不同，每臂单encoder seed，不能把某层作用泛化。历史关系组合正目标只替换H正对角、保留非对角真实负；不同位置的同一关系作用并不等价。FB-GCL/GraphECL项目结果单seed历史test-guided，不排名。
- 发展入口：跨表示真实比较协作、直接训练最终联合表示、同一表示承担不同种类的比较。只形成有依据的研究认识和后续入口，未提出新候选、未选择唯一底座、未声称创新/分类增益。
目标达成：F1首轮完成，F整体A部分未完成。覆盖了四种实质不同的完整组织并区分更新、真实负、最终读出及原文/代码；FB-GCL新增证据较扎实，足以进入另一组，而非继续局部变体。未穷尽F1、未重审全部Sp2GCL/FB-GCL代码入口、未运行任何训练。具体边界见报告§4。

## 已完成 F-R2 与质量
[第二轮报告](W005_F_R2_RELATION_COMPARISON_TASKS_2026-11-28.md)（[固定提交 3f73a17b](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/3f73a17b255100eedc519abb90c5f1110e583d06/research/W005_F_R2_RELATION_COMPARISON_TASKS_2026-11-28.md)）。按新资产规范读取B/E/F索引，新增[RGRL主文档](w005_methods/RGRL.md)、[RELGCL主文档](w005_methods/RELGCL.md)，复用GraphECL、H/Z及W005 R3，不重复建档。
- RGRL全局与局部真实参照分布共同更新在线GCN，最终原图预测头前student表示；源目标替代传统实例负，实际代码KL(teacher||student)与论文Eq3方向不同。全局/局部联合在Computers/Photo有作者消融支持；教师稳定性项目反例（每臂一个encoder seed，118历史test-guided）Cora83.5655→81.0839、CiteSeer70.3680→69.3729，不能把更稳定、更低KL当分类提升。公开代码周期评价后的train(False)未见恢复，静态疑点未运行核验。
- RELGCL多距离真实节点集合相对比较，Pair/List是替代实施，较远节点在当前任务为负、在更远比较中可为正；比逐个正对象目标在作者表中有增益（Cora 84.4/84.5 vs 83.4/83.4），扩hop在Cora反而不利。指数和受集合大小影响，阈值达到不等于平均相似度排序；有真实远邻负但未保留传统身份对比。未找到可核实官方代码，实际空集合/采样/严格选参待核。
- 关联认识：不同参照范围的判别学习、真实节点不同任务中的相对角色、不同任务实际作用于最终表示。保留传统节点负的整体约束，不把每个节点在额外任务中的角色固定化；不默认再加hop/KL/教师/负权或继续R3具体候选。未提出新方法、未训练、未定题。
目标达成：F2首轮完成，F整体A仍进行中。两个完整机制与F1桥梁已形成实质关联，原始项目反例与实现边界增强判断；未穷尽近邻、未运行代码、不宣称分类增益或原创，足以进入F3。

## 已完成 F-R3 与质量
[第三轮报告](W005_F_R3_COMMON_INDIVIDUAL_TASK_COORDINATION_2026-11-28.md)（[固定31fa5675](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/31fa56757467a32fc1e6f3a69fa81cbd252c623d/research/W005_F_R3_COMMON_INDIVIDUAL_TASK_COORDINATION_2026-11-28.md)）。按W005规范读取B/E/F索引，新增[STAR](w005_methods/STAR.md)、[DCMSL](w005_methods/DCMSL.md)主文档，直接复用E分支gCooL/HomoGCL/CSGCL/GSC/FOSSIL。
- STAR保留传统节点身份正/真实节点负；跨视图检索topk成员切半为正集合，其他中心集合负，实例/集合共同更新encoder，最终H||S。作者2way5shot Cora/CiteSeer/WikiCS去实例85.07/74.03/85.87、去集合86.95/77.40/86.40、完整88.87/79.43/87.93，非普通冻结全类分类。实际代码默认beta=.1、topk索引无梯度而成员可微；验证只读H，测试拼接并用query特征OT，真实类别划分/relabeling、cached和import疑点均需适配或待核。
- DCMSL固定Leiden社区、原真实节点对比异组分数乘delta（等价logit偏移），同组负保留；共享Z社区均值可微，另做社区双向NCE；同一社区关系同时定义两个任务，最终读原图H。主代码已核，正式出版全文403，作者消融不可见，标部分已核；增强社区索引及NNI上报test等边界记录，不从代码静态疑点推断作者实验。
- F3关联认识：共同关系改变个体学习、多个成员共同承担独立比较、共同学习直接进入最终表示，是不同完整学习方式；共同关系同时参与任务不等于共同任务学出的内容实际动态指导个体。复用E gCooL/CSGCL/HomoGCL/FOSSIL的消融与版本边界，避免重复群体构造研究。
- W004固定原始报告重读：Cora R384三seed开发验证，成员辅助逐对门控85.0000、自身原属性辅助84.9136，+0.0864pp、配对方向不一致；V19新关系差−0.0864；CiteSeer R未胜GRACE H。不能由有/无辅助的正线索宣称成员特异性。保留成熟完整学习思想，不重启V12/V19局部变体。
目标达成：F3首轮完成（关联机制与核心实现）；DCMSL作者表、STAR任务适配与若干实现边界未解决。无新训练、未运行作者代码、未穷尽近邻、未确认新方法贡献。

## 已完成 F-R4 与质量（用户明确暂缓整体综合）
[第四轮报告](W005_F_R4_DYNAMIC_TASK_ORGANIZATION_2026-11-28.md)（[固定c2ca2847](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/c2ca28478547c6b834c366b0b9ed75f3087620b6/research/W005_F_R4_DYNAMIC_TASK_ORGANIZATION_2026-11-28.md)）。新增[CaliGCL](w005_methods/CaliGCL.md)、[CurGL](w005_methods/CurGL.md)单篇主文档，复用W002 CoCLR和E gCooL/FOSSIL、F RGRL既有资产；未做F1–F4整体综合。
- CaliGCL先以分块相似度传统节点对比训练编码器、原属性kNN与图连接训练关系判断器，再交替改变真实节点比较关系和更新判断器监督。作者节点线性F1 Cora85.87/CiteSeer74.13，消融不能隔离交替反馈自身贡献，Photo仅1次交替。源码ZIP定位但未能读取，Eq12/13等歧义、投影和冻结路径待核；后期角色重新划分，不声称原身份负恒定。
- CurGL按每轮当前聚类熵与增长配额让不同节点做实例判别或聚类对比，非只改权重；Cora聚类ACC仅实例72.60、仅聚类71.52、动态78.66。后期真实节点身份负可全退出，k来源未证无类数，聚类结果非冻结线性分类；源码未取得，权重公式/实际更新待核。只借鉴节点任务分配思想。
- F4新增认识：不同任务的产物形成另一任务的真实学习依据、节点随状态承担不同实际比较、任务的参数及时点职责不同；与预定日程、EMA、双步更新有实质区别。历史RGRL clean teacher和W003/W004反例约束代理改善的解释。未构造新候选、未训练或选题。
- **F3事实补正：** E最新DCMSL文档与F存在并行重复。直接核四套作者配置delta=.5/.3/.1/.1，均小于1；上一轮“异社区负权更大”示例仅在delta>1成立，公开配置实际减弱异组相对分母质量，传统真实负仍保留。已在[F DCMSL补正](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/9f5c67455d4d19f7d914eb1070ad0bdf60af31cf/research/w005_methods/DCMSL.md)记录，E不改，待总协调归并。
目标达成：F4首组完成；两篇原文核心与任务边界清楚，具体实现仍有缺口，早期方向三历史未完整恢复。F1–F4均有首轮关联证据，不代表宽泛F方向已充分研究；按用户最新要求不急于综合，不预定方向收敛或新增实验。

## 已完成 F-R5 与质量（保持开放、整体综合暂缓）
[第五轮报告](W005_F_R5_DIFFICULTY_AND_TASK_EMPHASIS_2026-11-28.md)（[固定28b16d08](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/28b16d08fe5004e490a6a8182b4064fb6eda55ca/research/W005_F_R5_DIFFICULTY_AND_TASK_EMPHASIS_2026-11-28.md)）。新增两篇跨域单篇资产，复用B ProGCL/AdNGCL v2、F-R4、RGRL；实际恢复历史direction-3学习进展/可识别性/动态状态报告，前轮历史目录缺口解决。
- [WCL](w005_methods/WCL.md)：CVPR2023，两个不同目标的编码器并行学习，辅助距离差任务与主加权去偏对比；相对距离权在1–2之间（分母非零），辅助难而主较能区分的对象权较高。作者图像线性CIFAR10/100主92.71/69.09、辅75.61/41.61。非GCL，主任务仍负权；tau_plus依赖同类先验，原文Alg1分支符号对调，源码、detach及实际校正边界待核。
- [TS](w005_methods/Temperature_Schedules.md)：ICLR2023，保留普通真实实例对比，全局预定温度余弦振荡；无显式群体任务/在线进展反馈。作者SimCLR长尾线性61.86→65.03（CIFAR10-LT）、31.20→33.28（CIFAR100-LT）；简单随机/阶跃亦有提升，作者结果非节点分类。固定3ac1db63 SimCLR主代码确认正/负同温、t_max200对应整周期400；MoCo/评价实现未核。
- 关联认识：不同模型/任务形成的能力可作为比较依据（WCL），同一实例任务的竞争侧重可通过简单参数日程改变（TS），与实际候选数量调度、角色重判、节点任务转换不同。不是发现新方法或证明分类增益。AdNGCL No Gate十图平均下降.13pp、No Swap下降.21pp，累计曝光不匹配；RGRL/W004反例保留。
- 历史DoCL依赖真实目标残差和全数据预测动态，DIHCL历史难度平滑不等同此机制。单节点loss变化可由其他节点/视图/池引起，不直接等于独立节点学习进展；不因此否定所有状态反馈，不重启旧DoCL/EMA变体。
目标达成：F4第二组完成（新两篇跨域完整思想和已有GCL真实机制关联），无新增GCL作者效果或训练，WCL代码/TS部分实现待核。五轮轻量检查：已覆盖多种实际任务组织与状态反馈；继续只围绕困难度、温度或EMA易局部收窄。按用户最近要求整体综合暂缓，保持F4必要补核与其他入口，不定题。

## 已完成 F-R6 与质量（整体综合暂缓）
[第六轮报告](W005_F_R6_COMPLEMENTARY_LEARNING_TASKS_2026-11-28.md)（[固定99bf5efe](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/99bf5efe0a18fd100e6bc2f26fa9f3114d01bbda/research/W005_F_R6_COMPLEMENTARY_LEARNING_TASKS_2026-11-28.md)）。恢复F1/F4、W002 CoMM及历史direction-3 ASPECT证据，新增两篇直接GCL单篇资产。
- [ASPECT](w005_methods/ASPECT.md)：arXiv:2604.01878v2预印本，明确与v1鲁棒minimax主框架区分，普通ASPECT不需ASPECT-S。原/增强低高频通道共享投影，融合Z直接接受真实节点NCE；各通道成本detach，只提供软融合目标，门控BCE；不能自动认定输入梯度也detach或各路直接独立NCE。作者Cora/PubMed global87.49/86.93、无PolicyReg87.15/85.40、完整88.94/87.75（60/20/20协议）。原文HTML已核，PDF访问失败、公开源码未取得，实际候选采样/梯度与选择待核。
- [MHGCL-HA](w005_methods/MHGCL_HA.md)：正式Pattern Recognition2026，预览及固定bb86fc6c实际核心代码已核。MV多个参数块不同传播范围，默认2V只保留首尾（Cora8范围、hidden32输出64维），默认loss_type2首头对其余头的身份NCE；普通真实节点负、无单独投影、共同Adam、无dropout训练损失选encoder，冻结拼接读出。非每头不同语义任务，20随机划分非20独立encoder。正式全文403，作者消融未得，不填猜测数字。
- 关联认识：不同表示共享同一身份任务、不同表示的比较表现提供融合依据、不同部分/完整任务直接训练最终表示（CoMM/FB-GCL）是不同完整方式；不把多头、拼接、较低loss或代理差异当互补语义证据。结合W004成员vs自身辅助强替代、H/Z位置效应、RGRL稳定性反例，保留任务组织与实际最终判别能力的联系。CoMM沿用W002完整核查，不重启旧候选。
目标达成：互补能力首组完成。ASPECT原文与MHGCL代码证据互补但各有缺口，未穷尽近邻、未运行/新增训练/正式选题、未确认新贡献；不做F总体综合。

## 已完成 F-R7 与质量（整体综合暂缓）
[第七轮报告](W005_F_R7_FEATURE_LEARNING_AND_COMPARISON_REQUIREMENTS_2026-11-28.md)（[固定72f57185](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/72f57185d2f1cefd2aba0c9ed42ddcbd753b28a3/research/W005_F_R7_FEATURE_LEARNING_AND_COMPARISON_REQUIREMENTS_2026-11-28.md)）。恢复W005 R3、旧A路线MUL、B SGCL/NeRS及H/Z证据；新增一篇直接GCL与一篇跨域资产。
- Xue等ICML2023特征抑制研究：特定理论模型和受控图像实验支持易区别非类别特征抑制较难类别特征；不直接外推真实同配图，其有标签联合方案不适配。
- [IFM](w005_methods/IFM.md)：NeurIPS2021原文及MoCo实际核心代码bcec4c38。原真实实例任务+正相似度减epsilon/负相似度加epsilon的修改任务，作者ImageNet100线性80.5→81.4。统一epsilon的精确等价：l=log(1+R)，l_eps=log(1+cR)，c=exp(2epsilon/tau)；固定一行的梯度整体按c(1+R)/(1+cR)缩放，不改变行内负样本相对竞争或直接删除特征维度；整批仍可能改变更新方向。不能把统一margin当新的特征选择机制。发布脚本参数不一致、线性脚本静态问题与严格独立测试边界已记录，未运行。
- [MUL](w005_methods/MUL.md)：IJCAI2022，旧C1-149，复核原文框架及消融，属性权重P、动态关系图S、图内/跨图真实节点身份对比联合。Cora/CiteSeer/WikiCS/Computers完整83.85/72.87/79.56/87.98；去跨图82.94/71.65/77.59/87.10；去图内82.58/72.10/77.58/86.32。源码未取得、部分PDF截图受限，公式提取及实际冻结读出待核。包含重构型属性权重学习，非单一表示机制，不默认转向增强/重构。
- 关联认识：区分行内整体权重变化、真实比较对象/要求变化与输入/表示变化。SGCL/NeRS共享证据和H/Z、W004历史反例支持进一步理解真实关系要求、学习位置和最终表示；没有图上新特征抑制验证、训练、选题或新贡献。
目标达成：完成两项相关方式的具体机制补核，IFM等价分析有实质增量；MUL与同一表示主题联系较间接，严格读出、图内目标及源码仍有缺口。没有充分证明真实图中哪些类别相关特征受到抑制。按用户要求继续开放、不急于总体综合。

## 已完成 F-R8 与质量（整体综合暂缓）
[第八轮报告](W005_F_R8_RELATIVE_AND_RELATIONAL_COMPARISON_TASKS_2026-11-28.md)（[固定354d0112](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/354d0112e6a1e3dca4e60a21c2d1d2e5f7b81bc5/research/W005_F_R8_RELATIVE_AND_RELATIONAL_COMPARISON_TASKS_2026-11-28.md)）。恢复F RELGCL/RGRL/IFM及B SGCL/NeRS、H/Z与历史证据；新增两篇直接GCL单篇资产。
- [SimGRL](w005_methods/SimGRL.md)：2023正式原文完整核心，原图单层GCN、每anchor一阶邻居正与全图随机真实节点负的triplet hinge，Adam联合更新H、线性评价。距离差达到margin后该triplet梯度停止（非节点完全停止）；未明确范数约束、Eq3未排除自身/正例、空邻域及多负实现待核。作者Cora/CiteSeer/PubMed84.8/72.7/80.7，随机与非邻居负结果近，更多负仍有收益。无代码，十次classifier非十encoder seed。真实节点负采样但无普通同ID跨视图身份NCE。
- [C2F](w005_methods/C2F.md)：TNNLS2024题录与arXiv:2212.06423v1原文/消融，原图及多强度增强共享GAT、真实节点负在各比较共享，粗身份目标和原图自生成关系目标用同一M×(K+1)预测矩阵；最终原图冻结读出。作者稿TableIV PubMed/Computers/Photo普通79.02/75.72/87.95、coarse79.70/76.38/89.39、fine79.78/77.03/89.76、完整81.10/77.79/89.88，普通与完整增强不同。正式全文直开失败，源码未得，Eq12印刷CE方向反于Eq2、目标detach/key更新待核。粗目标真实实例竞争仍有，细任务真实异ID负也可有目标质量，不能视为恒定负权或全部纯排斥。
- 新增认识：有限距离要求与集合比例要求/IFM统一行权并非同一行为；同一批真实节点可以既是实例竞争对象又是关系参照；若正常固定目标前向CE，p−J与固定非负负权有实质区别，但C2F实际梯度未证。结合RGRL clean teacher、H/Z与W004历史对照，不将约束满足/关系保持直接当分类增益。
目标达成：两项完整作者机制及实验核查完成，源码、C2F正式版/实际CE方向和梯度仍有重要缺口，不宣称已认证可直接运行的合规完整底座或新方法。未开展新实验、选题、方向整体综合。

## 已完成 F-R9 与质量（开放式论文拓展）
[第九轮报告](W005_F_R9_OPEN_LITERATURE_EXPANSION_2026-11-28.md)（[固定a0ad7dd0](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/a0ad7dd09abd61ab7c6a0dc407d2f53958fec3e3/research/W005_F_R9_OPEN_LITERATURE_EXPANSION_2026-11-28.md)）。按用户最新定位，恢复三方向目录和历史C1记录，多个相关查询拓展九项重点入口，LCN/Str-GCL/COIN三篇均为历史已有论文的机制补深与新增F主文档，其余六项分证据层次保留，不等同九篇新论文或完整深读。
- [LCN](w005_methods/LCN.md)：输入映射—浅层、浅层—深层真实节点对比联合更新同一GCN，最终深层读出；Wide再加原图/增强深层比较。固定代码56390966的if dataset == 'PubMed' or 'DBLP'条件恒真，Wide实际各数据均走half_CL单向路径；基本版仍双向。保留历史原文证据，本轮正式全文403、作者消融未取，不填猜测结果。
- [Str-GCL](w005_methods/Str_GCL.md)：原GRACE及真实节点负保留，辅助规则表示自身对比、主辅均值协方差匹配共同训练，最终仅原图GCN；固定ff89406d规则正尺度在正常归一化中相消，实际经分布匹配影响主编码器，辅助规则输入可训练而非固定外部赋权。作者Cora/CiteSeer/Photo完整84.89/73.58/93.90，去cross83.73/72.19/93.16；Cora仅规则不优于原GRACE。无无规则同容量强替代，不认定规则特异因果。
- [COIN](w005_methods/COIN.md)：正式全文核心不同模块职责及身份对比；公开5c6537fb主encoder、ib、生成器三个优化器，实际主编码器仅身份任务、ib学习detach主投影，生成器对比路径的输入detach使该项不能反传生成器，保留正则路径；公开部分生成类缺失、真实类数输入影响待核，逐epoch最大test及Optuna违反独立测试。原文设计与静态实现分开，作者表逐格未取、未重跑。
- 其他相关入口：GCL-LRR、HAGCL、MHVGCL、SLGGCL、MTGCL、E²GCL，详见报告§1各自证据与历史来源；另保留外围检索记录。三项完整学习方式与F1/F4、历史H/Z及W004证据有联系，不设为后续固定边界或新候选。
目标达成：机制补深与论文入口拓展并行，未穷尽F、未做整体综合/具体方法构思/正式选题、未运行训练。各自源码、全文与评估边界保留。

## 已完成 F-R10 与质量（开放式论文拓展）
[第十轮报告](W005_F_R10_OPEN_LITERATURE_EXPANSION_2026-11-28.md)（[固定196c5c82](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/196c5c82ca1f11d336cfa5b359b2b79b6353447f/research/W005_F_R10_OPEN_LITERATURE_EXPANSION_2026-11-28.md)）。恢复共同指导、B/E/F最新索引和历史C1；以代表性任务覆盖、多个层级任务、观察间比较安排等为开放入口，新增三份主文档，其中两篇历史论文补深，一篇半监督邻近方法。
- [E²GCL](w005_methods/E2GCL.md)：ICDE2024旧C1-070，传播属性覆盖、加权真实代表、局部观察与原图最终读出；原文/作者消融已核。Table VI约40%代表方案与全节点重要性增强结果相近（Cora84.06 vs83.91，CiteSeer71.86 vs72.14）。理论梯度近似省略负项；实际负池与权重实现未核、技术报告不可得。不与B E2Neg混名，不将训练覆盖等同类别可替代。
- [GCL-LRR](w005_methods/GCL_LRR.md)：正式UAI2026题录、arXiv v2旧稿实例/原型/整体低秩任务，另有训练后KH/λmax读出。正式全文下载失败；固定3d92b5c5公开主训练/原型脚本与论文三目标不一致，未核类数和可执行完整机制。C1-042已在历史索引，纠正R9未确认精确题名状态；不复启几何正则路线。
- [SMHCL](w005_methods/SMHCL.md)：ECAI2025，多跳视图随机中心对比其余；均匀/对称/一致归一化时与全对平均期望相同。Eq15有真实标签分类损失，半监督邻近，不计合规无监督效果；未核代码。
- 七项其余入口：GradGCL、PiGCL、Feature-Universal Graph Contrastive Pre-training、multiple information fusion、structural entropy GCL、dual random walks contextual integration、adaptive degree bias，证据等级详见报告；不算七篇深读或全新发现。保留前轮HAGCL/MHVGCL/SLGGCL/MTGCL等入口，非必读列表。
目标达成：继续扩展完整学习方式及文献关联；无新训练、方案构思、正式选题或整体综合。正式版/源码/协议缺口已记录，覆盖质量可按需检查，不以十轮作为收敛判据。

## 已完成 F-R11 与质量（开放式论文拓展）
[第十一轮报告](W005_F_R11_OPEN_LITERATURE_EXPANSION_2026-11-28.md)（[固定495d0a41](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/495d0a415cebc653d9113ee7c7507dac04436458/research/W005_F_R11_OPEN_LITERATURE_EXPANSION_2026-11-28.md)）。恢复B/E/F目录、共同指导与历史索引；三篇旧C1补深、一篇新增关联入口，四份新主文档。
- [GradGCL](w005_methods/GradGCL.md)：ICDE2024正式全文，基础表示对比联合当前表示梯度对比。TableVII GRACE Cora82.86→83.08、CiteSeer71.53→71.92、PubMed86.70→86.21；Eq.6符号、Eq.19正项、梯度可微路径及官方实现待核。非历史梯度方向复启。
- [DNGCL](w005_methods/DNGCL.md)：FR2025正文索引片段、Alg.1/Eq.13–15与消融；观察身份判别、输入—表示差异比例及节点—图目标；Cora85.5/CiteSeer77.4，腐化负非真实传统节点负；全文直开/代码/零分母与MI符号待核，邻近方法。
- [HAGCL](w005_methods/HAGCL.md)：PR2026预览+固定403da187主代码；真实节点对比、方差、跨视图相关约束，辅助掩码分优化器；原图冻结读出。默认add_edges=None，高阶边不启用；重建不入主loss、边选择索引路径和作者正式全文/消融待核。不默认增强主线。
- [MASS](w005_methods/MASS.md)：IJCAI2026全文+固定d109bc8a；多语义原型任务经共享GCN影响最终属性/结构拼接，真实异节点ReLU余弦负；预训练头数由真实类数决定、下游MLP、代码KL input非log-prob。多标签邻近，不计合规基线。
- 关联认识：当前任务产物也可学习、观察差异与一致性有不同职责、梯度路径须和实际优化器更新对应、训练辅助语义空间未必直接读出。与已有F1/F2/F4及E共同学习资产关联，不设新候选。额外五项题录/摘要入口见报告；非固定后续范围。E最新目录另有LCN/Str-GCL，与DCMSL同列待总协调归并。
目标达成：本轮四份主文档均有具体机制内容、证据等级分开；未全部核毕，非全新四篇或全部合规。无训练、正式选题、方法构思或方向整体综合。保持开放拓展。

## 已完成 F-R12 与质量（开放式论文拓展）
[第十二轮报告](W005_F_R12_OPEN_LITERATURE_EXPANSION_2026-11-28.md)（[F-R12固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/9bd66acaa9720f36390077a39cbba6bbefc9697b/research/W005_F_R12_OPEN_LITERATURE_EXPANSION_2026-11-28.md)）。恢复共同规范及最新B/E/F目录、相关历史C1记录；新增三份节点级方法主文档，GTCA为历史C1-047补深，CDLG有历史线索，不计三篇全新发现。
- [CDLG](w005_methods/CDLG.md)：arXiv v1、固定32b1c1f7作者代码；邻域路由通道、同ID同通道正、真实异节点与异通道两类负；实际 sigmoid-cosine BCE，置换未排除自身，拼接冻结线性。TableII 82.5/73.6/81.5（Cora/CiteSeer/PubMed）；无充分独立任务消融，通道区别不证明统计独立；正式出版全文未取。
- [GTCA](w005_methods/GTCA.md)：AAAI2025正式全文与固定635898be代码；两编码器当前关系与固定拓扑近邻交集、共享节点对比任务及归一化加权读出。Table4完整Cora/CS/Photo82.5/92.5/90.5；分块全局列索引偏差、空集合跳过、拓扑不可达初始化边界。冻结线性主代码核查，未运行，不同于B GCL-GT与E CL-GCL。
- [Local-GCL](w005_methods/Local_GCL.md)：arXiv:2212.04604v1全文，局部邻居指数正质量和全体真实节点核近似竞争；核空间汇总不是普通群体中心，非删减真实候选。Table6 origin/max/weighted详见文档；不等同普通跨视图身份正，核参数印刷、实际log保护/源码/正式发表与评估待核。
- 关联认识：节点身份与通道判别可有不同职责、不同编码器可以共同构造和承担任务、全部节点参与不等于每对显式计算。三项都保留证据及任务边界，不设新候选。C-AFGCL/GLPACO/SLGGCL/SSD仅预览/摘要；C-AFGCL含属性重建，不默认适配。MTGCL已有E主文档，MDGCL已有B主文档；只引用不重复。E/F既有重复记录仍待总协调归并。
目标达成：三份完整框架原文研究、两份固定核心代码；不等同三项均可复现或全部严格合规。无训练、选题、具体方案构思、整体综合；保持开放拓展。

## 已完成 F-R13 与质量（开放式论文拓展）
[第十三轮报告](W005_F_R13_OPEN_LITERATURE_EXPANSION_2026-11-28.md)（[固定57d0d50c](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/57d0d50c184624e6c099a79b7620dc0e1a752e92/research/W005_F_R13_OPEN_LITERATURE_EXPANSION_2026-11-28.md)）。恢复B/E/F最新目录、共同规范及相关历史记录；补深三项已有认识/入口，新增三份方法主文档。
- [MERIT](w005_methods/MERIT.md)：IJCAI2021正式全文Eq1–11及作者代码迁移TrustAGI-Lab/MERIT@f36e9a99。在线predictor跨模型对EMA key做同ID正/真实异节点负；在线两观察另做同/跨侧真实竞争，联合更新online，target参数EMA，最终原图+扩散GCN preprojector向量相加冻结。代码CV合并分母，论文分别两log；BN buffer非EMA、每步2000连续裁剪、公开test-max早停/选择均记录。作者Table3 CiteSeer/Photo完整74.0/87.4、无跨网络73.8/87.0、无跨视图73.6/87.1；m=0也可有良好结果，不证明历史本身有效。非去负方法、未复现。
- [SSD](w005_methods/SSD.md)：TKDE2026正式摘要与公开56e1da63 examples/main.py/models.py主路径，原图和仅自环图共享online/EMA模型，真实邻居/自身正、真实节点竞争包含自身与正、正负空间归一化不同；在线MSE可训练，冻结teacher MSE无参数梯度。一般同配图冻结原图GCN，下游线性、10次probe非10 encoder seeds；未明确eval模式。正式全文/消融、其他入口及最终版本对应待核，不把摘要两块直接等同共享代码。
- [IDEAL](w005_methods/IDEAL.md)：TKDE2024旧C1-151，正式题录摘要与99c4b284转导代码。共同保留边加自环为正、其他真实节点负，正负分别归一BCE，主目标为跨视图边关系重构；普通InfoNCE虽定义未被主路径调用，最终原图冻结线性。正式全文/消融和PPI未核；邻近参考，不重启重构/预测。
- 关联认识：教师真实竞争与在线任务并存、任务产物实际梯度/参数职责、真实关系目标与普通负权不同。复用RGRL项目反例及历史D&C，额外DAMR/TAG2M/cMLPs/GCFormer分证据等级记录，不计深读。E新增CDLG重复与LCN/Str-GCL/DCMSL一并待协调。
目标达成：三份有具体框架内容的资产，MERIT原文和代码证据较完整，SSD/IDEAL主要代码证据且正式表缺失；不计全部新发现/可复现/合规。R9–R13五轮轻量检查：新增16份图相关文档，但历史补核、邻近和部分证据占一定比例，不能替代直接完整同配节点GCL证据。后续开放拓展适当提高直接任务、可读原文/作者实证和必要实现的比重；复用其他分支，非固定蒸馏专题，非总体综合或收敛判据。未训练、未构思、未选题。

## 已完成 F-R14 与质量（开放式论文拓展）

[F-R14固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/b76d31c6329c8076cb43ec026ccb7e9e08f00a43/research/W005_F_R14_OPEN_LITERATURE_EXPANSION_2026-11-28.md)；[Contrast-Reg@9d8cecdd](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/9d8cecddf2526ea821c412171e1981be3aec6cdc/research/w005_methods/Contrast_Reg.md)、[POT@023edae6](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/023edae6e89c5ee96ca84b1fe1c67f9376b8229d/research/w005_methods/POT.md)、[ControlG@8b5f6ca5](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/8b5f6ca563c77aa40e5e0a3d4977bf95983d5afc/research/w005_methods/ControlG.md)。落实R13轻量质量检查，补深两项直接GCL插件及一项关联SSL任务调度研究，均有原文/作者稿完整核心证据，不计三篇首次发现。
- Contrast-Reg：正式全文Eq7、Alg1、Table1/5/6；保留原节点对比，增加同随机参照方向的原始/腐化二元判别，辅助判别不等同类别语义；GCA结果、简单归一化/weight decay对照及范数解释边界已记。官方实现未获。
- POT：正式全文Def1/2、Eq3–5、Alg1及Table2；复用历史C1-001和PHASE4完整机制记录，补核固定ad4910b9 GRACE核心代码。原Z身份对比、H平均负差向量辅助稳定判别共同反传，代码Wcl未detach。历史理论索引问题保留，新核第二层边界依赖固定原图H及采样邻接、批次裁剪；GRACE引文图train.py传(train,val,test)而eval.py按(train,test,val)解包，实际公开路径存在测试选epoch及返回真实验证指标的问题，不推定论文所有实验使用此路径。未训练/复现。
- ControlG：ICML2026正式题录及作者稿Eq2–11/Alg1–2/Table1–2/App.D.1/D.3；共享参数按任务block分时训练，状态测量、计划份额与实际执行差额反馈有别于同期加权。原五目标含预测/重建、节点—子图对比等，无普通真实节点身份负，故为邻近机制参考。正式raw PDF及官方代码未核，作者结果不证明GCL专用分时方案有效。
- 额外GraphSculptor/CAMEL/SNGCL/HAUL/Architecture Matters按证据等级保留；不重复建档或把题录算深读。F当前33篇图相关（含邻近）、3篇跨域及1份H/Z内部资产，非全局去重计数或合规基线数。继续开放拓展，优先直接无监督节点GCL原文与实际学习机制，既不固定辅助正则/调度/梯度路线，也不整体综合、选题或训练。阶段转换由用户决定。

## 当前阶段校正（2026-11-28，用户最新反馈）
用户明确当前仍处于该方向的论文拓展阶段。F当前属于W005整体A部分，重点继续拓展相关成熟GCL论文及其完整学习方式，建立/完善可复用单篇资产和关联认识；不进入具体方法构思、优先级收敛或整体综合。F-R1–R8成果全部保留，但每轮的关联研究组和后续入口不是限定搜索范围、结束某类研究的依据或正式研究方向。已有论文充分理解后，仍可沿相关方法的发展脉络继续扩展，也可主动寻找尚未充分覆盖的独立学习方式。不要因本轮出现某个有价值认识，就默认下一轮必须围绕它发展；不把论文数量、轮次或暂时覆盖作为完成判据。优先真实GCL，必要时补跨域机制；不因源码暂缺或相关先例已有而过早排除整个方向。该安排为研究定位校正，不新增研究轮次。

## R14后学习任务组织专项覆盖初步复核（2026-11-28，当前有效）
用户询问是否像负样本方向的假负/困难负专项复核一样检查F各研究主题覆盖。已实际恢复B专项报告、F/B/E目录及历史索引，并开展定向外部检索；详见[专项覆盖审查](W005_F_COVERAGE_AUDIT_2026-11-28.md)（[固定ea4a7ec2](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/ea4a7ec211294640288edc4b4b1d4593a3cdae1b/research/W005_F_COVERAGE_AUDIT_2026-11-28.md)）。
独立判断：33份图相关论文资产不等于各核心主题充分覆盖。表示分工、多视图/组合任务已有较广证据；任务自身与基础框架、任务互补/重复/干扰、逐节点任务选择及动态过程的系统覆盖不足。初步核查发现GraphTCM、AutoSSL、PARETOGNN、WAS等此前未系统纳入的图SSL脉络；WAS原文Table1明确fine-tuning，邻近而非直接合规；Architecture Matters、InfoGCL、UGCL(ICDM2022，区别B的同名UGCL)、AUAR、OS-GCL、WGCL等历史重要入口及统一基准的任务/目标证据需要按价值补足；ASP2023/2025等已由E建档直接复用，GraphSculptor明确多图实例选择而非单图节点训练覆盖。
建立临时专项地图C1学习任务本身与不同比较要求、C2多任务联系与协作、C3表示学习职责与最终表示、C4个体共同及多粒度学习、C5节点任务分配与参与、C6学习过程与任务动态组织。它们是查漏补缺索引，可交叉/调整，非固定论文选题或互斥方向，不替代原F1–F4关联组。详见报告§2/3各专项证据、已核与缺口。尚未逐专项完整审查，不能宣布覆盖充分；本次不计新精读轮次、不新增单篇主文档，保持既有R1–R14成果。

## 已完成 F-R15 与质量（C1/C2专项补强）
[第十五轮报告](W005_F_R15_C1_C2_TASK_COVERAGE_2026-11-28.md)（[固定4b4c5f7b](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/4b4c5f7b075a563789a8a96360b7db19b6ea45e6/research/W005_F_R15_C1_C2_TASK_COVERAGE_2026-11-28.md)）。恢复前轮覆盖审查和F/B/E目录；补核PyGCL统一实验对象与目标（B已有基准资产，不重复建文档），新增Architecture Matters、UGCL(ICDM2022)、GraphTCM三篇主文档（均有此前入口，非三篇首次发现）。C1补充同框架下L-L/G-L与InfoNCE/JSD/Triplet的作者对比、显式正向任务与编码器隐式能力、可变范围参照及真实负比较；不把不同目标各自调参结果当固定条件因果。Architecture Matters代码uniform实际保留跨视图同ID项于分母，预训练未用class_head但构造传真实类别数；UGCL作者稿与固定训练/读出代码的(I+A)^n和A^n不同，最终只读主编码器，验证隔离与早停边界保留。C2 GraphTCM方向性跨任务探头和固定表示组合，不等于共享编码器联合训练；作者主任务池非传统真实身份负GCL，公开Combiner属性命名、组合目标、默认MLP/拼X与原文不完全一致，未认证复现。正式原文/作者稿与静态代码证据及作者实证分开，未运行。
覆盖判断：C1代表性基础证据更实，仍有InfoGCL、AUAR、OS-GCL及Architecture Matters相关工作的真实缺口；C2已从组合配方拓展到任务关系测量和作者多任务比较，AutoSSL/ParetoGNN原文及直接GCL协作对照仍待补。C3/C4关联增量不视作完整专项，C5/C6保留独立检查。当前40篇图相关方法主文档（含邻近）、3篇跨域、H/Z内部资产；不据数量宣布覆盖充分。专项审查报告已追加进度，不覆盖历史记录。未训练、未构思、未选题、未整体综合。

## 已完成 F-R16 与质量（C2任务协作第二组）
[第十六轮报告](W005_F_R16_C2_TASK_COLLABORATION_2026-11-28.md)（[固定23762907](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/2376290723f63bf6ccceadfc0b0d77c68f001fcb/research/W005_F_R16_C2_TASK_COLLABORATION_2026-11-28.md)）；[AutoSSL@97d009e6](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/97d009e66bd0cd0b3cb6b5feb58a4ef007eca3ae/research/w005_methods/AutoSSL.md)、[PARETOGNN@5ea1aa45](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/5ea1aa45dfba809f797fe17109f7594597c972fe/research/w005_methods/PARETOGNN.md)。恢复R15、C1–C6覆盖审查及B/E/F最新目录，沿GraphTCM比较项补深AutoSSL/PARETOGNN完整原文与固定作者代码，未运行。
- AutoSSL：ICLR2022五项任务共享一层GCN；一项DGI对比（corrupted feature负），四项预测/节点对关系伪目标。ES以CMA-ES搜全局λ；DS用伪同配性外层目标做单步元梯度在线调权。代码KMeans伪类数5/10、λ逐项限制[0,1]但不sum-normalize；论文理论为二元平衡条件，实际多类soft cluster，保证不可直接照搬。作者分类大多优于单任务，但Photo-ES略低、Computers-ES持平；labels不参与task search。不是传统节点身份负GCL。
- PARETOGNN：ICLR2023五任务（FeatRec、TopoRec、RepDecor、MI-NG、MI-NSG）共享GNN及任务头；每step按共享encoder梯度用MGDA求min-norm凸组合。MI-NSG保留真实节点身份负，另四项包括mask reconstruction、edge prediction、corrupted DGI和decorrelation。代码MGDA只协调共享encoder梯度，task heads经加权总loss更新；权重允许为0，不保证每项每步都有梯度。作者节点分类avg rank1.9、w/o Pareto2.1；更明显收益在其他下游任务，具体数据有反例。代码小图评估20/80+CV与论文10/10/80描述不一致，未复现。
- C2机制区分更清楚：GraphTCM测跨任务线性迁移/后融合；AutoSSL以全局伪同配性代理搜任务权重；PARETOGNN以共享encoder梯度每步协调；CurGL是节点级任务切换；ControlG是训练block时间分配；直接GCL已有固定联合任务（MERIT、Contrast-Reg、POT、Str-GCL、FB-GCL、HAGCL、DNGCL、COIN及E ASP/AMPGCL等）。这些是不同控制层级，不能统称多loss。
- 直接GCL任务协作仍有高价值未补证入口：C-AFGCL（F-R10摘要/出版社预览，local/global对比+self-information reconstruction，全文/代码缺）、EA-MGCL（E已有摘要审查，三层对比，实际负池/类数/代码zip缺）。复用CurGL和E文档，不重建。C2尚不能判充分；尤其在保留传统节点负、不以mask reconstruction/预测为核心、冻结线性分类条件下，直接GCL多任务匹配实证不足。未训练、未选题、未构思、未整体综合。

## 已完成 F-R17 与质量（C2直接GCL多任务协作第三组）
[第十七轮报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/ab4fe16b813e2ca3ae621e711c6c2a59b2d0aecb/research/W005_F_R17_C2_DIRECT_GCL_TASK_COLLABORATION_2026-11-28.md)（[固定ab4fe16b](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/ab4fe16b813e2ca3ae621e711c6c2a59b2d0aecb/research/W005_F_R17_C2_DIRECT_GCL_TASK_COLLABORATION_2026-11-28.md)）；[C-AFGCL@34f119cc](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/34f119cc6054aef442a7a03f0904bddf60f6bf82/research/w005_methods/C_AFGCL.md)、[MS-CIA@a7ffcbcd](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/a7ffcbcd9714c5a128bb06561b79e31d5c7d6b91/research/w005_methods/MS_CIA.md)。恢复R16、F专项覆盖地图及B/E/F最新方法目录；补充C-AFGCL正式出版方摘要/引言/框架片段、MS-CIA作者摘要/正式题录，并复用E的EA-MGCL审查补读ScienceDirect正式出版页。未取得C-AFGCL/MS-CIA全文公式与官方实现；EA-MGCL代码ZIP及完整损失仍不可读，明确保留部分证据。
- C-AFGCL：作者描述局部邻居正/其他真实节点负的instance-discriminative任务、global propagation matrix高阶信息补全、attribute reconstruction自身信息补全。真实负保留但正对象由同ID改为邻居；全局分支负池/具体公式未知；重建是辅助任务，不应被压成纯对比。作者摘要称六图节点分类较GRACE/AFGRL平均+1.05/+1.06pp，未取得逐图表和冻结线性/测试隔离。
- MS-CIA：作者摘要确认injective node augmentation及subgraph/graph/node三粒度目标；正负对象、共享参数、真实节点负、类数和冻结线性读出未知。它是重要多粒度候选，但当前不计合规机制已核。
- EA-MGCL：出版页进一步确认attribute masking/edge dropping、multi-layer information weighting encoder augmentation、node/node-community/community三类对比任务；未改变E旧报告中社区数、正负池、三项联合梯度、类数及冻结评价未知的结论。
- 对照既有MUSE、ASP、AMPGCL、MERIT、Str-GCL、Contrast-Reg、POT、HAGCL、CurGL、MHGCL-HA：区分同ID多视图、多粒度不同对象、主对比+辅助任务、逐节点任务切换及梯度/时间协调。尤其MHGCL-HA默认是同一身份InfoNCE跨多个头，不应称多种独立任务；CurGL聚类任务可能不再保留传统实例负。
- C2仍未充分：直接GCL已有多种任务组织先例，但C-AFGCL/MS-CIA/EA-MGCL多粒度任务的负池、类数和冻结评价证据不完整；不能据摘要宣布适配，也不能因其存在就关闭任务协作方向。未训练、未复现、未选题、未提出新候选、未整体综合。当前40篇图相关方法主文档（含邻近/部分核查）、3篇跨域及H/Z内部资产，非40篇合规基线。

## R18 已完成 — 局部/全局/多尺度任务组织关联拓展（2026-11-28）

报告：[W005_F_R18_LOCAL_GLOBAL_MULTISCALE_TASKS_2026-11-28.md](W005_F_R18_LOCAL_GLOBAL_MULTISCALE_TASKS_2026-11-28.md)。新增HyperGCL、MDGCL（Multiple Graph Diffusion）、MHVGCL、Topology-Preserving Hypergraph GCL四份单篇文档；修订SMHCL标签使用矛盾；更新方法目录与C2覆盖地图。明确区分“多种视图+单一节点身份任务”与“多个跨视图节点级任务”。HyperGCL三项跨视图节点目标明确但总训练目标含真实标签CE；MDGCL扩散视图仍使用单一local-local节点InfoNCE；MHVGCL与UniGCL/SMHCL同组多跳研究的完整负池/训练约束仍有缺口。无训练、方法构思、选题或整体综合。

## R19 已完成（部分）— 直接多粒度 GCL 任务对象与负池补证（2026-11-28）

报告：[W005_F_R19_MULTIGRANULAR_TASK_OBJECTS_2026-11-28.md](W005_F_R19_MULTIGRANULAR_TASK_OBJECTS_2026-11-28.md)。补充SLGGCL的local-local/local-global MI任务主张；M3SGCL的多结构/采样子图视图、online/target和多路径subgraph-level loss；MS-CIA的InfoNCE节点实例与JS node-graph二级分类线索；EA-MGCL的community center matrix、density-based与pooling任务片段；SDCL正式题录。更新MS-CIA文档、方法目录和C2覆盖地图。未取得完整损失/作者代码或关键负池证据，不补写anchor/positive/negative、共享梯度或冻结读出。R19部分完成，C2未判充分。未训练、未构思、未选题或整体综合。

## R20 已完成 — 节点—全局、节点—邻域与节点—子图任务拓展（2026-11-28）

报告：[W005_F_R20_NODE_GLOBAL_SUBGRAPH_TASKS_2026-11-28.md](W005_F_R20_NODE_GLOBAL_SUBGRAPH_TASKS_2026-11-28.md)。

新增8份单篇方法文档：DGI、MVGRL、DIMP、DGSI、SPAN、MVMI-FT、GMI/GMI++、SubG-Con；HCHSM复用B分支主文档。补足 node-global、node-neighborhood、node-subgraph 三类对象及其不同训练组织。确认本批方法的负关系主要为 corruption/product-of-marginals、错配 node-subgraph pairs，或服务于 edge reconstruction 的非边节点对；不能把它们混称为传统节点级真实负样本。DGSI、MVMI-FT、GMI含重要结构重构项；GMI与MVMI-FT公开代码存在test-selection边界。R20完成本轮选定文献簇的补强，但F整体覆盖及C2仍未完成。未训练、未构思、未选题、未整体综合。

## R21 已完成 — 节点—邻域/子图、多图 local-global 与层次任务拓展（2026-11-28）

报告：[W005_F_R21_NODE_SUBGRAPH_GRAPHLEVEL_TASKS_2026-11-28.md](W005_F_R21_NODE_SUBGRAPH_GRAPHLEVEL_TASKS_2026-11-28.md)。

新增六份单篇方法文档：G-Zoom、HDMI、DCLN、HeGCL、InfoGraph、SUGAR；InfoMotif复用E分支既有主文档。核心发现：
- G-Zoom将micro node-node、meso node-neighborhood、macro node-sampled-subgraph三项任务联合训练；仅micro使用真实节点负样本，meso/macro使用corruption。
- DCLN代码呈现DGI node-global、节点级rank-selected真实节点负样本和特征维度对比三项训练信号；完整正文待补，代码存在平方cosine排序及高阶正关系未屏蔽边界。
- HDMI使用extrinsic node-global、intrinsic node-feature、joint node-summary-feature三种MI目标，负样本均由corruption构造；multiplex版本另有层级和attention-fusion目标。
- HeGCL的实际预训练是异构outline-node与meta-path-node匹配，负样本为其他真实节点错配；图级主要是下游sum-pooling。
- InfoGraph是多图graph-level local-global MI，负对象是其他图summary；SUGAR虽含subgraph-global MI，但整体有监督分类和accuracy-driven RL pooling；InfoMotif也属于监督motif正则邻近参考。

本轮明确区分单图节点级、多图graph-level、图级下游读出与真实节点负样本/腐化负样本/跨图summary负样本。R21完成本轮指定论文簇，C1/C2仍未判充分，C3–C6仍开放。未训练、未复现、未构思、未选题、未整体综合。

## R23 已完成（部分）— 逐节点样本选择、任务分配与训练动态组织（2026-11-28）

报告：[W005_F_R23_NODEWISE_TASK_ROUTING_AND_TRAINING_DYNAMICS_2026-11-28.md](W005_F_R23_NODEWISE_TASK_ROUTING_AND_TRAINING_DYNAMICS_2026-11-28.md)。

新增NHGMI、DiGCL、AdaGCL+三份单篇文档；复用CurGL、AutoSSL、GraphTCM既有主文档。明确区分逐节点样本选择（NHGMI）、逐节点任务分配（CurGL）、epoch级课程调度（DiGCL）、全局任务权重（AutoSSL）、训练后任务相关性/表示组合（GraphTCM）和动态增强参数（AdaGCL+）。NHGMI为异构图且相似度依赖缺失，代码验证存在test-selection泄漏；DiGCL为有向图且论文/默认代码负池不一致；CurGL后期可能不再保留真实节点负任务；AdaGCL+作者代码明确使用标签监督，不能计无监督方法。更新F方法目录、C1–C6覆盖审查、literature索引及main共享研究基础。MS-CIA、DCLN、HeGCL完整正文仍未取得，AdaGCL+完整正文也未取得。R23部分完成，C1–C6均未宣布覆盖充分。未进入整体综合、方法构思、选题或实验。

## R27 已完成（部分）——节点身份任务与群体级判别任务的共同组织（2026-11-28）

固定报告：[W005_F_R27_NODE_AND_COMMUNITY_TASK_ORGANIZATION_2026-11-28.md](W005_F_R27_NODE_AND_COMMUNITY_TASK_ORGANIZATION_2026-11-28.md)。

新增单篇方法资产：
- [SCGAT（2026）](w005_methods/SCGAT_2026.md)：Chaos, Solitons & Fractals 2026出版社摘要/Highlights/引言与框架片段；ICP/ICD同节点InfoNCE、节点—社区中心cross-entropy、hub正则；K-means簇数、InfoNCE真实负池、完整公式/代码和冻结读出待核，属于部分证据邻近方法。

跨分支复用与补充：
- **IGCL-CS（E分支主文档）**：复用E主文档，不重复建档。F-R27从节点—群体共同任务角度复核原文和作者代码；METIS分区比例不依赖真实类数，但负样本单位是群体centroid而非其他真实节点。新增发现作者代码EMA方向与论文相反：target encoder被冻结且未更新，EMA实际作用于online encoder；并确认coarse_g对角项、loss广播及测试选择边界。补充已写回E分支IGCL_CS.md、E索引和LOG。
- **gCooL、DPCAC、GraphAD-CMCL、CCCL**：复用E分支已有主文档，不重复建档；分别保留节点真实负+群体目标、双分区节点—群体任务、异常检测node-community/node-graph、社区图跨层预测等边界。
- **cMLPs（F-R13筛查）**：复用原筛查，不新建主文档；本轮重新核对全文Eq.14–20，确认edge/feature/node-shuffle三种目标共享MLP，但整体含真实标签CE，node shuffle区分类内/类间，不是无监督节点级GCL。

R27的核心认识：群体级学习有多种不同角色，不能统一叫community contrastive。gCooL/DPCAC保留真实节点负样本并增加node-community任务，但原配置依赖真实类别数；IGCL-CS不依赖真实类数，但以群体centroid竞争替代节点负样本；SCGAT可能将node InfoNCE与node-community CE并存，但负池与K规则待核。C3/C4/C5得到实质补充，C6进一步区分每epoch视图重采样、固定分区与训练时间课程。R27部分完成，C1–C6仍不宣布覆盖充分。

## R28 已完成（部分）——未知K、真实节点负样本与多层次对象任务（2026-11-28）

固定报告：[W005_F_R28_UNKNOWN_K_AND_MULTILEVEL_NODE_CONTRAST_2026-11-28.md](W005_F_R28_UNKNOWN_K_AND_MULTILEVEL_NODE_CONTRAST_2026-11-28.md)。

新增单篇方法资产：
- [RGC（ACM MM2023）](w005_methods/RGC_MM2023.md)：RL在有界K∈[2,10]范围内选择群体数；节点InfoNCE保留其他真实节点负样本；cluster KL更新encoder，群体状态与reward训练Q网络。代码用NMI选择best K，最终为聚类评价。
- [MHGC（IPM2025）](w005_methods/MHGC_IPM2025.md)：node-node、node-subgraph、subgraph-subgraph三种对象层次的对比任务共享模型；BMM按聚类置信度调节pair权重；代码K取真实类别数，且以聚类指标选择结果。
- [RCLG（IJCAI2026）](w005_methods/RCLG_IJCAI2026.md)：多尺度局部表示与global cluster prototype attention共同形成节点表示，node InfoNCE保留真实节点负；代码K取真实类别数并含邻接BCE，不是合规方案。

跨分支复用：
- **S3-CL（E分支主文档）**：复用E主文档，不重复建档。R28重新核对AAAI正式PDF §3.2–3.3、§4.1–4.2，确认结构对比的真实节点负样本从不同DPMM伪原型的节点中选择；语义项以所属原型为正、所有推断原型为竞争对象，直接更新共享encoder；作者报告独立Logistic Regression linear evaluation。论文层面同时具备未知K、真实节点负、node-to-prototype语义目标及线性评价，是目前最接近R28交叉条件的方法；但E已有作者代码审计发现公开main脚本未执行论文的完整DPMM/跨尺度训练路径。负样本筛选细节已补回E分支S3_CL.md、E索引。
- **MSCH、HALO、CGEN**：仅获得2025–2026出版页摘要/章节片段，真实节点负池、K规则、冻结读出仍待核，作为后续检索线索，不计完整方法资产。

R28最重要的判断：R27“未知K与真实节点负样本尚无已核方法”的结论过宽，原因是没有将E分支S3-CL重新放入F的交叉问题中比较。S3-CL论文已经提供DPMM未知K、按不同伪原型筛选的真实节点负样本、node-to-prototype语义对比及linear evaluation；RGC进一步提供RL动态K与node InfoNCE并存的另一种机制。因此“未知K+真实节点负样本”本身不能再称为空白。不同方法仍有关键差别：S3-CL的群体原型直接参与语义对比，RGC的群体状态/reward主要用于K选择，MHGC改变比较对象单位，RCLG则把原型用作注意力上下文。

R28部分完成，C3/C4/C5/C6均有实质补充，但C1–C6仍不宣布覆盖充分；未进入方法构思、整体综合、选题或实验。

## R29 已完成（部分）——定向覆盖补强与阶段重新评估（2026-11-28）

固定报告：[W005_F_R29_TARGETED_COVERAGE_AND_STAGE_REASSESSMENT_2026-11-28.md](W005_F_R29_TARGETED_COVERAGE_AND_STAGE_REASSESSMENT_2026-11-28.md)。

新增单篇方法资产：
- [HALO（IJAR2026）](w005_methods/HALO_IJAR2026.md)：cluster assignment关系调节node-level pair logits，其他真实节点仍进入跨视图负样本分母；另有Sinkhorn swapped-assignment consistency。K按数据集类别数预设，聚类评价。
- [CGWD（KBS2026）](w005_methods/CGWD_KBS2026.md)：node-level same-node positive/other-cluster centroid negatives + cluster-level centroid contrast；没有传统其他真实节点负样本。K按数据集类别数预设，聚类评价；公开代码high-confidence索引存在严重静态疑点。
- [MSCH（ASOC2026）](w005_methods/MSCH_ASOC2026.md)：graph-to-node与node-to-node任务、伪簇hard mining，先graph-to-node后加入node-to-node与self-supervised clustering；完整分母、K、冻结读出待核，部分证据资产。

R29的关键认识：
- HALO展示群体关系可以改变传统节点负样本pair contribution，而不替换节点负对象。
- CGWD展示节点与群体中心可分别承担node-level和cluster-level对比任务，但其节点负对象已被群体centroid替代。
- MSCH展示不同粒度任务可按训练阶段逐步加入；当前仍不能确认其真实节点负池。
- 三者不能统一叫作“群体对比”或“多尺度融合”，需要按anchor、positive、negative、denominator、共享encoder、梯度路径和readout区分。

### F当前阶段重新判断

F已完成R1–R29关联研究，R14后建立C1–C6覆盖地图并持续补强。当前仍处于W005整体路线A部分（分方向成熟方法研究），**尚未完成F方向内部知识整合**，更未进入W005跨方向整体整合、具体方法选题或实验。

但F已不适合继续无限期开放式论文搜索。C1–C6均已有多种可追溯学习方式，足以启动F方向内部整合；部分专题的直接合规证据仍薄弱，必须作为整合地图中的证据缺口保留，而不是宣称覆盖充分。尤其C5/C6需明确“有机制先例”与“符合项目全部约束”之间的差别。

## 下一阶段：F方向内部知识整合

**下一项具体任务 — F-S3.1：建立统一学习任务地图。**

- 不按论文名称或网络模块罗列，而按真实学习行为组织：节点身份与比较要求、正负候选及实际参与、节点/邻域/子图/群体/全局对象、不同表示职责、任务共享与梯度路径、训练过程中的任务加入/退出/交替，以及最终节点读出。
- 对每一种方式标明anchor、positive、negative、分母、参与的编码器/表示、梯度更新对象、最终readout；未核实处明确保留未知。
- 将C1–C6映射到统一任务地图，标明直接完整证据、部分证据、邻近方法、实现反例和项目历史结果。
- 比较任务间的互补、重复、潜在冲突和实际作者消融证据；不因任务数量多就认为方法更好。
- 整合中若发现关键机制缺口，再做有针对性的原文/代码补核；不再默认广泛新增论文。
- 本轮不提出新方法、不选择方向、不启动实验。F-S3.1之后再进行不同学习方式比较及发展空间整理，最终判断是否达到W005总协调汇合质量。

R29部分完成。未进行方法构思、整体选题、Suitable实验或训练。


## F-S3.1 R1 已完成——统一学习任务地图骨架与代表方法压力测试（2026-11-28）

固定报告：[W005_F_S3_1_R1_MAP_SKELETON_AND_PRESSURE_TEST_2026-11-28.md](W005_F_S3_1_R1_MAP_SKELETON_AND_PRESSURE_TEST_2026-11-28.md)。

两项正式成果：
1. **统一学习任务地图骨架与压力测试报告**：按图信息/观察、表示生成、学习要求与比较对象、候选与实际参与、目标函数与任务组合、训练组织与参数更新、最终表示与读出七个环节描述完整学习过程；关系/分配、节点参与、时间课程作为跨环节控制机制。
2. **任务—机制对应矩阵**：[W005_F_S3_1_R1_TASK_MECHANISM_MATRIX_2026-11-28.md](W005_F_S3_1_R1_TASK_MECHANISM_MATRIX_2026-11-28.md)。

压力测试使用FB-GCL、RELGCL、S3-CL、MHGC、HALO、CurGL、DiGCL、GraphTCM八种主要方法，并以E分支gCooL作跨W补充。初步确认：
- 比较对象单位、候选集合、实际分母、pair权重、独立目标、节点参与范围、时间组织、参数梯度路径和最终readout必须分开记录；
- 多视图不自动等于多任务；不同扰动强度可只是同一目标的不同条件；
- 群体关系过滤负候选、改变pair logits、成为独立比较对象是不同机制；
- 逐节点任务路由与全局时间课程不同；
- 共享encoder联合训练与独立任务预训练后融合不同；
- P/N模板不适用于所有目标，集合相对比较、assignment consistency和任务关系估计需分别描述。

地图骨架通过初步压力测试，但F全量论文映射尚未完成；本轮没有全量读取全部单篇资产，也没有做F-S3.2实质比较。证据和项目适配边界保留在矩阵内，不单独制作第三项问题清单。

## F-S3.1 R2 已完成——全量已有资产映射（2026-11-28）

正式成果：
- [R2全量任务—机制映射](W005_F_S3_1_R2_FULL_TASK_MECHANISM_MAP_2026-11-28.md)
- [R2映射复核报告](W005_F_S3_1_R2_MAPPING_REVIEW_2026-11-28.md)
- [R3统一地图反向压力审查](W005_F_S3_1_R3_REVERSE_PRESSURE_AUDIT_2026-11-28.md)

完成F本地84份方法/项目资产映射，并按唯一主文档复用B/E相关资产。84份包括H/Z项目内部配方、直接GCL、邻近图SSL、跨领域和部分证据方法，不等于84篇完整核验且符合项目约束的论文。R2明确区分T1–T8学习任务、C1–C6控制机制、表示来源/读出及不同负对象单位。

## F-S3.1 R3 已完成——统一学习任务地图反向压力审查（2026-11-28）

正式报告：[R3反向压力审查](W005_F_S3_1_R3_REVERSE_PRESSURE_AUDIT_2026-11-28.md)。

R3使用MUL/COIN、DGI/MVGRL/G-Zoom、NHGMI/ML²-GCL/HALO、S3-CL/DCMSL/CGWD、AutoSSL/PARETOGNN/ControlG、GraphTCM/MHGCL-HA/MUX-GCL等机制差异明显的资产，反向检查地图。结论：
- R1七环节骨架可保留，不需要增加顺序阶段；应作为带反馈边的多维过程图理解。
- 任务、任务条件、控制机制和表示来源必须分开；多视图/多层不自动构成多任务。
- 候选筛选、pair贡献、逐节点任务路由、全局时间课程、梯度协调及独立预训练后融合是不同机制。
- 负对象需区分N-real、N-group、N-context、N-corrupt、N-mismatch，并补充N-edge（非边/边存在性目标）与N-feature（特征边缘或特征维度对象）；N-context还需注明node-subgraph、node-global、graph-summary等具体单位。
- 共享encoder不足以说明任务耦合；需记录共享分母、独立loss联合反传、共享候选但不同目标、pair权重、stop-gradient、EMA/teacher、交替、分时和后融合。
- C1–C6均有多种组织方式，但C5/C6直接满足项目全部约束的实例仍较少；部分方法仍为摘要/预览或代码未核。

## F-S3.2 R1 已完成——学习对象与关系信息作用位置比较（2026-11-29）

正式报告：[R1任务对象与关系控制比较](W005_F_S3_2_R1_TASK_OBJECTS_AND_RELATION_CONTROL_COMPARISON_2026-11-29.md)。

本轮比较同一身份目标跨表示执行与真正不同比较对象的多粒度任务，并区分群体关系改变候选集合、pair贡献、独立群体目标、逐节点任务路由或替代真实节点负对象。主要结论：
- 多视图/多层/多编码器不自动等于多个独立任务；LCN、MHGCL-HA、MUX-GCL、MDGCL、Sp2GCL的身份比较核心相近，但分母、梯度与最终readout不同。
- G-Zoom的micro/meso/macro对应节点、邻域、采样子图三种对象；只有micro明确保留传统真实节点负，meso/macro使用corruption negatives。
- S3-CL过滤真实节点负候选并增加node-to-prototype目标；gCooL保留身份负并增加群体任务；DCMSL同时改变pair贡献并增加可微社区均值任务；HALO改变pair贡献并训练assignment consistency；CurGL逐节点切换任务；CGWD以centroid替代传统节点负。
- 具体作者结果、代码/论文差异和项目适配边界见报告；没有形成正式方法候选或选题。

## F-S3.2 R2 已完成——训练协调、梯度路径与最终读出比较（2026-11-29）

正式报告：[R2训练协调、梯度路径与最终读出比较](W005_F_S3_2_R2_TRAINING_COORDINATION_GRADIENT_PATH_AND_READOUT_2026-11-29.md)。

本轮复用F/B/E已有单篇资产与Suitable历史结果，比较同一步联合更新、交替更新、EMA/target参照、全局任务权重、共享encoder梯度协调、block级时间调度及独立任务训练后融合。关键认识：
- gCooL、DCMSL、S3-CL都包含节点与群体目标，但DeCA detach、可微社区均值、EMA原型/伪分配导致节点encoder的实际梯度路径不同。
- MERIT的online/target结构保留真实节点负，online同时承担cross-network与cross-view目标；target不接收梯度而EMA更新，最终只读online GCN表示。
- LCN/MUX-GCL主要是同一身份任务在不同层级表示上的组织；中间层作为训练参照不代表最终读出拼接。
- CaliGCL、FOSSIL、MUSE的交替对象分别是关系判断器、融合门控、表示模块/融合控制器，不能统称为两个GCL任务交替。
- AutoSSL改变全局loss权重，PARETOGNN按共享encoder梯度合成更新方向，ControlG分配任务block执行次数，三者控制位置不同；均为邻近多任务SSL机制参考，不是本项目直接底座。
- GraphTCM独立训练各任务后测量线性迁移并融合固定表示，不存在共享encoder联合梯度。
- 最终冻结读出可能是单一路径、融合且直接受对比约束的表示、分支分别训练后的求和，或独立任务表示的后融合；必须核对每项目标的直接/间接梯度与读出关系。
- 作者消融支持具体配方，不支持多目标普遍互补；W004成员辅助与自身属性辅助仅差0.0864pp且CiteSeer低于GRACE H，W003关系条件目标虽改变梯度但与统一鲁棒方向高度相似、未建立独立分类收益。H/Z与上下文正目标的正面结果仍需保留，但不能将整套配方增益归给单一目标。

**质量判断：** R2达到目标；训练协调类别、梯度路径与最终读出已能进行机制级比较，但作者/代码证据强度不均，若干邻近方法不符合项目任务边界。没有新增论文池、方法构思、正式选题、Suitable实验或训练。

## 下一项：F-S3.2 R3——完整学习组织综合与作者/项目证据交叉判断

- 将R1的学习对象/关系作用位置与R2的训练协调/梯度/readout放在一起，比较几种真正不同的完整学习组织：同一身份目标跨表示执行；身份目标与独立群体/上下文任务联合训练；关系估计反馈并改变后续节点比较；多任务梯度协调或时间调度；独立任务训练后融合。
- 判断这些方式在比较对象、真实节点负样本保留、候选/分母、参数更新、训练参照及最终读出上的实质差别。
- 交叉检查作者消融与Suitable历史正反证据：哪些支持具体配方，哪些仅是机制先例，哪些存在简单替代或跨图反例。
- 形成F-S3.2综合比较与有证据的可发展入口；不新增论文池、不立即构思方法、不选题、不训练。正式方向由用户决定。


## F-S3.2 R3已完成——完整学习组织综合与作者/项目证据交叉判断（2026-11-29）

正式报告：[W005_F_S3_2_R3_INTEGRATED_LEARNING_ORGANIZATION_AND_EVIDENCE_2026-11-29.md](W005_F_S3_2_R3_INTEGRATED_LEARNING_ORGANIZATION_AND_EVIDENCE_2026-11-29.md)。

本轮将R1的任务对象/关系作用位置与R2的训练协调/梯度/readout放回完整GCL过程，交叉作者消融、代码边界与Suitable历史证据。形成五种实质不同的学习组织：同一身份任务跨表示执行；身份与群体/上下文任务共同训练；关系反馈改变节点比较；任务权重/梯度/时间协调；独立任务预训练后迁移估计与融合。

形成四个有依据的发展入口：
1. 节点身份竞争与关系信息的协同组织；
2. 节点身份任务与群体/上下文任务的梯度协作；
3. 多表示来源、任务职责与最终冻结表示之间的联系；
4. 多任务协调与训练过程组织。

作者消融支持具体配方而非普遍多任务互补；Suitable历史同时保留H/Z与上下文正目标的正面结果，以及W001成员/负集合、W003条件关系、W004成员辅助的反例和强替代。不能把任务数量、关系复杂度或梯度变化直接当作分类收益。

**质量判断：** F方向内部知识整合达到可汇合质量；四个发展入口均有成熟方法和历史证据，但不是互斥候选或正式选题。C5/C6直接满足项目全部约束的证据仍偏弱。无新增论文池、具体方法构思、选题、Suitable修改或训练。

### 下一步与跨方向交接（2026-11-29更新）

F-S3.1与F-S3.2完成。W005总体整合R2已将F成果与B当前S3.2、E阶段3综合交叉整合，固定报告：[W005总体整合R2](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/W005_INTEGRATION_R2_CROSS_DIRECTION_LEARNING_ORGANIZATION_2026-11-29.md)。当前B-S3.3作者证据与Suitable历史实验整合仍待完成；其完成后由W005总协调开展总体R3。F分支不再默认扩展论文池；若用户选择继续F内部研究，应围绕四个发展入口中的具体完整学习关系开展，不回到无边界搜索。
