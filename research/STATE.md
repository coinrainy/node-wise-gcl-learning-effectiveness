# Current Research State — W005-B 负样本学习

> 2026-11-28，W005子工作，已完成1轮实质关联研究。从W005共同快照50fb6de6d738c8fcf6787e6767039d5c2f78202c建立；继承的W005 R1–R4为历史成果，不计本子工作。无训练授权、未正式选题。

## 研究定位及恢复入口
- [W005整体研究路线](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/W005_RESEARCH_ROADMAP.md) 与 [总协调STATE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/STATE.md)：总过程、并行/汇合、用户判断及其他子工作。
- [main共同指导](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/AGENTS.md)、[共同研究基础](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/SHARED_METHOD_DEVELOPMENT.md)、[任务定义](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/RESEARCH_TOPIC.md) 始终读最新。
- 本入口：假负识别与利用、有效困难负、多负对象竞争及参与组织。可独立或交叉，不将负学习强制转化为群体学习，不预设底座。始终服务真实同配属性图的完整无监督节点级GCL、真实节点负样本和冻结线性分类；训练不用真实标签/类别数。

## 单篇方法研究资产（2026-11-28，当前生效）
用户确认三个子工作同步采用[W005共同方法资产规范](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/W005_METHOD_ASSET_GUIDE.md)。恢复任务时先读[本分支单篇方法目录](w005_methods/README.md)及总指南的其他子分支最新目录；重要相关论文维护一份主文档，已存在则复用，证据缺口按研究价值补核。开展下一项关联研究时同步积累/修订单篇文档，关联报告引用主文档并比较完整学习方式；每轮更新目录、STATE、LOG。其他分支资产的新证据按归属提交待整合，不并发改写对方文件。
已整理首轮资产：[固定目录](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/3dee571bfea6cb308522f54b7bd98530529a0aa1/research/w005_methods/README.md)，ProGCL、Node Similarity、AUGCL、GRAPE、NML-GCL（5篇）。本次复用首轮及既有原文/代码记录，保留未核部分，不新增文献研究轮次、训练或选题；原下一项实际研究任务与开放入口保持。不是要求先整理全库再开始研究。

## 当前部分及关联组进度
总体路线第一部分A：分方向深入理解相互关联的成熟方法。已有main共同基础、W001负关系/负集合实验、W003/W004负样本研究、W005 R1/R3。轻量地图见[R1报告](W005_B_R1_NEGATIVE_SUITABILITY_HARDNESS_UTILIZATION_2026-11-28.md) §1。
- 第一组（负关系适合性、困难程度及实际利用）：已完成首轮关联研究，见下节。其内部若干实现/原文仍可按方法发展需要补核。
- 第二组（多负对象竞争与集合组织）：下一项实际任务，见下节；已有PNS、W001 R25、W004 R2等记录不等于本组已完成。
- 动态负参与（AdNGCL、NegAmplify、PiGCL等）、负对象构造（ProGCL-mix、M-Mix、ID-MixGCL等）可独立或与前两组交叉；不恢复旧候选，不固定组数。
- 尚未形成B方向综合或正式方法选择。

## 第1轮成果与质量（2026-11-28）
[详细报告（固定提交）](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/4819ef29015c0f2407ccb4c31e794acf03d2b6d2/research/W005_B_R1_NEGATIVE_SUITABILITY_HARDNESS_UTILIZATION_2026-11-28.md)
- 继承ProGCL、Node Similarity既有原文/实现记录；新核AUGCL v2完整方法及节点结果与图级公开代码边界、GRAPE官方四文件、NML-GCL正式PDF方法/算法/消融。三种新增理解是关系划分的不确定性困难权、潜在关系的正负角色利用、可学习负度量与编码器的交替优化。不是三种分数拼接或统一群体任务。
- 具体更正：GRAPE代码mask为软关系减负作用，weight增加同视图正项同时保留原负项；分母跨视图正分数存在重复计入边界；不把其默认当标准GRACE二值mask。AUGCL公开代码是GraphCL图级，不用作GCA节点实现认证。NML正式Table1支持负度量学习，但M参数冻结不必然意味着m对输入detach；源代码未核。
- 联结Suitable实际反例：W001同一可靠性估计转硬top在不同配方会产生不同曝光与效果，强配方seed0随机83.9630、质量81.8148（开发验证）；W003统一q冻结测试85.3429、条件85.3167（3编码器seed、锁定后测试），提示成熟普通学习已能处理部分困难关系。两者不否定宽泛负学习或作者软权。
- 研究增量：关系是否适合作为负、当前困难度、实际竞争作用和反馈是不同层次；对固定权的真实负梯度由权×指数相似度/总分母决定，权与学习作用不可混同。独立可发展入口为适合性/困难性与学习责任、同一关系不同角色利用、负度量与编码器协同，保留多负组织。没有新候选定稿、实验或分类提升结论。
- 目标达成：本轮地图与第一组关联研究达到可接续程度；对完整机制的理解有实质增量，非仅罗列。GRAPE原文403、原作者消融未新核；AUGCL节点级代码未找到，Node Similarity正式实现/读出、NML源码/补充协议仍有缺口；近期近邻未穷尽。总体方向覆盖未完成，不标记方向内综合完成。

## 下一项具体任务 — B入口第二轮
**目的：** 将研究视野由单个负样本的适合性和困难程度拓展到多个真实负对象如何共同参与节点对比，不预设必须利用群体关系。
**实施：** 利用W004 R2、W001 R25和其他既有完整记录；从PNS的多样性/DPP及实际随机游走节点对比（核原文身份、任务、评价）、NegAmplify的难度层覆盖及损失调度、AdNGCL的active负与固定候选池/更新为入口，根据真实学习联系补核有关成熟完整方法。重点还原采样候选、正负角色、目标、训练更新、最终读出和作者实验；区分多负之间互补性、覆盖、参与时机与预算。结合W001真实质量排序/简单多样性/facility反例，避免恢复R24/R25旧变体。
**预期成果：** 第二组相关完整学习方式的关联认识及可发展的实际学习方式，明确与第一组的联系、不同证据和剩余缺口。不重新大范围综述，不要求立即定题或训练。
**分岔：** 用户若对第一组某个入口感兴趣可直接改为深化；否则普通接续执行上述第二组。后续依据实际进展决定动态参与/构造负对象或方向内综合；重要方法选择及实验须用户判断。

## 待总体整合/共享成果
未整合：R1固定证据 [报告提交4819ef29](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/4819ef29015c0f2407ccb4c31e794acf03d2b6d2/research/W005_B_R1_NEGATIVE_SUITABILITY_HARDNESS_UTILIZATION_2026-11-28.md) §3.3–3.5、§4–6。GRAPE实际两种角色学习及软mask纠正、AUGCL图级/节点边界、NML学习反馈和适合性/困难性/实际作用的统一认识可供E/F与其他W调用。总协调按实际读取版本核实后写入共同知识；本轮仅写B分支，不并发修改main或W005总分支，不改Suitable。
