# Current Research State — W005-F 学习任务组织

> 2026-11-28，W005 子工作 ACTIVE，已完成第2轮实质关联研究（F1、F2首轮）。从 W005 共同快照 50fb6de6d738c8fcf6787e6767039d5c2f78202c 建立；无训练授权、未选题。继承的 R1–R4 是 W005 历史成果，不计为本子工作轮次。

## 研究定位及恢复入口
- [W005 整体研究路线](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/W005_RESEARCH_ROADMAP.md) 与 [总协调 STATE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/STATE.md)：总过程、并行/汇合、用户判断与其他子工作。
- [main 共同指导](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/AGENTS.md)、[共同研究基础](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/SHARED_METHOD_DEVELOPMENT.md)、[任务定义](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/RESEARCH_TOPIC.md) 始终读最新。
- F入口：不同学习对象与目标、不同表示承担的任务、任务间协作、共同与个体语义、训练过程组织；不等同多头、额外损失、群体辅助。不预设论文题目或基础框架，完整无监督节点级GCL、真实传统节点负、冻结线性分类等共同边界保持。

## 单篇方法研究资产（2026-11-28，当前生效）
用户确认三个子工作同步采用[W005共同方法资产规范](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/W005_METHOD_ASSET_GUIDE.md)。恢复任务时先读[本分支单篇方法目录](w005_methods/README.md)及总指南的其他子分支最新目录；重要相关论文维护一份主文档，已存在则复用，证据缺口按研究价值补核。开展下一项关联研究时同步积累/修订单篇文档，关联报告引用主文档并比较完整学习方式；每轮更新目录、STATE、LOG。其他分支资产的新证据按归属提交待整合，不并发改写对方文件。
已整理首轮资产：[固定目录](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/4bc67c2667d598f36366ad904b1e421793baf484/research/w005_methods/README.md)，GraphECL、Sp2GCL、FB-GCL（3篇），另H/Z项目内部资产（非论文）。本次复用首轮及既有原文/代码记录，保留未核部分，不新增文献研究轮次、训练或选题；此后F-R2新增RGRL、RELGCL主文档，当前5篇论文主文档及1份H/Z项目资产；开放入口保持。不是要求先整理全库再开始研究。

## 当前部分、轻量研究地图与进展
总体路线 A：分方向深入理解相互关联的成熟方法。仍未达到F方向内综合完成，不预先收敛到第一组候选。
| 关联研究组 | 入口与实际状态 |
|---|---|
| F1 表示与学习职责 | GraphECL、Sp2GCL、FB-GCL、H/Z已完成首组关联研究，CoMM等历史资产可按需复用。未穷尽近邻，保留必要补核。 |
| F2 关系与学习目标 | RGRL、RELGCL完整原文及关联研究完成首轮；RGRL代码/项目反例已核，RELGCL代码待核；GraphECL/H/Z复用。 |
| F3 共同与个体学习 | 下一项；gCooL、STAR、DCMSL等，与E共用证据，F重点在任务组织和协作而非重复群体构造。 |
| F4 训练过程组织 | CoCLR、gCooL任务日程及既有训练过程研究等；尚未开展关联研究，不等同教师/课程学习。 |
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

## 下一项具体任务 — F3：共同与个体学习的任务协同
**目的：** 研究共同语义与个体区别通过不同任务如何协同形成最终节点表示；与E共享真实机制，但F重点在训练职责与相互作用，不重复群体发现研究。
**实施：** 先读取E/B/F最新资产目录和有关gCooL、HomoGCL、CSGCL及E新增主文档；复用已核原文/代码，优先以STAR、DCMSL及实际有联系的其他成熟完整方法为入口，选择实质不同的任务组织并补关键原文/必要代码。结合F1分支/融合与F2局部/全局、角色比较及历史W004成员辅助vs自身辅助结果。明确共同/个体各学什么、共享梯度、真实节点身份负、训练日程与最终读出、作者消融和实际任务边界；不默认社区均值、多层损失、双分支或重开历史候选。若主文档归其他分支则引用，新增核查交总协调，避免重复建档。
**预期成果：** 至少一组有实质不同学习方式的完整关联认识、可复用证据及发展入口；维护单篇文档/索引、报告、STATE、LOG。F4训练过程组织仍待研究，F1/F2必要补核保留。达到3轮时结合进展做轻量阶段检查，判断是否继续F4、方向内综合或请用户选择提前发展/汇合；未授权不启动训练、正式选题或关闭宽泛方向。

## 待总体整合/共享成果
- 未整合：[F-R2固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/3f73a17b255100eedc519abb90c5f1110e583d06/research/W005_F_R2_RELATION_COMPARISON_TASKS_2026-11-28.md)；[RGRL@da59cb83](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/da59cb83623a045b9b3ca9c0601e3e06791090d5/research/w005_methods/RGRL.md)原文/代码差异及教师输入反例；[RELGCL@da5f7b55](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/da5f7b55ef5b0521e29b83c7a93e4ef59833a63e/research/w005_methods/RELGCL.md)真实比较角色、集合阈值与作者实验边界；F2关联认识，待总协调吸收。
- 未整合：[F-R1 固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/e66c64ce2d2e17b5a9e1665c64bf24c7fe2ce448/research/W005_F_R1_REPRESENTATION_TASK_ORGANIZATION_2026-11-28.md) §2.3 FB-GCL实核原文/代码边界、作者消融与历史项目v3结果；§3 四种完整组织的关联认识及H/Z位置效应边界。总协调按需吸收，不把F1发展入口提升为全局决定。
- 并行期间仅写本分支 STATE、LOG、相关报告；通过总协调同步跨方向和跨W共享认识，不并发写main/W005总分支，不自行开实验或正式选题。
