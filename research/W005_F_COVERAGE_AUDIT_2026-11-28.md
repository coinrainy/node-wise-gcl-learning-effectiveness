# W005-F R14后：学习任务组织方向专项覆盖初步复核
2026-11-28。用户询问是否仿照假负/困难负专项检查当前F方向覆盖。本次为论文研究阶段的覆盖审查与接续调整，不增加实质精读轮次，不进行方向整体综合、方法构思、选题或训练。

## 1. 实际恢复、检索及判断
恢复F STATE（ddd916db）、F方法目录（eaef1b55）、B最新STATE（ef94ef77）、E最新目录（e1d7d581）、共同指导/整体路线；参照B的[困难负与假负专项复核](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/W005_B_HARD_FALSE_NEGATIVE_COVERAGE_AUDIT_2026-11-28.md)（bf52433c）。核整合历史literature/INDEX.csv（095b9757）及B统一基准、E ASP-adaptive文档，按不同目标、联合任务、任务选择/分配、任务协作/训练过程等进行多组外部定向检索。以下为现有知识的初步审查与可追溯遗漏，不是数据库全量检索或全面原文精读，不给覆盖率/自评分数。

**独立判断：不能确认F覆盖充分。** R1–R14的33份图相关方法文档、3份跨领域及H/Z内部资产都保留，代表真实进展，但存在三项组织问题：
- 沿已读论文拓展不等于从整个方向各核心问题出发查漏；R9–R14增加资产后没有按学习任务本身重新审查覆盖。
- 多视图/多分支表示、组合损失已有较广证据；任务之间的实际互补与干扰、任务选择与节点分配、不同训练阶段的协作研究尚不成体系，不能被邻近方法数量代替。
- 历史索引中的核心论文、统一基准的任务/对比模式结果、B/E新资产与F记录没有系统连起来。正式全文/实现/冻结评价的缺口必须与文献遗漏分开；邻近任务不算直接合规证据。

## 2. 专项核查地图（临时索引，不替代原F1–F4关联组）
各专题可重叠，按实际学习行为而非结构、论文数量、年份划分；不是六个固定论文题目，也不是限制搜索范围。
| 专项 | 实际需要回答的问题 | 现有代表资产（包括共享） | 初步覆盖判断、核查缺口 |
|---|---|---|---|
| C1 学习任务本身与不同比较要求 | 普通实例判别之外，模型究竟学习何种节点关系、怎样评价学习效果？ | RELGCL、RGRL、C2F、SimGRL、Local-GCL、GradGCL、POT、B SGCL/NeRS/SUGRL/GALE | 有实质不同的pair/list/相对/分布/有限约束，但基础任务与损失/对比模式的统一比较、完整框架的演进未系统检查。InfoGCL、OS-GCL、UGCL(2022)、AUAR等历史入口按适配核查；不能将概率、重理论、几何或去负强制设为研究路线。 |
| C2 多任务之间的联系与协作 | 哪些任务互补、重复、干扰？怎样使原任务和辅助任务共同改善最终分类？ | MERIT、Contrast-Reg、POT、Str-GCL、FB-GCL、MUL、HAGCL、COIN、DNGCL、IDEAL、GCL-LRR；E ASP2023/2025；H/Z与W004简单辅助反例 | 多种联合学习框架已有，系统理解任务关系及有效的任务组合证据明显不足。直接GCL方法的单任务/联合/简单替代及实际更新要串联；GraphTCM、AutoSSL、PARETOGNN等重要图SSL脉络未系统纳入。邻近任务含预测/重建，不把它们当直接路线。 |
| C3 不同表示的学习职责与最终表示 | 同一表示、不同层、子空间、分支和教师如何承担任务？训练时获得的能力如何进入最终冻结表示？ | GraphECL、Sp2GCL、FB-GCL、LCN、CDLG、GTCA、ASPECT、MHGCL-HA、MUL、MERIT、SSD、SMHCL、MASS、H/Z；E ASP、Str-GCL | 相对广泛，但多种表示的组合形式与实际互补判别能力不可混同；Architecture Matters的隐式架构学习与显式任务、WGCL历史信息保留任务、FDAGCL等关键入口未系统接入。共享E已建资产，不重复精读建档；不重启几何方向。 |
| C4 个体、共同及多粒度学习 | 节点自身的区别、成员共同学习及不同尺度比较怎样相互支持？ | STAR、DCMSL、GCL-LRR、RELGCL、MASS；E gCooL/HomoGCL/CSGCL/LS-GCL/MTGCL/NCLA/TriCL/S3-CL等 | 跨F/E已有较广证据；应优先审查E实际覆盖及F所需任务协作证据，避免把群体构造重复作为F课题。不能因节点—群体方法存在就宣称共同/个体语义已经充分理解，需区分群体关系与学习目标、冻结读出；UGCL(2022)等直接尺度研究仍待核。 |
| C5 不同节点承担的任务与参与组织 | 是否所有节点都需要执行同样的任务？任务选择、节点权重、代表性参与、不同任务职责怎样区分？ | CurGL（聚类目标切换）、E²GCL（代表覆盖）、ASPECT（融合门控非任务切换）、POT（自然行差异）、B E2Neg/ImGCL/PHASES/AdNGCL、WCL（跨域） | 较薄弱；已有研究主要是采样、权重或聚类切换，并非多项真实GCL任务的逐节点组合。FDAGCL强弱节点行机制、CGDS等历史入口需按实际用途补核；WAS、AGSSL为微调邻近，不能算无标签预训练直接先例。GraphSculptor明确是多图样本预训练子集，不计单图节点任务覆盖。 |
| C6 学习过程与任务动态组织 | 怎样安排任务先后、交替、同期、时间份额及真实反馈？不同学习阶段的作用是否变化？ | CaliGCL、CurGL、COIN、MERIT、SSD、ControlG；E gCooL/FOSSIL；B NegAmplify/AdNGCL/PHASES；TS/WCL历史跨域与DoCL/DIHCL | 有实例但链条较散，任务级真实调度证据以ControlG邻近为主，须区分采样/温度日程、任务权重、模型交替及不同任务执行。AutoSSL、PARETOGNN、ControlG相关工作、ConCur/CGDS等依证据补核。不能因已存在课程或梯度调节就否定方向，也不恢复已暂停的历史梯度路线。 |

证据标记沿资产规范：直接任务完整核心已核、直接/相关部分已核、邻近/跨域、题录线索；单列真实节点负/标签和类数/冻结线性/验证测试边界。判断覆盖是否足以发展须同时考察主要学习方式、研究发展脉络、代表工作和比较证据，而非一篇代表就完成、也非全部论文都深读。

## 3. 本次外部复核发现的实际遗漏及边界
- **[GraphTCM，Exploring Correlations of Self-Supervised Tasks for Graphs，ICML2024](https://proceedings.mlr.press/v235/fang24b.html)**：作者正式摘要明确研究用一个自监督任务得到的表示完成其他任务的能力，以此分析任务间关系并组织训练。与F的核心学习任务协作高度相关；在本次检查的F/B/E方法目录及历史C1索引未见系统条目。非纯传统节点级GCL已证方法；任务池、机制、监督、评价和实际代码待全文核查。不能把摘要推断成已验证的同配GCL互补关系。
- [AutoSSL，ICLR2022](https://arxiv.org/abs/2106.05470) 与 [PARETOGNN，ICLR2023](https://arxiv.org/abs/2210.02016)：前者学习组合图自监督任务、以同配原则指导；后者协调多种预训练任务的联合更新。正式作者机构摘要 https://research.snap.com/publications/automated-self-supervised-learning-for-graphs.html 与 https://research.snap.com/publications/multi-task-self-supervised-graph-neural-networks-enable-stronger-task-generalization.html 。本次未见系统F资产；和ControlG的任务时间调度构成可比较发展脉络。都是图SSL邻近方法，不能默认真实负和无重构/预测核心满足项目。
- [WAS，Decoupling Weighing and Selecting for Integrating Multiple Graph Pre-training Tasks，ICLR2024](https://proceedings.iclr.cc/paper_files/paper/2024/file/5c54e016197805946481d786d80a662e-Abstract-Conference.html)：任务选择与重要性加权不同，逐实例组织。核正式PDF第2页截图/Table1确认WAS、AGSSL、AUX-TS是在fine-tuning阶段协调任务；AutoSSL/ParetoGNN是pre-training阶段。本次只核这一边界和摘要，不能声称WAS为无标签节点预训练直接先例。其相关工作作为后续引用入口，不强行把MGSSL匿名稿与正式WAS视为同一论文或独立正式工作。
- **直接GCL的历史遗漏/未充分纳入**：[Architecture Matters，NeurIPS2023](https://arxiv.org/abs/2311.02687)（C1-111历史原文/代码已核，F-R14仅线索，需纳入架构隐式学习与显式任务分工）；[InfoGCL，NeurIPS2021](https://proceedings.neurips.cc/paper/2021/hash/ff1e68e74c6b16a1a7b5d958b95e120c-Abstract.html)（C1-092未读状态）；[Unifying Graph Contrastive Learning with Flexible Contextual Scopes，ICDM2022](https://doi.org/10.1109/ICDM54844.2022.00090)（C1-087，作者代码 https://github.com/zyzisastudyreallyhardguy/UGCL，**与B的IJCAI2025 Uncertainty-guided UGCL不是同一论文**）；[AUAR，WSDM2024](https://doi.org/10.1145/3616855.3635789)（C1-068历史核心原文，跨通道全节点候选、作者称无需负采样，实际候选/类数需按旧记录补核）；[OS-GCL，IJCAI2025](https://ijcai.org/proceedings/2025/330)（C1-057题录/摘要，概率表示的实例区别学习，非默认重概率路线）；[WGCL，Information Sciences2024](https://doi.org/10.1016/j.ins.2023.119952)（C1-148历史原文、真实负与输入—表示辅助目标；只纳入任务协作证据，不重启几何正则）。
- **共享基准证据未充分利用**：[An Empirical Study of Graph Contrastive Learning，NeurIPS D&B2021](https://arxiv.org/abs/2109.01116)统一比较对比模式、目标和负采样，B已有[负学习基准主文档](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/PyGCL_Negative_Benchmark.md)。F应按其目标/对比粒度的实验另补研究，复用B负章节而不重复建档。E的ASP2023/ASP-adaptive已形成主文档，后续复用前后版本任务组织的变化。
- 其他已确认线索：CGDS/C1-110 [正式题录](https://doi.org/10.1016/j.knosys.2024.112163)为课程样本划分，非必然多任务调度，先复用B资产；[GraphSculptor，IJCAI2026](https://www.ijcai.org/proceedings/2026/316)正式摘要明确选择整个图实例，纠正R14未核粒度的入口，属于多图预训练数据选择邻近。FDAGCL/C1-125复用历史逐节点行重要性原文核查，不解释为每节点逐维权。原文/代码/任务协议尚未核实的具体项继续保留。无新增完整单篇主文档、不调整原33篇计数。

## 4. 接续安排与验收
当前仍是A部分分方向成熟方法研究。将泛化“继续开放拓展”调整为**开放式专项覆盖复核与补强**：每轮明确核查主题、恢复已有证据、找关键遗漏、沿原文引用/后续引用/实验比较对象补足，建立或复用主文档和关联报告，并更新此地图证据状态。允许专题并行理解及交叉、依据实际证据调整地图，不强制固定论文数量、专题顺序或机械穷尽。优先直接无监督节点级GCL与冻结分类证据。先启动C1/C2关联的**对比任务本身及任务协作核心覆盖补强**：先利用已有RELGCL/C2F/SimGRL、MERIT/Contrast-Reg/POT、B/E共享原文和历史实验；定向补核统一基准的对比模式/学习目标、Architecture Matters及历史核心遗漏；并追踪GraphTCM、AutoSSL、PARETOGNN等任务关系与组合的实际证据，邻近文献按与真实GCL的相关价值分轮，不默认把多任务调度或重构作为主线。C3–C6保留，C5/C6确有较薄弱证据应有独立复核，C4复用E。下一轮按核心缺口选择实际可读代表，不要求一轮全部读完。
完成条件是主要方式及重要先例/发展联系清楚、直接作者证据与邻近边界可追溯、仍未覆盖内容和重要补核记录清楚；不是穷尽全球论文、数量达标、强行把所有论文判合规。此后由用户判断继续拓展或转入整体综合。仅F分支更新；不修改main、B/E、总协调或Suitable，不新增研究轮次、实验、选题。

## 5. R15专项进展（2026-11-28）
[第十五轮关联报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/4b4c5f7b075a563789a8a96360b7db19b6ea45e6/research/W005_F_R15_C1_C2_TASK_COVERAGE_2026-11-28.md)。本次实际原文与作者实现补核，不是重复覆盖审查。
| 专项 | 补充证据 | 覆盖状态 |
|---|---|---|
| C1 | 共享PyGCL Table4a/Fig5及补充材料；Architecture Matters正式原文/GRACE核心实现及配置；UGCL ICDM2022作者稿及训练读出代码 | 基础任务比较和范围/架构功能覆盖明显增加，仍非充分；InfoGCL、AUAR、OS-GCL及Architecture Matters关键引用尚待核 |
| C2 | GraphTCM任务之间定向可迁移性与固定表示融合、单任务/多loss/拼接/AutoSSL/ParetoGNN作者对照，联系已有直接GCL任务组合 | 任务关系测量有重要先例，实际联合GCL协作与任务组合研究脉络仍不足；AutoSSL/ParetoGNN原文和直接GCL匹配对照是下一组重点 |
| C3 | 架构隐式作用、UGCL主辅训练及最终主读出关联 | 仅增量关联，保留专项复核 |
| C4/C5/C6 | 保留原图谱及E/B新共享入口 | 本轮未全面复核；C5/C6仍须独立研究 |
PyGCL不重复建文档。Architecture Matters与UGCL2022为历史入口，GraphTCM为R14登记入口，新增3份主文档（共36篇图相关含邻近、3篇跨域、H/Z），不称三篇首次发现。实现及评价静态缺口见各主文档，未运行。GraphTCM属邻近图SSL；不能用其替代直接节点真实负GCL任务协作证据。R16完成C2第二组，R17完成C2直接GCL多粒度任务第三组；下一轮转向R18局部/全局/多尺度任务的引用脉络与完整负池补强，保留C1回查及其余专项；顺序可根据证据修订，未穷尽前向引用/全部相关论文，未进入整体综合、选题或构思。

## 6. R16专项进展（2026-11-28）
[第十六轮关联报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/2376290723f63bf6ccceadfc0b0d77c68f001fcb/research/W005_F_R16_C2_TASK_COLLABORATION_2026-11-28.md)。补深AutoSSL（ICLR2022正式全文+固定a136cfdd代码）与PARETOGNN（ICLR2023正式全文+固定e6092b0a代码），均为历史入口的邻近图SSL主文档，不计首次发现。
| 专项 | 补充证据 | 当前判断 |
|---|---|---|
| C1 | 本轮无直接新增 | InfoGCL、AUAR、OS-GCL等待核 |
| C2 | AutoSSL全局伪同配代理任务权重搜索；PARETOGNN每step共享encoder梯度MGDA；复用GraphTCM跨任务探头与后融合、ControlG分时、CurGL逐节点切换、MERIT/Contrast-Reg/POT等直接GCL | 任务协作控制层级已显著拓宽，但AutoSSL/PARETOGNN为一般图SSL；直接GCL中EA-MGCL/C-AFGCL等重要入口仍缺完整负池/代码/任务协议证据，不能宣布充分 |
| C3–C6 | 任务共享表示、逐节点分配、时间调度的关联更明确 | 本轮未全面复核；保留独立专项 |
AutoSSL只有DGI是MI对比且为corrupted-feature负；PARETOGNN五任务仅MI-NSG保留传统真实节点负，其他包括重建/预测。C2后续应回到直接节点GCL，核实多任务协作在本项目约束下的真实证据。共38份图学习/图对比相关文档（含邻近）、3份跨域、1项H/Z，不代表38个合规基线。


## 7. R17专项进展（2026-11-28）
[第十七轮关联报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/ab4fe16b813e2ca3ae621e711c6c2a59b2d0aecb/research/W005_F_R17_C2_DIRECT_GCL_TASK_COLLABORATION_2026-11-28.md)；[C-AFGCL@34f119cc](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/34f119cc6054aef442a7a03f0904bddf60f6bf82/research/w005_methods/C_AFGCL.md)、[MS-CIA@a7ffcbcd](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/a7ffcbcd9714c5a128bb06561b79e31d5c7d6b91/research/w005_methods/MS_CIA.md)。新增两份部分证据方法主文档，补充EA-MGCL出版页面可读的正式摘要/引言/框架信息（复用E旧审查，不建重复文档）。
| 专项 | 补充证据 | 当前判断 |
|---|---|---|
| C1 | 本轮无直接新增 | InfoGCL、AUAR、OS-GCL等仍待核 |
| C2 | C-AFGCL三分支：邻居正/真实节点负、全局传播补全、属性重建；MS-CIA子图/图/节点三粒度目标；EA-MGCL node/node-community/community三任务的出版页增量；复用MUSE、ASP、AMPGCL、MERIT、Str-GCL、Contrast-Reg、POT、CurGL、MHGCL-HA | 任务组织方式已更清晰，但三篇多粒度方法的正负池/共享梯度/类数/冻结读出均有缺口。C-AFGCL保留真实负但正关系不是同ID；MS-CIA三粒度仅摘要已核；EA-MGCL仍无完整公式/源码。C2不充分，不能宣布方向无空间或宣称已适配 |
| C3 | 多表示与任务对象区别得到补充 | 本轮只复用既有资产，不视为完成C3 |
| C4–C6 | 未全面复核 | 保持独立开放 |
C-AFGCL与MS-CIA的单篇文档均显式标记部分证据，不计完整合规基线。当前40篇图相关主文档（含邻近/部分核查）、3篇跨域及H/Z，不按数量判断覆盖充分。下一项R18追局部/全局/多尺度任务引用链与完整负池，不重复访问已确认受限入口。无训练、选题、构思或整体综合。


---

## R18 补充：局部/全局/多尺度任务对象与负池核查（2026-11-28）

### 新增直接证据

- **HyperGCL**：三种超图视图对应属性—局部、全局—局部、属性—全局三项跨视图节点级对比损失；三项共享 NetCL 的多正样本/真实节点负样本规则，并直接相加。但完整训练目标含真实标签交叉熵，属于监督节点分类，不能计作严格无监督合规方法。
- **MDGCL（Multiple Graph Diffusion Methods）**：PPR/Markov 扩散把全局结构写入两个视图，任务仍为同一节点跨视图正样本、其他真实节点负样本的 local-local InfoNCE；无独立 global loss。论文使用冻结表示后的 L2 Logistic Regression。注意与 B 分支的 MDGCL（Model Discrepancy）缩写冲突。
- **MHVGCL**：多跳视图、同一节点跨视图正向对应、不同节点负向比较已由摘要和后续论文引用支持；完整分母、标签使用和冻结读出仍待原文/代码。
- **拓扑保持图/超图 GCL（UniGCL）**：可见附录 A 显示单一节点级跨视图对比目标，其他真实节点进入负样本项，另有结构敏感梯度修正；不能把图/超图结构来源直接计为多个独立任务。
- **SMHCL**：其方法总目标含真实标签交叉熵，与实验节“无监督表示后接 LR”的文字存在内部矛盾，当前按标签监督/协议歧义处理。

### C2 覆盖图更新

| 任务组织类型 | 已有直接/邻近证据 | 当前判断 |
|---|---|---|
| 同身份节点跨视图/跨 hop 的单一对比任务 | MDGCL、MHVGCL、MHGCL-HA、UniGCL | 视图来源可以多样，但不自动构成多任务；MHVGCL 精确负分母仍待核 |
| 多个跨视图节点级对比任务 | HyperGCL、SLGGCL（部分） | HyperGCL 的三项任务明确，但有监督标签项；SLGGCL 的实际对象与负池未完整核实 |
| 不同粒度对象的独立任务 | MS-CIA、EA-MGCL、M3SGCL、MTGCL、MUSE、ASP/AMPGCL 等 | 覆盖面较广，但各论文中 node/subgraph/community/graph 是否真有独立损失、是否保留真实节点负样本仍需逐篇核对 |
| 主对比 + 辅助目标 | C-AFGCL、SMHCL 等 | 必须分别确认辅助项是否使用标签、重建或预测目标；不能只看任务数量 |
| 多层级但不保留传统负样本 | HAUL 等负样本自由方法 | 作为邻近研究，不纳入合规方法覆盖 |

### 当前缺口

1. SLGGCL：需要确认 local-local 与 local-global 两项 MI 的具体 anchor、positive、negative 对象，是否为节点级真实负样本。
2. M3SGCL：需要确认高阶/全局子图的实际对比对象、在线/目标编码器的正负配对，以及是否保留传统节点级负样本。
3. MS-CIA：需要确认 subgraph/graph/node 三个目标各自的真实对象、负池和梯度共享方式。
4. EA-MGCL：社区数量、node-community/community-level 正负池、标签/类别数使用、三个任务如何联合优化仍未核实；官方仓库仅公开 ZIP，当前未检查到内部源码。
5. SDCL、GLFormer、G2CL 等新线索目前只作为待核查入口，不根据标题推断其任务组织或约束适配。

**结论边界：** C2 的研究对象已覆盖到多视图、跨视图多任务、节点/社区/子图/图级辅助任务和训练交互等不同形式，但不能据此宣布文献覆盖完整。当前主要问题是部分多粒度论文的完整原文/代码和负池证据不足，而不是缺少带 local/global/multi-scale 名称的论文。继续按 R19 逐篇补证，不进入整体综合。


---

## R19 补充：多粒度任务对象与真实负池证据（2026-11-28）

### 新增可确认内容

- **SLGGCL（E分支主文档复用）**：出版社页面明确 local views 由 edge perturbation/attribute masking 生成，global views 由 graph diffusion 生成；作者明确最大化 local-local 与 local-global 两种 MI。具体 anchor/positive/negative、MI estimator、是否保留逐节点真实负样本及冻结线性读出未核实。
- **M3SGCL（E分支主文档复用）**：出版社页面确认 multiple structure views、sampled subgraph sets、high-order/global augmented views、online/target encoder、multiple contrastive paths 和 subgraph-level multi-scale loss。作者同时称降低对 negative pairs 的依赖并构造 positive/negative pairs，故不能称为 negative-free；具体负池、EMA/stop-gradient、路径损失和最终读出仍未知。作者强调非同质数据上的效果，不能直接外推到本项目同配图。
- **MS-CIA（F主文档补充）**：官方摘要确认 subgraph-level、graph-level、node-level 三种训练粒度；二级survey文献表同时将其列为 node instance discrimination (InfoNCE) 与 node-graph discrimination (JS)。这提示混合判别目标的可能性，但不是原文公式或代码，不能把两种估计器映射到具体三个目标。
- **EA-MGCL（E旧审查复用）**：出版社框架片段确认 community center matrix、density-based community contrastive tasks 和 pooling community contrastive tasks；社区数、算法、每个任务的精确正负对象、传统节点负池和联合梯度仍未知。ZIP内部源码仍未能解包。
- **SDCL**：补充 IJCNN 2025 正式题录和 DOI；全文、作者实现和训练机制仍未取得，不从题名推断。

### C2 当前判断

R19 进一步增加了局部/全局、子图/图/节点、节点—社区—社区任务的作者设计证据，但没有解决最关键的任务适配问题：真实节点负样本是否保留、各任务对象和分母如何定义、不同任务怎样共同更新节点表示，以及最终冻结线性读出是什么。R19部分完成，C2仍不能判充分，也不能因这些论文已有先例而关闭整个任务组织方向。后续继续开放扩展可完整核实的节点—图/子图判别方法，避免仅按 local/global/multi-scale 关键词堆积文献。


---

## R20 补充：节点—全局、节点—邻域与节点—子图任务覆盖（2026-11-28）

### 新增研究簇

| 方法 | 实际学习对象与目标 | 负关系实际来源 | 任务/适配边界 |
|---|---|---|---|
| DGI | 节点patch—全图summary | 单图特征行打乱后的patch | 单一node-global；无传统其他真实节点负 |
| MVGRL | 两个拓扑视图之间对称node-global MI | 单图feature corruption | 双视图、同一类任务两个方向；无node-node负 |
| DIMP | DGI式node-global MI，编码器改为互动式通道消息传递 | 打乱节点属性后的patch | 社区结构在encoder中形成，不是community-level任务 |
| DGSI | node-global、node-neighborhood、structural MI | RMI用corruption；SMI用边/非边结构目标 | 含重要edge prediction/reconstruction，无传统节点负 |
| SPAN | 谱增强双视图的对称node-global MI | 代码使用feature corruption | 主要贡献是视图增强，不是新任务类型 |
| MVMI-FT | 两项跨视图local-global MI、common local-global MI、邻接重构、disagreement | MI用corruption；重构用非边节点对 | 多任务共同训练，但结构重构是重要组成；公开代码test-selection问题 |
| GMI/GMI++ | 节点—support graph的加权局部MI；GMI++用PPMI加入全局共现 | 特征边缘分布采样；另有边重构 | 不依赖全图summary；global信息进入节点对权重，不是独立global任务 |
| SubG-Con | 中心节点—其context subgraph summary | batch内错配node-subgraph pair | margin ranking；不等于传统node-node负样本 |
| HCHSM（B资产复用） | node-graph、node-subgraph、node-node层次任务 | corrupted views | 不重复建档；层次任务与真实节点负样本仍须区分 |

### 负样本证据分类

R20进一步确认，论文中的“negative”至少有四种不同含义：
1. **corruption/product-of-marginals**：DGI、MVGRL、DIMP、DGSI、SPAN、MVMI-FT的MI项、HCHSM；负样本来自打乱属性/腐化图，不是其他真实节点干净embedding。
2. **错配node-subgraph**：SubG-Con使用其他中心节点的子图摘要与当前中心节点错配；是node-subgraph负关系，不是node-node InfoNCE。
3. **特征边缘分布样本**：GMI的局部MI估计负样本从经验特征分布抽样，不是节点embedding负池。
4. **非边节点对**：DGSI、MVMI-FT、GMI的结构重构/预测项使用非边关系；这是edge reconstruction负样本，不能冒充传统节点实例负样本。

### 当前覆盖判断

本轮补齐了node-global、node-neighborhood、node-subgraph的基础研究脉络，并明确多种方法在最终节点表示、目标任务、负样本单位和重构组成上的差异。该文献簇中没有一篇能据当前核查同时确认保留传统真实节点级负样本、无标签/未知类数预训练和严格冻结线性评价。此结论只限本轮覆盖的方法簇，不代表整个GCL文献不存在合规跨尺度方法，也不能宣布C2完成。

### 后续入口

R21继续核查G-Zoom、InfoMotif、HDMI、DCLN、HeGCL及其他节点—子图/图级方法；区分图级任务与单图节点任务，并主动寻找保留传统节点级负样本的跨尺度/局部—全局GCL。C1、C3–C6仍开放。


---

## R21 补充：节点—邻域/子图、多图 local-global 与层次任务（2026-11-28）

[R21 固定报告](W005_F_R21_NODE_SUBGRAPH_GRAPHLEVEL_TASKS_2026-11-28.md)。新增 G-Zoom、HDMI、DCLN、HeGCL、InfoGraph、SUGAR 六份单篇文档；复用 E 分支 InfoMotif，不重复建档。

### C1/C2 新增的任务对象和组织方式

| 方法 | 数据与下游单位 | 训练对象/任务 | 负样本实际来源 | 覆盖意义与边界 |
|---|---|---|---|---|
| G-Zoom | 单图节点分类 | Micro node-node；Meso node-neighborhood；Macro node-sampled-subgraph | Micro 为两视图中其他真实目标节点；Meso/Macro 为特征腐化节点 | 直接多粒度节点级GCL；三任务联合而非阶段课程；只有micro保留真实节点负 |
| DCLN | 单图节点表示/图聚类 | DGI node-global；DCCM node-level；DCCM feature-dimension | DGI为corruption；node-level为按当前表示rank采样的真实节点；feature-level为其他维度 | 直接相关；真实节点负样本课程与维度级比较并存；完整论文正文待补，代码有平方cosine及正关系未屏蔽风险 |
| HDI/HDMI | 单图 attributed / multiplex | Extrinsic node-global；Intrinsic node-feature；Joint node-summary-feature；HDMI再扩展到每层和融合表示 | 三项均由corruption构造 | 多目标职责和关系层融合的直接任务组织证据，但不保留传统真实节点负样本 |
| HeGCL | 异构图节点分类及分子图分类 | Outline-node 与 meta-path-node 跨视图匹配；多个meta-path共享BCE | 其他真实节点的meta-path表示错配 | 异构图邻近；代码显示graph-level主要是下游sum-pooling，不是独立graph-level pretext |
| InfoGraph | 多图 graph classification | 局部node/patch表示—所属图global representation | batch中其他图的global summary | 经典multi-graph graph-level local-global任务；不是同一图内真实节点负样本 |
| SUGAR | 多图监督 graph classification | 子图—图级summary MI，另有RL subgraph pooling | 跨图子图错配；代码按不同类别选负图，另有corruption变体 | MI是监督图分类的辅助项，RL reward使用分类准确率，不是无监督节点GCL |
| InfoMotif（E资产复用） | 单图监督节点分类 | motif-specific MI/DGI正则及motif成员加权 | corruption | motif任务组织邻近参考；完整训练包含监督分类，不是严格无监督 |

### 本轮特别澄清的分类边界

1. **图级下游 readout 不等于图级预训练任务。** HeGCL 的分子图实验先做节点级 outline/meta-path 匹配，再对 outline 节点表示做图级 pooling；没有据此确认独立 graph-to-graph 对比目标。
2. **global/outline view 不等于单一 graph summary。** HeGCL 的 outline view 通过非局部节点交互形成节点表示；InfoGraph 则明确把每张图的全局 readout 与其局部 patch 匹配。
3. **self-supervised MI 辅助项不等于整体无监督。** SUGAR 的图分类CE和RL accuracy reward都依赖标签；InfoMotif也包含监督节点分类。
4. **多任务数量不等于负样本机制一致。** G-Zoom 的 micro 使用真实节点负样本，meso/macro 使用corruption；DCLN的DGI和DCCM节点目标也使用不同负来源；HDMI三目标则全部使用corruption。
5. **多图与单图的负样本单位不同。** InfoGraph的负对象是其他图的summary；SUGAR的负对象是其他图的子图表示；这两类都不能计为同图节点身份负样本。

### 当前覆盖判断

R21显著补充了C1/C2中节点—邻域、节点—子图、节点—属性/联合对象、outline—meta-path、局部patch—graph summary及跨图subgraph-global等任务形式。当前有两项较直接的单图节点级真实负样本实例：G-Zoom micro、DCLN node-level DCCM；HeGCL另提供异构图中的真实节点错配负样本，但不直接适配普通同配属性图。

这仍不足以宣布C1/C2覆盖充分：G-Zoom未取得作者代码；DCLN和HeGCL完整论文正文待补；其他任务组织与训练动态仍有缺口。C3获得HDMI注意力融合、HeGCL训练参照/最终读出不对称等证据；C4–C6仍须独立拓展，不能因本轮有DCLN课程和SUGAR强化学习就宣布动态任务组织已覆盖。

### 下一项 R22

继续开放搜索2023–2026单图节点级跨尺度GCL，尤其是保留真实节点负样本的 node-neighborhood/node-subgraph/local-global 任务；同时扩展 GraphLoG 和较新的 multi-scale subgraph contrastive graph-level 工作，严格区分多图 graph-level 与单图 node-level。若可获得来源，补核DCLN、HeGCL全文和G-Zoom作者代码。继续回查C3–C6，不进入整体综合、方法构思、选题或实验。


## R22 补充：跨层节点任务、节点—子图三目标与多图层次任务（2026-11-28）

[R22固定报告](W005_F_R22_CROSS_SCALE_NODE_AND_MULTIGRAPH_TASKS_2026-11-28.md)。

### 新增/补强的直接节点级证据

| 方法 | 任务组织 | 负样本单位 | 项目边界 |
|---|---|---|---|
| LCN（2026） | 同节点浅层—深层双向身份对比；代码另有原始属性—浅层辅助项 | 两层中其他真实节点表示 | 基础版本无外部图增强，冻结Logistic Regression；论文与代码划分、辅助目标有差异 |
| LS-GCL（2024，E资产复用） | 子图节点—子图摘要、子图节点—全图节点、全图节点—子图摘要三组triplet关系 | 每组均使用其他真实节点的对应表示 | 无标签预任务，但作者下游使用少量标签微调；Eq8–10正负分数符号与优化方向需作者代码验证 |
| G-Zoom（R21资产复用） | micro节点身份、meso节点—邻域、macro节点—采样子图 | micro为真实节点；meso/macro为corruption | 冻结线性评价，只有一个任务保留传统节点负样本 |
| DCLN（R21资产复用） | DGI node-global、node-level DCCM、feature-dimension DCCM | node-level rank-selected真实节点；DGI为corruption；维度负不是节点负 | 作者摘要和代码已核，完整正文仍待补 |
| HeGCL（R21资产复用） | outline-node与meta-path-node跨视图匹配 | 其他真实节点错配表示 | 异构图邻近，完整正文仍待补 |

### 多图 graph-level 的补充证据

| 方法 | 局部/全局组织 | 负样本单位 | 不能误判为 |
|---|---|---|---|
| GraphLoG（新F主文档） | graph-instance、同图节点中心subgraph-instance、层次global prototypes；在线EM联合优化 | 其他图、同图其他中心子图、同层其他prototype | 单图节点级GCL；其图内subgraph负不是节点embedding负 |
| MSSGCL（E资产复用） | global-global、global-local InfoNCE，加local-local对抗判别；同图local views允许保持差异 | 其他图的global/local子图表示 | 节点级群体成员对比 |
| InfoGraph（R21资产复用） | 多图local patch—所属图summary | 其他图summary | 同图其他节点负样本 |
| SUGAR（R21资产复用） | graph-level subgraph-summary MI | 跨图子图错配，且标签参与负图选择 | 严格无监督节点预训练 |

### 任务覆盖的新认识与边界

1. **跨层身份对比是一个独立任务组织类型。** LCN通过同一编码器的浅层/深层构造两种节点观察，其他真实节点同时进入两层负池；它不是多个不同粒度损失。
2. **LS-GCL的三个任务共享真实节点错配机制，但对象表示不同。** 其负样本是其他节点的子图节点表示、全图节点表示或子图摘要；作者下游微调协议不符合冻结线性要求，公式方向也尚无代码验证。
3. **多尺度任务不保证负样本机制一致。** G-Zoom micro使用真实节点，meso/macro使用corruption；DCLN的DGI与DCCM节点目标也使用不同负来源。
4. **多图global不等于单图global。** GraphLoG的global-semantic是跨整个图数据集的层次原型组织；MSSGCL/InfoGraph的global是单个图的graph embedding；二者都不能自动算作单图节点—全图summary目标。
5. **多图内的中心子图负样本仍有价值，但单位不同。** GraphLoG将同图其他中心节点的L-hop子图作为负对象，是图级预训练中的subgraph-instance竞争，不是标准节点embedding实例负样本。

### 当前覆盖判断

R22增加了直接节点级证据：LCN满足无标签预训练、真实节点负样本与冻结线性评价；LS-GCL提供三组跨尺度真实节点负关系；G-Zoom提供三粒度但混合负样本来源的实例；DCLN提供动态rank节点负样本与特征维度任务。与此同时，GraphLoG/MSSGCL补足多图graph-level局部/全局任务的组织脉络。

**C1/C2仍不能判覆盖充分。** 目前还存在MS-CIA全文/代码、DCLN/HeGCL正文、G-Zoom代码、LS-GCL优化方向等证据缺口；也不能因本轮出现数个多任务方法就认为任务协同方式已经穷尽。C3–C6仍需独立扩展；R22的层次原型、跨层身份对比和local-local对抗目标只是新增证据，不等于这些专题完成。

### 下一步

R25继续寻找单图节点级跨尺度任务及其他真实节点负关系组织方式，补核AdaGCL+、MS-CIA、DCLN、HeGCL等来源；C3–C6按实际文献补充，不提前综合或选题。


---

## R23 补充：逐节点样本选择、逐节点任务分配与训练动态（2026-11-28）

[R23固定报告](W005_F_R23_NODEWISE_TASK_ROUTING_AND_TRAINING_DYNAMICS_2026-11-28.md)。

### 新增/补强证据

| 方法 | 控制层次 | 具体改变 | 负样本与项目边界 |
|---|---|---|---|
| NHGMI（新F文档） | 逐节点样本选择 | 每个节点按相似度矩阵选择top-num_pos正样本与sim<=0候选负样本；同一目标跨meta-path、聚合meta-path和schema视图对比 | 负样本是筛选后的真实节点；异构图；get_hybrid_sim缺失，真实相似度来源未完整核；代码用test指标选checkpoint |
| CurGL（F-R4复用） | 逐节点任务分配 | 按节点聚类熵把不同节点分配到身份判别或簇中心判别；聚类任务配额随训练增加 | 仅身份判别子集使用其他真实节点负样本；聚类任务使用簇中心负样本，后期真实节点负任务可能退出；k来源和代码未知 |
| DiGCL（新F文档） | epoch级课程调度 | 同一节点身份InfoNCE，按Laplacian perturbation强度逐步切换视图对 | 论文使用跨视图其他真实节点负；默认作者代码semi_loss使用同视图其他节点负，存在论文/代码差异；有向图邻近 |
| AutoSSL（F-R16复用） | 全局任务权重 | 多项自监督任务共享encoder，ES或元梯度根据伪同配性代理调整任务权重 | DGI用corruption负；PairSim/PairDis是节点对关系预测，不是传统同ID节点InfoNCE |
| GraphTCM（F-R15复用） | 任务关系/后融合 | 独立任务表示之间用相对迁移损失比建模关系，再学习表示组合 | 不是共享encoder联合训练；任务池包含重建/预测与对比任务，代码组合器存在实现不一致 |
| AdaGCL+（新F文档） | 动态增强参数 | 根据batch训练loss调整edge-drop rate | 作者代码用真实标签构造正负mask并优化分类CE；监督节点分类，不是无监督任务调度 |

### C5/C6需要明确区分的研究对象

- **样本选择**：节点执行的仍是同一类对比目标，但每个节点拥有不同的positive/negative候选集合（NHGMI）。
- **任务分配**：不同节点在同一训练阶段执行不同的目标类型（CurGL）。
- **时间课程**：同一encoder在不同训练阶段执行不同难度/视图的任务（DiGCL）。
- **任务权重**：所有节点共享同一组任务，但各任务对encoder的贡献权重变化（AutoSSL）。
- **任务相关性与后融合**：先分别获得任务表示，再估计任务之间的可迁移关系并组合（GraphTCM）。
- **增强参数动态调整**：改变视图构造，不等于改变学习任务（AdaGCL+）。

这些机制不能笼统称为动态多任务学习，也不能把每种机制都视为满足项目约束的GCL方法。

### 本轮对C3/C4的增量

- NHGMI的meta-path和schema分支共同训练，但最终只读meta-path聚合表示，体现训练参照与最终表示来源不对称。
- AutoSSL是多任务共享encoder与任务头；GraphTCM则是独立任务表示的训练后融合；DiGCL是同一encoder跨阶段复用。
- CurGL通过簇中心形成不同层次的比较对象，但不能据此认定群体成员学习已覆盖。
- C4仍需独立拓展，不把多视图/簇中心/图级原型自动等同于成员贡献或群体共同表示学习。

### 当前覆盖判断

R23使C5/C6从概念性入口推进到有明确实现的不同组织方式，尤其补充了逐节点样本选择（NHGMI）、逐节点任务分配（CurGL）和epoch级任务课程（DiGCL）。但三者的适配边界都很重要：NHGMI为异构图且负池受相似度筛选；CurGL后期可能失去传统真实节点负样本；DiGCL为有向图且论文/代码负池不一致。AutoSSL与GraphTCM是全局任务协调邻近参考；AdaGCL+是监督动态增强，不计无监督直接方法。

**C1–C6均不宣布覆盖充分。** C1/C2仍有MS-CIA、DCLN、HeGCL等原文缺口；C3/C4仍需更广泛的表示职责和群体成员学习研究；C5/C6虽已增加实质案例，但普通同配属性图上同时满足无标签、真实节点负样本和冻结线性评价的逐节点任务分配/动态任务组织方法仍不足。不能因本轮找到若干相关方法就否定整个方向，也不能把邻近方法计为合规证据。

### 下一项 R24

继续寻找普通同配属性图上的逐节点样本/任务分配与多任务动态组织；并扩展C3/C4中不同表示来源的职责、共享和最终读出关系，以及真正的群体成员贡献/共同表示任务。对MS-CIA、DCLN、HeGCL、AdaGCL+只有在获得新可读来源时再补核，不重复访问已确认不可读页面。仍不进入整体综合、方法构思、选题或实验。


---

## R24 补充：跨尺度表示职责与节点/局部/全局任务（2026-11-28）

[R24固定报告](W005_F_R24_CROSS_SCALE_REPRESENTATION_AND_MULTILEVEL_TASKS_2026-11-28.md)。

### C3：表示来源、训练职责与最终读出

- **MUX-GCL（新F文档）**：最终层表示与第0至L层表示跨视图比较；中间层作为训练参照，不进入最终readout；最终节点表示由最后一层GCN输出。PAE的拓扑patch embedding只产生负样本权重，不作为最终节点表示。
- **h-GCL（新F文档，部分证据）**：online encoder表示作为最终输出，target encoder提供训练参照；具体正负目标及读出协议待核。
- **MLGCL（E复用）**：节点级目标与图级corruption目标共同训练，最终仍读节点表示。
- **Community-CL（E复用）**：节点级与社区级目标并行，但最终目标是社区分配，且社区数使用真实类别数；不能直接作为冻结节点表示分类证据。

### C4：多层次学习对象不能混称

- MUX-GCL的“effective patch”是GNN中间层节点表示隐式代表k-hop ego-network，不是显式子图池化表示，也不是独立graph-level任务。
- h-GCL公开算法列出node/local/global positive samples，但精确对象单位、损失分母和负池未知。
- MLGCL是node-level与graph-level目标；Community-CL是node-level与community-level目标；DPCAC包含节点与聚类/群体层次的负样本组织；它们的目标对象和类数约束不同。
- DAMR（F-R13旧资产）中的global主要是全局图结构重构，local是邻居贡献互校；不能直接记作node-to-global-representation对比任务。

### C5/C6：新旧证据的分类边界

- R24没有找到新的、已完整核实的逐节点任务类型分配方法。
- B分支CGDS改变每个节点的正/负/模糊候选集合边界并采用课程扩展，属于逐节点样本参与与时间课程，不等于CurGL的逐节点任务路由。
- h-GCL的target参数更新、CGDS的样本集合课程、DAMR的图结构动态重构改变的是不同对象，不能统称为动态多任务。LCN（F-R9）也已提供浅/深层同节点比较的完整证据；MUX-GCL与其区别在于跨增强视图的最终层—多层比较及软负样本权重。
- UGT-GCL的nearest-neighbor正样本属于样本构造候选，不是逐节点任务分配。

### R24证据等级与覆盖判断

| 论文 | C3/C4/C5/C6位置 | 证据状态 |
|---|---|---|
| MUX-GCL | C3、C4 | 正式全文与作者代码静态核查；实现不可直接复现 |
| h-GCL | C3、C4、C6 | 出版社摘要/算法预览和附录正则公式；核心负池、读出和可执行代码待核 |
| UGT-GCL | C3、C5候选 | 摘要级；全文/代码/负池待核 |
| USAF-GCL | C3、C4候选 | 摘要级；pseudo-homology标签语义、负池/读出待核 |
| DAMR | C4、C6候选 | 复用R13部分证据；未新增完整方法核查 |
| CGDS | C5、C6候选 | 复用B分支主文档；不重复建档 |

C3获得实质补强，C4获得多种任务对象的进一步区分；C5/C6继续开放。**C1–C6均不宣布覆盖充分**。本轮证据不足不代表方向不存在，也不代表已找到的机制都符合项目约束。


### 下一项 R25

继续扩展C3/C4，重点核实h-GCL、Unsupervised Graph Transformer和USAF-GCL的核心损失、真实节点负样本、标签/类数使用与冻结读出；同时继续寻找节点/群体/全局表示作为不同学习对象共同优化的单图节点级GCL。C5/C6继续复用NHGMI、CurGL、DiGCL、CGDS、DAMR等既有资产，区分样本集合、任务类型、训练时间表和图结构动态。仍不进入方法构思、整体综合或实验。


---

## R25 补充：表示空间分工、群体原型任务与逐节点邻居正样本（2026-11-28）

[R25固定报告](W005_F_R25_REPRESENTATION_SPACE_SEPARATION_AND_NODEWISE_POSITIVE_SELECTION_2026-11-28.md)。

### C3：不同表示空间的学习职责

- **MLG-CPC（新F文档，IJCAI2023）**：feature-level H通过跨视图MSE与正交约束学习；prototype-level Z/M通过ProDisc对齐同一cluster prototype并排斥其他prototype；cluster-level P/Q通过assignment和cluster-statistics consistency学习。三项分别作用于不同表示空间，但共享编码器/投影头联合优化。
- MLG-CPC作者声称分空间目标可缓解多粒度目标冲突；独立分析指出，共享encoder仍接收所有损失梯度，分空间本身不证明梯度冲突已消失。
- MLG-CPC使用真实类别数K作为cluster predictor输出维度，最终返回cluster assignments，不能作为项目合规节点表示方法。
- **MCGRL（E分支复用）**：global/local节点表示与cluster-level SIoU群体匹配共同训练；MP1/MP2保留真实节点负样本，但K-means使用真实类别数，作者下游采用半监督评价。

### C4：prototype、cluster与global/local node不能混称

- MLG-CPC的prototype是软cluster assignment加权形成的群体向量；cluster assignment P是每个节点的K维分配；cluster statistics Q是P的列统计。三者不是同一种“群体表示”。
- MCGRL的global/local是每个节点的两种粒度表示，cluster是多个节点的群体关系；这与MLG-CPC在三个latent spaces分别优化的结构不同。
- MUX-GCL的effective patch是中间层节点表示隐式代表k-hop ego-network；LCN是浅/深层同节点身份比较。它们都不是prototype-level cluster task。

### C5/C6：邻居样本选择与图增强动态

- **GCL-GATH（新F文档，部分证据）**：作者摘要称同时利用结构和属性信息从邻居中选正样本；边权参与自适应图增强。它属于邻居正样本参与和视图构造动态，不是逐节点任务类型路由或epoch级课程。
- Figure2标出element-wise view consistency、intra/inter-view positive pairs与negative pairs，但完整公式、负样本候选池和损失聚合尚未取得；不据图示推断传统真实节点负样本。
- 对照NHGMI的相似度矩阵样本集合选择、CurGL的任务类型分配、DiGCL的epoch课程、CGDS的样本边界课程，保持不同控制对象的区分。

### R25证据与项目适配边界

| 方法 | 新增/复用 | 项目适配边界 |
|---|---|---|
| MLG-CPC | 新增，完整原文 | 使用真实类别数K；聚类assignment读出；无传统节点embedding负池 |
| GCL-GATH | 新增，摘要/图示/算法预览 | 真实负池、标签/类数和冻结线性读出待核；作者ZIP未静态检查 |
| MCGRL | E分支复用 | 真实节点负样本存在，但K-means使用真实类别数且下游半监督 |
| LCN/MUX-GCL/h-GCL | F分支复用 | 保持各自原证据边界，不重复建档 |

C3/C4获得实质补充，但新增完整方法证据主要来自聚类邻近工作；普通同配属性图上保留传统真实节点负、未知类别数并冻结线性读出的多对象GCL仍需要更多直接证据。C5/C6增加一个值得后续补核的普通属性图候选，但尚未核实其负池和读出。**C1–C6均不宣布覆盖充分。**

### 下一项 R26

继续寻找普通同配属性图上保留传统真实节点embedding负样本、并让节点与局部/群体/全局表示承担不同职责的完整GCL。对GCL-GATH仅在可取得完整公式/源码时补核；对h-GCL、Unsupervised Graph Transformer、USAF-GCL寻找新可读来源。C5/C6继续区分样本选择、任务类型分配、时间课程和增强参数变化。仍不进入方法构思、整体综合或实验。


---

## R26 补充：真实节点负样本下的逐节点关系组织与阶段表示（2026-11-28）

[R26固定报告](W005_F_R26_NODEWISE_RELATION_ORGANIZATION_AND_STAGE_AWARE_LEARNING_2026-11-28.md)。

### C3：训练参照、最终读出与表示来源分工

- **SAGCL（新F文档）**：LLM/NodeMoE语义表示作为训练参照，GNN feature-propagation表示作为最终读出；NodeMoE对不同节点使用不同专家权重。它是TAG专用方法，不能当成一般属性矩阵上的直接方法。
- **M3P-GCL（新F文档）**：priority/supporting节点表示由不同视图角色产生，supporting路径额外融合priority view的global-hop传播；最终读出为两路节点表示之和。
- **GRASS（新F文档）**：节点侧表示来自图拓扑，属性侧表示来自PPMI属性共现；两种对象直接进行node-attribute self-contrast。
- **ML²-GCL（新F文档）**：单一节点表示直接承担加权节点对比，不设独立训练参照表示。

### C4：多层次对象与替代比较对象

- SAGCL的FT/FP/LLM是同一节点的不同阶段/来源表示，不是node-local-global任务。
- M3P-GCL的priority/supporting是节点级视图角色；global-hop传播是supporting节点表示的构成部分，不是独立graph-summary任务。
- GRASS把属性维度当作attribute nodes，正负对象是node-attribute包含/不包含对；其理论上的隐式node-node co-inclusion不能替代显式真实节点负样本。
- ML²-GCL的局部邻居是正样本候选集，不构造独立subgraph或group representation。

### C5：逐节点关系与表示来源组织

- **ML²-GCL**：每个anchor以k-hop邻居为正候选，通过LLE局部重构求得不同正样本权重；其他真实节点作均匀负样本。它是单一对比任务中的逐anchor正样本组织，不是多任务。
- **UGCL IJCAI2025**：pair uncertainty共同控制增强图边保留和负样本贡献；其他真实节点在同视图/跨视图中均参与负比较。它是关系估计与训练目标的协同，不是逐节点任务类型分配。
- **SAGCL**：NodeMoE为每个节点分配不同LLM专家权重，属于逐节点表示来源路由；所有节点仍参与相同的阶段对齐任务。
- **NHGMI**（R23）仍是逐节点正负候选集合选择；CurGL才是逐节点任务类型分配。三者不可统称“node-wise task routing”。

### C6：训练动态与关系控制边界

- UGCL的pair uncertainty同时影响view construction与negative weighting，但不是epoch-level curriculum。
- SAGCL的多阶段损失共同优化，但不是训练时间轴上的任务切换。
- M3P-GCL在训练开始前依据标签同配率固定priority/supporting角色，不是无标签动态调度。
- ML²-GCL的LLE权重预先计算并在训练中固定，不是在线样本课程。

### R26项目适配边界

| 方法 | 真实节点负样本 | 标签/类数边界 | 评价/其他限制 |
|---|---|---|---|
| ML²-GCL | 是，其他真实节点 | 论文预训练不使用标签/类数 | 冻结LR；代码可能未排除anchor自负，需核原始邻接对角线 |
| UGCL IJCAI2025 | 是，所有其他节点 | 无真实标签；K-means簇数k选择未说明 | 冻结LR；U_ij公式/文字索引不一致；无代码 |
| M3P-GCL | 是，视图内/跨视图其他节点 | 用真实标签同配率选择view role，不合规 | 冻结LR；两视图/ASP机制与单一身份任务需区分 |
| SAGCL AAAI2026 | 是，随机shuffle的真实节点表示 | 预训练目标不使用标签/类数 | TAG/LLM专用；作者代码不完整且projection实现异常 |
| GRASS | 否，负对象是未包含的属性节点 | 论文目标无标签/类数 | 冻结LR；公开代码训练更新不影响最终readout |

### R26覆盖判断

- **C3/C4：** 新增训练参照、最终读出、priority/supporting和node-attribute等不同机制，但大部分不是普通属性图上完整独立的node/local/group/global多任务。
- **C5：** ML²-GCL与UGCL提供更直接的逐节点关系组织；SAGCL提供TAG中的逐节点专家来源路由。
- **C6：** UGCL提供关系估计同时控制增强和负损失的实例；仍未发现新的普通同配属性图epoch-level任务课程方法。

ML²-GCL是R26最接近项目约束的直接方法；UGCL也是直接候选，但K-means簇数选择待核。M3P-GCL因标签派生view-role不合规；SAGCL为TAG邻近参考；GRASS的比较对象不是传统节点负。**C1–C6仍不宣布覆盖充分。**

### 下一项 R27

继续寻找普通同配属性图中，节点与局部/群体/全局表示真正承担不同判别对象、同时保留传统真实节点embedding负样本的完整GCL。继续关注多任务如何共享编码器和形成最终节点表示；复用本轮ML²-GCL/UGCL及B分支SGCL、E分支NCLA，不重复建档。仅在出现新可读来源时补核h-GCL、GCL-GATH、C-AFGCL。仍不进入方法构思、整体综合或实验。


---

## R27补充：节点身份任务与群体级判别任务的共同组织（2026-11-28）

[R27固定报告](W005_F_R27_NODE_AND_COMMUNITY_TASK_ORGANIZATION_2026-11-28.md)。

### C3/C4：节点与群体对象承担的不同职责

- **gCooL（E复用）**：节点身份对比保留真实其他节点负样本，另有node-to-community目标；群体分配通过K个中心形成，原始配置的K依赖真实类别数附近的设定。
- **DPCAC（E复用）**：节点级跨视图真实节点竞争与双分区node-to-community目标共同训练；公开配置K与真实类别数一致，群体直接损失随训练进程衰减。
- **IGCL-CS（E复用，R27补代码）**：METIS分区中心作为主要对比单位，成员节点与所属群体中心形成正向关系，群体中心之间承担负向竞争和相邻群体联系；没有传统真实节点embedding负样本。群体数由partition ratio×节点数决定，不依赖真实类数。
- **SCGAT（新F部分证据）**：ICP/ICD同节点InfoNCE、ICD节点到ICP社区中心的cross-entropy及hub正则。节点和群体中心承担不同职责，但InfoNCE负池与K-means簇数均未核实，最终是community detection。
- **GraphAD-CMCL（E复用）**：node-community与node-graph双层对比，但负样本明确含synthetic anomalies，任务为异常检测。
- **CCCL（E复用）**：node-level graph view与community-level coarsened graph view跨层对比，最终社区价值回归；属于预测任务。
- **cMLPs（F-R13筛查复用）**：edge-level、feature-level、node-shuffle三类目标共享MLP，但整体含真实标签CE，shuffle还区分类内/类间；不属于无监督GCL预训练。

### C5：群体任务与节点负样本的取舍

| 方法 | 节点身份真实负 | 群体/跨层目标 | 类别数边界 | 项目判断 |
|---|---|---|---|---|
| gCooL | 保留 | node-community对比、社区形成 | 原配方K近真实类数 | 有直接任务组织价值，原配置不满足无类数 |
| DPCAC | 保留 | 双分区node-community中心目标 | 公开配置K等于真实类数 | 有直接机制价值，原配置不合规 |
| IGCL-CS | 不保留，改为群体centroid竞争 | node-community成员对齐、community-community竞争/邻接 | METIS分区比例×N | 不依赖真实类数，但替代节点负样本 |
| SCGAT | InfoNCE存在，精确负池未知 | node-community中心CE、hub正则 | K-means K未说明 | 部分证据，不能认证项目适配 |
| GraphAD-CMCL | 传统真实负池未证实 | node-community、node-graph | 社区数未核 | 异常检测邻近 |
| CCCL | 跨层负池未核 | node-graph/community-graph跨层视图 | 预定义社区 | 社区价值预测，不直接适配 |
| cMLPs | shuffle真实节点，但非标准全库InfoNCE | edge/feature/node-shuffle三粒度 | 监督类别信息参与 | 监督节点分类邻近 |

### C6：训练过程组织边界

- IGCL-CS使用固定METIS分区，不是在线群体重分配；target EMA在作者公开代码中反向更新online参数，详见E分支IGCL_CS.md。
- SCGAT每epoch重新采样ICP/ICD特征视图，是观察重采样，不是任务课程或群体重分配。
- DPCAC的群体目标权重随训练时间衰减；这是已有E资产，R27复用，不重复研究。
- cMLPs三个目标联合更新共享MLP，但没有训练时间调度。

### R27覆盖判断

本轮对C3/C4/C5取得实质增量，尤其把“节点身份+群体目标共同训练”与“以群体目标替代节点负样本”区分开。已知最直接保留真实节点负样本的群体任务实例仍是gCooL/DPCAC，但原始K设置依赖真实类别数；IGCL-CS避免真实K却放弃传统节点负；SCGAT可能同时具有node InfoNCE与node-community CE，但其负池/K/冻结读出尚不清楚。

**目前没有新增已确认满足全部项目硬约束的完整方法。** 这不是方向终止结论，仍需继续搜索是否存在无标签确定群体粒度且保留节点实例负样本的完整GCL。

### 下一项R28

继续寻找普通同配属性图中，群体数量不依赖真实类别数、同时保留传统节点级负样本并有独立node-community/community-community目标的GCL。优先查找无标签分区比例、非参数原型、自组织聚类及层次群体方法；继续补核SCGAT的负池和K规则，若无新来源则保留部分证据。仍不进入方法构思、整体综合或实验。


---

## R28补充：未知K、真实节点负样本与多层次对象任务（2026-11-28）

[R28固定报告](W005_F_R28_UNKNOWN_K_AND_MULTILEVEL_NODE_CONTRAST_2026-11-28.md)。

### C3/C4/C5：本轮最重要的新增与复用认识

- **S3-CL（E分支复用）**：DPMM从节点表示推断未知原型数量；结构对比保留真实节点embedding负样本，但正式论文§4.1明确负候选仅从不同伪原型的节点中选；语义项以所属原型为正、所有原型为竞争对象，直接更新共享encoder。论文使用独立Logistic Regression进行linear evaluation。它是当前最接近R28交叉条件的论文级完整方法；但E分支已有代码审计显示公开main脚本未执行论文的完整DPMM/跨尺度结构对比路径。
- **RGC（F新增）**：RL从有界K∈[2,10]中选择群体数；节点InfoNCE的负样本是其他真实节点embedding；cluster KL更新encoder，node/cluster state与群体紧凑/分离reward训练Q网络。它不是独立node-to-prototype contrastive loss，且作者代码按NMI选择best K，只有聚类评价。
- **MHGC（F新增）**：node-node、node-subgraph、subgraph-subgraph三个不同对象层次的对比任务共享模型；BMM和伪簇关系调节pair权重。代码cluster_num直接取真实标签唯一值数量，最终聚类指标每epoch按ACC选择，不符合无真实类别数/冻结线性协议。
- **RCLG（F新增）**：节点InfoNCE保留真实节点负；cluster centers主要作为global attention的key/value上下文，而非独立原型对比目标。作者代码K直接来自真实标签类别数，且将邻接关系写成BCE邻接重建，不能作为项目合规方法。
- **MSCH/HALO/CGEN（部分线索）**：近年出现cluster-aware hard mining、graph-to-node/node-to-node、双层cluster/instance hardness等多粒度任务；完整真实节点负池、K规则和冻结读出尚未核实，不计完整直接方法。

### 关键比较

| 方法 | 未知K | 真实节点负样本 | 群体/多层次学习角色 | 项目边界 |
|---|---|---|---|---|
| S3-CL | DPMM推断 | 保留，按不同伪原型筛选 | node-to-prototype语义softmax | 论文linear evaluation；公开主代码不忠实 |
| RGC | RL在2–10范围选择 | 保留 | cluster KL + 群体状态/奖励选择K | 聚类评价；NMI选择best K |
| MHGC | 否，K取真实类别数 | 保留 | node-node/node-subgraph/subgraph-subgraph | 聚类评价、测试选择 |
| RCLG | 否，代码K取真实类别数 | 保留 | prototype attention上下文 + cluster KL | 邻接BCE、聚类评价 |
| IGCL-CS | 是，METIS比例×N | 不保留，改群体中心负 | node-community成员对齐及群体竞争 | 群体负替代节点负 |

**R27结论修正：** “未知K与真实节点负样本同时出现尚无已核方法”是由于没有调用E分支S3-CL交叉资产造成的过宽判断。S3-CL论文已经提供这一组合，并有node-to-prototype独立语义目标。R28已将其纳入F交叉地图。不能把已研究过的论文重新包装成新发现，也不能忽略它的代码/评价边界。

### 当前覆盖判断

- C3/C4进一步补充了群体原型作为对比目标（S3-CL）、群体状态与奖励（RGC）、局部子图对象任务（MHGC）、原型注意力上下文（RCLG）四种不同作用。
- C5明确了未知K与真实节点负样本可共存；真实节点负也可以由伪原型关系筛选，而非全部其他节点均匀采样。
- C6补充了RL式K选择与训练期伪原型重估，但不能将它们与epoch-level对比任务课程混同。
- 当前仍没有完成项目级实现/评价审查：S3-CL作者代码与论文不一致；RGC缺冻结线性评价且test-NMI参与K选择；其他新增方法有真类数或预测/聚类任务边界。

下一轮继续沿S3-CL、RGC、MSCH、HALO等引用链补足“不同群体关系如何改变真实节点负池、不同对象任务如何直接更新最终节点表示”的研究证据；不再把未知K+真实节点负这一宽泛组合当作研究空白。仍不进入方法构思、整体综合或实验。


---

## R29补充：pair-level群体关系、双层对比与阶段任务加入（2026-11-28）

[R29固定报告](W005_F_R29_TARGETED_COVERAGE_AND_STAGE_REASSESSMENT_2026-11-28.md)。

### C2/C3/C4/C5/C6新增证据

- **HALO（IJAR2026）**：cluster assignment向量差异与node similarity共同形成pair weight，再作用于跨视图node InfoNCE-like logits；对角同节点为正，其他真实节点仍在分母中。另有Sinkhorn swapped-assignment consistency。群体关系改变节点pair contribution，而不是mask同群负样本或替换为centroid negatives。K按数据集类别数预设，最终聚类评价。
- **CGWD（KBS2026）**：node-level same-node cross-view positives、other pseudo-cluster centroid negatives；cluster-level same-centroid cross-view positives、other centroids negatives；共享编码器联合训练。它有独立双层对比任务，但不保留传统其他真实节点embedding负。K按数据集类别数预设，最终聚类评价。公开代码高置信索引静态疑似只选择首个节点，后续多簇筛选路径可能跳过更新；未运行，且代码快照早于期刊正式发表。
- **MSCH（ASOC2026，部分证据）**：graph-to-node与node-to-node对比；高置信伪簇指导正负样本选择及难度加权；先只执行graph-to-node，后加入node-to-node与self-supervised clustering。精确anchor/positive/negative分母、K和最终读出未核。

### 重要边界

| 组织方式 | 代表 | 实际作用 |
|---|---|---|
| 群体关系改变节点pair贡献 | HALO | 真实节点负保留，assignment关系改变pair logit权重 |
| 群体中心替代节点负并形成独立群体任务 | CGWD | node/cluster双层目标，但不满足传统节点负约束 |
| 不同粒度任务按阶段加入 | MSCH | graph-to-node先行，后加入node-to-node和聚类；负池待核 |

### R29后对C1–C6覆盖的判断

| 专题 | 覆盖状态 | 是否适合进入方向内整合 |
|---|---|---|
| C1 学习任务及比较要求 | 多种节点比较目标、实例/集合/分布/相对任务已有多轮证据；仍有未核文献 | 是 |
| C2 多任务协作 | 共享encoder、独立目标、辅助任务、pair weighting、assignment consistency等多种协作已有实例；作者消融/代码证据不均衡 | 是 |
| C3 表示职责与最终读出 | 多表示空间、训练参照、原型、最终readout不对称已有广泛证据 | 是 |
| C4 多粒度对象 | node、neighbor、subgraph、community、prototype、graph-level对象有多种实例；部分只到摘要/方法预览 | 是 |
| C5 逐节点组织 | 样本集合选择、逐节点任务分配、pair-level关系调节、群体参照等已形成可区分地图；直接满足所有项目约束的实例仍少 | 是，但保留适配缺口 |
| C6 训练动态 | 任务课程、阶段加入、任务权重、关系反馈、视图参数变化已能区分；若干代码/阶段细节待核 | 是，但保留适配缺口 |

**关键区分：覆盖未充分 ≠ 不能进入整合。** F已经积累足够多实质不同的完整学习方式和重要反例，能够建立方向内部知识地图，并把未知/不完整证据明确标注。方向内整合不要求先穷尽所有论文；整合中若发现关键学习机制缺口，再做定向补核。

### 阶段重新判断

F从R14开始的C1–C6专项拓展已持续多轮。R29之后，默认研究方式应从“开放式论文拓展”切换为“F方向内部知识整合”。这仍属于W005整体路线A部分的最后环节，不是W005跨方向整合，也不是方法构思、选题或实验。

下一项建议：
1. F-S3.1：建立统一学习任务地图，按真实anchor、positive、negative、denominator、作用表示、梯度路径和最终readout组织。
2. F-S3.2：比较任务之间如何共享、互补、重复、干扰，以及群体关系如何改变节点比较。
3. F-S3.3：区分已有直接证据、邻近证据、未核线索与真实未覆盖问题，形成多个可发展的学习入口，不选唯一候选。
4. F-S3.4：判断F方向是否达到W005总协调汇合质量；若未达到，只针对整合中暴露的具体缺口补核。

这不是宣布C1–C6充分，也不是将其全部锁定；而是停止无目标的搜索，开始让已有研究积累产生结构化认识。


---

## F-S3.1 R2补充：全量资产映射与反向压力审查（2026-11-28）

[R2全量映射报告](W005_F_S3_1_R2_FULL_ASSET_MAPPING_2026-11-28.md)及[R2任务—机制矩阵](W005_F_S3_1_R2_FULL_TASK_MECHANISM_MATRIX_2026-11-28.md)已将F本地84份方法/项目资产逐项映射。这里的84份是w005_methods目录中的现有主文档，不等于历史literature题录池，也不代表84份都完整核实或符合项目约束。B/E资产通过其唯一主文档复用，不重复建档。

### R2后的C1–C6交叉定位

| 专题 | 统一地图位置 | R2判断 |
|---|---|---|
| C1 学习任务及比较要求 | 学习要求、anchor/比较对象、候选/分母、目标形式 | 已有身份、集合相对、triplet、节点—群体、节点—子图、node-global等多种目标；部分论文证据不完整 |
| C2 多任务协作 | 目标组合、共享/独立参数、梯度耦合、时间组织 | 已有联合训练、共享分母、独立目标、teacher/target、分时执行、后融合等；实际消融/代码证据不均衡 |
| C3 表示职责与最终读出 | 表示生成、目标参照、梯度路径、最终readout | 多分支/层表示、原型/群体参照、训练与readout不对称证据较广 |
| C4 个体、共同及多粒度学习 | node、neighbor、group、subgraph、global对象 | 多种对象级任务已存在；不能把多层/多视图自动当成独立粒度任务 |
| C5 逐节点组织 | anchor/key/context角色、候选集合、代表anchor、任务路由 | 已区分样本选择、负key选择、代表节点参与和任务路由；直接同时满足全部项目约束的实例仍少 |
| C6 训练动态 | 目标加入/退出、时间分配、关系反馈、权重/梯度更新 | 已有课程、交替、权重搜索、梯度协调、增强日程和关系反馈；直接合规GCL实例仍少 |

### R2反向审查对统一地图的补充

R1七环节骨架能够描述现有资产，无需另建顺序阶段；但后续矩阵必须显式记录：
1. 节点在当前任务中是anchor、positive/negative key、子图/群体上下文，还是仅经消息传播影响表示；
2. 目标来自固定图关系、online表示、EMA/teacher、伪原型、分配结果、corruption或其他任务输出，以及目标是否stop-gradient、实际梯度流向；
3. 任务间是共享分母、独立loss共同反传、共享候选但不同目标、pair权重控制、交替/分时执行，还是独立训练后融合。

以上是R2对C1–C6覆盖图的补充，不表示C1–C6已经穷尽，也不将邻近方法提升为项目直接合规证据。下一项转入F-S3.2实质比较，不再默认泛化搜索论文。
