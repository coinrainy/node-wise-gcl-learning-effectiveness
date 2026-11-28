# W005-F R22：跨尺度节点任务与多图层次对比方法拓展（2026-11-28）

## 0. 本轮任务与完成程度

按 R22 记录，继续扩展：
1. 单图节点级 node-neighborhood、node-subgraph、local-global 及跨层任务，尤其核查真实节点负样本；
2. 多图 graph-level 多尺度子图/全局任务，区分其与单图节点级预训练；
3. 定向补核 DCLN、HeGCL、G-Zoom 的原文/代码缺口。

**本轮完成，部分来源缺口保留。** 新增 GraphLoG 单篇方法主文档；补强 LCN 2026 正式全文与作者代码证据；复用 E 分支 LS-GCL、MSSGCL、InfoMotif 主文档，不重复建档。DCLN、HeGCL完整正文仍未取得；G-Zoom作者代码仍未找到。另记录 AdaGCL+ 作为下一轮待核线索。未训练、未复现、未构思方法、未进行整体综合或选题。

## 1. 单图节点级：LCN、LS-GCL、G-Zoom、DCLN 的任务组织差异

### 1.1 LCN（Neurocomputing 2026）：同一编码器浅层—深层的身份对比

论文：Xianglu Zhu et al., *Layer-wise Contrastive Network for Unsupervised Graph Representation Learning*, Neurocomputing 671, 132736 (2026). [DOI](https://doi.org/10.1016/j.neucom.2026.132736)，[作者代码固定提交](https://github.com/XiangluZhu/LCN/tree/56390966b668ec4b46e6301435e56b0852133598)。

正式论文将同一节点的浅层与深层表示作为正样本；负样本同时包括其他节点的浅层表示和深层表示。目标由深层作anchor、浅层作对比，以及浅层作anchor、深层作对比两个方向组成。

**任务性质：** 这是一个跨层的节点身份对比目标，不是多个粒度任务。基础LCN只使用原图一次前向，不需要随机生成两张图增强视图；Wide LCN才额外加入增强图分支。

作者固定代码的实际训练还包括原始属性投影到浅层表示的辅助对比项（权重0.01），这一项没有在正式论文展示的核心双层目标中以同样方式明确呈现，必须区分论文主目标与代码实际目标。代码返回第一层和最后一层表示，残差连接用于后续层输入；最终返回的深层张量在最后一次残差相加前记录。

**项目适配：** 无标签预训练、真实其他节点负样本、基础版本不依赖图增强；冻结深层表示后使用One-vs-Rest Logistic Regression，直接符合本项目核心训练/评价边界。作者论文转导协议写10/10/80 train/validation/test，但固定代码的评估实际使用10%训练、90%测试，并只在训练子集内5折选择分类器C，没有显式10%验证集。代码repeat(3)重复的是probe，不是三次独立编码器预训练。

作者Table 8报告LCN在Cora/CiteSeer/PubMed/DBLP分别为84.2±0.5、72.5±0.4、85.2±0.2、84.4±0.1；与同深度带残差GRACE*相比，LCN在四个数据集中的三个更高，PubMed略低。结果按作者协议记录，不与本项目实验直接等同。

更新后的主文档：[LCN.md](w005_methods/LCN.md)。

### 1.2 LS-GCL（Neural Networks 2024）：节点、节点中心子图和全图表示的三组真实节点比较

论文：Kai Yang et al., *Local Structure-aware Graph Contrastive Representation Learning*, Neural Networks 172, 106083 (2024). [DOI](https://doi.org/10.1016/j.neunet.2023.12.037)，[arXiv全文](https://arxiv.org/abs/2308.03271)。

复用 E 分支主文档：[LS-GCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/LS_GCL.md)。

本轮直接阅读了完整预印本，确认：
- PPR top-K（作者K=20）构造每个目标节点的语义子图；
- 同一GNN分别编码语义子图和原始全图；
- 每个节点得到三类表示：语义子图中的目标节点表示、语义子图池化表示、全图中的目标节点表示；
- 设计三个 margin-triplet 关系：节点—其子图摘要、子图节点表示—全图节点表示、全图节点表示—子图摘要；
- 三个目标都以其他真实节点 j 的相应表示作为负样本，并联合更新共享GNN编码器。

因此，LS-GCL是本轮确认的一个**多任务都保留其他真实节点负关系**的单图节点级方法。它比G-Zoom更统一地使用真实节点错配对象，但三个任务的表示类型不同，不能把它们简化为一组普通节点InfoNCE。

**必须保留的公式方向问题：** 原文Eq.8–10写为 positive score 减 negative score 再加 margin，并通过 hinge 截断；正文称目标是最大化不同层表示的共同信息，但没有作者代码可核对实际优化方向。若将该式按通常“最小化loss”解释，方向会与常规triplet loss相反；但不能在缺少实现证据时断言作者实际优化方向错误。官方代码链接当前不可用。

**评价边界：** 作者明确写明使用每类少量标签（如20个）微调节点表示进行下游节点分类；不是本项目冻结表示后的线性分类协议。作者Table 2的Cora 84.4、CiteSeer 73.0、PubMed 81.5、Cora-ML 86.9、DBLP 80.9为其自身评价协议下的结果，不可直接作为冻结线性结果比较。

### 1.3 G-Zoom（TNNLS 2024）：三个粒度任务，但负样本机制分化

复用 F-R21 主文档：[G-Zoom.md](w005_methods/G_Zoom.md)。

本轮再次将它放在LS-GCL与LCN之间比较：
- Micro：同一目标节点跨视图为正，其他真实目标节点为负；
- Meso：节点—top-k邻域表示，负样本来自特征腐化；
- Macro：节点—采样子图摘要，负样本也来自特征腐化。

它有节点、邻域、子图三种比较对象，冻结线性评价与项目目标较接近；但不能说三个任务都保留传统真实节点负样本。作者官方代码仍未找到。

### 1.4 DCLN（TNNLS 2024）：节点真实负样本课程与特征维度任务

复用 F-R21 主文档：[DCLN.md](w005_methods/DCLN.md)。

本轮重新检索仍未取得可读完整正文；作者摘要与官方代码可确认：
- DGI式节点—全局corruption判别；
- 节点级DCCM：A²正关系与基于当前节点相似度rank选择的真实节点负样本；
- 特征维度级DCCM：维度对角正关系和其他维度负关系。

代码的相似度排序依据exp(cosine²/τ)，不是保留符号的原始cosine；负样本候选未显式屏蔽A²正关系节点。完整论文公式、作者对课程的精确定义和图聚类实验协议仍待补，不能把代码细节无条件等同论文正文。

## 2. 多图 graph-level：GraphLoG 与 MSSGCL 的完整机制

### 2.1 GraphLoG（ICML 2021）：图级实例、节点中心子图、层次原型三层组织

新建主文档：[GraphLoG.md](w005_methods/GraphLoG.md)。

论文：[arXiv:2106.04113](https://arxiv.org/abs/2106.04113)，[作者代码](https://github.com/DeepGraphLearning/GraphLoG)。

GraphLoG的数据单位是多张独立图，最终学习graph embedding。它将局部实例学习分成两项：
- Graph-instance：同一图与其属性遮蔽相关图为正，其他真实图为负；
- Subgraph-instance：同一图中同一中心节点在原图/遮蔽图中的L-hop中心子图为正，同一张图中另一个中心节点对应的子图为负。

随后增加Global-semantic层次原型：
- 每张图对应一条从上到下的原型链；
- E-step按当前图表示和原型相似度采样层次原型链；
- M-step同时优化图与原型链的联合似然；
- 负样本固定图表示、替换原型链中某一层的原型为同层其他原型；
- 局部实例目标与全局原型目标共同更新GNN和原型。

作者代码的intra_NCE对应图内中心子图匹配，inter_NCE对应跨图实例匹配，proto_NCE对应层次原型；虽然定义了gl_NCE_loss函数，但主训练路径没有调用，不能称其实际包含node-global MI。

**项目边界：** 这是多图graph-level预训练，不是单图节点分类；中心子图负样本与本项目节点embedding负样本单位不同；下游采用线性分类器并微调预训练GNN，不是冻结线性评价。论文还使用下游验证集选择预训练超参数。因此只作为多图局部/全局任务组织参考，不计本项目合规节点级方法。

### 2.2 MSSGCL（IJCAI 2023）：同图不同尺度子图不必一律作为正样本

复用 E 分支主文档：[MSSGCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MSSGCL.md)。

MSSGCL同样是多图graph-level方法，但它与GraphLoG不同：
- global-global：同一图两个global子图为正，其他图为负；
- global-local：同一图的global与local子图为正，其他图local表示为负；
- local-local：同一图两个local子图不直接拉近。判别器先学习同图local pair与异图local pair的差别，再让编码器降低同图local pair的判别分数，保留局部内容差异。

这不是简单的“三种尺度全部对齐”。其关键是按视图所包含的语义内容决定关系任务。它仍然没有节点级真实负样本，不能计为本项目节点方法。

## 3. 其他重要线索与未完成补证

- **MS-CIA**：已有F主文档，当前仍只有正式题录/摘要及二级线索，未取得可读全文或可确认作者代码。不能从题名和摘要断言三个粒度目标的真实负池。
- **HeGCL**：已有F主文档。补充核对了作者机构正式摘要和官方代码：outline view使用nonlocal节点交互，meta-path view提供语义节点表示；代码对同节点outline/meta-path匹配，并以其他真实节点的meta-path表示为负。完整正文仍不可读，故保留代码级证据边界。
- **AdaGCL+（TPAMI 2025）**：本轮只核对PubMed正式摘要。它针对大图mini-batch子图采样的topological bias，使用subgraph-granularity contrastive loss，并用Node-IB及下游loss动态调整增强参数。它是值得后续核查的node-level subgraph contrast线索，但主要贡献明显涉及自适应图增强；在取得全文前，不判断其负样本是否为传统真实节点，也不计入已核实覆盖。
- **DNGCL**：复用F已有文档，本轮未获得能改变现有证据状态的完整实现补证；继续作为node-global/跨尺度邻近线索，不据摘要将其提升为真实节点负样本方法。

## 4. 本轮比较地图

| 方法 | 数据单位 | 主要任务对象 | 负样本实际单位 | 评价/适配边界 |
|---|---|---|---|---|
| LCN | 单图节点 | 同节点浅层—深层 | 其他真实节点的两层表示 | 冻结Logistic Regression；代码与论文划分有差异 |
| LS-GCL | 单图节点 | 子图节点、子图摘要、全图节点三组关系 | 其他真实节点的对应表示 | 三任务真实节点负；作者下游使用少量标签微调 |
| G-Zoom | 单图节点 | 节点、邻域、采样子图 | Micro真实节点；Meso/Macro corruption | 冻结线性评价；无作者代码 |
| DCLN | 单图节点/图聚类 | 节点、特征维度、节点—全局 | 节点DCCM为rank-selected真实节点；DGI为corruption | 代码证据较完整，论文正文待补 |
| HDMI | 单图或multiplex节点 | 节点—全局、节点—属性、联合对象 | corruption | 多目标节点任务，但不保留传统真实节点负 |
| GraphLoG | 多图graph-level | 图实例、中心子图、图—原型链 | 其他图、同图其他中心子图、其他原型 | 下游微调GNN，不是冻结节点分类 |
| MSSGCL | 多图graph-level | global-global、global-local、local-local | 其他图的图级子图表示 | 图分类任务，不是节点级负池 |
| InfoGraph | 多图graph-level | node patch—所属图summary | 其他图summary | 图级任务 |
| SUGAR | 多图graph-level | 子图—图summary | 跨图子图，且标签参与 | 整体监督，不合规 |

## 5. 本轮研究判断与未解决问题

### 已取得的实质增量

1. 找到一个与本项目约束较接近的2026节点级方法LCN：单图、无标签预训练、真实节点负样本、冻结线性分类；但它是一个跨层身份对比任务，而不是多粒度多任务。
2. LS-GCL完整原文确认三组跨尺度关系都使用其他真实节点表示作为负样本，是目前直接多任务证据中值得重点保留的一篇；但作者使用少量标签微调，且margin公式优化方向需要实现证据。
3. G-Zoom提供三尺度任务，但只有micro保留真实节点负样本。
4. GraphLoG和MSSGCL补齐多图graph-level局部/全局任务组织的重要参照，二者的负样本单位和最终读出都与单图节点任务不同。

### 仍不能宣布覆盖充分

- MS-CIA、DCLN、HeGCL的完整论文/实现证据仍不充分；
- G-Zoom官方代码仍未找到；
- LS-GCL没有可确认作者代码，公式优化方向不能完全定论；
- AdaGCL+只有摘要级证据；
- C1/C2仍不能宣布覆盖充分；C3–C6也没有因本轮出现层次原型或局部/全局方法而完成。

本轮继续论文研究，不进入整体综合、方法构思、选题或实验。

## 6. 下一轮 R23

继续开放扩展，不因LCN或LS-GCL出现就收敛：
1. 沿LS-GCL、G-Zoom、LCN及SubG-Con引用链，继续寻找单图节点级跨尺度任务，尤其关注真实节点负样本在不同表示/对象之间如何共享或区分；
2. 取得AdaGCL+全文后核查其subgraph contrast、Node-IB、标签依赖、负样本单位和最终冻结读出；若核心只是增强策略，则作为邻近参考；
3. 继续寻找MS-CIA全文/代码，并补核DCLN、HeGCL原文；
4. 继续拓展C3–C6，不能把任务数量、原型层次或注意力融合当作相应专题已覆盖的充分证据。

继续论文拓展，不进入总体综合、方法构思、选题或训练。
