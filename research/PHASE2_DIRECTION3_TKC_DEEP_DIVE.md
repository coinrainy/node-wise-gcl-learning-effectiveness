# 候选一第二阶段：方向三——TKC 历史表示知识反馈深入研究

- 日期：2026-11-25
- 工作分支：phase2/direction-3
- 本轮基点：branch HEAD b2fc737b42ed01fafa8ce874febc4abed3f8f06e
- main 基点：94b858de36efaeeb473d176aa981637a07f4f668
- 前序文档：research/PHASE2_DIRECTION3_RESEARCH.md、research/PHASE2_DIRECTION3_HISTORICAL_FEEDBACK.md
- 本轮范围：深入核查 TKC 原论文与官方补充材料，恢复 GCL 教师/负样本相关工作，评估向静态同配属性图节点级 GCL 的迁移价值。
- 本轮未设计方法、未运行实验、未确定创新点；未修改共享文件。

## 一、核心结论

TKC 的核心不只是“保存过去的表示”，而是一个相互配套的训练机制：

1. 当前 EMA teacher 提供当前阶段目标；
2. 多个过去训练阶段的模型快照提供同一实例的历史目标；
3. 每个历史教师有独立的 MLP 知识转换器；
4. 当前 student 分别与当前及各历史阶段目标计算 InfoNCE；
5. 每个历史目标的负样本来自同一个历史教师快照，保持正负表示处于同一时间阶段；
6. 实现上用 CPU History Bank 缓存历史样本表示，避免保留和重复运行多个旧模型。

**最有区分度的机制是“同一实例的多阶段历史正目标 + 与该历史教师匹配的负样本集合”，而不是 EMA、memory bank 或多教师本身。**

本轮同时发现一个会改变相关工作判断的重要事实：上一轮文档把 MERIT 归为不保留节点负样本是错误的。MERIT 完整框架确实保留节点级负样本，并采用 EMA teacher 和冻结线性分类评价。TKC 因而不能以“首次在负样本 GCL 中引入历史教师”为贡献依据。

独立判断：TKC 向静态节点级 GCL 的迁移在对象对应上是自然的——静态图节点有稳定身份，可以保存其多个训练阶段的表示；但“把图像换成节点”并不足以构成独立方法贡献。当前值得继续核查的空间，是**多阶段节点表示及其同阶段负样本组织，是否能在 GNN 的结构耦合、图视图变化和节点分类目标下产生独立价值**。目前尚无充分证据证明它一定值得实现。

## 二、TKC 原论文与实现资料核查

论文：[Temporal Knowledge Consistency for Unsupervised Visual Representation Learning](https://openaccess.thecvf.com/content/ICCV2021/papers/Feng_Temporal_Knowledge_Consistency_for_Unsupervised_Visual_Representation_Learning_ICCV_2021_paper.pdf)，ICCV 2021。

官方补充材料：[Supplementary PDF](https://openaccess.thecvf.com/content/ICCV2021/supplemental/Feng_Temporal_Knowledge_Consistency_ICCV_2021_supplemental.pdf)。

### 2.1 官方代码状态

论文正文写明 “Code will be made available”，但本轮在作者/论文相关公开代码入口及 GitHub 检索中没有找到可确认的 TKC 官方实现。ICCV 2021 papers-with-code 汇总也将其标为 Code: None。因此：

- 已深入核查原论文 §3.2–3.5、Algorithm 1、§4.1、§4.3、结论及官方补充材料；
- 已核查 History Bank 的存储布局、正负样本检索、资源开销和知识转换器消融；
- **不能声称完成了 TKC 官方代码审计**。论文的核心训练逻辑有公式、算法和补充材料支持，但部分实现细节无法由公开代码确认。

这一区别应保留，不能用补充材料替代不存在的代码审计。

### 2.2 完整训练框架：当前 EMA 教师与历史教师并存

TKC 沿用 MoCo v2 的 Student–Teacher 结构：

- Student S：通过梯度下降更新；
- 当前 EMA Teacher T_n：由当前 Student 参数进行指数移动平均更新；
- Temporal Teachers T_{n-1},...,T_{n-h}：保存过去若干训练阶段的模型快照，停止梯度。

历史教师按固定间隔 s 个训练 step 保存。论文将 h 作为历史教师数量，只保留最近的有限窗口；更早的教师会被淘汰，因为过旧表示可能与当前表示差异过大、形成噪声目标。

因此，TKC 的“历史”不是无限历史，也不是动态数据图中的时间戳，而是**静态训练数据在不同优化阶段形成的模型表示轨迹**。

对同一个训练实例 x，训练时产生：
- Student 当前视图 x_0 的表示 r_0^S；
- 当前 EMA Teacher 视图 x_n 的表示 r_n^T；
- 历史教师 T_j 对不同增强视图 x_j 的表示 z_j^T。

历史教师全部 stop-gradient。反向传播更新 Student 和知识转换器；当前 EMA Teacher 按 EMA 规则更新；过去的教师快照保持不变。

### 2.3 History Bank：按“同一实例”和“同一教师”双向组织

论文补充材料明确给出 History Bank 是一个 D×h 的矩阵：

- D：训练集样本数量；
- h：历史教师数量。

每一行存储同一个训练实例在不同历史教师下的表示；每一列存储同一个历史教师对所有训练实例的表示。

对于当前实例 x_i：

- 从第 i 行取出它过去各阶段的表示，作为历史正目标；
- 从对应历史教师的同一列中随机取其他实例的表示，作为该历史目标对应的负样本。

这意味着 History Bank 同时保存历史正目标和历史负样本候选，不只是 MoCo 式负样本队列。

**关键点：每个历史正目标对应的负样本来自同一个历史教师快照。** 作者明确解释，这样可以让历史 InfoNCE 的正负表示保持时间阶段一致，避免把不同阶段的表示混在同一个竞争集合中。

实现上，History Bank 存在 CPU 内存中，当前 batch 需要的部分才传到 GPU；无需在每次迭代中重新运行全部历史教师，也不必长期保存多个完整模型。

### 2.4 Knowledge Transformer：不是显式注意力权重

对每个历史教师 T_j，TKC 使用独立的知识转换器 K_j：

r_j^T = K_j(z_j^T)

论文将它解释为过滤历史教师表示中的有害信息、保留对当前训练有用的时间一致性知识。

需要准确区分论文表述和实际实现：

- 论文称其动态预测历史教师知识的重要性；
- 实际使用的是每个历史教师对应的 MLP；
- 它不是 Transformer 注意力结构；
- 没有明确的每节点教师标量权重，也没有对所有历史教师输出显式 softmax；
- 每个 K_j 的参数在所有训练实例间共享，输入不同节点/实例表示后产生不同转换结果；
- 所有历史阶段仍进入总的 temporal loss，历史阶段的贡献通过转换后的表示及其梯度间接体现。

补充材料的 MLP 结构消融只比较了不同深度/瓶颈结构，没有提供一个清晰的 “remove knowledge transformer / identity mapping” 对照。因此，作者对知识转换器必要性的归因证据不如整体 TKC 相对 MoCo 的结果充分。

另一个实现细节：补充材料明确历史负样本来自对应教师列，但正文没有充分说明每个 K_j 是否同样应用于该列中的所有负样本。由于官方代码未找到，这一细节不能自行假定。

### 2.5 Temporal InfoNCE：每个历史阶段单独参与对比

TKC 的 MoCo 版本将当前 EMA 目标和多个历史目标分别纳入 InfoNCE：

\[
\mathcal L_{\mathrm{tem}}=
\sum_{j=n-h}^{n}
-\log
\frac{\exp(\operatorname{sim}(r_0^S,r_j^T)/\tau)}
{\exp(\operatorname{sim}(r_0^S,r_j^T)/\tau)+
\sum_{r_j^-}\exp(\operatorname{sim}(r_0^S,r_j^-)/\tau)}
\]

其中：

- j=n：当前 EMA Teacher 目标；
- j<n：历史教师经过 K_j 转换的目标；
- r_j^-：来自同一个历史教师 T_j 的其他实例表示。

因此，TKC 不是简单地把所有历史正样本拼成一个正样本集合，再使用一份混合负样本池；它是按历史阶段分别计算对比项，再求和。

TKC 还提供 BYOL 版本，用 L2 距离代替 InfoNCE。**BYOL 版本不保留负样本，不符合本项目约束；本轮讨论任务适配时只考虑 MoCo/InfoNCE 版本。**

## 三、TKC 作者实验与证据边界

### 3.1 任务约束核查

| 核查项 | TKC 的 MoCo 版本 |
|---|---|
| 预训练真实标签 | 不使用，采用无监督实例判别 |
| 预训练类别数 | 不需要 |
| 负样本 | 保留其他实例作为 InfoNCE 负样本 |
| 历史负样本 | 每个历史教师对应同阶段其他实例 |
| 下游评价 | ImageNet 线性分类 |
| 冻结表示 | 遵循标准线性评价；补充材料对 BYOL/AlexNet 也明确写明冻结 backbone |

论文报告 ResNet-50、MoCo v2 基线下 200 epoch 的 ImageNet Top-1：MoCo v2 为 67.5，TKC 为 69.0；正文称提升 1.5 个百分点，但表格括号标注 +1.0，存在数字不一致。1000 epoch 的 72.1 对比 71.1，提升 1.0 个百分点。

这些是视觉实例判别任务的作者结果，不是节点级 GCL 证据。

### 3.2 历史窗口不是越长越好

作者在 AlexNet 上的历史教师数量消融：

| 历史教师数 h | Top-1 |
|---:|---:|
| 1（仅 EMA 教师） | 39.9 |
| 2 | 42.2 |
| 3 | 43.5 |
| 4 | 41.9 |
| 6 | 41.8 |

作者发现历史窗口过长反而下降，解释为过旧教师表示与当前表示差异太大，历史目标变得不一致。ResNet-50 主实验使用 h=2，AlexNet 使用 h=3。

这说明历史表示的价值依赖时间距离和模型状态，不能简单地认为保存越多历史越好。

### 3.3 训练过程证据

作者报告 TKC 在训练早期表现低于 MoCo v2，中期逐渐追上，后期超过基线。作者还定义教师输出与前一阶段教师表示的余弦相似度作为稳定性指标，并展示少量样本的训练轨迹。

这些结果支持“历史教师可能改善教师目标稳定性”的解释，但仍有边界：

- 稳定性图只展示少量抽样实例；
- 稳定性指标不是冻结分类质量；
- 没有节点级实验；
- 不能由此证明每个实例都受益；
- 论文关于“catastrophic forgetting”的表述主要是作者对目标波动及训练曲线的解释。

作者声称 TKC 在 160 epoch 达到完整 MoCo 训练的效果，并称减少 80% 训练时间；按 160/200 的比例，这表示使用了原训练时间的 80%，即约减少 20%，而不是减少 80%。

### 3.4 额外计算开销

补充材料报告，History Bank 让 GPU 显存开销与 MoCo v2 接近，但每 epoch 训练时间从 3.4 小时增加到 5.0 小时，约增加 47%。开销主要来自历史表示与当前 Student 的相似度计算、知识转换器，以及 CPU–GPU 数据传输。

对图数据而言，History Bank 的存储规模会随节点数、表示维度和历史窗口线性增加，不能直接照搬图像实验中“额外 GPU 显存很小”的结论。

## 四、GCL 相关工作：需要重新划清的边界

### 4.1 MERIT：节点级 EMA 教师与真实节点负样本已经存在

论文：[MERIT: Multi-Scale Contrastive Siamese Networks for Self-Supervised Graph Representation Learning](https://www.ijcai.org/proceedings/2021/204)。

官方实现：[net/merit.py](https://github.com/TrustAGI-Lab/MERIT/blob/main/net/merit.py)、[train.py](https://github.com/TrustAGI-Lab/MERIT/blob/main/train.py)。

**重要更正：** 上一轮 PHASE2_DIRECTION3_RESEARCH.md 将 MERIT 记为不保留传统负样本，这是错误的。完整 MERIT 方法有两个对比目标：

- Cross-view：不同视图中同一节点作为正对，其他节点作为负对；
- Cross-network：在线网络表示与 EMA target network 表示进行对比，同样以其他节点构成负样本。

官方 net/merit.py 中：
- contrastive_loss_wo_cross_network 的分母包含同视图及跨视图的其他节点；
- contrastive_loss_wo_cross_view 使用 EMA target 表示，并以其他节点作为负样本；
- update_ma() 对 target encoder 执行 EMA 更新。

任务约束：
- 预训练目标不使用真实标签或类别数；
- 训练代码虽然加载标签并计算 nb_classes，但标签未进入预训练损失，类别数变量也未用于模型训练；
- 使用节点级负样本；
- 采用冻结表示上的逻辑回归评价。

但公开实现有评价协议问题：train.py 的 evaluation() 使用 idx_test 计算测试准确率，并据此选择最佳 epoch/早停，而不是使用验证集选择检查点。因此它有冻结线性分类形式，但其公开脚本存在测试集参与检查点选择的问题。评价时还将原图邻接和扩散图输出相加，不能忽略这一设置。

**与 TKC 的实质区别：** MERIT 已证明节点级 GCL 可以在 EMA teacher 框架中保留负样本，但只使用一个持续更新的 EMA target；没有保存多个离散历史模型阶段的节点表示，也没有每阶段的历史正目标及同阶段负样本列。

### 4.2 ConCur：节点级负样本记忆库与课程采样

论文：[ConCur: Self-supervised graph representation based on contrastive learning with curriculum negative sampling](https://doi.org/10.1016/j.neucom.2023.126525)，Neurocomputing 2023。

现有出版商摘要/方法概述显示：ConCur 使用 triplet network、原图与增强视图，并通过 curriculum negative sampling 将负样本从易到难组织到 negative memory bank 中。

它说明：
- 节点级 GCL 已有负样本记忆库；
- 课程式负样本选择也已有先例；
- 不能将“引入一个 node memory bank”或“逐步提供难负样本”本身当作 TKC 式创新。

但 ConCur 的 memory bank 主要组织负样本候选，不等于为每个节点保存多个历史训练阶段的正目标。现有可取得材料不足以完整确认其类别数依赖、冻结线性评价及全部训练协议，保留为机制近邻，不视为完全合规直接基线。

### 4.3 ASTRA：2026 年静态节点 GCL 的 EMA 近邻

论文：[ASTRA: Adaptive-semantic topological reconstruction for augmented graph contrastive learning with global awareness](https://www.sciencedirect.com/science/article/pii/S0950705126015297)，Knowledge-Based Systems，2026。

出版商摘要明确报告：
- 使用 residual GATv2 momentum encoder；
- 结合局部拓扑和全局语义检索构造增强图；
- 使用 uncertainty-aware temperature；
- 在八个数据集上进行节点分类和链接预测。

它是 2026 年值得纳入边界的静态节点级 GCL 工作，说明动量编码器仍在近期 GCL 中使用。但当前只取得摘要，不能确认其负样本定义、预训练标签/类别数依赖及冻结线性评价，也没有证据显示它保存多个离散历史教师快照。

### 4.4 TGCL：教师指导的图级对比，不是历史教师

论文：[Teacher-Guided Graph Contrastive Learning](https://openreview.net/pdf?id=15tjpSHI15)，TMLR 2024。

TGCL 使用预训练教师模型计算原始图与扰动图之间的 distilled perceptual distance，将其作为软伪标签调节学生的图级对比目标；保留图级正负实例比较。

它是图对比学习中的教师知识迁移先例，但：
- 主要任务是图级表示学习；
- 教师提供的是预训练语义距离；
- 不使用同一模型的多个历史训练快照；
- 不涉及每个节点跨训练阶段的历史正目标。

所以它不能被视为 TKC 的直接历史反馈先例。

### 4.5 MARCH：多教师对比蒸馏已进入超图领域

论文：[MARCH: Multi-Teacher Contrastive Hypergraph Distillation](https://doi.org/10.1145/3774904.3792380)，WWW 2026。

官方摘要显示，它从多个教师中提取互补知识，在节点和超边层面进行对比超图蒸馏。

这说明“多教师 + 对比蒸馏 + 节点表示”已经有近期图领域工作。它的教师是提供不同结构/语义知识的多个模型，而不是同一个模型在不同训练阶段的快照；任务为超图 Web 数据，不能直接等同于普通静态同配属性图 GCL。

本轮仅取得摘要级证据，不能进一步推断其负样本、标签和冻结线性协议。

### 4.6 其他教师工作及容易混淆的概念

- **AGSSL（2022）**：不同自监督预训练任务训练多个教师，再进行节点级知识整合；但整体方法采用半监督节点分类目标和标签信息，不是本项目的纯无监督预训练，也不是时间快照教师。
- **MGSSL（2024 ICLR 投稿稿）**：提出不同自监督任务教师的实例级知识整合，教师代表不同 pretext task，不代表同一节点的历史训练阶段；当前未确认正式发表状态。
- **BO-NNC（2025）**：多个自监督教师用于噪声标签节点分类，最终包含标签改进和监督训练，不符合本项目约束。
- **HOLA（2025）**：半监督超图学习中的动量教师和伪目标蒸馏，不是无监督节点级 GCL。
- **SSGL（2026）**：单细胞聚类任务，使用 momentum encoder、伪标签图和 gene masking；依赖聚类过程，任务与本项目不同。
- **TKCCL（2026）**：名称与 TKC 接近，但它研究动态社交行为及 spammer group detection 中的真实时间知识，不是模型在训练 epoch 中保存的历史表示。
- **GraphTL（2023）**：使用 learning view / teaching view 的图学习框架，“teaching view”不是过去训练阶段的教师快照。

## 五、TKC 的核心区别究竟是什么？

| 机制 | 保存什么 | 历史知识如何参与 | 与 TKC 的区别 |
|---|---|---|---|
| MoCo / MERIT EMA | 当前动量教师参数/输出 | 当前 EMA target 提供稳定正目标 | 没有多份离散历史快照 |
| MoCo negative queue | 近期其他样本表示 | 主要提供负样本 | 不保存同一实例的历史正目标 |
| ConCur memory bank | 课程组织的负样本表示 | 从易到难选择负样本 | 不以多个历史教师快照构造正目标 |
| AGSSL / MGSSL | 不同自监督任务教师 | 整合不同任务知识 | 教师差异来自任务，不来自训练时间 |
| MARCH | 不同教师的节点/超边知识 | 多教师对比蒸馏 | 教师差异来自模型知识来源，不是同一模型历史阶段 |
| TKC | 同一实例在多个过去训练阶段的表示，以及对应阶段的负样本表示 | 当前 Student 分别对比当前 EMA 和多个历史目标 | 以训练时间快照组织正负目标 |

因此，不能把 TKC 的潜在贡献表述为：
- 多教师学习；
- EMA 教师；
- 历史表示缓存；
- 对比学习中的 memory bank；
- 历史知识蒸馏。

这些都已有先例。

更准确的描述是：**将同一实例在多个训练阶段的表示作为独立的历史对比目标，并为每个历史目标保留同一教师阶段的负样本竞争集合，再学习如何转换历史目标。**

本轮没有发现已经充分核实的 2023—2026 静态节点级 GCL 工作同时覆盖这一完整组合。但这是针对当前检索和已恢复文献池的判断，不是穷尽性证明；MARCH 等多教师图/超图工作还需要全文核查。

## 六、向静态同配属性图节点级 GCL 迁移是否自然？

### 6.1 对象对应是自然的

图像实例有稳定身份，静态图节点同样有稳定 node ID。对节点 v_i，可以定义它在不同训练阶段的表示：

\[
z_i^{(t_1)},z_i^{(t_2)},\ldots,z_i^{(t_h)}
\]

因此，History Bank 的行可以对应节点，列对应历史训练阶段。当前 Student 输出与同一节点的历史表示比较，其他节点作为负样本。

这一对应关系不需要真实标签或类别数，也不必把节点聚类中心作为负对象。

### 6.2 保留传统节点级负样本在机制上可行

TKC 的 MoCo 版本已经保留实例级负样本。迁移时，节点可以作为：
- 当前 anchor；
- 当前阶段正目标；
- 历史阶段同一节点的正目标；
- 历史阶段其他节点的负样本。

尤其值得保留的是：历史正目标与其负样本应来自同一历史教师快照。否则不同训练阶段的表示空间变化可能使正负相似度不在同一尺度/坐标体系下。

但 TKC 的同阶段负样本组织并不能解决 GCL 的假负样本问题：其他节点中可能包含同类别节点。它只解决历史表示时间匹配，不解决负样本语义可靠性。

### 6.3 图数据带来的实质差异

TKC 的视觉实例编码器对每张图像独立输出表示；GNN 节点表示则由共享图结构和邻域属性共同形成：

\[
z_i^{(t)}=f_{\theta_t}(G_t,X_t)_i
\]

这带来几个不同于图像的因素：

1. **历史表示包含历史邻域状态。** 一个节点过去的表示不仅反映它自己的属性，还包含当时邻居表示及图传播路径的影响。
2. **历史视图可能不同。** 如果不同训练阶段使用不同图增强，历史 embedding 记录的是过去的图结构和属性视图；它不只是旧模型参数下对同一静态节点的表示。
3. **节点之间存在共享依赖。** 一个节点的历史表示变化会通过 GNN 共享参数及邻域传播与其他节点联系起来，不能把每个节点的历史轨迹视为独立实例轨迹。
4. **历史目标可能过时。** 早期模型可能还没有形成可靠的节点关系；将其持续作为正目标，可能保留错误关系或抑制后续判别性表示的形成。
5. **历史窗口和计算开销。** 对 N 个节点、h 个历史阶段、d 维表示，历史存储量为 O(Nhd)。CPU bank 能减少 GPU 显存，但数据传输和历史表示计算仍需评估。

因此，图上最关键的问题不是“能否保存历史节点 embedding”，而是历史节点表示究竟保留了哪些对当前表示有价值的知识，以及旧的邻域状态是否会变成有害的训练目标。

### 6.4 TKC 不是节点级学习进程选择

这一点也需要明确。

TKC 对所有实例使用相同的历史窗口 h，每个历史阶段都进入损失。它没有判断某个节点是否正在改善、停滞或波动，也没有根据单个节点的学习进程选择不同的教师或训练任务。

不同节点会因为自己的历史表示不同而得到不同梯度，但这不等于节点级历史进程自适应。

所以 TKC 更准确地属于**训练轨迹上的历史表示一致性学习**，而不是 DoCL 意义上的学习进展反馈，也不是 HCHSM 意义上的困难节点任务分配。

## 七、独立研究判断

### 7.1 迁移是否自然？

**自然，但不能直接照搬。**

静态图节点有稳定身份，历史表示能够对应同一节点；TKC 的历史正目标与同阶段负样本机制也能保留节点级负样本。这不是生硬地把图像对象换成节点。

### 7.2 已有工作覆盖到什么程度？

已有覆盖：
- 单 EMA 教师 + 节点负样本：MERIT；
- 负样本记忆库与课程采样：ConCur；
- 近期单 momentum encoder 的节点级 GCL：ASTRA；
- 图级教师语义蒸馏：TGCL；
- 多教师知识整合：AGSSL、MGSSL、MARCH 等相邻工作。

尚未在本轮充分确认的组合：
- 多个离散训练阶段的同一节点历史表示；
- 历史正目标与同阶段真实节点负样本配套；
- 在静态同配属性图节点级 GCL 中训练 Student；
- 以冻结节点表示线性分类为主要评价。

### 7.3 是否值得继续向节点级 GCL 迁移？

我的判断是：**值得保留为一个有明确机制依据的候选，但暂时不足以直接进入方法设计。**

理由：

- TKC 的历史表示反馈与普通 EMA 有明确差异；
- MERIT 纠正后，节点级 GCL 已有 EMA 教师和真实节点负样本，因此 TKC 的新增价值必须落在多阶段历史快照及其训练组织；
- MARCH 等工作说明多教师对比蒸馏并非空白，但不同教师的互补知识与同一模型的时间历史仍是不同概念；
- TKC 的作者实验支持视觉实例判别中的有效性，但历史目标是否能改善节点分类判别性还没有证据；
- TKC 不直接处理不同节点的学习进程差异，因此它与方向三的关系需要谨慎界定。

我不建议现在把 TKC 改成“节点版 TKC”就交给 Codex。那会把一个跨领域方法直接换数据对象，尚未体现 GCL 的特有学习问题。

## 八、下一步研究建议

如果继续推进 TKC 这条线，下一轮应重点完成两项核查，而不是立刻设计模型：

1. **补足 GCL 相关工作边界。** 重点获取 MARCH 全文、核查 ASTRA 完整目标，并针对 2023—2026 年静态节点级 GCL 检查是否已有多历史教师/历史节点正目标机制。尤其区分多教师任务知识、EMA 历史参数、负样本队列与离散历史节点表示。
2. **比较历史表示与当前 EMA 的实际作用。** 从原论文证据和 GNN 训练机制出发，判断多阶段历史表示是否提供当前 EMA 未包含的有效训练依据；重点分析图增强、邻域依赖、负样本时间匹配和历史目标过时等差异。

DoCL 的学习进展反馈继续作为独立研究线，不与 TKC 强行合并。

## 九、主要来源

### TKC
- 原论文：[ICCV 2021 PDF](https://openaccess.thecvf.com/content/ICCV2021/papers/Feng_Temporal_Knowledge_Consistency_for_Unsupervised_Visual_Representation_Learning_ICCV_2021_paper.pdf)
- 官方补充材料：[Supplementary PDF](https://openaccess.thecvf.com/content/ICCV2021/supplemental/Feng_Temporal_Knowledge_Consistency_ICCV_2021_supplemental.pdf)
- 代码状态参考：[ICCV 2021 Papers with Code](https://github.com/zhangyifei01/Unsupervised-Visual-Representation-Learning)

### GCL / 图教师相关
- [MERIT 原论文](https://www.ijcai.org/proceedings/2021/204)
- [MERIT 官方实现](https://github.com/TrustAGI-Lab/MERIT)
- [ConCur](https://doi.org/10.1016/j.neucom.2023.126525)
- [Teacher-Guided Graph Contrastive Learning, TMLR 2024](https://openreview.net/pdf?id=15tjpSHI15)
- [ASTRA, Knowledge-Based Systems 2026](https://doi.org/10.1016/j.knosys.2026.116803)
- [MARCH, WWW 2026](https://doi.org/10.1145/3774904.3792380)
- [AGSSL](https://arxiv.org/abs/2210.02099)
- [MGSSL, ICLR 2024 投稿稿](https://openreview.net/pdf?id=D3JpYSn7dL)
- [HOLA](https://doi.org/10.1109/TMM.2025.3543068)
- [SSGL, 2026](https://doi.org/10.1186/s12967-026-08450-1)

## 十、GitHub 操作记录

- 恢复现有分支 phase2/direction-3，未创建新分支。
- 读取前序文档 research/PHASE2_DIRECTION3_RESEARCH.md 和 research/PHASE2_DIRECTION3_HISTORICAL_FEEDBACK.md。
- 新建独立文档 research/PHASE2_DIRECTION3_TKC_DEEP_DIVE.md。
- 明确记录 MERIT 负样本机制的前序判断错误及本轮纠正；未覆盖或改写前序研究文档。
- 未修改 main、STATE.md、LOG.md、DECISIONS.md、INDEX.csv。
- 未运行实验、未设计方法、未合并分支。
- 提交 SHA 将在本轮提交完成后由分支 HEAD 核验并报告。
