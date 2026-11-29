# W005阶段1：全部论文身份台账与专题覆盖进度

日期：2026-11-29  
分支：phase2/w005-open-gcl  
状态：**全量专题组织进行中：202篇论文已建立暂定主入口，专题归属允许交叉，尚待逐专题原文核验。** 本台账是工作登记与进度控制，不是最终分类或研究结论。

## 1. 本轮用户要求与工作决定

用户明确要求：研究问题、解决方式、前序工作和论文贡献的梳理不能只针对少数代表论文，必须覆盖现有资料中的全部论文；允许分多轮完成，但要求质量可靠。

因此：
- R5的ProGCL、HomoGCL、CSGCL、ControlG、GraphTCM等案例只作为方法示例，**不再作为阶段1全量梳理的替代**。
- 阶段1正式关闭条件增加：本台账中所有确认的论文均完成逐篇梳理；证据不足者必须完成可获得资料的核查并明确标记未解决，不得默认为已完成。
- 不以B/E/F主题、项目当前兴趣或是否符合项目约束来排除论文。
- 不声称要一次读完所有GCL领域论文；当前完整范围是B/E/F已登记的全部论文，后续逐篇研究发现的直接前序/关键关联论文再按规则补入。
- 不用一张代表论文表替代单篇梳理，不用摘要代替全文，不把已有单篇文档的结论未经核查直接复制为新结论。

## 2. 初始资产范围与数量口径

根据当前B/E/F去重资产索引：
- B：63项本地去重入口；
- E：66项本地入口；
- F：84项本地入口；
- 合计：213项本地入口。

其中已确认跨分支同论文记录按唯一论文身份合并；H/Z是F分支项目内部资产，不是论文。初步台账包含 **202个论文身份记录和1个非论文内部资产记录**。这一数量以当前索引身份关系为基础；若逐篇书目信息核查发现版本关系、身份或文献类型有误，应记录修订原因并更新计数。

重复记录处理：
- LCN：B/E/F三份记录合并为一篇，E为主入口；
- gCooL：B/E合并，B为主入口；
- DNGCL：B/F合并，B为主入口；
- CDLG：E/F合并，E为主入口；
- DCMSL：E/F合并，F为主入口；
- Str-GCL：E/F合并，E为主入口；
- SUBG-CON：E/F合并，E为主入口；
- Injective Multi-Scale GCL：E/F合并，E为主入口；
- IJCAI 2025 UGCL：B/F合并，F为主入口；
- B/PNS与B/Probing_Negative_Sampling是同论文重复文档，当前B去重索引已以PNS为唯一入口，另在备注中保留历史重复文档。

**注意：** 当前初始范围包括普通图GCL、图自监督邻近方法、图级/超图/异构图、聚类/异常检测、监督/半监督、预测/重建，以及跨领域对比学习参考。它们都要被如实梳理，但必须标明任务和方法边界，不能把它们全部称为符合项目目标的节点级GCL论文。预印本与正式发表版本如属于同一工作，保留版本关系；实质扩展、独立出版且有新增内容的论文不能仅凭题名相似而合并。

## 3. 每篇论文在专题研究中必须覆盖的内容

**本台账不是要求每篇论文都单独写一篇长报告。** 每篇论文必须进入至少一个相关专题，并在专题比较中覆盖以下关键判断；同一专题内可把多篇论文放在同一份比较报告中。只有机制复杂、前序关系争议、关键证据冲突或对专题判断影响较大的论文，才另做深入单篇核查。

### A. 论文身份与资料核查
- 正式题名、作者、年份、会议/期刊、DOI/arXiv及版本关系；
- 原文、补充材料、作者代码和相关资料的实际可获得情况；
- 全文核查覆盖范围：引言、相关工作、方法、理论/算法、实验、消融、附录；
- 现有单篇文档中哪些事实已核、哪些只是摘要/预览/二手描述、哪些存在冲突。

### B. 研究问题是怎样形成的
- 作者从什么已有研究或现象出发；
- 作者认为已有方法哪里不足，具体在什么条件下发生；
- 作者对问题原因提出了什么解释或假设；
- 论文真正要解决的具体问题是什么；
- 作者是否把一个宽泛现象进一步拆成多个具体问题；
- 区分作者动机、论文实际分析和我们自己的判断。

### C. 为什么选择这种解决方式
- 作者考虑或对照了哪些前序解决方式；
- 为什么改变这个环节，而不是其他环节；
- 新方法的完整学习框架和训练过程；
- 相对于前序方法，保留了什么、改变了什么、新增了什么；
- 新机制实际作用于哪些对象、关系、目标、参数更新或训练组织；
- 不能只列模块名称，必须解释改动在完整学习过程中的作用。

### D. 相对于前序工作的实际贡献
- 找到最接近的前序论文，而不是只列一组宽泛相关工作；
- 明确前序方法已经做了什么；
- 逐项比较新方法的真实差异；
- 区分新问题、新解释、新估计方式、新学习目标、新训练组织、已有机制迁移/组合和应用场景变化；
- 判断新增是否具有独立研究意义，不能因模块首次组合就自动称为创新；
- 对前序版本、会议/期刊扩展、同作者系列工作建立关系链。

### E. 作者证据与贡献边界
- 理论分析支持什么、不支持什么；
- 主实验、对比方法、数据集和评价协议支持什么；
- 消融是否能区分新增组件的独立作用；
- 作者代码是否与论文描述一致，是否真正运行（静态检查不称复现）；
- 结论是否受数据、任务、标签/类别数、训练预算、readout或选参方式限制；
- 论文整体有效与某个组件独立有效分开判断；
- 记录我们认为证据充分、部分支持、证据不足或存在矛盾的具体主张。

### F. 对后续研究的知识价值
- 该论文提供了什么值得保留的研究认识；
- 哪些机制或判断已被前序工作覆盖；
- 哪些关系尚未被证据解释清楚；
- 适用边界及容易误读之处；
- 只记录研究知识，不直接生成项目方法候选或优先级。

## 4. 证据和专题覆盖状态规则

状态用于跟踪论文在相关专题中的覆盖，不代表必须生成独立长报告：
- **未开始**：尚未进入任何专题的实质比较；
- **专题整理中**：已进入专题候选集合，正在核对其问题、解决方式和学习过程；
- **待前序/证据核对**：专题内比较已有初稿，但最近前序、作者证据或交叉关系仍需核查；
- **专题内已覆盖**：已在一个或多个专题中完成所需问题—解决方式—贡献分析，资料限制和未知已明确；
- **受资料限制未完成**：已尽合理努力仍无法取得必要全文/证据；必须说明缺失内容、已查来源和不能作出的判断，不能算作实质完成。

证据等级不以“完成”掩盖差异。全文可读但作者代码不可得，仍可完成论文层面的梳理，同时将实现核查标为未取得；只有摘要或预览时，不能声称已完成完整机制与贡献分析。

每篇论文需保存原始出处、页码/章节/公式/表格位置或固定代码路径。任何数值、作者主张和机制解释都应可追溯。发现现有单篇文档与原文不符时，记录并定向修正，不静默沿用。

## 5. 多轮专题研究与质量控制

- 专题组织地图负责把相关论文放在一起；本台账负责确保202篇论文均被覆盖并追踪证据状态。不能回到按P编号逐篇写长报告的机械方式。
- 每轮以一个或多个具体专题为单位，纳入所有相关论文，而不是只挑代表论文。批次大小按专题复杂度、论文数量和资料状态决定。
- 每轮必须列出专题范围、涉及论文ID、比较问题、已核前序、作者证据、未解决问题和下一轮接续位置。
- 不允许跳过困难论文、低证据论文或与当前兴趣不一致的论文；无法取得资料时保留明确状态。
- 专题内先比较共同问题和不同解决方式，再识别需要深入回到原文/代码的关键论文；避免每篇重复写相同背景。
- 定期检查不同论文对同一前序工作的引用是否存在冲突、扩展关系或不同解释。
- 不以作者引用关系直接认定方法继承；需要检查实际目标、对象和训练机制。
- 一篇论文可以进入多个专题；主入口只是当前检索起点，专题内发现新的关联时必须补充交叉入口。
- 最终综合必须覆盖全部相关论文和专题，不能以少量代表案例替代全量证据。

## 6. 全量论文身份登记与专题覆盖进度

以下每行对应一篇去重后的论文身份。已有证据状态只反映现有单篇资产文档，不代表已经完成专题比较。暂定专题入口是当前主要检索位置，不是互斥分类；专题覆盖状态记录其是否已经进入本轮跨论文比较。

| ID | 论文正式题名/当前可核身份 | 唯一主入口 | 其他分支重复/补充记录 | 现有证据状态 | 暂定专题入口 | 专题覆盖状态 |
|---|---|---|---|---|---|
| P001 | Adversarial Contrastive Graph Augmentation with Counterfactual Regularization | [B/ACGA](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/ACGA.md) | — | AAAI 2025全文及固定作者代码静态核查；代码未运行。论文—代码存在目标差异，节点分类代码含真实标签CE。 | **N**（暂定） | 单篇核查完成，待专题比较；见[R6-1](W005_STAGE1_ALL_PAPERS_R6_01_B_P001_P002_2026-11-29.md) |
| P002 | Robust Graph Representation Learning with Asymmetric Debiased Contrasts | [B/AD-RGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/AD_RGCL.md) | — | 出版社摘要、引言和相关工作入口已核；作者代码仅README占位；完整公式/全文/实验表未取得。已补核ArieL、SP-AGCL、ProGCL前序边界。 | **N**（暂定） | 受资料限制未完成；见[R6-2](W005_STAGE1_ALL_PAPERS_R6_02_B_P002_P003_2026-11-29.md) |
| P003 | Adaptive Graph Encoder for Attributed Graph Embedding | [B/AGE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/AGE.md) | — | KDD 2020全文、DAC/SGC/AGC前序及固定作者代码路径已核；代码未运行。非标准节点级GCL，聚类/链路预测评价。 | **R**（暂定） | 单篇核查完成，待专题比较；见[R6-2](W005_STAGE1_ALL_PAPERS_R6_02_B_P002_P003_2026-11-29.md) |
| P004 | Affinity Uncertainty-based Hard Negative Mining in Graph Contrastive Learning | [B/AUGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/AUGCL.md) | — | TNNLS 2024全文、节点级作者机制/结果及固定官方代码已核；代码仅GraphCL图级路径，未运行，节点GCA实现未取得。 | **N**（暂定） | 单篇核查完成，待专题比较；见[R6-3](W005_STAGE1_ALL_PAPERS_R6_03_B_P004_AUGCL_2026-11-29.md) |
| P005 | Boosting Graph Contrastive Learning via Adaptive Sampling | [B/AdaS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/AdaS.md) | — | TNNLS全文、HBNM/DCL/LMCL前序及ProGCL/AUGCL交叉比较已核；作者公开仓库无AdaS代码，PU估计细节与MI下界条件保留疑点。 | **N**（暂定） | 单篇核查完成，待专题比较；见[R6-4](W005_STAGE1_ALL_PAPERS_R6_04_B_P005_ADAS_2026-11-29.md) |
| P006 | Adversarial Graph Contrastive Learning | [B/ArieL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/ArieL.md) | — | TKDD 2024论文与官方节点分类主要代码路径已核；代码未运行。 | **A**（暂定） | 未开始 |
| P007 | Fusing Balanced and Biased Sampling for Graph Contrastive Learning | [B/B²-Sampling](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/B2_Sampling.md) | — | 部分已核：正式摘要、作者主页和报告说明；全文公式、同质图实现及完整代码未取得。 | **N**（暂定） | 未开始 |
| P008 | Graph Contrastive Learning with Balanced Hard Negatives and Fine-grained Semantic-aware Positives | [B/BalanceGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/BalanceGCL.md) | — | AAAI 2026正式论文全文方法已核；图级方法，当前未核作者代码。 | **N**（暂定） | 未开始 |
| P009 | Generating Compressed Counterfactual Hard Negative Samples for Graph Contrastive Learning | [B/CCGC](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/CCGC.md) | — | 2026正式论文全文与核心公式已核；未取得可核实作者代码。与CGC为不同论文，属于扩展关系。 | **N**（暂定） | 未开始 |
| P010 | Generating Counterfactual Hard Negative Samples for Graph Contrastive Learning | [B/CGC](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/CGC.md) | — | WWW 2023全文方法与损失已核；作者代码链接未核实现。图级负图，不是节点级负向量。 | **N**（暂定） | 未开始 |
| P011 | Curriculum-guided Dynamic Division Strategy for Graph Contrastive Learning | [B/CGDS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/CGDS.md) | — | 部分已核：出版社可见摘要、引言和方法预览；完整公式、代码、消融及标签边界待核。 | **N**（暂定） | 未开始 |
| P012 | Self-supervised Graph Representation Based on Contrastive Learning with Curriculum Negative Sampling | [B/ConCur](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/ConCur.md) | — | 部分已核：出版社摘要、引言和章节预览；完整方法、损失和作者实现未取得。 | **N**（暂定） | 未开始 |
| P013 | Heterogeneous Data Augmentation in Graph Contrastive Learning for Effective Negative Samples | [B/DAENS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/DAENS.md) | — | 论文摘要/引言与作者主要代码路径已核；代码未运行，出版社全文细节仍有缺口。原线索文件仅为本单篇文档指针。 | **N**（暂定） | 未开始 |
| P014 | Dual-channel Hard Negative Sample Generation for Graph Contrastive Learning | [B/DCGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/DCGCL.md) | — | 部分已核：正式题录、摘要、引言及方法章节预览；完整公式、代码和实验表未取得。 | **N**（暂定） | 未开始 |
| P015 | Debiased Contrastive Learning | [B/DCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/DCL.md) | — | NeurIPS 2020原文与固定作者代码已核；跨领域视觉对比学习基础，不是GCL论文。 | **N**（暂定） | 未开始 |
| P016 | Debiased Graph Contrastive Learning Based on Positive and Unlabeled Learning | [B/DGCL-PU](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/DGCL_PU.md) | — | 2024正式论文核心公式、算法和消融已核；官方代码未确认，标签来源、真实类别数及冻结评价仍有边界。 | **N**（暂定） | 未开始 |
| P017 | Graph Contrastive Learning with Node-Level Accurate Difference | [B/DNGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/DNGCL.md) | F/DNGCL | Fundamental Research 2025全文核心已核；未取得作者代码。B为主入口，F为重复补充文档。 | **G**（暂定） | 未开始 |
| P018 | Does GCL Need a Large Number of Negative Samples? Enhancing Graph Contrastive Learning with Effective and Efficient Negative Sampling | [B/E2Neg](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/E2Neg.md) | — | AAAI 2025论文与固定公开代码已静态核查；代码未运行，论文与实现的谱选择、视图构造和读出存在差异。 | **N**（暂定） | 未开始 |
| P019 | False Negative Sample Detection for Graph Contrastive Learning | [B/FD4GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/FD4GCL.md) | — | 正式英文版与同作者中文正文的核心关系机制已核；完整分母、阈值日程、代码及读出仍有缺口，两个版本不视为逐式相同。 | **N**（暂定） | 未开始 |
| P020 | Boosting Contrastive Self-Supervised Learning with False Negative Cancellation | [B/FNC](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/FNC.md) | — | WACV 2022原文与固定实现已核；跨领域视觉SSL参考，不是GCL论文。 | **N**（暂定） | 未开始 |
| P021 | Equivalence is All: A Unified View for Self-supervised Graph Learning | [B/GALE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GALE.md) | — | ICML 2025原文核心及官方节点代码已静态核查；代码未运行，保留结构等价近似和实现边界。 | **R**（暂定） | 未开始 |
| P022 | A Graph Contrastive Learning Algorithm Integrating Graph Transformer | [B/GCL-GT](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GCL_GT.md) | — | 2026在线论文的框架、损失意图和作者表格部分已核；关键公式、完整实现和严格读出未证。 | **V**（暂定） | 未开始 |
| P023 | Graph Contrastive Learning with Negative Samples Selecting Strategy | [B/GCNSS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GCNSS.md) | — | Information Sciences 2022原文与作者代码已核；明确使用真实训练标签和类别数，属于半监督边界资产，不符合无标签预训练约束。 | **N**（暂定） | 未开始 |
| P024 | Graph Debiased Contrastive Learning with Joint Representation Clustering | [B/GDCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GDCL.md) | — | IJCAI 2021论文与公开训练代码已静态核查；公开路径使用真实类别数、标签checkpoint及测试选择，不作为项目合规实现。 | **N**（暂定） | 未开始 |
| P025 | Graph Contrastive Learning with Balanced Negative Sampling | [B/GRAIL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GRAIL.md) | — | 部分已核：正式摘要/引言/方法预览和公开外围代码；核心选择、完整损失公式及关键代码缺失。 | **N**（暂定） | 未开始 |
| P026 | Towards Expansive and Adaptive Hard Negative Mining: Graph Contrastive Learning via Subspace Preserving | [B/GRAPE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GRAPE.md) | — | WWW 2024正式论文核心与作者节点代码已核；代码未运行，论文与代码的关系更新及目标路径差异已记录。 | **N**（暂定） | 未开始 |
| P027 | Towards Robust Graph Contrastive Learning | [B/GROC](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GROC.md) | — | 2021作者预印本全文、算法和节点评价段已核；未核作者实现。 | **A**（暂定） | 未开始 |
| P028 | Simple and Asymmetric Graph Contrastive Learning without Augmentations | [B/GraphACL_NeurIPS2023](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GraphACL_NeurIPS2023.md) | — | NeurIPS 2023正式论文与官方同配图代码已核；预测任务是主要目标，作为邻近GCL资产，不等同标准节点实例对比。 | **T**（暂定） | 未开始 |
| P029 | Negative Sampling Strategies for Contrastive Self-Supervised Learning of Graph Representations | [B/GraphCL_Hafidi](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GraphCL_Hafidi.md) | — | Signal Processing 2022作者稿核心及实验已核；未确认作者代码。 | **N**（暂定） | 未开始 |
| P030 | Graph Ranking Contrastive Learning | [B/GraphRank](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GraphRank.md) | — | arXiv 2310.14525v2核心机制和作者图表已核；正式发表及作者代码未核，不将错误DOI当作正式身份。 | **O**（暂定） | 未开始 |
| P031 | Topology Reorganized Graph Contrastive Learning with Mitigating Semantic Drift | [B/GraphTP](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GraphTP.md) | — | 作者预印本核心机制和实验已核；正式期刊全文、作者代码及严格冻结读出待核。 | **N**（暂定） | 未开始 |
| P032 | Contrastive Learning with Hard Negative Samples | [B/HBNM](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/HBNM.md) | — | ICLR 2021原文与作者代码已核；跨领域视觉SSL基础，原论文图实验为图级InfoGraph，不是节点级分类GCL。 | **N**（暂定） | 未开始 |
| P033 | Hierarchically Contrastive Hard Sample Mining for Graph Self-supervised Pre-training | [B/HCHSM](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/HCHSM.md) | — | TNNLS 2024论文与公开主要训练/判别器代码已静态核查；负对象主要是corrupted views，属于邻近多粒度方法，不等同真实节点负池。 | **G**（暂定） | 未开始 |
| P034 | Adversarial Hard Negative Generation for Complementary Graph Contrastive Learning | [B/HNGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/HNGCL.md) | — | SDM 2023正式摘要及作者核心代码路径已核；完整论文和作者原始消融未取得，代码未运行。 | **N**（暂定） | 未开始 |
| P035 | Hard Sample Aware Network for Contrastive Deep Graph Clustering | [B/HSAN](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/HSAN.md) | — | AAAI 2023原文和官方训练/损失代码已核；聚类任务和类别数/评价设置使其成为邻近参考，不是标准冻结线性节点分类底座。 | **N**（暂定） | 未开始 |
| P036 | Improving the Quality of Positive and Negative Samples based on Topological Analysis and Counterfactual Reasoning for Graph Contrastive Learning | [B/HiTCo_GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/HiTCo_GCL.md) | — | Expert Systems with Applications 2025正式题录/摘要及作者代码关键路径已核；完整论文和消融未取得，多个代码入口不可混为一套方法。 | **N**（暂定） | 未开始 |
| P037 | Identity Mixup for Graph Contrastive Learning | [B/ID_MixGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/ID_MixGCL.md) | — | arXiv v2核心方法、算法和作者实验已核；正式版逐项差异、作者代码和严格冻结评价待核。 | **V**（暂定） | 未开始 |
| P038 | InfoNCE Is a Free Lunch for Graph Contrastive Learning | [B/IFL_GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/IFL_GCL.md) | — | SIGIR 2025原文和固定公开代码已静态核查；代码未运行，双向缓存、分块路径与论文目标存在差异。 | **R**（暂定） | 未开始 |
| P039 | Incremental False Negative Detection for Contrastive Learning | [B/IFND](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/IFND.md) | — | ICLR 2022原文核心已核；跨领域视觉SSL参考，作者代码入口本轮不可访问。 | **N**（暂定） | 未开始 |
| P040 | Revisiting Graph Contrastive Learning on Imbalanced Node Classification | [B/ImGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/ImGCL.md) | — | AAAI 2023核心论文已核；训练使用真实类别数设定聚类数，不符合项目无真实类别数约束。 | **N**（暂定） | 未开始 |
| P041 | Local Augmentation and Debiasing for Graph Contrastive Learning | [B/LAD](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/LAD.md) | — | 部分已核：正式摘要、引言和方法入口；完整公式、作者代码、分母及评价协议未取得。 | **N**（暂定） | 未开始 |
| P042 | Layer-wise Contrastive Network for Unsupervised Graph Representation Learning | [E/LCN](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/LCN.md) | B/LCN; F/LCN | Neurocomputing 2026正式全文、作者普通/Wide训练和读出代码已静态核查，未运行；E为主入口，B/F为补充实现和负样本分析。 | **V**（暂定） | 未开始 |
| P043 | Seeking False Hard Negatives for Graph Contrastive Learning | [B/LocWGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/LocWGCL.md) | — | 部分已核：原文题录/摘要及作者后续论文对局部机制的重述；2024原文全文、源码和精确损失未取得。 | **N**（暂定） | 未开始 |
| P044 | Debiased Graph Contrastive Learning with Knowledge of Model Discrepancy | [B/MDGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/MDGCL.md) | — | 匿名公开稿核心机制与代数边界已核；稿件标注under review，发表状态、作者实现和最终版本未确认。 | **N**（暂定） | 未开始 |
| P045 | Generating Hard Negatives via Multi-sample Mixing for Contrastive Learning | [B/M_Mix](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/M_Mix.md) | — | KDD 2022原文核心与作者node路径已静态核查；代码未运行，论文与公开节点实现的训练组织存在差异。 | **N**（暂定） | 未开始 |
| P046 | Node Classification in Complex Networks Based on Multi-view Debiased Contrastive Learning | [B/NDSCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/NDSCL.md) | — | 2024正式全文方法已核；半监督训练显式使用真实标签，不符合项目无标签预训练约束。 | **N**（暂定） | 未开始 |
| P047 | Negative Metric Learning for Graphs | [B/NML_GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/NML_GCL.md) | — | IJCAI 2025正式论文核心、算法与消融已核；作者代码、输入权梯度和补充超参待核。 | **N**（暂定） | 未开始 |
| P048 | Negative Relational Smoothing for Graph Contrastive Learning | [B/NeRS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/NeRS.md) | — | Pattern Recognition 2026作者全文核心机制、算法和消融已核；源码、融合系数更新及严格评价待核。 | **R**（暂定） | 未开始 |
| P049 | From Overfitting to Robustness: Quantity, Quality, and Variety Oriented Negative Sample Selection in Graph Contrastive Learning | [B/NegAmplify](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/NegAmplify.md) | — | Applied Soft Computing 2025原文核心与固定公开训练代码已静态核查；代码未运行，论文与代码的分层区间/日程不同。 | **N**（暂定） | 未开始 |
| P050 | Enhancing Contrastive Learning on Graphs with Node Similarity | [B/Node_Similarity](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/Node_Similarity.md) | — | KDD 2024正式题录、早期预印本核心及作者官方代码已核；正式ACM全文版本差异和严格测试隔离待核。 | **R**（暂定） | 未开始 |
| P051 | Progressive Hard Negative Masking: From Global Uniformity to Local Tolerance | [B/PHASES](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/PHASES.md) | — | TKDE 2023作者预印本核心公式、算法和实验已核；正式版全文和作者代码未取得，预印本梯度推导有待保留的代数疑点。 | **N**（暂定） | 未开始 |
| P052 | Positive Mining in Graph Contrastive Learning | [B/PMGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/PMGCL.md) | — | 正式2026版本的题录/算法图已核；完整目标主要来自对应关系尚未确认的匿名审稿稿，正式全文和作者代码未取得。 | **R**（暂定） | 未开始 |
| P053 | Probing Negative Sampling for Contrastive Learning to Learn Graph Representations | [B/PNS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/PNS.md) | B/Probing_Negative_Sampling（同论文历史重复文档，未计入当前索引本地条目） | ECML PKDD 2021公开会议稿核心算法和实验已核；正式章节全文及作者代码未取得，DPP核的合法构造/实现仍有疑点。B为唯一主入口。 | **N**（暂定） | 未开始 |
| P054 | ProGCL: Rethinking Hard Negative Mining in Graph Contrastive Learning | [B/ProGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/ProGCL.md) | — | ICML 2022核心论文和固定作者主代码路径已静态核查；代码未运行，论文mix公式与代码分数混合实现不同。 | **N**（暂定） | 未开始 |
| P055 | An Empirical Study of Graph Contrastive Learning | [B/PyGCL_Negative_Benchmark](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/PyGCL_Negative_Benchmark.md) | — | NeurIPS Datasets and Benchmarks 2021正文、补充材料及相关代码已核；基准证据，不是新GCL算法。 | **O**（暂定） | 未开始 |
| P056 | Unsupervised Structure-Adaptive Graph Contrastive Learning | [B/SAGCL_Zhao](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/SAGCL_Zhao.md) | — | TNNLS 2024论文核心公式和算法已核；作者代码未确认，真实类别数独立性及评价协议待核。 | **N**（暂定） | 未开始 |
| P057 | Smoothed Graph Contrastive Learning via Seamless Proximity Integration | [B/SGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/SGCL.md) | — | LoG 2024正式题录、作者v2核心机制和固定代码已核；代码未运行，论文与实现的相似度、掩码和损失形式存在差异。 | **R**（暂定） | 未开始 |
| P058 | Single-View Graph Contrastive Learning with Soft Neighborhood Awareness | [B/SIGNA](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/SIGNA.md) | — | AAAI 2025正式论文与固定作者代码主路径已静态核查；代码未运行。 | **R**（暂定） | 未开始 |
| P059 | Similarity-Preserving Adversarial Graph Contrastive Learning | [B/SP_AGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/SP_AGCL.md) | — | KDD 2023论文公式与官方节点级代码已静态核查；代码未运行。 | **A**（暂定） | 未开始 |
| P060 | Simple Unsupervised Graph Representation Learning | [B/SUGRL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/SUGRL.md) | — | AAAI 2022论文核心、作者小图主训练/模型/读出代码已核；代码未运行，代码路径与论文公式及评价设置有差异。 | **R**（暂定） | 未开始 |
| P061 | Uncertainty-guided Graph Contrastive Learning from a Unified Perspective | [F/UGCL_IJCAI2025](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/UGCL_IJCAI2025.md) | B/UGCL | IJCAI 2025正式全文与公式已核；未找到作者代码；K-means簇数及U_ij公式/文字存在不一致，F为主入口，B为补充。 | **N**（暂定） | 未开始 |
| P062 | Graph Contrastive Learning via Weisfeiler-Leman Dual-View Sampling | [B/WLGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/WLGCL.md) | — | 作者可读稿和固定代码已静态核查；正式最终版本未确认，代码中正负索引、负池和类别数输入仍有疑点。 | **R**（暂定） | 未开始 |
| P063 | Graph Communal Contrastive Learning | [B/gCooL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/gCooL.md) | E/gCooL | WWW 2022论文及固定作者代码已核；代码未运行。B为W005主入口、E为补充。注意B/E单篇文档当前标题写法不准确，索引采用正式题名。 | **G**（暂定） | 未开始 |
| P064 | Learning from Feature and Global Topology: Adaptive Multi-View Parallel Graph Contrastive Learning | [E/AMPGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/AMPGCL.md) | — | 2024正式全文核心公式、消融及固定作者代码已静态核查，未运行；代码分母、辅助MSE广播和评价流程与论文描述存在差异。 | **V**（暂定） | 未开始 |
| P065 | Attribute and Structure Preserving Graph Contrastive Learning | [E/ASP_2023](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/ASP_2023.md) | — | AAAI 2023正式全文、作者代码和主要消融已核，未运行；论文图类型选择和实际读出/随机性细节需保留边界。 | **V**（暂定） | 未开始 |
| P066 | Unifying Attribute and Structure Preservation for Enhanced Graph Contrastive Learning | [E/ASP_adaptive](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/ASP_adaptive.md) | — | 2025正式文本镜像主文及固定作者主要代码已核；未重新取得出版社PDF精确图像和完整消融，公开评价脚本存在语法问题，未运行。 | **V**（暂定） | 未开始 |
| P067 | Towards Alignment-Uniformity Aware Representation in Graph Contrastive Learning | [E/AUAR](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/AUAR.md) | — | WSDM 2024主文、核心公式和作者实验已核；补充材料及可确认作者实现未取得，聚类数和目标细节边界见单篇文档。 | **V**（暂定） | 未开始 |
| P068 | A New Probabilistic Perspective on Attention-Based Multiple Instance Learning for Whole Slide Images | [E/Bayes_MIL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/Bayes_MIL.md) | — | ICLR 2023正式全文核心公式和消融已核；代码未核，不能把图节点群体直接等同于图像patch bag。 | **X**（暂定） | 未开始 |
| P069 | Community-Driven Contrastive Learning: Enhancing Global Representation in Graph Neural Networks | [E/CAG](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CAG.md) | — | IEEE正式摘要与引言级信息已核；全文公式、损失对象、完整实验和作者代码未取得。 | **G**（暂定） | 未开始 |
| P070 | A Community-Aware Graph Contrastive Learning Model for Social Bot Detection | [E/CAGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CAGCL.md) | — | CIKM 2025正式目录摘要及作者代码静态核查；全文未取得、代码未运行；任务为有监督社交机器人检测，类别数边界需保留。 | **G**（暂定） | 未开始 |
| P071 | Strategy-Architecture Synergy: A Multi-View Graph Contrastive Paradigm for Consistent Representations | [E/CAMEL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CAMEL.md) | — | IJCAI 2025主文核心公式、Fig.4和Table 1已核；附录、作者代码及最终融合/冻结读出细节未取得，主文任务为半监督节点分类。 | **V**（暂定） | 未开始 |
| P072 | An Efficient Community-Aware Pre-training Method for Graph Neural Networks | [E/CAP](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CAP.md) | — | 作者预印本全文核心机制、算法和消融已核；最终发表版与预印本差异及作者代码未核；下游为监督微调而非严格冻结线性评价。 | **G**（暂定） | 未开始 |
| P073 | Cross-level Graph Contrastive Learning for Community Value Prediction | [E/CCCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CCCL.md) | — | 正式出版摘要、引言和方法章节概述已核；完整公式、算法和作者代码未取得；下游是社区级价值预测，不是节点分类。 | **G**（暂定） | 未开始 |
| P074 | Contrastive Disentangled Learning on Graph for Node Classification | [E/CDLG](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CDLG.md) | F/CDLG | arXiv v1核心方法、作者实验和固定代码已静态核查，未运行；正式出版社PDF未单独取得，公开代码的通道负项累加与论文目标存在差异。 | **V**（暂定） | 未开始 |
| P075 | Contrastive Cross-scale Graph Knowledge Synergy | [E/CGKS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CGKS.md) | — | KDD 2023正式摘要及作者/机构页面已核；全文、具体损失、任务单位和作者实现未取得。 | **G**（暂定） | 未开始 |
| P076 | CL-GCL（ICML 2026，PMLR 306:73611–73630；现有单篇文档未给出可核实的完整正式题名） | [E/CL_GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CL_GCL.md) | — | 正式发表摘要已核；公开同名代码静态检查但未确认其为作者最终实现，论文全文和作者实验未取得，不能把代码行为反推为论文事实。 | **G**（暂定） | 未开始 |
| P077 | A Contrastive Learning Strategy for Optimizing Node Non-alignment in Dynamic Community Detection | [E/CL_OND](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CL_OND.md) | — | Neurocomputing 2025正式全文公式和主要消融已核；未找到可确认作者代码；动态社区检测、类别数和冻结线性评价边界不符合普通静态图设置。 | **G**（暂定） | 未开始 |
| P078 | CSGCL（IJCAI 2023；arXiv:2305.04658） | [E/CSGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CSGCL.md) | — | 固定作者训练、损失和评价代码已静态核查，未运行；本轮未重新取得论文正文和消融，不使用旧历史报告中的相关结论。 | **G**（暂定） | 未开始 |
| P079 | Graph Contrastive Learning with Cohesive Subgraph Awareness | [E/CTAug](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CTAug.md) | — | WWW 2024作者稿全文及固定节点代码已核，未运行；公开GRACE路径存在uniform采样绕过凝聚权重的实现差异，评价有测试选择边界。 | **A**（暂定） | 未开始 |
| P080 | An Enhanced Community Detection Algorithm Based on Contrastive Learning | [E/Community_CL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/Community_CL.md) | — | Entropy 2023正式全文核心公式、算法和实验已核；作者代码未取得；社区头维度使用真实类别数，任务为社区检测。 | **G**（暂定） | 未开始 |
| P081 | CueGCL: Cluster-aware Personalized Self-Training for Unsupervised Graph Contrastive Learning（v2；v1题名不同） | [E/CueGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CueGCL.md) | — | 仅核arXiv v1/v2元数据、v2架构图及部分二手机制说明；v2全文和作者代码未取得，不能把未核公式写成作者原式。 | **R**（暂定） | 未开始 |
| P082 | Dynamic Neighborhood Modeling via Node-Subgraph Contrastive Learning for Graph-Based Fraud Detection | [E/DCL_GFD](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/DCL_GFD.md) | — | AAAI 2025正式全文公式和实验已核；未找到可确认作者代码；属于部分监督欺诈检测，不是无监督节点级GCL。 | **G**（暂定） | 未开始 |
| P083 | Dual influenced community strength-boosted multi-scale graph contrastive learning | [F/DCMSL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/DCMSL.md) | E/DCMSL | 出版社预览和固定作者主训练/损失/评价代码已核；全文公式和作者数值消融未取得；F为W005主入口，E为补充。 | **G**（暂定） | 未开始 |
| P084 | Disentangled Contrastive Learning on Graphs（图级方法） | [E/DGCL_graph](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/DGCL_graph.md) | — | NeurIPS 2021正式全文和作者消融已核；未找到可确认作者实现；负对象是其他图实例，不能计为节点级负样本方法。 | **V**（暂定） | 未开始 |
| P085 | When decoupled GCN meets group discrimination: A special graph contrastive learning framework | [E/DGD](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/DGD.md) | — | 出版社摘要、引言和方法章节结构片段已核；完整公式、实验表和作者代码未取得；摘要中的负组不能擅自解释为其他真实节点负样本。 | **T**（暂定） | 未开始 |
| P086 | DKGCCL（AAAI 2026，DOI 10.1609/aaai.v40i17.38476） | [E/DKGCCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/DKGCCL.md) | — | AAAI 2026论文、扩展附录和同配图作者代码已静态核查，未运行；没有传统节点实例对比目标，社区数量/测试选择边界见单篇文档。 | **G**（暂定） | 未开始 |
| P087 | Effective multi-scale graph contrastive learning via dual-perspective clustering and adaptive contrast | [E/DPCAC](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/DPCAC.md) | — | 出版社预览和固定作者节点分类代码已核；全文方法与作者消融未取得；聚类分配、损失和读出需以单篇文档的部分核查边界为准，E为主入口。 | **G**（暂定） | 未开始 |
| P088 | Fuzzy Contrastive Graph Learning for Overlapping Community Detection | [E/FCGL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/FCGL.md) | — | 正式摘要、引言和框架片段已核；全文公式、完整实验和作者代码未取得；任务为重叠社区检测。 | **G**（暂定） | 未开始 |
| P089 | A Fused Gromov-Wasserstein Approach to Subgraph Contrastive Learning | [E/FOSSIL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/FOSSIL.md) | — | TMLR 2025正式全文核心及固定作者代码已静态核查，未运行；论文与代码的OT、融合门控和更新路径存在差异。 | **G**（暂定） | 未开始 |
| P090 | Semantic Enhancement in Graph Contrastive Learning by Combining Topology and Features | [E/GCLPS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/GCLPS.md) | — | 出版社摘要和方法片段已核；完整公式、损失分母、作者代码及冻结读出未取得。 | **R**（暂定） | 未开始 |
| P091 | Empowering Graph Contrastive Learning with Consolidated Community and Subgraph Essentials | [E/GCL_CCSE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/GCL_CCSE.md) | — | 官方会议目录、作者主页及二手摘要级描述已核；IEEE全文、公式和可确认作者代码未取得，不能确定实际正负对象。 | **G**（暂定） | 未开始 |
| P092 | Rethinking and Scaling Up Graph Contrastive Learning: An Extremely Efficient Approach with Group Discrimination | [E/GGD](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/GGD.md) | — | NeurIPS 2022正式全文和作者官方代码已静态核查，未运行；负对象是腐化样本，不是其他真实节点表示。 | **T**（暂定） | 未开始 |
| P093 | Global and local perspective adaptive collaborative optimisation for graph contrastive learning | [E/GLPACO](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/GLPACO.md) | — | 出版社摘要与元数据已核；正文、损失公式、负样本池、真实类别数边界和作者代码未取得。 | **V**（暂定） | 未开始 |
| P094 | Generative Subgraph Contrast for Self-Supervised Graph Representation Learning | [E/GSC](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/GSC.md) | — | ECCV 2022正式全文和固定作者转导代码已静态核查，未运行；负对象是子图而非传统全图真实节点实例负样本。 | **G**（暂定） | 未开始 |
| P095 | Community-aware Multi-granularity Contrastive Learning for Graph Anomaly Detection | [E/GraphAD_CMCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/GraphAD_CMCL.md) | — | 正式摘要、Highlights、引言及方法章节结构已核；完整损失公式、附录和作者代码未取得；任务为图异常检测。 | **G**（暂定） | 未开始 |
| P096 | Heterogeneity-Aware Hypergraph Contrastive Learning for Robust Representation Learning | [E/H2CL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/H2CL.md) | — | ICML 2026正式摘要及固定作者代码关键路径已核；完整论文公式、理论和作者消融未取得；超图任务，不等同普通图。 | **G**（暂定） | 未开始 |
| P097 | Improving Graph Representation with Hierarchical Contrastive Learning | [E/HCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/HCL.md) | — | ISWC 2022正式全文和作者消融已核；未找到可确认作者代码；腐化节点/摘要负对象不同于传统真实节点实例负样本。 | **G**（暂定） | 未开始 |
| P098 | Augmentation-Free Cross-Granularity Graph Contrastive Learning With Hierarchical Pooling | [E/HPoolGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/HPoolGCL.md) | — | 正式全文和公开训练/损失/读出代码已核；公开实现缺失自定义池化文件，评分梯度与论文实现对应关系未确认。 | **G**（暂定） | 未开始 |
| P099 | HomoGCL（KDD 2023；arXiv:2306.09614） | [E/HomoGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/HomoGCL.md) | — | 论文核心机制、固定作者节点代码及主要结果已核，未运行；实际负样本排除邻居，不能称完整保留原始GRACE负样本集合。 | **R**（暂定） | 未开始 |
| P100 | Improving Graph Contrastive Learning with Community Structure | [E/IGCL_CS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/IGCL_CS.md) | — | UAI 2025正式论文和中型同配图作者代码路径已核，未运行；无传统其他真实节点实例负样本，代码存在EMA方向、损失广播和评价边界问题。 | **G**（暂定） | 未开始 |
| P101 | Beyond Localized Graph Neural Networks: An Attributed Motif Regularization Framework | [E/InfoMotif](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/InfoMotif.md) | — | KAIS 2022期刊全文及ICDM 2020作者代码已静态核查；属于半监督节点分类，使用真实类别数和腐化负对象，不是无监督节点实例GCL。 | **G**（暂定） | 未开始 |
| P102 | Multi-Scale Self-Supervised Graph Contrastive Learning With Injective Node Augmentation | [E/Injective_MultiScale_GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/Injective_MultiScale_GCL.md) | F/MS_CIA | IEEE正式摘要级证据；全文、精确目标、负样本池和作者代码未取得；E为主入口，F/MS_CIA.md为同论文补充记录。 | **G**（暂定） | 未开始 |
| P103 | Local Structure-aware Graph Contrastive Representation Learning | [E/LS_GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/LS_GCL.md) | — | arXiv v1全文和作者消融已核；正式出版全文及作者代码未取得，margin目标方向和冻结读出仍有疑点。 | **G**（暂定） | 未开始 |
| P104 | Multi-Scale Sub-graph View Generation and Siamese Contrastive Learning for Graph Representations | [E/M3SGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/M3SGCL.md) | — | 正式题录、摘要、Highlights和部分章节片段已核；全文公式、完整实验表和作者代码未取得，实际负样本单位不明。 | **G**（暂定） | 未开始 |
| P105 | Multi-topology contrastive graph representation learning | [E/MCGRL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MCGRL.md) | — | 2026正式全文核心公式和作者实验已核；未找到可确认作者代码；预训练聚类使用真实类别数，读出融合细节待核。 | **V**（暂定） | 未开始 |
| P106 | Community-Enhanced Contrastive Siamese Networks for Graph Representation Learning | [E/MEDC](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MEDC.md) | — | Springer正式摘要和参考文献表已核；章节正文、完整公式和作者代码未取得。 | **G**（暂定） | 未开始 |
| P107 | Multi-view Graph Disentanglement via Joint Contrastive Optimization | [E/MGDRL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MGDRL.md) | — | ICLR 2026匿名审稿稿的主要方法、损失和实验设置已核；未找到作者代码，稿件状态非正式接收版本，子图关系定义有待澄清。 | **V**（暂定） | 未开始 |
| P108 | Multi-level graph contrastive learning | [E/MLGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MLGCL.md) | — | arXiv v1全文及期刊正式题录/摘要已核；未找到可确认作者代码；保留真实节点负样本，图级负对象另为腐化图。 | **V**（暂定） | 未开始 |
| P109 | Multi-Scale Subgraph Contrastive Learning | [E/MSSGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MSSGCL.md) | — | IJCAI 2023正式全文和作者实验已核；未找到可确认作者代码；是图级表示学习，不是节点级直接方法。 | **G**（暂定） | 未开始 |
| P110 | Multi-scale tree-guided contrastive learning for structure-aware graph representation | [E/MTGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MTGCL.md) | — | 2026正式全文核心公式和作者实验已核；未找到可确认作者代码；论文保留真实节点负样本，但局部树边定义和最终读出细节仍有缺口。 | **G**（暂定） | 未开始 |
| P111 | Multi-View Contrastive Learning for Heterophilic Graphs via Information Reconstruction | [E/MUSE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MUSE.md) | — | arXiv v1全文核心公式和作者实验已核；正式ACM版本差异及作者代码未核；主要研究异配图，不能直接外推同配图优势。 | **V**（暂定） | 未开始 |
| P112 | Joint Learning of Hierarchical Community Structure and Node Representations | [E/Mazi](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/Mazi.md) | — | ECML-PKDD 2022正式全文、算法和作者实验已核；未找到可确认作者实现；不是GCL，且不使用属性特征。 | **G**（暂定） | 未开始 |
| P113 | Self-Supervised Node Representation Learning via Node-to-Neighbourhood Alignment（TPAMI 2024；前身CVPR 2022） | [E/N2N](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/N2N.md) | — | 会议/期刊论文核心及公开旧URL代码已核；未取得期刊完整复现代码；公开实现用真实类别数确定预训练输出维度，不符合无类别数约束。 | **G**（暂定） | 未开始 |
| P114 | Neighbor Contrastive Learning on Learnable Graph Augmentation | [E/NCLA](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/NCLA.md) | — | AAAI 2023正式全文、固定作者代码和主要消融已核，未运行；邻居仍在分母但转为正关系，故原始实例负关系并非完整不变。 | **R**（暂定） | 未开始 |
| P115 | Subgraph Adaptive Structure-Aware Graph Contrastive Learning | [E/PASCAL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/PASCAL.md) | — | 2022正式全文和作者实验已核；未找到可确认作者代码；论文明确保留其他真实节点负样本，实际冻结和选参协议待核。 | **G**（暂定） | 未开始 |
| P116 | Contrasting Quadratic Assignments for Set-Based Representation Learning | [E/QARe](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/QARe.md) | — | ECCV 2022正式全文和SimCLR作者代码路径已静态核查，未运行；跨领域视觉参考，不能作为GCL实证。 | **X**（暂定） | 未开始 |
| P117 | Graph Contrastive Learning Reimagined: Exploring Universality | [E/ROSEN](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/ROSEN.md) | — | WWW 2024正式全文、核心公式和消融已核；未找到可确认作者代码；作者搜索局部块数时使用真实类别数上界，实例对比目标也被局部关系改变。 | **G**（暂定） | 未开始 |
| P118 | Eliciting Structural and Semantic Global Knowledge in Unsupervised Graph Contrastive Learning | [E/S3_CL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/S3_CL.md) | — | AAAI 2023正式全文和作者公开代码已核；未运行；公开main脚本未实现论文完整DPMM、多尺度和负样本筛选路径。 | **G**（暂定） | 未开始 |
| P119 | Subgraph-Aligned Multi-View Contrastive Learning for Graph Anomaly Detection | [E/SAMCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/SAMCL.md) | — | TNNLS 2025摘要及论文链接代码静态检查已核；全文公式和消融未取得；重建任务与子图负对象均不同于普通节点实例GCL。 | **G**（暂定） | 未开始 |
| P120 | Simultaneously local and global contrastive learning of graph representations | [E/SLGGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/SLGGCL.md) | — | 出版社摘要、Highlights、引言及章节摘要已核；完整公式、实验表和作者代码未取得。 | **G**（暂定） | 未开始 |
| P121 | 基于样本语义匹配的解耦图对比学习方法 | [E/SMDGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/SMDGCL.md) | — | 《软件学报》2026正式全文和主要消融已核；未找到可确认作者代码；部分真实节点关系由负样本转为正样本，不等于保留原始实例负关系不变。 | **V**（暂定） | 未开始 |
| P122 | Revisiting Positive Samples in Graph Contrastive Learning: From the Perspective of Message Passing | [E/SPGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/SPGCL.md) | — | ICML 2026正式全文和作者同配图代码已静态核查，未运行；公开仓库仍标记核心实现待发布，代码评价协议与论文附录有差异。 | **R**（暂定） | 未开始 |
| P123 | Contrastive Graph Clustering with Structure-Robust Learning and Stable Prototype Guidance | [E/SR_SPG](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/SR_SPG.md) | — | 出版社预览、PubMed摘要和机构介绍已核；完整公式、更新日程、消融和作者代码未取得。 | **V**（暂定） | 未开始 |
| P124 | Sub-graph Contrast for Scalable Self-Supervised Graph Representation Learning | [E/SUBG_CON](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/SUBG_CON.md) | F/SubG_Con | ICDM 2020正式论文和固定Planetoid作者代码已静态核查，未运行；负对象是子图摘要，不是传统全图真实节点实例负样本。E为主入口，F为补充。 | **G**（暂定） | 未开始 |
| P125 | Structural Commonsense Driven Graph Contrastive Learning | [E/Str_GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/Str_GCL.md) | F/Str_GCL | WWW 2025正式全文、作者消融和固定代码已静态核查，未运行；E为主入口，F补充代码分析；统计匹配不等于逐节点对应。 | **V**（暂定） | 未开始 |
| P126 | Substituting propagation with structural compression in training graph contrastive learning | [E/StructComp](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/StructComp.md) | — | ICLR 2024正式全文和固定GRACE代码已静态核查，未运行；训练阶段不保留传统真实节点实例负样本池。 | **G**（暂定） | 未开始 |
| P127 | I'm Me, We're Us, and I'm Us: Tri-directional Contrastive Learning on Hypergraphs | [E/TriCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/TriCL.md) | — | AAAI 2023正式全文、作者主训练/编码/损失/冻结评价代码已静态核查，未运行；原生超图任务，不能直接等同普通图。 | **G**（暂定） | 未开始 |
| P128 | Node-Level Adaptive Spectral Fusion for Graph Contrastive Learning | [F/ASPECT](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/ASPECT.md) | — | arXiv v2正式预印本核心公式、作者表格和附录已核；未取得官方源码，实际门控梯度、采样和实现路径未验证。 | **V**（暂定） | 未开始 |
| P129 | An Adaptive Subgraph Contrastive Learning Toward Tackling Topological Bias | [F/AdaGCL_Plus](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/AdaGCL_Plus.md) | — | TPAMI 2025正式摘要及作者SAINT/Cluster-GCN代码已核；完整正文未取得；公开代码使用真实标签和分类CE，属于监督节点分类实现，不是无监督预训练。 | **A**（暂定） | 未开始 |
| P130 | Architecture Matters: Uncovering Implicit Mechanisms in Graph Contrastive Learning | [F/Architecture_Matters](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/Architecture_Matters.md) | — | NeurIPS 2023正式全文、GRACE核心代码/配置/评价已静态核查；未运行；真实类别数初始化和不同消融配置边界保留。属于机制分析资产，不是新GCL算法。 | **O**（暂定） | 未开始 |
| P131 | Automated Self-Supervised Learning for Graphs | [F/AutoSSL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/AutoSSL.md) | — | ICLR 2022正式全文和固定作者代码已静态核查；未运行；任务池包含腐化负、伪标签和关系预测，不是完整节点身份InfoNCE框架。 | **T**（暂定） | 未开始 |
| P132 | Coarse-to-Fine Contrastive Learning on Graphs | [F/C2F](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/C2F.md) | — | 作者稿核心框架、算法和消融已核；正式出版全文、代码、Eq.12方向及实际梯度未核；F为主入口，B为共享引用。 | **R**（暂定） | 未开始 |
| P133 | Cluster-Guided and Weight-Decorrelated Contrastive Network for Graph Clustering | [F/CGWD_KBS2026](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/CGWD_KBS2026.md) | — | 出版社摘要/方法片段及作者代码静态核查；未运行；K按真实类别数预设，公开代码高置信节点索引存在静态问题，且没有传统节点实例负池。 | **X**（暂定） | 未开始 |
| P134 | Graph Contrastive Learning with Orthogonal Continuous Augmentation and Information Balance | [F/COIN](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/COIN.md) | — | 正式全文核心和公开代码部分路径已核；代码缺文件、更新路径与论文目标有明显差异，且评价存在test-selection，不称复现或合规实现。 | **V**（暂定） | 未开始 |
| P135 | Graph contrastive learning with multiple information fusion | [F/C_AFGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/C_AFGCL.md) | — | 出版社摘要、引言、框架和实验设置片段已核；完整公式、算法、作者代码和数值表未取得。 | **V**（暂定） | 未开始 |
| P136 | CaliGCL: Calibrated Graph Contrastive Learning via Partitioned Similarity and Consistency Discrimination | [F/CaliGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/CaliGCL.md) | — | NeurIPS 2025正式全文核心公式、实验和消融已核；作者代码ZIP无法检查，公式歧义和实际实现待核；F为主入口，B为共享引用。 | **R**（暂定） | 未开始 |
| P137 | Calibrating and Improving Graph Contrastive Learning | [F/Contrast_Reg](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/Contrast_Reg.md) | — | TMLR正式全文、核心公式和作者消融已核；未取得可确认官方实现；标签仅用于作者事后校准/同类诊断，不作为本项目训练信号。 | **O**（暂定） | 未开始 |
| P138 | Feedback Control for Multi-Objective Graph Self-Supervision | [F/ControlG](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/ControlG.md) | — | ICML 2026作者稿全文及消融已核；正式最终版逐项差异和代码未核；任务池包含预测、重建和腐化负，不是传统节点身份负GCL。 | **T**（暂定） | 未开始 |
| P139 | Multi-Task Curriculum Graph Contrastive Learning with Clustering Entropy Guidance | [F/CurGL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/CurGL.md) | — | IJCAI 2025正式全文核心公式和实验已核；未找到可确认作者实现；聚类任务不再保留传统节点实例负，K选择及读出边界待核。 | **T**（暂定） | 未开始 |
| P140 | Dual Contrastive Learning Network for Graph Clustering | [F/DCLN](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/DCLN.md) | — | 正式题录/摘要及作者公开代码模型、训练和评价路径已核；完整正文未取得，代码未运行；不把代码细节冒充论文逐式结论。 | **T**（暂定） | 未开始 |
| P141 | Deep Graph Infomax | [F/DGI](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/DGI.md) | — | ICLR 2019正式全文和作者模型、readout、判别器、训练及Logistic Regression代码已核；不是其他真实节点embedding负样本的节点实例InfoNCE。 | **G**（暂定） | 未开始 |
| P142 | Deep Graph Structural Infomax | [F/DGSI](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/DGSI.md) | — | AAAI 2023正式全文已核；未取得可核查作者训练代码；负对象及结构任务不同于传统节点实例负样本。 | **G**（暂定） | 未开始 |
| P143 | Self-Supervised Graph Neural Networks via Diverse and Interactive Message Passing | [F/DIMP](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/DIMP.md) | — | AAAI 2022正式全文和公开实现部分路径已核；未确认仓库为作者最终发布版本，未运行。 | **V**（暂定） | 未开始 |
| P144 | Directed Graph Contrastive Learning | [F/DiGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/DiGCL.md) | — | NeurIPS 2021正式全文及作者训练、评价代码已静态核查；未运行；有向图方法，论文与默认代码的负池设置存在差异。 | **A**（暂定） | 未开始 |
| P145 | Efficient and Expressive Contrastive Learning on Graph Neural Networks | [F/E2GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/E2GCL.md) | — | ICDE 2024正式全文、算法和作者消融已核；补充技术报告和可确认作者实现未取得；实际负池是否为全节点或代表集合仍有缺口。 | **N**（暂定） | 未开始 |
| P146 | Graph Contrastive Learning with Fusion Assumption | [F/FB_GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/FB_GCL.md) | — | IEEE TMM 2025接受稿核心机制、作者消融和two_fusion_loss主代码已核；其他入口未全面审计；非传统完整节点身份InfoNCE底座。 | **V**（暂定） | 未开始 |
| P147 | Graph Contrastive Learning with Adaptive Graph Augmentation and Topology-Feature-Level Homophily | [F/GCL_GATH](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GCL_GATH.md) | — | Springer正式摘要、图示和算法预览已核；作者仓库只见ZIP且未检查，完整公式、负池、类别数和冻结读出未核。 | **R**（暂定） | 未开始 |
| P148 | Graph Contrastive Learning with Low-Rank Regularization and Low-Rank Attention for Noisy Node Classification | [F/GCL_LRR](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GCL_LRR.md) | — | arXiv v2和固定公开代码差异已核；UAI 2026正式全文未取得，旧稿作者与正式题录不同，联合实现和类别数边界待核。 | **V**（暂定） | 未开始 |
| P149 | Learning Representations by Graphical Mutual Information Estimation and Maximization | [F/GMI](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GMI.md) | — | TPAMI 2023正式全文和GMI-mean作者代码主路径已核；未确认代码包含期刊扩展GMI++完整实现，且含结构重构，不是标准节点身份InfoNCE。 | **G**（暂定） | 未开始 |
| P150 | Universal Graph Self-Contrastive Learning | [F/GRASS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GRASS.md) | — | IJCAI 2025正式全文、理论、实验及作者代码已静态核查；未运行；公开代码训练/读出与论文存在明显差异。 | **R**（暂定） | 未开始 |
| P151 | GNN-Transformer Cooperative Architecture for Trustworthy Graph Contrastive Learning | [F/GTCA](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GTCA.md) | — | AAAI 2025正式全文、固定作者代码和主要消融已核；未运行；交集关系离散选择不直接求导，最终采用加权冻结读出。 | **R**（暂定） | 未开始 |
| P152 | Toward Graph Self-Supervised Learning With Contrastive Adjusted Zooming | [F/G_Zoom](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/G_Zoom.md) | — | TNNLS 2024正式全文、算法和作者消融已核；未找到可确认作者官方代码；只有micro任务保留真实节点负样本，meso/macro使用腐化目标。 | **G**（暂定） | 未开始 |
| P153 | Gradient Graph Contrastive Learning | [F/GradGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GradGCL.md) | — | ICDE 2024正式全文和节点消融已核；未找到可确认作者实现，梯度符号、正项索引和二阶梯度路径待核。 | **T**（暂定） | 未开始 |
| P154 | Efficient Contrastive Learning for Fast and Accurate Inference on Graphs | [F/GraphECL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GraphECL.md) | — | ICML 2024正式全文、同配图主代码和主要消融已核；未运行；采样分支与论文目标的等价性待核，F为主入口。 | **V**（暂定） | 未开始 |
| P155 | Self-supervised Graph-level Representation Learning with Local and Global Structure | [F/GraphLoG](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GraphLoG.md) | — | ICML 2021正式全文和作者预训练/局部目标/层次原型/在线EM代码已静态核查；未运行；图级表示学习，不是单图节点级GCL。 | **G**（暂定） | 未开始 |
| P156 | Exploring Correlations of Self-Supervised Tasks for Graphs | [F/GraphTCM](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GraphTCM.md) | — | ICML 2024作者稿核心和公开代码已静态核查；未运行；包含重建、预测、DGI和子图任务，非直接合规节点身份负GCL；作者名在PMLR与稿件间有版本差异。 | **T**（暂定） | 未开始 |
| P157 | Homophilic-aware Graph Contrastive Learning | [F/HAGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/HAGCL.md) | — | 出版社摘要/预览和固定作者转导代码已核；正式全文及作者主表未取得；默认高阶边添加未执行，属性恢复项未进入主编码器损失。 | **V**（暂定） | 未开始 |
| P158 | Hardness-Aware Bilevel-Inspired Contrastive Graph Clustering | [F/HALO_IJAR2026](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/HALO_IJAR2026.md) | — | 出版社摘要/Highlights和作者代码静态核查；未运行；代码快照早于期刊发表，K按数据集类别数预设，属于聚类任务。 | **X**（暂定） | 未开始 |
| P159 | High-order Deep Multiplex Infomax | [F/HDMI](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/HDMI.md) | — | WWW 2021正式全文及作者模型、判别器、训练和评价代码已静态核查；未运行；负对象主要来自corruption，不是其他真实节点身份负样本。 | **G**（暂定） | 未开始 |
| NP001 | H/Z（Suitable历史完整学习配方，项目内部资产，非独立论文） | [F/HZ_project_asset](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/HZ_project_asset.md) | F/HZ_project_asset | 按W005阶段0资料隔离约定，本轮不使用其内容、实验记录或历史解释作为证据；仅保留目录身份，不计入论文资产。 | 未开始 |
| P160 | Advance Self-Supervised Learning in Heterogeneous Graph-Level Representation | [F/HeGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/HeGCL.md) | — | 正式题录/摘要和作者ACM/Molecule代码路径已核；完整正式论文正文未取得，未运行；异构图邻近方法。 | **X**（暂定） | 未开始 |
| P161 | Multi-Modal Graph Contrastive Learning via Learnable Hypergraph Views | [F/HyperGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/HyperGCL.md) | — | arXiv 2025完整预印本已核；总目标含真实标签交叉熵，不符合严格无监督预训练约束；作者代码未取得。 | **X**（暂定） | 未开始 |
| P162 | Interdependence-Adaptive Mutual Information Maximization for Graph Contrastive Learning | [F/IDEAL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/IDEAL.md) | — | 正式题录/摘要和作者公开主转导代码已核；完整正式论文公式、数值消融及PPI入口未取得，代码未运行。 | **V**（暂定） | 未开始 |
| P163 | Can Contrastive Learning Avoid Shortcut Solutions? | [F/IFM](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/IFM.md) | — | NeurIPS 2021正式全文和MoCo核心实现已核；未运行；跨领域资产，不是GCL论文，公开脚本存在可运行性问题。 | **X**（暂定） | 未开始 |
| P164 | Unsupervised and Semi-supervised Graph-Level Representation Learning via Mutual Information Maximization | [F/InfoGraph](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/InfoGraph.md) | — | ICLR 2020正式全文和作者代码无监督模型、local-global损失及图级读出已核；不是单图节点分类方法。 | **G**（暂定） | 未开始 |
| P165 | Localized Contrastive Learning on Graphs | [F/Local_GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/Local_GCL.md) | — | arXiv v1完整论文核心公式和实验已核；未取得正式发表确认及可核作者代码，局部目标的实际实现和评估待核。 | **G**（暂定） | 未开始 |
| P166 | Beyond Homophily: Graph Contrastive Learning with Macro-Micro Message Passing | [F/M3P_GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/M3P_GCL.md) | — | AAAI 2025正式全文和公开训练/模型代码已静态核查；未运行；使用真实标签计算edge homophily并选择view role，不符合无标签预训练约束。 | **G**（暂定） | 未开始 |
| P167 | Multi-Semantic Aware Self-Supervised Learning for Multi-Label Node Classification | [F/MASS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MASS.md) | — | IJCAI 2026正式全文和固定作者核心代码已核；未运行；多标签任务、非线性probe、语义原型与代码KL实现差异使其不是直接合规基线。 | **X**（暂定） | 未开始 |
| P168 | Graph Contrastive Learning Framework with Multiple Graph Diffusion Methods | [F/MDGCL_MULTIPLE_DIFFUSION](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MDGCL_MULTIPLE_DIFFUSION.md) | — | Neural Processing Letters 2024正式全文和消融已核；未找到可确认作者代码；无监督、真实节点负样本和冻结LR有论文证据；与B分支另一篇MDGCL不是同一论文。 | **V**（暂定） | 未开始 |
| P169 | Multi-Scale Contrastive Siamese Networks for Self-Supervised Graph Representation Learning | [F/MERIT](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MERIT.md) | — | IJCAI 2021正式全文和迁移后固定作者代码核心训练/目标/冻结评价已核；未运行；代码合并分母和测试选择与论文描述有差异，F为主入口。 | **G**（暂定） | 未开始 |
| P170 | Multi-head Graph Contrastive Learning with Hop Augmentation for Node Classification | [F/MHGCL_HA](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MHGCL_HA.md) | — | 出版社摘要/引言及方法开头、作者完整主训练/损失/读出代码已核；正式全文和作者消融未取得，未运行；实际默认2V输出不等于所有头均独立参与。 | **V**（暂定） | 未开始 |
| P171 | Multi-scale Hard Sample Mining for Contrastive Deep Graph Clustering | [F/MHGC_IPM2025](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MHGC_IPM2025.md) | — | 出版社摘要/Highlights及作者代码静态核查；未运行；代码有多条训练路径，K直接取真实类别数并使用聚类评价。 | **X**（暂定） | 未开始 |
| P172 | Robust Graph Contrastive Learning with Multi-Hop Views for Node Classification | [F/MHVGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MHVGCL.md) | — | 出版社摘要/可检索正文片段及后续论文对其机制的引用已核；全文、作者代码、精确负池和标签协议未取得。 | **V**（暂定） | 未开始 |
| P173 | Manifold Learning Inspired Lightweight Graph Contrastive Learning | [F/ML2_GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/ML2_GCL.md) | — | ICML 2025正式全文、公式、超参数和作者代码已静态核查；未运行；代码有负对角线/零权重补集及checkpoint边界问题。 | **R**（暂定） | 未开始 |
| P174 | Multi-level Graph Contrastive Prototypical Clustering | [F/MLG_CPC](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MLG_CPC.md) | — | IJCAI 2023正式全文、公式、算法、实验和消融已核；未找到作者代码；聚类数K使用真实类别数，不是直接节点分类GCL。 | **X**（暂定） | 未开始 |
| P175 | Multi-scale Contrastive Learning with Cluster-aware Hard Sample Mining for Attributed Graph Clustering | [F/MSCH_ASOC2026](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MSCH_ASOC2026.md) | — | 出版社摘要、Highlights、Introduction和方法概述片段已核；完整公式、负池、K选择、代码和冻结读出未取得。 | **X**（暂定） | 未开始 |
| P176 | Multi-view Unsupervised Graph Representation Learning | [F/MUL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MUL.md) | — | IJCAI 2022正式全文核心公式、跨图对比和作者消融已核；未找到可确认作者代码；公式索引、图内目标和最终冻结读出仍有缺口。 | **V**（暂定） | 未开始 |
| P177 | Multiplex Graph Contrastive Learning with Soft Negatives | [F/MUX_GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MUX_GCL.md) | — | Electronics 2025正式全文、实验/消融和作者代码已静态核查；未运行；公开代码快照缺依赖/配置，默认权重及test-selection有边界。 | **N**（暂定） | 未开始 |
| P178 | Contrastive Multi-View Representation Learning on Graphs | [F/MVGRL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MVGRL.md) | — | ICML 2020正式全文及作者节点训练、数据、编码器、判别器和评价代码已静态核查；负对象来自corruption，不是其他真实节点embedding。 | **G**（暂定） | 未开始 |
| P179 | Maximizing Mutual Information Across Feature and Topology Views for Learning Graph Representations | [F/MVMI_FT](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MVMI_FT.md) | — | arXiv 2021完整预印本及作者代码核心模型、损失和训练评价已核；未运行；代码存在test-selection边界，正式发表版本未确认。 | **V**（暂定） | 未开始 |
| P180 | Heterogeneous Graph Multi-view Infomax with Node-wise Contrasting Samples Selection | [F/NHGMI](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/NHGMI.md) | — | 正式摘要/可检索方法片段及作者模型、样本掩码、训练和评价代码已核；未运行；外部property.get_hybrid_sim依赖缺失，完整相似度来源无法复现。 | **X**（暂定） | 未开始 |
| P181 | Multi-Task Self-Supervised Graph Neural Networks Enable Stronger Task Generalization | [F/PARETOGNN](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/PARETOGNN.md) | — | ICLR 2023正式全文、主要任务/梯度代码和消融已核；未运行；五项中只有MI-NSG保留真实节点实例负，其余任务含重建/预测或corruption。 | **T**（暂定） | 未开始 |
| P182 | Provable Training for Graph Contrastive Learning | [F/POT](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/POT.md) | — | NeurIPS 2023正式全文、固定作者GRACE代码路径已静态核查；未复现；最坏情形理论下界和部分评价流程有疑点，不将理论保证视为已验证。 | **O**（暂定） | 未开始 |
| P183 | Robust Contrastive Graph Clustering with Adaptive Local-Global Integration | [F/RCLG_IJCAI2026](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/RCLG_IJCAI2026.md) | — | IJCAI 2026正式全文及链接代码已静态核查；未运行；代码快照早于正式版，K取真实类别数并含邻接BCE，不是项目合规基线。 | **X**（暂定） | 未开始 |
| P184 | Rethinking Graph Contrastive Learning Through Relative Similarity Preservation | [F/RELGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/RELGCL.md) | — | IJCAI 2025正式全文核心公式和作者实验已核；未取得作者代码，空集合、采样和归一化实现待核；Pair/List为不同实现，不是同轮双损失。 | **R**（暂定） | 未开始 |
| P185 | Reinforcement Graph Clustering with Unknown Cluster Number | [F/RGC_MM2023](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/RGC_MM2023.md) | — | ACM MM 2023正式论文和作者代码已静态核查；未运行；评价主要为聚类，代码使用NMI选择best K，不能当冻结线性节点分类证据。 | **X**（暂定） | 未开始 |
| P186 | Relational Self-Supervised Learning on Graphs | [F/RGRL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/RGRL.md) | — | CIKM 2022正式作者稿、同配图核心训练/评价和参数脚本已静态核查；未运行；实际KL方向与论文印刷式不同，负关系是软分布参考。 | **R**（暂定） | 未开始 |
| P187 | Stage-Aware Graph Contrastive Learning with Node-oriented Mixture of Experts | [F/SAGCL_AAAI2026](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/SAGCL_AAAI2026.md) | — | AAAI 2026正式全文和可见作者代码已静态核查；未运行；代码不完整且projection实现存在问题，不能称复现。 | **V**（暂定） | 未开始 |
| P188 | A Self-Supervised Contrastive Graph Attention Framework for Community Detection in Attributed Networks | [F/SCGAT_2026](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/SCGAT_2026.md) | — | 出版社摘要、Highlights、引言、框架和实验概述已核；完整公式、K-means簇数、真实节点负池、代码和冻结线性读出未取得。 | **X**（暂定） | 未开始 |
| P189 | Multi-Hop Contrastive Learning with Feature Augmentation for Node Classification | [F/SMHCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/SMHCL.md) | — | ECAI 2025正式全文和主要公式/消融已核；未取得实现；属于半监督邻近方法，不是纯无监督冻结线性GCL。 | **X**（暂定） | 未开始 |
| P190 | Spectral Augmentation for Self-Supervised Learning on Graphs | [F/SPAN](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/SPAN.md) | — | ICLR 2023正式全文和作者node task/augmentor/contrastive/evaluator代码已静态核查；负样本来自corruption，主要贡献是视图增强。 | **A**（暂定） | 未开始 |
| P191 | Self-Supervised Distillation for Heterophilic Graph Representation Learning | [F/SSD](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/SSD.md) | — | TKDE 2026正式摘要及公开主代码已核；正式全文和作者消融未取得，代码是否对应最终论文版本未确认。 | **X**（暂定） | 未开始 |
| P192 | Enhancing Unsupervised Graph Few-shot Learning via Set Functions and Optimal Transport | [F/STAR](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/STAR.md) | — | KDD 2025作者稿核心、公开同图训练/损失/集合函数/评价代码已静态核查；未运行；few-shot读出依赖support/query特征，不等于普通冻结线性探针。 | **G**（暂定） | 未开始 |
| P193 | Subgraph Neural Network with Reinforcement Pooling and Self-Supervised Mutual Information Mechanism | [F/SUGAR](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/SUGAR.md) | — | WWW 2021正式全文和作者主模型、互信息判别、强化学习池化及训练代码已核；主任务使用标签，是监督图分类，不是无监督节点GCL。 | **G**（暂定） | 未开始 |
| P194 | A simple self-supervised graph representation learning framework via triplets | [F/SimGRL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/SimGRL.md) | — | Complex & Intelligent Systems 2023正式全文和作者实验已核；未取得可确认作者源码，空邻域、采样排重和评价实现待核；B为共享引用。 | **R**（暂定） | 未开始 |
| P195 | Sp2GCL（NeurIPS 2023；空间与谱表示联合对比） | [F/Sp2GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/Sp2GCL.md) | — | NeurIPS 2023正式论文核心机制/消融及固定作者节点代码已核；未运行；公开实现投影和最终平均读出与论文描述存在差异。 | **V**（暂定） | 未开始 |
| P196 | Temperature Schedules for Self-Supervised Contrastive Methods on Long-Tail Data | [F/Temperature_Schedules](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/Temperature_Schedules.md) | — | ICLR 2023正式全文和SimCLR主代码已核；未运行；MoCo实现和评价notebook未审；不把真实类别频率用于本项目无标签训练。 | **O**（暂定） | 未开始 |
| P197 | Topology-Preserving and Structure-Aware (Hyper)graph Contrastive Learning for Node Classification | [F/Topology_Preserving_Hypergraph_GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/Topology_Preserving_Hypergraph_GCL.md) | — | 正式摘要和附录A等部分内容可读；主文方法细节、精确负池及作者完整训练实现未取得。 | **G**（暂定） | 未开始 |
| P198 | Unifying Graph Contrastive Learning with Flexible Contextual Scopes | [F/UGCL_2022](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/UGCL_2022.md) | — | ICDM 2022作者稿和固定引用图代码已核；IEEE最终全文及测试隔离未认证；与IJCAI 2025 Uncertainty-guided UGCL不是同一论文。 | **G**（暂定） | 未开始 |
| P199 | Unsupervised Graph Transformer With Augmentation-Free Contrastive Learning | [F/UGT_GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/UGT_GCL.md) | — | TKDE 2024作者/出版摘要级证据；全文、作者代码、负样本池和读出协议未取得。 | **V**（暂定） | 未开始 |
| P200 | Unbiased and Augmentation-Free Self-Supervised Graph Representation Learning | [F/USAF_GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/USAF_GCL.md) | — | Pattern Recognition 2024出版社摘要与书目信息已核；完整方法、真实标签含义、负样本池及读出未核。 | **V**（暂定） | 未开始 |
| P201 | Difficulty-Based Sampling for Debiased Contrastive Representation Learning | [F/WCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/WCL.md) | — | CVPR 2023正式全文核心方法和作者实验已核；未取得可确认作者代码；跨领域参考，不是GCL论文。 | **X**（暂定） | 未开始 |
| P202 | Multi-level Graph Contrastive Learning Based on Homophily Assumption | [F/h_GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/h_GCL.md) | — | 出版社摘要、引言及算法预览已核；核心损失、负样本池、冻结读出和可执行代码未取得。 | **G**（暂定） | 未开始 |


## 7. 全量梳理过程中发现的补充关联论文（不计入初始B/E/F基数）

下列论文不是当前B/E/F 213项本地入口中的记录，而是在逐篇核查时发现的候选关联线索。只有进一步确认其属于直接前序/后续发展、作者明确比较或同一具体机制的关键来源，才纳入逐篇梳理；仅有作者团队和研究主题相近还不足以认定直接关系。

| ID | 论文身份 | 关联到台账论文 | 纳入原因 | 当前证据 | 状态 |
|---|---|---|---|---|---|
| P203+（候选线索） | ERMAV: Efficient and Robust Graph Contrastive Learning via Multiadversarial Views Training. IEEE Transactions on Cybernetics 55(5):2188–2201 (2025), DOI: 10.1109/TCYB.2025.3548175 | P002 AD-RGCL | 同一作者团队、同属鲁棒GCL，但是否直接发展自AD-RGCL尚未核实；不预设为扩展版，也暂不纳入202篇必梳理范围 | PubMed/IEEE题录和摘要已核；全文/代码未取得 | 仅完成身份/摘要核查；关系待核 |

补充论文须与初始B/E/F的202篇论文分开统计。若进一步发现其他直接关联论文，逐项记录纳入理由；不因参考文献中出现就自动纳入全量逐篇梳理范围。

## 8. 每轮专题组织与研究记录

| 轮次 | 专题/覆盖ID | 实际完成 | 未完成/受限项 | 交叉核对 | 状态 |
|---|---|---|---|---|---|
| R6-0 | 全部202篇论文身份 | 建立初始去重台账、梳理标准和进度规则 | 逐篇研究尚未开始 | 待执行 | 已完成 |
| R6-1 | P001–P002 | P001 ACGA逐篇梳理完成；P002 AD-RGCL完成已取得资料的初步分析 | P002全文、公式、作者实现及实验细节仍待取得 | P001完成；P002资料核查中 | 已完成 |
| R6-2 | P002–P003及P203+候选线索 | P002完成可获得资料的前序比较，确认需保留证据限制；P003 AGE逐篇梳理完成；P203+ ERMAV完成身份/摘要核查 | P002、P203+全文/代码仍未取得 | P002受资料限制未完成；P003完成；P203+直接关联尚未确认 | 已完成 |
| R6-3 | P004 | AUGCL全文、问题形成、前序工作、完整负项加权机制、作者节点结果及官方代码边界梳理完成 | 节点GCA公开实现未取得；代码未运行 | P004完成 | 已完成 |
| R6-4 | P005 | AdaS全文、HBNM/DCL/LMCL前序、ProGCL/AUGCL交叉比较、qα/PU/PoR机制、作者结果和理论边界核查完成 | 作者公开代码未找到；τ+、q+_α估计及MI下界条件未充分说明；代码未运行 | P005单篇证据已完成，待并入专题比较 | 已完成 |
| R7-0 | 全部202篇 | 建立8个暂定专题主入口，所有202篇均已获得一个主入口；明确专题允许交叉，停止机械按编号写长报告 | 主入口和交叉归属尚待专题内原文核验 | 已完成初步映射；不是最终分类 | 已完成 |
| R7-1 | N负样本学习专题及跨专题交叉论文 | 初步核对43篇N主入口论文，并识别31篇其他主入口下的真实节点负样本/相关负对象交叉论文；区分真实节点、corruption、子图/群体负对象 | 交叉论文逐项原文核验和专题内机制比较尚未完成 | 见专题范围报告；不是N专题完成 | 已完成 |
| R7-2 | N负样本学习专题：43篇主入口+33篇直接交叉论文+19篇边界方法+42篇索引筛查 | 完成可靠性/困难度/候选集合/参与日程/对象生成/目标形式比较；逐篇覆盖43篇主入口、33篇直接交叉论文，整理19篇边界/邻近方法及42篇剩余索引命中项；另65篇未触发当前索引关键词规则，不据此认定无负向机制 | 部分论文全文、公式、作者代码和协议仍受资料限制；已进入内部反向审查 | 见专题综合报告；第一版比较完成，不等于所有论文实现均已核实 | 已完成 |
| R7-3 | N负样本学习专题反向检查 | 核对43篇主入口、33篇直接交叉、19篇第二圈及42篇剩余索引命中项；检查机制边界、术语和证据表达 | 65篇未触发索引关键词不代表正文无负向机制；全文级核验仍按证据状态保留 | 见独立反向检查报告；N专题第一版比较通过内部反向检查 | 已完成 |
| R7-4 | N负样本学习专题剩余资产文档级复核 | 新增5篇直接交叉；从剩余资产中核实46篇扩展边界；识别13篇资料受限、2篇支撑性分析/基准、2篇筛查后不计入负样本方法、39篇未完成文档级筛查 | R7-4新增边界尚待独立反向审查；不能据索引关键词判定未触发论文无负向机制 | 见R7-4补充报告；阶段1仍开放 | 已完成 |
| R7-5 | N专题来源文档反向核查与剩余39篇资产筛查 | 复核R7-4新增5篇直接交叉、46篇扩展边界和13篇资料受限项；逐篇筛查剩余39篇，新增9篇直接交叉、19篇扩展边界、2篇资料受限、8篇普通负样本背景、1篇无关项 | R7-5非盲审；15篇资料受限项仍需定向核查；严格独立盲审待未阅读R7-4/R7-5的独立对话 | 见R7-5来源文档反向核查；当前N专题47篇直接交叉、65篇扩展边界，阶段1仍开放 | 已完成 |

| R7-6 | N专题严格独立盲审（待独立对话） | 已建立盲审交接说明，要求审查者先基于B/E/F原始资产独立形成判断，再与R7-4/R7-5比较 | 尚未执行；审查者不得预先阅读R7-4/R7-5及当前N专题综合结论 | 见R7-6盲审交接说明；不自动授予仓库写入权 | 待开始 |

## 9. 本台账的使用要求

- 每次新对话先读取[专题组织地图](W005_STAGE1_CORPUS_TOPIC_ORGANIZATION_MAP_DRAFT_2026-11-29.md)、本台账和STATE；从专题研究进度接续，不再自动选择下一个P编号。
- 每完成一个专题，更新该专题覆盖的全部论文状态、详细证据入口和未解决问题；论文进入专题比较不代表其所有相关机制已被核实。
- 一篇论文可在多个专题重复出现；必须记录其在不同专题中承担的不同研究角色，不要为了去重而丢掉交叉关系。
- 资料不足的论文保持“受资料限制未完成”，不能因被其他论文引用或出现在专题地图中而自动标记完成。
- 所有专题完成全量覆盖后，再开展跨专题的前序关系、研究问题演化、解决方式比较和贡献边界综合。
- 阶段1在全量专题研究和最终交叉审查完成前不正式关闭。
