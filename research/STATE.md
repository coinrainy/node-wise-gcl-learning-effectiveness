# Current Research State — W005-B 负样本学习

> 2026-11-28，W005子工作，已完成2轮实质关联研究。从W005共同快照50fb6de6d738c8fcf6787e6767039d5c2f78202c建立；继承的W005 R1–R4为历史成果，不计本子工作。无训练授权、未正式选题。

## 研究定位及恢复入口
- [W005整体研究路线](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/W005_RESEARCH_ROADMAP.md) 与 [总协调STATE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/STATE.md)：总过程、并行/汇合、用户判断及其他子工作。
- [main共同指导](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/AGENTS.md)、[共同研究基础](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/SHARED_METHOD_DEVELOPMENT.md)、[任务定义](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/RESEARCH_TOPIC.md) 始终读最新。
- 本入口：假负识别与利用、有效困难负、多负对象竞争及参与组织。可独立或交叉，不将负学习强制转化为群体学习，不预设底座。始终服务真实同配属性图的完整无监督节点级GCL、真实节点负样本和冻结线性分类；训练不用真实标签/类别数。

## 单篇方法研究资产（2026-11-28，当前生效）
用户确认三个子工作同步采用[W005共同方法资产规范](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/W005_METHOD_ASSET_GUIDE.md)。恢复任务时先读[本分支单篇方法目录](w005_methods/README.md)及总指南的其他子分支最新目录；重要相关论文维护一份主文档，已存在则复用，证据缺口按研究价值补核。开展下一项关联研究时同步积累/修订单篇文档，关联报告引用主文档并比较完整学习方式；每轮更新目录、STATE、LOG。其他分支资产的新证据按归属提交待整合，不并发改写对方文件。
已整理首轮资产：[固定目录](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/3dee571bfea6cb308522f54b7bd98530529a0aa1/research/w005_methods/README.md)，ProGCL、Node Similarity、AUGCL、GRAPE、NML-GCL（5篇）。本次复用首轮及既有原文/代码记录，保留未核部分，不新增文献研究轮次、训练或选题；本次组织调整不改变研究轮次。不是要求先整理全库再开始研究。
第二轮已新增PNS、NegAmplify独立文档并登记[AdNGCL v2历史完整主文档](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/7943c98e6b2883c64dff2f4187be8ca58832d9aa/research/PHASE3_B_ADNGCL_V2_MECHANISM_REVIEW_2026-11-26.md)，现本目录有8个核心论文入口（7份本分支文件、1份共享既有专篇）。具体证据范围见索引及报告。

## 当前部分及关联组进度
总体路线第一部分A：分方向深入理解相互关联的成熟方法。已有main共同基础、W001负关系/负集合实验、W003/W004负样本研究、W005 R1/R3。轻量地图见[R1报告](W005_B_R1_NEGATIVE_SUITABILITY_HARDNESS_UTILIZATION_2026-11-28.md) §1。
- 第一组（负关系适合性、困难程度及实际利用）：已完成首轮关联研究，见下节。其内部若干实现/原文仍可按方法发展需要补核。
- 第二组（多负对象竞争与集合组织）：已完成首轮关联研究，PNS、NegAmplify、AdNGCL v2为主组；E2Neg仅作节点角色参照。
- 第三组（负对象构造及实际学习作用）：下一项具体研究任务。动态负参与已有NegAmplify/AdNGCL基础，PiGCL等关系动态及潜在假负利用仍可独立或交叉补核；不恢复旧候选，不固定组数。
- 尚未形成B方向综合或正式方法选择。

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

## 下一项具体任务 — B入口第三轮
**目的：** 研究负对象如何被构造以及以不同学习角色进入完整GCL，拓展到采样之外的负学习方式。
**实施：** 恢复ProGCL-mix主文档、W005 R1/R2关于M-Mix、ID-MixGCL的原文和实现记录；按实际联系选择不同构造职责的成熟方法，区别额外合成困难负、真实负表示调整与混合query/身份任务。DropMix先按实际节点—图摘要BCE边界理解，反事实困难负先核任务层级；不恢复旧混合候选，不把混合或增加负数量本身视为贡献。已有可共享主文档优先复用，按关键缺口补原文、代码，记录实际正负角色、真实节点负保留、目标及更新、最终读出、作者实验/适配边界。同步建档/更新索引和关联报告。
**预期成果：** 第三组不同负对象组织的完整学习认识及其与B1/B2的联系，明确可发展入口和重要缺口。随后做一次B方向阶段检查，判断能否方向内综合/向总协调提交阶段成果、提前由用户选择方法发展，还是补动态负关系与假负利用等具体缺口。不机械续接采样或混合公式。
**分岔：** 用户可选择先深入B1/B2任一入口；无新实验授权或正式选题，原任务边界保持。

## 待总体整合/共享成果
未整合：R1固定证据 [报告提交4819ef29](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/4819ef29015c0f2407ccb4c31e794acf03d2b6d2/research/W005_B_R1_NEGATIVE_SUITABILITY_HARDNESS_UTILIZATION_2026-11-28.md) §3.3–3.5、§4–6。GRAPE实际两种角色学习及软mask纠正、AUGCL图级/节点边界、NML学习反馈和适合性/困难性/实际作用的统一认识可供E/F与其他W调用。总协调按实际读取版本核实后写入共同知识；本轮仅写B分支，不并发修改main或W005总分支，不改Suitable。

未整合：R2 [固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/d149f697879e6ed2cd7cbbf927ff2174d6fc5b2d/research/W005_B_R2_NEGATIVE_SET_ORGANIZATION_2026-11-28.md) §2–5，PNS的真实子图表示及集合多样性、NegAmplify的论文/实现差异、AdNGCL v2候选容量与实际参与/固定预算组内刷新、三种多样性及实际负梯度的区别。共享主文档AdNGCL位于历史整合分支，B仅登记，不修改其他分支；总协调按证据版本吸收。
