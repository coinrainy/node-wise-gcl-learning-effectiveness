# Current Research State — W005-E 群体与成员关系、多层次表示

> 2026-11-28，W005 子工作，已完成两轮实质关联研究（2轮）。从 W005 共同快照 50fb6de6d738c8fcf6787e6767039d5c2f78202c 建立；无训练授权、未选题。继承的 R1–R4 是 W005 历史成果，不计为本子工作的完成轮次。

## 研究定位及恢复入口
- [W005 整体研究路线](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/W005_RESEARCH_ROADMAP.md) 与 [总协调 STATE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/STATE.md)：总过程、并行/汇合、用户判断与其他子工作。
- [main 共同指导](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/AGENTS.md)、[共同研究基础](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/SHARED_METHOD_DEVELOPMENT.md)、[任务定义](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/RESEARCH_TOPIC.md) 始终读最新，结合本分支 STATE 执行。
- 本入口：群体形成与利用、成员共同学习、不同层次的节点表示形成及读出；保留正负关系、表示和任务等不同位置的研究空间，不默认群体竞争。不是固定论文题目。始终服务于完整无监督节点级 GCL 及冻结线性分类，遵守共同任务边界。

## 单篇方法研究资产（2026-11-28，当前生效）
用户确认三个子工作同步采用[W005共同方法资产规范](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/W005_METHOD_ASSET_GUIDE.md)。恢复任务时先读[本分支单篇方法目录](w005_methods/README.md)及总指南的其他子分支最新目录；重要相关论文维护一份主文档，已存在则复用，证据缺口按研究价值补核。开展下一项关联研究时同步积累/修订单篇文档，关联报告引用主文档并比较完整学习方式；每轮更新目录、STATE、LOG。其他分支资产的新证据按归属提交待整合，不并发改写对方文件。
首轮资产：[固定目录](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/69b501d77eae20fed3d8e2ba87a76f19a6a47a8d/research/w005_methods/README.md)，gCooL、HomoGCL、CSGCL（3篇）。本次复用首轮及既有原文/代码记录，保留未核部分，不新增文献研究轮次、训练或选题；原下一项实际研究任务与开放入口保持。不是要求先整理全库再开始研究。R2新增[GSC](w005_methods/GSC.md)和[FOSSIL](w005_methods/FOSSIL.md)两篇完整方法主文档；当前本分支独立主文档5篇，另复用旧N2N机制记录。

## 当前部分及研究地图
总体路线 A：分方向深入理解相互关联的成熟方法。W005 R4 已研究 gCooL 完整机制及代码边界；W001/W004 有成员学习、群体竞争、多粒度表示的实际成果及重要反例。
| 关联组 | 内容和研究入口 | 当前进度 |
|---|---|---|
| E1 节点与群体学习协同 | gCooL/HomoGCL/CSGCL 三种学习职责；DCMSL等可交叉 | 首组实质进展，非全部覆盖 |
| E2 成员共同学习 | GSC→FOSSIL直接方法谱系、历史N2N及共同判别；STAR等仍保留，GroupCL是图级邻近思想 | 首组基本完成，非穷尽 |
| E3 群体形成与利用 | 结构/在线/软重叠/局部群体等；DCMSL、IGCL-CS等，核任务适配和D001 | E1有初步对照，未独立研究 |
| E4 多层次表示与读出 | S3-CL、EA-MGCL、FB-GCL等及与F交叉 | 下一项，尚未独立研究 |
组为按学习目的的轻量入口，不是互斥类别或固定任务名单；按证据调整。不能将E缩成社区对比或负分组。

## R1 已完成工作及质量
[完整关联研究报告](W005_E_R1_NODE_GROUP_COLEARNING_2026-11-28.md)，固定报告提交 [490b7a23](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/490b7a23ce5b8d7c249db54214ee350e0c05ae48/research/W005_E_R1_NODE_GROUP_COLEARNING_2026-11-28.md)。
恢复共同指导及历史，复用gCooL R4完整原文/代码，补核HomoGCL论文/代码（a253ee1a）及CSGCL完整训练代码（23a0236c，原文机制与消融沿用既有核查）。三个方法群体分别承担独立学习对象、在线关系生成与辅助目标、固定节点竞争/增强先验；真实负池和反馈、最终原图GCN读出存在实质联系与差别。
- HomoGCL代码k-means中心停止梯度，但软分配及saliency可微，节点对比经原图H更新共享GCN；代码neg项包含跨视图身份B_ii，区别论文Eq9；README Cora mean邻居正质量，不能将代码版本与论文混同。预训练K独立超参，真实类别数只用于可选下游聚类及分类；最终作者选参协议未完全核实。
- CSGCL代码默认Leiden固定社区，不需真实类数，Team-up同anchor项抵消，是按候选强度重组真实节点竞争；作者主要收益来自增强，目标独立增益有限。新增核实实际训练、读出及分类器验证选择/周期test报告的协议边界。gCooL R4实际detach、K设置及代码日程等边界保留。
- 结合Suitable共享证据：W001局部难负不利和W004自身辅助近似收益，不否定群体共同学习，也不把辅助任务/群体代理当分类贡献。
质量：本轮目标基本完成，三种组织及实际梯度区别已清楚，足以横向进入E2；未覆盖E1全部方法，未达整个E方向可汇合综合质量。CSGCL PDF直开受阻，复用历史原文；作者代码只静态核查、未训练；未穷尽近邻或证实新贡献/分类增益。组划分和本轮方法选择是按STATE的常规研究判断，非用户确定选题。

## R2 已完成工作及质量
[关联报告](W005_E_R2_SUBGRAPH_MEMBER_COLEARNING_2026-11-28.md)（[固定版本ee5f5ec](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/ee5f5ecf7e62405d048f26adf8c4a34811a243d3/research/W005_E_R2_SUBGRAPH_MEMBER_COLEARNING_2026-11-28.md)）；[GSC主文档](w005_methods/GSC.md)、[FOSSIL主文档](w005_methods/FOSSIL.md)。按照STATE深入E2；恢复历史N2N记录，未在取得的旧direction-2记录中找到FOSSIL专篇。以FOSSIL原文明确前身GSC替代仅按主题选STAR/N2N，形成直接发展脉络。
- GSC：重叠局部子图保留成员及内部关系，WD/GWD学习，论文§4.2已写共享T，实际GWD用T_wd；缺传统真实节点负，代码按测试选encoder。FOSSIL：保留子图任务、加双向真实节点InfoNCE及共享权属性/结构融合；实际双步训练，gate停止梯度/固定表示后独立优化；FGWD成本及邻接、温度、采样等代码与论文有差异；v2节点池为成员并集。
- FOSSIL Table3作者消融显示FGWD+node比FGWD-only前三个同配图有益、CS略降；pooling cosine+node在CiteSeer和CS反而更好；缺同架构纯节点对比控制，不能确认子图任务独立增量。Table4解耦架构影响显著。代码LRE独立最大test，需改评价协议，不推断论文一定运行该版本。GSC/FOSSIL作者协议不同，不跨表排名。
- 与E1关联：群体可以是保留成员关系的比较对象，不只为节点提供归属、中心或选择权；同一节点能参与多个重叠子图任务，仍可保留节点身份区别。真实发展入口：整体成员任务与节点任务协同、重叠群体中学习职责、群体任务与最终多层表示形成配合。不预设OT、几何或增强为创新，不重做历史候选。
质量：E2首组目标基本完成；原文及固定主代码有实质新核，直接方法发展关系明确。部分截图受限，用arXiv补核关键图表；未运行代码/重新训练、未找到旧FOSSIL专篇、未覆盖STAR/N2N期刊版本及其他全部成员学习方式。未建立新方法独立贡献或分类增益；E整体尚未综合。可横向拓宽，避免围绕OT/子图变体收敛。

## 下一项具体任务 — E4 第一组：多层次表示形成与读出
**目的：** 从E1群体/节点职责与E2成员集合比较进一步拓宽，理解多层次表示怎样协同形成最终节点表示，而非延续同一种社区或子图任务。
**实施：** 恢复既有S3-CL原文/代码差异、EA-MGCL审查及MGRD/GL-GCL等记录；先从S3-CL及一项真正相关、完整证据充分的成熟方法切入（EA-MGCL如无法取得关键全文则换证据充分的相关方法）。按方法资产规范查各分支索引去重，复用既有可信主文档，必要时核原文/代码；厘清不同层次表示的来源、是否共享或独立、正负角色、学习目标/梯度、最终读出、作者消融及类数/真实负/冻结评估边界。与E1/E2及历史实际读出和辅助对照结合，不预设新增表示/损失。
**预期成果：** 一组与E1/E2实质不同的多层表示学习组织、完整方法资产及关联认识，识别发展空间和重要遗漏。
**其他入口及复盘：** E3群体形成与利用仍待独立开展；保留E1进一步发展、E2其他成员方式及与F交叉。R3后按实质覆盖做轻量阶段检查，决定补核、E3或方向内综合，不强制阶段/轮次。用户可提前选择有依据的发展入口；无实验授权、未正式选题。

## 待总体整合/共享成果
未整合（由总协调记录版本）。固定报告 [W005-E R1@490b7a23](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/490b7a23ce5b8d7c249db54214ee350e0c05ae48/research/W005_E_R1_NODE_GROUP_COLEARNING_2026-11-28.md) §2–4：
- HomoGCL在线聚类中心停止梯度与soft membership可微是不同路径；saliency不仅是权重，也产生原图H的训练梯度。实际代码neg包含跨视图身份项/部分配方mean，论文Eq9/Eq8不同；无需将此差异宣称新贡献。适配K/验证测试边界见§2.2。源[固定代码](https://github.com/wenzhilics/HomoGCL/tree/a253ee1a0c0cbbb75850398ae7b680248f42277a)、[论文](https://arxiv.org/abs/2306.09614)。
- gCooL、HomoGCL、CSGCL群体三种学习职责及反馈形式、真实负池和相同读出的联系；CSGCL固定[代码](https://github.com/HanChen-HUST/CSGCL/tree/23a0236c37d7038505125303ec79e4d0ddc697ad)及既有消融/公式边界。可供B/F交叉思考，不将任一方案升为全局默认。
- GPCL主要图实例预训练/微调；GroupCL/GroupIG图级多子空间；Community-CL社区检测与GAE，均只作邻近参考，不能直接当冻结节点分类实证。
新增R2待整合（固定报告[ee5f5ec](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/ee5f5ecf7e62405d048f26adf8c4a34811a243d3/research/W005_E_R2_SUBGRAPH_MEMBER_COLEARNING_2026-11-28.md) §2–4）：
- GSC/FOSSIL完整直接方法谱系：子图成员及内部结构共同匹配，FOSSIL恢复传统真实节点对比、共享权双通道融合；GSC原文共享T及代码实际WD计划耦合，不能称旧机制完全独立。GSC不含真实节点负；FOSSILv2子图并集真实负，非全图池。
- FOSSIL实际gate两步更新与contrast detach，实际FGWD内部cost不是论文纯邻接；最终原图融合H，适合F共享。Table3缺同架构node-only控制，复杂FGWD非普适超pooling；Table4架构重要。GSC按测试选encoder，FOSSIL LRE独立test最大，均需严格协议适配。主文档见[本分支目录](w005_methods/README.md)，固定原始代码和表格出处在文档内。非新训练/正式候选。
并行期间仅写本分支 STATE、LOG、相关报告/索引；通过总协调同步跨方向及跨W共享认识，不并发写 main 或 W005 总分支；不自行开实验或正式选题。
