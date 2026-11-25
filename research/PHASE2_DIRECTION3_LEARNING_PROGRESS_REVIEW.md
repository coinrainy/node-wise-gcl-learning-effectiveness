# 候选一第二阶段：方向三——学习进展反馈机制深入研究

- 日期：2026-11-25
- 工作分支：phase2/direction-3
- 本轮起始分支 HEAD：0a2993749bd0bc6f8b0dca61a25e4f6477d8f3e4
- main HEAD：94b858de36efaeeb473d176aa981637a07f4f668
- 前序文档：
  - research/PHASE2_DIRECTION3_RESEARCH.md
  - research/PHASE2_DIRECTION3_HISTORICAL_FEEDBACK.md
  - research/PHASE2_DIRECTION3_TKC_DEEP_DIVE.md
  - research/PHASE2_DIRECTION3_GCL_BOUNDARY_REVIEW.md
- 本轮范围：DoCL 原论文和官方代码深入核查；补充其他领域的学习进展反馈机制；重新检查 GCL 节点级状态反馈的覆盖边界。
- 本轮未设计方法、未运行实验、未合并分支；未修改共享文件。

## 一、核心结论

本轮最重要的发现是：**DoCL 的核心并不是对样本损失做 EMA，也不是简单选择“当前困难但正在变容易”的样本；它试图选择那些当前仍有较大目标残差、且训练这些样本能沿着有利方向推动整体数据预测改善的样本。**

DoCL 的分数由两部分构成：
- 当前预测与真实目标之间的残差；
- 在全数据分布训练动态下，该样本预测输出的变化方向。

它通过残差与预测动态的内积，近似衡量一个样本对整体训练目标下降的贡献，并从 NTK 视角将其解释为样本梯度与其他样本梯度的对齐程度。

但本轮深入核查原文与官方实现后，发现 DoCL 的核心学习进展指标明确依赖真实目标：
- 回归版本使用 \(y-f(x)\)；
- 分类版本使用 one-hot 标签 \(y\) 与预测概率 \(p(x)\) 的残差；
- 官方代码直接读取训练集标签和类别数，并以 one-hot 标签残差计算样本分数；
- 可选的 self-supervised contrastive regularizer 默认权重为 0，且不改变 DoCL 样本选择分数对真实标签的依赖。

因此，**DoCL 不能直接迁移为无标签节点级 GCL 的学习进展反馈机制**。把分类残差简单替换成节点级 InfoNCE loss 或 loss 差分，并不保留 DoCL 原本的优化含义。

另一方面，本轮在已恢复的 GCL 文献池及定向检索中，尚未确认一个成熟的静态节点级 GCL 方法，明确利用同一节点的历史学习速度、改善程度或停滞状态来调整后续训练。现有工作主要使用当前状态快照，或者使用预先设定的训练调度。

独立判断：
- DoCL 作为直接迁移基点：不建议继续推进。
- 单纯 EMA 节点 InfoNCE loss、按历史 loss 差分重加权：创新空间较弱，不建议单独立项。
- 更一般的无监督节点学习进展反馈：仍有未充分核查的空间，但当前没有可靠的 GCL 内生进展信号及其冻结分类价值证据，暂不进入方法设计。
- 建议再完成一次有边界的机制核查，判断节点级 InfoNCE 的优化进展能否被合理归因到具体节点；如果只能得到易受负样本和图传播影响的 loss 曲线，则应结束方向三这条学习进展主线，而不是制造指标。

## 二、DoCL 原论文：Learning Frontier 的真实机制

论文：[Curriculum Learning by Optimizing Learning Dynamics](https://proceedings.mlr.press/v130/zhou21a.html)，AISTATS 2021。

官方 PDF：[PMLR PDF](https://proceedings.mlr.press/v130/zhou21a/zhou21a.pdf)。

官方实现：[tianyizhou/DoCL](https://github.com/tianyizhou/DoCL)，主要代码文件 docl.py。

### 2.1 DoCL 解决的不是普通困难样本排序

DoCL 认为，传统样本选择标准有两类典型问题：
- 只根据当前损失选择困难样本，可能把异常点或难以学习的噪声样本排在前面；
- 只选择容易样本，可能忽略仍有较大目标残差、但能够有效推动其他样本学习的样本。

DoCL 的出发点是优化整体训练目标的下降速度，而不是直接优化样本难度排序。作者把高分样本解释为 learning frontier：当前仍有目标差距，并且在当前训练动态下，其输出有较大潜力朝真实目标方向移动。

### 2.2 回归版本：残差与预测动态的内积

设模型输出为 \(f(x;\theta)\)，回归目标为 \(y\)，训练目标为平方损失。DoCL 在连续时间梯度流下考虑从数据子集 \(S\) 训练后，模型对数据分布中样本预测输出的变化：

\[
\left.\frac{\partial f(x)}{\partial t}\right|_S
=
\frac{\partial f(x)}{\partial \theta}
\left.\frac{\partial \theta}{\partial t}\right|_S.
\]

它希望选择一个子集 \(S\)，最大化全数据分布上的预测变化在真实残差方向上的投影：

\[
\max_{|S|\leq k}
\mathbb E_{x\sim\mathcal D}
\left\langle
y-f(x),\left.\frac{\partial f(x)}{\partial t}\right|_S
\right\rangle.
\]

将期望近似展开后，DoCL 得到样本级分数：

\[
a_t(i)=
\left\langle
y_i-f(x_i;\theta_t),
\left.\frac{\partial f(x_i;\theta_t)}{\partial t}\right|_{\mathcal D}
\right\rangle.
\]

这里的两个因素不能拆开理解：
- 残差 \(y_i-f(x_i)\)：当前目标差距，即样本难度的一部分；
- 预测动态：在当前训练数据分布的梯度流下，该样本输出变化的方向和速度。

只有当模型输出的变化方向有助于减小残差时，内积才会较大。一个残差很大的样本，如果其梯度方向与其他样本的整体优化方向冲突，未必会得到高分。

### 2.3 分类版本：使用真实类别概率残差

对多分类任务，DoCL 使用交叉熵目标。设 one-hot 标签为 \(y_i\)，模型预测概率为 \(p(x_i)\)，则：

\[
a_t(i)=
\left\langle
y_i-p(x_i;\theta_t),
\left.\frac{\partial f(x_i;\theta_t)}{\partial t}\right|_{\mathcal D}
\right\rangle.
\]

这里明确依赖：
- 真实类别标签 \(y_i\)；
- 类别数 \(c\)，用于分类概率输出；
- 对应真实类别的预测概率。

所以分类版本的 learning frontier 不是一个无标签的通用学习速度，而是**相对于真实类别目标的预测改善潜力**。

### 2.4 NTK 视角：它还衡量样本对整体优化的代表性

DoCL 将分数进一步写成样本梯度关系的形式。定义：

\[
H_{ij}=
\left\langle
\frac{\partial f(x_i)}{\partial\theta},
\frac{\partial f(x_j)}{\partial\theta}
\right\rangle.
\]

在 NTK 近似下，分数可以理解为对训练样本残差的加权组合，其中权重由样本间梯度相似性决定。

因此 DoCL 更倾向于选择：
- 自身残差较大；
- 与其他仍有较大残差样本的梯度方向相互支持；
- 对整体数据分布优化具有代表性。

它排斥两种只看当前损失容易选中的样本：
1. 残差很大但与其他样本关系弱、可能是异常点的样本；
2. 残差很小、对减少其他困难样本误差贡献有限的样本。

**这才是 DoCL 相比普通 hard-sample mining 的实质区别。** 它同时考虑当前目标差距和训练该样本对其他样本预测的影响。

### 2.5 历史分数 EMA 与预定调度的作用

DoCL 用指数移动平均保存样本分数：

\[
\hat a_{t+1}(i)=
\begin{cases}
\gamma\hat a_t(i)+(1-\gamma)a_t(i),&i\in S_t,\\
\hat a_t(i),&i\notin S_t.
\end{cases}
\]

分数只在当前被选中的样本上更新，未选样本保留旧分数。为避免选择偏差，DoCL 还在每个 episode/cycle 末尾安排大批量、近似均匀的训练阶段，重新估计全数据动态。

DoCL 的实际算法还包含：
- 初始 warm-up；
- 周期性学习率调度；
- 按分数进行加权抽样，而不是完全确定性地选 top-k；
- 随训练推进逐步减少每轮参与样本数；
- 可选的子模多样性选择。

需要严格区分：
- **真正的反馈**：由残差和预测动态形成的样本分数；
- **历史平滑**：对分数做 EMA；
- **预定调度**：warm-up、周期性学习率和每个周期缩小样本集合。

不能将整个 DoCL 算法笼统称为“历史进展反馈”。其核心反馈分数来自当前模型的残差和训练动态，EMA 只是平滑手段，训练周期及样本数量变化则是预先设计的调度。

### 2.6 作者实验支持什么？

DoCL 在九个监督图像分类数据集上进行实验，包括 CIFAR-10/100、ImageNet、Food-101、Aircraft、Cars、Birdsnap、Fashion-MNIST 和 SVHN。

作者比较了随机 SGD、Self-Paced Learning、Minimax Curriculum Learning、DoCL-NR 等方法。DoCL 在论文的九个数据集上取得了最高的最终准确率，并报告了更快的长期训练效率。

DoCL-NR 只使用预测动态的幅值，不使用真实目标残差；它在多项任务上低于完整 DoCL。这支持作者的判断：仅有变化速度不够，变化方向是否有助于真实目标同样重要。

但实验边界是：
- 全部主要实验属于有标签图像分类/知识蒸馏；
- 没有无监督节点级 GCL 实验；
- 没有证明该分数适用于没有真实目标的自监督任务；
- 没有冻结节点表示线性分类结果。

## 三、官方代码核查：可选对比正则不等于无标签 DoCL

本轮检查了官方仓库的 docl.py。

### 3.1 样本选择分数明确读取真实标签

代码中：
- 训练集标签来自 trainset.targets；
- 按数据集读取 num_classes；
- 分类头输出类别概率；
- 通过目标类别索引构造残差。

核心操作等价于：

\[
r_i=-p_i,\qquad r_i[y_i]\leftarrow r_i[y_i]+1.
\]

随后，代码计算当前 logits 与历史 logits 的变化，并用真实类别残差与 logits 变化构造样本分数。代码还记录样本上次被选择的时间、学习率累计量和历史分数。

这与论文分类版的 \(y-p(x)\) 残差一致。它不是无监督的样本学习进展估计。

### 3.2 官方代码的 contrastive 参数不能改变这一结论

代码确实提供可选的 contrastive regularization，并通过 mean teacher 的 feature dictionary 构造对比正则。但：
- contrastive 参数默认值为 0；
- 对比项是附加到训练目标上的正则；
- 样本选择分数仍通过 target_copy 中的真实类别标签构造；
- 分类网络仍需要 num_classes 和真实标签进行交叉熵训练。

因此，官方代码“支持 contrastive regularization”不能解释成“DoCL 已经支持无标签对比学习进展反馈”。

**核查结论：DoCL 原论文及官方实现均不符合当前无监督节点级 GCL 的训练约束。** 它的优化思想可以作为跨领域参考，但原有学习进展指标不能直接用于我们的预训练。

## 四、其他领域的学习进展反馈机制

### 4.1 DIHCL：历史难度平滑

论文：[Curriculum Learning by Dynamic Instance Hardness](https://proceedings.neurips.cc/paper_files/paper/2020/file/62000dee5a05a6a71de3a6127a68778a-Paper.pdf)，NeurIPS 2020。

DIHCL 使用动态实例难度 DIH，对当前样本损失、损失变化或预测正确性翻转进行指数移动平均，按长期难度调整样本训练频率。

它回答的是“样本长期是否难以学好”，不是“训练该样本能否促进整体数据目标下降”。

与 DoCL 的区别：
- DIHCL：历史难度和稳定性；
- DoCL：目标残差与全局训练动态的方向性匹配。

DIHCL 的监督分类版本依赖标签和预测正确性；将其迁移到 GCL 时，单纯用 InfoNCE loss EMA 替换监督损失，属于历史难度代理，而不是 DoCL 的 learning frontier。

### 4.2 LeDAS：历史难度、进展和退化的联合选择

论文：[LeDAS: Learning Dynamics-Aware Data Selection](https://arxiv.org/abs/2611.27656)，2026-11-20 arXiv 预印本，尚非已确认的同行评审正式发表论文。

LeDAS 将每个样本的训练历史拆为三个指标：
- Hardness：历史损失的 EMA；
- Progress：损失持续下降的程度；
- Deterioration：损失上升或性能退化的程度。

它通过上下文 bandit 学习不同训练阶段的指标组合权重，并以全数据训练损失的改善作为 reward，另外考虑样本选择后的 stale 状态。

它的重要性在于：**当前学习进展不仅可以是“正在变好”，还可以显式考虑“正在退化”。** 这比单一历史损失 EMA 更丰富。

但它仍属于有监督任务数据选择：
- 原始任务数据定义为带目标的 \((x,y)\)；
- 每样本损失来自监督任务；
- reward 依赖全数据任务损失变化；
- 论文没有给出无标签节点级 GCL 的验证。

研究判断：它说明“历史损失 + 进展 + 退化”的样本选择已是 2026 年仍在发展的研究主题。仅把节点级 InfoNCE loss 做 EMA、差分或正负趋势划分，不能自动构成有说服力的新贡献。

### 4.3 PROGRESS：从单个样本转向技能群体的相对进展

论文：[Learning What Matters: Prioritized Concept Learning via Relative Error-driven Sample Selection](https://mylittlechange.github.io/PROGRESS_web/)，CVPR 2026。

PROGRESS 将训练样本聚成技能群体，周期性评估模型在不同技能上的准确率或损失变化，优先选择相对改善更明显的技能样本。

它提供了不同粒度的学习进展：
- 不只关注单样本损失；
- 可以观察一组相关任务/技能的整体改善；
- 选择当前更有潜力继续学习的群体。

但它不是无监督表示预训练：
- 目标是视觉语言模型 instruction tuning；
- 使用 DINO/BERT 特征做聚类；
- 项目页面称无需预先标注答案，但会按需查询答案；
- 官方代码 README 的训练流程包含 accuracy prediction 和 InternVL validation。

因此，它是任务评价信号驱动的群体级进展反馈，不是完全无标签的节点表示学习方法。它的价值是说明学习进展可以在群体/任务层面度量，而不局限于单个样本的 loss。

来源：[官方项目页面](https://mylittlechange.github.io/PROGRESS_web/)，[官方代码](https://github.com/MyLittleChange/PROGRESS)。

### 4.4 自监督强化学习：利用环境可验证的成功信号

论文：[Self-Supervised Curriculum Generation for Autonomous Reinforcement Learning Without Task-Specific Knowledge](https://doi.org/10.1109/LRA.2024.3375714)，IEEE RA-L 2024。

该方法通过 relabeled transitions 自监督训练 success discriminator，估计智能体从不同初始状态出发后成功完成任务的概率，再据此生成训练课程。

它不是直接计算每个样本损失的历史变化，而是利用环境交互中可验证的成功结果作为能力信号。

它说明无标签学习进展反馈要成立，往往需要某种可观察、可重复的任务结果。强化学习环境提供了成功/失败轨迹；静态图 GCL 并没有同样明确的外部成功事件。

研究判断：它是自监督反馈机制的有价值参考，但其 success probability 代表当前任务能力，不等同于训练中节点表示的历史改善速度，也不能直接迁移为 GCL 的节点进展指标。

## 五、GCL 中已有的节点状态反馈：多数仍是当前状态，而非历史进展

本轮结合前序研究文档及原论文核查，重点比较如下：

| 工作 | 节点状态依据 | 改变的训练环节 | 是否使用历史进展 |
|---|---|---|---|
| AdaS | 当前节点表示与负样本相似度 | 自适应负样本权重 | 否 |
| POT | 当前模型下的节点紧致度下界 | 节点级对比正则 | 否 |
| HCHSM | 当前正负 MI agreement gap | 困难节点承担更细粒度任务 | 否 |
| IFL-GCL | 当前节点表示相似度 | 周期性调整正负关系 | 主要是当前快照 |
| CurGL | 当前聚类熵 | 实例级/聚类级任务切换 | 当前状态 + 预定名额 |
| ASPECT | 当前低/高频分支对比代价 | 节点表示融合路径 | 否 |
| UGCL | 当前表示的聚类不确定性 | 视图构造和负样本权重 | 动态刷新细节未充分核实 |
| CGDS | 结构/属性先验及预定迭代阶段 | 正负/模糊样本划分与课程 | 固定先验 + 预定调度 |

### 5.1 AdaS：无标签的当前负样本重要性反馈

论文：[Boosting Graph Contrastive Learning via Adaptive Sampling](https://doi.org/10.1109/TNNLS.2023.3291358)，TNNLS 2024。

AdaS 根据当前节点表示与 anchor 的距离构造负样本重要性分布，突出中等难度、较有信息量的负节点，并使用 polarization regularizer 抑制 false negatives。

它是非常重要的任务匹配先例：
- 论文明确说明预训练时 class information unavailable；
- 保留节点级负样本；
- 在 GRACE、MVGRL 等框架上验证；
- 先无监督训练 GNN，再对冻结节点 embedding 使用 logistic regression 线性评价。

但 AdaS 的反馈来自当前 embedding 距离，随模型表示变化而更新；没有记录同一节点的历史损失、改善速度或停滞状态。

因此，它已经覆盖了“根据当前节点表示调整负样本学习强度”，不能再把这类当前状态反馈本身作为新方向。

### 5.2 HCHSM：当前困难程度驱动任务分配

论文：[Hierarchically Contrastive Hard Sample Mining for Graph Self-Supervised Pretraining](https://doi.org/10.1109/TNNLS.2023.3297607)，TNNLS 2024。

HCHSM 使用多视图正、负互信息一致性分数，定义困难节点分数为负 MI agreement 与正 MI agreement 的差距。当前差距较大的节点被选出，进一步参与子图级和节点级的层次对比任务。

它根据当前模型的 MI 判别结果改变节点承担的学习任务，但不是根据节点历史改善速度选择任务。

此外，HCHSM 通过属性打乱构造负图/负表示，不能直接视为保留传统 GRACE 式真实异节点 InfoNCE 负样本的完整方案。

### 5.3 IFL-GCL：当前表示反馈，而不是历史进展反馈

论文：[InfoNCE is a Free Lunch for Semantically Guided Graph Contrastive Learning](https://arxiv.org/abs/2505.06282)，SIGIR 2025。

IFL-GCL 在 warm-up 后，周期性使用当前节点表示相似度发现潜在正样本，并将它们从原负样本集合中移除，调整多正样本 InfoNCE。

它确实在训练过程中多次更新关系，但每次的选择依据是当前表示快照，不是同一节点在过去若干轮的改善程度或变化速度。

因此，“每隔 K 个 epoch 更新一次”不等于“利用历史学习进展”。

### 5.4 CurGL：当前聚类状态反馈与预定课程配额混合

论文：[Multi-Task Curriculum Graph Contrastive Learning with Clustering Entropy Guidance](https://www.ijcai.org/proceedings/2025/0773.pdf)，IJCAI 2025。

CurGL 根据当前 K-means 聚类熵区分高、低置信节点：
- 低置信节点执行实例级 discrimination task，保留其他真实节点作为负样本；
- 高置信节点执行 clustering task，以自身增强视图和所属聚类中心作为正目标，以其他聚类中心作为负对象。

节点任务由当前聚类熵排序决定，但每轮允许进入 clustering task 的节点数量由 curriculum pace 预先控制。

因此它是当前状态反馈与预定名额调度的混合机制，不是节点历史学习速度反馈。

任务约束方面：
- 方法定位为无监督图聚类；
- 使用 K-means，需要聚类数 k；
- 论文没有充分说明 k 是否独立于真实类别数；
- 聚类任务使用中心负对象，不保留全部传统节点级负样本；
- 主要评价 ACC/NMI/ARI 聚类指标，而不是冻结线性分类。

### 5.5 其他前序工作

- **POT**：节点紧致度依赖当前模型参数和表示，形成节点级正则；它研究对比稳定性，不记录节点历史学习速度。
- **ASPECT**：根据当前低/高频分支对比代价调节节点门控；它改变表示形成路径，不追踪历史进展。
- **UGCL**：基于当前表示的聚类距离不确定性影响增强与负样本权重；其在线刷新细节未充分核实。
- **CGDS**：结构/属性关系先验与训练迭代课程共同改变样本参与，现有证据偏固定先验和预定调度。
- **ConCur**：节点级 easy-to-hard 负样本课程和 memory bank；负样本排序/课程不等于节点学习进展反馈。

本轮在恢复的 145 篇文献索引和定向检索范围内，尚未确认一个经过充分核查、明确使用节点级历史学习速度、loss improvement 或停滞指标来改变后续节点级 GCL 训练的成熟代表工作。这是有范围的检索结论，不是对整个 GCL 文献的穷尽性证明。

## 六、学习进展信号在 GCL 中的可靠性问题

GCL 可以无标签地计算每个 anchor 的 InfoNCE loss，因此从技术上讲，记录其历史变化并不困难。但“能计算”不代表“能解释为节点的实际学习进展”。

### 6.1 节点级 InfoNCE loss 不是固定的节点目标误差

一个 anchor 的 InfoNCE loss 同时依赖：
- 当前正视图表示；
- 当前负样本集合；
- 所有负节点的表示；
- 温度参数；
- 图增强和视图构造。

因此，同一节点的 loss 变化可能来自：
- 自身正视图一致性改善；
- 其他节点表示变化，使负样本更难或更容易；
- 图增强造成的局部结构变化；
- batch 或负样本集合变化。

它不像监督分类中的 \(y-p(x)\)，没有一个固定、外部给定的节点目标残差。

此外，在对称节点级对比中，一个节点既是 anchor，也会作为其他 anchor 的负样本。将总 InfoNCE 损失归因到单个节点并非唯一，不能简单认为每个节点的 loss 是独立的学习状态。

### 6.2 GNN 使节点学习进程具有结构耦合

论文：[How Graph Neural Networks Learn: Lessons from Training Dynamics](https://proceedings.mlr.press/v235/yang24ae.html)，ICML 2024。

该研究从函数空间分析 GNN 的训练动态，发现梯度下降会隐式利用图结构更新模型函数，作者将其称为 kernel-graph alignment。

对当前问题的启示是：GNN 节点的表示变化不只来自该节点自己的训练信号，还受到共享参数、邻域节点和图结构的共同影响。

因此，一个节点的 InfoNCE loss 下降，可能部分来自其他节点的训练更新；反过来，训练一个节点也可能改变邻居和其他节点的表示。

这使得“节点自身学习速度”比普通独立样本分类更难定义。该论文不是 GCL 进展反馈方法，也没有证明节点历史指标能改善分类；这里只把它作为图训练动态的机制依据。

### 6.3 不同进展信号衡量的东西不同

| 候选信号 | 实际含义 | 主要风险 |
|---|---|---|
| 当前 InfoNCE loss | 当前节点作为 anchor 的对比难度 | 依赖其他节点及负样本 |
| 历史 InfoNCE loss 下降 | 对比目标在一段时间内变容易 | 可能只是负样本或增强变化 |
| 正视图相似度变化 | 当前正对齐程度的变化 | 不能代表负样本分离和类别判别 |
| 负样本间隔变化 | 当前 anchor 与负样本的相对分离变化 | 假负样本和其他节点表示变化会影响 |
| 节点表示变化量 | 表示空间的移动幅度 | 大变化可能是学习，也可能是不稳定；小变化可能是收敛，也可能是坍塌 |
| 节点梯度与全局梯度的关系 | 训练该节点是否有助于整体目标优化 | 计算与归因复杂，仍不等于下游分类收益 |

### 6.4 自监督目标改善不等于冻结分类改善

即使某个节点的 InfoNCE loss 稳定下降，也不能直接证明它的冻结表示更适合节点分类。

原因包括：
- InfoNCE 目标主要优化跨视图对齐和负样本区分；
- 负样本可能包含真实同类节点；
- 节点级损失下降可能与其他节点的表示变化有关；
- 表示空间的稳定性或对比目标改善，不必然对应类别判别性提高。

因此，真实标签只能用于预训练后的诊断审计：检查无标签进展信号是否与冻结线性分类变化存在关系，不能把标签或类别数用于训练进展反馈。

## 七、DoCL 与 GCL 的实际迁移判断

DoCL 最有价值的思想是：**选择不仅有目标差距，而且能够通过当前训练动态推动整体数据目标改善的样本。**

这比“持续高损失节点应得到更多权重”更有解释力。

但在 GCL 中，目前存在三个未解决的核心差异：

1. **目标差距不同。** DoCL 的残差直接相对于真实标签或回归目标定义；InfoNCE 的正负关系是由增强和当前表示构造的自监督目标，不是固定节点语义目标。
2. **样本影响不同。** DoCL 的 NTK 解释刻画样本梯度之间的关系；GNN 的节点梯度还通过消息传递和共享邻域产生耦合。
3. **目标价值不同。** DoCL 优化的是有标签预测目标在数据分布上的下降速度；GCL 的自监督损失改善是否对应冻结节点分类提升，需要单独验证。

因此，不能将 DoCL 分数简单替换为节点级 InfoNCE loss 差分，并声称完成了自然迁移。

若未来继续研究，最重要的不是先设计一个历史指标，而是先判断：GCL 的节点级训练信号能否区分“自身表示正在改善”与“其他节点变化使它的对比任务变容易”，以及能否反映该节点训练更新对整体自监督目标的真实贡献。

本轮不提出具体计算方案或模型结构。

## 八、潜在研究方向及独立判断

### 方向 A：历史难度反馈

依据：DIHCL、LeDAS，以及 GCL 中 HCHSM、CurGL 的当前困难节点选择。

- GCL 已有当前难度/置信度驱动的选择；
- 历史 loss EMA 本身不是新思想；
- LeDAS 已在其他领域联合建模历史难度、进展和退化；
- GCL 中 per-node InfoNCE 的时间变化可能受负样本和图增强影响。

判断：不建议将“历史节点 InfoNCE loss EMA + 权重/采样”作为独立方法主线。

### 方向 B：学习进展与整体优化贡献

依据：DoCL 的残差与全局预测动态内积、NTK 梯度关系解释。

- 核心区别于普通难度：不只看当前差距，还看训练该样本能否推动整体目标改善；
- 目前尚未确认静态节点级 GCL 中有成熟的节点历史优化贡献反馈方法；
- 但 DoCL 的监督残差不能直接迁移，GNN 的梯度/表示耦合又提高了进展归因难度。

判断：概念上仍有研究价值，但目前缺少可靠的无标签 GCL 目标依据，不建议直接进入方法设计。

### 方向 C：群体/关系层面的学习进展

依据：PROGRESS 的技能群体相对准确率改善，以及 RL 中环境成功概率反馈。

- 不同于单节点 loss，群体层面可能更稳定；
- 但 PROGRESS 依赖任务评价/按需答案反馈，RL 依赖可验证的环境成功信号；
- 静态同配属性图 GCL 没有相同的外部任务成功结果。

判断：作为跨领域参考保留，不直接迁移。

## 九、综合结论与下一步建议

### 9.1 本轮回答

**DoCL 不能直接迁移到当前无监督节点级 GCL。** 它的核心残差依赖真实标签，官方代码中的样本选择也明确使用类别标签。可选的 contrastive regularization 并没有改变这一点。

**GCL 中已有大量当前状态反馈，但尚未发现经过充分核查的成熟节点级历史进展反馈代表方法。** AdaS、HCHSM、IFL-GCL、CurGL、POT、ASPECT 等分别从当前负样本相似度、MI gap、表示相似度、聚类熵、紧致度和通道代价改变训练；它们不能被简单归类为历史学习进程反馈。

**当前最明显的研究风险是把自监督损失的时间变化误当作节点自身学习进展。** InfoNCE 的节点损失本身是关系型、非平稳且图结构耦合的。直接 EMA 或差分不一定得到有意义的节点进展信号。

### 9.2 是否值得继续？

我的判断是：

- DoCL 直接迁移：暂停。
- 历史损失 EMA 变体：不建议继续。
- 更广义的无监督学习进展反馈：保留为待验证的研究空间，但还不足以进入方法设计。
- 方向三是否整体结束：暂不立即结束，但只值得再做一轮有明确边界的机制核查。

下一轮建议只回答一个问题：

**在节点级 GCL 中，是否存在一种不依赖真实标签、又能把节点自身的学习改善与其他节点/负样本变化区分开的训练信号？**

核查重点应放在 InfoNCE 的节点级目标分解、节点梯度对全局对比目标的作用，以及图传播带来的跨节点耦合。若无法找到可信的自监督进展依据，就应结束这条研究线，而不是制造一个历史 loss 指标。

TKC 仍保持暂停，不与本轮合并。

## 十、主要来源

### DoCL 与其他领域
- [DoCL, AISTATS 2021](https://proceedings.mlr.press/v130/zhou21a.html)
- [DoCL 官方代码](https://github.com/tianyizhou/DoCL)
- [DIHCL, NeurIPS 2020](https://proceedings.neurips.cc/paper_files/paper/2020/file/62000dee5a05a6a71de3a6127a68778a-Paper.pdf)
- [LeDAS, arXiv 2026](https://arxiv.org/abs/2611.27656)
- [PROGRESS, CVPR 2026](https://mylittlechange.github.io/PROGRESS_web/)
- [PROGRESS 官方代码](https://github.com/MyLittleChange/PROGRESS)
- [Self-Supervised Curriculum Generation for Autonomous RL, RA-L 2024](https://doi.org/10.1109/LRA.2024.3375714)
- [How Graph Neural Networks Learn: Lessons from Training Dynamics, ICML 2024](https://proceedings.mlr.press/v235/yang24ae.html)

### GCL
- [AdaS, TNNLS 2024](https://doi.org/10.1109/TNNLS.2023.3291358)
- [HCHSM, TNNLS 2024](https://doi.org/10.1109/TNNLS.2023.3297607)
- [IFL-GCL, SIGIR 2025](https://arxiv.org/abs/2505.06282)
- [CurGL, IJCAI 2025](https://www.ijcai.org/proceedings/2025/0773.pdf)
- [POT, NeurIPS 2023](https://arxiv.org/abs/2309.13944)
- [ASPECT, arXiv 2026](https://arxiv.org/abs/2604.01878)
- [ConCur, Neurocomputing 2023](https://doi.org/10.1016/j.neucom.2023.126525)

## 十一、GitHub 操作记录

- 已恢复现有分支 phase2/direction-3。
- 起始分支 HEAD：0a2993749bd0bc6f8b0dca61a25e4f6477d8f3e4。
- main HEAD：94b858de36efaeeb473d176aa981637a07f4f668。
- 已读取前序四份方向三研究文档。
- 本轮成果单独保存为 research/PHASE2_DIRECTION3_LEARNING_PROGRESS_REVIEW.md。
- 未修改 main、STATE.md、LOG.md、DECISIONS.md、INDEX.csv。
- 未运行实验、未设计方法、未合并分支。
- 提交 SHA 将在提交完成后由分支 HEAD 核验并报告。
