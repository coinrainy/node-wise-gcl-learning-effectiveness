# 第四阶段第三轮：E2Neg、AdNGCL v2 与 NegAmplify 的节点参与方式比较

日期：2026-11-26  
分支：`phase2/integrated-review`  
研究范围：原论文与作者公开实现静态核查；不运行代码、不复现实验、不设计新方法。

## 0. 结论先行

三篇论文都减少或管理了负样本参与，但**只有 E2Neg 同时改变了哪些节点作为 anchor 参与损失；AdNGCL v2 和 NegAmplify 保留全部节点作为 anchor，主要改变每个 anchor 实际使用哪些负样本 key**。

| 论文 | Anchor 参与 | Negative key 参与 | Message source | 核心改变 |
|---|---|---|---|---|
| E2Neg（AAAI 2025） | 只让谱聚类选出的中心节点作为 anchor | 只在中心节点集合中构成负样本 | 重构子图中被分配给中心的邻居作为输入消息来源；其他节点可能完全不进入训练子图 | 同时缩小 anchor 集合与 key 集合，并重构训练图 |
| AdNGCL v2（arXiv 2026） | 所有节点均作为 anchor，均有跨视图正对 | 每个 anchor 有固定候选池，active 子集按 E/I/H 难度预算进入分母 | 全图两个增强视图均编码，所有节点仍参与消息传播 | 固定候选容量与实际负样本预算分离；HANS 全图共享调度 |
| NegAmplify（Applied Soft Computing 2025） | 所有节点均作为 anchor，均有跨视图正对 | 每个 anchor 按相似度排序后，从 easy/middle/hard 池选择子集 | 全图增强视图编码，所有节点仍参与消息传播 | 按每个 anchor 的难度池组织负样本，并用全局损失趋势逐步扩大采样比例 |

因此，三者不是同一种“减少节点参与”：
- E2Neg 改变直接承担对比目标的节点身份；
- AdNGCL 改变每个 anchor 当前使用的负样本预算及候选身份；
- NegAmplify 改变每个 anchor 的负样本难度构成和全局采样比例。

必须继续区分：节点作为 anchor、positive key、negative key、message source 是不同角色。某个节点没有进入某个 anchor 的负样本集合，不代表它没有参与 GCL；但作为 message source 也不等于它自己的表示直接接受了对比损失。

## 1. 证据来源与核查范围

### E2Neg

- 论文：[Does GCL Need a Large Number of Negative Samples?](https://ojs.aaai.org/index.php/AAAI/article/view/33925)，AAAI 2025。
- 官方代码：[hedongxiao-tju/E2Neg](https://github.com/hedongxiao-tju/E2Neg)。
- 静态检查：`train.py`、`networks.py`、`utils.py`、`eval.py`。第一阶段已经检查过主要文件，本轮重点重新追踪 anchor/key/message-source 的数据流和损失入口；未运行代码。

### AdNGCL v2

- 论文：[AdNGCL: Adaptive Negative Scheduling for Graph Contrastive Learning, arXiv:2605.03076v2](https://arxiv.org/abs/2605.03076v2)。
- 详细机制依据：[上一轮 v2 深读报告](PHASE3_B_ADNGCL_V2_MECHANISM_REVIEW_2026-11-26.md)。
- 官方代码：此前已按仓库名和论文名检索，未找到可确认的作者官方实现；本轮仍未取得代码。不能把未找到公开代码等同于证明代码不存在。

### NegAmplify

- 论文：[From Overfitting to Robustness: Quantity, Quality, and Variety Oriented Negative Sample Selection in Graph Contrastive Learning](https://doi.org/10.1016/j.asoc.2024.112672)，Applied Soft Computing 2025；[arXiv 版本](https://arxiv.org/abs/2406.15044)。
- 官方代码：[mhadnanali/NegAmplify](https://github.com/mhadnanali/NegAmplify)。
- 静态检查：`NegAmplify.py`、`README.md`；未运行代码。

本报告区分论文方法定义、公开代码当前实现、作者报告的实验结果和本轮机制分析。代码检查只表示静态阅读，不代表复现。

## 2. 先把四种节点参与角色分开

### 2.1 Anchor：谁产生自己的对比损失？

对每个 anchor \(i\)，损失通常以其正对为分子，并在分母中与若干负样本 key 竞争。若节点没有作为 anchor，它不会产生该次目标中的自身 anchor loss；但仍可能通过其他角色影响训练。

### 2.2 Positive key：谁作为其他节点的正样本？

在这里比较的同节点跨视图正对框架中，节点 i 的另一视图表示是它对应的 positive key；只有当节点 i 作为 anchor 时，才有对应的自身损失行。一般多正样本 GCL 中，未作为 anchor 的节点仍可成为其他 anchor 的正样本。被选作负样本的节点集合与 positive pair 的节点集合不是同一个概念。

### 2.3 Negative key：谁进入其他 anchor 的分母？

负样本 key 的参与是**相对于某个 anchor 的关系性参与**。节点 \(j\) 可以进入 anchor \(i\) 的负样本集合，却不进入 anchor \(k\) 的集合。应区分：
- 全图候选池；
- 每个 anchor 的固定候选池；
- 当前 epoch 的 active negative 子集；
- 节点在不同 anchor 的 active set 中累计出现的频率。

“未被 anchor \(i\) 选为负样本”不等于“节点 \(j\) 在整个训练中没有作为 key”。

### 2.4 Message source：谁的特征参与其他节点表示计算？

在 GNN 中，节点可以不承担 anchor/key 损失，却通过邻域聚合影响其他节点表示。反过来，某节点的输出 embedding 不进入对比损失，也不代表其输入特征没有影响共享编码器更新。

对一层 GCN，若损失只作用于中心节点输出 \(z_c\)，而邻居 \(u\) 仅通过 \(x_u W\) 聚合进 \(z_c\)，则 \(x_u\) 会影响中心表示及共享参数 \(W\) 的梯度；但邻居自己的输出行 \(z_u\) 没有直接进入损失。这与“邻居节点 embedding 被直接优化”不同。

本轮三篇论文没有额外的独立辅助节点目标；E2Neg 的邻居作用主要是 message source，AdNGCL/NegAmplify 则保留全图节点级对比目标。

## 3. E2Neg：中心节点同时承担 anchor 和 negative key，其他部分节点作为消息来源

### 3.1 论文方法：不是只从全体 anchor 中抽取负样本

E2Neg 的动机是：GNN 感受野内拓扑耦合的节点表示可能高度相关，使用大量负样本不一定增加有用的语义区分；少量代表节点可能足够。

其训练流程：
1. 对原图归一化 Laplacian 做谱分解，取低频谱特征；
2. 对节点谱特征做 K-means，得到 \(k\) 个谱簇；
3. 在每个簇内按谱特征向量的范数选择代表中心（代码 `cal_centrality` 对簇内谱向量计算 L2 norm，再取最大者），并非直接按节点度数或真实标签选中心；
4. 为每个中心节点构建局部重构子图，把选中的邻居以有向边连到中心；同一邻居至多分配给一个中心，避免多个中心重复聚合相同邻居；
5. 在重构图及其中心交换增强视图上编码；
6. 只取中心节点表示计算双向 InfoNCE。

论文说明每个中心生成一个重构子图，邻居不直接作为训练中心；对比损失只使用中心节点表示。官方实现进一步明确这一点：`Model.loss(z1,z2,centers)` 首先执行 `z1[centers]` 和 `z2[centers]`，再计算对称 `semi_loss`。

因此，中心节点同时承担：
- 自己的 anchor；
- 其他中心 anchor 的 same-view/cross-view negative key；
- 自己跨视图的 positive key。

E2Neg 不是“所有节点仍是 anchor、只从中心节点中抽负样本”。它把 anchor 集合和负样本 key 集合同时限制为同一组中心节点。论文的中心节点通常少于 50 个；公开代码默认 `cluster=50`。

### 3.2 非中心节点究竟如何参与？

官方代码的重构图只保留 `neighbor -> center` 有向边，并添加 self-loop。训练时：
- 被选中的中心节点输出行进入损失；
- 被选为邻居的非中心节点，其输入特征被聚合进中心节点表示；
- 非中心节点自己的输出行不进入损失；
- 未被选为中心、也未被分配为任何中心邻居的节点，不进入该轮重构训练子图。

作者使用单层 GCN，因此非中心邻居主要是中心节点的输入消息来源，而不是先得到一个中间层节点 embedding 再被中心聚合。邻居输入特征会影响中心表示，并通过共享 GCN 权重影响参数梯度；但不能说每个非中心节点都直接接受了 anchor loss 或自己的 embedding 梯度。

训练结束后，代码在**原始完整图**上运行 encoder，生成全部节点的 embedding，再进行下游评价。故训练中未作为中心的节点仍可获得输出表示，但其表示质量来自共享 encoder 在中心子图上的训练，不等于它们都曾直接参与对比目标。

### 3.3 官方代码与论文增强视图存在关键实现疑点

论文定义的增强是随机交换重构图中的中心节点特征。公开代码的 `augment(x, centers)` 直接执行 `x[centers] = shuffled_feat` 并返回同一个 `x`，没有先复制输入张量。

而 `train.py` 的顺序是：
```python
sub_aug_x = augment(sub_x, new_centers)
z1 = model(sub_x, new_edge_index)
z2 = model(sub_aug_x, new_edge_index)
```

由于增强函数原地修改 `sub_x` 并返回同一个对象，按当前公开源码执行时，`sub_x` 和 `sub_aug_x` 是同一份已经被打乱的张量；随后计算的两个视图会相同（同一模型、同一图、无随机层差异）。这与论文所需的原始/中心交换双视图不一致。此判断来自静态数据流检查，本轮没有运行代码；不能据此断言作者论文实验一定使用了这份有问题的代码版本。

此外，`spec_clustering` 使用 `scipy.sparse.linalg.svds(norm_laplacian, k=k)`，没有显式指定 `which='SM'` 来选择最小奇异值/低频谱分量；随后又将返回的奇异值和左奇异向量反转，并取前 k 列。SciPy 的默认 `which='LM'` 是 largest magnitude，故当前源码实际选择的谱分量与论文“最小特征值对应低频向量”的描述存在方向性疑点。它会影响聚类中心身份，进一步影响 anchor/key 集合。该判断是按公开源码和 SciPy 默认参数作出的静态分析，未运行或复现。

### 3.4 任务适配和实验边界

- 谱聚类使用图结构和谱特征，不读取真实标签；默认 `cluster=50\) 是中心/谱簇数量超参数，不是直接输入真实类别数。其选择是否在全部数据集上完全独立于标签调参，仍应与下游超参数选择区分。
- 负样本仍是其他真实节点的表示，保留节点级负样本，但只在中心集合中形成负样本池；并非全图其他节点均进入每个 anchor 的负样本集合。
- 下游使用 encoder 在完整原图提取 embedding，再训练 Logistic Regression；编码器在评价阶段不更新。
- 论文描述下游 10% train / 90% test；公开代码 `get_split(train_ratio=0.1, test_ratio=0.8)` 实际对应 10% train、10% validation、80% test。该协议差异已在第一阶段记录。
- 论文的随机中心、完整中心采样、去增强和完整方法消融同时涉及中心选择、重构拓扑和增强；不能把整体收益单独归因于减少 anchor 数量或减少负样本数量。作者没有直接报告非中心消息来源节点的独立冻结分类收益。

**独立判断：** E2Neg 是三篇中唯一明确改变“哪些节点直接产生 anchor loss”的方法。它同时改变 anchor 和 negative key 集合，并让部分非中心节点只作为消息来源。它不是单纯的负样本 key 预算方法。其任务形式仍保留真实节点负样本，但公开代码的原地增强问题严重影响对实际双视图训练的信任，后续不应把官方代码静态检查描述成复现。

## 4. AdNGCL v2：所有节点作为 anchor，active negative key 数量按全局类别日程变化

### 4.1 Anchor 集合没有被缩小

AdNGCL v2 继承 GRACE 型双视图 GCN encoder、共享 projection head 和对称节点级 InfoNCE。每个节点 \(i\)：
- 都有自己的跨视图正对；
- 都在两个方向产生 anchor loss；
- 都经过全图增强视图的 GNN 编码。

它没有采样一部分 anchor，也没有让某些节点退出基础对比目标。

### 4.2 每个 anchor 有自己的候选池和 active 子集

v2 为每个 anchor 维护固定容量 \(K=256\) 的候选负样本池；上一轮全文核查记录显示候选位置包含 same-view 与 cross-view 两类。候选按相对该 anchor 的余弦相似度分为 hard/intermediate/easy；难度是 anchor-conditioned 的，同一个节点可以在不同 anchor 的候选池中落入不同难度组。

每个 epoch 只让候选池中的 active subset 进入该 anchor 的 InfoNCE 分母。故：
- 候选池容量 \(K\) 不等于当前 active key 数；
- 不同 anchor 的候选身份不同；
- 难度组成员随训练重评而变化；
- active key 数量由各组利用率决定。

### 4.3 HANS 的调度是全图共享，不是逐节点自适应

这是理解 AdNGCL 参与方式最关键的边界。

HANS 的类别利用率 \(\eta_c^{(t)}\) 是全图共享变量。它用跨所有节点、两个对比方向平均的类别响应 \(D_c^{(t)}\) 与历史窗口比较，再决定某个难度组是否增加利用率。v2 默认先以低利用率 warm-up，再按 hard/intermediate/easy 的轮换顺序逐步增加，最后保持利用率。

所以它同时具有两层不同的“自适应”：
- **候选身份是 per-anchor 的：** 每个 anchor 有不同的相似度排序、难度分组和 active key 身份；
- **预算日程是全图共享的：** 不会因为某个节点自身 loss 高，就单独增加该节点的负样本预算。

RCR 和组内刷新改变的是候选/active 身份，不改变“所有节点都作为 anchor”的事实。

### 4.4 没进入某个 anchor 的 active set 的节点仍参与其他角色

节点 \(j\) 若没有进入 anchor \(i\) 的当前 active negative set：
- 仍然作为自己的 anchor，产生两个方向的对比损失；
- 仍然有自己的跨视图 positive pair；
- 仍可能进入其他 anchor 的候选池和 active negative set；
- 仍然作为全图 GNN 编码的消息来源，影响邻居表示。

因此，AdNGCL 调整的是**关系层面的负样本曝光**，不是全局节点采样或节点参与开关。

### 4.5 任务适配与作者证据

- v2 论文方法不使用真实标签或真实类别数构造正负样本、难度分组或 HANS 调度。
- 负样本仍是其他真实节点的表示，保留传统节点级对称 InfoNCE，但每个 anchor 仅使用 active subset，而非完整全体候选。
- 论文采用冻结 embedding 后 Logistic Regression；标签用于下游分类器训练/验证和常规超参数选择，另用于后验同类率诊断，不进入预训练损失。
- 作者报告多个数据集上的总体分类收益和 HANS/RCR/刷新消融；但没有报告节点作为 key 的累计曝光分布，也没有证明某些节点因为更频繁成为 active key 而单独获得分类收益。
- v2 官方代码未取得，不能做源码层面核实或复现。上一轮报告还记录：No Gate 平均下降约 0.13 pp，No Swap 约 0.21 pp，说明各组件的总体增益不应简单归因于 HANS 门控本身。

**独立判断：** AdNGCL 是“所有 anchor 保留、每个 anchor 负样本 key 子集动态变化、全局共享预算调度”的机制。它不改变节点是否承担 anchor loss，而是改变节点对之间哪些负关系在当前 epoch 进入分母。其 key 曝光是关系条件化的，但预算不是逐节点自适应。

## 5. NegAmplify：所有节点作为 anchor，按 anchor 相似度分层并全局增加 key 采样比例

### 5.1 Anchor 与候选负样本

论文使用两个增强视图和共享 GCN encoder。每个节点在两个视图中的表示构成 positive pair；论文把两个视图中除 positive pair 外的节点表示都作为候选负样本，包括：
- 同视图 negative（intra-view）；
- 跨视图 negative（inter-view）。

因此所有节点仍然有自己的 anchor/positive pair，所有节点的表示也都可能作为候选 key。它不是 anchor sampling。

### 5.2 Easy / middle / hard 是相对每个 anchor 的关系难度

论文按候选负样本与 positive pair 的余弦相似度排序：
- 最低 25% 为 easy；
- 中间 50% 为 middle；
- 最高 25% 为 hard。

高相似度表示该负样本在当前表示空间更接近 positive，作者将其定义为更难区分。这个难度不是节点固有属性，也不是标签定义的语义类别；同一节点对不同 anchor 可以处于不同难度池。

CSS 对三个池使用相同的 \(\kappa\) 比例采样，初始 \(\kappa=10\%\)。Decision Agent 观察全局训练 loss 的窗口变化：当 loss 仍明显下降时保持当前比例；当 loss 不再按阈值下降时，逐步提高 \(\kappa\)，增加每个池进入损失的负样本数量。

### 5.3 负样本曝光是 per-anchor 身份、global ratio

官方代码的 `getMasks(h1,h2)` 构造 \(N\times N\) 相似度矩阵，逐行排序并生成 easy/middle/hard masks。每一行对应一个 anchor，因此：
- 所有节点行都进入对比损失，anchor 集合未缩小；
- 每个 anchor 根据自己的相似度排序得到不同负样本 key 身份；
- easy/middle/hard 的采样比例由全局变量统一控制；
- 一个节点作为 key 的曝光次数取决于它在多少个其他 anchor 的选中集合中出现，而不是一个全局节点采样开关；
- 所有节点仍在全图增强视图中参与 GNN 编码和消息传播。

因此 NegAmplify 与 AdNGCL 一样，主要改变负样本 key 曝光；不同之处在于 NegAmplify 的三个难度池按当前相似度排序形成，并用全局 loss 趋势控制共同采样比例，而 AdNGCL 使用固定候选容量、组别利用率和更复杂的重评/RCR/刷新流程。

### 5.4 论文与公开代码存在多处重要差异

本轮静态检查 `mhadnanali/NegAmplify/NegAmplify.py`，发现以下问题：

1. **论文损失包含 intra-view 与 inter-view negatives；当前代码只实现 cross-view mask。** 论文 Eq.14 明确同时求和 \(k^{-}\) 与 \(m^{-}\)；代码 `getMasks(h1,h2)` 只计算 \(h_1 h_2^\top\) 的跨视图相似度。虽然脚本实例化了 `DualBranchContrast(..., intraview_negs=True)`，但训练函数实际没有使用该对象。
2. **middle pool 切片不符合论文定义。** 论文 middle pool 是排序后 25%–75% 的中间 50%；代码却使用 `sorted_indices[:, num_middle:num_middle+num_middle]`，即从 `num_middle` 位置开始取长度为 `num_middle` 的切片，并非 25%–75% 区间。随着比例变化，可能产生错误分区或覆盖/遗漏。
3. **采样比例增长步长不匹配论文的 \(\kappa\) 定义。** 代码初始 easy/hard/middle fractions 为 0.025/0.025/0.05，合计 10%；触发时分别增加 0.01/0.01/0.02，合计每次增加 4 个百分点。若按论文“每个池统一将 \(\kappa\) 增加 1 个百分点”，对应总采样比例应增加约 1 个百分点，而不是 4 个百分点。
4. **正样本分母掩码不保证保留正项（第四轮定向复核修正）。** `generate_negative_sample_masks` 对包含对角线的相似度矩阵排序。令 M=easy_mask+hard_mask+middle_mask，P=I；`getMasks` 返回 neg_mask=M-P，`compute` 使用 pos_mask+neg_mask=M 作为指数项掩码（[固定版本源码 L60–117](https://github.com/mhadnanali/NegAmplify/blob/6647e2adc7a6a62bcc858c11d418ce9ae3b970ff/NegAmplify.py#L60-L117)）。若对角正项未被 M 选中，分母就不包含该正项，但损失仍用对角相似度作分子。故当前代码不保证标准 InfoNCE 分母。原第三轮的调用签名错误判断撤回：`def compute(self, anchor, sample, pos_mask, neg_mask, tau)` 通过类名调用时首个 0 显式传给 self，参数数目匹配，且函数体不使用 self；不能据此认定 TypeError。未运行。
5. **代码使用测试集结果跨 epoch 选择并报告最高值。** `test()` 每 50 epoch 调用冻结 embedding 的 Logistic Regression，并将 test Micro-F1 记录；最后报告跨 epoch 的最高 test F1。这使测试集参与 encoder epoch 结果选择，不能视为严格未触碰测试集的最终评价。论文文字说明 10/10/80 linear evaluation 和无标签预训练，但没有在方法描述中清楚说明这种跨 epoch test-guided 选择；无法确认论文表格是否由当前脚本原样产生。

这些问题意味着：NegAmplify 的论文思想可以作为负样本 key 分层和数量调度先例，但当前公开脚本不能直接作为论文公式的忠实可运行实现。不能把静态检查描述成复现，也不能把代码中的实现问题未经核实就反推为论文作者实验一定使用了相同错误实现。

### 5.5 任务适配与作者实验

- 论文明确声称预训练阶段不使用标签，使用两个增强视图的 GCN 表示、相似度排序和 CSS。
- 论文使用 10% train / 10% validation / 80% test 的 transductive linear evaluation，Logistic Regression 带 \(L_2\) 正则；预训练保留真实节点负样本子集。
- 代码中标签通过 `LREvaluator` 用于下游分类，但还在每 50 epoch 的测试过程中参与最高 test F1 选择；这是模型选择泄漏，不等于标签进入预训练损失。
- 作者报告九个数据集的整体 Micro-F1，并做负样本比例/难度池分析；没有报告每个节点作为 key 的累计曝光次数，也没有证明不同曝光节点各自的冻结分类收益。

**独立判断：** NegAmplify 是全节点 anchor 保留、逐 anchor 相似度分层、全局比例增长的负样本 key 选择机制。它与 AdNGCL 同属负样本参与量/身份管理，但实现和反馈方式不同。公开代码的损失项、pool 边界、比例步长和正项分母掩码问题需要显式保留。

## 6. 三篇论文的实质对照

| 比较维度 | E2Neg | AdNGCL v2 | NegAmplify |
|---|---|---|---|
| Anchor 集合 | 仅谱中心节点 | 全部节点 | 全部节点 |
| Positive pair | 仅中心节点的跨视图正对进入损失 | 全部节点均有 | 全部节点均有 |
| Negative key 候选 | 中心节点集合 | 每 anchor 固定候选池 | 全图两视图节点表示（论文） |
| Active negative key | 其他中心节点 | 每 anchor 候选池中的 active subset | 每 anchor 从 E/M/H 池选取的子集 |
| 负样本身份 | 全局固定的代表中心集合 | per-anchor 候选身份 + 周期重评/RCR | per-anchor 相似度排序身份 |
| 预算调度 | 无动态预算；中心集合预处理确定 | 全图共享 E/I/H 利用率门控 | 全图共享 \(\kappa\) loss-trend 调整 |
| Message source | 仅重构子图中被选邻居；其他节点可能不进训练图 | 全图两个增强视图 | 全图两个增强视图 |
| 传统真实节点负样本 | 保留，但仅中心节点互为负样本 | 保留，active 真实节点子集 | 论文保留，active 真实节点子集；代码损失与论文不一致 |
| 直接改变的角色 | Anchor 与 key 同时缩小 | 主要改变 negative key | 主要改变 negative key |
| 代码状态 | 已静态核查；原地增强导致双视图 alias 疑点 | 未取得官方代码 | 已静态核查；多个实现/协议风险，未运行 |
| 下游评价 | 固定 encoder embedding + LR；论文/代码 split 不同 | 论文冻结 embedding + LR；无代码 | 论文 frozen linear；公开代码跨 epoch 使用 test F1 选最佳结果 |

## 7. 节点参与的真实作用：跨论文认识

### 7.1 Anchor 曝光与 key 曝光不能合并成一个节点参与量

E2Neg 选中心时，同时决定：
- 哪些节点产生自己的 anchor loss；
- 哪些节点可以成为其他中心的 negative key；
- 哪些节点仅作为消息来源。

AdNGCL/NegAmplify 则保留所有 anchor，只改变每个 anchor 当前使用的 key。它们并没有减少某些节点自己的 anchor loss。

因此“负样本数量减少”有两种完全不同的实现：
1. 全局减少参与对比的节点集合（E2Neg：anchor 和 key 同时减少）；
2. 保留所有 anchor，只减少每个 anchor 的 active negative key（AdNGCL/NegAmplify）。

### 7.2 Key 曝光是节点对层面的，不是节点固有的全局标签

对节点 \(j\)，可以定义其在一个 epoch 中作为 negative key 被多少 anchor 选中的计数：
\[
E_j^{(t)}=\sum_i \mathbf{1}[j\in A_i^{(t)}].
\]
这个量是本轮用于解释参与机制的分析记号，不是三篇论文提出的指标。

- AdNGCL/NegAmplify 的每个 anchor 都可能有不同的 active set，因此 \(E_j^{(t)}\) 可能在节点间不同；
- 即使每个 anchor 使用相同数量的负样本，某些节点也可能被很多 anchor 选中，另一些节点很少被选中；
- 一个节点作为 key 曝光少，不代表它自己的 anchor loss 少，也不代表它不通过 GNN 传播影响其他节点。

三篇论文都没有系统报告这种跨 anchor 的累计 key exposure 分布，也没有把它与节点自身 anchor loss、表示变化和冻结分类收益联系起来。这是一个值得继续理解的评价缺口，但不等于已确认的创新空白。

### 7.3 Message source 的参与不能自动等同于直接节点学习

E2Neg 最能说明这一点：非中心邻居的输入特征被中心 GCN 聚合，影响中心表示和共享参数梯度；但非中心节点自己的输出表示不进入 InfoNCE。其他没有进入任何中心子图的节点甚至不参与预训练编码。

AdNGCL/NegAmplify 则是全图编码：即使节点 \(j\) 没有进入 anchor \(i\) 的 active negative set，它仍可作为自己的 anchor、positive pair、其他 anchor 的 key，并通过全图消息传播参与表示形成。

因此应分别统计：
- 直接产生 anchor loss 的参与；
- 被其他 anchor 作为 positive/negative key 的参与；
- 作为消息来源影响其他节点表示的参与；
- 训练中完全没有进入当前计算图的节点。

不能把这四者都称为“节点被采样/未采样”。

## 8. 当前任务适配与证据边界

| 任务要求 | E2Neg | AdNGCL v2 | NegAmplify |
|---|---|---|---|
| 无真实标签预训练 | 是；谱聚类/中心选择使用图结构谱特征 | 是；难度和调度由表示相似度/训练损失形成 | 论文是；相似度与 loss trend 不用标签 |
| 未知真实类别数 | 方法不直接输入类别数；`cluster=50` 是谱簇数超参数 | 是；不依赖真实类别数 | 是；不依赖真实类别数 |
| 保留真实节点级负样本 | 是，但只用中心节点集合 | 是，active subset | 论文是，代码实现有损失项差异 |
| 冻结表示线性分类 | 是；代码在原图提取 encoder embedding 后 LR | 论文是；无官方代码 | 论文是；代码 test-guided 选 epoch |
| 公开实现可信度 | 原地增强 alias 影响双视图；论文/代码 split 不同 | 无代码，不能做实现审计 | 当前脚本正项分母掩码、pool 切片、损失项、步长和 test selection 有风险 |

三者都不是完全无负样本范式。E2Neg 保留真实节点负样本，但显著缩小其节点集合；AdNGCL 和 NegAmplify 保留全体节点作为 anchor，但只让部分真实节点 key 进入每个 anchor 的分母。

## 9. 本轮独立判断与下一步

### 已经理解较充分的部分

1. Anchor sampling 与 negative key sampling 是不同机制。E2Neg 同时改变二者；AdNGCL/NegAmplify 保留所有 anchor。
2. 一个节点不进入某个 anchor 的 active negative set，不等于它全局退出训练；在 AdNGCL/NegAmplify 中它仍可作为自己的 anchor/positive、其他 anchor 的 key 和 GNN 消息来源。
3. E2Neg 的非中心邻居是 message source，而不是直接对比对象；未进入任何中心子图的节点在预训练中可能完全不参与。
4. AdNGCL 的候选身份是 per-anchor，HANS 的预算日程是全图共享；不能称为逐节点学习进展调度。
5. NegAmplify 的难度池按每个 anchor 的相似度排序形成，但采样比例和 loss-trend 调度是全局共享；不是节点难度分组后只训练某些节点。
6. “负样本数量”至少需要区分全局候选容量、每 anchor 候选池、active key 数、anchor 数和跨 anchor 累计 key exposure。

### 尚未解决的部分

- E2Neg 的中心选择、anchor 缩减、key 缩减、重构拓扑和增强同时变化，作者消融没有完整分离这些因素；公开代码的双视图 alias 问题也使实际实现可信度不足。
- AdNGCL/NegAmplify 的 active key 曝光虽按 anchor 变化，但它们没有报告每个节点跨 anchor 的累计 key exposure，以及该曝光与节点自己的 anchor loss/冻结分类表现之间的关系。
- AdNGCL HANS 使用全图平均类别响应，可能掩盖 anchor 之间的异质性；它不是逐节点预算。
- NegAmplify 公开代码与论文损失、难度池边界、采样步长和模型选择协议不完全一致；论文整体结果不能直接视为当前公开脚本可复现。
- 三篇论文均没有直接说明某个节点作为 anchor、key 和 message source 的综合参与如何影响其自身及其他节点的最终表示。

### 下一步建议

不立即设计新的采样器或节点曝光模块。建议先把本轮与上一轮 POT/HCHSM/GRADE 比较放在一起，做一次跨论文机制综合：
1. 训练信号差异（POT、HCHSM、GRADE）；
2. Anchor/Key/Message source 的参与组织（E2Neg、AdNGCL、NegAmplify）；
3. 节点训练代理、实际参与作用、表示变化和冻结分类结果之间的证据链。

综合后再判断：节点参与方式是否存在一个值得继续研究的具体问题，还是应该转向表示路径、关系反馈等其他研究入口。不能仅凭当前缺少累计 key exposure 统计就宣布发现创新空白。

本轮没有设计新方法、没有运行实验、没有选择正式研究方向。
