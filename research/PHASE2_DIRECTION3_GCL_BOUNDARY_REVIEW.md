# 候选一第二阶段：方向三——多阶段历史表示反馈的 GCL 研究边界核查

- 日期：2026-11-25
- 工作分支：phase2/direction-3
- 本轮起始分支 HEAD：b0023da6a1d620ea633f6f51a072ce148b308862
- main HEAD：94b858de36efaeeb473d176aa981637a07f4f668
- 前序研究文档：
  - research/PHASE2_DIRECTION3_RESEARCH.md
  - research/PHASE2_DIRECTION3_HISTORICAL_FEEDBACK.md
  - research/PHASE2_DIRECTION3_TKC_DEEP_DIVE.md
- 本轮范围：核查 2023—2026 年 GCL 中 EMA 教师、多教师、历史表示缓存和历史对比目标；判断 TKC 多阶段历史表示机制的实际增量与任务适配。
- 本轮未设计方法、未运行实验、未确定新方法；未修改共享文件。

## 一、核心结论

**尚未找到经过充分核实、与 TKC 完整机制相同的静态节点级 GCL 工作；但这并不意味着 TKC 已经形成一个足够有价值的 GCL 研究方向。**

本轮将相近方法区分为四类：

1. **单一 EMA 教师**：MERIT、ASTRA、SSGL 等。它们用持续更新的动量教师提供相对平滑的当前目标，但没有明确保存同一节点多个离散训练阶段的正目标。
2. **历史负样本缓存/队列**：MoCo、ConCur 等。它们保留过去其他实例的表示作为负样本候选，不等于保留同一节点的多个历史正目标。
3. **不同来源的多教师知识迁移**：MARCH、AGSSL/MGSSL 等。教师来自不同模型或自监督任务，目标是整合互补知识，不是保存同一模型的训练时间快照。
4. **同一模型多阶段历史教师**：TKC。对同一实例保存多个过去训练阶段的表示，使每个历史阶段成为独立的对比目标，并以该阶段其他实例作为负样本。

MERIT 是最重要的直接节点级先例：它已经把 EMA teacher、节点级对比和真实节点负样本结合起来。因此，TKC 不能声称首次在节点级 GCL 中使用教师历史或负样本教师对比。

TKC 的实际增量主要是：**把同一节点过去多个训练阶段的表示作为独立正目标，并为每个历史阶段构造对应的负样本竞争集合。** 这个组合在本轮核查的静态节点级 GCL 中尚未找到直接同类先例，但历史表示缓存、多教师对比蒸馏、EMA 教师及节点级负样本都已有基础。

独立建议：**暂不继续把 TKC 直接迁移作为方向三的主线，也不建议进入方法设计或 Codex 实现。** 这不是因为 GCL 已经充分覆盖 TKC 的完整机制，而是因为尚无充分证据说明多阶段历史表示在静态图节点学习中比单一 EMA 提供不可替代的判别性收益。将历史图像表示替换为历史节点表示，仍然只是机制搬运；需要先有更明确的图特有价值依据。

## 二、统一比较口径：教师、记忆库和历史目标不是一回事

| 机制 | 保存对象 | 在当前训练中的作用 | 是否有同一实例的多阶段正目标 |
|---|---|---|---|
| EMA teacher | 当前动量平均参数及输出 | 提供平滑的当前目标 | 否，单一 EMA 输出压缩近期参数历史 |
| Negative queue / memory bank | 过去其他实例的 embedding | 主要作为负样本候选 | 通常否 |
| 多任务/多架构教师 | 不同模型或任务的知识 | 转移互补表示、预测或结构知识 | 不必然；教师差异不是训练时间 |
| 历史教师快照 | 同一模型在过去多个训练阶段的参数/表示 | 同一实例在多个历史阶段的目标参与当前损失 | 是，TKC 的核心 |
| 动态图时间历史 | 不同真实时间戳的图快照/交互 | 学习数据随真实时间演化的规律 | 不是模型训练历史 |

需要特别注意：MoCo 队列中的负样本本身也是历史 embedding，但它们主要代表“其他实例的旧表示”；TKC 则把“同一实例的旧表示”也纳入正目标。两者都使用历史信息，作用却不同。

同样，多个教师不等于多个历史教师。若教师分别来自不同自监督任务、不同网络架构或不同数据源，它们提供的是知识来源差异，而不是同一个模型随优化过程形成的时间轨迹。

## 三、最接近的 GCL 工作

### 3.1 MERIT：单一 EMA 教师 + 节点级真实负样本

论文：[Multi-Scale Contrastive Siamese Networks for Self-Supervised Graph Representation Learning](https://www.ijcai.org/proceedings/2021/204)。

官方实现：[TrustAGI-Lab/MERIT](https://github.com/TrustAGI-Lab/MERIT)，重点文件 net/merit.py、train.py。

**再次明确前序错误已纠正：MERIT 完整方法确实保留负样本。**

原论文方法节说明：
- online encoder 通过梯度更新；
- target encoder 通过 EMA 更新；
- cross-network 对比中额外加入不同节点的负样本；
- cross-view 对比进一步利用节点连接关系，在不同视图中进行节点级比较。

官方代码中：
- contrastive_loss_wo_cross_network 使用同视图及跨视图节点相似度形成分母；
- contrastive_loss_wo_cross_view 使用 EMA target 表示，并以其他节点作为竞争项；
- update_ma() 对 target encoder 执行 EMA 更新。

**任务约束：**
- 预训练目标不使用真实标签或类别数；
- 代码加载标签并计算类别数，但这些值不进入预训练损失；
- 保留真实节点级负样本；
- 公开代码在 evaluation() 中冻结 GNN 表示后训练 Logistic Regression，符合线性探针形式；
- 但公开训练脚本使用 idx_test 计算测试准确率并据此选择最佳 epoch/早停，存在测试集参与模型选择的问题；因此不能把它的公开评价协议视为完全干净的冻结线性评价流程。

**与 TKC 的实质区别：** MERIT 的 target 是单一 EMA teacher。EMA 通过参数平均压缩近期历史，并不显式保留同一节点在多个离散历史阶段的目标，也没有为每个历史阶段单独计算一个 InfoNCE 项。

MERIT 证明了“EMA 教师 + 节点级负样本”在静态图节点表示学习中已有直接先例。TKC 的新增价值只能来自多阶段历史目标及其组织方式，而不能来自教师或负样本本身。

原论文还明确解释：Siamese/bootstrapping 目标本身不依赖负样本，但 MERIT 为进一步利用图拓扑，又额外引入节点负样本。这说明完整框架中不能只根据某一个子目标判断是否保留负样本。

### 3.2 ASTRA：2026 年节点级 GCL 中的动量教师

论文：[ASTRA: Adaptive-semantic topological reconstruction for augmented graph contrastive learning with global awareness](https://doi.org/10.1016/j.knosys.2026.116803)，Knowledge-Based Systems 2026。

已取得出版商摘要及方法章节片段，未取得可完整审查的正文/官方代码。

可确认的内容：
- 使用 residual GATv2 momentum encoder，构成 asymmetric student–teacher 架构；
- 通过局部拓扑候选与全局语义检索候选构造语义拓扑增强图；
- 使用 differentiable structure learner 选择增强边；
- 使用 topology-semantic uncertainty-aware temperature，调节自对齐和 uniformity 目标；
- 报告八个数据集上的节点分类和链接预测结果。

**与 TKC 的关系：** 摘要和可访问片段显示的是一个 momentum encoder，而不是多个离散历史教师快照；没有证据表明它保存同一节点过去多个 epoch 的正目标，也没有证据表明它使用 TKC 式按历史阶段分组的负样本池。

**任务约束核查：**
- 论文定位为 self-supervised GCL；
- 但当前无法完整核实预训练是否完全不使用真实标签/类别数；
- 自对齐与 uniformity 的具体损失和负样本定义尚未取得足够证据，不能认定其保留传统 InfoNCE 节点负样本；
- 是否采用冻结线性分类评价尚未核实；
- 未找到可确认的官方代码仓库。

因此，ASTRA 是近期单一动量教师和节点自适应目标的相关工作，但不是 TKC 多阶段历史表示的直接先例，也不能作为完全符合本项目任务约束的基线。

### 3.3 SSGL：单一动量教师、图关系反馈和节点负样本的邻近工作

论文：[Self-supervised graph contrastive learning for scRNA-seq clustering](https://link.springer.com/article/10.1186/s12967-026-08450-1)，Journal of Translational Medicine 2026。

该工作面向 scRNA-seq 细胞聚类，使用两个增强视图和 momentum encoder。当前表示产生相似度图，K-means 产生伪标签图，二者相交形成 refined cell graph；再由图拉普拉斯指导跨视图对比目标。

原文 Eq. 7 的分母包含 batch 中所有其他细胞，其他细胞参与实例级竞争；图拉普拉斯项还对部分邻居关系增加正向权重。因此，它不是无负样本方法。

**任务边界：**
- 论文称其为 self-supervised，伪标签由当前表示 K-means 产生，不是外部人工标签；
- 但伪标签聚类数的选取是否依赖已知细胞类型数，原文没有充分说明；
- 采用基因随机 masking 和伪标签图，任务是单细胞聚类；
- 评价使用 NMI/ARI，而不是冻结线性分类。

**与 TKC 的区别：** SSGL 使用单一 momentum encoder，并利用当前表示产生伪关系；没有同一细胞的多个离散历史教师快照或历史正目标。它说明 2026 年仍有工作使用单一 EMA 目标和节点/细胞级负样本，但不覆盖 TKC 的多阶段历史机制。

### 3.4 SGSRL / CGSRL：动量教师并不必然意味着保留负样本

- [SGSRL, Information Processing & Management 2023](https://doi.org/10.1016/j.ipm.2023.103505)：使用 online/target 网络，target 通过 EMA 更新；采用局部结构正样本选择和 class-information-aware feature augmentation。论文明确将其定义为 negative-sample-free graph Siamese learning，因此不符合本项目保留传统负样本的要求。
- [CGSRL, Neurocomputing 2025](https://doi.org/10.1016/j.neucom.2024.129209)：沿用 BGRL 式 Siamese online/target 架构，强调正样本选择与类别信息保持的特征增强；其介绍明确指出该类架构不需要负样本。

这些工作不能作为 TKC 的直接负样本先例，但说明节点级 GCL/图 Siamese 中 EMA 教师、正样本选择和节点自适应目标已有较多研究。不能将“节点表示使用教师指导”作为创新。

### 3.5 HAUL：近期动量教师的负样本自由路线

论文：[Hierarchical alignment and uniformity for negative-sample-free graph contrastive learning](https://doi.org/10.1016/j.neucom.2026.133691)，Neurocomputing 2026。

摘要明确使用 asymmetric momentum encoder，优化 graph/community/node 多层对齐及 uniformity，但明确不构造 anchor-negative 样本对。因此不符合本项目负样本要求，也没有证据显示使用多阶段历史教师。

它是近期 EMA/Siamese 路线的邻近工作，不是 TKC 的历史表示先例。

## 四、MARCH：多教师对比超图蒸馏，但不是已证实的历史教师机制

论文：[MARCH: Multi-Teacher Contrastive Hypergraph Distillation](https://doi.org/10.1145/3774904.3792380)，WWW 2026。

官方会议页面和作者机构出版记录确认论文发表于 WWW 2026，12 页；作者机构页面提供了开放获取版本，但本轮通过浏览器和下载入口均无法取得可读全文。GitHub 检索没有找到可确认的作者官方代码；找到的同名第三方仓库没有可靠的作者/论文关联，且文件无法完成核验，因此不作为实现证据。

**从官方摘要能够确认：**
- 研究的是 Web-related hypergraph tasks；
- 目标是降低 HGNN 高阶关系建模的计算成本；
- 方法采用多个 HGNN teachers；
- 在 node-level 和 hyperedge-level 转移互补知识；
- student 通过 contrastive hypergraph distillation 学习更具判别性的表示；
- 作者报告六个 benchmark 数据集上的效果。

**不能由摘要确认：**
- 多个教师具体来自不同架构、不同自监督任务，还是其他训练来源；
- 预训练是否使用真实标签或类别数；
- node/hyperedge contrastive objective 是否包含传统 anchor-negative 节点样本；
- 是否冻结学生表示后使用线性分类评价；
- 各教师知识如何加权、是否存在历史模型快照。

因此，MARCH 对本轮最重要的意义是：**多教师 + 对比蒸馏 + 节点层面知识转移已进入近期图/超图研究。** 但它研究的是多教师知识来源，摘要没有任何证据显示教师来自同一个模型的不同训练阶段。不能把 MARCH 直接判为 TKC 的重复工作，也不能把它当成当前任务的合规先例。

## 五、其他容易误判为 TKC 先例的工作

### 5.1 不同任务教师与不同模型教师

- **AGSSL**：不同自监督任务教师的节点知识整合；其整体方法含半监督节点分类目标和标签信息，不符合本项目纯无监督预训练要求。
- **MGSSL**：不同自监督任务教师之间的知识整合，教师来源是 pretext tasks，而不是同一模型的训练时间快照；正式发表状态和具体协议需按原始版本核实。
- **TGCL, TMLR 2024**：[Teacher-Guided Graph Contrastive Learning](https://openreview.net/pdf?id=15tjpSHI15)。教师提供图级语义距离/软目标，任务层级与 TKC 不同；不是同一实例多个训练阶段的历史表示。
- **MARCH**：多 HGNN teacher 在节点和超边层面转移互补知识；不是已证实的时间快照教师。
- **D&C, TKDE 2025**：[Distill & Contrast](https://doi.org/10.1109/TKDE.2025.3554524)。从属性和结构关系提取无监督软采样标签，核心是关系软标签，不是保存历史模型/节点表示。

### 5.2 历史负样本缓存

- **MoCo**：动量编码器持续更新，队列保存近期其他实例的表示作为负样本。队列中的表示是历史信息，但没有同一实例的多个历史正目标。
- **ConCur, Neurocomputing 2023**：[ConCur](https://doi.org/10.1016/j.neucom.2023.126525)。节点级 curriculum negative sampling 和 negative memory bank 已有先例；当前可取得的材料不足以完整核实所有预训练和冻结评价协议。它的记忆库主要服务负样本组织，不等于 TKC 的多阶段同一实例正目标。

### 5.3 真实时间图历史与模型训练历史

Temporal KG / dynamic graph GCL 中的历史通常指真实时间戳上的历史交互、事实或图快照。它们不是静态图训练过程中保存的模型快照。不能仅凭“temporal”“history-aware”字样将其视为 TKC 机制先例。

## 六、TKC 的实际增量：什么已经存在，什么仍有区别？

| TKC 组成 | GCL 中的先例 | 判断 |
|---|---|---|
| Student–EMA teacher | MERIT、ASTRA、SSGL、SGSRL/CGSRL 等 | 已有充分先例 |
| 历史 embedding memory | MoCo queue、ConCur memory bank | 作为负样本缓存已有先例 |
| 多个教师的知识整合 | MARCH、AGSSL/MGSSL 等 | 不同来源的教师知识已有先例 |
| 同一模型过去多个离散训练阶段的表示 | 本轮未确认静态节点级 GCL 直接先例 | 仍有区别，但不是充分的价值证明 |
| 同一节点历史表示作为独立正目标 | 本轮未确认直接先例 | TKC 的关键增量之一 |
| 每个历史正目标使用对应历史教师的负样本集合 | 本轮未确认直接先例 | 主要是阶段内 InfoNCE 的配套组织，独立创新性有限 |
| 历史教师输出的可学习转换 | 一般知识蒸馏已有广泛机制 | 具体转换结构本身不应作为主要创新 |

### 6.1 同阶段负样本的价值

TKC 的 Eq. 5 对每个历史教师 T_j 单独构造 InfoNCE：

- 正目标：同一实例在历史教师 T_j 下的表示；
- 负目标：其他实例在同一历史教师 T_j 下的表示。

这样可以让一个历史阶段的正负竞争集合来自同一教师阶段，避免直接混用不同历史模型的负样本分布。

但它不是一个独立于历史正目标的新机制。其主要作用是让每个历史目标有相应的对比竞争集合。普通 MoCo 队列不能完全替代同一节点历史正目标，但多阶段队列/历史 bank 可以作为实现基础。

**还存在一个原文细节边界：** TKC 主文 Eq. 5 明确说负样本来自同一个历史教师 T_j，但算法只明确写出对当前正目标 z_j^T 应用 K_j。主文没有充分说明历史负样本是否也经过相同的 K_j 转换。不能未经官方代码或补充材料确认，就声称正负样本必然都在同一个转换后的空间。

### 6.2 历史表示与 EMA 是否可互相替代？

不能完全等同：

- EMA 是参数级的指数加权平均，压缩近期模型历史；
- TKC 保存离散历史阶段的模型/表示，允许当前 Student 分别接收多个历史目标；
- EMA 对较早阶段的权重会指数衰减；
- TKC 的历史目标通过独立的 K_j 转换参与训练，不必遵循固定 EMA 权重。

但也不能因此认定多历史目标必然优于 EMA。若不同训练阶段的节点表示高度相似，历史目标可能冗余；如果早期表示与当前表示差异过大，历史目标也可能成为噪声。

TKC 的视觉实验中，历史教师数消融显示 h=1（仅 EMA）Top-1 39.9，h=2 为42.2，h=3 为43.5，h=4 降至41.9，h=6 降至41.8。这支持其在特定视觉任务中的有限历史窗口有效，不支持历史教师越多越好，也不能证明图节点任务会有同样收益。

## 七、图数据中的独立价值与特有风险

### 7.1 可能的价值

静态图节点具有稳定 node ID，因此可以保存同一节点在不同训练阶段的表示。与单一 EMA 相比，多阶段历史表示理论上可能保留：
- 近期 EMA 中已经被压缩掉的早期结构理解；
- 模型在不同训练阶段对同一节点属性和邻域关系的不同解释；
- 当前表示短期波动时，过去阶段仍较稳定的节点表示依据。

这只是机制推断。TKC 的视觉实验不能证明这些知识在图节点上有实际价值。

### 7.2 图特有风险

GNN 节点表示不是独立样本表示：

\[
z_i^{(t)}=f_{\theta_t}(G_t,X_t)_i
\]

它依赖共享参数、邻居表示、图增强和传播结构。历史表示会同时保存过去模型参数状态和过去图结构/属性视图状态。

主要风险包括：

1. **历史邻域状态过时**：早期节点表示包含当时邻居的表示和传播路径，可能已经不适合当前图编码。
2. **增强视图不一致**：不同历史教师可能对应不同的图增强，历史正目标可能包含过去结构扰动。
3. **错误关系被保留**：如果早期 GNN 对节点邻域或属性关系的理解不准确，历史正目标可能让错误表示持续参与训练。
4. **共享依赖**：一个节点的历史表示并非只反映该节点自身，而是整个图在过去阶段的共同编码结果。
5. **假负样本没有解决**：同阶段负样本只解决历史表示时间匹配，不解决其他节点可能与 anchor 同类的问题。
6. **存储与计算**：对 N 个节点、h 个历史阶段、d 维表示，历史缓存至少是 O(Nhd)；还需考虑历史视图和图结构的计算/存储，以及全图共享参数带来的更新成本。

### 7.3 与方向三的关系

TKC 对所有实例使用统一历史窗口和同一套训练安排。它并没有根据不同节点的学习速度、停滞或历史表现选择不同的历史教师。

因此，TKC 更准确地属于“历史表示一致性学习”，而不是严格意义上的“适应不同节点学习进程的反馈机制”。它与方向三有交集，但并不能直接回答节点间学习进程差异。

## 八、任务约束核查汇总

| 工作 | 预训练真实标签/类别数 | 传统节点负样本 | 冻结线性评价 | 与当前任务关系 |
|---|---|---|---|---|
| TKC-MoCo | 不使用真实标签/类别数 | 保留实例负样本 | ImageNet 标准线性评价 | 跨领域机制参考 |
| MERIT | 预训练不使用标签/类别数 | 保留节点负样本 | 代码实现冻结线性探针，但测试集参与检查点选择 | 直接节点级 GCL 先例 |
| MARCH | 摘要无法确认 | 摘要无法确认 | 摘要无法确认 | 超图知识蒸馏邻近工作 |
| ASTRA | 摘要定位自监督，细节未核 | 具体定义未核 | 未核 | 近期 EMA GCL 邻近工作 |
| SSGL | 使用当前表示 K-means 伪标签，聚类数依赖未核 | Eq.7 batch 内其他细胞进入分母 | NMI/ARI 聚类评价 | 单细胞任务邻近工作 |
| SGSRL | 论文定位自监督 | 明确 negative-sample-free | 下游节点分类线性评价 | 不符合负样本约束 |
| CGSRL | Siamese/自监督类方法 | BGRL式 negative-sample-free | 下游节点分类/聚类 | 不符合负样本约束 |
| HAUL | 负样本自由自监督 | 明确不保留显式负样本 | 节点分类/链接预测，非已核冻结线性协议 | 不符合负样本约束 |
| ConCur | 现有材料不足以完全确认 | 有课程式负样本记忆库 | 待核 | 负样本组织邻近工作 |
| TGCL | 图级教师蒸馏，协议与本任务不同 | 图级正负实例比较 | 非节点级冻结线性 | 教师知识迁移邻近工作 |

## 九、独立判断：是否继续 TKC 迁移？

### 已有研究是否充分覆盖？

**没有充分覆盖 TKC 的完整组合。**

本轮未确认 2023—2026 静态节点级 GCL 已经同时采用：
- 同一节点多个离散历史训练阶段的表示；
- 每个历史阶段作为独立正目标；
- 对应历史阶段的节点负样本竞争集合；
- 以冻结节点表示线性分类为主要评价。

MARCH 的多教师知识来源不同；ASTRA、SSGL、MERIT 主要是单一 EMA；ConCur 是负样本 memory bank；它们不能直接等同于 TKC。

### TKC 是否还有独立研究空间？

**有机制区别，但尚未形成充分的研究价值依据。**

TKC 的作者实验支持视觉实例判别中的历史教师机制，但尚未证明：
- GNN 节点表示存在同样重要的训练阶段不一致问题；
- 多阶段历史节点表示能提供单一 EMA 无法提供的判别性信息；
- 历史正目标不会强化早期错误的邻域关系；
- 这些变化会改善冻结节点分类，而不是仅提高训练稳定性或对比目标一致性。

### 是否继续推进？

**建议暂停 TKC 的直接迁移，不进入方法设计或 Codex 实现。**

理由不是“GCL 已经有人做过多教师”，而是：
1. EMA、负样本队列、多教师蒸馏均已有基础；
2. TKC 的新增部分目前主要是把同一节点的历史表示加入多个对比目标；
3. 它对所有节点统一使用历史目标，并不真正适应不同节点的学习进程；
4. 尚无充分的 GCL 特有研究依据说明历史节点表示比 EMA 更有利于冻结分类；
5. 直接移植容易成为一个附加历史正样本机制，而不是有明确 GCL 贡献的完整方法。

因此，TKC 作为跨领域学习思想和相关工作边界保留；不再把“节点版 TKC”作为当前方向三的主要候选。若未来其他研究自然提出需要利用历史节点表示的 GCL 机制，可以重新调用这部分认识，但不主动围绕 TKC 制造新设计。

DoCL 的学习进展反馈仍是独立研究线，本轮不与 TKC 合并，也没有对 DoCL 作去留判断。

## 十、下一步建议

方向三下一步不应继续围绕 TKC 的 MLP、历史窗口或 History Bank 做变体。建议回到方向三剩余的独立研究积累，继续比较 DoCL 的学习进展反馈与 GCL 中现有节点状态反馈机制。

TKC 本轮已经完成边界核查，暂时停止直接迁移。

## 十一、主要来源

### GCL
- [MERIT 原论文](https://www.ijcai.org/proceedings/2021/204)
- [MERIT 官方代码](https://github.com/TrustAGI-Lab/MERIT)
- [MARCH, WWW 2026 官方作者机构记录](https://researchers.mq.edu.au/en/publications/march-multi-teacher-contrastive-hypergraph-distillation/)
- [ASTRA, Knowledge-Based Systems 2026](https://doi.org/10.1016/j.knosys.2026.116803)
- [SSGL, Journal of Translational Medicine 2026](https://doi.org/10.1186/s12967-026-08450-1)
- [SGSRL, Information Processing & Management 2023](https://doi.org/10.1016/j.ipm.2023.103505)
- [CGSRL, Neurocomputing 2025](https://doi.org/10.1016/j.neucom.2024.129209)
- [HAUL, Neurocomputing 2026](https://doi.org/10.1016/j.neucom.2026.133691)
- [ConCur, Neurocomputing 2023](https://doi.org/10.1016/j.neucom.2023.126525)
- [D&C, TKDE 2025](https://doi.org/10.1109/TKDE.2025.3554524)
- [TGCL, TMLR 2024](https://openreview.net/pdf?id=15tjpSHI15)

### TKC
- [TKC, ICCV 2021 原论文](https://openaccess.thecvf.com/content/ICCV2021/papers/Feng_Temporal_Knowledge_Consistency_for_Unsupervised_Visual_Representation_Learning_ICCV_2021_paper.pdf)
- [TKC, ICCV 2021 补充材料](https://openaccess.thecvf.com/content/ICCV2021/supplemental/Feng_Temporal_Knowledge_Consistency_ICCV_2021_supplemental.pdf)

## 十二、GitHub 操作记录

- 已恢复现有分支 phase2/direction-3。
- 起始分支 HEAD：b0023da6a1d620ea633f6f51a072ce148b308862。
- 已读取前序三份研究文档。
- 新增独立文档：research/PHASE2_DIRECTION3_GCL_BOUNDARY_REVIEW.md。
- 未修改 main、STATE.md、LOG.md、DECISIONS.md、INDEX.csv。
- 未运行实验、未设计方法、未合并分支。
- 本轮提交 SHA 将在提交完成后由分支 HEAD 核验并报告。
