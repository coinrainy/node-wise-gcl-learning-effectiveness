# DiGCL — Directed Graph Contrastive Learning

Zekun Tong, Yuxuan Liang, Henghui Ding, Yongxing Dai, Xinke Li, Changhu Wang. *NeurIPS 2021*. [正式论文PDF](https://proceedings.neurips.cc/paper/2021/file/a3048e47310d6efaa4b1eaf55227bc92-Paper.pdf)；[作者代码](https://github.com/flyingtango/DiGCL)。

**证据状态：正式论文全文及作者公开代码的模型、动态视图训练、损失和线性评价路径已静态核查；未运行。** 这是有向图上的节点级自监督GCL邻近参考，不是普通无向同配属性图直接基线。

## 1. 完整学习框架

DiGCL针对有向图设计 Laplacian perturbation：在 approximate directed graph Laplacian 中改变 teleport probability，而不直接删除节点或边，从而生成不同强度的结构视图。作者使用 power method 加速近似计算。

设基础 teleport probability 为 \(\alpha\)，视图扰动参数为 \(\Delta\alpha\)。作者提出在所有扰动强度上学习的动态视图目标，并固定其中一个视图 U（\(\Delta\alpha_1=0\)），另一视图 \(V_{\Delta\alpha_m}\) 随任务变化，以提高训练稳定性。

## 2. Multi-task curriculum：任务是不同扰动强度的视图对

作者把 \([0,1-\alpha)\) 划分为 M 个子任务 \(\eta_1,\ldots,\eta_M\)，每个子任务对应一个不同的 \(\Delta\alpha_m\)。难度评分为：

\[
d_m=1-\frac{\Delta\alpha_m}{1-\alpha}.
\]

扰动越大，作者定义的扰动误差越大、提供的对比信息越多，因此任务更容易；扰动逐渐减小，视图间差异和可用对比信息减少，任务变难。Pacing function 决定任务顺序，论文考察 logarithmic、exponential、linear 三种日程。

**这些子任务并不是不同语义的预训练目标。** 每个子任务都使用同一个节点身份 InfoNCE，只改变第二个视图的 Laplacian perturbation 强度。训练按 pacing 顺序逐步切换任务，共享同一个 encoder；前面任务学到的参数继续用于后续任务，后续任务再微调同一 encoder。它不是所有任务同时加权，也不是逐节点任务分配。

## 3. 正负样本对象

正式论文 Eq.12 对 view U 中的节点 \(u_i\) 定义：
- Positive：另一视图 \(V_{\Delta\alpha_m}\) 中同一节点 \(v_i\)；
- Negative：\(V_{\Delta\alpha_m}\) 中其他节点 \(v_j, j\ne i\)。

论文明确说明不将 U 视图中其他节点作为负样本，目标是专注于跨视图的节点竞争，而不是同视图竞争。因此论文设计的负样本是**另一视图中的其他真实节点表示**，保留真实节点身份负样本，但只使用跨视图负池。

## 4. 论文与作者代码的损失不一致

作者代码 train_digcl.py 的默认训练调用 model.loss(z1,z2,batch_size=0)，因此使用 semi_loss，而不是 batched_semi_loss。

默认 semi_loss 的实际分母为：
- 同一 anchor view 中其他节点的相似度；
- 跨视图同一节点的正样本相似度。

它不将跨视图其他节点纳入负样本分母。代码注释也写明 no inter negative loss。此与论文 Eq.12 的“跨视图其他节点为负、同视图其他节点不作负样本”正好不同。

代码的 batched_semi_loss 则包含同视图和跨视图的其他节点，但默认训练没有启用该分支。故不能把作者论文的负池描述和默认公开代码实现混为一谈；论文保留跨视图真实节点负，默认代码实际采用同视图其他真实节点负。

此外，作者代码在两种视图上都施加 feature dropout；图结构视图由固定 \(\alpha_1=0.1\) 和按课程日程变化的 \(\alpha_2\) 生成。它们与论文的 Laplacian perturbation 视图共同构成实际实现。

## 5. 预训练和评价边界

- 预训练目标不使用真实节点标签或类别数。
- 下游 label_classification 对 detach 后节点表示做 L2 normalization，使用 Logistic Regression；每类20个训练节点、500个验证节点，其余为测试节点，并在训练子集内用5-fold CV选择分类器 C。
- 训练结束后进行最终线性评价，没有用测试集指标选择预训练 checkpoint。
- 研究对象是有向图，且方法以 Laplacian perturbation 为主要视图构造。它的任务日程可以作为 C6 训练动态的参考，但不直接证明该策略适用于普通无向同配图。

## 6. 对 W005-F 的价值与边界

DiGCL展示的是**全局训练时间轴上的任务调度**：每个 epoch 当前采用哪一种扰动强度的节点对比任务由 pacing function 决定。它与 CurGL 的逐节点任务分配不同，也与 AutoSSL 的全局任务权重搜索不同。

它还提醒我们：论文的任务定义与官方实现可能存在负样本池差异，研究多任务/课程方法时必须分别核对原文目标和实际训练代码。
