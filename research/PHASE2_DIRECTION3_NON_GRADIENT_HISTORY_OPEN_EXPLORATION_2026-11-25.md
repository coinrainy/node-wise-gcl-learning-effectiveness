# 候选一第二阶段：方向三——非梯度历史学习机制的开放探索

**日期：** 2026-11-25  
**仓库：** coinrainy/node-wise-gcl-learning-effectiveness  
**分支：** phase2/direction-3  
**本轮起始 HEAD：** e84e993  
**前序核心文档：**
- PHASE2_DIRECTION3_HISTORY_TO_GCL_LEARNING_MECHANISMS_2026-11-25.md
- PHASE2_DIRECTION3_DYNAMIC_STATE_FEEDBACK_COMPARISON_2026-11-25.md
- PHASE2_DIRECTION3_NODE_PROGRESS_IDENTIFIABILITY.md
- PHASE2_DIRECTION3_GCL_BOUNDARY_REVIEW.md
- PHASE2_DIRECTION3_TKC_DEEP_DIVE.md

## 0. 结论先行

本轮重新开放了非梯度历史学习机制的探索范围，重点考察历史模型参数、特征使用统计、表示分布统计、全局训练反馈，以及持续学习中的快慢模型机制。

**本轮没有找到足以推进为独立无监督节点级 GCL 方法的强候选。我建议结束方向三作为一条独立研究线。**

这个判断不是因为“历史信息已经被研究过”，也不是因为某篇论文覆盖了整个方向，而是因为目前能够找到的具体机制分别存在以下问题：

1. **历史模型参数平均（SWA 等）**：能改变最终编码器参数和节点表示，但主要是通用优化/模型平均技术，没有形成新的 GCL 自监督学习机制。适合作为训练基线或稳定性对照，不足以单独成为核心贡献。
2. **历史特征统计与归一化**：运行均值、方差、中心化和协方差估计有成熟先例；GCL 中也已有节点表示 whitening、维度去冗余和坍塌缓解工作。仅将当前统计改为历史滑动统计，难以说明产生了新的学习能力。
3. **全局训练状态反馈**：对比温度、负样本难度和训练预算已有通用对比学习及 GCL 研究。若只是根据历史损失或熵调整温度、负样本比例或损失权重，容易退化为既有动态调度机制的变体。
4. **历史特征使用与隐藏通道维护**：这是本轮唯一仍有机制差异的候选，但它主要来自持续学习和强化学习中的非平稳任务流。当前没有充分证据说明静态图 GCL 存在相同的隐藏通道休眠或可塑性衰退问题，不能直接迁移。
5. **快慢模型与隐式反馈记忆**：已有方法依赖连续任务流、旧知识保持或特殊的局部学习硬件机制，与当前静态图、单一预训练目标和节点级负样本 GCL 的结合不自然。

因此，当前没有必要继续为了保留方向三而寻找更多历史指标或历史状态。若未来在其他研究方向中自然出现有价值的状态反馈机制，仍可将其作为方法组成部分；结束方向三不等于禁止整个项目使用历史信息。

本轮不重启：
- 历史梯度 EMA、历史梯度重组和梯度预条件；
- DoCL 变体；
- TKC 多阶段历史表示；
- History Bank；
- 节点学习进展估计与动态样本选择；
- 已排除的方向一。

## 1. 恢复的研究背景与任务边界

已恢复 phase2/direction-3 分支，并阅读上一轮历史优化信息报告及此前的动态状态反馈、节点进展可识别性、GCL 相关工作边界和 TKC 记录。

上一轮已经将方向三从“节点学习进展估计”扩展为“训练过程中形成的状态及历史信息如何改变后续节点表示学习”，并比较了样本参与、表示更新、表示容量和表示路径等位置。本轮不把这些旧类别重新包装成新方向，而是进一步检查此前未充分展开的非梯度状态来源。

研究约束保持不变：

- 面向真实同配属性图的无监督节点级 GCL；
- 预训练不使用真实节点标签、真实类别数或标签派生信息；
- 保留传统节点级负样本机制；
- 主要评价冻结编码器后的线性节点分类；
- 不以预测任务、遮蔽重建或图增强作为核心研究路线。

仓库中的 RESEARCH_TOPIC.md 和 AGENTS.md 已核对。STATE.md 仍保留较早的方向描述；本轮按用户最新任务要求开展研究，并遵照用户要求，不修改 STATE.md、LOG.md、DECISIONS.md、main 或共享文献索引。

## 2. 历史模型参数：训练轨迹平均能否成为 GCL 学习机制？

### 2.1 源领域思想

SWA（Stochastic Weight Averaging）由 Izmailov 等人提出：在训练后期使用周期或恒定学习率，使 SGD 在较优参数区域内移动，再对轨迹上的多个参数点进行平均。作者报告这种平均能够找到更宽的优化区域，并改善图像分类泛化表现。

2026 年预印本 *Boosting Data Augmentation with Stochastic Weight Averaging* 进一步研究了数据增强与 SWA 的结合，分析其对等变性的作用，并在视觉和图分类任务上进行实验。另有 Dirichlet stochastic weight averaging 被用于 GNN 节点分类模型集成，但该工作不是无监督节点级 GCL。

来源：
- Izmailov et al., *Averaging Weights Leads to Wider Optima and Better Generalization*, UAI 2018：https://proceedings.mlr.press/r16/izmailov18a.html
- Huang et al., *Boosting Data Augmentation with Stochastic Weight Averaging*, arXiv 2026：https://arxiv.org/abs/2608.14373
- Park et al., *Dirichlet stochastic weights averaging for graph neural networks*, Applied Intelligence 2024：https://doi.org/10.1007/s10489-024-05708-3

### 2.2 放回节点级 GCL 后实际改变什么？

最直接的适配是在训练后期保存多个编码器参数快照，对参数进行平均，再用平均后的编码器提取节点表示。

它保留：
- 原有 GNN 编码器；
- 原有正样本构造和 InfoNCE；
- anchor、positive、negative 的全部传统节点级角色；
- 训练阶段的节点级负样本机制。

它改变：
- 最终使用的编码器参数不再是最后一个训练时刻的参数，而是训练轨迹上的平均参数。

潜在收益是减少参数轨迹中的随机波动，使冻结表示对训练随机性更稳健。但这并没有引入新的节点级自监督信号，也没有改变正负样本如何作用于节点表示。

### 2.3 与已有机制的关系及判断

SWA 与 EMA teacher 不完全相同：SWA 可以只作用于最终学生编码器参数，不需要教师分支，也不需要历史节点表示作为训练目标。但它本质上仍是成熟的参数平均技术。

如果直接将 SWA 加到 GRACE 或其他 GCL 基线上，得到的结果更适合回答“参数轨迹平均是否改善冻结表示”这一训练细节问题，而不是形成独立 GCL 方法贡献。

**判断：保留为低成本训练对照，不作为方向三研究候选。**

## 3. 历史特征统计：运行统计能否改变节点表示形成？

### 3.1 源领域思想

深度学习中已经广泛使用训练过程中的统计状态，例如 Batch Normalization 的运行均值和方差，以及自蒸馏方法中对教师输出分布进行中心化的历史统计。

DINO 使用教师输出中心的运行更新，配合 sharpening 处理教师目标分布，以缓解自蒸馏中的输出坍塌。它保存的不是节点历史表示，而是模型输出分布的统计状态。

来源：
- Caron et al., *Emerging Properties in Self-Supervised Vision Transformers*, ICCV 2021：https://arxiv.org/abs/2104.14294

### 3.2 在 GCL 中可能改变什么？

可能的适配包括：
- 根据历史节点表示均值进行中心化；
- 根据运行方差调整不同特征维度的尺度；
- 使用跨训练阶段累计的协方差统计来调整节点表示归一化；
- 根据历史正负样本 logit 分布调整对比目标的数值尺度。

这些方式可以保留 InfoNCE 和节点级负样本，但会改变表示进入相似度计算前的中心、尺度或维度关系。

### 3.3 与 GCL 已有工作的关系

这类机制不能简单被认为没有先例。

**WGCL** 已直接研究节点表示的维度坍塌，通过 node-shuffled whitening 去除维度相关，并加入输入特征与节点表示之间的互信息约束。它改变的是节点表示空间本身，而不是只对某个损失值做平滑。

**nmrGCL** 主要从图级对比学习出发，研究正样本中突出维度对维度坍塌的影响，并通过移除突出维度学习互补表示；论文还扩展到节点分类任务。它不是严格等同于本项目的节点级 GCL 方法，但属于维度利用问题的重要部分覆盖。

**LGCLD** 研究图级表示的一致性和维度去相关，并结合层自适应增强。其任务和增强设计与本项目不同，但说明图对比学习中的特征维度冗余已经有明确研究基础。

来源：
- WGCL, *Breaking the curse of dimensional collapse in graph contrastive learning: A whitening perspective*, Information Sciences 2024：https://doi.org/10.1016/j.ins.2023.119952
- nmrGCL, *Understanding and mitigating dimensional collapse of Graph Contrastive Learning: A non-maximum removal approach*, Neural Networks 2025：https://doi.org/10.1016/j.neunet.2024.106652
- LGCLD, *Layer-Adaptive-Augmentation-Based Graph Contrastive Learning With Feature Decorrelation*, IEEE TPAMI 2026：https://doi.org/10.1109/TPAMI.2025.3618329

### 3.4 历史统计是否带来独立价值？

历史统计与当前统计的差异主要是平滑和跨时刻累计。对固定图的全批量训练而言，每轮都能直接获得当前所有节点的表示统计；历史统计不一定提供当前快照之外的新信息。

此外，表示空间会随编码器参数变化而变化。早期协方差或均值可能对应不同的表示坐标系，直接累计可能把旧统计施加到已经发生变化的特征空间中。若需要额外做坐标对齐或子空间跟踪，方法复杂度会继续上升。

DINO 的中心化机制主要服务于没有显式负样本的教师—学生自蒸馏目标，不能直接推断它会改善保留传统负样本的节点级 InfoNCE。

**判断：历史均值、方差或协方差的简单滑动平均，不足以构成新的 GCL 学习思想。动态 whitening 也不能仅凭“统计量带有历史”就与已有 whitening 方法区分。**

## 4. 全局训练状态反馈：改变对比目标，而不选择节点

### 4.1 通用对比学习中的温度状态

iSogCLR（ICML 2023）通过分布鲁棒优化推导出逐 anchor 的可学习温度。不同 anchor 可以获得不同温度，温度会影响负样本难度权重及语义结构的保留程度。

该方法使用完整负样本集合，并不是历史状态反馈方法；其温度主要由当前优化目标学习。但它说明逐 anchor 调节对比竞争强度已经有成熟研究基础。

来源：
- Qiu et al., *Not All Semantics are Created Equal: Contrastive Self-supervised Learning with Automatic Temperature Individualization*, ICML 2023：https://proceedings.mlr.press/v202/qiu23a.html

### 4.2 GCL 中的训练状态调度

AdNGCL（2026 年 arXiv 预印本）提出 HANS，根据对比损失变化调整 hard、intermediate、easy negative 的预算与引入进度。它在节点级 InfoNCE 框架下工作，保留正负样本概念，但实际使用预算化的负样本子集。

该工作与“根据训练过程的状态改变后续对比训练方式”直接相关，不过它主要改变负样本难度和数量，属于此前已经研究过的动态样本参与路线，不是新的非梯度历史机制。

来源：
- Ali et al., *Adaptive Negative Scheduling for Graph Contrastive Learning*, arXiv 2026：https://arxiv.org/abs/2605.03076

### 4.3 更一般的闭环控制构想

可以考虑记录整个训练过程中正样本对齐程度、负样本 softmax 熵、有效负样本数量或表示均匀性，再根据历史变化调节温度或对齐—排斥强度。

它与动态节点选择不同：所有节点仍然参与，所有节点级负样本仍然存在，变化的是整个对比目标的竞争强度。

但目前的问题是：
- 温度本身已经是成熟的对比学习调节工具；
- iSogCLR 已有逐 anchor 温度优化；
- AdNGCL 已将训练损失变化用于 GCL 负样本调度；
- 若闭环控制只根据熵或损失调整一个温度、权重或阈值，仍可能只是已有调度方法的另一种控制器实现。

要形成独立贡献，需要证明某种训练历史状态能够稳定揭示固定温度或当前分布统计无法表达的 GCL 学习状态，并且控制行为能改善冻结线性分类。当前没有足够证据支持这一点。

**判断：不建议单独发展全局历史控制器。**

## 5. 特征使用历史：隐藏通道维护是否仍有研究空间？

这是本轮唯一值得认真保留的机制候选，但它并不是新发现。上一轮已经将“历史信息改变表示容量或特征通道使用”列为次级联想。本轮的工作是进一步核查其跨领域依据和 GCL 适配条件。

### 5.1 跨领域已有机制

**ReDo（ICML 2023）** 研究深度强化学习中的 dormant neurons。作者根据神经元在一段数据上的平均激活强度判断其是否长期不活跃，并周期性重新初始化休眠神经元，以维护网络表达能力。

来源：https://proceedings.mlr.press/v202/sokar23a.html

**Continual Backpropagation（Nature 2024）** 进一步使用 contribution utility 衡量隐藏单元对下游单元的长期贡献。其统计量由激活和输出连接权重共同决定，并通过运行平均累计；持续低效用单元会被选择性重新初始化。

来源：https://www.nature.com/articles/s41586-024-07711-7

**PFCP（Information Sciences，2026 年 11 月 19 日 online）** 使用 firing frequency、gradient utility 和 positive-response magnitude 形成多维 Plasticity Index，再通过 feature-complement projection 约束低可塑性神经元的重新初始化。它还使用短期特征蒸馏限制干预造成的表示变化。

PFCP 并非纯非梯度机制，因为其 PI 包含梯度效用；它也属于 exemplar-free class-incremental learning，而不是静态图 GCL。

来源：https://doi.org/10.1016/j.ins.2026.124460

### 5.2 放回 GCL 后的可能机制

如果 GCL 编码器中的某些隐藏通道在训练过程中长期缺乏有效使用，理论上可以根据历史激活和功能贡献情况调整通道使用方式，例如重新激活持续闲置的通道。

这一机制：
- 不需要增加历史节点表示正目标；
- 不需要删除或筛选 anchor；
- 可以保留原有 InfoNCE 和节点级负样本；
- 改变的是 GNN 编码器内部的特征形成能力，而不是节点参与方式。

因此，它与历史梯度优化、历史表示记忆和动态样本选择有实质区别。

### 5.3 为什么目前仍不足以进入方法设计？

关键问题不是有没有类似技术，而是其成立条件是否适合当前任务。

**第一，源领域问题与静态 GCL 不同。**

ReDo、Continual Backprop 和 PFCP 主要面向持续学习或强化学习，模型需要持续适应变化的数据分布或新任务。静态同配图 GCL 的预训练目标通常固定，模型不必在学习完当前目标后继续适应新任务。不能直接把持续学习中的 loss of plasticity 当成静态 GCL 的既有问题。

**第二，隐藏通道低使用率不等于无用。**

GNN 的隐藏通道由所有节点共享。某通道可能只对少数节点或某种低频结构模式有贡献。按全图平均激活判断通道是否闲置，可能误伤少数节点所依赖的特征方向。

**第三，GCL 已有相邻的表示容量研究。**

WGCL 直接处理节点嵌入维度相关和维度坍塌；nmrGCL 处理突出维度和互补表示；GradGCL 使用梯度表示缓解维度坍塌。这些工作并未直接提出隐藏通道的历史效用重置，但说明表示容量不是一个尚未被 GCL 关注的主题。

**第四，当前缺少静态 GCL 的直接现象证据。**

本轮没有找到足以证明标准节点级 GCL 编码器普遍存在长期隐藏通道休眠，并且这种休眠会损害冻结线性分类的证据。

因此，不能从“其他领域能通过历史激活维护可塑性”直接推出“GCL 也需要历史通道维护”。

### 5.4 独立判断

这一机制没有被现有 GCL 方法直接覆盖，但它目前只是一个有跨领域依据、尚缺少 GCL 任务证据的候选。

如果未来要重新研究，第一步应是诊断标准 GCL 编码器的隐藏通道使用轨迹，判断是否存在跨随机种子、跨同配图都稳定出现的休眠或贡献集中现象，并检查其与冻结线性分类之间的关系。只有现象成立，才考虑通道再利用机制。

**当前不建议进入该方向的方法设计或实验开发。**

## 6. 快慢学习系统与隐式历史记忆

### 6.1 POCON：快专家与慢主模型

POCON（WACV 2024）研究无监督持续表示学习。它先让 expert 网络自由学习当前任务，再通过 adaptation-retrospection 阶段将新知识整合进 main 网络，同时保留旧任务知识。

这是一种与普通 EMA teacher 不同的快慢学习系统：新任务先独立学习，之后再整合，而不是始终让当前网络追随历史教师。

但它的成立条件是多个非 IID 任务连续到来，需要在新旧任务之间平衡可塑性和稳定性。其基础自监督目标采用 Barlow Twins，不使用本项目要求保留的传统节点级负样本。静态图 GCL 中也没有自然的任务切换边界。

来源：
- Gomez-Villa et al., *Plasticity-Optimized Complementary Networks for Unsupervised Continual Learning*, WACV 2024：https://openaccess.thecvf.com/content/WACV2024/html/Gomez-Villa_Plasticity-Optimized_Complementary_Networks_for_Unsupervised_Continual_Learning_WACV_2024_paper.html

### 6.2 隐式非平衡记忆与积分反馈

物理学习和神经形态计算中也有通过积分反馈、局部状态变量或非平衡动力学保存历史影响的机制。它们的价值在于：历史不必作为显式缓存保存，也可以通过系统内部状态影响后续更新。

但如果将其迁移到标准 GCL，通常需要重新设计参数更新规则或局部学习动力学。这与普通 GNN + InfoNCE 的训练方式距离较远；若最终只是将历史优化信号积分起来，又容易回到本轮已经暂停的历史梯度优化路线。

因此，这类工作可以作为更广泛的学习机制参考，但目前没有发现自然、简洁且能保留传统节点级负样本 GCL 的适配方式。

## 7. 候选整体比较

| 机制 | 历史状态 | 在 GCL 中改变什么 | 保留传统节点级负样本 | 主要障碍 | 判断 |
|---|---|---|---|---|---|
| SWA / 参数轨迹平均 | 历史模型参数 | 最终编码器参数和节点表示 | 可以 | 通用优化技术，缺少新的 GCL 学习信号 | 仅作基线 |
| 历史均值/方差/协方差 | 表示或 logit 统计 | 表示归一化、中心和相似度尺度 | 可以 | 与 BN、DINO 统计、WGCL 等相邻；历史统计可能过时 | 不推进 |
| 全局训练反馈控制 | 对齐、熵、负样本分布等全局状态 | 温度、目标权重或负样本强度 | 可以，但需保留全部节点级负样本作用 | iSogCLR、AdNGCL 等已有相关路线，容易成为调度变体 | 不推进 |
| 隐藏通道维护 | 长期激活与功能贡献 | GNN 编码器的特征容量 | 可以 | 静态 GCL 是否存在对应问题尚无证据 | 条件保留，不进入设计 |
| 快慢模型/任务整合 | 历史模型和旧任务知识 | 模型结构及阶段性训练方式 | POCON 本身不满足 | 需要连续任务流，且其基础目标无显式负样本 | 不推进 |
| 积分反馈学习 | 局部历史状态变量 | 参数或局部学习规则 | 理论上可另行设计 | 迁移距离大，易退化为历史优化器或局部预测误差反馈 | 不推进 |

## 8. 最终研究判断：建议结束方向三

**我建议结束方向三作为当前候选一中的独立研究方向。**

主要依据：

1. 节点历史损失、学习进展和动态参与机制已经有充分的 GCL 相关工作，继续更换历史指标或调度策略很难形成令人满意的推进。
2. 历史表示、教师和记忆机制已经有较多研究积累，且用户已暂停 TKC 多阶段历史表示和 History Bank。
3. 历史梯度优化候选已经暂停，本轮没有发现足以替代它、同时又能自然改变 GCL 节点表示形成的非梯度机制。
4. SWA、历史统计和全局训练控制均能作为技术或训练策略，但尚不足以形成独立方法贡献。
5. 历史特征使用与隐藏通道维护有跨领域依据，但缺少静态 GCL 的直接问题证据；在没有证据前继续设计方法，会重新陷入先制造问题再验证的低效过程。

这不是对所有历史状态机制的科学否定，也不是说今后 GCL 方法不能使用历史信息。它只是说明：**以“历史状态反馈”为独立研究主线，目前没有足够强的候选值得继续投入。**

若未来出现以下新证据，可以重新评估相应的窄问题：
- 标准节点级 GCL 中持续存在可重复的隐藏通道休眠或功能贡献集中；
- 该现象与冻结线性分类表现存在明确联系；
- 历史激活效用能够在不损害少数节点特征的情况下改善表示；
- 改进不是现有 whitening、维度去相关或普通参数平均的等价实现。

在此之前，不建议再围绕方向三开展广泛论文搜索或方法构思。方向三的研究经验可以保留为后续方法研究的参考，但不再作为独立候选方向推进。

## 9. 证据层级与限制

本轮区分以下证据：

- **论文事实**：SWA、ReDo、Continual Backprop、PFCP、POCON、iSogCLR、AdNGCL、WGCL、nmrGCL 和 LGCLD 的原论文或公开出版页面所描述的机制与任务。
- **作者实验**：各论文在其原始任务和数据集上报告的结果，不代表这些结果已经在本项目的无监督节点级 GCL 约束下复现。
- **机制分析**：关于这些方法如何改变 GCL 的编码器、表示、对比目标和训练过程的分析。
- **待验证假设**：隐藏通道历史使用是否会影响静态 GCL 的冻结线性分类；本轮没有本项目实验支持该假设。

本轮没有运行实验，也没有声称任何候选已改善本项目的节点分类结果。部分 2026 年工作为预印本或刚上线论文，相关结论应按其发表状态理解。

## 10. 主要文献

### 非梯度历史状态、模型参数与持续学习

1. Izmailov et al., *Averaging Weights Leads to Wider Optima and Better Generalization*, UAI 2018. https://proceedings.mlr.press/r16/izmailov18a.html
2. Huang et al., *Boosting Data Augmentation with Stochastic Weight Averaging*, arXiv 2026. https://arxiv.org/abs/2608.14373
3. Sokar et al., *The Dormant Neuron Phenomenon in Deep Reinforcement Learning*, ICML 2023. https://proceedings.mlr.press/v202/sokar23a.html
4. Dohare et al., *Loss of Plasticity in Deep Continual Learning*, Nature 2024. https://www.nature.com/articles/s41586-024-07711-7
5. Xiong et al., *Plasticity-guided feature complement projection for neuron resetting in continual learning*, Information Sciences 2026. https://doi.org/10.1016/j.ins.2026.124460
6. Gomez-Villa et al., *Plasticity-Optimized Complementary Networks for Unsupervised Continual Learning*, WACV 2024. https://openaccess.thecvf.com/content/WACV2024/html/Gomez-Villa_Plasticity-Optimized_Complementary_Networks_for_Unsupervised_Continual_Learning_WACV_2024_paper.html
7. Caron et al., *Emerging Properties in Self-Supervised Vision Transformers*, ICCV 2021. https://arxiv.org/abs/2104.14294

### 对比目标与 GCL 相关工作

8. Qiu et al., *Not All Semantics are Created Equal: Contrastive Self-supervised Learning with Automatic Temperature Individualization*, ICML 2023. https://proceedings.mlr.press/v202/qiu23a.html
9. Ali et al., *Adaptive Negative Scheduling for Graph Contrastive Learning*, arXiv 2026. https://arxiv.org/abs/2605.03076
10. *Breaking the curse of dimensional collapse in graph contrastive learning: A whitening perspective* (WGCL), Information Sciences 2024. https://doi.org/10.1016/j.ins.2023.119952
11. Sun et al., *Understanding and mitigating dimensional collapse of Graph Contrastive Learning: A non-maximum removal approach* (nmrGCL), Neural Networks 2025. https://doi.org/10.1016/j.neunet.2024.106652
12. Xu et al., *Layer-Adaptive-Augmentation-Based Graph Contrastive Learning With Feature Decorrelation* (LGCLD), IEEE TPAMI 2026. https://doi.org/10.1109/TPAMI.2025.3618329

## 11. 仓库操作记录

- 恢复并核对 phase2/direction-3 分支及上一轮历史优化信息报告。
- 阅读 RESEARCH_TOPIC.md、STATE.md、AGENTS.md，以及动态状态反馈、节点进展可识别性、GCL boundary review、TKC 深入研究等相关文档。
- 新增本独立研究文档：research/PHASE2_DIRECTION3_NON_GRADIENT_HISTORY_OPEN_EXPLORATION_2026-11-25.md。
- 按用户要求，不修改 main、STATE.md、LOG.md、DECISIONS.md、literature/INDEX.csv 或其他共享状态文件。
- 不创建新分支，不运行实验，不提交方法设计。
- 本轮只提交独立研究文档；提交 SHA 在提交后核验。
