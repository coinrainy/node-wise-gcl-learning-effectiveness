# Current Research State — W005-F 学习任务组织

> 2026-11-28，W005 子工作 ACTIVE，已完成第4轮实质关联研究（F1–F4各自首轮）；整体综合暂缓。从 W005 共同快照 50fb6de6d738c8fcf6787e6767039d5c2f78202c 建立；无训练授权、未选题。继承的 R1–R4 是 W005 历史成果，不计为本子工作轮次。

## 研究定位及恢复入口
- [W005 整体研究路线](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/W005_RESEARCH_ROADMAP.md) 与 [总协调 STATE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/STATE.md)：总过程、并行/汇合、用户判断与其他子工作。
- [main 共同指导](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/AGENTS.md)、[共同研究基础](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/SHARED_METHOD_DEVELOPMENT.md)、[任务定义](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/RESEARCH_TOPIC.md) 始终读最新。
- F入口：不同学习对象与目标、不同表示承担的任务、任务间协作、共同与个体语义、训练过程组织；不等同多头、额外损失、群体辅助。不预设论文题目或基础框架，完整无监督节点级GCL、真实传统节点负、冻结线性分类等共同边界保持。

## 单篇方法研究资产（2026-11-28，当前生效）
用户确认三个子工作同步采用[W005共同方法资产规范](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/W005_METHOD_ASSET_GUIDE.md)。恢复任务时先读[本分支单篇方法目录](w005_methods/README.md)及总指南的其他子分支最新目录；重要相关论文维护一份主文档，已存在则复用，证据缺口按研究价值补核。开展下一项关联研究时同步积累/修订单篇文档，关联报告引用主文档并比较完整学习方式；每轮更新目录、STATE、LOG。其他分支资产的新证据按归属提交待整合，不并发改写对方文件。
已整理首轮资产：[固定目录](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/4bc67c2667d598f36366ad904b1e421793baf484/research/w005_methods/README.md)，GraphECL、Sp2GCL、FB-GCL（3篇），另H/Z项目内部资产（非论文）。本次复用首轮及既有原文/代码记录，保留未核部分，不新增文献研究轮次、训练或选题；此后F-R2新增RGRL、RELGCL主文档，F-R3新增STAR、DCMSL，F-R4新增CaliGCL、CurGL，当前9篇论文方法文档及1份H/Z项目资产（DCMSL与E并行重复记录待归并）；开放入口保持。不是要求先整理全库再开始研究。

## 当前部分、轻量研究地图与进展
总体路线 A：分方向深入理解相互关联的成熟方法。仍未达到F方向内综合完成，不预先收敛到第一组候选。
| 关联研究组 | 入口与实际状态 |
|---|---|
| F1 表示与学习职责 | GraphECL、Sp2GCL、FB-GCL、H/Z已完成首组关联研究，CoMM等历史资产可按需复用。未穷尽近邻，保留必要补核。 |
| F2 关系与学习目标 | RGRL、RELGCL完整原文及关联研究完成首轮；RGRL代码/项目反例已核，RELGCL代码待核；GraphECL/H/Z复用。 |
| F3 共同与个体学习 | 首轮完成；STAR、DCMSL及E共享gCooL/HomoGCL/CSGCL/FOSSIL等，DCMSL原文消融待核。 |
| F4 训练过程组织 | 首轮完成；CaliGCL/CurGL原文及CoCLR、gCooL、FOSSIL、RGRL既有资产关联；两篇新增代码待核。继续F4第二轮，不急于综合。 |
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

## 下一项具体任务 — F4第二轮：训练状态、比较难度与学习任务变化
**目的：** 扩展学习过程研究，重点理解模型当前学到的区别如何改变实际训练对象/比较要求，以及不同困难程度对应何种学习任务，而非再次只研究样本筛选、权重或正样本。
**实施：** 先复用B最新索引的ProGCL、AdNGCL v2等成熟证据，及本轮CaliGCL/CurGL、RGRL对照；恢复历史DIHCL、DoCL/训练状态研究（通过实际目录定位，不猜路径），定向选择一至两项有充分依据且不同完整组织的成熟学习方式，核原文/必要代码、状态依据、实际负竞争与任务、更新/读出及作者证据。可根据真实联系补HEATS、IFL-GCL等动态关系机制，不默认只做正样本挖掘、课程学习或恢复旧候选；任务适配与学习思想价值分开，保留真正不同的入口。
**预期成果：** 实质关联研究、可继承完整机制及发展空间、必要单篇资产/报告及STATE/LOG。整体综合暂缓，不把下一轮规定为必须综合；根据实际研究价值继续拓宽或深化，重要分岔及正式方法/训练由用户判断。不无边界扩大论文池。

## 待总体整合/共享成果
- 未整合：[F-R4固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/c2ca28478547c6b834c366b0b9ed75f3087620b6/research/W005_F_R4_DYNAMIC_TASK_ORGANIZATION_2026-11-28.md)；[CaliGCL@5d585d33](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/5d585d33b8b403e8405cd887685cfa2db2092297/research/w005_methods/CaliGCL.md)、[CurGL@6060e3aa](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/6060e3aa8329a089fac71777e9e1db83153b0141/research/w005_methods/CurGL.md)真实任务反馈/分配与原文/代码边界；[DCMSL补正@9f5c6745](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/9f5c67455d4d19f7d914eb1070ad0bdf60af31cf/research/w005_methods/DCMSL.md)公开配置实际方向及F/E重复文档归属待协调。用户明确整体综合暂缓，非同步触发指令。
- 未整合：[F-R3固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/31fa56757467a32fc1e6f3a69fa81cbd252c623d/research/W005_F_R3_COMMON_INDIVIDUAL_TASK_COORDINATION_2026-11-28.md)；[STAR@101b040f](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/101b040fb6ccd3b4b31f1149947bd654e4ac4971/research/w005_methods/STAR.md)完整预训练/少样本边界；[DCMSL@6f30f2bf](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/6f30f2bf45c91d5c804c525a94addc67e7ac2405/research/w005_methods/DCMSL.md)固定核心代码、梯度和索引/选参边界；E共享资产F侧关联、W004反例与三轮阶段检查，待总协调吸收。
- 未整合：[F-R2固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/3f73a17b255100eedc519abb90c5f1110e583d06/research/W005_F_R2_RELATION_COMPARISON_TASKS_2026-11-28.md)；[RGRL@da59cb83](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/da59cb83623a045b9b3ca9c0601e3e06791090d5/research/w005_methods/RGRL.md)原文/代码差异及教师输入反例；[RELGCL@da5f7b55](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/da5f7b55ef5b0521e29b83c7a93e4ef59833a63e/research/w005_methods/RELGCL.md)真实比较角色、集合阈值与作者实验边界；F2关联认识，待总协调吸收。
- 未整合：[F-R1 固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/e66c64ce2d2e17b5a9e1665c64bf24c7fe2ce448/research/W005_F_R1_REPRESENTATION_TASK_ORGANIZATION_2026-11-28.md) §2.3 FB-GCL实核原文/代码边界、作者消融与历史项目v3结果；§3 四种完整组织的关联认识及H/Z位置效应边界。总协调按需吸收，不把F1发展入口提升为全局决定。
- 并行期间仅写本分支 STATE、LOG、相关报告；通过总协调同步跨方向和跨W共享认识，不并发写main/W005总分支，不自行开实验或正式选题。
