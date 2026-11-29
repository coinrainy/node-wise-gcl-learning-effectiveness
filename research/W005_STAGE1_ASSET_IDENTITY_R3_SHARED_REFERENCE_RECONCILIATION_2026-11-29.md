# W005阶段1资产身份核对R3：12项跨分支共享方法引用

日期：2026-11-29  
分支：\`phase2/w005-open-gcl\`  
状态：**12项跨分支共享方法引用全部完成身份与目标文档核对（其中DCMSL已在R2完成）；未修改B/E/F源分支文件。**

## 1. 本轮范围

R1在三个分支的 \`research/w005_methods/README.md\` 中发现12项跨分支共享方法引用：

- B → E/F：CaliGCL、DPCAC、DCMSL、RELGCL、NCLA、GraphECL、SimGRL、C2F；
- E → F：G-Zoom、MERIT；
- F → E：IGCL-CS、S3-CL。

R2已完成DCMSL身份核对。本轮实际处理剩余11项，并回看DCMSL的B目录链接，确认其指向R2确定的F主文档。

核对内容包括：
1. 来源分支README中的原始链接；
2. 链接指向的目标文件是否存在；
3. 目标分支当前单篇文档的正式题名、作者、发表信息和证据状态；
4. 是否在其他B/E/F方法目录中还有另一份本地同名文档；
5. B目录固定提交链接与目标分支当前文档是否一致；
6. 每篇论文适合从哪个现有单篇文档进入，以及哪些证据边界必须保留。

**本轮不重新研究论文方法，不修改源分支README或单篇文档，不使用W001–W004历史研究、旧integrated-review报告或Suitable实验。** 方法文档中指向这些旧资料的链接不作为本轮身份或证据判断依据。

## 2. 核对结果总表

| 方法 | 正式论文身份 | 来源引用 | W005主入口 | 当前证据状态 |
|---|---|---|---|---|
| [CaliGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/CaliGCL.md) | *CaliGCL: Calibrated Graph Contrastive Learning via Partitioned Similarity and Consistency Discrimination*，NeurIPS 2025，DOI 10.52202/085713-4228 | B → F | F | 论文核心机制及作者实验已核；代码ZIP虽有公开入口，但未能检查实际实现 |
| [DPCAC](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/DPCAC.md) | *DPCAC: Effective multi-scale graph contrastive learning via dual-perspective clustering and adaptive contrast*，Knowledge-Based Systems 328 (2025), 114247，DOI 10.1016/j.knosys.2025.114247 | B → E | E | 出版社预览和作者主训练代码已核；全文方法与作者消融未取得 |
| [DCMSL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/DCMSL.md) | *Dual influenced community strength-boosted multi-scale graph contrastive learning*，Knowledge-Based Systems 304 (2024), 112472，DOI 10.1016/j.knosys.2024.112472 | B → F；E另有补充文档 | F | 出版社预览及作者核心代码已核；全文、作者消融及部分预处理来源未核 |
| [RELGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/RELGCL.md) | *Rethinking Graph Contrastive Learning Through Relative Similarity Preservation*，IJCAI 2025，DOI 10.24963/ijcai.2025/358 | B → F | F | 正式论文核心机制和作者实验已核；未取得可核实作者代码 |
| [NCLA](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/NCLA.md) | *Neighbor Contrastive Learning on Learnable Graph Augmentation*，AAAI 2023, 9782–9791，DOI 10.1609/aaai.v37i8.26168 | B → E | E | 正式论文核心机制、固定作者代码和主要消融已核；未运行 |
| [GraphECL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GraphECL.md) | *Efficient Contrastive Learning for Fast and Accurate Inference on Graphs*，ICML 2024, PMLR 235:54363–54381 | B → F | F | 正式论文、同配图主代码及主要消融已核；采样分支等价性未核 |
| [SimGRL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/SimGRL.md) | *SimGRL: a simple self-supervised graph representation learning framework via triplets*，Complex & Intelligent Systems 9 (2023), 5049–5062，DOI 10.1007/s40747-023-00997-6 | B → F | F | 正式论文核心机制和作者实验已核；未取得可确认作者源码 |
| [C2F](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/C2F.md) | *Coarse-to-Fine Contrastive Learning on Graphs*，IEEE TNNLS 35(4) (2024), 4622–4634，DOI 10.1109/TNNLS.2022.3228556 | B → F | F | 作者稿核心框架和实验已核；正式出版全文、代码及部分公式/梯度细节仍待核 |
| [G-Zoom](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/G_Zoom.md) | *Toward Graph Self-Supervised Learning With Contrastive Adjusted Zooming*，IEEE TNNLS 35(7) (2024), 8882–8896，DOI 10.1109/TNNLS.2022.3216630 | E → F | F | 正式论文全文、方法、算法和消融已核；未找到可确认的作者官方代码 |
| [MERIT](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MERIT.md) | *Multi-Scale Contrastive Siamese Networks for Self-Supervised Graph Representation Learning*，IJCAI 2021, 1477–1483，DOI 10.24963/ijcai.2021/204 | E → F | F | 正式论文和作者代码核心训练/评价路径已静态核查；未运行，论文与代码存在目标实现差异 |
| [IGCL-CS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/IGCL_CS.md) | *Improving Graph Contrastive Learning with Community Structure*，UAI 2025, PMLR 286:568–585 | F → E | E | 正式论文及中型同配图作者代码路径已核；代码存在EMA方向、损失广播和评价边界问题，未运行 |
| [S3-CL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/S3_CL.md) | *Eliciting Structural and Semantic Global Knowledge in Unsupervised Graph Contrastive Learning*，AAAI 2023, 7378–7386，DOI 10.1609/aaai.v37i6.25898 | F → E | E | 正式论文核心机制及公开代码已核；公开main路径与论文完整机制有重大差异 |

上述身份信息均能由对应正式会议/期刊记录或论文原文链接追溯。证据状态沿用目标单篇文档中的核查边界，不因本轮确认论文身份而自动升级。

## 3. 逐项归属与需要保留的版本信息

### 3.1 CaliGCL — F主入口

- B README链接指向F的 \`CaliGCL.md\`，固定提交 \`536857ffd0f152ad8ef8990d2000e8c54d177c30\`。
- 固定提交中的文件blob与F当前文档完全一致（blob \`7e16b54f84643015eba2a8899614b59c4693b6fe\`）。
- F文档核了NeurIPS 2025正式论文核心公式、主要实验和消融。作者主页提供代码ZIP入口，但本地无法检查ZIP内容，因此只能说**作者代码未核**，不能说论文没有公开代码。
- B没有另一份本地CaliGCL文档。B链接是共享入口，不构成副本。

**归属：** 保留F文档为唯一W005单篇主入口；B继续作为引用入口。

正式来源：[NeurIPS 2025论文](https://proceedings.neurips.cc/paper_files/paper/2025/file/b84cbefc3bebbb88811e2ead03c9ef0c-Paper-Conference.pdf)。

### 3.2 DPCAC — E主入口

- B README链接指向E的 \`DPCAC.md\`，固定提交 \`a88479277577710f6cd88dcbeee70b484ee4df63\`。
- B链接固定版本blob为 \`265dbdab93022da3b3f9913d1b0b38558121ebfa\`；E当前分支文档blob为 \`3195d18903c8a67445a7b5e43969b9e9f518dae0\`。两版仅有一处表述更新：当前E文档把“全部跨视图真实异节点仍竞争”进一步明确为“全部跨视图其他真实节点仍作为负样本参与竞争”，属于措辞精确化，没有发现论文身份或方法版本变化。
- E文档是唯一本地DPCAC单篇资产。证据仍是部分核查：出版社预览、作者固定代码的主训练/损失/评价路径已核，正式全文和作者消融未取得。
- 不应把B固定链接中的旧版本当作另一篇论文或另一份独立研究资产。后续总索引应链接E当前分支文档。

**归属：** E为主入口；B保留引用。证据状态保持“部分已核”。

正式来源：[Knowledge-Based Systems论文页面](https://www.sciencedirect.com/science/article/pii/S0950705125012882)。

### 3.3 DCMSL — F主入口，E为补充

- B README链接指向F的 \`DCMSL.md\`，固定提交中的blob与F当前文件完全一致（blob \`5c7f46f893e3bb5962150681d089f63dcfd6b5be\`）。
- E另有一份 \`DCMSL.md\`，不是另一个论文。E文档保留出版社预览和早期作者代码核查；F文档保留更完整的固定代码路径、实际参数配置、节点/社区目标及梯度和评价边界。
- R2已确认F为主入口、E为补充：[F主文档](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/DCMSL.md)；[E补充文档](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/DCMSL.md)。本轮不重复研究或重新改变该决定。
- 两份文档都不能被合并表述成“正式全文已核”：正式全文和作者数值消融仍未取得。F文档的代码静态分析与E文档的出版社预览应分别标明来源。

**归属：** F主入口，E补充；B链接指向F主入口。保持R2决定。

正式来源：[Knowledge-Based Systems DOI](https://doi.org/10.1016/j.knosys.2024.112472)。

### 3.4 RELGCL — F主入口

- B README固定链接指向F的 \`RELGCL.md\`；固定提交中的文件blob与F当前文档完全一致（blob \`f3e79e713151497e5ec7e76c8cd6bc02144011f1\`）。
- F文档已核正式论文核心目标、Pair/List两种独立实现、作者实验和公式边界；作者代码未取得，实际空集合、采样/归一化及选参细节仍未知。
- B没有另一份本地RELGCL单篇文档。

**归属：** F为主入口；B为引用入口。不要把两种Pair/List实现写成同一训练过程中的两个同时损失，也不要因身份核对而补写作者代码细节。

正式来源：[IJCAI 2025论文](https://ijcai.org/proceedings/2025/358)。

### 3.5 NCLA — E主入口

- B README链接指向E的 \`NCLA.md\`，固定提交 \`86fe9f02e2f6abb711590971749a86245d2d8cec\`。
- 固定版本blob为 \`b1fb90b6788b15f09de2ece4491520cee64328f3\`；E当前分支blob为 \`5bb8e43a1145aa79a02ac44804710b040cbcc85f\`。当前文档对一个表述作了更准确的限定：将“另一头同身份i”明确为“另一头中同一节点实例i”，并将负对象写为其他真实非邻居节点。未发现论文身份或版本变化。
- E文档核了AAAI正式论文、固定作者代码、主要损失及冻结读出路径。B链接应视为较早的文档快照，不应另计为一篇论文。

**归属：** E为主入口；B继续引用E。总索引使用E当前版本。

正式来源：[AAAI 2023论文](https://ojs.aaai.org/index.php/AAAI/article/download/26168/25940)。

### 3.6 GraphECL — F主入口

- B README链接指向F的 \`GraphECL.md\`；固定提交中的blob与F当前文档一致（blob \`baf563172cdd88aee7b10888688b9776593e8479\`）。
- F文档核了正式ICML论文、同配图主代码和主要消融；采样分支是否与论文目标完全等价仍未核。
- B没有另一份本地GraphECL文档。

**归属：** F为唯一主入口；B为共享引用。后续引用时保留“采样分支等价性未核”，不把完整主代码核查扩大成全部采样实现已核。

正式来源：[ICML 2024/PMLR论文](https://proceedings.mlr.press/v235/xiao24g.html)。

### 3.7 SimGRL — F主入口

- B README链接指向F的 \`SimGRL.md\`；固定提交中的blob与F当前文档一致（blob \`556f756e0a47caa951a93eea9fed17b9c9ab9dc7\`）。
- F文档核了正式论文核心训练、triplet目标和作者实验；没有取得可确认的作者源码，空邻域、采样排重、默认负样本是否可能碰撞等实现细节仍未知。
- B没有另一份本地SimGRL文档。

**归属：** F为唯一主入口；B为共享引用。不能把论文的一个负样本triplet目标改写成全量节点InfoNCE，也不能从“未取得源码”推断作者没有公开源码。

正式来源：[Complex & Intelligent Systems论文](https://doi.org/10.1007/s40747-023-00997-6)。

### 3.8 C2F — F主入口

- B README链接指向F的 \`C2F.md\`；固定提交中的blob与F当前文档一致（blob \`a101abc6c8b88225cca49ef03da0882443350a62\`）。
- F文档依据作者稿核了完整核心框架、作者实验和若干公式边界；正式出版全文、作者代码、细粒度公式方向和实际梯度仍未核。
- B没有另一份本地C2F单篇文档。

**归属：** F为唯一主入口；B为共享引用。作者稿与正式出版版本必须分开标注，不能把作者稿中尚未解决的公式问题写成正式版已确认的实现事实。

正式来源：[IEEE TNNLS题录](https://pubmed.ncbi.nlm.nih.gov/37018665/)；[作者稿](https://arxiv.org/abs/2212.06423)。

### 3.9 G-Zoom — F主入口

- E README直接链接到F分支 \`G_Zoom.md\`，不是E本地副本。
- F文档核了正式TNNLS全文、完整方法、算法和消融；没有找到可确认的作者官方代码，因此代码层面的实现差异未知。
- E目录中没有另一份G-Zoom本地单篇文档。

**归属：** F为唯一主入口；E保留共享链接。E README对其三种粒度任务和负样本来源的简述是导航信息，不构成第二份独立方法研究。

正式来源：[IEEE TNNLS DOI](https://doi.org/10.1109/TNNLS.2022.3216630)。

### 3.10 MERIT — F主入口

- E README直接链接到F分支 \`MERIT.md\`；E没有另建本地MERIT副本。
- F文档核了IJCAI 2021正式论文及迁移后固定作者代码的核心训练、目标和冻结评价路径；未运行代码。
- 必须保留论文与代码之间的差异：代码中的跨视图损失分母组织不同于论文Eq.(10)分别计算两个log项的写法；公开评价脚本还使用测试准确率更新早停/结果，不能把它描述为严格独立测试协议。
- MERIT的跨网络目标使用EMA目标网络，但并未因此取消真实异节点负向比较。不能将它误归为完全不使用负样本的方法。

**归属：** F为唯一主入口；E为共享引用。代码差异和评价边界是F文档已有的重要证据，不因本轮身份核对而删去。

正式来源：[IJCAI 2021论文](https://www.ijcai.org/proceedings/2021/204)。

### 3.11 IGCL-CS — E主入口

- F README直接链接到E分支 \`IGCL_CS.md\`；F没有另一份本地IGCL-CS单篇文档。
- E文档核了UAI 2025正式论文及中型同配图作者代码路径。作者代码静态检查发现EMA更新方向与论文算法描述相反、损失存在广播形状差异、评价存在测试选择边界；未运行代码，也没有把这些静态发现当作作者实验因果结论。
- 该论文以图分区、群体成员和群体之间关系组织训练，没有传统其他真实节点embedding负样本池。这一任务边界应保留，不能因它出现在F共享索引中就默认满足项目的传统节点负样本约束。

**归属：** E为唯一主入口；F为共享引用。证据状态保持“正式论文及部分作者代码路径已核，静态实现问题待运行/作者结果对应关系未知”。

正式来源：[UAI 2025/PMLR论文](https://proceedings.mlr.press/v286/chen25a.html)。

### 3.12 S3-CL — E主入口

- F README直接链接到E分支 \`S3_CL.md\`；F没有另一份本地S3-CL单篇文档。
- E文档核了AAAI 2023正式论文核心机制及公开作者代码。论文层面的关键机制包括：DPMM推断原型、按不同伪原型关系筛选真实节点负样本、节点—原型语义目标，以及线性节点分类评价。
- 公开main.py并未实现论文完整路径：它使用固定KMeans配置和简化结构损失，未实现论文完整DPMM、多尺度比较及相应负样本筛选。因此必须区分论文机制与公开主脚本，不将后者当作忠实复现。

**归属：** E为唯一主入口；F为共享引用。E文档中的R28补充是对已有论文机制的精确补充，不是新论文或新单篇资产。

正式来源：[AAAI 2023论文](https://ojs.aaai.org/index.php/AAAI/article/download/25898/25670)。

## 4. 跨分支引用与文档归属结论

### 4.1 12项共享引用均有唯一目标主文档

| 来源分支 | 引用数量 | 目标主入口 |
|---|---:|---|
| B → F | 6项：CaliGCL、RELGCL、GraphECL、SimGRL、C2F、DCMSL | F |
| B → E | 2项：DPCAC、NCLA | E |
| E → F | 2项：G-Zoom、MERIT | F |
| F → E | 2项：IGCL-CS、S3-CL | E |

因此，12项引用是对既有单篇方法文档的跨分支复用，不应在总资产数量中再次作为12份本地文件计数。DCMSL同时在E/F存在两份本地文档，已按R2确定F主入口、E补充；其他11项在本次检查范围内均只有目标分支的一份本地单篇文档。

### 4.2 B的固定提交链接与当前主入口版本

B README的8个固定提交链接中：
- CaliGCL、RELGCL、GraphECL、SimGRL、C2F与F当前文档blob完全一致；
- DCMSL固定链接与F当前文档blob完全一致；
- DPCAC固定链接与E当前文档相比仅有一处措辞精确化；
- NCLA固定链接与E当前文档相比仅有一处术语/负样本对象表述精确化。

DPCAC和NCLA的旧链接不构成独立论文或新的单篇文档。W005总索引应指向E当前分支版本，并保留其与B固定提交快照的来源关系。

### 4.3 目录层面的重复和共享关系

- B目录没有这12项的本地同名文件；B通过README链接引用E/F主文档。
- E本地拥有DPCAC、DCMSL、NCLA、IGCL-CS、S3-CL；其G-Zoom、MERIT为指向F的共享链接。
- F本地拥有CaliGCL、DCMSL、RELGCL、GraphECL、SimGRL、C2F、G-Zoom、MERIT；其IGCL-CS、S3-CL为指向E的共享链接。
- 本轮未发现上述11项在目标分支之外另有一份同名本地单篇文档。该结论仅针对B/E/F的 \`research/w005_methods/\` 目录和本轮核对的12项共享引用，不代表已完成全库不同文件名的论文身份去重。

## 5. 本轮决定与未执行事项

1. 12项跨分支共享方法引用全部完成身份和目标文件核对，其中11项为本轮核对、DCMSL沿用R2结果。
2. 每篇论文已有一个明确W005主入口；其他分支通过README链接复用，不需要新建副本。
3. DPCAC、NCLA的B固定提交链接指向较早文档快照；总索引使用E当前版本。
4. DCMSL继续采用F主入口、E补充的R2决定。
5. 未修改B/E/F的README或单篇文档；未移动、合并、删除或复制任何源文件。
6. 未重新撰写方法分析，未开展跨方法综合、研究问题判断或方法候选提出。

## 6. 下一步（只做下一项）

**检查不同文件名但可能指向同一论文的剩余资产。**

R1和R2已经处理了目录文件名相同的候选及明确共享引用，但不同文件名仍可能指向同一正式论文或同一方法的不同版本。下一轮只对B/E/F现有方法目录中剩余资产进行题名/作者/DOI/arXiv层面的潜在重复检查，优先使用已有README元数据和单篇文档开头，不重读全文、不进行大范围文献搜索。发现候选后先标记，不直接合并或删除；只有身份确认后再确定主入口。

## 7. 正式论文来源索引

- CaliGCL：[NeurIPS 2025正式论文](https://proceedings.neurips.cc/paper_files/paper/2025/file/b84cbefc3bebbb88811e2ead03c9ef0c-Paper-Conference.pdf)
- DPCAC：[Knowledge-Based Systems正式出版页](https://www.sciencedirect.com/science/article/pii/S0950705125012882)
- DCMSL：[Knowledge-Based Systems DOI](https://doi.org/10.1016/j.knosys.2024.112472)
- RELGCL：[IJCAI 2025正式论文](https://ijcai.org/proceedings/2025/358)
- NCLA：[AAAI 2023正式论文](https://ojs.aaai.org/index.php/AAAI/article/download/26168/25940)
- GraphECL：[ICML 2024/PMLR正式论文](https://proceedings.mlr.press/v235/xiao24g.html)
- SimGRL：[Complex & Intelligent Systems正式论文](https://doi.org/10.1007/s40747-023-00997-6)
- C2F：[IEEE TNNLS正式题录](https://pubmed.ncbi.nlm.nih.gov/37018665/)
- G-Zoom：[IEEE TNNLS正式题录](https://pubmed.ncbi.nlm.nih.gov/36355740/)
- MERIT：[IJCAI 2021正式论文](https://www.ijcai.org/proceedings/2021/204)
- IGCL-CS：[UAI 2025/PMLR正式论文](https://proceedings.mlr.press/v286/chen25a.html)
- S3-CL：[AAAI 2023正式论文](https://ojs.aaai.org/index.php/AAAI/article/download/25898/25670)
