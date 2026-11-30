# W005阶段1：正向关系与节点关系学习的发展脉络

日期：2026-11-30  
分支：`phase2/w005-open-gcl`  
状态：**R专题第一轮机制综合已完成，并纳入阶段1总体独立审查和最终验收；阶段1已于2026-11-30正式关闭。** 本报告覆盖R主入口24项及一批与正向关系直接交叉的B/E/F资产，不代表所有相关论文都完成了同等深度的全文、代码和前序关系审计。

## 0. 本轮目标与资料边界

本轮接续[第一轮GCL研究发展脉络地图](W005_STAGE1_GCL_RESEARCH_DEVELOPMENT_LINEAGES_2026-11-29.md)，聚焦正向关系与节点关系学习。

本轮重点不是继续增加论文数量，而是弄清楚：节点间什么关系被当作值得学习的关系；关系依据从哪里来；关系进入模型后改变了什么；不同方法为什么会对相似问题采用不同解决方式；哪些方法存在明确前序关系，哪些只是问题相近。

### 使用资料

- R专题暂定主入口24篇及其B/E/F单篇方法文档；
- B/E/F去重索引和方法目录；
- B方向负样本学习综合、E方向群体/成员/多粒度综合、F方向学习任务组织综合；
- W005阶段1问题地图、问题关系报告、第一轮发展脉络地图、R5贡献形成逻辑报告；
- 对关键方法的单篇文档进行定向核对，以恢复其完整目标、候选集合、正负角色、参数更新、作者证据和未核内容。

没有重新阅读全部论文全文，没有开展大范围外部文献搜索，没有使用W001–W004历史研究或Suitable项目实验，没有提出本项目方法候选或实验方案。

### 关系判断口径

- **明确版本关系**：同一研究的会议/期刊或正式版本演进。
- **明确机制继承**：原文或已有核查材料能确认后续工作沿用了前序方法的具体机制。
- **问题递进**：后续工作对相近问题提出更细的原因解释或不同作用位置；不等于作者声明直接继承。
- **并行解决路线**：问题相近，但关系依据、比较对象或目标形式不同。
- **机制关联**：可比较、可借鉴，但没有证据确认直接继承。
- **资料受限**：摘要、预览或部分代码不足以支持更强判断。

不能只凭论文题目、同一术语、相同作者或专题归属建立直接前后续关系。

---

## 1. 本轮最重要的总体认识

**正向关系不是一个单独的“增加正样本”问题。** 在已有GCL研究中，至少有五个不同层次经常被混在一起：

1. **关系依据**：为什么认为两个对象值得建立联系？依据可能是节点身份、原图邻接、属性相似、结构等价、当前表示、群体归属或关系分布。
2. **正向对象**：究竟让节点与另一个节点、多个独立节点、邻域聚合表示、群体中心、原型、属性对象还是一个关系分布进行比较？
3. **关系作用**：关系是决定候选能否参与、改变正向权重、改变正负角色、形成额外损失，还是作为软目标约束整个分布？
4. **负向关系的变化**：未选中的邻居是否继续作为负样本？被设为正的节点是否还在分母？正负权是否互补？同一节点对能否同时承担不同作用？
5. **关系何时形成**：关系在训练前由原图固定，还是由当前表示估计，或由在线模型/EMA目标/关系判断器反复更新？

这些维度彼此相关，但不能相互替代。例如，使用邻居作为正样本，并不意味着所有邻居都应被无差别地拉近；使用软权重也不等于估计了真实同类概率；把邻居聚合成一个向量，也不等于逐个邻居作为多正样本。

---

## 2. 第一类发展脉络：从节点身份对应到邻居和局部上下文学习

传统节点级实例对比以同一节点在不同图观察中的表示作为正向对应，其他节点作为竞争对象。后续研究逐渐提出：原图本身也可能提供有价值的节点关系，正向学习不一定只来自跨视图身份对应。

但“利用邻居”很快分化为多种不同学习方式。

### 2.1 把多个邻居先形成一个邻域表示

**N2N（CVPR 2022，TPAMI 2024）**是这一类的代表。它先根据结构关系确定节点的邻域成员，再将邻居信息聚合成一个邻域表示，让中心节点与该整体表示对齐。其他真实节点表示仍参与负向竞争。

关键在于：比较对象是一个聚合后的邻域表示，不是邻居B、C、D分别作为三个正样本。邻域聚合先发生，之后才计算节点与上下文的相似度。

这与NCLA的机制不同，也与普通消息传递不同：邻居不只是用来更新节点表示，而是形成一个明确参与训练目标的上下文对象。

**版本关系：** CVPR 2022的Node Representation Learning in Graph via Node-to-Neighbourhood Mutual Information Maximization与TPAMI 2024的Self-Supervised Node Representation Learning via Node-to-Neighbourhood Alignment属于同一研究的会议/期刊版本，不应计为两篇独立方法验证。期刊版还区分URL和NF等路径；NF路径不等于保留传统节点实例负样本的URL路径。

### 2.2 让每个邻居分别承担正向比较

**NCLA**采用不同做法：在多头GAT表示中，同一节点跨头表示和多个真实邻居分别进入正向比较；其他非邻居真实节点参与负向比较。邻居并没有先聚合成一个邻域向量。

因此，NCLA的正向目标由多个节点对共同构成；N2N则先形成邻域表示，再与中心节点比较。两者对成员差异的保留方式不同。

NCLA的原文和实现还说明，邻居虽然作为正向项，仍可能出现在softmax分母中；不能把“正样本”理解成从分母中完全移除。它的目标也改变了原本节点身份对比中邻居承担的角色，不是仅在GRACE之外增加一个独立邻居损失。

### 2.3 邻居正关系的权重如何确定

邻居关系并不意味着所有邻居都具有相同价值。现有方法给出了不同解释：

- **HomoGCL**：作者认为同配图的邻居可能提供有价值的正向关系，但跨类别边会造成错误吸引。因此利用当前节点表示的软聚类分配，估计两个邻居节点的关系强度，再调整邻居正向项。它还增加原图同配辅助目标。实际实现会把邻居从负池中移除，不能说原始GRACE负样本集合完整不变。
- **ML²-GCL**：图结构确定邻居候选，输入属性的局部线性重构决定每个邻居的正向权重。权重在编码器训练前计算并固定，不随当前对比表示更新。其他真实节点作为均匀加权负样本。
- **SPGCL**：作者从消息传递导致的正样本预对齐现象出发，认为部分特征维度经过传播后可能缺少有效局部差异。它将高能量特征用于GCN传播、低能量特征用于MLP表示，再以低能量特征相似度对原图邻边进行概率筛选。没有被选中的邻居进入剩余负集合。
- **GCLPS**：先得到一跳拓扑候选，再通过k-hop子图特征/结构核相似度选择候选，最终取两种集合的交集作为正样本。它用子图核决定节点—节点关系，不是节点—子图对比目标。
- **GCL-GATH**：出版社预览显示其结合拓扑和特征信息选择邻居正样本，并使用自适应边增强；但完整公式、负池、代码和冻结读出未取得，不能与SPGCL或GCLPS做公式级比较。

这些方法不是简单地给邻居正样本换一个权重函数。它们分别认为：邻居关系可能不可靠、属性重构贡献不同、消息传递会预先压缩正样本差异、拓扑与特征证据应交叉验证，或图增强应与局部同配关系共同考虑。

### 2.4 其他邻居正向学习方式

- **SimGRL**：在单图表示上，从邻居中采样正节点，从全图采样真实节点负样本，使用triplet间隔目标。它不采用双视图身份正样本，也不构造完整InfoNCE分母。
- **SUGRL**：以MLP节点表示作为当前损失计算对象，GCN同节点表示和邻居均值表示作为不同正参照，并用随机置换节点表示作为负对象。它不是把邻居逐个加入正集合，而是设置多个不同参照的triplet学习要求。
- **Local-GCL**：一跳邻居形成局部正向质量，所有真实节点共同提供全局竞争质量。它是单视图局部—全局目标，不是普通跨视图实例对比。
- **GraphECL**：用MLP属性表示和GNN结构表示建立跨模型节点—邻域关系，并让不同模型中的真实节点表示参与比较。它的贡献不只是增加邻居正样本，还涉及表示来源和最终读出之间的关系。

### 2.5 一个具体节点例子：为什么这些方法不能统称为“邻居多正样本”

假设节点A连接B、C、D，另有不相邻节点E、F。

| 方法 | A实际学习什么 |
|---|---|
| N2N | 先把B、C、D聚合成一个邻域表示，再让A与这个整体对齐 |
| NCLA | B、C、D分别作为正向比较对象，各自进入正向指数质量 |
| HomoGCL | B、C、D分别参与，但依据当前软群体关系赋予不同正向权重；邻居不再作为负候选 |
| ML²-GCL | 依据B、C、D对A属性的局部重构贡献，预先计算固定权重；E、F等其他真实节点承担负向比较 |
| SPGCL | 只在原图边中按低能量特征相似度抽取正关系；未被抽中的邻居也进入负集合 |
| GCLPS | 只有同时通过一跳拓扑候选和子图核特征相似条件的邻居才进入正集合 |
| SimGRL | 从B、C、D中抽取正节点，再抽取真实节点作为负节点，形成triplet |

**研究者分析：** 这些方法对“邻居为什么值得学习”给出了不同回答。邻居可以是一个整体上下文，也可以是多个独立正对象；邻居的贡献可以由当前软关系、输入属性重构、特征能量或多种关系证据决定。它们不是同一个方法的简单复杂度递增版本。

---

## 3. 第二类发展脉络：节点关系由什么证据决定？

除直接利用邻居外，很多方法进一步研究两个节点之间的属性、结构或表示关系。这里最重要的区别是：关系依据是什么，以及关系如何转化为实际学习要求。

### 3.1 属性相似与结构相似共同参与

**Node Similarity**是这一类较早且明确的代表。它分别利用原始属性相似和PPR结构相似构造正向与负向权重，再将两种作用写入对比目标。两个权重不是互补概率；一个节点对不必只承担正或负中的单一角色。

这与ProGCL/AUGCL等主要调整负样本可靠性或困难程度的方法不同：Node Similarity同时改变正向关系和负向作用。其正式KDD版本与早期预印本的逐项差异仍待核，不能将早期公式无条件视为最终出版版。

### 3.2 结构等价与属性等价

**GALE**不是简单用属性余弦或PPR筛选相似节点。它利用图结构等价（自同构orbit，作者还讨论PageRank近似）和属性等价的交集构造正关系，其余节点对承担负向判别。其单图带符号目标不是标准InfoNCE。

这里的关系含义是“在结构和属性上具有等价性”，而不是“两个节点的当前表示相似”。结构等价也不保证语义同类；近似PageRank相同并不等于严格自同构等价。

### 3.3 结构关系与当前表示关系的交叉

- **WLGCL**：以Weisfeiler–Leman结构相似集合与当前表示相似集合的交集形成正关系，以异或关系作为困难负来源，并进一步构造混合表示。作者稿与公开代码在正负集合、生成对象及负池方面存在重要差异，不能只根据标题描述实际训练。
- **GTCA**：用GCN和NodeFormer两个独立编码器分别得到节点表示，结合原图拓扑近邻与当前表示近邻的交集选择额外正关系。关系选择是离散操作，不直接通过交集求导；两个编码器再共同接受对比目标的更新。
- **GCL-GATH**：同样利用拓扑与特征关系，但当前只掌握出版社预览，不能确认其具体候选集合和损失。
- **GCLPS**：不是直接把拓扑与特征分数加权，而是取一跳拓扑候选和子图核相似候选的交集。

这些方法都使用多种证据，但“相似度加权”“两个集合取交集”“一个集合的异或作为负来源”是不同的关系规则。不能把它们统一称为多视角正样本挖掘。

### 3.4 固定关系、在线关系与关系反馈

关系信息可以在不同时间形成：

- **输入固定关系**：Node Similarity的原始属性/PPR关系、ML²-GCL的局部重构权重、GALE的结构/属性等价关系、SPGCL的特征能量划分等。
- **当前表示估计关系**：HomoGCL的软聚类关系、GTCA的表示近邻、PMGCL的BMM潜在正关系等。
- **周期性或交替反馈**：IFL-GCL在训练过程中周期性发现额外正关系；CaliGCL用关系判断器与节点编码器交替更新，后续节点比较随关系判断改变。
- **目标网络提供软关系分布**：RGRL通过EMA target构造关系参考分布，online表示学习匹配该分布。

关系是否在线更新，是一个独立的训练组织问题。固定关系也可能有价值，动态关系也不自动更准确；关键在于关系更新依据、更新频率及其是否真正改变节点比较目标。

---

## 4. 第三类发展脉络：从硬正负关系到软关系目标和相对关系

有些工作不再把每个节点对简单分为“正样本”或“负样本”，而是把关系写入目标分布、相似度质量或集合之间的相对约束。

### 4.1 图结构平滑形成软正负目标：SGCL

SGCL从节点身份对应出发，将图结构关系经Taubin、双边或扩散滤波平滑，得到软正/负关系矩阵，再用平方吸引/排斥目标学习跨视图节点表示。

它仍有正向和负向关系，但这些关系是目标矩阵中的连续质量，不是先筛选一个正集合再套标准InfoNCE。作者论文与公开代码的相似度、掩码和损失形式存在差异，不能把代码实现直接等同于论文目标。

### 4.2 一阶、二阶关系形成带符号目标：NeRS

NeRS分别使用一阶和二阶图关系构造带符号目标，并在真实节点softmax比较中让邻居和非邻居承担不同的目标质量，同时保留跨视图身份对比。

其非邻居目标质量可为负，梯度作用不等于简单给负样本降权；这与SGCL的平方吸引/排斥目标不同。两者都改变了关系目标，但目标归一、对象角色和梯度行为不同。

### 4.3 在线参考分布匹配：RGRL

RGRL沿用online/EMA target网络，但不再以同一节点跨视图的硬身份匹配作为唯一目标，而是让online节点对真实参考节点的相似度分布匹配target分布。它分别设置全局和局部关系参考。

这不是“增加一组软正样本”，也不是标准实例InfoNCE加一个辅助KL；它将学习对象转为节点相对关系分布。其完整目标没有传统身份负样本任务。

### 4.4 按结构距离建立集合间相对关系：RELGCL

RELGCL根据图结构距离将节点划分为多个集合，再比较较近集合与较远集合的指数相似度质量。Pair与List是两种不同实现，不能说是同一轮训练同时使用的两个loss。

同一个节点在不同距离比较任务中可能承担不同职责；这不意味着它被重新判定为真实语义正类或负类。作者使用真实标签统计解释结构距离与同类比例的关系，但真实标签不进入训练目标。

### 4.5 粗细粒度关系分布：C2F

C2F保留同一节点跨视图身份对应和真实节点候选，但增加两种不同的目标：
- 粗粒度目标依据增强扰动程度给不同正样本排序；
- 细粒度目标依据原图节点相似关系，约束多个增强表示相对于同一组真实负对象的关系分布。

它不是把困难负样本重新排序，也不是直接比较负样本之间的相似度。原文细粒度公式的方向存在印刷歧义，正式版和代码未核，不能擅自修复后再声称作者实际采用了某个梯度。

---

## 5. 第四类发展脉络：额外正关系的发现与关系反馈

这里有三种容易混淆的研究方式。

### 5.1 从普通InfoNCE中发现额外正关系：IFL-GCL

IFL-GCL先进行普通节点实例对比，作者认为标准InfoNCE在一定排序假设下可以提供额外正关系线索。达到预热阶段后，方法周期性依据当前表示和阈值选择潜在正关系，再为每个额外正关系增加逐项log-softmax学习要求。

关键区别：
- 被选中的正关系不从原分母中删除；
- 未被选中的真实节点仍留在分母；
- 额外正项不是把所有正样本指数相加后只计算一个正项；
- 新增项数量和权重会改变不同节点对应损失项对总训练目标的贡献。

这是一种“从当前对比学习状态发现关系，再把关系反馈给对比目标”的路线。

### 5.2 用概率混合模型识别潜在正关系：PMGCL

PMGCL用BMM后验估计节点对的潜在正关系，再将选中节点加入多正比较。其正向质量在同一目标中聚合，而其他真实节点继续留在分母。

它与IFL-GCL都研究额外正关系，但依据不同：
- IFL-GCL依赖当前对比表示、阈值和InfoNCE逐项目标；
- PMGCL依赖BMM对相似度分布进行正/负分量估计。

PMGCL的正式2026版全文和代码未取得，完整公式主要来自对应关系尚未确认的匿名审稿稿，不能把匿名稿公式和结果直接当作正式发表版事实。

### 5.3 用独立关系判断器交替校准：CaliGCL

CaliGCL不只是周期性挑选高相似节点，而是引入关系判断器：节点对比任务学习表示，关系判断任务使用结构和特征信息判断节点关系，之后关系判断结果改变后续对比候选和正负角色。

因此它与IFL-GCL/PMGCL的区别在于关系判断是否由独立任务/判断器承担，以及关系任务与节点编码器如何交替更新。其正式论文存在公式歧义，公开代码ZIP未能核实，不能补猜实际判断器实现。

### 5.4 AGE作为邻近的节点对伪关系学习

AGE不是标准节点级GCL，但提供一个重要的邻近先例：先对属性进行图平滑，再根据当前节点表示形成全局相似度排序，逐步选择高端和低端节点对作为正/负伪关系训练。

它明确继承图低通滤波、SGC/AGC及DAC式节点对伪监督思想，但其学习目标是全局节点对二元判别，不是同一节点跨视图InfoNCE。它说明节点关系可以直接成为训练对象，而不必先定义为当前节点的正样本集合。

---

## 6. 第五类发展脉络：群体关系如何进入节点正向学习

R专题与E方向的群体/成员研究有大量交叉，但“群体信息”不等于“群体正样本”。至少需要区分以下方式：

| 方法 | 群体信息的实际作用 | 不应混称为 |
|---|---|---|
| gCooL | 学习社区分配，并增加节点—社区比较；原节点实例任务继续存在 | 把所有同社区节点设为节点正样本 |
| S3-CL | 节点—原型语义任务，同时用伪原型关系筛选真实节点负样本 | 只增加群体正样本 |
| CAP | 固定社区与代表性子图决定哪些真实成员成为节点正样本，其他社区节点作负 | 社区向量对比或节点—社区中心任务 |
| CSGCL | 固定社区强度改变图观察和节点候选logit权重 | 同社区节点直接互为正样本 |
| DPCAC | 两种群体关系影响节点对权重，并配合节点—社区目标 | 单一群体正样本选择 |
| CueGCL | medoid伪监督与聚类空间对齐，基础节点实例任务仍存在 | 已确认的同群节点正样本集合 |
| Community-CL | 比较跨视图社区成员分配向量 | 节点—节点正样本 |
| FCGL | 连续模糊成员关系表达重叠社区，并参与关系学习 | 已核实的普通节点级InfoNCE正样本机制 |
| CAGCL | 硬社区关系定义同/异社区节点正负关系，并用于编码/消息传递 | 无监督普通节点GCL；其方法包含监督分类与类别数设置 |

此外，PASCAL把motif成员聚合进节点表示，但其对比目标仍是同节点跨视图正关系和其他真实节点负关系。这是“结构成员参与表示形成”，不是“motif成员作为额外正样本”。

**研究者分析：** 群体关系进入GCL的方式可以是关系依据、正样本筛选、节点—群体比较、群体成员向量比较或伪监督来源。它们的对象单位和梯度路径不同，不能统一叫作社区正样本学习。

---

## 7. 24篇R主入口资产的覆盖表

本轮对R专题24篇主入口资产全部进行了机制纳入和横向比较。下表只概括各单篇文档中已经核查的核心机制，不将摘要级或实现不完整的方法升级为完整证据。

| 论文ID | 单篇资产 | 本轮纳入的关系机制 | 当前证据状态 |
|---|---|---|---|
| P003 | [AGE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/AGE.md) | 图平滑后的全局节点相似度排序，迭代选取高/低端节点对作正负伪关系；属于邻近图表示学习，不是标准双视图节点GCL。 | 完整核心与固定代码已核；任务/评价边界明确 |
| P021 | [GALE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GALE.md) | 结构等价与属性等价取交集形成正关系，其余节点对承担负向判别；单图带符号目标，不是标准InfoNCE。 | 论文核心与官方节点代码已静态核查；代码未运行 |
| P038 | [IFL-GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/IFL_GCL.md) | 先进行普通节点实例对比，再依据当前表示周期性发现额外正关系，以逐正样本log-softmax项加入原目标；所有真实候选仍在分母。 | 论文与固定代码已静态核查；缓存方向/分块实现存在差异 |
| P048 | [NeRS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/NeRS.md) | 按一阶、二阶图关系形成带符号目标分布，并与跨视图节点实例对比共同训练；不是简单正样本加权。 | 作者全文核心机制与消融已核；源码及融合系数更新待核 |
| P050 | [Node Similarity](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/Node_Similarity.md) | 分别用属性相似和PPR结构相似形成正向与负向权重；两种权重不是互补概率，同一节点对的吸引和排斥可同时存在。 | 预印本核心和官方代码已核；正式版差异待核 |
| P052 | [PMGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/PMGCL.md) | 用二分量Beta混合模型估计潜在正关系，并将选中关系加入多正比较；其他真实节点仍在候选分母。 | 正式版算法图/题录已核；完整目标主要来自身份对应未确认的匿名稿 |
| P057 | [SGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/SGCL.md) | 将节点身份关系经图滤波平滑为软正负目标，使用平方吸引/排斥损失；不是普通InfoNCE的正样本筛选。 | 作者v2核心机制和代码已核；论文与实现的目标形式不同 |
| P058 | [SIGNA](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/SIGNA.md) | 单视图中原图邻居为正，随机遮蔽的部分邻居转为负；正负项分别归一，不是相似度驱动的假负检测。 | 正式论文和固定作者代码主路径已静态核查 |
| P060 | [SUGRL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/SUGRL.md) | 以MLP节点表示作为当前损失计算对象，GCN同节点表示和邻居均值表示作不同正参照，随机置换节点表示作负；用多个triplet要求共同学习。 | 论文核心和同配小图代码已核；公式/代码与评价边界保留 |
| P062 | [WLGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/WLGCL.md) | 结合WL结构相似与当前表示相似，交集作为正关系、异或作为困难负来源，并涉及混合负表示。 | 作者可读稿与代码已静态核查；正式版本、负池与索引实现有疑点 |
| P081 | [CueGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CueGCL.md) | 以medoid形成群体伪监督，并用独立聚类空间与对齐目标协调，同时保留基础节点对比。 | 部分核查；v2全文和作者代码未取得 |
| P090 | [GCLPS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/GCLPS.md) | 把原图一跳邻居集合与基于k-hop子图核的特征相似集合取交集，形成节点正样本；剩余节点对作负。 | 仅出版社摘要/方法片段；公式、分母、代码和读出未核 |
| P099 | [HomoGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/HomoGCL.md) | 在线软聚类关系为邻居正样本赋权，并增加原图同配辅助目标；邻居从负池中移除，不能说完整保留原始GRACE负池。 | 论文核心、固定作者节点代码和主要结果已核 |
| P114 | [NCLA](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/NCLA.md) | 多头GAT把同一节点和真实邻居逐个作为正比较对象，其他真实非邻居节点承担负向比较；邻居仍在分母中但其角色已变。 | 正式全文、固定代码及主要消融已核 |
| P122 | [SPGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/SPGCL.md) | 从消息传递的预对齐现象出发，以低能量特征选取原图邻边正样本；未选邻居转入剩余负集合，并保留其他真实节点竞争。 | 正式全文和同配代码已静态核查；代码/评价差异保留 |
| P132 | [C2F](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/C2F.md) | 粗粒度任务按增强扰动程度给同身份正样本排序，细粒度任务用原图节点对关系分布约束多视图表示；共享真实负候选。 | 作者稿核心框架/消融已核；正式版、代码和部分公式梯度待核 |
| P136 | [CaliGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/CaliGCL.md) | 由节点表示和关系判断器交替估计正负角色，后续比较任务随关系判断更新；不是简单静态关系加权。 | 正式全文核心已核；代码ZIP未能检查，公式有歧义 |
| P147 | [GCL-GATH](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GCL_GATH.md) | 利用拓扑与特征层面的同配信息选择邻居正样本，并结合自适应边增强。 | 出版社摘要、图示和算法预览；完整公式/负池/代码未核 |
| P150 | [GRASS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GRASS.md) | 把节点—属性包含/不包含关系作为正负对象，学习节点与属性表示；不是节点—节点实例对比，也没有传统真实节点负池。 | 正式全文、理论和代码已静态核查；代码与论文读出存在明显差异 |
| P151 | [GTCA](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GTCA.md) | GCN和NodeFormer分别提供局部与全局节点表示，正关系取拓扑近邻与表示近邻的交集；其他真实节点参与负比较。 | 正式全文和固定代码已核；关系交集离散选择、分块实现和readout边界已记录 |
| P173 | [ML²-GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/ML2_GCL.md) | 以k-hop邻居为正候选，用局部属性线性重构权重决定每个邻居贡献；其他真实节点负样本均匀加权。 | 正式全文、公式和代码已静态核查；代码对角/零权补集及早停边界保留 |
| P184 | [RELGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/RELGCL.md) | 按结构距离将真实节点划分为多个集合，以Pair或List目标比较近远集合的相对相似度质量；不等同固定正负二分。 | 正式全文核心和作者实验已核；作者代码未取得 |
| P186 | [RGRL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/RGRL.md) | 用online/EMA target构造全局和局部参考分布，在线表示匹配软关系分布；放弃硬正负身份判断，没有传统实例负目标。 | 正式作者稿和同配图训练/评价代码已静态核查；印刷KL方向与实现不同 |
| P194 | [SimGRL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/SimGRL.md) | 单图GCN中抽真实邻居作正、随机真实节点作负，使用triplet间隔目标；不是跨视图同身份InfoNCE。 | 正式全文核心已核；作者源码未取得 |

**数量说明：** 24是R主入口去重后的论文/研究资产数量，不是全部正向关系相关论文数量，也不代表24篇都属于标准无监督节点级InfoNCE。AGE、GRASS、RGRL、RELGCL等分别属于邻近图表示学习、节点—属性自对比或替代关系目标；它们仍保留在研究认识中，但必须标清任务边界。

## 8. 与R主入口交叉的其他重要资产

下表是本轮额外纳入比较的交叉资产。它们的主入口在G、V、T或其他专题，说明正向关系并不是独立于群体、上下文、负样本和任务组织的封闭专题。

| 资产 | 其对正向/节点关系研究的补充 |
|---|---|
| [N2N](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/N2N.md) | 把多个邻居先聚合为一个邻域表示，再做节点—邻域对齐；不是逐个邻居作为独立正样本。CVPR 2022与TPAMI 2024是同一研究的会议/期刊版本。 |
| [Local-GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/Local_GCL.md) | 一跳邻居形成局部正质量，全体真实节点提供全局竞争；单视图局部—全局目标，不是普通跨视图实例InfoNCE。 |
| [GraphECL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GraphECL.md) | 以MLP属性表示和GNN结构表示组织跨模型节点—邻域比较，最终读出单路MLP；不是简单邻居多正样本。 |
| [gCooL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/gCooL.md) | 在节点实例对比外增加节点—社区目标并联合学习社区分配；社区是独立比较对象，不等于把同社区成员都设为节点正样本。 |
| [S3-CL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/S3_CL.md) | 节点身份结构对比与节点—原型语义任务并行，伪原型还筛选真实节点负样本；不是纯正样本扩展。 |
| [CAP](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CAP.md) | 固定社区内先选代表性子图，再用其中真实节点作节点级正样本、其他社区节点作负；子图是筛选依据，不是对比对象。 |
| [DPCAC](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/DPCAC.md) | 双视角聚类关系影响节点对权重并配合节点—社区目标；代码路径部分已核，K使用数据集类别数，不能把其称为单纯邻居正样本。 |
| [CSGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CSGCL.md) | 固定社区强度影响图观察和节点候选logit权重；不增加社区向量对比，也不直接把同社区节点改成正样本。 |
| [Community-CL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/Community_CL.md) | 比较跨视图的社区成员分配向量；群体成员列向量是比较对象，不是普通节点—节点正样本。 |
| [CAGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CAGCL.md) | 硬社区关系定义同/异社区节点正负关系，并影响编码/消息传递；任务含监督分类及真实类别数设置，属边界参考。 |
| [FCGL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/FCGL.md) | 以模糊成员向量表达重叠社区归属，连续成员相似度参与关系学习；正式摘要级，具体负池/类别数/冻结读出未核。 |
| [PASCAL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/PASCAL.md) | motif成员先聚合进节点表示，但对比目标仍是同节点跨视图正与其他真实节点负；说明结构成员参与表示不等于新增成员正关系。 |
| [NHGMI](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/NHGMI.md) | 异构图多视图中按节点选择正负样本；适合作为节点级关系选择的邻近参考，不是普通同配属性图直接方法。 |
| [C-AFGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/C_AFGCL.md) | 作者提出局部邻居正、全局传播补充和属性重建三类信息职责；全文公式/负池/实现未取得。 |
| [ROSEN](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/ROSEN.md) | 在ego-network内整体估计成员亲和，再用于局部正负关系组织；不等同单一邻居相似阈值。 |
| [TriCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/TriCL.md) / [H²CL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/H2CL.md) | 超图中的节点、超边及成员关系承担不同比较任务；是高阶关系边界，不直接等同普通图节点正样本。 |

这不是全部跨专题论文清单，而是与本轮关系机制判断直接相关、且已有单篇资产可供追溯的一组代表性交叉资产。其余交叉论文仍保留在B/E/F索引和N专题范围中，后续根据具体机制继续调用。

---

## 9. 已确认的发展关系与不能强行建立的关系

### 9.1 当前可以确认的关系

1. **N2N CVPR 2022 → TPAMI 2024：明确版本/同一研究延续。** 会议版与期刊版不应作为两个独立方法或两次独立实证。
2. **AGE → SGC/AGC/DAC：前序机制借鉴关系。** AGE将图滤波、属性图表示与迭代节点对伪关系学习结合；它不是标准GCL的直接后续。
3. **SIGNA引用PHASES，但不是PHASES的算法扩展。** PHASES逐步屏蔽最相似的负候选；SIGNA随机遮蔽部分原图邻居，使其从正关系转为负关系。相同“mask”词汇背后的关系作用方向不同。
4. **HomoGCL与ProGCL/gCooL是问题解释的对照，不是单一算法链。** ProGCL主要调整不可靠负样本的负向贡献；gCooL增加节点—社区比较；HomoGCL用软关系扩展邻居正向学习。它们处理的关系作用位置不同。
5. **gCooL与CSGCL属于社区感知GCL中的问题递进/机制关联。** gCooL让社区分配和节点—社区目标参与学习；CSGCL用固定社区强度影响观察和节点候选logit。CSGCL不是首次把社区信息用于GCL，也不是在gCooL上简单增加一个社区loss。
6. **SPGCL、ML²-GCL、NCLA、HomoGCL、GCLPS是邻居关系学习的并行解决路线。** 它们分别以特征能量、局部属性重构、多头逐成员比较、在线软关系、拓扑与子图核交集来决定邻居如何参与。现有资料不足以将其写成直接继承链。
7. **IFL-GCL与PMGCL是额外正关系发现的并行路线。** 前者由普通InfoNCE表示状态和阈值周期性发现正关系；后者用BMM后验估计潜在正关系。二者不能统一描述为BMM式正样本挖掘。
8. **SGCL、NeRS、RGRL、RELGCL、C2F属于软关系/相对关系学习的不同路线。** 它们在目标对象、分母归一、关系更新和是否保留身份实例任务上均不同，不能当作同一“软正样本”机制的升级版本。

### 9.2 当前没有证据支持的直接关系

- 没有证据确认NCLA直接继承N2N；二者是邻居分别比较与邻域聚合比较的并行路线。
- 没有证据确认SPGCL是HomoGCL或NCLA的直接后续；它们共享“邻居正关系可能有价值但需要选择”的问题，但原因解释和机制不同。
- 没有证据确认GCLPS与SPGCL、GCL-GATH之间存在直接算法继承；目前只能确认它们都使用拓扑与特征关系。
- 没有证据确认Node Similarity、GALE、WLGCL、GTCA构成一条连续演进链；它们分别采用软正负权、结构/属性等价、WL与表示集合关系、拓扑与学习近邻交集。
- 没有证据确认SGCL与NeRS互为扩展；二者的目标函数和梯度行为不同。
- 没有证据确认RGRL与RELGCL存在直接继承；它们都研究相对关系，但一个依赖EMA目标分布，一个依赖原图结构距离集合。
- CAP与CAG有相近的社区子图背景和作者团队，但当前资料不足以确认两篇使用相同采样算法或直接继承。

---

## 10. 为什么相似研究问题会形成不同论文贡献？

本轮最重要的认识是：同样面对“节点之间存在有用关系”，论文可以从不同原因解释出发，形成不同的完整方法。

### 10.1 如果问题是邻居提供了有用上下文

可以把邻居聚合成一个整体（N2N），也可以逐个比较邻居（NCLA），或在triplet中抽取单个邻居（SimGRL）。这些方案改变的是正向对象单位和梯度分配方式。

### 10.2 如果问题是邻居关系不可靠

可以使用当前软群体关系（HomoGCL）、输入属性重构（ML²-GCL）、低能量特征筛选（SPGCL），或拓扑/子图核交集（GCLPS）。这些方法改变的是关系依据及其形成时机，而不是仅仅增加正样本数量。

### 10.3 如果问题是单一相似度无法表达节点关系

可以同时使用属性与结构的正负权重（Node Similarity），要求结构等价与属性等价共同成立（GALE），或让两种关系集合的交集/异或决定不同角色（WLGCL、GTCA）。它们不是相同分数函数的不同参数设置，而是对关系证据如何组合提出了不同假设。

### 10.4 如果问题是节点关系并非简单的正负二分

可以构造软正负目标（SGCL、NeRS），学习参考分布（RGRL），比较距离集合的相对相似度（RELGCL），或在共享候选上学习粗细两类关系分布（C2F）。这些方法改变的是学习目标本身，而不只是候选集合。

### 10.5 如果问题是原有表示学习过程可以发现新的关系

可以从普通InfoNCE中周期性发现额外正关系（IFL-GCL），用BMM估计潜在正关系（PMGCL），或训练独立判断器并交替更新关系与节点表示（CaliGCL）。它们的差别在于关系估计由谁产生、如何更新、是否保留原有比较分母，以及新关系如何进入梯度。

### 10.6 如果问题是群体关系比单个邻居关系更重要

可以形成节点—群体目标（gCooL），让社区筛选节点正负成员（CAP），用原型形成语义任务（S3-CL），或比较群体成员分配向量（Community-CL）。这已经不只是邻居正样本扩展，而是比较对象从节点转向群体或成员集合。

---

## 11. 目前能够得到的研究认识

1. **正向关系的来源并不只有图邻接。** 属性、结构等价、局部重构、当前表示、伪簇、原型和关系分布都能形成节点关系依据。
2. **正样本对象不一定是单个节点。** 邻域聚合表示、群体中心、原型、成员向量、属性对象和关系分布都可以承担学习对象。
3. **正关系进入目标的方式比“是否多正样本”更重要。** 候选选择、成员权重、角色重分配、软目标、独立辅助任务和动态反馈有不同梯度行为。
4. **正负角色不一定互斥或固定。** 同一节点对可以同时获得正负权重；也可能进入正项同时仍留在分母；未选中的邻居可能转为负样本。
5. **关系的来源与语义真值必须区分。** 同配、结构等价、特征相似、低能量、聚类相似和成员重叠都不是同类概率的直接保证。
6. **不同关系学习方法不是按复杂程度排列的。** 它们回答不同的具体问题，不能把N2N、NCLA、HomoGCL、SPGCL等排成一条“逐步改进”的算法链。
7. **完整方法中的其他机制会影响关系学习的实际效果。** 例如SPGCL的EAP消融作用大于EPS；HomoGCL的完整结果不能归因于单一saliency；NCLA改变了原负角色；CaliGCL的关系更新还受判断器训练和交替日程影响。
8. **论文发表和作者总结果不能证明单个新增关系机制独立有效。** 必须把作者问题解释、实际目标、损失梯度、消融与最终读出对应起来。

以上是对已有研究机制的综合，不是本项目研究问题、方法候选或方向优先级。

---

## 12. 本轮覆盖与未完成事项

### 12.1 本轮已完成

- R主入口24篇全部纳入第一轮机制比较；单篇证据状态保留在各自方法文档。
- 额外比较N2N、Local-GCL、GraphECL、gCooL、S3-CL、CAP、DPCAC、CSGCL、Community-CL、CAGCL、FCGL、PASCAL、NHGMI、C-AFGCL、ROSEN、TriCL/H²CL等跨专题资产。
- 区分邻居聚合、逐成员比较、软邻居权重、局部重构权重、关系交集、软目标、关系分布和群体比较。
- 识别可确认的版本关系、机制借鉴、问题递进、并行路线和资料受限情况。
- 保留作者实现差异、摘要级证据和未确认前序关系，没有根据方法名称补写公式。

### 12.2 仍未完成

1. **R主入口论文的前序关系尚未逐篇追溯到所有作者引用的相关工作。** 当前只核实少数明确关系，其余仅按机制差异定位。
2. **跨专题覆盖不是全量。** 本轮选取了与正向关系直接相关的一批G/E/F资产，但尚未对所有202篇论文逐项检查其隐含正向关系。
3. **资料受限方法仍有缺口。** CueGCL、PMGCL、GCLPS、GCL-GATH、FCGL、MEDC等不能升级为完整机制核实。
4. **B/E/F以外的研究盲区没有重新开展大范围搜索。** 本轮按用户此前要求使用已有资产，不宣称领域穷尽。
5. **审查边界。** 本报告是专题综合，不是逐篇盲审；阶段1总体独立反向审查已完成，报告见[独立审查报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-stage1-independent-review/research/W005_STAGE1_OVERALL_INDEPENDENT_REVERSE_REVIEW_R1_2026-11-30.md)。

### 12.3 本轮完成判断

**R专题第一轮机制综合已完成，并作为阶段1总体研究认识的一部分通过最终验收。** 资料受限论文和未逐项核实的前序关系仍按原证据状态保留；阶段1已正式关闭。

---

## 13. 报告定位与使用边界

本报告用于理解正向关系与节点关系学习的主要解决方式，特别是关系依据、关系形成、正负角色、候选参与和关系目标之间的区别。它与G专题的群体/成员研究、N专题的负向学习以及V/T/O专题均有交叉，不能单独作为某一项目研究方向的定义。

对资料受限论文、正式版本差异和未确认的直接继承关系，继续以本报告及单篇资产中标明的证据状态为准。后续若具体研究问题涉及这些机制，再按需回到原文或作者代码核查；本报告不提出项目方法候选，也不自动指定下一阶段任务。

---

## R3-6 R2补充：SUGRL与SIGNA的邻居学习发展关系（2026-11-30）

SIGNA正式论文的Related Works明确介绍SUGRL：SUGRL使用GCN和MLP，当前节点的正向比较对象包括其GCN表示与邻居节点的MLP表示。SIGNA将SUGRL作为neighborhood-aware GCL代表，进一步指出邻居关系不应被永久视为可靠正关系，并通过soft neighborhood awareness使部分邻居在不同epoch间切换正负角色。

统一关系标签为**作者明确的问题递进与机制发展**，不是算法直接继承：SUGRL采用固定的邻居正关系及multiplet目标；SIGNA采用单视图随机扰动表示和邻居角色随机切换，损失形式也不同。

SIGNA正式参考文献还列有Sun et al. (2023)《Progressive hard negative masking: From global uniformity to local tolerance》（PHASES对应论文）。目前只确认参考文献关系；SIGNA没有在正文中声明继承PHASES的逐步屏蔽算法，不能升级为直接方法继承。

来源：[SIGNA正式AAAI论文](https://ojs.aaai.org/index.php/AAAI/article/download/34282/36437)、[SUGRL正式AAAI论文](https://cdn.aaai.org/ojs/20748/20748-13-24761-1-2-20220628.pdf)。

---

## R3-6 R3补充：AFGRL→GTCA的正样本采样问题递进（2026-11-30）

GTCA正式论文Related Work明确指出，AFGRL在BGRL基础上采用无增强策略，并通过k-means产生正样本；GTCA进一步指出聚类随机性可能影响正样本质量，转而用GCN与NodeFormer两套表示的近邻集合与拓扑近邻集合求交，形成正关系。

统一标记为**作者明确的问题递进与正样本机制发展**，不是代码或完整算法直接继承。GTCA保留同身份正关系，同时加入交集节点的多正比较；AFGRL的正关系由聚类分配产生，二者的任务组织和编码器结构不同。

来源：[GTCA正式AAAI论文](https://ojs.aaai.org/index.php/AAAI/article/download/34054/36209)。


---

## 14. R3-6 R5补充：关系来源相似不代表同一学习路线（2026-11-30）

R3-6对P021/P038/P048/P050的前序关系核查补充了四种不同的节点关系学习方式：

- **GALE：** 结构自同构等价与属性等价取交集，形成离散正负关系，并采用成对目标；不等同于连续相似度加权InfoNCE。
- **IFL-GCL：** 由InfoNCE训练后的表示相似度发现潜在正关系；明确延续同团队NaP，但其PU视角并非首次用于GCL，DGCL-PU已是被引用的先前方法。
- **NeRS：** 以一阶、二阶拓扑关系构造signed target，非邻居目标系数为负；不同于ProGCL式可靠性估计、Node Similarity式当前节点条件下的分布和SGCL式非负平滑目标。
- **Node Similarity：** 用原始属性和PPR结构相似度估计当前节点条件下的正负分布；与IFL-GCL的问题近似，但关系信息来源不同，当前无直接继承证据。

另对GCLPS（P090）恢复了作者引用链：NCLA是最接近的节点正关系前序，GCLPS将特征子图核相似性与拓扑一跳候选求交；GIB local-dependence不能被解释为邻居语义同类保证。另发现CN119202713A在2024-12-27已公开高度相似的技术流程，需作为潜在prior-art线索，不推断双方存在影响或抄袭。

这些案例共同说明，“节点关系/相似度”不是单一机制：关系可以来自结构等价、原始属性/PPR、当前编码表示、不同跳数拓扑或图核相似度；它们进入离散关系、采样分布、逐项损失或signed target的位置也不同。不能按“都在挖正样本”合并为一条方法链。


---

## 15. R3-6 R6补充：正样本关系挖掘的估计器与集合组织差异（2026-11-30）

P052、P062及P090进一步说明，多个方法都增加或重组正关系，但实际机制并不相同：

- **PMGCL：** 将ProGCL使用于可靠负样本的BMM估计器转向正样本侧，估计跨视图节点对成为真实正关系的后验，并在warm-up后选择多正样本；NCLA只提供邻居正样本背景。
- **WLGCL：** 论文正关系为原图一跳邻居集合与feature/WL结构相似交集的并集；两相似集合的对称差用于hard-negative，并使用MoCHi插值。
- **GCLPS：** 原图一跳拓扑候选与k-hop子图图核特征/结构相似候选取交集，剩余候选作为负关系。

PMGCL主要改变正关系的估计器和训练阶段；WLGCL/GCLPS主要改变正关系候选的来源及集合运算。WLGCL与GCLPS是较早/较晚的近邻方法，但集合公式不同，当前没有直接影响证据。尤其WLGCL作者代码默认未实现论文的P_v/P_inter额外正样本，必须把论文目标和实际实现分开。
