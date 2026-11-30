# W005阶段1：全量论文专题组织框架与初步映射

日期：2026-11-29  
分支：phase2/w005-open-gcl  
状态：**初步专题框架已建立，202篇论文均有一个暂定主入口；专题关系和交叉归属仍待逐专题核验。** 本文件是研究组织地图，不是最终GCL分类、完整综述或阶段1验收结论。

## 1. 为什么调整研究组织方式

此前R6按P001、P002……顺序逐篇写较长报告。该方式可以防止漏文献，但不适合作为主要研究方式：
- 相关论文被拆开，难以看清同一研究问题下的不同解决方式；
- 前序方法和后续改动需要在不同报告中反复重述；
- 容易把论文逐篇介绍做成主要成果，而不是理解研究问题怎样发展；
- 202篇论文若都写成同等篇幅的独立报告，会产生大量重复，也无法自然呈现方法之间的联系。

因此调整为：**以研究问题和学习过程组织专题，以论文作为证据和比较对象。**

保留全量覆盖，但不要求每篇论文都单独写一篇长报告。专题比较是主要研究产物；已有单篇方法文档继续作为详细事实来源，对机制关键、前序关系争议、公式/代码不一致或贡献边界不清的论文再深入核查。

## 2. 新的研究成果结构

后续采用四层互相链接的成果：

1. **全量论文身份台账：** 保证202篇论文不遗漏，记录正式身份、版本、来源、证据状态和专题入口。
2. **专题研究单元：** 围绕同一个具体研究问题，比较相关论文的不同解释和解决方式；一篇论文可以进入多个专题，不设互斥分类。
3. **论文发展关系：** 记录直接前序、方法继承、针对前序的修正、场景迁移、扩展版本和仅有主题相似的关系。不能仅凭共同作者、题名或引用就认定方法继承。
4. **跨专题综合：** 在专题研究完成后，比较不同学习对象、关系、目标和训练组织之间的联系，形成总体GCL研究认识。

不再以“每篇论文一份同样长的报告”作为工作目标。单篇记录可简洁，但必须能回答该论文的研究问题、解决方式、相对前序的实际新增和证据边界；详细公式、实现和实验留在原单篇文档或必要的专项核查报告中。

## 3. 初步专题主入口

以下八个入口来自B/E/F全部索引中的论文题名、单篇摘要性描述和已核机制。它们只是当前导航，不是固定分类。论文的主入口表示“从哪里开始理解它”，不代表它只能属于该专题。

### N — 负样本学习

候选负样本从哪里来、哪些负样本值得参与、如何处理潜在假负、困难程度、负样本数量/多样性/集合组成，以及负向作用怎样随训练变化。

**当前暂定主入口（43篇）：** P001、P002、P004、P005、P007、P008、P009、P010、P011、P012、P013、P014、P015、P016、P018、P019、P020、P023、P024、P025、P026、P029、P031、P032、P034、P035、P036、P039、P040、P041、P043、P044、P045、P046、P047、P049、P051、P053、P054、P056、P061、P145、P177

**核查提醒：** 不是把所有论文都当作InfoNCE负样本权重方法；需要区分候选身份、关系判断、抽样、损失权重、负对象生成和训练日程。

### R — 正样本与节点关系构造

节点之间哪些关系值得形成正向吸引或其他关系约束：同一节点、邻居、属性/结构相似、等价关系、软关系、伪簇/社区成员关系等。

**当前暂定主入口（24篇）：** P003、P021、P038、P048、P050、P052、P057、P058、P060、P062、P081、P090、P099、P114、P122、P132、P136、P147、P150、P151、P173、P184、P186、P194

**核查提醒：** 与N有交叉；同一篇论文可能同时涉及正负关系，但要区分其主要研究贡献。

### G — 比较对象与学习粒度

学习不只发生在节点—节点之间，还可能比较节点与邻域、子图、社区/群体、全局摘要、图、超边或不同层次对象。

**当前暂定主入口（58篇）：** P017、P033、P063、P069、P070、P072、P073、P075、P076、P077、P078、P080、P082、P083、P086、P087、P088、P089、P091、P094、P095、P096、P097、P098、P100、P101、P102、P103、P104、P106、P109、P110、P112、P113、P115、P117、P118、P119、P120、P124、P126、P127、P141、P142、P149、P152、P155、P159、P164、P165、P166、P169、P178、P192、P193、P197、P198、P202

**核查提醒：** 不能只用“多尺度”概括；要核查具体比较对象、正负关系、readout和成员梯度路径。

### V — 多视图与表示组织

属性/结构、不同拓扑、扩散/谱/多跳/不同层表示如何共同形成节点表示；包括分支表示、解耦、融合、门控、在线/目标网络等。

**当前暂定主入口（36篇）：** P022、P037、P042、P064、P065、P066、P067、P071、P074、P084、P093、P105、P107、P108、P111、P121、P123、P125、P128、P134、P135、P143、P146、P148、P154、P157、P162、P168、P170、P172、P176、P179、P187、P195、P199、P200

**核查提醒：** 多视图数量不等于多个独立学习任务；要区分视图来源、表示职责、目标共享方式和最终读出。

### A — 图观察与视图构造

图增强、对抗扰动、可学习结构、子图/扩散/谱观察、无增强方案等如何构造模型实际看到的图或节点观察。

**当前暂定主入口（7篇）：** P006、P027、P059、P079、P129、P144、P190

**核查提醒：** 这是横跨N/R/G/V的机制入口；生成负图、构造正视图和改变消息传递图不是同一种作用。

### T — 多任务与训练组织

多个学习目标如何共享编码器、共同更新或分时执行；包括任务权重、梯度协调、表示迁移、训练课程和逐节点任务分配。

**当前暂定主入口（10篇）：** P028、P085、P092、P131、P138、P139、P140、P153、P156、P181

**核查提醒：** 不能把任务加权、梯度冲突、表示融合、训练时间安排和节点级任务分配都归为同一个“多任务权重”问题。

### O — 对比目标、优化与研究分析

重点改变对比目标的数学形式、优化约束或理论/经验分析，而不主要改变样本关系、对象粒度或视图来源；包括排序、margin、理论分析和基准研究。

**当前暂定主入口（6篇）：** P030、P055、P130、P137、P182、P196

**核查提醒：** 需要确认公式实际作用及训练路径，避免只按损失名称归类。

### X — 专门任务与邻近研究边界

主要任务或研究对象属于图级表示、聚类、异常检测、社区检测、超图/异构图、监督/半监督或跨领域对比学习等。

**当前暂定主入口（18篇）：** P068、P116、P133、P158、P160、P161、P163、P167、P171、P174、P175、P180、P183、P185、P188、P189、P191、P201

**核查提醒：** 纳入全量知识地图，不等同于标准无监督节点级GCL；仍需梳理其方法贡献和可迁移边界。

## 4. 必须保留的交叉研究关系

主入口只用于检索，实际专题研究需要多对多关联。以下是当前应优先核实的交叉关系，不预设所有关系已经成立：

### 4.1 负样本学习与正样本关系构造

一些论文同时改变正、负关系，不能强行拆成两个互不相关的研究：
- Node Similarity、HiTCo、WLGCL等涉及正负关系共同构造；
- HomoGCL、N2N、SPGCL、SIGNA、NCLA等涉及邻居或结构关系的正向学习；
- ProGCL、AUGCL、AdaS、PHASES等主要改变负样本可靠性、难度或参与方式；
- gCooL、CSGCL、DCMSL等将群体关系引入节点学习，但群体比较和负样本调整的实际作用需要区分。

专题研究必须比较它们究竟改变了正样本身份、负样本身份、关系权重、候选集合、比较目标，还是多个环节。

### 4.2 群体关系与学习粒度

社区/群体方法不应全部合并为“社区增强”：
- 有的方法学习社区分配并形成社区表示；
- 有的方法将节点与社区表示直接比较；
- 有的方法只用社区结构改变节点候选或图增强；
- 有的方法让社区成员通过池化/成员权重共同影响群体表示；
- 还有方法研究重叠社区、层次社区、群体核或社区间强度差异。

需要比较群体是否被编码为表示、是否进入损失、成员梯度如何回传，以及最终节点表示怎样形成。

### 4.3 邻域、子图与全局摘要

DGI、MVGRL、GMI、SUBG-CON、G-Zoom、N2N等都涉及节点上下文，但比较对象并不相同：
- 节点—全图摘要；
- 节点—局部support graph；
- 中心节点—子图摘要；
- 节点—邻域聚合表示；
- 节点、邻域和子图多个粒度的独立比较。

不能仅凭都使用“local/global/context”就认定为同一种任务。

### 4.4 多视图表示与图观察构造

ASP、AMPGCL、MUSE、FB-GCL、Sp2GCL、MVGRL、SPAN、DiGCL等涉及不同视图，但要分别比较：
- 视图来自属性、拓扑、扩散、谱、不同层/跳数还是对抗扰动；
- 多视图是独立编码、共享编码、同一编码器不同层，还是online/target网络；
- 各视图是否分别承担对比任务，还是先融合再进入一个目标；
- 最终读取单路表示、融合表示还是多路拼接。

### 4.5 多任务训练与表示融合

AutoSSL、PARETOGNN、GraphTCM、ControlG、CurGL等需要放在同一大专题中比较，但内部问题不同：
- 任务权重搜索；
- 共享编码器上的梯度冲突协调；
- 独立任务表示间的迁移关系测量；
- 任务训练时间/预算分配；
- 不同节点承担不同任务。

不能把这些都概括成动态加权，也不能忽略它们的任务池是否包含预测、重建、聚类或corruption判别。


### 4.6 负样本学习专题的初步范围核对

已完成第一轮跨B/E/F专题边界审查，详见[负样本学习专题边界与全量关联论文初步核对](../../stage1/topic-n-negative-learning-scope-and-membership-2026-11-29.md)。当前将负样本学习区分为真实节点负样本、生成/腐化负对象、子图/社区/群体负对象等不同对象；识别出47篇主入口不在N、但直接改变节点正负角色、负对象或负向任务的跨专题论文，包括P021 GALE、P022 GCL-GT、P038 IFL-GCL、P048 NeRS、P050 Node Similarity、P062 WLGCL、P067 AUAR、P071 CAMEL、P080 Community-CL、P105 MCGRL、P107 MGDRL、P110 MTGCL、P135 C-AFGCL、P139 CurGL、P158 HALO和P161 HyperGCL等；保留19篇原第二圈边界/邻近方法，扩展边界共65篇。另有15篇资料受限、8篇普通负样本背景、1篇与N专题无关、2篇支撑性分析/基准、2篇不计入负样本方法。详见N专题综合报告和[R7-5来源文档反向核查](../../stage1/topic-n-negative-learning-r7-5-source-audit-2026-11-29.md)。

## 5. 横向比较维度（不作为互斥分类）

每个专题都根据实际论文选择需要的比较维度，不要求每篇论文机械填写所有字段：

- **研究问题：** 作者认为已有方法哪里不足，具体在什么条件下出现？
- **问题解释：** 作者认为问题为什么出现？其假设是什么？
- **解决方式：** 为什么改变这个环节，而不是其他环节？
- **完整学习过程：** 输入观察、编码器、正负对象、损失、更新过程、最终节点表示分别怎样连接？
- **前序关系：** 最接近的论文已经做了什么？新论文究竟增加了什么？
- **机制作用：** 新增机制改变的是样本身份、关系权重、候选集合、比较对象、损失形式、表示融合还是训练组织？
- **作者证据：** 理论、主实验、消融、代码和readout分别支持什么？
- **边界：** 任务、数据、标签/类别数、预训练协议、计算成本和评价方式限制是什么？

特别要区分论文事实、作者解释、作者实验、代码静态核查和我们的独立判断。

## 6. 研究任务和证据边界标签

以下内容不应被误当成新的GCL方法专题，但也不能从全量论文研究中删除：
- 图级表示学习与多图任务；
- 节点聚类、深度图聚类、社区检测；
- 异常检测、欺诈检测、社区价值预测；
- 超图、异构图、多重图和动态社区；
- 监督/半监督、多标签、少样本；
- 跨领域视觉对比学习、多实例学习和集合表示；
- 理论分析、经验基准及机制研究。

它们应作为专题的任务/方法边界或可迁移参考。是否与标准无监督节点级GCL直接相关，必须根据具体预训练目标、正负对象和readout判断，不能仅看题名。

## 7. 202篇论文的暂定主入口台账

以下主入口由现有B/E/F去重索引中的简要研究描述初步判断。**不是最终归类，也不是论文完整机制核查。** 每篇论文在专题研究中可增加次级入口或调整主入口；调整必须记录理由，不得为维持整齐而强行归类。

| ID | 论文身份 | 单篇资产入口 | 暂定主入口 | 当前证据状态 |
|---|---|---|---|---|
| P001 | Adversarial Contrastive Graph Augmentation with Counterfactual Regularization | [B/ACGA](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/ACGA.md) | **N**（暂定） | AAAI 2025全文及固定作者代码静态核查；代码未运行。论文—代码存在目标差异，节点分类代码含真实标签CE。 |
| P002 | Robust Graph Representation Learning with Asymmetric Debiased Contrasts | [B/AD-RGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/AD_RGCL.md) | **N**（暂定） | 出版社摘要、引言和相关工作入口已核；作者代码仅README占位；完整公式/全文/实验表未取得。已补核ArieL、SP-AGCL、ProGCL前序边界。 |
| P003 | Adaptive Graph Encoder for Attributed Graph Embedding | [B/AGE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/AGE.md) | **R**（暂定） | KDD 2020全文、DAC/SGC/AGC前序及固定作者代码路径已核；代码未运行。非标准节点级GCL，聚类/链路预测评价。 |
| P004 | Affinity Uncertainty-based Hard Negative Mining in Graph Contrastive Learning | [B/AUGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/AUGCL.md) | **N**（暂定） | TNNLS 2024全文、节点级作者机制/结果及固定官方代码已核；代码仅GraphCL图级路径，未运行，节点GCA实现未取得。 |
| P005 | Boosting Graph Contrastive Learning via Adaptive Sampling | [B/AdaS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/AdaS.md) | **N**（暂定） | TNNLS全文、HBNM/DCL/LMCL前序及ProGCL/AUGCL交叉比较已核；作者公开仓库无AdaS代码，PU估计细节与MI下界条件保留疑点。 |
| P006 | Adversarial Graph Contrastive Learning | [B/ArieL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/ArieL.md) | **A**（暂定） | TKDD 2024论文与官方节点分类主要代码路径已核；代码未运行。 |
| P007 | Fusing Balanced and Biased Sampling for Graph Contrastive Learning | [B/B²-Sampling](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/B2_Sampling.md) | **N**（暂定） | 部分已核：正式摘要、作者主页和报告说明；全文公式、同质图实现及完整代码未取得。 |
| P008 | Graph Contrastive Learning with Balanced Hard Negatives and Fine-grained Semantic-aware Positives | [B/BalanceGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/BalanceGCL.md) | **N**（暂定） | AAAI 2026正式论文全文方法已核；图级方法，当前未核作者代码。 |
| P009 | Generating Compressed Counterfactual Hard Negative Samples for Graph Contrastive Learning | [B/CCGC](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/CCGC.md) | **N**（暂定） | 2026正式论文全文与核心公式已核；未取得可核实作者代码。与CGC为不同论文，属于扩展关系。 |
| P010 | Generating Counterfactual Hard Negative Samples for Graph Contrastive Learning | [B/CGC](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/CGC.md) | **N**（暂定） | WWW 2023全文方法与损失已核；作者代码链接未核实现。图级负图，不是节点级负向量。 |
| P011 | Curriculum-guided Dynamic Division Strategy for Graph Contrastive Learning | [B/CGDS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/CGDS.md) | **N**（暂定） | 部分已核：出版社可见摘要、引言和方法预览；完整公式、代码、消融及标签边界待核。 |
| P012 | Self-supervised Graph Representation Based on Contrastive Learning with Curriculum Negative Sampling | [B/ConCur](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/ConCur.md) | **N**（暂定） | 部分已核：出版社摘要、引言和章节预览；完整方法、损失和作者实现未取得。 |
| P013 | Heterogeneous Data Augmentation in Graph Contrastive Learning for Effective Negative Samples | [B/DAENS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/DAENS.md) | **N**（暂定） | 论文摘要/引言与作者主要代码路径已核；代码未运行，出版社全文细节仍有缺口。原线索文件仅为本单篇文档指针。 |
| P014 | Dual-channel Hard Negative Sample Generation for Graph Contrastive Learning | [B/DCGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/DCGCL.md) | **N**（暂定） | 部分已核：正式题录、摘要、引言及方法章节预览；完整公式、代码和实验表未取得。 |
| P015 | Debiased Contrastive Learning | [B/DCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/DCL.md) | **N**（暂定） | NeurIPS 2020原文与固定作者代码已核；跨领域视觉对比学习基础，不是GCL论文。 |
| P016 | Debiased Graph Contrastive Learning Based on Positive and Unlabeled Learning | [B/DGCL-PU](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/DGCL_PU.md) | **N**（暂定） | 2024正式论文核心公式、算法和消融已核；官方代码未确认，标签来源、真实类别数及冻结评价仍有边界。 |
| P017 | Graph Contrastive Learning with Node-Level Accurate Difference | [B/DNGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/DNGCL.md) | **G**（暂定） | Fundamental Research 2025全文核心已核；未取得作者代码。B为主入口，F为重复补充文档。 |
| P018 | Does GCL Need a Large Number of Negative Samples? Enhancing Graph Contrastive Learning with Effective and Efficient Negative Sampling | [B/E2Neg](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/E2Neg.md) | **N**（暂定） | AAAI 2025论文与固定公开代码已静态核查；代码未运行，论文与实现的谱选择、视图构造和读出存在差异。 |
| P019 | False Negative Sample Detection for Graph Contrastive Learning | [B/FD4GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/FD4GCL.md) | **N**（暂定） | 正式英文版与同作者中文正文的核心关系机制已核；完整分母、阈值日程、代码及读出仍有缺口，两个版本不视为逐式相同。 |
| P020 | Boosting Contrastive Self-Supervised Learning with False Negative Cancellation | [B/FNC](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/FNC.md) | **N**（暂定） | WACV 2022原文与固定实现已核；跨领域视觉SSL参考，不是GCL论文。 |
| P021 | Equivalence is All: A Unified View for Self-supervised Graph Learning | [B/GALE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GALE.md) | **R**（暂定） | ICML 2025原文核心及官方节点代码已静态核查；代码未运行，保留结构等价近似和实现边界。 |
| P022 | A Graph Contrastive Learning Algorithm Integrating Graph Transformer | [B/GCL-GT](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GCL_GT.md) | **V**（暂定） | 2026在线论文的框架、损失意图和作者表格部分已核；关键公式、完整实现和严格读出未证。 |
| P023 | Graph Contrastive Learning with Negative Samples Selecting Strategy | [B/GCNSS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GCNSS.md) | **N**（暂定） | Information Sciences 2022原文与作者代码已核；明确使用真实训练标签和类别数，属于半监督边界资产，不符合无标签预训练约束。 |
| P024 | Graph Debiased Contrastive Learning with Joint Representation Clustering | [B/GDCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GDCL.md) | **N**（暂定） | IJCAI 2021论文与公开训练代码已静态核查；公开路径使用真实类别数、标签checkpoint及测试选择，不作为项目合规实现。 |
| P025 | Graph Contrastive Learning with Balanced Negative Sampling | [B/GRAIL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GRAIL.md) | **N**（暂定） | 部分已核：正式摘要/引言/方法预览和公开外围代码；核心选择、完整损失公式及关键代码缺失。 |
| P026 | Towards Expansive and Adaptive Hard Negative Mining: Graph Contrastive Learning via Subspace Preserving | [B/GRAPE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GRAPE.md) | **N**（暂定） | WWW 2024正式论文核心与作者节点代码已核；代码未运行，论文与代码的关系更新及目标路径差异已记录。 |
| P027 | Towards Robust Graph Contrastive Learning | [B/GROC](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GROC.md) | **A**（暂定） | 2021作者预印本全文、算法和节点评价段已核；未核作者实现。 |
| P028 | Simple and Asymmetric Graph Contrastive Learning without Augmentations | [B/GraphACL_NeurIPS2023](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GraphACL_NeurIPS2023.md) | **T**（暂定） | NeurIPS 2023正式论文与官方同配图代码已核；预测任务是主要目标，作为邻近GCL资产，不等同标准节点实例对比。 |
| P029 | Negative Sampling Strategies for Contrastive Self-Supervised Learning of Graph Representations | [B/GraphCL_Hafidi](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GraphCL_Hafidi.md) | **N**（暂定） | Signal Processing 2022作者稿核心及实验已核；未确认作者代码。 |
| P030 | Graph Ranking Contrastive Learning | [B/GraphRank](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GraphRank.md) | **O**（暂定） | arXiv 2310.14525v2核心机制和作者图表已核；正式发表及作者代码未核，不将错误DOI当作正式身份。 |
| P031 | Topology Reorganized Graph Contrastive Learning with Mitigating Semantic Drift | [B/GraphTP](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GraphTP.md) | **N**（暂定） | 作者预印本核心机制和实验已核；正式期刊全文、作者代码及严格冻结读出待核。 |
| P032 | Contrastive Learning with Hard Negative Samples | [B/HBNM](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/HBNM.md) | **N**（暂定） | ICLR 2021原文与作者代码已核；跨领域视觉SSL基础，原论文图实验为图级InfoGraph，不是节点级分类GCL。 |
| P033 | Hierarchically Contrastive Hard Sample Mining for Graph Self-supervised Pre-training | [B/HCHSM](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/HCHSM.md) | **G**（暂定） | TNNLS 2024论文与公开主要训练/判别器代码已静态核查；负对象主要是corrupted views，属于邻近多粒度方法，不等同真实节点负池。 |
| P034 | Adversarial Hard Negative Generation for Complementary Graph Contrastive Learning | [B/HNGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/HNGCL.md) | **N**（暂定） | SDM 2023正式摘要及作者核心代码路径已核；完整论文和作者原始消融未取得，代码未运行。 |
| P035 | Hard Sample Aware Network for Contrastive Deep Graph Clustering | [B/HSAN](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/HSAN.md) | **N**（暂定） | AAAI 2023原文和官方训练/损失代码已核；聚类任务和类别数/评价设置使其成为邻近参考，不是标准冻结线性节点分类底座。 |
| P036 | Improving the Quality of Positive and Negative Samples based on Topological Analysis and Counterfactual Reasoning for Graph Contrastive Learning | [B/HiTCo_GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/HiTCo_GCL.md) | **N**（暂定） | Expert Systems with Applications 2025正式题录/摘要及作者代码关键路径已核；完整论文和消融未取得，多个代码入口不可混为一套方法。 |
| P037 | Identity Mixup for Graph Contrastive Learning | [B/ID_MixGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/ID_MixGCL.md) | **V**（暂定） | arXiv v2核心方法、算法和作者实验已核；正式版逐项差异、作者代码和严格冻结评价待核。 |
| P038 | InfoNCE Is a Free Lunch for Graph Contrastive Learning | [B/IFL_GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/IFL_GCL.md) | **R**（暂定） | SIGIR 2025原文和固定公开代码已静态核查；代码未运行，双向缓存、分块路径与论文目标存在差异。 |
| P039 | Incremental False Negative Detection for Contrastive Learning | [B/IFND](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/IFND.md) | **N**（暂定） | ICLR 2022原文核心已核；跨领域视觉SSL参考，作者代码入口本轮不可访问。 |
| P040 | Revisiting Graph Contrastive Learning on Imbalanced Node Classification | [B/ImGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/ImGCL.md) | **N**（暂定） | AAAI 2023核心论文已核；训练使用真实类别数设定聚类数，不符合项目无真实类别数约束。 |
| P041 | Local Augmentation and Debiasing for Graph Contrastive Learning | [B/LAD](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/LAD.md) | **N**（暂定） | 部分已核：正式摘要、引言和方法入口；完整公式、作者代码、分母及评价协议未取得。 |
| P042 | Layer-wise Contrastive Network for Unsupervised Graph Representation Learning | [E/LCN](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/LCN.md) | **V**（暂定） | Neurocomputing 2026正式全文、作者普通/Wide训练和读出代码已静态核查，未运行；E为主入口，B/F为补充实现和负样本分析。 |
| P043 | Seeking False Hard Negatives for Graph Contrastive Learning | [B/LocWGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/LocWGCL.md) | **N**（暂定） | 部分已核：原文题录/摘要及作者后续论文对局部机制的重述；2024原文全文、源码和精确损失未取得。 |
| P044 | Debiased Graph Contrastive Learning with Knowledge of Model Discrepancy | [B/MDGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/MDGCL.md) | **N**（暂定） | 匿名公开稿核心机制与代数边界已核；稿件标注under review，发表状态、作者实现和最终版本未确认。 |
| P045 | Generating Hard Negatives via Multi-sample Mixing for Contrastive Learning | [B/M_Mix](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/M_Mix.md) | **N**（暂定） | KDD 2022原文核心与作者node路径已静态核查；代码未运行，论文与公开节点实现的训练组织存在差异。 |
| P046 | Node Classification in Complex Networks Based on Multi-view Debiased Contrastive Learning | [B/NDSCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/NDSCL.md) | **N**（暂定） | 2024正式全文方法已核；半监督训练显式使用真实标签，不符合项目无标签预训练约束。 |
| P047 | Negative Metric Learning for Graphs | [B/NML_GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/NML_GCL.md) | **N**（暂定） | IJCAI 2025正式论文核心、算法与消融已核；作者代码、输入权梯度和补充超参待核。 |
| P048 | Negative Relational Smoothing for Graph Contrastive Learning | [B/NeRS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/NeRS.md) | **R**（暂定） | Pattern Recognition 2026作者全文核心机制、算法和消融已核；源码、融合系数更新及严格评价待核。 |
| P049 | From Overfitting to Robustness: Quantity, Quality, and Variety Oriented Negative Sample Selection in Graph Contrastive Learning | [B/NegAmplify](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/NegAmplify.md) | **N**（暂定） | Applied Soft Computing 2025原文核心与固定公开训练代码已静态核查；代码未运行，论文与代码的分层区间/日程不同。 |
| P050 | Enhancing Contrastive Learning on Graphs with Node Similarity | [B/Node_Similarity](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/Node_Similarity.md) | **R**（暂定） | KDD 2024正式题录、早期预印本核心及作者官方代码已核；正式ACM全文版本差异和严格测试隔离待核。 |
| P051 | Progressive Hard Negative Masking: From Global Uniformity to Local Tolerance | [B/PHASES](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/PHASES.md) | **N**（暂定） | TKDE 2023作者预印本核心公式、算法和实验已核；正式版全文和作者代码未取得，预印本梯度推导有待保留的代数疑点。 |
| P052 | Positive Mining in Graph Contrastive Learning | [B/PMGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/PMGCL.md) | **R**（暂定） | 正式2026版本的题录/算法图已核；完整目标主要来自对应关系尚未确认的匿名审稿稿，正式全文和作者代码未取得。 |
| P053 | Probing Negative Sampling for Contrastive Learning to Learn Graph Representations | [B/PNS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/PNS.md) | **N**（暂定） | ECML PKDD 2021公开会议稿核心算法和实验已核；正式章节全文及作者代码未取得，DPP核的合法构造/实现仍有疑点。B为唯一主入口。 |
| P054 | ProGCL: Rethinking Hard Negative Mining in Graph Contrastive Learning | [B/ProGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/ProGCL.md) | **N**（暂定） | ICML 2022核心论文和固定作者主代码路径已静态核查；代码未运行，论文mix公式与代码分数混合实现不同。 |
| P055 | An Empirical Study of Graph Contrastive Learning | [B/PyGCL_Negative_Benchmark](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/PyGCL_Negative_Benchmark.md) | **O**（暂定） | NeurIPS Datasets and Benchmarks 2021正文、补充材料及相关代码已核；基准证据，不是新GCL算法。 |
| P056 | Unsupervised Structure-Adaptive Graph Contrastive Learning | [B/SAGCL_Zhao](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/SAGCL_Zhao.md) | **N**（暂定） | TNNLS 2024论文核心公式和算法已核；作者代码未确认，真实类别数独立性及评价协议待核。 |
| P057 | Smoothed Graph Contrastive Learning via Seamless Proximity Integration | [B/SGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/SGCL.md) | **R**（暂定） | LoG 2024正式题录、作者v2核心机制和固定代码已核；代码未运行，论文与实现的相似度、掩码和损失形式存在差异。 |
| P058 | Single-View Graph Contrastive Learning with Soft Neighborhood Awareness | [B/SIGNA](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/SIGNA.md) | **R**（暂定） | AAAI 2025正式论文与固定作者代码主路径已静态核查；代码未运行。 |
| P059 | Similarity-Preserving Adversarial Graph Contrastive Learning | [B/SP_AGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/SP_AGCL.md) | **A**（暂定） | KDD 2023论文公式与官方节点级代码已静态核查；代码未运行。 |
| P060 | Simple Unsupervised Graph Representation Learning | [B/SUGRL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/SUGRL.md) | **R**（暂定） | AAAI 2022论文核心、作者小图主训练/模型/读出代码已核；代码未运行，代码路径与论文公式及评价设置有差异。 |
| P061 | Uncertainty-guided Graph Contrastive Learning from a Unified Perspective | [F/UGCL_IJCAI2025](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/UGCL_IJCAI2025.md) | **N**（暂定） | IJCAI 2025正式全文与公式已核；未找到作者代码；K-means簇数及U_ij公式/文字存在不一致，F为主入口，B为补充。 |
| P062 | Graph Contrastive Learning via Weisfeiler-Leman Dual-View Sampling | [B/WLGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/WLGCL.md) | **R**（暂定） | 作者可读稿和固定代码已静态核查；正式最终版本未确认，代码中正负索引、负池和类别数输入仍有疑点。 |
| P063 | Graph Communal Contrastive Learning | [B/gCooL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/gCooL.md) | **G**（暂定） | WWW 2022论文及固定作者代码已核；代码未运行。B为W005主入口、E为补充。注意B/E单篇文档当前标题写法不准确，索引采用正式题名。 |
| P064 | Learning from Feature and Global Topology: Adaptive Multi-View Parallel Graph Contrastive Learning | [E/AMPGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/AMPGCL.md) | **V**（暂定） | 2024正式全文核心公式、消融及固定作者代码已静态核查，未运行；代码分母、辅助MSE广播和评价流程与论文描述存在差异。 |
| P065 | Attribute and Structure Preserving Graph Contrastive Learning | [E/ASP_2023](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/ASP_2023.md) | **V**（暂定） | AAAI 2023正式全文、作者代码和主要消融已核，未运行；论文图类型选择和实际读出/随机性细节需保留边界。 |
| P066 | Unifying Attribute and Structure Preservation for Enhanced Graph Contrastive Learning | [E/ASP_adaptive](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/ASP_adaptive.md) | **V**（暂定） | 2025正式文本镜像主文及固定作者主要代码已核；未重新取得出版社PDF精确图像和完整消融，公开评价脚本存在语法问题，未运行。 |
| P067 | Towards Alignment-Uniformity Aware Representation in Graph Contrastive Learning | [E/AUAR](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/AUAR.md) | **V**（暂定） | WSDM 2024主文、核心公式和作者实验已核；补充材料及可确认作者实现未取得，聚类数和目标细节边界见单篇文档。 |
| P068 | A New Probabilistic Perspective on Attention-Based Multiple Instance Learning for Whole Slide Images | [E/Bayes_MIL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/Bayes_MIL.md) | **X**（暂定） | ICLR 2023正式全文核心公式和消融已核；代码未核，不能把图节点群体直接等同于图像patch bag。 |
| P069 | Community-Driven Contrastive Learning: Enhancing Global Representation in Graph Neural Networks | [E/CAG](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CAG.md) | **G**（暂定） | IEEE正式摘要与引言级信息已核；全文公式、损失对象、完整实验和作者代码未取得。 |
| P070 | A Community-Aware Graph Contrastive Learning Model for Social Bot Detection | [E/CAGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CAGCL.md) | **G**（暂定） | CIKM 2025正式目录摘要及作者代码静态核查；全文未取得、代码未运行；任务为有监督社交机器人检测，类别数边界需保留。 |
| P071 | Strategy-Architecture Synergy: A Multi-View Graph Contrastive Paradigm for Consistent Representations | [E/CAMEL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CAMEL.md) | **V**（暂定） | IJCAI 2025主文核心公式、Fig.4和Table 1已核；附录、作者代码及最终融合/冻结读出细节未取得，主文任务为半监督节点分类。 |
| P072 | An Efficient Community-Aware Pre-training Method for Graph Neural Networks | [E/CAP](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CAP.md) | **G**（暂定） | 作者预印本全文核心机制、算法和消融已核；最终发表版与预印本差异及作者代码未核；下游为监督微调而非严格冻结线性评价。 |
| P073 | Cross-level Graph Contrastive Learning for Community Value Prediction | [E/CCCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CCCL.md) | **G**（暂定） | 正式出版摘要、引言和方法章节概述已核；完整公式、算法和作者代码未取得；下游是社区级价值预测，不是节点分类。 |
| P074 | Contrastive Disentangled Learning on Graph for Node Classification | [E/CDLG](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CDLG.md) | **V**（暂定） | arXiv v1核心方法、作者实验和固定代码已静态核查，未运行；正式出版社PDF未单独取得，公开代码的通道负项累加与论文目标存在差异。 |
| P075 | Contrastive Cross-scale Graph Knowledge Synergy | [E/CGKS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CGKS.md) | **G**（暂定） | KDD 2023正式摘要及作者/机构页面已核；全文、具体损失、任务单位和作者实现未取得。 |
| P076 | CL-GCL（ICML 2026，PMLR 306:73611–73630；现有单篇文档未给出可核实的完整正式题名） | [E/CL_GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CL_GCL.md) | **G**（暂定） | 正式发表摘要已核；公开同名代码静态检查但未确认其为作者最终实现，论文全文和作者实验未取得，不能把代码行为反推为论文事实。 |
| P077 | A Contrastive Learning Strategy for Optimizing Node Non-alignment in Dynamic Community Detection | [E/CL_OND](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CL_OND.md) | **G**（暂定） | Neurocomputing 2025正式全文公式和主要消融已核；未找到可确认作者代码；动态社区检测、类别数和冻结线性评价边界不符合普通静态图设置。 |
| P078 | CSGCL（IJCAI 2023；arXiv:2305.04658） | [E/CSGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CSGCL.md) | **G**（暂定） | 固定作者训练、损失和评价代码已静态核查，未运行；本轮未重新取得论文正文和消融，不使用旧历史报告中的相关结论。 |
| P079 | Graph Contrastive Learning with Cohesive Subgraph Awareness | [E/CTAug](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CTAug.md) | **A**（暂定） | WWW 2024作者稿全文及固定节点代码已核，未运行；公开GRACE路径存在uniform采样绕过凝聚权重的实现差异，评价有测试选择边界。 |
| P080 | An Enhanced Community Detection Algorithm Based on Contrastive Learning | [E/Community_CL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/Community_CL.md) | **G**（暂定） | Entropy 2023正式全文核心公式、算法和实验已核；作者代码未取得；社区头维度使用真实类别数，任务为社区检测。 |
| P081 | CueGCL: Cluster-aware Personalized Self-Training for Unsupervised Graph Contrastive Learning（v2；v1题名不同） | [E/CueGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CueGCL.md) | **R**（暂定） | 仅核arXiv v1/v2元数据、v2架构图及部分二手机制说明；v2全文和作者代码未取得，不能把未核公式写成作者原式。 |
| P082 | Dynamic Neighborhood Modeling via Node-Subgraph Contrastive Learning for Graph-Based Fraud Detection | [E/DCL_GFD](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/DCL_GFD.md) | **G**（暂定） | AAAI 2025正式全文公式和实验已核；未找到可确认作者代码；属于部分监督欺诈检测，不是无监督节点级GCL。 |
| P083 | Dual influenced community strength-boosted multi-scale graph contrastive learning | [F/DCMSL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/DCMSL.md) | **G**（暂定） | 出版社预览和固定作者主训练/损失/评价代码已核；全文公式和作者数值消融未取得；F为W005主入口，E为补充。 |
| P084 | Disentangled Contrastive Learning on Graphs（图级方法） | [E/DGCL_graph](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/DGCL_graph.md) | **V**（暂定） | NeurIPS 2021正式全文和作者消融已核；未找到可确认作者实现；负对象是其他图实例，不能计为节点级负样本方法。 |
| P085 | When decoupled GCN meets group discrimination: A special graph contrastive learning framework | [E/DGD](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/DGD.md) | **T**（暂定） | 出版社摘要、引言和方法章节结构片段已核；完整公式、实验表和作者代码未取得；摘要中的负组不能擅自解释为其他真实节点负样本。 |
| P086 | DKGCCL（AAAI 2026，DOI 10.1609/aaai.v40i17.38476） | [E/DKGCCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/DKGCCL.md) | **G**（暂定） | AAAI 2026论文、扩展附录和同配图作者代码已静态核查，未运行；没有传统节点实例对比目标，社区数量/测试选择边界见单篇文档。 |
| P087 | Effective multi-scale graph contrastive learning via dual-perspective clustering and adaptive contrast | [E/DPCAC](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/DPCAC.md) | **G**（暂定） | 出版社预览和固定作者节点分类代码已核；全文方法与作者消融未取得；聚类分配、损失和读出需以单篇文档的部分核查边界为准，E为主入口。 |
| P088 | Fuzzy Contrastive Graph Learning for Overlapping Community Detection | [E/FCGL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/FCGL.md) | **G**（暂定） | 正式摘要、引言和框架片段已核；全文公式、完整实验和作者代码未取得；任务为重叠社区检测。 |
| P089 | A Fused Gromov-Wasserstein Approach to Subgraph Contrastive Learning | [E/FOSSIL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/FOSSIL.md) | **G**（暂定） | TMLR 2025正式全文核心及固定作者代码已静态核查，未运行；论文与代码的OT、融合门控和更新路径存在差异。 |
| P090 | Semantic Enhancement in Graph Contrastive Learning by Combining Topology and Features | [E/GCLPS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/GCLPS.md) | **R**（暂定） | 出版社摘要和方法片段已核；完整公式、损失分母、作者代码及冻结读出未取得。 |
| P091 | Empowering Graph Contrastive Learning with Consolidated Community and Subgraph Essentials | [E/GCL_CCSE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/GCL_CCSE.md) | **G**（暂定） | 官方会议目录、作者主页及二手摘要级描述已核；IEEE全文、公式和可确认作者代码未取得，不能确定实际正负对象。 |
| P092 | Rethinking and Scaling Up Graph Contrastive Learning: An Extremely Efficient Approach with Group Discrimination | [E/GGD](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/GGD.md) | **T**（暂定） | NeurIPS 2022正式全文和作者官方代码已静态核查，未运行；负对象是腐化样本，不是其他真实节点表示。 |
| P093 | Global and local perspective adaptive collaborative optimisation for graph contrastive learning | [E/GLPACO](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/GLPACO.md) | **V**（暂定） | 出版社摘要与元数据已核；正文、损失公式、负样本池、真实类别数边界和作者代码未取得。 |
| P094 | Generative Subgraph Contrast for Self-Supervised Graph Representation Learning | [E/GSC](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/GSC.md) | **G**（暂定） | ECCV 2022正式全文和固定作者转导代码已静态核查，未运行；负对象是子图而非传统全图真实节点实例负样本。 |
| P095 | Community-aware Multi-granularity Contrastive Learning for Graph Anomaly Detection | [E/GraphAD_CMCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/GraphAD_CMCL.md) | **G**（暂定） | 正式摘要、Highlights、引言及方法章节结构已核；完整损失公式、附录和作者代码未取得；任务为图异常检测。 |
| P096 | Heterogeneity-Aware Hypergraph Contrastive Learning for Robust Representation Learning | [E/H2CL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/H2CL.md) | **G**（暂定） | ICML 2026正式摘要及固定作者代码关键路径已核；完整论文公式、理论和作者消融未取得；超图任务，不等同普通图。 |
| P097 | Improving Graph Representation with Hierarchical Contrastive Learning | [E/HCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/HCL.md) | **G**（暂定） | ISWC 2022正式全文和作者消融已核；未找到可确认作者代码；腐化节点/摘要负对象不同于传统真实节点实例负样本。 |
| P098 | Augmentation-Free Cross-Granularity Graph Contrastive Learning With Hierarchical Pooling | [E/HPoolGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/HPoolGCL.md) | **G**（暂定） | 正式全文和公开训练/损失/读出代码已核；公开实现缺失自定义池化文件，评分梯度与论文实现对应关系未确认。 |
| P099 | HomoGCL（KDD 2023；arXiv:2306.09614） | [E/HomoGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/HomoGCL.md) | **R**（暂定） | 论文核心机制、固定作者节点代码及主要结果已核，未运行；实际负样本排除邻居，不能称完整保留原始GRACE负样本集合。 |
| P100 | Improving Graph Contrastive Learning with Community Structure | [E/IGCL_CS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/IGCL_CS.md) | **G**（暂定） | UAI 2025正式论文和中型同配图作者代码路径已核，未运行；无传统其他真实节点实例负样本，代码存在EMA方向、损失广播和评价边界问题。 |
| P101 | Beyond Localized Graph Neural Networks: An Attributed Motif Regularization Framework | [E/InfoMotif](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/InfoMotif.md) | **G**（暂定） | KAIS 2022期刊全文及ICDM 2020作者代码已静态核查；属于半监督节点分类，使用真实类别数和腐化负对象，不是无监督节点实例GCL。 |
| P102 | Multi-Scale Self-Supervised Graph Contrastive Learning With Injective Node Augmentation | [E/Injective_MultiScale_GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/Injective_MultiScale_GCL.md) | **G**（暂定） | IEEE正式摘要级证据；全文、精确目标、负样本池和作者代码未取得；E为主入口，F/MS_CIA.md为同论文补充记录。 |
| P103 | Local Structure-aware Graph Contrastive Representation Learning | [E/LS_GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/LS_GCL.md) | **G**（暂定） | arXiv v1全文和作者消融已核；正式出版全文及作者代码未取得，margin目标方向和冻结读出仍有疑点。 |
| P104 | Multi-Scale Sub-graph View Generation and Siamese Contrastive Learning for Graph Representations | [E/M3SGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/M3SGCL.md) | **G**（暂定） | 正式题录、摘要、Highlights和部分章节片段已核；全文公式、完整实验表和作者代码未取得，实际负样本单位不明。 |
| P105 | Multi-topology contrastive graph representation learning | [E/MCGRL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MCGRL.md) | **V**（暂定） | 2026正式全文核心公式和作者实验已核；未找到可确认作者代码；预训练聚类使用真实类别数，读出融合细节待核。 |
| P106 | Community-Enhanced Contrastive Siamese Networks for Graph Representation Learning | [E/MEDC](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MEDC.md) | **G**（暂定） | Springer正式摘要和参考文献表已核；章节正文、完整公式和作者代码未取得。 |
| P107 | Multi-view Graph Disentanglement via Joint Contrastive Optimization | [E/MGDRL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MGDRL.md) | **V**（暂定） | ICLR 2026匿名审稿稿的主要方法、损失和实验设置已核；未找到作者代码，稿件状态非正式接收版本，子图关系定义有待澄清。 |
| P108 | Multi-level graph contrastive learning | [E/MLGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MLGCL.md) | **V**（暂定） | arXiv v1全文及期刊正式题录/摘要已核；未找到可确认作者代码；保留真实节点负样本，图级负对象另为腐化图。 |
| P109 | Multi-Scale Subgraph Contrastive Learning | [E/MSSGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MSSGCL.md) | **G**（暂定） | IJCAI 2023正式全文和作者实验已核；未找到可确认作者代码；是图级表示学习，不是节点级直接方法。 |
| P110 | Multi-scale tree-guided contrastive learning for structure-aware graph representation | [E/MTGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MTGCL.md) | **G**（暂定） | 2026正式全文核心公式和作者实验已核；未找到可确认作者代码；论文保留真实节点负样本，但局部树边定义和最终读出细节仍有缺口。 |
| P111 | Multi-View Contrastive Learning for Heterophilic Graphs via Information Reconstruction | [E/MUSE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MUSE.md) | **V**（暂定） | arXiv v1全文核心公式和作者实验已核；正式ACM版本差异及作者代码未核；主要研究异配图，不能直接外推同配图优势。 |
| P112 | Joint Learning of Hierarchical Community Structure and Node Representations | [E/Mazi](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/Mazi.md) | **G**（暂定） | ECML-PKDD 2022正式全文、算法和作者实验已核；未找到可确认作者实现；不是GCL，且不使用属性特征。 |
| P113 | Self-Supervised Node Representation Learning via Node-to-Neighbourhood Alignment（TPAMI 2024；前身CVPR 2022） | [E/N2N](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/N2N.md) | **G**（暂定） | 会议/期刊论文核心及公开旧URL代码已核；未取得期刊完整复现代码；公开实现用真实类别数确定预训练输出维度，不符合无类别数约束。 |
| P114 | Neighbor Contrastive Learning on Learnable Graph Augmentation | [E/NCLA](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/NCLA.md) | **R**（暂定） | AAAI 2023正式全文、固定作者代码和主要消融已核，未运行；邻居仍在分母但转为正关系，故原始实例负关系并非完整不变。 |
| P115 | Subgraph Adaptive Structure-Aware Graph Contrastive Learning | [E/PASCAL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/PASCAL.md) | **G**（暂定） | 2022正式全文和作者实验已核；未找到可确认作者代码；论文明确保留其他真实节点负样本，实际冻结和选参协议待核。 |
| P116 | Contrasting Quadratic Assignments for Set-Based Representation Learning | [E/QARe](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/QARe.md) | **X**（暂定） | ECCV 2022正式全文和SimCLR作者代码路径已静态核查，未运行；跨领域视觉参考，不能作为GCL实证。 |
| P117 | Graph Contrastive Learning Reimagined: Exploring Universality | [E/ROSEN](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/ROSEN.md) | **G**（暂定） | WWW 2024正式全文、核心公式和消融已核；未找到可确认作者代码；作者搜索局部块数时使用真实类别数上界，实例对比目标也被局部关系改变。 |
| P118 | Eliciting Structural and Semantic Global Knowledge in Unsupervised Graph Contrastive Learning | [E/S3_CL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/S3_CL.md) | **G**（暂定） | AAAI 2023正式全文和作者公开代码已核；未运行；公开main脚本未实现论文完整DPMM、多尺度和负样本筛选路径。 |
| P119 | Subgraph-Aligned Multi-View Contrastive Learning for Graph Anomaly Detection | [E/SAMCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/SAMCL.md) | **G**（暂定） | TNNLS 2025摘要及论文链接代码静态检查已核；全文公式和消融未取得；重建任务与子图负对象均不同于普通节点实例GCL。 |
| P120 | Simultaneously local and global contrastive learning of graph representations | [E/SLGGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/SLGGCL.md) | **G**（暂定） | 出版社摘要、Highlights、引言及章节摘要已核；完整公式、实验表和作者代码未取得。 |
| P121 | 基于样本语义匹配的解耦图对比学习方法 | [E/SMDGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/SMDGCL.md) | **V**（暂定） | 《软件学报》2026正式全文和主要消融已核；未找到可确认作者代码；部分真实节点关系由负样本转为正样本，不等于保留原始实例负关系不变。 |
| P122 | Revisiting Positive Samples in Graph Contrastive Learning: From the Perspective of Message Passing | [E/SPGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/SPGCL.md) | **R**（暂定） | ICML 2026正式全文和作者同配图代码已静态核查，未运行；公开仓库仍标记核心实现待发布，代码评价协议与论文附录有差异。 |
| P123 | Contrastive Graph Clustering with Structure-Robust Learning and Stable Prototype Guidance | [E/SR_SPG](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/SR_SPG.md) | **V**（暂定） | 出版社预览、PubMed摘要和机构介绍已核；完整公式、更新日程、消融和作者代码未取得。 |
| P124 | Sub-graph Contrast for Scalable Self-Supervised Graph Representation Learning | [E/SUBG_CON](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/SUBG_CON.md) | **G**（暂定） | ICDM 2020正式论文和固定Planetoid作者代码已静态核查，未运行；负对象是子图摘要，不是传统全图真实节点实例负样本。E为主入口，F为补充。 |
| P125 | Structural Commonsense Driven Graph Contrastive Learning | [E/Str_GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/Str_GCL.md) | **V**（暂定） | WWW 2025正式全文、作者消融和固定代码已静态核查，未运行；E为主入口，F补充代码分析；统计匹配不等于逐节点对应。 |
| P126 | Substituting propagation with structural compression in training graph contrastive learning | [E/StructComp](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/StructComp.md) | **G**（暂定） | ICLR 2024正式全文和固定GRACE代码已静态核查，未运行；训练阶段不保留传统真实节点实例负样本池。 |
| P127 | I'm Me, We're Us, and I'm Us: Tri-directional Contrastive Learning on Hypergraphs | [E/TriCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/TriCL.md) | **G**（暂定） | AAAI 2023正式全文、作者主训练/编码/损失/冻结评价代码已静态核查，未运行；原生超图任务，不能直接等同普通图。 |
| P128 | Node-Level Adaptive Spectral Fusion for Graph Contrastive Learning | [F/ASPECT](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/ASPECT.md) | **V**（暂定） | arXiv v2正式预印本核心公式、作者表格和附录已核；未取得官方源码，实际门控梯度、采样和实现路径未验证。 |
| P129 | An Adaptive Subgraph Contrastive Learning Toward Tackling Topological Bias | [F/AdaGCL_Plus](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/AdaGCL_Plus.md) | **A**（暂定） | TPAMI 2025正式摘要及作者SAINT/Cluster-GCN代码已核；完整正文未取得；公开代码使用真实标签和分类CE，属于监督节点分类实现，不是无监督预训练。 |
| P130 | Architecture Matters: Uncovering Implicit Mechanisms in Graph Contrastive Learning | [F/Architecture_Matters](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/Architecture_Matters.md) | **O**（暂定） | NeurIPS 2023正式全文、GRACE核心代码/配置/评价已静态核查；未运行；真实类别数初始化和不同消融配置边界保留。属于机制分析资产，不是新GCL算法。 |
| P131 | Automated Self-Supervised Learning for Graphs | [F/AutoSSL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/AutoSSL.md) | **T**（暂定） | ICLR 2022正式全文和固定作者代码已静态核查；未运行；任务池包含腐化负、伪标签和关系预测，不是完整节点身份InfoNCE框架。 |
| P132 | Coarse-to-Fine Contrastive Learning on Graphs | [F/C2F](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/C2F.md) | **R**（暂定） | 作者稿核心框架、算法和消融已核；正式出版全文、代码、Eq.12方向及实际梯度未核；F为主入口，B为共享引用。 |
| P133 | Cluster-Guided and Weight-Decorrelated Contrastive Network for Graph Clustering | [F/CGWD_KBS2026](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/CGWD_KBS2026.md) | **X**（暂定） | 出版社摘要/方法片段及作者代码静态核查；未运行；K按真实类别数预设，公开代码高置信节点索引存在静态问题，且没有传统节点实例负池。 |
| P134 | Graph Contrastive Learning with Orthogonal Continuous Augmentation and Information Balance | [F/COIN](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/COIN.md) | **V**（暂定） | 正式全文核心和公开代码部分路径已核；代码缺文件、更新路径与论文目标有明显差异，且评价存在test-selection，不称复现或合规实现。 |
| P135 | Graph contrastive learning with multiple information fusion | [F/C_AFGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/C_AFGCL.md) | **V**（暂定） | 出版社摘要、引言、框架和实验设置片段已核；完整公式、算法、作者代码和数值表未取得。 |
| P136 | CaliGCL: Calibrated Graph Contrastive Learning via Partitioned Similarity and Consistency Discrimination | [F/CaliGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/CaliGCL.md) | **R**（暂定） | NeurIPS 2025正式全文核心公式、实验和消融已核；作者代码ZIP无法检查，公式歧义和实际实现待核；F为主入口，B为共享引用。 |
| P137 | Calibrating and Improving Graph Contrastive Learning | [F/Contrast_Reg](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/Contrast_Reg.md) | **O**（暂定） | TMLR正式全文、核心公式和作者消融已核；未取得可确认官方实现；标签仅用于作者事后校准/同类诊断，不作为本项目训练信号。 |
| P138 | Feedback Control for Multi-Objective Graph Self-Supervision | [F/ControlG](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/ControlG.md) | **T**（暂定） | ICML 2026作者稿全文及消融已核；正式最终版逐项差异和代码未核；任务池包含预测、重建和腐化负，不是传统节点身份负GCL。 |
| P139 | Multi-Task Curriculum Graph Contrastive Learning with Clustering Entropy Guidance | [F/CurGL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/CurGL.md) | **T**（暂定） | IJCAI 2025正式全文核心公式和实验已核；未找到可确认作者实现；聚类任务不再保留传统节点实例负，K选择及读出边界待核。 |
| P140 | Dual Contrastive Learning Network for Graph Clustering | [F/DCLN](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/DCLN.md) | **T**（暂定） | 正式题录/摘要及作者公开代码模型、训练和评价路径已核；完整正文未取得，代码未运行；不把代码细节冒充论文逐式结论。 |
| P141 | Deep Graph Infomax | [F/DGI](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/DGI.md) | **G**（暂定） | ICLR 2019正式全文和作者模型、readout、判别器、训练及Logistic Regression代码已核；不是其他真实节点embedding负样本的节点实例InfoNCE。 |
| P142 | Deep Graph Structural Infomax | [F/DGSI](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/DGSI.md) | **G**（暂定） | AAAI 2023正式全文已核；未取得可核查作者训练代码；负对象及结构任务不同于传统节点实例负样本。 |
| P143 | Self-Supervised Graph Neural Networks via Diverse and Interactive Message Passing | [F/DIMP](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/DIMP.md) | **V**（暂定） | AAAI 2022正式全文和公开实现部分路径已核；未确认仓库为作者最终发布版本，未运行。 |
| P144 | Directed Graph Contrastive Learning | [F/DiGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/DiGCL.md) | **A**（暂定） | NeurIPS 2021正式全文及作者训练、评价代码已静态核查；未运行；有向图方法，论文与默认代码的负池设置存在差异。 |
| P145 | Efficient and Expressive Contrastive Learning on Graph Neural Networks | [F/E2GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/E2GCL.md) | **N**（暂定） | ICDE 2024正式全文、算法和作者消融已核；补充技术报告和可确认作者实现未取得；实际负池是否为全节点或代表集合仍有缺口。 |
| P146 | Graph Contrastive Learning with Fusion Assumption | [F/FB_GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/FB_GCL.md) | **V**（暂定） | IEEE TMM 2025接受稿核心机制、作者消融和two_fusion_loss主代码已核；其他入口未全面审计；非传统完整节点身份InfoNCE底座。 |
| P147 | Graph Contrastive Learning with Adaptive Graph Augmentation and Topology-Feature-Level Homophily | [F/GCL_GATH](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GCL_GATH.md) | **R**（暂定） | Springer正式摘要、图示和算法预览已核；作者仓库只见ZIP且未检查，完整公式、负池、类别数和冻结读出未核。 |
| P148 | Graph Contrastive Learning with Low-Rank Regularization and Low-Rank Attention for Noisy Node Classification | [F/GCL_LRR](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GCL_LRR.md) | **V**（暂定） | arXiv v2和固定公开代码差异已核；UAI 2026正式全文未取得，旧稿作者与正式题录不同，联合实现和类别数边界待核。 |
| P149 | Learning Representations by Graphical Mutual Information Estimation and Maximization | [F/GMI](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GMI.md) | **G**（暂定） | TPAMI 2023正式全文和GMI-mean作者代码主路径已核；未确认代码包含期刊扩展GMI++完整实现，且含结构重构，不是标准节点身份InfoNCE。 |
| P150 | Universal Graph Self-Contrastive Learning | [F/GRASS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GRASS.md) | **R**（暂定） | IJCAI 2025正式全文、理论、实验及作者代码已静态核查；未运行；公开代码训练/读出与论文存在明显差异。 |
| P151 | GNN-Transformer Cooperative Architecture for Trustworthy Graph Contrastive Learning | [F/GTCA](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GTCA.md) | **R**（暂定） | AAAI 2025正式全文、固定作者代码和主要消融已核；未运行；交集关系离散选择不直接求导，最终采用加权冻结读出。 |
| P152 | Toward Graph Self-Supervised Learning With Contrastive Adjusted Zooming | [F/G_Zoom](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/G_Zoom.md) | **G**（暂定） | TNNLS 2024正式全文、算法和作者消融已核；未找到可确认作者官方代码；只有micro任务保留真实节点负样本，meso/macro使用腐化目标。 |
| P153 | Gradient Graph Contrastive Learning | [F/GradGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GradGCL.md) | **T**（暂定） | ICDE 2024正式全文和节点消融已核；未找到可确认作者实现，梯度符号、正项索引和二阶梯度路径待核。 |
| P154 | Efficient Contrastive Learning for Fast and Accurate Inference on Graphs | [F/GraphECL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GraphECL.md) | **V**（暂定） | ICML 2024正式全文、同配图主代码和主要消融已核；未运行；采样分支与论文目标的等价性待核，F为主入口。 |
| P155 | Self-supervised Graph-level Representation Learning with Local and Global Structure | [F/GraphLoG](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GraphLoG.md) | **G**（暂定） | ICML 2021正式全文和作者预训练/局部目标/层次原型/在线EM代码已静态核查；未运行；图级表示学习，不是单图节点级GCL。 |
| P156 | Exploring Correlations of Self-Supervised Tasks for Graphs | [F/GraphTCM](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GraphTCM.md) | **T**（暂定） | ICML 2024作者稿核心和公开代码已静态核查；未运行；包含重建、预测、DGI和子图任务，非直接合规节点身份负GCL；作者名在PMLR与稿件间有版本差异。 |
| P157 | Homophilic-aware Graph Contrastive Learning | [F/HAGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/HAGCL.md) | **V**（暂定） | 出版社摘要/预览和固定作者转导代码已核；正式全文及作者主表未取得；默认高阶边添加未执行，属性恢复项未进入主编码器损失。 |
| P158 | Hardness-Aware Bilevel-Inspired Contrastive Graph Clustering | [F/HALO_IJAR2026](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/HALO_IJAR2026.md) | **X**（暂定） | 出版社摘要/Highlights和作者代码静态核查；未运行；代码快照早于期刊发表，K按数据集类别数预设，属于聚类任务。 |
| P159 | High-order Deep Multiplex Infomax | [F/HDMI](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/HDMI.md) | **G**（暂定） | WWW 2021正式全文及作者模型、判别器、训练和评价代码已静态核查；未运行；负对象主要来自corruption，不是其他真实节点身份负样本。 |
| P160 | Advance Self-Supervised Learning in Heterogeneous Graph-Level Representation | [F/HeGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/HeGCL.md) | **X**（暂定） | 正式题录/摘要和作者ACM/Molecule代码路径已核；完整正式论文正文未取得，未运行；异构图邻近方法。 |
| P161 | Multi-Modal Graph Contrastive Learning via Learnable Hypergraph Views | [F/HyperGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/HyperGCL.md) | **X**（暂定） | arXiv 2025完整预印本已核；总目标含真实标签交叉熵，不符合严格无监督预训练约束；作者代码未取得。 |
| P162 | Interdependence-Adaptive Mutual Information Maximization for Graph Contrastive Learning | [F/IDEAL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/IDEAL.md) | **V**（暂定） | 正式题录/摘要和作者公开主转导代码已核；完整正式论文公式、数值消融及PPI入口未取得，代码未运行。 |
| P163 | Can Contrastive Learning Avoid Shortcut Solutions? | [F/IFM](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/IFM.md) | **X**（暂定） | NeurIPS 2021正式全文和MoCo核心实现已核；未运行；跨领域资产，不是GCL论文，公开脚本存在可运行性问题。 |
| P164 | Unsupervised and Semi-supervised Graph-Level Representation Learning via Mutual Information Maximization | [F/InfoGraph](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/InfoGraph.md) | **G**（暂定） | ICLR 2020正式全文和作者代码无监督模型、local-global损失及图级读出已核；不是单图节点分类方法。 |
| P165 | Localized Contrastive Learning on Graphs | [F/Local_GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/Local_GCL.md) | **G**（暂定） | arXiv v1完整论文核心公式和实验已核；未取得正式发表确认及可核作者代码，局部目标的实际实现和评估待核。 |
| P166 | Beyond Homophily: Graph Contrastive Learning with Macro-Micro Message Passing | [F/M3P_GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/M3P_GCL.md) | **G**（暂定） | AAAI 2025正式全文和公开训练/模型代码已静态核查；未运行；使用真实标签计算edge homophily并选择view role，不符合无标签预训练约束。 |
| P167 | Multi-Semantic Aware Self-Supervised Learning for Multi-Label Node Classification | [F/MASS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MASS.md) | **X**（暂定） | IJCAI 2026正式全文和固定作者核心代码已核；未运行；多标签任务、非线性probe、语义原型与代码KL实现差异使其不是直接合规基线。 |
| P168 | Graph Contrastive Learning Framework with Multiple Graph Diffusion Methods | [F/MDGCL_MULTIPLE_DIFFUSION](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MDGCL_MULTIPLE_DIFFUSION.md) | **V**（暂定） | Neural Processing Letters 2024正式全文和消融已核；未找到可确认作者代码；无监督、真实节点负样本和冻结LR有论文证据；与B分支另一篇MDGCL不是同一论文。 |
| P169 | Multi-Scale Contrastive Siamese Networks for Self-Supervised Graph Representation Learning | [F/MERIT](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MERIT.md) | **G**（暂定） | IJCAI 2021正式全文和迁移后固定作者代码核心训练/目标/冻结评价已核；未运行；代码合并分母和测试选择与论文描述有差异，F为主入口。 |
| P170 | Multi-head Graph Contrastive Learning with Hop Augmentation for Node Classification | [F/MHGCL_HA](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MHGCL_HA.md) | **V**（暂定） | 出版社摘要/引言及方法开头、作者完整主训练/损失/读出代码已核；正式全文和作者消融未取得，未运行；实际默认2V输出不等于所有头均独立参与。 |
| P171 | Multi-scale Hard Sample Mining for Contrastive Deep Graph Clustering | [F/MHGC_IPM2025](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MHGC_IPM2025.md) | **X**（暂定） | 出版社摘要/Highlights及作者代码静态核查；未运行；代码有多条训练路径，K直接取真实类别数并使用聚类评价。 |
| P172 | Robust Graph Contrastive Learning with Multi-Hop Views for Node Classification | [F/MHVGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MHVGCL.md) | **V**（暂定） | 出版社摘要/可检索正文片段及后续论文对其机制的引用已核；全文、作者代码、精确负池和标签协议未取得。 |
| P173 | Manifold Learning Inspired Lightweight Graph Contrastive Learning | [F/ML2_GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/ML2_GCL.md) | **R**（暂定） | ICML 2025正式全文、公式、超参数和作者代码已静态核查；未运行；代码有负对角线/零权重补集及checkpoint边界问题。 |
| P174 | Multi-level Graph Contrastive Prototypical Clustering | [F/MLG_CPC](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MLG_CPC.md) | **X**（暂定） | IJCAI 2023正式全文、公式、算法、实验和消融已核；未找到作者代码；聚类数K使用真实类别数，不是直接节点分类GCL。 |
| P175 | Multi-scale Contrastive Learning with Cluster-aware Hard Sample Mining for Attributed Graph Clustering | [F/MSCH_ASOC2026](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MSCH_ASOC2026.md) | **X**（暂定） | 出版社摘要、Highlights、Introduction和方法概述片段已核；完整公式、负池、K选择、代码和冻结读出未取得。 |
| P176 | Multi-view Unsupervised Graph Representation Learning | [F/MUL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MUL.md) | **V**（暂定） | IJCAI 2022正式全文核心公式、跨图对比和作者消融已核；未找到可确认作者代码；公式索引、图内目标和最终冻结读出仍有缺口。 |
| P177 | Multiplex Graph Contrastive Learning with Soft Negatives | [F/MUX_GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MUX_GCL.md) | **N**（暂定） | Electronics 2025正式全文、实验/消融和作者代码已静态核查；未运行；公开代码快照缺依赖/配置，默认权重及test-selection有边界。 |
| P178 | Contrastive Multi-View Representation Learning on Graphs | [F/MVGRL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MVGRL.md) | **G**（暂定） | ICML 2020正式全文及作者节点训练、数据、编码器、判别器和评价代码已静态核查；负对象来自corruption，不是其他真实节点embedding。 |
| P179 | Maximizing Mutual Information Across Feature and Topology Views for Learning Graph Representations | [F/MVMI_FT](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MVMI_FT.md) | **V**（暂定） | arXiv 2021完整预印本及作者代码核心模型、损失和训练评价已核；未运行；代码存在test-selection边界，正式发表版本未确认。 |
| P180 | Heterogeneous Graph Multi-view Infomax with Node-wise Contrasting Samples Selection | [F/NHGMI](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/NHGMI.md) | **X**（暂定） | 正式摘要/可检索方法片段及作者模型、样本掩码、训练和评价代码已核；未运行；外部property.get_hybrid_sim依赖缺失，完整相似度来源无法复现。 |
| P181 | Multi-Task Self-Supervised Graph Neural Networks Enable Stronger Task Generalization | [F/PARETOGNN](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/PARETOGNN.md) | **T**（暂定） | ICLR 2023正式全文、主要任务/梯度代码和消融已核；未运行；五项中只有MI-NSG保留真实节点实例负，其余任务含重建/预测或corruption。 |
| P182 | Provable Training for Graph Contrastive Learning | [F/POT](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/POT.md) | **O**（暂定） | NeurIPS 2023正式全文、固定作者GRACE代码路径已静态核查；未复现；最坏情形理论下界和部分评价流程有疑点，不将理论保证视为已验证。 |
| P183 | Robust Contrastive Graph Clustering with Adaptive Local-Global Integration | [F/RCLG_IJCAI2026](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/RCLG_IJCAI2026.md) | **X**（暂定） | IJCAI 2026正式全文及链接代码已静态核查；未运行；代码快照早于正式版，K取真实类别数并含邻接BCE，不是项目合规基线。 |
| P184 | Rethinking Graph Contrastive Learning Through Relative Similarity Preservation | [F/RELGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/RELGCL.md) | **R**（暂定） | IJCAI 2025正式全文核心公式和作者实验已核；未取得作者代码，空集合、采样和归一化实现待核；Pair/List为不同实现，不是同轮双损失。 |
| P185 | Reinforcement Graph Clustering with Unknown Cluster Number | [F/RGC_MM2023](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/RGC_MM2023.md) | **X**（暂定） | ACM MM 2023正式论文和作者代码已静态核查；未运行；评价主要为聚类，代码使用NMI选择best K，不能当冻结线性节点分类证据。 |
| P186 | Relational Self-Supervised Learning on Graphs | [F/RGRL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/RGRL.md) | **R**（暂定） | CIKM 2022正式作者稿、同配图核心训练/评价和参数脚本已静态核查；未运行；实际KL方向与论文印刷式不同，负关系是软分布参考。 |
| P187 | Stage-Aware Graph Contrastive Learning with Node-oriented Mixture of Experts | [F/SAGCL_AAAI2026](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/SAGCL_AAAI2026.md) | **V**（暂定） | AAAI 2026正式全文和可见作者代码已静态核查；未运行；代码不完整且projection实现存在问题，不能称复现。 |
| P188 | A Self-Supervised Contrastive Graph Attention Framework for Community Detection in Attributed Networks | [F/SCGAT_2026](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/SCGAT_2026.md) | **X**（暂定） | 出版社摘要、Highlights、引言、框架和实验概述已核；完整公式、K-means簇数、真实节点负池、代码和冻结线性读出未取得。 |
| P189 | Multi-Hop Contrastive Learning with Feature Augmentation for Node Classification | [F/SMHCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/SMHCL.md) | **X**（暂定） | ECAI 2025正式全文和主要公式/消融已核；未取得实现；属于半监督邻近方法，不是纯无监督冻结线性GCL。 |
| P190 | Spectral Augmentation for Self-Supervised Learning on Graphs | [F/SPAN](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/SPAN.md) | **A**（暂定） | ICLR 2023正式全文和作者node task/augmentor/contrastive/evaluator代码已静态核查；负样本来自corruption，主要贡献是视图增强。 |
| P191 | Self-Supervised Distillation for Heterophilic Graph Representation Learning | [F/SSD](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/SSD.md) | **X**（暂定） | TKDE 2026正式摘要及公开主代码已核；正式全文和作者消融未取得，代码是否对应最终论文版本未确认。 |
| P192 | Enhancing Unsupervised Graph Few-shot Learning via Set Functions and Optimal Transport | [F/STAR](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/STAR.md) | **G**（暂定） | KDD 2025作者稿核心、公开同图训练/损失/集合函数/评价代码已静态核查；未运行；few-shot读出依赖support/query特征，不等于普通冻结线性探针。 |
| P193 | Subgraph Neural Network with Reinforcement Pooling and Self-Supervised Mutual Information Mechanism | [F/SUGAR](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/SUGAR.md) | **G**（暂定） | WWW 2021正式全文和作者主模型、互信息判别、强化学习池化及训练代码已核；主任务使用标签，是监督图分类，不是无监督节点GCL。 |
| P194 | A simple self-supervised graph representation learning framework via triplets | [F/SimGRL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/SimGRL.md) | **R**（暂定） | Complex & Intelligent Systems 2023正式全文和作者实验已核；未取得可确认作者源码，空邻域、采样排重和评价实现待核；B为共享引用。 |
| P195 | Sp2GCL（NeurIPS 2023；空间与谱表示联合对比） | [F/Sp2GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/Sp2GCL.md) | **V**（暂定） | NeurIPS 2023正式论文核心机制/消融及固定作者节点代码已核；未运行；公开实现投影和最终平均读出与论文描述存在差异。 |
| P196 | Temperature Schedules for Self-Supervised Contrastive Methods on Long-Tail Data | [F/Temperature_Schedules](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/Temperature_Schedules.md) | **O**（暂定） | ICLR 2023正式全文和SimCLR主代码已核；未运行；MoCo实现和评价notebook未审；不把真实类别频率用于本项目无标签训练。 |
| P197 | Topology-Preserving and Structure-Aware (Hyper)graph Contrastive Learning for Node Classification | [F/Topology_Preserving_Hypergraph_GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/Topology_Preserving_Hypergraph_GCL.md) | **G**（暂定） | 正式摘要和附录A等部分内容可读；主文方法细节、精确负池及作者完整训练实现未取得。 |
| P198 | Unifying Graph Contrastive Learning with Flexible Contextual Scopes | [F/UGCL_2022](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/UGCL_2022.md) | **G**（暂定） | ICDM 2022作者稿和固定引用图代码已核；IEEE最终全文及测试隔离未认证；与IJCAI 2025 Uncertainty-guided UGCL不是同一论文。 |
| P199 | Unsupervised Graph Transformer With Augmentation-Free Contrastive Learning | [F/UGT_GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/UGT_GCL.md) | **V**（暂定） | TKDE 2024作者/出版摘要级证据；全文、作者代码、负样本池和读出协议未取得。 |
| P200 | Unbiased and Augmentation-Free Self-Supervised Graph Representation Learning | [F/USAF_GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/USAF_GCL.md) | **V**（暂定） | Pattern Recognition 2024出版社摘要与书目信息已核；完整方法、真实标签含义、负样本池及读出未核。 |
| P201 | Difficulty-Based Sampling for Debiased Contrastive Representation Learning | [F/WCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/WCL.md) | **X**（暂定） | CVPR 2023正式全文核心方法和作者实验已核；未取得可确认作者代码；跨领域参考，不是GCL论文。 |
| P202 | Multi-level Graph Contrastive Learning Based on Homophily Assumption | [F/h_GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/h_GCL.md) | **G**（暂定） | 出版社摘要、引言及算法预览已核；核心损失、负样本池、冻结读出和可执行代码未取得。 |

## 8. 后续执行顺序

不再继续按P编号逐篇撰写长报告。建议按以下方式推进：

1. **先校准专题边界。** 对照全部202篇的单篇资产，检查上述主入口是否合理、是否遗漏了重要研究问题，必要时拆分/合并专题。
2. **专题内全量覆盖。** 每个专题都要把所有相关论文放在一起研究，不以代表论文代替其余论文；先梳理共同问题，再比较不同解决方式。
3. **按需要深入原文。** 已有单篇文档可作入口，但关键机制、前序关系、作者贡献或证据争议必须回到原文/代码核实；摘要级材料不能升级为全文结论。
4. **记录跨专题关系。** 同一论文可以在多个专题出现；不同专题之间若共享同一学习机制、训练目标或表示职责，建立交叉链接。
5. **最后做总体综合。** 只有专题研究和关键前序关系核验完成后，才形成全部论文的发展脉络和总体GCL认识。

## 9. 本轮明确不做的事

- 不继续机械推进P006、P007式长篇逐篇报告；
- 不因为某篇论文不符合项目约束就从文献研究中删除；
- 不把B/E/F三个原始分支直接当成最终专题分类；
- 不因论文标题或缩写相似就认定方法继承；
- 不把所有社区方法、所有多视图方法或所有多任务方法视为同一解决方式；
- 不提前提出项目方法候选、确定研究方向或设计实验。

阶段1仍然开放。专题组织地图完成后，还要逐专题开展完整比较和证据核查；全部专题完成及交叉复审前，不进行阶段1最终验收。
