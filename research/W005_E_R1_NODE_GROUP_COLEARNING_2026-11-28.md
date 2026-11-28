# W005-E R1：节点与群体学习协同的第一组关联研究
2026-11-28。W005 整体路线 A 部分，E 子工作首轮。继承 W005 R1–R4，不计为本分支轮次；未获新训练/正式选题授权。

> **当前GCL术语说明（2026-11-29）：** 本报告保留当轮研究记录。涉及节点级跨视图同一实例匹配时，当前统一称“节点实例对比”；“其他真实节点负样本”不表示已知语义异类。多视图、多尺度、多粒度和层次化按具体对象与结构分别理解，统一规则见[GCL术语与研究内容全面复审](W005_E_GCL_TERMINOLOGY_AND_CONTENT_AUDIT_2026-11-29.md)。

## 1. 本轮范围与轻量研究地图
恢复 main [AGENTS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/AGENTS.md)、[RESEARCH_TOPIC](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/RESEARCH_TOPIC.md)、[SHARED_METHOD_DEVELOPMENT](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/SHARED_METHOD_DEVELOPMENT.md)、W005 [整体路线](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/W005_RESEARCH_ROADMAP.md) 及总协调 STATE、本分支 STATE；利用 [R4](W005_R4_MATURE_FRAMEWORK_DEVELOPMENT_2026-11-28.md)、W001 [第一阶段综合](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/PHASE1_SYNTHESIS.md)、[成熟方法资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/W001_METHOD_DEVELOPMENT_RESET_2026-11-28.md)。未重复读全库或全历史。
以下按实际学习目的暂分组，允许重叠、增补与调整；不是固定论文题目/阶段顺序。
| 入口 | 具体问题 | 可调用线索与边界 | 进度 |
|---|---|---|---|
| E1 节点和群体学习协同 | 实例区别与群体关系/共同语义如何共同作用于节点表示？群体是学习对象、关系生成器还是竞争条件？ | gCooL、HomoGCL、CSGCL；DCMSL、S3-CL等可作交叉 | 首组已取得实质进展，本轮主要三种组织；未覆盖全部联合任务 |
| E2 成员之间共同学习 | 多个成员能否共同形成比较单位、学习结构模式或共享判别依据，而非仅互作正样本？ | FOSSIL、STAR、N2N及历史support/query、共同竞争；GroupCL/GroupIG TPAMI2023是图级多子空间学习的邻近思想，需辨别任务层级，不能当直接节点级先例 | 待研究；下一轮优先FOSSIL及实际节点/子图关系近邻 |
| E3 群体形成、更新与利用 | 结构分区、在线聚类、软重叠、局部群体及不同群体之间的关系如何服务不同学习行为？ | gCooL/HomoGCL/CSGCL已提供对照；DCMSL、IGCL-CS UAI2025（社区作为传播/比较压缩单位，先核真实负及D001边界）；其他方法待定向核 | 已有初步对照，尚未开展独立组研究；FOSSIL亦与此交叉 |
| E4 多层次表示形成与读出 | 节点自身、群体、局部子图、多个表示空间的学习任务及最终节点读出如何配合？ | S3-CL、EA-MGCL、FB-GCL、STAR等，核论文/实现差异、类别数、真实节点负、最终读出；与F自然交叉 | 未开展独立组研究 |
保留其他有真实研究价值的组织，避免把E缩成社区对比或负样本分组。GroupCL可核题录 [DOI](https://doi.org/10.1109/TPAMI.2022.3177295)；GPCL（Graph prototypical contrastive learning [DOI](https://doi.org/10.1016/j.ins.2022.09.013)）主要涉及图实例预训练/微调，不作本任务完整节点级实证；[Community-CL](https://pmc.ncbi.nlm.nih.gov/articles/PMC10296852/)重点为社区检测及GAE生成视图，不直接以冻结节点分类结果支持本项目。这三者仅边界定向查阅，非完整新精读。FOSSIL、IGCL-CS本轮仅核公开题录/摘要，不据摘要补全机制。

## 2. E1 三种相关成熟学习方式
### 2.1 gCooL：独立群体学习目标（复用R4完整证据）
[WWW2022 作者论文](https://arxiv.org/pdf/2110.14863) §3.1–3.3 Eq6–17及Appendix B；[固定作者代码@85c2151d](https://github.com/lblaoke/gCooL/tree/85c2151d2130413cb8a5154c241d56f476fae12e)。双增强共享GCN，投影表示执行真实节点实例对比（原方法不把同组其他真实节点自动移出负池）；DeCA由图的组内/组间边密度学习社区分配；节点-社区对比促使成员与同组中心相近、与其他社区区别。原文L_node+alpha L_DeCA+(1-alpha)L_com，逐步转换群体形成与群体利用的权重，最终读投影前原图GCN。
实际代码与论文区别见R4：分配输入h.detach，DeCA仅通过中心更新，argmax硬分配、实际另一视图成员均值detach作为社区key；cos分支与原文RBF重权不同；s21=s12重复方向，训练代码的共同衰减导致Computers社区项200轮后退场。实际群体反馈是当前表示改变后重新分配，并非对比分配路径可微；同组节点仍在实例负库。Appendix B K按真实类别数附近设置，与本项目无真实类数要求冲突，须独立无标签选择K并重新评价，不能照搬作者得分。
作者Table7 WikiCS指数余弦，node-only 75.09、community-only 65.78、node+community 77.29、完整78.74 Micro-F1。两项均有贡献，但联合目标价值不等于每个模块单独有效，且非项目复现。作者代码eval取测试最大值边界仍保持。本文不重新运行原作者代码。

### 2.2 HomoGCL：群体关系参与节点任务，并随表示共同变化（本轮新核原文/代码）
KDD2023 [原文](https://arxiv.org/pdf/2306.09614) §3.1–3.5 Fig3 Eq5–12 Alg1，§4.1/Table2, §4.6–4.7, Appendix E Table7；核PDF索引3、4、5、11截图及Table2可读文本。作者[代码固定提交 a253ee1a0c0cbbb75850398ae7b680248f42277a](https://github.com/wenzhilics/HomoGCL/tree/a253ee1a0c0cbbb75850398ae7b680248f42277a)，本轮读main.py/model.py/utils.py/aug.py/args.py及readme公开配方，未运行。
完整流程：
- 原图和两次随机edge drop/feature mask，共享两层GCN默认512/256；原图H用于在线k-means，增强表示U/V用于双向对比，代码按proj_dim选择是否使用ELU两层投影（默认0）。最终get_embedding原图encoder输出detach。并非三套独立编码器。
- 每轮用当前原图H硬k-means计算K个中心；以到中心的平方距离softmax形成R，cos(R_i,R_j)为saliency。其意义是估计成员关系相似性，不是可靠的真实同类概率（两个相同均匀R亦有cos=1）。论文Eq6等先验、固定方差；代码FAISS Kmeans在x.cpu().detach().numpy()运行，中心为常量，logits=-||x-c||²/sigma。没有全协方差可学习GMM，也不对k-means步骤反向传播。
- Eq8正质量P=同节点跨视图指数分数+同视图邻居指数分数乘saliency。Eq9负质量N为两个视图非自身、非该视图邻居的真实节点；跨视图邻居只被移出负池，并不自动作为正项，同视图邻居即使saliency低也不恢复为普通负；并非普通GRACE保留所有负再仅添加正项。双向平均。L_homo在原图边两端软分配向量做MSE（代码含自环，自环误差零，影响均值）。训练负对仍有实际非邻居节点，满足保留真实节点级负的原则，不应误称保留了原GRACE全部异节点负。
- **新核梯度认识**：[utils.py](https://github.com/wenzhilics/HomoGCL/blob/a253ee1a0c0cbbb75850398ae7b680248f42277a/utils.py) homo_loss的中心停止梯度，但软分配probs由在线x计算；[main.py](https://github.com/wenzhilics/HomoGCL/blob/a253ee1a0c0cbbb75850398ae7b680248f42277a/main.py) confmatrix=sim(homoprobs,homoprobs)，没有detach，传入model.loss后与homoloss合并backward。因此节点对比的正质量不仅经U/V更新GCN，还经saliency→R→原图H更新同一GCN；同配项也更新H。每轮重聚类构成反馈。相较gCooL代码分配detach和中心key detach，这是实际学习职责区别，非名称差异。若R饱和或关系被错误强化，此路径可能弱或误导，未实测；同配项独立消融不等于分离saliency梯度，需匹配detach对照才可归因。
- **新核实现差异**：[model.py](https://github.com/wenzhilics/HomoGCL/blob/a253ee1a0c0cbbb75850398ae7b680248f42277a/model.py) semi_loss中neg=同视图总和+跨视图总和-同视图自身-同视图邻居-跨视图邻居。两视图adj明确remove_self_loop，故未扣跨视图对角B_ii；neg_code=neg_paper+B_ii，导致身份正分数也被计入代码neg变量。论文Eq9明确排除自身；这是静态代数结论，不宣称实际分类变差。Cora README --mean对邻居正质量除以degree+0.01，其他公开配方不默认使用；论文Eq8是求和。应区分作者实际实现/论文版本，不能把改代码后的差异都归为新贡献。无邻居时若比较同logit，代码loss为-log[B_ii/(2 B_ii+N_paper)]，非论文的标准身份损失。
- 无标签边界：[args.py](https://github.com/wenzhilics/HomoGCL/blob/a253ee1a0c0cbbb75850398ae7b680248f42277a/args.py) 预训练K独立参数默认5，README Cora10/CiteSeer30/PubMed10/Photo10/Computers30，不直接等于真实类别数；论文Fig5 Cora扫5–30，如何确定公开超参及encoder epoch需按验证边界重设。main载入标签但训练循环不使用，分类时才用；可选下游聚类用真实类别数，不能当预训练使用。main固定epoch预训练，再用detached H线性分类，每轮打印val/test，未见锁定val最优的自动选取/最终独立测试程序；作者Table2五次运行的实际选择协议不能由此脚本充分证明。本文不新增训练，不把作者公开表归因于某一代码差异。论文BGRL/大图分支无真实节点负，不作为本项目方法证据。
作者Table2 GRACE/HomoGCL Cora 81.5/84.5，CiteSeer70.6/72.3，PubMed80.2/81.1，Photo92.15/92.92，Computers86.25/88.46。Table7 Cora硬邻居去同配83.9±0.3，硬邻居84.2±0.4，软邻居去同配84.1±0.4，完整84.5±0.5；两项差距有限，不能将总提升3pp归于软成员梯度、分配正确或某个新方法。Fig4标签只用作者诊断边显著性，项目不用于训练。理论MI结论不作为分类必然改善证明。

### 2.3 CSGCL：群体作为不同节点竞争条件（复用历史原文，补实际完整训练核查）
[IJCAI2023](https://www.ijcai.org/proceedings/2023/0229)，[arXiv](https://arxiv.org/abs/2305.04658)；第一阶段已有原文Eq12–15、Table5及损失代码分析，本轮IJCAI PDF直开失败，沿用可信历史记录与官方题录，并新核[作者代码@23a0236c37d7038505125303ec79e4d0ddc697ad](https://github.com/HanChen-HUST/CSGCL/tree/23a0236c37d7038505125303ec79e4d0ddc697ad)的train.py、src/functional.py、src/model.py、src/eval.py。未声称重新读全原文。
- 在训练前将图转为无向networkx，默认Leiden社区检测，组数由图得到；社区强度是模块度的各社区贡献（组内边占比减去总度占比平方）；同组节点共享该强度。训练不重新分组，不把真实类数设为K。
- CED按组内强度及跨组强度的负和形成边保留概率；CAV用节点强度汇总各属性列重要性，生成两个增强。共享GCN（默认两层，PReLU，末层也激活），ELU两层投影，双向节点InfoNCE，原图未投影encoder读出。
- Team-up从warmup后逐步增大gamma，在视图内/间所有有效logit加gamma(c_i+c_j)。沿用已核严格代数：固定anchor i公共gamma*c_i/tau在分子分母抵消；实际相当于所有有效候选按exp(gamma*c_j/tau)改变竞争质量，正身份也按自己的候选强度计入。高强度组与其成员全局作用不同，而非同组互吸、anchor直接loss加权或单独群体对比。代码gamma=min(max(0,(epoch-t0)/100),gamma_max)，batched模式按行分块，候选仍全图。
- 无标签原图社区→输入和竞争先验；训练使用单节点对比目标，无群体中心对比，也无在线群体反馈。实际src/eval.py使用冻结z、训练线性分类器，带val时严格val提升选分类器记录（无val分支取test最大）；train.py每100轮默认调用test并报告测试acc，rand split分支未使用传入preload_split（实际重新randperm）；未明确锁定encoder checkpoint/超参的选择流程。后续须重设项目协议，不推断一定选择了测试。
- 作者Table5历史核：Photo普通增强+InfoNCE92.52、仅CAV/CED+InfoNCE93.26、完整93.32；Computers88.29/90.12/90.17。Computers完整vs仅增强p=.278。主要作者收益在增强组织，Team-up独立差距有限；统一社区强度消融同时改输入和目标，不可隔离负竞争价值。无须因本研究不以增强为重点而排除群体先验；只需辨明何种作用已有证据。

## 3. 关联认识：相同群体关系为何产生三种不同学习行为
| | gCooL（R4实际代码） | HomoGCL（本轮代码） | CSGCL（本轮代码） |
|---|---|---|---|
| 群体来源 | DeCA结构密度，固定K，在线硬分配 | 原图在线表示k-means，固定K，软分配 | 训练前Leiden，固定结构社区 |
| 群体实际角色 | 另一个对比对象/目标 | 节点关系生成器及可微辅助学习对象 | 固定输入/候选竞争先验 |
| 节点负 | 同组也参加原实例负 | 非邻居实际负；邻居硬移出负池 | 原全部真实异节点负，候选质量变化 |
| 更新 | 共享GCN受node/community任务，中心与分配反馈间接 | 原图H、增强表示经两类损失共同更新，中心重算但不求导 | 固定社区，只有GCN/投影更新，gamma日程 |
| 最终表示 | 原图GCN投影前 | 原图GCN投影前 | 原图GCN投影前 |
共同目标并不意味着等价。以A/B/C同组、D在另一组为例：gCooL仍让A对B/C实例竞争，却令A/B/C同时匹配同一群体；HomoGCL若B是A的实际邻居，则从该视图负中移出，另视图成员关系加权影响正质量及原图H；若C仅同簇但不是邻居，仍可能为负。CSGCL不直接改变同组身份，而按各候选的强度重组A与B/C/D的竞争。群体并非必然对应真实类别。可将组粒度、表示来源、实际学习职责及梯度共同研究，不只是把组均值附加到损失。
**关键增量（研究分析，不是新实验）：** gCooL中的组学习与实例任务可能方向不同但作者联合消融支持互补；HomoGCL说明学习关系可以作为在线可微目标的一部分，而不仅是停止梯度的选择信息；CSGCL说明群体可改变原任务而无需创建新表示/新任务。群体形成及对比更新的反馈方式是具有真实机制差异的发展空间。动态不必比静态优，真正需要比较的是哪一种群体职责改善最终表示，以及它是否依赖同一关系、同一负池或训练日程。
进一步，HomoGCL聚类相似度与正质量共享参数，可能只是把当前相似关系不断加强；gCooL对实例与群体区别有独立目标，可能出现共同语义与实例区分相互牵制；CSGCL的权重主要为全局候选先验。这些只是待检验假设，不能认为源方法都存在确定缺陷。

## 4. 与实际实验相联系，不把反例扩大为方向排除
使用main共同证据表及其固定来源：[W001成员竞争](https://github.com/coinrainy/Suitable/blob/ec862dd43e48c83c28a44675c6e1a1db9b529c0a/reports/w001/report.md)、[W004实际版本](https://github.com/coinrainy/Suitable/blob/e1b7b897eb7bd853796f253a6d930eb7edebb620/reports/w004/README.md)，本轮未重读所有原始实验或重跑。
- W001 R21 作者配方H128成员83.7160 vs身份83.1975，调整纯GRACE H256成员83.8765 vs身份84.1111（三seed开发验证）；局部困难负集中有反例。gCooL普通节点全局任务保留真实节点负与社区任务并行，有不同学习职责；不能把R21反例移作gCooL失败证据。后续不要默认只在社区内竞争。
- W004 V12 Cora开发验证成员/逐对85.0000，自身属性逐对84.9136；差0.0864且CiteSeer不超GRACE。说明额外分支/容量/自身辅助可能解释多数收益；群体独立价值需合理匹配。HomoGCL的分配梯度提供具体可区分的学习行为，但无证据说明会带来更高性能。
- 历史H关系目标匹配10seed Cora收益证明关系组合在特定任务位置有效，不证明任何新群体任务有效。下一步不回到固定GRACE/候选软分组CE、不将群体形成纯度或更明显聚类当最终分类证据。

## 5. 可发展的认识与下一组任务
不是本轮定稿方法，保留三个实质独立的研究入口供后续综合/用户选择：
A. 从gCooL完整联合学习出发，考察群体共同任务与实例区别怎样真正互补（包括同组区别是否仍必需、两任务在最终读出的职责）；不能把历史R4条件CE改名重提。
B. 从HomoGCL的在线关系生成和可微反馈出发，研究群体关系是否能参与不同学习行为；把固定/可微分配、成员关系学习与普通共同目标区分，不默认继续正样本挖掘。
C. 进一步研究真实成员/子图作为完整比较对象及多层表示如何实际形成，独立于聚类分配与社区先验，不要求使用两种社区方法。
**下一项（E2第一组）：** 优先从[FOSSIL（arXiv:2502.20885）](https://arxiv.org/abs/2502.20885)切入，先恢复旧direction-2记录，定向选择一项实质关联的真实节点/子图共同比较方法（如STAR或N2N需先核确切题名及任务版本）；理解成员集合如何形成、比较对象是否是整个子图/节点集合、负样本及最终节点表示、对应代码和作者消融。若源方法的计算、监督或负机制不适配，保留可迁移认识并明确边界。比较其与E1的实际差别，不默认只研究群体聚类，也不直接把FGW/复杂几何作为设计方向。预期获得另一种完整学习组织、成员共同学习的实际依据、与E1互补发展空间。之后根据进展安排E3/E4，允许先横向拓展后再方向内综合或由用户提前选有价值的思想。

## 6. 本轮质量与归属
首轮目标基本完成：轻量研究地图、E1三个完整训练组织的关联比较；gCooL完整既有核查，HomoGCL原文与实际代码新增梯度/分母差异及任务边界，CSGCL基于历史全文补固定版本完整训练与评估核查。不是三篇从零重新精读、未覆盖E1所有联合任务。重要新增认识是动态分配可微反馈/停止梯度区别、HomoGCL实际负项差异、群体角色三种组织；足以支持下一组横向拓宽，尚不足以确立E全方向综合、正式候选或分类收益。
限制：CSGCL PDF直开失败，复用历史公式表格；HomoGCL作者Table2最终选择协议未能锁定；所有作者代码静态核查，未运行；没有全量查新、完整近邻或新增实验。研究地图组划分和本轮方法选择为助手按STATE作的一般研究判断，并非用户定题。
并行规则：只写E分支报告/STATE/LOG，不更新main/W005总分支/Suitable。待总协调整合的证据见STATE，后续按固定报告提交版本引用，不自动同步或启动实验。


## 单篇方法资产入口（2026-11-28 研究资产整理附记）
本组方法已根据原报告及既有固定证据整理为[单篇方法目录（固定提交）](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/69b501d77eae20fed3d8e2ba87a76f19a6a47a8d/research/w005_methods/README.md)：gCooL、HomoGCL、CSGCL（3篇）。独立文档保存完整学习方式及原文/代码、作者实验与项目证据边界；本文保留关联比较和原轮次成果。此附记不改变原固定报告、不增加研究轮次或声称新增全文/代码核查。
