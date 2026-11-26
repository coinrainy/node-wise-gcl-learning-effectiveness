# 第四阶段第二轮：Suitable 实验与已有 GCL 研究的交叉整合

日期：2026-11-26  
研究仓库分支：phase2/integrated-review  
本报告所依据的研究仓库版本：f6f558f36a9de1d4279a73fd05f4c155005d4289  
实验仓库分支：coinrainy/Suitable，codex/cora-relations-training  
本报告所依据的实验仓库版本：f2619e349ed1d00b4f915194392b3f4c884a7914

## 0. 本轮范围与结论口径

本轮将第三阶段 A、B 两条文献路线及其综合成果，与 Suitable 实验分支的主要实验系列交叉比较。没有进行大规模文献搜索，没有新增训练实验，也没有设计新方法。

重点核对了：

- 研究仓库中的 A/B 路线综合报告、论文持续改进案例、关系证据与表示协调评估、第四阶段问题图谱；
- Suitable 的初始关系增强、正负关系角色消融、pairwise attraction、anchor allocation、上下文表示过滤、contextual positive、context teacher、跨数据集迁移、梯度诊断、Kernel DU 和最新 masked-attribute pair utility；
- N2N、AUAR、Architecture Matters 的原论文及可获得的官方实现；Kernel DU 的 ICML 2023 原论文和官方实现。

本报告区分四种判断：

1. **论文事实**：由原论文或官方代码支持；
2. **实验观察**：Suitable 已有结果实际测得的现象；
3. **机制解释**：对实验和论文机制的分析，不等于作者已证明的结论；
4. **待验证空间**：现有证据尚不能回答的问题，不自动代表创新空白。

特别注意：Suitable 后期大量实验明确标记 test_guided_development=true。它们可以作为探索性机制证据，但不能作为独立盲测或最终论文性能结论。公共划分实验使用的是同一批已训练编码器，也不是未见节点或独立图测试。

---

## 1. 本轮最重要的总体判断

### 1.1 Contextual positive 的一般思想已有直接先例，但 Suitable 的具体实现并不等同于已有方法

Suitable 将同一节点在另一视图中的正样本表示，从原始节点表示改成固定图上下文算子作用后的表示：

\[
h_i^{(1)} \longleftrightarrow c_i^{(2)}, \qquad
c_i^{(2)}=T(H^{(2)})_i
\]

其他节点仍使用原始表示作为负样本候选，投影空间的 GRACE 对比目标继续保留。

这属于节点—邻域/节点—上下文对齐的范畴。N2N 已明确使用节点表示与邻域表示构成正样本对，并保留其他节点作为负样本。因此，不能把“将节点与上下文表示对齐”本身作为新贡献。

但 N2N 与 Suitable 的目标表示构造不同：

- N2N 通过拓扑结构依赖选择局部邻居，再对邻居表示进行采样或聚合；
- Suitable 使用图扩散属性构造全图线性核，再通过核岭估计将 GCN 节点表示映射为每个节点的上下文表示；
- N2N 原始方法使用单视图节点—邻域对齐；Suitable 保留两个增强视图、GRACE 投影空间目标，并在编码器空间替换同节点正样本表示。

因此，N2N 是直接的概念先例，但没有完全覆盖 Suitable 的具体算子和完整训练组合。这个差异值得记录，却不能仅凭实现形式不同就认定为独立贡献。

### 1.2 Suitable 的上下文算子与 Kernel DU 的先验核估计具有明确的数学联系

这是最新实验核查带来的重要认识。

Suitable 的 context projection 不是一个与 Kernel DU 无关的新型表示算子。其核心是对固定图属性核进行中心化、谱分解和 ridge shrinkage：

\[
T(H)=\bar H+
U\operatorname{diag}\left(
\frac{\sigma_k}{\sigma_k+\rho}
\right)U^\top(H-\bar H)
\]

这正是线性核条件均值估计器的一种形式。Suitable 最新的 Kernel DU 数值核查，将其与原始 Kernel DU 的核岭 centroid estimator 对照，在 toy linear-kernel 设置下得到：

- estimator 最大误差：\(6.94\times10^{-16}\)；
- estimator 输入梯度最大误差：\(2.22\times10^{-16}\)；
- uniformity loss 数值误差：0；
- uniformity loss 梯度最大误差：\(5.55\times10^{-17}\)。

因此，**上下文估计器与 Kernel DU 的核估计机制属于同一数学家族**。Suitable 的具体差异在于：先验核来自图扩散节点属性，采用中心化的线性核和全图节点算子，并将估计结果用于节点级 GCL，而不是图像级弱属性对比学习。当前算子由整张图的所有节点共同构造，是传导式全图算子，不是局部邻居聚合；对大图计算扩展和新节点归纳应用尚未验证。

### 1.3 正负样本作用位置的差异已有直接 GCL 先例

Suitable 的 context-role 2×2 实验分别改变正样本目标和负样本候选。它的实验结果有价值，但“正向和负向关系需要独立判断”并不是新发现。

Node Similarity 已经将正样本和负样本相似度权重分开处理，并通过 P-only、N-only、P+N 等对照展示不同作用位置的效果差异。Suitable 的新增价值是把这种角色分解应用于上下文表示目标，而不是首次发现正负关系可以独立作用。

### 1.4 节点特定权重、梯度效用与节点实际学习效果不能画等号

Suitable 的 anchor allocation、anchor conflict、positive-gradient selection 和 masked-attribute pair utility，提供了不同层次的节点级诊断。

它们分别测量：

- 固定关系算子的节点自依赖权重；
- 不同目标在当前模型状态下的梯度冲突；
- 梯度条件下的候选正关系；
- 某个辅助重构目标的局部梯度对节点对相似度的影响。

这些指标都不等于节点在完整训练过程中实际获得的学习效果，更不自动等于冻结表示分类收益。

最新 masked-attribute pair utility 还提供了一个直接反例：能够改善掩蔽属性重构的一阶梯度方向，并没有选出更高同类纯度的节点对。

### 1.5 当前最有价值的成果是机制认识，而不是已确认的新方法

Contextual positive 有 Cora 上较稳定的探索性收益，但跨数据集收益很弱；pairwise attraction 有明显的优化交互问题；静态 anchor 权重没有稳定超过均匀分配；Kernel DU 的目标替换只有单种子、跨数据集结果相反；masked-attribute utility 是冻结模型诊断，没有训练收益结果。

目前没有一项实验足以被确定为已经验证的通用新 GCL 方法。

---

## 2. Suitable 实验按完整 GCL 机制重新归类

以下不按实验文件夹顺序排列，而按它们改变完整 GCL 框架的哪个环节归类。

| 实验系列 | 实际改变 | 保留的原有机制 | 主要实验认识 | 文献关系 |
|---|---|---|---|---|
| Reciprocal Top-k relations | 用扩散属性相似度及 EMA 表示构造正关系、负样本排除关系 | GRACE 双视图、投影空间 InfoNCE、节点级负样本 | Cora 有收益，原样迁移 CiteSeer 失败 | Node Similarity、HomoGCL、GRAPE、FD4GCL 等已有关系估计与角色操作 |
| Positive/negative role factorial | 分别改变正样本目标和负样本候选的表示来源 | 节点级 anchor、跨视图对比、传统负样本 | Cora 更支持 positive-only；CiteSeer 的差异很小，both 有小幅优势 | Node Similarity 的 P-only/N-only/P+N 直接先例 |
| Pairwise attraction | 用固定关系矩阵在编码器表示上增加节点间吸引 | 原始节点对比目标和负样本仍保留 | 种子和数据集依赖明显，部分设置出现强梯度冲突 | MGRD 的局部流形约束、N2N 的节点—邻域对齐，以及其他关系正则化工作 |
| Anchor allocation | 用关系算子的对角自依赖权重缩放每个 anchor 的损失 | 节点级正负样本、原始编码器与投影头 | Cora 上自依赖分配没有超过均匀关系权重；CiteSeer 收益很小 | 节点特定损失权重、Node Similarity 的 anchor 权重、ASPECT 的节点特定表示门控 |
| Context filtering | 用固定图属性核过滤冻结 GCN 表示 | 编码器不变，最终仍做冻结分类 | 后处理有时改善分类，但不等于 GCL 参数学习变好 | 图滤波、属性/结构表示协调及 Kernel DU 的先验核估计 |
| Context teacher | 让编码器直接拟合上下文表示 | GCN 主干、原始投影对比和节点负样本 | 直接教师回归没有稳定收益；正确上下文优于置换上下文，但不优于原始训练后过滤 | Str-GCL、LCN 等辅助训练信号/中间层目标的邻近先例 |
| Contextual positive | 将同节点正样本表示替换为固定上下文算子输出 | Anchor、原始节点负样本、投影空间 GRACE InfoNCE | Cora 有积极证据，CiteSeer、Photo、PubMed 收益较弱 | N2N 是最直接概念先例；Kernel DU 提供核上下文估计来源 |
| Kernel DU objective | 将编码器空间 contextual-positive InfoNCE 替换为上下文 centroid uniformity | 投影空间 GRACE InfoNCE、节点级负样本仍保留在 Z 目标 | Cora 下降，CiteSeer 小幅提升；单种子，不能判断普遍效果 | Kernel DU 跨领域来源；Architecture Matters、AUAR 是 GCL 侧近邻先例 |
| Cross-predictive / observed-attribute objectives | 改变上下文教师或使用节点—属性关系目标 | 不同实验保留的节点级目标不同 | cross-fitted 教师没有稳定超过 raw context；observed-attribute 方案不保留原始节点—节点负样本框架 | 属性预测/节点—属性关系学习的邻近路线，不应直接并入当前核心任务 |
| Masked-attribute pair utility | 冻结 GCN，估计掩蔽属性重构梯度对节点对相似度的一阶影响 | 不训练新 GCN；原模型权重固定 | 梯度效用选出的节点对同类纯度明显低于属性/表示相似度控制 | 节点级训练代理、梯度贡献和关系质量的诊断证据，不是 GCL 方法 |

### 2.1 关系构造和正负样本组织

初始关系方法使用互为近邻 Top-10 正关系、Top-300 负样本排除关系。正关系由静态属性扩散分数与 EMA 编码器表示混合得到，并随训练更新；负样本排除关系保持静态。

它改变了关系来源与关系角色，但并没有改变标准节点级对比的基本任务。

这类设计在 B 路线中已有大量直接先例：

- Node Similarity：属性/PPR 相似度分别进入正负样本权重；
- HomoGCL：利用当前表示和邻居显著性构造软关系；
- GRAPE：通过自表达关系扩展正样本或屏蔽负样本；
- FD4GCL：用双条件判断重新组织正负关系；
- NCLA、N2N：将邻居或邻域表示引入正向对齐。

因此，Suitable 的 Top-k、EMA 更新和正负关系分离属于已有机制家族中的具体实现。当前实验没有证明这套关系构造本身具有独立的新颖性。

### 2.2 正样本和负样本的作用位置

context-role 2×2 是本项目中控制较好的机制实验之一。它保持同一数据集内的 GCN、增强、训练设置、H 权重、Z 负样本先验和初始种子一致，只改变上下文是否进入正样本目标和负样本候选。

10 个编码器种子的结果：

| 数据集 | Identity | Positive only | Negative only | Both context |
|---|---:|---:|---:|---:|
| Cora | 85.0844% | 85.5590% | 85.1112% | 85.4530% |
| CiteSeer | 73.8141% | 73.8802% | 73.8487% | 73.9587% |

Cora positive-only 比 identity 高 0.475 pp，10/10 种子提升；both 比 positive-only 低 0.106 pp。CiteSeer positive-only 只高 0.066 pp，both 比 positive-only 高 0.078 pp。

这支持“关系进入正样本目标”和“关系进入负样本集合”是不同的学习操作，而不是支持某种固定的正负组合。Node Similarity 已经有相似的角色分解实验，所以这里的贡献主要是具体上下文表示目标的增量证据。

### 2.3 Pairwise attraction 与 anchor allocation

Pairwise attraction 将关系矩阵直接作用于编码器表示，使关系较强的节点互相靠近。它与 N2N 的节点—邻域对齐、MGRD 的局部流形重构约束具有共同的关系保持动机，但具体损失不同。

Cora 上关系吸引梯度与 identity 对比梯度的参数级余弦大约为 -0.83 至 -0.88，关系梯度范数约为 identity 的 0.49–0.65；CiteSeer 上关系梯度明显更弱。更重要的是，Cora 的有益种子和有害种子都出现负余弦，所以“梯度冲突”本身不能解释种子间收益差异。

Anchor allocation 使用关系算子的对角自依赖权重缩放每个 anchor 的损失。该权重与 log degree 的相关系数约为 -0.851。五种子结果：

| 数据集 | Identity | Uniform relation | Self-dependence joint |
|---|---:|---:|---:|
| Cora | 85.3229% | 85.4659% | 85.4696% |
| CiteSeer | 73.4457% | 73.3466% | 73.4412% |

Cora 的自依赖分配只比均匀关系权重高 0.0037 pp；CiteSeer 比均匀权重高 0.0946 pp，但比 identity 低 0.0045 pp。它没有证明静态节点权重能有效识别节点学习效果。

这里还有一个完整 GCL 角色问题：损失权重只缩放该节点作为 anchor 的行，不会同步控制该节点作为其他 anchor 的 key、负样本或消息传播来源的总影响。因此，per-anchor weighting 不能直接代表 per-node total training exposure。

### 2.4 Contextual positive 与上下文教师

Contextual positive 的机制是：

\[
h_i^{(1)}\leftrightarrow T(H^{(2)})_i,\qquad
h_i^{(2)}\leftrightarrow T(H^{(1)})_i
\]

其他节点仍作为原始表示负样本；投影空间的 GRACE 目标保留。它改变的是同节点正样本表示，而不是增加正样本数量。

Matched role ablation 与简化版本的证据说明，Cora 上有积极效果；CiteSeer 的收益接近零。20 种子配置复核中，Cora method 与 identity 平均差约 +0.389 pp，19/20 种子为正；CiteSeer 约 +0.035 pp，14/20 为正。但该 20 种子 profile 的 H 权重和 readout 设置在数据集内并非完全匹配，因此应将 10 种子 matched factorial 作为更直接的机制证据，20 种子结果作为已选 profile 的扩展复核。

简化 plain GCN 版本五种子中，Cora 平均提升约 0.242 pp，3/5 种子为正；CiteSeer 平均下降约 0.056 pp，2/5 种子为正。Photo 单种子提升约 0.085 pp，PubMed 单种子提升约 0.115 pp，均不足以证明跨数据集稳定性。

上下文来源的两种子比较中，Cora 纯属性上下文已接近属性—结构联合上下文，纯结构上下文更弱。它提示当前结果可能主要来自属性核，而非已经证明结构和属性产生了稳定互补。

直接 context teacher regression 没有稳定改善 raw H；context 目标放入对比训练，也没有超过原始训练后再做同一过滤的结果。这说明“上下文过滤能改善冻结表示”和“让编码器拟合上下文能改善训练”是两个不同命题。

### 2.5 Kernel DU：新的目标替换实验

ICML 2023 Kernel DU 的核心不是简单加一个对齐损失，而是先用先验核估计每个样本的多视图 centroid，再只对不同样本的 centroids 做 uniformity。原论文明确指出，InfoNCE 的 positive 与 denominator 中的 negative/uniformity 存在耦合；Kernel DU 用 centroid uniformity 隐式实现正向对齐，不再显式优化同一样本的正样本项。

Suitable 的最新实验保留 GRACE 投影空间 InfoNCE，只把编码器空间 contextual-positive InfoNCE 替换为 Kernel DU centroid uniformity。因此，它是一个 H-space 目标替换实验，而不是整个 GCL 方法变成 positive-free。

结果：

| 数据集 | Identity | Contextual positive H objective | Kernel DU H objective |
|---|---:|---:|---:|
| Cora | 85.2260% | 85.7518% | 84.7279% |
| CiteSeer | 73.7063% | 73.6725% | 73.7852% |

Kernel DU 相对 contextual positive：Cora -1.024 pp，CiteSeer +0.113 pp。每个数据集只有一个编码器种子，且 test-guided development=true，不能据此判断方法优劣。

梯度校准也有重要限制：初始审计发现 H 目标的参数梯度平方范数几乎被 bias 参数主导（Cora 100%，CiteSeer 99.8%）。因此后续控制只在初始状态匹配非 bias 参数梯度，缩放系数分别为 0.5488 和 0.4455；它没有匹配 bias 梯度，也没有在训练中动态维持梯度尺度。不能把这组实验称为完整梯度匹配控制。

---

## 3. 与已有 GCL 论文的最近关系

### 3.1 N2N：Contextual positive 的最直接概念先例

论文：Dong et al., *Self-Supervised Node Representation Learning via Node-to-Neighbourhood Alignment*, TPAMI 2024。  
论文：[DOI](https://doi.org/10.1109/TPAMI.2024.3358541)  
官方实现：[dongwei156/n2n](https://github.com/dongwei156/n2n)

N2N 不是简单把邻居当成额外正样本。它使用 TAPS 根据图结构依赖选取邻居，再形成节点的邻域表示；节点表示与邻域表示组成正样本对，其他节点表示作为负样本。这与 Suitable 将节点 anchor 对齐到上下文目标的核心关系最接近。

两者差异：

| 维度 | N2N | Suitable contextual positive |
|---|---|---|
| 正样本对象 | 结构依赖选择的邻域节点/聚合表示 | 同一节点经固定全图核算子变换后的表示 |
| 关系来源 | 图拓扑邻域结构依赖 | 图扩散属性核 |
| 编码器 | 原始 N2N 使用 MLP 处理节点与邻域输入 | GCN + 双视图增强 |
| 负样本 | 其他节点表示 | 其他节点的原始表示 |
| 视图机制 | 原始 N2N 不等同 GRACE 双视图增强 | 保留 GRACE 双视图和投影目标 |
| 任务边界 | 论文概念为自监督；官方代码需额外审查 | Suitable 训练未用标签或类别数 |

官方 N2N 代码静态检查发现：unsupervised_representation_learning_main.py 从标签数组获得 num_classes，创建 num_classes 维输出层，并将 y_pred_training 纳入预训练 loss；最终 unsupervised_learning 还返回该输出作为表示。因此，公开代码按当前实现会将类别数带入预训练模型结构/目标，不能直接作为满足未知类别数约束的干净实现。这个代码边界不否定 N2N 的论文思想，但必须在任务适配判断中说明。NF-N2N 是 negative-free 分支，不满足保留传统负样本的要求。

结论：N2N 已覆盖“节点与邻域表示对齐”的宽泛想法。Suitable 的全图属性核上下文目标是不同实现，但不能仅以局部邻域聚合与全图核估计不同就认定创新。需要证明这种目标构造改变了什么学习过程，并带来稳定、不可由普通图滤波或已有邻域聚合解释的收益。

### 3.2 Node Similarity：正负关系角色独立处理的直接先例

Node Similarity 使用属性相似度和 PPR/结构相似度分别参与正、负样本权重，并通过消融比较 P-only、N-only、P+N。它没有把关系权重解释成同类概率，而是独立控制不同关系角色。

Suitable 的 2×2 context-role 实验与这一机制设计原则直接对应：上下文进入正样本目标和负样本候选时效果不同，不能默认两者必须对称使用。

差异在于，Node Similarity 主要改变现有 pair 的权重；Suitable positive-only 则改变正样本 key 的表示本身。前者是关系加权，后者是正样本目标表示变换。二者不应混为同一个方法，但“正负作用位置需独立评估”已有直接先例。

### 3.3 MGRD、N2N 与 pairwise attraction

MGRD 的局部流形重构约束与 Suitable pairwise attraction 都希望关系结构影响表示几何，但 MGRD 不是简单把相似节点直接拉近：它将 LLE 局部重构约束放入 shared representation，并结合 residual complementary representation、跨视图一致性和去相关目标。

Suitable 的 attraction 是更直接的非负关系加权余弦吸引项，没有 MGRD 的表示分解和完整目标协调。因此，MGRD 是局部关系正则化的部分先例，不是完全等价方法。

这也说明 Suitable 当前 pairwise attraction 的失败不能用来否定所有局部流形或关系正则化。它只说明当前直接吸引项在已有配置中存在优化冲突和收益不稳定。

### 3.4 Architecture Matters：GCL 中 positive-free uniformity 的直接先例

论文：Guo et al., NeurIPS 2023, *Architecture Matters: Uncovering Implicit Mechanisms in Graph Contrastive Learning*。  
论文：[NeurIPS PDF](https://papers.nips.cc/paper_files/paper/2023/file/5acf5a0ee5c17d372bfe7fdaeffd6e33-Paper-Conference.pdf)  
官方代码：[PKU-ML/ArchitectureMattersGCL](https://github.com/PKU-ML/ArchitectureMattersGCL)

作者对 GRACE 等 GCL 方法直接移除显式 positive 项，保留 all-node uniformity/negative interactions，发现 GCN 的消息传播可隐式产生邻居对齐。其结果具有数据集依赖性：GRACE 的 NO Pos 在 Cora 低于 Contrast，但 CiteSeer 基本持平；其他数据集也有不同结果。

这与 Suitable 的 Kernel DU H-space 目标替换高度相关。两者都说明：编码器空间不一定必须显式保留同节点正样本目标，图传播和其他目标可能提供部分对齐作用。

但两者也不同：

- Architecture Matters 研究整个 GCL 目标的 positive-free 变体，保留节点级负样本；
- Suitable 只替换 H-space 目标，Z-space GRACE InfoNCE 仍保留显式 positive 和 negative；
- Architecture Matters 的隐式对齐来自 GCN 消息传播；Suitable 还通过固定属性核上下文估计形成 centroids。

因此，Kernel DU 在 GCL 中应用 uniformity 并不是首次出现 positive-free GCL 目标；它的具体差异是 prior-kernel context centroids 和 H/Z 双空间组合，但目前只有单种子混合结果。

### 3.5 AUAR：节点—cluster centroid 对齐和 uniformity 的邻近先例

论文：*Towards Alignment-Uniformity Aware Representation in Graph Contrastive Learning*, WSDM 2024。  
论文：[ACM DOI](https://doi.org/10.1145/3616855.3635789)

AUAR 使用 GMCN/AGSF 形成多通道节点表示和自适应图信号过滤，并包含节点—cluster centroid intra-alignment、跨通道同节点 inter-alignment，以及节点到 cluster centroid 的 uniformity 目标。

它与 Kernel DU 的共同点是：不只依赖标准同节点正样本，而是让 centroid 参与对齐和 uniformity。

但两者的 centroid 含义不同：

- AUAR 的 centroid 是共享给一组节点的 cluster prototype；
- Kernel DU 的 centroid 是每个原始样本自己的多视图表示经先验核估计后的条件均值；
- Suitable 的 T(H) 是每个节点一个由全图属性核得到的上下文表示，不是聚类中心。

AUAR 作者称其不进行 negative sampling，但 inter-alignment 的分母对所有节点表示求和，其他节点仍然作为对比候选。它还使用 C 个 cluster centroids；当前核查没有确认 C 是否独立于真实类别数确定，因此不将其认定为完全符合未知类别数约束的直接方法。其公开结果采用不同的训练/评价协议，不能与 Suitable 数值直接比较。

### 3.6 ASP、FB-GCL、Str-GCL、LCN、ASPECT：表示来源与辅助信号

A 路线的研究已经说明，属性、结构、辅助规则和不同 GNN 层可以通过不同方式参与最终表示：

- ASP 2023/2025 的变化不是简单增加一个视图，而是改变属性与局部结构先分开对齐还是先聚合再对比；
- FB-GCL、MUL 等研究不同来源表示的共享、互补与协调；
- Str-GCL 使用辅助规则表示影响主 GNN 训练，但最终只读 GNN 表示；
- LCN 通过浅层/深层表示的不同对比目标影响最终深层读出；
- ASPECT 使用节点条件化门控选择不同频率表示。

这些工作说明，Suitable 的固定上下文过滤、context teacher、contextual positive 和最终特征拼接应分别分析。它们并不是同一机制。

特别是，Suitable 的直接 context teacher regression 没有稳定收益，不能据此否定 Str-GCL 这类辅助分支，因为 Str-GCL 的规则表示训练、分布匹配和主编码器共享参数路径与直接回归 T(H) 不同。

---

## 4. 与第四阶段“节点间学习效果”问题图谱的联系

本轮交叉整合不改变已审核的五个问题群，而是补充它们的实验依据。

| 第四阶段问题群 | Suitable 可提供的证据 | 当前证据边界 |
|---|---|---|
| Q1 结构/群体条件 | 属性扩散关系、结构/属性上下文来源、度数与自依赖权重 | 主要是全图关系与总体指标；尚无充分节点级受益分析 |
| Q2 关系构成 | 正负关系构造、contextual positive、pairwise attraction、masked-attribute utility | 已比较多种关系进入方式，但代理关系是否改善最终表示仍需独立验证 |
| Q3 角色/参与曝光 | positive/negative role factorial、anchor loss weighting、pairwise endpoint gradient | per-anchor weighting 不等于节点作为 anchor、key、消息源和关系端点的总参与量 |
| Q4 表示路径/辅助目标 | context filtering、context teacher、contextual positive、Kernel DU H objective | 已有后处理和训练目标差异证据，但没有形成统一的节点级效果解释 |
| Q5 当前状态/历史反馈 | EMA 正关系、梯度快照、JVP utility、动态负样本几何 | 多数是静态或单时刻代理，不是同一节点的完整训练轨迹 |

### 4.1 对 Q3 的一个重要补充：per-anchor 权重不等于 per-node total influence

InfoNCE 中同一节点可能同时作为 anchor、positive key、negative key，并通过共享 GNN 参与其他节点的消息传播。

Suitable 的 anchor allocation 只改变该节点作为 anchor 的损失权重；节点作为其他 anchor 的 key 仍会参与对应分母。Pairwise attraction 又让节点同时作为关系两端参与梯度。

因此，不能将一个节点的 anchor loss、anchor weight 或 anchor gradient 直接视为该节点的总训练贡献。

这与第四阶段问题图谱中的 anchor/key/shared encoder 耦合维度一致，也是本次实验整合后更清楚的一项机制认识。

### 4.2 对 Q5 的一个重要补充：梯度效用代理取决于它优化的任务

最新 masked-attribute pair utility 冻结已有 GCN，先通过掩蔽属性重构损失得到参考参数梯度，再通过 encoder JVP 计算该梯度方向对节点对余弦相似度的一阶影响：

\[
s_{ij}=-\left(
\dot u_i^\top u_j+u_i^\top\dot u_j
\right)
\]

正分数表示沿该重构目标的梯度下降方向，节点对余弦相似度的一阶变化倾向于增加。它不是 Adam 实际更新，也不是下游分类效用。

Cora 选出的 12,518 对中，测试两端均可见的 pair purity 为 40.11%；属性余弦控制为 58.89%，embedding cosine 为 82.34%。CiteSeer 分别为 33.71%、60.77%、68.96%。在固定 embedding 最近邻中，正 utility pair 的共同 anchor 平均纯度还略低于非正 utility pair。

该诊断没有训练 GCN、没有分类器拟合、没有在候选生成或打分中使用标签；标签仅用于事后测试端点语义纯度。六组抽样节点对的直接参数梯度内积与 JVP attraction score 数值一致，最大误差约为 Cora 1.1e-11、CiteSeer 1.9e-12，说明分数计算本身通过了局部数值核验。参考梯度的 bias 参数平方范数占比约为 Cora 99.18%、CiteSeer 99.32%。因此，低纯度结果不能简单归咎于 JVP 公式实现错误；更直接的解释是该梯度方向优化的是掩蔽属性重构，而不是语义同类或冻结分类。它更适合被视为“辅助重构目标下的局部梯度效用”反例，而不是节点语义价值或学习进展估计。

这项结果支持第四阶段的一条重要原则：训练代理必须验证它与目标学习效果之间的关系，不能只因为它来自梯度或优化过程，就将其命名为节点 utility。

---

## 5. 哪些研究空间已经有充分先例，哪些仍有空间

| 宽泛研究思想 | 已有覆盖 | Suitable 提供的新增证据 | 当前判断 |
|---|---|---|---|
| 节点—邻域/上下文对齐 | N2N 直接先例；NCLA/HomoGCL 等邻居正关系先例 | 全图属性核上下文作为同节点正目标，Cora 有积极探索结果 | 宽泛思想已有先例；具体目标构造仍可研究，但不能以“首次节点—上下文对齐”作为贡献 |
| 正负关系独立组织 | Node Similarity、GRAPE、FD4GCL 等 | 上下文表示进入正负角色的 2×2 对照 | 角色差异已有先例；具体上下文表示的作用仍需解释 |
| 局部关系/流形约束 | MGRD、N2N 等 | 直接 pairwise attraction 的梯度冲突和种子差异 | 当前实现不值得继续堆叠；宽泛局部关系约束并未被证伪 |
| 先验核估计与 centroid uniformity | Kernel DU（跨领域）；Architecture Matters、AUAR（GCL 近邻） | 验证图属性线性核算子与 KDU estimator 等价，并做 H-space objective substitution | 广义目标已存在；当前图适配实验不足以支持独立贡献 |
| 节点特定损失权重 | Node Similarity、ASPECT 等邻近工作 | 自依赖对角权重与均匀/度数控制 | 静态权重不是学习进展；当前没有稳定增益 |
| 辅助表示影响主编码器 | Str-GCL、LCN、MGRD 等 | 直接 context teacher 回归没有稳定收益 | 不应将某个教师损失失败推广为所有辅助信号无效 |
| 梯度效用或节点级代理 | POT、HCHSM 等作者定义代理；其他优化诊断 | anchor conflict、positive-gradient selection、masked-attribute JVP utility | 代理与分类收益之间缺少可靠映射；这仍是值得研究的证据问题，而不是已验证方法 |
| 同一节点的训练历史反馈 | IFL-GCL、CaliGCL、PiGCL 等邻近工作 | Suitable 主要有 EMA 关系更新和单时刻梯度诊断 | 没有直接验证同一节点完整训练轨迹对后续学习的增量价值 |

### 5.1 不能据此关闭的方向

- N2N 已经研究节点—邻域对齐，不代表所有上下文目标构造都已解决；
- Node Similarity 已经区分正负关系，不代表所有关系如何进入节点表示学习都已覆盖；
- MGRD 已有局部流形约束，不代表当前 pairwise attraction 的失败否定了所有关系正则化；
- Architecture Matters 已经研究 positive-free GCL，不代表任何上下文 centroid uniformity 目标都被完全覆盖；
- Suitable 的静态权重未改善结果，不代表动态节点参与、key exposure 或训练历史反馈没有研究价值。

反过来，也不能因为 Suitable 的实现与论文存在形式差异，就自动把差异视为有意义的创新。

---

## 6. 证据质量、任务适配与不能作出的主张

### 6.1 Suitable 实验的任务适配

多数核心 GCL 训练没有使用真实标签或真实类别数，保留了节点级负样本，评价也使用冻结表示分类。Contextual positive 的训练目标符合当前任务约束。

但以下实验应单独定位：

- 最初 Cora 最终组合包含固定 PPR 属性特征拼接，不能将全部提升归因于 GCL 编码器；
- observed-attribute GCL 使用节点—属性关系目标，不再保留原始节点—节点负样本框架，不属于当前核心任务的直接候选；
- Kernel DU 只替换 H-space 目标，Z-space GRACE 仍保留节点级正负样本；
- masked-attribute pair utility 是冻结编码器诊断，不是训练方法，也没有测量分类准确率。

### 6.2 测试集参与开发

Suitable 的实验配置多次明确记录 test_guided_development=true。Cora 85.6873% 是被开发流程选中的 seed 0 结果，五种子平均约 85.4474%；20 种子 contextual-positive 配置也使用此前测试结果参与选择。

公共划分结果使用同一批已训练编码器，没有重新训练或按公共划分结果调参，因此是额外评价协议，不是独立盲测或新节点测试。

本报告使用这些结果来理解机制和提出研究问题，不将其作为论文最终泛化性能证据。

### 6.3 论文比较中的协议差异

N2N、AUAR、Architecture Matters、MGRD 等论文使用不同编码器、训练预算、数据划分和 readout。它们适合做机制比较，不能把各自论文报告的准确率与 Suitable 数字直接排名。

N2N 官方代码的类别数使用、AUAR 的 cluster 数设置，都需要在任务适配时单独说明，不能只凭论文标题或摘要判断是否满足未知类别数约束。

### 6.4 不能作出的结论

当前证据不支持以下主张：

- Contextual positive 是首个节点—上下文对齐方法；
- KDU uniformity 是首个在 GCL 中移除显式 positive 的目标；
- pairwise attraction 的负梯度余弦已经证明它导致分类下降；
- 自依赖权重可以测量节点学习效果；
- masked-attribute gradient utility 能识别有价值的同类正样本；
- Cora 上的收益证明方法适用于一般同配属性图；
- 20 个编码器种子或公共划分自动消除了 test-guided selection 的偏差。

---

## 7. 本轮保留的研究认识与暂缓项

### 保留为研究知识

1. 正样本目标、负样本候选、节点间约束和 centroid uniformity 是不同的 GCL 作用位置，不能用“关系增强”概括。
2. 节点—上下文正样本表示有 N2N 直接先例；Suitable 的全图属性核目标是一个不同实现，不是全新宽泛思想。
3. Context operator 与 Kernel DU 的线性核条件均值估计器属于同一数学机制家族。
4. 节点作为 anchor、key、关系端点和消息来源的总参与，与单独的 anchor 权重不同。
5. 辅助任务梯度效用可能与同类关系或冻结分类收益不一致；必须明确代理所针对的目标。
6. 训练期辅助信号、上下文后处理、正样本目标变换和最终特征拼接需要分开评价。

### 暂缓当前具体实现

- 不继续堆叠当前 pairwise attraction 权重变体；
- 不把静态自依赖对角权重当成节点学习进展指标；
- 不因一两个种子的结果继续扩展 Kernel DU objective 搜索；
- 不继续把 masked-attribute reconstruction utility 当成正样本质量或分类 utility；
- 不把 contextual positive 直接确定为论文方法；
- 不把 observed-attribute GCL 作为当前保留节点级负样本任务的核心候选。

这些是对具体实现的阶段性判断，不是对整个研究问题的关闭。

---

## 8. 当前仍值得比较的研究空间（不进入方法设计）

本轮整合后，仍有四类尚未回答的问题：

1. **节点对齐目标与关系表示的区别。** 已有方法覆盖节点—邻居、节点—cluster centroid、节点—上下文等不同正向目标；但在共享 GNN、双视图和节点级负样本同时存在时，各目标怎样改变 anchor/key 的实际梯度作用，仍需基于现有文献进一步比较。
2. **节点总参与影响如何形成。** Per-anchor loss weighting、负样本 key 预算、pairwise relation endpoint 和 GNN message source 是不同参与角色。Suitable 已说明只改变 anchor 权重并不能代表总影响，但尚未形成统一证据。
3. **训练代理与冻结分类之间的关系。** POT、HCHSM、gradient utility、masked reconstruction utility 测量不同对象；现有证据还不能说明哪些代理能可靠预测节点的最终学习收益。
4. **当前状态与历史轨迹的区别。** EMA、单时刻梯度、关系更新和真正的同一节点训练历史不是一回事。Suitable 的实验主要提供当前状态/静态关系证据，没有验证历史轨迹的独立增量价值。

这四类问题是后续比较入口，不是已经选定的研究方向或方法方案。

---

## 9. 本轮最终结论

本轮没有确定一个新方法，也没有关闭 Contextual Positive 或其他宽泛研究方向。

最重要的修正是：

- Contextual positive 的宽泛思想已有 N2N 直接先例；
- Suitable 的上下文算子本身与 Kernel DU 的先验核估计存在严格数学联系；
- Kernel DU 的 uniformity 目标在 GCL 中已有 positive-free uniformity 先例；
- 正负角色独立处理已有 Node Similarity 等直接先例；
- Suitable 的节点特定权重和梯度代理尚未证明它们测量了真实节点学习效果。

因此，Suitable 实验更适合被视为对若干已有学习机制的具体组合、对照和反例证据。它们可以帮助我们理解节点关系、表示目标、anchor/key 角色与训练过程之间的联系，但目前没有足够证据将某个组合直接认定为独立论文贡献。

第四阶段仍以“同一自监督学习机制作用于不同节点时，学习效果如何形成、怎样影响最终表示”为研究主题。A/B 继续作为文献知识视角，不要求交叉组合，也不把 Suitable 中表现较好的某个机制自动提升为主线。

最终研究方向由用户决定。

---

## 10. 主要原始资料

### 研究仓库

- [A 路线综合](PHASE3_A_SYNTHESIS_2026-11-26.md)
- [B 路线综合](PHASE3_B_SYNTHESIS_2026-11-26.md)
- [GCL 论文持续改进案例](PHASE3_GCL_RESEARCH_PROGRESSION_STUDY_2026-11-26.md)
- [关系证据与表示协调评估](PHASE3_RELATION_EVIDENCE_REPRESENTATION_COORDINATION_ASSESSMENT_2026-11-26.md)
- [第四阶段问题图谱](PHASE4_NODE_WISE_LEARNING_EFFECTIVENESS_PROBLEM_MAP_2026-11-26.md)
- [学习机制索引](LEARNING_MECHANISM_INDEX.md)

### Suitable 关键实验

- [初始 Cora 关系配置与过程](https://github.com/coinrainy/Suitable/blob/codex/cora-relations-training/configs/cora_relations/experiment.json)
- [Cora 最终组合结果](https://github.com/coinrainy/Suitable/blob/codex/cora-relations-training/runs/cora_relations/final_results.json)
- [CiteSeer 精确迁移](https://github.com/coinrainy/Suitable/blob/codex/cora-relations-training/runs/citeseer_transfer/final_results.json)
- [正负角色 2×2 消融](https://github.com/coinrainy/Suitable/blob/codex/cora-relations-training/runs/context_roles/comparison.json)
- [20 种子 contextual-positive 复核](https://github.com/coinrainy/Suitable/blob/codex/cora-relations-training/runs/context_replication/comparison.json)
- [简化版本五种子对照](https://github.com/coinrainy/Suitable/blob/codex/cora-relations-training/runs/plain_context_role/five_seed_comparison.json)
- [Context teacher 训练对照](https://github.com/coinrainy/Suitable/blob/codex/cora-relations-training/runs/context_training/comparison.json)
- [Anchor allocation 五种子对照](https://github.com/coinrainy/Suitable/blob/codex/cora-relations-training/runs/anchor_stability/five_seed_comparison.json)
- [Anchor conflict 梯度诊断](https://github.com/coinrainy/Suitable/blob/codex/cora-relations-training/runs/anchor_conflict/comparison.json)
- [Kernel DU 算子与梯度核查](https://github.com/coinrainy/Suitable/blob/codex/cora-relations-training/runs/kernel_du_probe/results.json)
- [Kernel DU 初始梯度审计](https://github.com/coinrainy/Suitable/blob/codex/cora-relations-training/runs/kernel_du_probe/initial_norm_audit.json)
- [Kernel DU H-space 目标替换](https://github.com/coinrainy/Suitable/blob/codex/cora-relations-training/runs/kernel_du_context_control/paired_comparison.json)
- [Masked-attribute pair utility 诊断](https://github.com/coinrainy/Suitable/blob/codex/cora-relations-training/runs/masked_attribute_pair_utility/probe.json)
- [Masked-attribute 语义纯度诊断](https://github.com/coinrainy/Suitable/blob/codex/cora-relations-training/runs/masked_attribute_pair_utility/semantic_diagnostic.json)
- [固定邻居内部的 utility 正负对照](https://github.com/coinrainy/Suitable/blob/codex/cora-relations-training/runs/masked_attribute_pair_utility/within_neighbor_diagnostic.json)
- [额外公共划分评价](https://github.com/coinrainy/Suitable/blob/codex/cora-relations-training/runs/public_split/comparison.json)

### 外部论文与代码

- N2N TPAMI 2024：[论文 DOI](https://doi.org/10.1109/TPAMI.2024.3358541)；[官方代码](https://github.com/dongwei156/n2n)
- Kernel DU ICML 2023：[论文 PDF](https://proceedings.mlr.press/v202/dufumier23a/dufumier23a.pdf)；[官方代码](https://github.com/Duplums/contrastive-decoupled-uniformity)
- Architecture Matters NeurIPS 2023：[论文 PDF](https://papers.nips.cc/paper_files/paper/2023/file/5acf5a0ee5c17d372bfe7fdaeffd6e33-Paper-Conference.pdf)；[官方代码](https://github.com/PKU-ML/ArchitectureMattersGCL)
- AUAR WSDM 2024：[论文 DOI](https://doi.org/10.1145/3616855.3635789)
- URGC Information Sciences 2026：[出版社页面](https://www.sciencedirect.com/science/article/pii/S0020025526008145)，当前仍为摘要级参考，不据此作完整机制或任务适配结论。
