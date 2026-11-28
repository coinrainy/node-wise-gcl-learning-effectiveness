# W005-F R13 — 开放式关联论文拓展：跨模型协作、蒸馏与关系目标

2026-11-28。按用户此前明确的论文拓展阶段继续。恢复main共同指导/RESEARCH_TOPIC/SHARED_METHOD_DEVELOPMENT、W005路线及资产规范、总协调和F STATE、B/E/F最新目录（轮前F 364170bc、B 2970cf26、E 3c1eca56 blob）。复核历史C1-151/059、方向三MERIT既有认识及F-R12 SSD入口。采用多个定向检索，补充有真实机制差异的成熟方法；不把跨模型协作设成新固定方向。未全量重读所有历史。

## 1. 新增独立方法资产
| 方法 | 研究增量 | 证据边界 |
|---|---|---|
| [MERIT](w005_methods/MERIT.md)（IJCAI2021） | [正式PDF](https://www.ijcai.org/proceedings/2021/0204.pdf) §3–4 Eq1–11、Fig1/2、Table2/3及截图2–5；作者仓库迁移至[TrustAGI-Lab/MERIT@f36e9a99](https://github.com/TrustAGI-Lab/MERIT/tree/f36e9a99915a3855cf01b9dbd52f17e3f336f8fb)，实核训练/目标/GCN/配置。跨网络真实节点竞争与在线模型自身对比共同训练，原图+扩散preprojector GCN向量相加。 | 完整核心原文与主代码已核，未运行；代码在线任务合并分母不同于Eq10两log，target BN buffer非EMA，默认2000节点连续裁剪；公开评价按test accuracy早停并取max，不能称严格独立测试或复现表格。 |
| [SSD](w005_methods/SSD.md)（TKDE2026） | [正式机构摘要](https://ink.library.smu.edu.sg/sis_research/11069/)，[公开同名仓库56e1da63](https://github.com/gaocodecell/DCGRL/tree/56e1da630c9e0c81352da3e5db614f2da39e24d1) examples/main.py/models.py；共享在线GCN/EMA目标分别在原图/仅自环图学习，真实节点负竞争与跨观察MSE，共享模型训练。 | 部分已核；正式全文和消融未得；摘要两蒸馏块不能直接等同所核共享路径。实际正分数与负汇总空间/归一化不同，包含自身邻居，teacher MSE无参数梯度；一般图原图读出，三小异配图仅自环读出。未核其他hetemain/DualModel/蒸馏到MLP入口。 |
| [IDEAL](w005_methods/IDEAL.md)（TKDE2024，C1-151） | [DOI](https://doi.org/10.1109/TKDE.2024.3423409)，[作者代码99c4b284](https://github.com/sunisfighting/IDEAL/tree/99c4b2843cbe8a840eaa45223f7bed9fe2c2f8d0) main/model/utils/eval/parser。两视图共同保留边加自环为正，其余真实节点为负，分正负计数归一BCE作用于共享GCN输出，最终原图冻结线性。 | 部分已核；正式全文及作者数值/消融未得，OpenReview及DOI直开受限；主目标本质跨视图边关系重构，非普通InfoNCE附加独立损失；仅邻近参考，不重启重构/预测方向，PPI路径未核。 |

固定文档提交：[MERIT@696ec827](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/696ec82779e3f449533fd14c8ad253ba81435cc8/research/w005_methods/MERIT.md)、[SSD@b04c58cd](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/b04c58cdfd06efbe7c5211d764831514eb2155a4/research/w005_methods/SSD.md)、[IDEAL@21027da8](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/21027da8e114988152d92f8e436521cf878cc88c/research/w005_methods/IDEAL.md)。三篇不是全部新发现：MERIT旧认识、IDEAL历史题录补深，SSD前轮线索补深。

## 2. 关联认识（不是新候选）
- MERIT与RGRL、GraphECL、GTCA的区别：实际在线模型与目标模型均提供真实候选，但只在线参数接受梯度，另有在线模型内的完整真实节点竞争。教师机制并不必须去掉传统负样本。论文CV对同/跨侧负总量a,b（用正质量归一）分别计算log(1+a)+log(1+b)，代码合并为log(1+a+b)；不同的任务划分本身会改变真实梯度，不能用同负池即同目标来解释。作者Table3 CiteSeer/Photo完整74.0/87.4、无跨网络73.8/87.0、无跨视图73.6/87.1；收益相对有限。Fig3 m=0也可表现良好，历史信息本身不是已证原因。与F-R2 RGRL clean teacher历史反例联系：稳定目标及低关系差异不保证分类提高。不要由本篇重启历史梯度或EMA路线。
- SSD公开主路径在同一参数链中改变图关系（有邻域与仅自身），共享teacher/student，正关系分别是邻居+自己与自己；负汇总包含两类实际表示的真实节点，也含正对象。不同于两个独立编码器和分离的正负池。在线MSE实际回传，两teacher目标MSE在冻结路径中只增loss数值而无参数梯度；EMA仍更新target。只解释公开主路径的真实协作，不从摘要补写作者TIB/FIB完整公式，不将异配动机直接外推同配分类。
- IDEAL使用固定于本轮共同观察关系的二元目标，不是普通非负负权：正/负分别归一化、真实异节点可承担关系判别。与F-R8 C2F的联合关系分布、B SGCL/NeRS的软/带符号关系目标、FB-GCL的结构任务及历史D&C（[正式题录](https://doi.org/10.1109/TKDE.2025.3554524)，旧C1-059及[历史机制记录](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/PHASE2_ADDITIONAL_LEARNING_PATHS_2026-11-25.md)）的连续相似关系MSE相联系。D&C既有原文/代码记录已描述两个MSE目标且无普通真实负机制，本轮不重复建档，不声称新核查全文。IDEAL本身为结构重构型目标，不作为直接项目核心。
- 所有作者数据均保留版本与协议，不跨论文排名。本轮无Suitable训练或新证据；main历史共同实验、H/Z、W004反例只作为学习职责/读出的认识依据。

## 3. 本轮额外相关入口（按证据和任务区分）
| 文献 | 实际核查及边界 |
|---|---|
| [DAMR, KBS2025](https://doi.org/10.1016/j.knosys.2025.114482) | 旧C1-053，出版社摘要/引言复核：自编码器动态调整全局结构，局部邻居贡献互相校正；重构及关系任务，全文/精确目标/真实负/读出待核，不默认增强重构方向。 |
| [TAG2M, KDD2025](https://doi.org/10.1145/3711896.3737145) | 正式题录/摘要：任务无关GNN→MLP蒸馏，拓扑自监督及下游prompt，少样本推理任务；完整目标、标签、真实负、冻结线性协议待核。 |
| [cMLPs, Scientific Reports2025](https://doi.org/10.1038/s41598-025-19189-y) | 开放正文Eq12–20：MLP同时用边、属性dropout及节点置换约束，联合真实标签CE。半监督邻近，非合规无监督；不计完整深读新方法资产。 |
| [GCFormer, NeurIPS2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/9be39b35906526b8d240056daac72c6f-Abstract-Conference.html) | 正负节点token序列参与图Transformer表示学习，题录/摘要，实际预训练监督及冻结读出待核。非默认架构方向。 |
保留R9–R12未完成入口及各研究组近邻。B/E目录新增共享方法，E已有CDLG（F-R12建档）与LCN/Str-GCL/DCMSL同列并行重复待总协调归并；不并发改其他分支、不另建重复主文档。

## 4. 轻量覆盖与质量检查（不做总体综合）
R9–R13开放拓展五轮，新增16份图相关主文档（3+3+4+3+3），其中多项为历史补核、邻近任务及部分证据；计数不代表新增16篇论文或16个合规底座。覆盖扩展到层间、训练期辅助、多模块职责、代表性训练覆盖、实例/原型/整体目标、梯度/观察差异、通道与身份任务、协作构造关系、全局竞争计算组织及teacher/student任务。实际质量不均：本轮MERIT正式全文+主代码较完整，SSD/IDEAL正式全文与作者消融缺失；近期多项邻近方法含监督/类数/重构/非线性评价或非传统负，不能仅靠扩大资产数量替代直接完整方法研究。与B/E最新资产的重叠增多，应先复用其已核认识、再补缺；不要把代码静态疑点或过度严格的合规筛查当成宽泛方向否定依据，也不要以修代码作为研究贡献。
下一轮仍为**F方向开放式关联论文拓展**。适当提高直接节点级GCL完整框架与作者实证的研究比重，优先从完整原文/必要实现可取得且有真实学习职责差异的工作继续，兼顾近年及重要前序。可从既有组遗漏和相关论文引用/发展脉络切入，允许进一步拓展尚未充分覆盖的独立学习组织；不是固定教师、蒸馏、重构、关系或多头专题，外围只在实质关联时补深。保持原文、实际实现、作者实验、项目实验与待验证推断分开，继续维护单篇资产/关联报告/STATE/LOG。未开展训练、具体构思、选题或方向内整体综合；阶段转换仍由用户决定。


## R27补充核查：cMLPs三种粒度目标的真实任务语义（2026-11-28）

复用本报告§3已筛查的cMLPs，不新建单篇主文档。本轮重新读取Scientific Reports 2025正式PDF Eq.14–20，补充如下：
- edge-level Eq.14：r-hop邻居关系作为正向权重，分母在batch候选节点上计算；这是局部结构关系约束，不是一个独立的社区/全图表示任务。
- feature-level Eq.16：同一MLP隐藏表示在两次dropout下形成两种表示，以Frobenius距离保持一致；没有独立负样本池。
- node-level Eq.18：对节点顺序shuffle生成负配对，最小化原始与shuffle表示相似度；作者明确区分inter-class和intra-class shuffle，需使用真实类别信息。该目标不是标准全库node-node InfoNCE，也不是node-global summary对比。
- 总目标Eq.20包含真实标签交叉熵CE，三个contrastive项与监督分类共享同一MLP。

因此cMLPs是监督节点分类中的多粒度正则化方法，不是本项目无监督预训练方法。它的“node-level”应理解为节点shuffle差异约束，不能直接解释成全局层次对比。完整比较已纳入F-R27报告。
