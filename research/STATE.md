# Current Research State — W005-F 学习任务组织

> 2026-11-28，W005 子工作 ACTIVE，已完成第16轮实质关联研究（F1–F3首轮、F4两组、互补能力/特征与比较要求三组、开放拓展六轮、专项补强两轮）；R14后已做专项覆盖初步复核，R15完成C1/C2第一组、R16完成C2第二组补强；继续论文拓展并分主题查漏补缺，整体综合暂缓。从 W005 共同快照 50fb6de6d738c8fcf6787e6767039d5c2f78202c 建立；无训练授权、未选题。继承的 R1–R4 是 W005 历史成果，不计为本子工作轮次。

## 研究定位及恢复入口
- [W005 整体研究路线](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/W005_RESEARCH_ROADMAP.md) 与 [总协调 STATE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/STATE.md)：总过程、并行/汇合、用户判断与其他子工作。
- [main 共同指导](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/AGENTS.md)、[共同研究基础](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/SHARED_METHOD_DEVELOPMENT.md)、[任务定义](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/RESEARCH_TOPIC.md) 始终读最新。
- F入口：不同学习对象与目标、不同表示承担的任务、任务间协作、共同与个体语义、训练过程组织；不等同多头、额外损失、群体辅助。不预设论文题目或基础框架，完整无监督节点级GCL、真实传统节点负、冻结线性分类等共同边界保持。

## 单篇方法研究资产（2026-11-28，当前生效）
用户确认三个子工作同步采用[W005共同方法资产规范](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/W005_METHOD_ASSET_GUIDE.md)。恢复任务时先读[本分支单篇方法目录](w005_methods/README.md)及总指南的其他子分支最新目录；重要相关论文维护一份主文档，已存在则复用，证据缺口按研究价值补核。开展下一项关联研究时同步积累/修订单篇文档，关联报告引用主文档并比较完整学习方式；每轮更新目录、STATE、LOG。其他分支资产的新证据按归属提交待整合，不并发改写对方文件。
已整理首轮资产：[固定目录](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/4bc67c2667d598f36366ad904b1e421793baf484/research/w005_methods/README.md)，GraphECL、Sp2GCL、FB-GCL（3篇），另H/Z项目内部资产（非论文）。本次复用首轮及既有原文/代码记录，保留未核部分，不新增文献研究轮次、训练或选题；此后F-R2新增RGRL、RELGCL主文档，F-R3新增STAR、DCMSL，F-R4新增CaliGCL、CurGL，F-R5新增WCL/TS两篇跨域资产，F-R6新增ASPECT/MHGCL-HA，F-R7新增MUL/IFM，F-R8新增SimGRL/C2F，F-R9新增LCN/Str-GCL/COIN三份历史论文主文档，F-R10新增E²GCL/GCL-LRR及SMHCL（半监督邻近方法），F-R11新增GradGCL/DNGCL/HAGCL/MASS四份主文档，F-R12新增CDLG/GTCA/Local-GCL三份主文档，F-R13新增MERIT/SSD/IDEAL三份主文档，F-R14新增Contrast-Reg/POT/ControlG三份主文档，F-R15新增Architecture Matters/UGCL(ICDM2022)/GraphTCM三份主文档，补充共享PyGCL目标实验（不重复计数）；F-R16新增AutoSSL/PARETOGNN两份邻近图SSL主文档，当前38篇图学习/图对比相关论文（含邻近研究，不等同全部合规）及3篇跨域论文方法文档、1份H/Z项目资产（DCMSL、LCN、Str-GCL、CDLG与E并行重复记录待归并）；开放入口保持。不是要求先整理全库再开始研究。

## 当前部分、轻量研究地图与进展
总体路线 A：分方向深入理解相互关联的成熟方法。仍未达到F方向内综合完成，不预先收敛到第一组候选。
| 关联研究组 | 入口与实际状态 |
|---|---|
| F1 表示与学习职责 | GraphECL、Sp2GCL、FB-GCL、H/Z已完成首组关联研究，CoMM等历史资产可按需复用。未穷尽近邻，保留必要补核。 |
| F2 关系与学习目标 | RGRL、RELGCL完整原文及关联研究完成首轮；RGRL代码/项目反例已核，RELGCL代码待核；GraphECL/H/Z复用。 |
| F3 共同与个体学习 | 首轮完成；STAR、DCMSL及E共享gCooL/HomoGCL/CSGCL/FOSSIL等，DCMSL原文消融待核。 |
| F4 训练过程组织 | 两组完成；CaliGCL/CurGL、WCL/TS及既有GCL资产关联，代码缺口保留。 |
| 互补能力、特征与比较要求 | 三组完成；ASPECT/MHGCL-HA、IFM/MUL、SimGRL/C2F，复用Xue、RELGCL/RGRL、SGCL/NeRS及历史H/Z。保留近邻拓展入口。 |
| 开放式关联论文拓展 | F-R9补深LCN/Str-GCL/COIN；F-R10补深E²GCL/GCL-LRR，新增SMHCL半监督邻近研究；F-R11补深GradGCL/DNGCL/HAGCL，新增MASS多标签邻近研究；F-R12拓展CDLG/GTCA/Local-GCL；F-R13补深MERIT/SSD/IDEAL，完成轻量覆盖检查；F-R14补深Contrast-Reg/POT及邻近ControlG；F-R15补强C1/C2基础任务比较与任务迁移；F-R16补深AutoSSL/PARETOGNN的全局任务权重和共享梯度协调；其余入口按各自证据等级保留，不固定下一轮范围。 |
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
覆盖判断：C1代表性基础证据更实，仍有InfoGCL、AUAR、OS-GCL及Architecture Matters相关工作的真实缺口；C2已从组合配方拓展到任务关系测量和作者多任务比较，AutoSSL/ParetoGNN原文及直接GCL协作对照仍待补。C3/C4关联增量不视作完整专项，C5/C6保留独立检查。当前36篇图相关方法主文档（含邻近）、3篇跨域、H/Z内部资产；不据数量宣布覆盖充分。专项审查报告已追加进度，不覆盖历史记录。未训练、未构思、未选题、未整体综合。

## 已完成 F-R16 与质量（C2任务协作第二组）
[第十六轮报告](W005_F_R16_C2_TASK_COLLABORATION_2026-11-28.md)（[固定23762907](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/2376290723f63bf6ccceadfc0b0d77c68f001fcb/research/W005_F_R16_C2_TASK_COLLABORATION_2026-11-28.md)）；[AutoSSL@97d009e6](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/97d009e66bd0cd0b3cb6b5feb58a4ef007eca3ae/research/w005_methods/AutoSSL.md)、[PARETOGNN@5ea1aa45](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/5ea1aa45dfba809f797fe17109f7594597c972fe/research/w005_methods/PARETOGNN.md)。恢复R15、C1–C6覆盖审查及B/E/F最新目录，沿GraphTCM比较项补深AutoSSL/PARETOGNN完整原文与固定作者代码，未运行。
- AutoSSL：ICLR2022五项任务共享一层GCN；一项DGI对比（corrupted feature负），四项预测/节点对关系伪目标。ES以CMA-ES搜全局λ；DS用伪同配性外层目标做单步元梯度在线调权。代码KMeans伪类数5/10、λ逐项限制[0,1]但不sum-normalize；论文理论为二元平衡条件，实际多类soft cluster，保证不可直接照搬。作者分类大多优于单任务，但Photo-ES略低、Computers-ES持平；labels不参与task search。不是传统节点身份负GCL。
- PARETOGNN：ICLR2023五任务（FeatRec、TopoRec、RepDecor、MI-NG、MI-NSG）共享GNN及任务头；每step按共享encoder梯度用MGDA求min-norm凸组合。MI-NSG保留真实节点身份负，另四项包括mask reconstruction、edge prediction、corrupted DGI和decorrelation。代码MGDA只协调共享encoder梯度，task heads经加权总loss更新；权重允许为0，不保证每项每步都有梯度。作者节点分类avg rank1.9、w/o Pareto2.1；更明显收益在其他下游任务，具体数据有反例。代码小图评估20/80+CV与论文10/10/80描述不一致，未复现。
- C2机制区分更清楚：GraphTCM测跨任务线性迁移/后融合；AutoSSL以全局伪同配性代理搜任务权重；PARETOGNN以共享encoder梯度每步协调；CurGL是节点级任务切换；ControlG是训练block时间分配；直接GCL已有固定联合任务（MERIT、Contrast-Reg、POT、Str-GCL、FB-GCL、HAGCL、DNGCL、COIN及E ASP/AMPGCL等）。这些是不同控制层级，不能统称多loss。
- 直接GCL任务协作仍有高价值未补证入口：C-AFGCL（F-R10摘要/出版社预览，local/global对比+self-information reconstruction，全文/代码缺）、EA-MGCL（E已有摘要审查，三层对比，实际负池/类数/代码zip缺）。复用CurGL和E文档，不重建。C2尚不能判充分；尤其在保留传统节点负、不以mask reconstruction/预测为核心、冻结线性分类条件下，直接GCL多任务匹配实证不足。未训练、未选题、未构思、未整体综合。

## 下一项具体任务 — C2直接节点级GCL任务协作第三组补强（C1仍开放）
**目的：** 补齐直接GCL中的任务协作证据，不再只依赖一般图SSL任务搜索/梯度协调。区分多个对比任务、主对比加辅助目标、层次化任务及节点级任务切换。
**实施：** 恢复R16报告及C1–C6审查、B/E/F目录；优先补证C-AFGCL（F-R10出版社预览/摘要入口）和EA-MGCL（E现有审查，复用其证据及缺口，不并发改E），并比较F已有CurGL、MERIT、Contrast-Reg、POT、Str-GCL、HAGCL、DNGCL、FB-GCL、MUL/GCL-LRR及E ASP两代、AMPGCL。沿论文引用和后续方法找真实节点级多任务GCL新例。逐项核任务对象/正负池/标签与类数/损失权重或路由/共享参数梯度/读出/冻结线性及验证测试隔离；不把多头同一目标、多视图同一身份对、邻近重建预测任务自动计作独立互补任务。代码/全文无法取得时保持证据级别，不从摘要补公式。C1 InfoGCL/AUAR/OS-GCL待核，C3–C6保持开放，不机械全覆盖。
**成果与判断：** 更新C2地图中直接GCL、邻近图SSL及跨域的分层证据，明确哪些协作方式有作者消融、哪些只有联合结果，哪些未满足项目边界；按需要更新单篇文档/关联报告、STATE/LOG。未达到充分覆盖前不转整体综合；不进行方法候选、选题或实验。仅F写入。

## 待总体整合/共享成果
- 未整合：[F-R16 C2任务协作补强@23762907](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/2376290723f63bf6ccceadfc0b0d77c68f001fcb/research/W005_F_R16_C2_TASK_COLLABORATION_2026-11-28.md)；[AutoSSL@2a9314be](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/2a9314be7de3e6e68e4117bdc7bbe6f3e7146e19/research/w005_methods/AutoSSL.md)、[PARETOGNN@5ea1aa45](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/5ea1aa45dfba809f797fe17109f7594597c972fe/research/w005_methods/PARETOGNN.md)。AutoSSL任务代理权重与PARETOGNN共享encoder梯度协调，邻近图SSL证据待总协调按需吸收；不改main/B/E或总协调。
- 未整合：[F-R15 C1/C2专项补强@4b4c5f7b](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/4b4c5f7b075a563789a8a96360b7db19b6ea45e6/research/W005_F_R15_C1_C2_TASK_COVERAGE_2026-11-28.md)；共享PyGCL对比模式/目标补充证据拟交B原资产归并（不直接写B）；Architecture Matters、UGCL2022、GraphTCM主文档和专项进度、边界待总协调按需吸收。不触发整体综合。
- 未整合：[F专项覆盖复核@ea4a7ec2](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/ea4a7ec211294640288edc4b4b1d4593a3cdae1b/research/W005_F_COVERAGE_AUDIT_2026-11-28.md)；C1–C6临时覆盖地图、实际遗漏/共享证据入口和后续专项补强安排，非整体综合或新研究轮次，不改其他分支。
- 未整合：[F-R14固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/b76d31c6329c8076cb43ec026ccb7e9e08f00a43/research/W005_F_R14_OPEN_LITERATURE_EXPANSION_2026-11-28.md)；[Contrast-Reg@9d8cecdd](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/9d8cecddf2526ea821c412171e1981be3aec6cdc/research/w005_methods/Contrast_Reg.md)、[POT@023edae6](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/023edae6e89c5ee96ca84b1fe1c67f9376b8229d/research/w005_methods/POT.md)、[ControlG@8b5f6ca5](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/8b5f6ca563c77aa40e5e0a3d4977bf95983d5afc/research/w005_methods/ControlG.md)。辅助判别、H/Z稳定比较、任务时间分配及证据边界；POT公开评价次序新证据供总协调核查，不同步触发整体综合。
- 未整合：[F-R13固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/57d0d50c184624e6c099a79b7620dc0e1a752e92/research/W005_F_R13_OPEN_LITERATURE_EXPANSION_2026-11-28.md)；[MERIT@696ec827](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/696ec82779e3f449533fd14c8ad253ba81435cc8/research/w005_methods/MERIT.md)、[SSD@b04c58cd](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/b04c58cdfd06efbe7c5211d764831514eb2155a4/research/w005_methods/SSD.md)、[IDEAL@21027da8](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/21027da8e114988152d92f8e436521cf878cc88c/research/w005_methods/IDEAL.md)。跨网络及在线节点竞争、共享教师学生实际梯度、跨视图二元关系目标与证据边界；五轮轻量覆盖检查。E/F CDLG、LCN、Str-GCL、DCMSL重复待总协调归并。继续论文拓展，不同步触发总体综合。
- 未整合：[F-R12固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/9bd66acaa9720f36390077a39cbba6bbefc9697b/research/W005_F_R12_OPEN_LITERATURE_EXPANSION_2026-11-28.md)及[CDLG@0aba0703](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/0aba07036e37fe3821cde9d3980a29bad891ae4c/research/w005_methods/CDLG.md)、[GTCA@31d9e474](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/31d9e474b7052ebc620aba87837f87a60e85dbed/research/w005_methods/GTCA.md)、[Local-GCL@9fa912bd](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/9fa912bd4342a3c945e1d2c47d42ef6688fede8d/research/w005_methods/Local_GCL.md)。真实节点/通道判别、两编码器协作构造关系、全局竞争计算重组织及实际代码证据边界；待总协调按需吸收，不同步触发整体综合。
- 未整合：[F-R11固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/495d0a415cebc653d9113ee7c7507dac04436458/research/W005_F_R11_OPEN_LITERATURE_EXPANSION_2026-11-28.md)及[GradGCL@df44276f](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/df44276fcec00f067a78767b38c892a44a09c331/research/w005_methods/GradGCL.md)、[DNGCL@d049aa4f](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/d049aa4ff309a3cecac911906d5b59666929e173/research/w005_methods/DNGCL.md)、[HAGCL@b10b5880](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/b10b5880f97dff65ab8a915c4a8726d02326d9de/research/w005_methods/HAGCL.md)、[MASS@0bdc8f32](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/0bdc8f32a3b0cb7912783daf5eda2e8f002b582a/research/w005_methods/MASS.md)。新增证据及边界待总协调按需吸收；E/F的LCN、Str-GCL、DCMSL重复资产待归并；不覆盖对方记录。整体综合暂缓。
- 未整合：[F-R10固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/196c5c82ca1f11d336cfa5b359b2b79b6353447f/research/W005_F_R10_OPEN_LITERATURE_EXPANSION_2026-11-28.md)；[E²GCL@539ef325](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/539ef3250e9ec6afbfd023d9004f223833c998d2/research/w005_methods/E2GCL.md)、[GCL-LRR@5e2d84a2](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/5e2d84a26b5f03480c108453053c7307636f82b1/research/w005_methods/GCL_LRR.md)、[SMHCL@a03047f6](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/a03047f67c600a8a251a645af1992fb1d4e0e404/research/w005_methods/SMHCL.md)。代表覆盖、节点/原型/全局结构任务、观察对比安排及实际证据边界。继续论文拓展，不同步触发整体综合。
- 未整合：[F-R9固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/a0ad7dd09abd61ab7c6a0dc407d2f53958fec3e3/research/W005_F_R9_OPEN_LITERATURE_EXPANSION_2026-11-28.md)；[LCN@d66c81ce](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/d66c81ce5278557b4722c3df793d337a9985b40b/research/w005_methods/LCN.md)、[Str-GCL@ab4c55e0](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/ab4c55e045d041cb80f77e05b8fec66b73da86d2/research/w005_methods/Str_GCL.md)、[COIN@1a4d80d9](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/1a4d80d995080515e7416c18f8399e29861e58fb/research/w005_methods/COIN.md)。层间真实对比、训练期规则辅助及原文/代码多模块职责差异；相关论文入口分证据层次保留。非同步触发；继续论文拓展、整体综合暂缓。
- 未整合：[F-R8固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/354d0112e6a1e3dca4e60a21c2d1d2e5f7b81bc5/research/W005_F_R8_RELATIVE_AND_RELATIONAL_COMPARISON_TASKS_2026-11-28.md)；[SimGRL@a0a85e2e](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/a0a85e2e7ef66b3b3e9e906699b51b5638a248b7/research/w005_methods/SimGRL.md)、[C2F@f17529ad](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/f17529ad6b4e6c6085405bbc7ec08da5481e8574/research/w005_methods/C2F.md)真实有限相对判别与统一候选关系目标、作者证据及CE/源码等缺口；整体综合暂缓，非同步触发。
- 未整合：[F-R7固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/72f57185d2f1cefd2aba0c9ed42ddcbd753b28a3/research/W005_F_R7_FEATURE_LEARNING_AND_COMPARISON_REQUIREMENTS_2026-11-28.md)；[IFM@68bd3ca6](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/68bd3ca6d0c0f185f5763983ece8db3c8c8c44f2/research/w005_methods/IFM.md)、[MUL@aca6166d](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/aca6166dd1018a5a01923b8ad8867505558d9067/research/w005_methods/MUL.md)及真实比较要求关联认识；IFM默认统一margin的行权等价是可复用事实分析，MUL公式/任务/评价证据边界保持。非同步触发，整体综合暂缓。
- 未整合：[F-R6固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/99bf5efe0a18fd100e6bc2f26fa9f3114d01bbda/research/W005_F_R6_COMPLEMENTARY_LEARNING_TASKS_2026-11-28.md)；[ASPECT@d3f1a107](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/d3f1a107d87596990b7b113b5dbf88525483f28b/research/w005_methods/ASPECT.md)、[MHGCL-HA@bbf9f3aa](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/bbf9f3aacfb0a142344a296d0484718514badc00/research/w005_methods/MHGCL_HA.md)原文版本及实际训练/任务组织、读出边界；CoMM共享证据与互补判别能力认识。整体综合暂缓，非同步触发。
- 未整合：[F-R5固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/28b16d08fe5004e490a6a8182b4064fb6eda55ca/research/W005_F_R5_DIFFICULTY_AND_TASK_EMPHASIS_2026-11-28.md)；[WCL@88e7df41](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/88e7df41e273c01832784b7903e40a0c0cdd167a/research/w005_methods/WCL.md)、[TS@cdec0ae5](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/cdec0ae5b9315f17c09e76b2ace9bab3499ee6cc/research/w005_methods/Temperature_Schedules.md)跨域学习方式及证据边界，历史DoCL/DIHCL复用、动态任务层级联系。整体综合暂缓，非同步触发。
- 未整合：[F-R4固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/c2ca28478547c6b834c366b0b9ed75f3087620b6/research/W005_F_R4_DYNAMIC_TASK_ORGANIZATION_2026-11-28.md)；[CaliGCL@5d585d33](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/5d585d33b8b403e8405cd887685cfa2db2092297/research/w005_methods/CaliGCL.md)、[CurGL@6060e3aa](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/6060e3aa8329a089fac71777e9e1db83153b0141/research/w005_methods/CurGL.md)真实任务反馈/分配与原文/代码边界；[DCMSL补正@9f5c6745](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/9f5c67455d4d19f7d914eb1070ad0bdf60af31cf/research/w005_methods/DCMSL.md)公开配置实际方向及F/E重复文档归属待协调。用户明确整体综合暂缓，非同步触发指令。
- 未整合：[F-R3固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/31fa56757467a32fc1e6f3a69fa81cbd252c623d/research/W005_F_R3_COMMON_INDIVIDUAL_TASK_COORDINATION_2026-11-28.md)；[STAR@101b040f](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/101b040fb6ccd3b4b31f1149947bd654e4ac4971/research/w005_methods/STAR.md)完整预训练/少样本边界；[DCMSL@6f30f2bf](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/6f30f2bf45c91d5c804c525a94addc67e7ac2405/research/w005_methods/DCMSL.md)固定核心代码、梯度和索引/选参边界；E共享资产F侧关联、W004反例与三轮阶段检查，待总协调吸收。
- 未整合：[F-R2固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/3f73a17b255100eedc519abb90c5f1110e583d06/research/W005_F_R2_RELATION_COMPARISON_TASKS_2026-11-28.md)；[RGRL@da59cb83](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/da59cb83623a045b9b3ca9c0601e3e06791090d5/research/w005_methods/RGRL.md)原文/代码差异及教师输入反例；[RELGCL@da5f7b55](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/da5f7b55ef5b0521e29b83c7a93e4ef59833a63e/research/w005_methods/RELGCL.md)真实比较角色、集合阈值与作者实验边界；F2关联认识，待总协调吸收。
- 未整合：[F-R1 固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/e66c64ce2d2e17b5a9e1665c64bf24c7fe2ce448/research/W005_F_R1_REPRESENTATION_TASK_ORGANIZATION_2026-11-28.md) §2.3 FB-GCL实核原文/代码边界、作者消融与历史项目v3结果；§3 四种完整组织的关联认识及H/Z位置效应边界。总协调按需吸收，不把F1发展入口提升为全局决定。
- 并行期间仅写本分支 STATE、LOG、相关报告；通过总协调同步跨方向和跨W共享认识，不并发写main/W005总分支，不自行开实验或正式选题。
