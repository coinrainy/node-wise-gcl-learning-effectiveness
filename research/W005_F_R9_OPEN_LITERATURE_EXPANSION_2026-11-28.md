# W005-F R9 — 开放式关联论文拓展：层间学习、辅助规则、不同模块职责
2026-11-28。F累计9轮。根据用户最新阶段校正，本轮继续W005 A部分论文拓展与关联理解，不急于收敛、具体方法构思或整体综合。实际恢复main AGENTS、RESEARCH_TOPIC、SHARED_METHOD_DEVELOPMENT、W005整体路线/STATE/方法资产规范、本F STATE及B/E/F目录（F 088b85e0、B 17c06bf8、E 79fbf26e blob）；定向恢复历史A综合和旧整合分支literature/INDEX.csv，按题名/版本去重，不把历史论文称全新发现。以公开学术检索覆盖层间学习、辅助任务、多目标协作、关系与特征、多尺度及训练组织；按证据选择三篇实质补深对象，同时保存其他关联入口。不要求下一轮只研究本组。
## 1. 本轮拓展范围与论文入口
下表是本轮实际核实题录/摘要或核心机制的相关工作；不是新论文排行榜、统一适配结论、必读清单或新方法候选。
| 论文/来源 | 关联学习方式 | 当前证据与处理 |
|---|---|---|
| [LCN, Neurocomputing 2026](https://doi.org/10.1016/j.neucom.2026.132736) | 同一编码器输入、浅层、深层身份学习；Wide混合图/层次观察 | 旧C1-038，本轮复用历史及复核固定主代码，新增Wide分支事实；建主文档 |
| [Str-GCL, WWW2025](https://doi.org/10.1145/3696410.3714900) | 训练期规则辅助表示、主身份对比与辅助/主矩匹配 | 旧C1-050，复读作者稿与核心代码，建主文档 |
| [COIN, DSE 2026](https://doi.org/10.1007/s41019-025-00333-7) | 不同模块的一致、多样、充分性学习职责 | 旧C1-126，补正式全文及公开训练实现，建主文档，非默认增强路线 |
| [GCL-LRR, UAI2026](https://proceedings.mlr.press/v337/wang26h.html) | 原型对比与低秩目标、最终线性读出；噪声图邻近问题 | 正式会议题录/摘要，官方源码Statistical-Deep-Learning/GCL-LR-Attention可按需核；尚未核负对象、K、完整目标及无标签边界；本轮检索旧INDEX未见该精确题名，不声称全库首次发现 |
| [HAGCL, Pattern Recognition 2026](https://doi.org/10.1016/j.patcog.2026.113328) | 多关系与频率自适应及判别融合 | 旧C1-098，作者机构页有接受稿入口：https://researchportal.northumbria.ac.uk/en/publications/homophilic-aware-graph-contrastive-learning/ ；暂为摘要/历史线索，核真标签/类数和负样本条件，非以增强为默认 |
| [MHVGCL, Applied Soft Computing 2025](https://doi.org/10.1016/j.asoc.2025.112783) | 多跳观察的多种比较任务，和F已有MHGCL-HA同作者群高度相关 | 正式出版摘要/贡献，未核完整机制；不能仅因名称相似合并同论文，或假设与MHGCL-HA完全同实现 |
| [SLGGCL, EAAI 2025](https://doi.org/10.1016/j.engappai.2025.110203) | 局部与全局联合训练任务 | 正式摘要/旧A整合曾提及；完整目标、节点/群体负、读出待核，先复用历史再决定补深 |
| [MTGCL, Complex & Intelligent Systems 2026](https://doi.org/10.1007/s40747-025-02219-7) | 全局真实节点对比与局部结构关系任务 | 旧C1-136历史正文核查（旧C1-163已合并），本轮题录复核，不重复建档；旧树边/局部正负定义和增强矛盾待核 |
| [E²GCL, ICDE2024](https://doi.org/10.1109/ICDE60146.2024.00071) | 代表节点选择、局部子图实际对比对象及表达 | 旧C1-070，作者PDF入口https://sdiaa.github.io/papers/ICDE2024-haoyang.pdf ，本轮核摘要/首页摘录，未深读；B/E2Neg有相邻但不同论文，注意去重，不默认适配 |
其他本轮检索外围（不计九篇主关联入口）：[Graph contrastive learning with node-level accurate difference](https://doi.org/10.1016/j.fmre.2024.06.013)旧C1-117，额外差异任务及跨尺度关系，全文直开受限、节点负/预测边界未核；[CG-CGSL](https://doi.org/10.1016/j.knosys.2026.115869)摘要涉及结构优化与簇伪标签交替；[ASTRA](https://doi.org/10.1016/j.knosys.2026.116803)旧C1-100；[FA-GCL](https://doi.org/10.1016/j.neunet.2025.108045)增强为主，未深读；[LRGI](https://doi.org/10.1109/TNNLS.2025.3577702)明确预测编码式逐层训练，属于已排除主任务边界的邻近思想；[STGCN](https://doi.org/10.3934/era.2026074)半监督；[Ada-View](https://doi.org/10.1016/j.ins.2026.123762)及[RoGAT](https://doi.org/10.1016/j.knosys.2026.116946)异构图。外围只保留检索范围及任务边界，不充当完整机制证据，也不因摘要决定宽泛方向无价值。
## 2. 本轮三项实质方法资产
- [LCN](w005_methods/LCN.md)（[固定d66c81ce](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/d66c81ce5278557b4722c3df793d337a9985b40b/research/w005_methods/LCN.md)）：历史完整机制复用、正式页面片段与固定56390966源码。原图输入投影—浅层、浅层—深层均为实际身份对比，普通LCN两项双向真实负，联合Adam，原图未投影深层冻结读出；训练子集5折CV选C，3次线性探针非3 encoder seeds。**新增Wide实际代码核查**：两图共享encoder，第三项原图深层—增强深层，z3只通过编码链间接作用；if dataset == 'PubMed' or 'DBLP'恒真导致所有图实际三项单向half_CL，非论文作者意图仅大图单向。模型内dropout、残差位置和正式全文/消融受限见主文档；未运行。与F1 H/Z、GraphECL、MHGCL-HA等比较。
- [Str-GCL](w005_methods/Str_GCL.md)（[固定ab4c55e0](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/ab4c55e045d041cb80f77e05b8fec66b73da86d2/research/w005_methods/Str_GCL.md)）：作者稿§4/Eq3–11及Table1–3，固定ff89406d规则/模型/损失/训练。原身份NCE+规则自对比+主辅投影空间的均值/协方差匹配；规则初始化参数可训练，正节点标量在归一化规则对比中相消，仍可经匹配影响最终主GCN；规则MLP实际使用view.feature非PCA。LGTC实际PCA8、全局均值含自身、邻居零相似忽略。最终只读原图GCN。作者Table2 Cora/CiteSeer/Photo基础83.96/71.97/91.92、去rule84.76/73.07/93.49、去cross83.73/72.19/93.16、完整84.89/73.58/93.90。Cora仅rule反低于基础，不以作者文字笼统归因；没有同容量无规则辅助的强替代。原文正式超参附录有README更正，严格选参和所有plugin代码未重审。
- [COIN](w005_methods/COIN.md)（[固定1a4d80d9](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/1a4d80d995080515e7416c18f8399e29861e58fb/research/w005_methods/COIN.md)）：正式全文§4 Eq23/25、§5文字及固定5c6537fb主代码。原文增强器差异与一致性约束、编码器身份对比与输入—表示充分性要求有不同目的。实际公开代码三个optimizer；主encoder只受身份对比，ib独立GConv对齐detach主投影；generator阶段增强输入detach阻断对比梯度，正则实际JSD不同Eq23 MSE，未见ib梯度清零。导入多个未定义类（默认TopoSimMTA也缺），可见CVA使用真类数构造部分层、实际作用未能全核；不能称源码完整合规或发表结果必然由此版本产生。实际分类冻结主原/增强H平均、逐encoder epoch取最大test并返回Optuna，违反项目严格测试隔离。作者文字InfoBal相对Min-Max平均准确率提高5.15%、Reg-Max相对Min-Max2.99%，表3/7逐格未取得、不当盲测证据。只作为不同模块职责的邻近GCL比较，不预设增强或MI重理论路线。
## 3. 本组关联认识（不做F总体综合）
| 完整方式 | 学习任务如何联系 | 最终读出 |
|---|---|---|
| LCN | 输入及编码层次作为不同观察，真实节点身份竞争直接/间接共同更新同一编码链 | 原图深层 |
| Str-GCL | 主节点实例任务与辅助自身区别分别存在，投影分布矩匹配连接其更新 | 原图GCN，不拼辅助 |
| COIN原文 | 生成器学习观察差异/一致性，编码器学习节点区别/信息保留 | 作者分类logistic；确切原文读出未核 |
| COIN公开路径 | 主对比、ib独立任务、generator更新分离，但核心detach/缺类导致原文协作未必成立 | 主原图与增强平均 |
这不是三种互斥新方向。LCN与历史H/Z说明不同层承担学习职责并非必须额外模型；Str-GCL与GraphECL/WCL、W004辅助对照说明训练期辅助作用并不依赖拼接读出，需要实际路径影响最终表示；COIN与FOSSIL、CaliGCL、gCooL说明不同任务的参数及时点控制有成熟先例，并必须区分原文和实际梯度。不能把不同任务数量、较低loss、表格收益或更复杂规则直接等同互补分类特征。本轮只形成论文关联知识，不从中挑选正式课题或提出新实现。
## 4. 质量与接续
本轮从多个入口实际检索九项重点关联论文，补深历史三篇并建独立主文档，其他六篇为题录/摘要/既有记录或原文入口，不能算六篇完整深读；未核实它们是否全部为旧库之外新增。覆盖增加主要为层间/宽式学习、训练期规则辅助及不同模块职责的完整机制，同时拓宽保留的论文线索；未穷尽F、未统一评价或新增实验。LCN全文/作者消融、COIN表格及完整可运行版本、Str-GCL其他插件协议等缺口按价值保留。未开展F整体综合、方法构思、选题。
**下一轮仍为F开放式关联论文拓展。** 可从本轮未充分核实的GCL-LRR、MHVGCL、HAGCL、SLGGCL、MTGCL、E²GCL以及此前其他研究入口选择关联论文，但并非固定顺序/必读清单。优先继续寻找现有知识未充分涵盖的成熟GCL完整学习方式，并沿真实相关论文引用/发展脉络补充代表工作，兼顾近年和重要前序；不因为LCN/Str-GCL/COIN已建档就结束层间/辅助/任务协作研究，不转向单一机制或强制收敛。先恢复索引去重及已有证据，定向查原文、必要代码、真实负、任务更新与读出；分开记录题录和已核完整方法，更新单篇主文档、关联报告、STATE/LOG。阶段转换由用户决定。
仅写F分支；三篇主文档与新增论文入口记录待总协调吸收，非同步触发。main/B/E/总协调/Suitable未改。