# Current Research State — W005-E 群体与成员关系、多层次表示

> 2026-11-28，W005 子工作，已完成首轮实质关联研究（1轮）。从 W005 共同快照 50fb6de6d738c8fcf6787e6767039d5c2f78202c 建立；无训练授权、未选题。继承的 R1–R4 是 W005 历史成果，不计为本子工作的完成轮次。

## 研究定位及恢复入口
- [W005 整体研究路线](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/W005_RESEARCH_ROADMAP.md) 与 [总协调 STATE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/STATE.md)：总过程、并行/汇合、用户判断与其他子工作。
- [main 共同指导](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/AGENTS.md)、[共同研究基础](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/SHARED_METHOD_DEVELOPMENT.md)、[任务定义](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/RESEARCH_TOPIC.md) 始终读最新，结合本分支 STATE 执行。
- 本入口：群体形成与利用、成员共同学习、不同层次的节点表示形成及读出；保留正负关系、表示和任务等不同位置的研究空间，不默认群体竞争。不是固定论文题目。始终服务于完整无监督节点级 GCL 及冻结线性分类，遵守共同任务边界。

## 单篇方法研究资产（2026-11-28，当前生效）
用户确认三个子工作同步采用[W005共同方法资产规范](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/W005_METHOD_ASSET_GUIDE.md)。恢复任务时先读[本分支单篇方法目录](w005_methods/README.md)及总指南的其他子分支最新目录；重要相关论文维护一份主文档，已存在则复用，证据缺口按研究价值补核。开展下一项关联研究时同步积累/修订单篇文档，关联报告引用主文档并比较完整学习方式；每轮更新目录、STATE、LOG。其他分支资产的新证据按归属提交待整合，不并发改写对方文件。
已整理首轮资产：[固定目录](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/69b501d77eae20fed3d8e2ba87a76f19a6a47a8d/research/w005_methods/README.md)，gCooL、HomoGCL、CSGCL（3篇）。本次复用首轮及既有原文/代码记录，保留未核部分，不新增文献研究轮次、训练或选题；原下一项实际研究任务与开放入口保持。不是要求先整理全库再开始研究。

## 当前部分及研究地图
总体路线 A：分方向深入理解相互关联的成熟方法。W005 R4 已研究 gCooL 完整机制及代码边界；W001/W004 有成员学习、群体竞争、多粒度表示的实际成果及重要反例。
| 关联组 | 内容和研究入口 | 当前进度 |
|---|---|---|
| E1 节点与群体学习协同 | gCooL/HomoGCL/CSGCL 三种学习职责；DCMSL等可交叉 | 首组实质进展，非全部覆盖 |
| E2 成员共同学习 | FOSSIL、STAR、N2N及历史共同判别；GroupCL是图级多子空间邻近思想，非直接节点级证据 | 下一项，尚未完成 |
| E3 群体形成与利用 | 结构/在线/软重叠/局部群体等；DCMSL、IGCL-CS等，核任务适配和D001 | E1有初步对照，未独立研究 |
| E4 多层次表示与读出 | S3-CL、EA-MGCL、FB-GCL等及与F交叉 | 未独立研究 |
组为按学习目的的轻量入口，不是互斥类别或固定任务名单；按证据调整。不能将E缩成社区对比或负分组。

## R1 已完成工作及质量
[完整关联研究报告](W005_E_R1_NODE_GROUP_COLEARNING_2026-11-28.md)，固定报告提交 [490b7a23](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/490b7a23ce5b8d7c249db54214ee350e0c05ae48/research/W005_E_R1_NODE_GROUP_COLEARNING_2026-11-28.md)。
恢复共同指导及历史，复用gCooL R4完整原文/代码，补核HomoGCL论文/代码（a253ee1a）及CSGCL完整训练代码（23a0236c，原文机制与消融沿用既有核查）。三个方法群体分别承担独立学习对象、在线关系生成与辅助目标、固定节点竞争/增强先验；真实负池和反馈、最终原图GCN读出存在实质联系与差别。
- HomoGCL代码k-means中心停止梯度，但软分配及saliency可微，节点对比经原图H更新共享GCN；代码neg项包含跨视图身份B_ii，区别论文Eq9；README Cora mean邻居正质量，不能将代码版本与论文混同。预训练K独立超参，真实类别数只用于可选下游聚类及分类；最终作者选参协议未完全核实。
- CSGCL代码默认Leiden固定社区，不需真实类数，Team-up同anchor项抵消，是按候选强度重组真实节点竞争；作者主要收益来自增强，目标独立增益有限。新增核实实际训练、读出及分类器验证选择/周期test报告的协议边界。gCooL R4实际detach、K设置及代码日程等边界保留。
- 结合Suitable共享证据：W001局部难负不利和W004自身辅助近似收益，不否定群体共同学习，也不把辅助任务/群体代理当分类贡献。
质量：本轮目标基本完成，三种组织及实际梯度区别已清楚，足以横向进入E2；未覆盖E1全部方法，未达整个E方向可汇合综合质量。CSGCL PDF直开受阻，复用历史原文；作者代码只静态核查、未训练；未穷尽近邻或证实新贡献/分类增益。组划分和本轮方法选择是按STATE的常规研究判断，非用户确定选题。

## 下一项具体任务 — E2 第一组关联研究
**目的：** 进一步研究成员作为实际共同学习单位的完整GCL，横向拓展E而非默认续接社区分配或正样本。
**实施：** 恢复旧direction-2中FOSSIL相关记录，从FOSSIL（arXiv:2502.20885）及一项真正关联的节点/子图学习方式入手（STAR、N2N需核准确论文/版本与任务；已有可信记录直接调用）。定向补原文与必要实现，厘清群体/子图形成、实际比较单位、正负角色、任务更新、最终节点表示与作者消融/适配边界。与E1及历史共同判别/局部负反例对照，比较不同成员学习组织的真实价值，不预定FGW、群体均值、几何或条件CE为新方法。
**预期成果：** 获得另一组成熟完整学习方式的可靠机制认识、组内联系及与E1互补的发展空间；记录具体遗漏、下一项任务及待共享证据。
**其他入口：** 保留E1进一步发展（独立群体学习目标与实例区分协同、动态关系反馈），E3群体形成及E4多层表示任务/读出；根据证据与用户反馈决定深化或横向研究。尚未正式进入方法定稿或实验，无训练授权。若已有充分积累，用户可提前选具体思想深入。

## 待总体整合/共享成果
未整合（由总协调记录版本）。固定报告 [W005-E R1@490b7a23](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/490b7a23ce5b8d7c249db54214ee350e0c05ae48/research/W005_E_R1_NODE_GROUP_COLEARNING_2026-11-28.md) §2–4：
- HomoGCL在线聚类中心停止梯度与soft membership可微是不同路径；saliency不仅是权重，也产生原图H的训练梯度。实际代码neg包含跨视图身份项/部分配方mean，论文Eq9/Eq8不同；无需将此差异宣称新贡献。适配K/验证测试边界见§2.2。源[固定代码](https://github.com/wenzhilics/HomoGCL/tree/a253ee1a0c0cbbb75850398ae7b680248f42277a)、[论文](https://arxiv.org/abs/2306.09614)。
- gCooL、HomoGCL、CSGCL群体三种学习职责及反馈形式、真实负池和相同读出的联系；CSGCL固定[代码](https://github.com/HanChen-HUST/CSGCL/tree/23a0236c37d7038505125303ec79e4d0ddc697ad)及既有消融/公式边界。可供B/F交叉思考，不将任一方案升为全局默认。
- GPCL主要图实例预训练/微调；GroupCL/GroupIG图级多子空间；Community-CL社区检测与GAE，均只作邻近参考，不能直接当冻结节点分类实证。
并行期间仅写本分支 STATE、LOG、相关报告/索引；通过总协调同步跨方向及跨W共享认识，不并发写 main 或 W005 总分支；不自行开实验或正式选题。
