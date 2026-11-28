# Current Research State — W005-F 学习任务组织

> 2026-11-28，W005 子工作 ACTIVE，已完成第1轮实质关联研究（F1首轮）。从 W005 共同快照 50fb6de6d738c8fcf6787e6767039d5c2f78202c 建立；无训练授权、未选题。继承的 R1–R4 是 W005 历史成果，不计为本子工作轮次。

## 研究定位及恢复入口
- [W005 整体研究路线](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/W005_RESEARCH_ROADMAP.md) 与 [总协调 STATE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/STATE.md)：总过程、并行/汇合、用户判断与其他子工作。
- [main 共同指导](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/AGENTS.md)、[共同研究基础](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/SHARED_METHOD_DEVELOPMENT.md)、[任务定义](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/RESEARCH_TOPIC.md) 始终读最新。
- F入口：不同学习对象与目标、不同表示承担的任务、任务间协作、共同与个体语义、训练过程组织；不等同多头、额外损失、群体辅助。不预设论文题目或基础框架，完整无监督节点级GCL、真实传统节点负、冻结线性分类等共同边界保持。

## 单篇方法研究资产（2026-11-28，当前生效）
用户确认三个子工作同步采用[W005共同方法资产规范](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/W005_METHOD_ASSET_GUIDE.md)。恢复任务时先读[本分支单篇方法目录](w005_methods/README.md)及总指南的其他子分支最新目录；重要相关论文维护一份主文档，已存在则复用，证据缺口按研究价值补核。开展下一项关联研究时同步积累/修订单篇文档，关联报告引用主文档并比较完整学习方式；每轮更新目录、STATE、LOG。其他分支资产的新证据按归属提交待整合，不并发改写对方文件。
已整理首轮资产：[固定目录](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/4bc67c2667d598f36366ad904b1e421793baf484/research/w005_methods/README.md)，GraphECL、Sp2GCL、FB-GCL（3篇），另H/Z项目内部资产（非论文）。本次复用首轮及既有原文/代码记录，保留未核部分，不新增文献研究轮次、训练或选题；原下一项实际研究任务与开放入口保持。不是要求先整理全库再开始研究。

## 当前部分、轻量研究地图与进展
总体路线 A：分方向深入理解相互关联的成熟方法。仍未达到F方向内综合完成，不预先收敛到第一组候选。
| 关联研究组 | 入口与实际状态 |
|---|---|
| F1 表示与学习职责 | GraphECL、Sp2GCL、FB-GCL、H/Z已完成首组关联研究，CoMM等历史资产可按需复用。未穷尽近邻，保留必要补核。 |
| F2 关系与学习目标 | RGRL、RELGCL及其他不同关系比较方式；GraphECL/H/Z已有证据。下一项。 |
| F3 共同与个体学习 | gCooL、STAR、DCMSL等；尚未开展方向内关联研究，与E共用证据，F重点在任务组织和协作而非重复群体构造。 |
| F4 训练过程组织 | CoCLR、gCooL任务日程及既有训练过程研究等；尚未开展关联研究，不等同教师/课程学习。 |
组可调整、交叉、增加或先发展其中特定研究思想，不是固定论文列表与顺序。

## 已完成 F-R1 与质量
[第一轮报告](W005_F_R1_REPRESENTATION_TASK_ORGANIZATION_2026-11-28.md)（固定证据[e66c64ce](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/e66c64ce2d2e17b5a9e1665c64bf24c7fe2ce448/research/W005_F_R1_REPRESENTATION_TASK_ORGANIZATION_2026-11-28.md)）。恢复main和总路线、W005 R4及W002证据；复核Sp2GCL原文/消融，新增FB-GCL完整原文图/式/消融与作者固定代码2c172a7b，重读Suitable H/Z关键损失及FB-GCL历史结果，继承已核GraphECL、Sp2GCL代码及CoMM证据。
- 四种实质不同的完整学习组织：GraphECL跨模型邻域任务与两类真实负、最终单MLP；Sp2GCL跨来源真实实例对比，作者节点代码平均读出；FB-GCL分支关系任务+直接训练融合表示，结构/属性目标共同反向；H/Z不同层目标共同训练一个编码器。不是相同的双路框架或额外损失变体。
- FB-GCL作者TableIV Cora84.47（去分支任务）/84.66（去融合属性任务）/85.00，Computers88.63/88.96/89.61，Photo92.92/93.71/93.71。实际代码归一化余弦指数且该路径无temp、在线属性中心可微、融合及分支联合更新，验证并列取test；非邻居负不等同传统实例负，作者明确与GAE结构重建相关。不能直接作为本项目完整合规训练；保留真实学习职责和直接训练联合表示的思想。
- H/Z特定配方对齐消融两图结果不同且权重/图/读出不同，每臂单encoder seed，不能把某层作用泛化。历史关系组合正目标只替换H正对角、保留非对角真实负；不同位置的同一关系作用并不等价。FB-GCL/GraphECL项目结果单seed历史test-guided，不排名。
- 发展入口：跨表示真实比较协作、直接训练最终联合表示、同一表示承担不同种类的比较。只形成有依据的研究认识和后续入口，未提出新候选、未选择唯一底座、未声称创新/分类增益。
目标达成：F1首轮完成，F整体A部分未完成。覆盖了四种实质不同的完整组织并区分更新、真实负、最终读出及原文/代码；FB-GCL新增证据较扎实，足以进入另一组，而非继续局部变体。未穷尽F1、未重审全部Sp2GCL/FB-GCL代码入口、未运行任何训练。具体边界见报告§4。

## 下一项具体任务 — F2 第一轮：关系与比较任务
**目的：** 把研究范围从多表示职责扩展到不同学习任务本身：模型怎样通过不同的节点比较目的共同形成有判别能力的同一表示。
**实施：** 从RGRL（CIKM2022，https://arxiv.org/abs/2208.10493）与RELGCL（IJCAI2025，https://ijcai.org/proceedings/2025/358）相关完整学习方式出发，优先恢复已有论文/代码报告和W005 R3；GraphECL、H/Z为本轮已核桥梁。按缺口补原文、必要作者代码，明确输入/编码/实际比较对象、身份与关系参照、传统真实负是否实际保留（不要把归一化参照自动算作负样本）、多种目标/更新/读出、作者消融及任务边界。RGRL当前仅核题名、摘要和官方入口，未声称完整理解。可以按真实关联纳入其他成熟方式；不默认群体、多分支、教师或负权。
**预期成果：** 至少一组相关完整机制及相互联系、真实可继承机制、不同学习目的的潜在发展空间和关键未覆盖事项。不是新一轮大综述或立刻设新公式。F1有重要缺口时可回补，F3/F4保留；若足以支持具体发展，呈现选择供用户判断，未授权不启动训练或正式选题。

## 待总体整合/共享成果
- 未整合：[F-R1 固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/e66c64ce2d2e17b5a9e1665c64bf24c7fe2ce448/research/W005_F_R1_REPRESENTATION_TASK_ORGANIZATION_2026-11-28.md) §2.3 FB-GCL实核原文/代码边界、作者消融与历史项目v3结果；§3 四种完整组织的关联认识及H/Z位置效应边界。总协调按需吸收，不把F1发展入口提升为全局决定。
- 并行期间仅写本分支 STATE、LOG、相关报告；通过总协调同步跨方向和跨W共享认识，不并发写main/W005总分支，不自行开实验或正式选题。
