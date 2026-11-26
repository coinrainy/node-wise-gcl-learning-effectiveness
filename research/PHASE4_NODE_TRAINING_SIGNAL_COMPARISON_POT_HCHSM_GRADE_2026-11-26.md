# 第四阶段第二轮：POT、HCHSM 与 GRADE 的节点训练信号和学习条件比较

日期：2026-11-26  
分支：\`phase2/integrated-review\`  
研究范围：POT、HCHSM、GRADE 的原论文与作者公开代码静态核查；不设计新方法、不运行实验、不确定最终方向。

## 0. 结论先行

三篇论文都涉及节点差异，但**它们研究的不是同一种“困难节点”问题，也不是在同一位置改变 GCL**：

| 论文 | 节点差异依据 | 实际改变 GCL 的位置 | 节点级负样本 | 当前任务适配 |
|---|---|---|---|---|
| POT | 节点级 InfoNCE loss 分布，以及跨增强最坏情形的正—平均负相似度 margin | 在原 InfoNCE 上增加 node-wise compactness BCE 正则 | 保留标准其他节点负样本 | **直接适配较高**；冻结线性分类 |
| HCHSM | 节点—全图/子图 MI 判别分数差，定义作者自己的 hard-node proxy | 全节点基础目标 + 对选中节点追加子图级、节点级 MI 目标 | 有扰乱属性产生的负样本对，但没有标准 all-other-node InfoNCE 负样本池 | **邻近参考**；不满足传统节点级负样本约束 |
| GRADE | 节点度数所代表的结构条件，以及度数组别下游表现差异 | 对 tail/head 节点采用不同的拓扑视图增强，保留原对比目标 | 保留标准其他节点负样本 | **直接适配较高**；冻结线性分类 |

三篇论文分别对应：

1. **POT：** 节点在同一对比目标下获得的训练信号可能不同，作者试图直接改善每个节点遵循 GCL 原则的程度。
2. **HCHSM：** 节点的 MI 判别代理不同，作者把额外的多粒度学习任务分配给当前被判为困难的节点。
3. **GRADE：** 不同度数节点的结构输入条件不同，作者在视图构造阶段分别丰富 tail 邻域和净化 head 邻域。

它们不能被统一概括为“检测困难节点后提高其训练权重”。POT 改变目标，HCHSM 改变额外目标的参与分配，GRADE 改变输入结构视图。

## 1. 证据来源与核查范围

### POT

- 原论文：[NeurIPS 2023 PDF](https://proceedings.neurips.cc/paper_files/paper/2023/file/9d75de47462ffe77addaa7b985fc6d8e-Paper-Conference.pdf)
- 作者代码：[VoidHaruhi/POT-GCL](https://github.com/VoidHaruhi/POT-GCL)
- 静态检查：\`ProGCL/pGRACE/model.py\`、\`ProGCL/train.py\`、\`ProGCL/pGRACE/utils.py\`、\`ProGCL/pGRACE/eval.py\`，并查看 GRACE 对应实现。

### HCHSM

- 原论文：[IEEE TNNLS 2024 PDF](https://lab-ant.github.io/Papers/2024/Hierarchically_Contrastive_Hard_Sample_Mining_for_Graph_Self-Supervised_Pretraining.pdf)
- 作者代码：[WxTu/HCHSM](https://github.com/WxTu/HCHSM)
- 静态检查：\`main.py\`、\`train.py\`、\`HCHSM.py\`、\`discriminator.py\`、\`readout.py\`、\`utils.py\`、\`dataset.py\`。

### GRADE

- 原论文：[NeurIPS 2022 PDF](https://proceedings.neurips.cc/paper_files/paper/2022/file/d13565c82d1e44eda2da3bd00b35ca11-Paper-Conference.pdf)
- 作者代码：[BUPT-GAMMA/Uncovering-the-Structural-Fairness-in-Graph-Contrastive-Learning](https://github.com/BUPT-GAMMA/Uncovering-the-Structural-Fairness-in-Graph-Contrastive-Learning)
- 静态检查：\`code/main.py\`、\`code/model.py\`、\`code/aug.py\`、\`code/utils.py\`。

本轮只做源码静态核查，没有运行官方代码或复现实验。论文作者报告的结果与我们对机制的解释分别标注；代码和论文存在差异时单独说明。

## 2. POT：从节点级 InfoNCE 异质性到最坏情形 margin 正则

### 2.1 基础 GCL 框架与研究动机

POT 从 GRACE、GCA、ProGCL 等节点级 InfoNCE 框架出发。两个拓扑增强视图共享 GCN 编码器和投影头；对 anchor 节点 \(i\)，同一节点在另一视图中的表示是正样本，其他节点在跨视图及同视图中的表示构成负样本。标准目标对所有节点的 anchor loss 求平均。

作者首先在 WikiCS 上对 GRACE、GCA、ProGCL 各采样 500 对增强视图，统计每个节点的平均 InfoNCE loss，观察到节点间 loss 分布方差较大。作者据此提出：某些节点在不同增强下仍难以满足正样本相似、负样本不相似的 GCL 原则。

这个实验直接支持的是**节点级 InfoNCE loss 存在异质性**。它没有直接证明高 loss 节点的冻结分类准确率一定更低，也没有识别这种异质性由度数、属性、邻域质量或其他因素中的哪一项造成。

### 2.2 Node Compactness 实际衡量什么？

作者认为单次增强下的 InfoNCE loss 只能反映给定两种视图的结果，不能概括节点面对一组可能拓扑增强时是否稳定满足 GCL 原则。因此定义 Node Compactness：

\[
\tilde f_{1,i}
=
\min_{G_1,G_2\in\mathcal G}
\frac{1}{N-1}
\sum_{j\ne i}
\left(
z_{1,i}^{\top}\bar z_{2,i}
-
z_{1,i}^{\top}\bar z_{2,j}
\right).
\]

它表示：在允许的增强集合中，节点 \(i\) 的正样本相似度相对于其他节点平均负样本相似度的**最坏情形 margin**。若该值大于零，表示在最坏增强组合下，正样本仍比平均负样本更相似；若小于零，则平均负样本相似度可能超过正样本。

因此它不是：
- 节点的 InfoNCE loss 本身；
- 节点的类内紧致度或真实语义纯度；
- 节点的分类置信度或冻结分类准确率；
- 最大负样本相似度与正样本相似度之间的 margin。

它比较的是正样本与**平均负样本**，并对增强集合取最坏情况。InfoNCE 则通过 log-sum-exp 汇总负样本，两者目标并不相同。

作者进一步固定一个视图，把另一个视图的增强作为变量，定义单视图 Node Compactness，并通过拓扑扰动的 message-passing matrix 上下界及激活函数线性松弛，推导其可计算下界。

### 2.3 POT 如何改变原有训练？

POT 没有替换正负样本，也没有只选取一部分困难节点。它在原 InfoNCE 目标上增加一个 node-wise BCE 正则：

\[
\mathcal L
=
(1-\kappa)\mathcal L_{\mathrm{InfoNCE}}
+
\kappa\mathcal L_{\mathrm{POT}}.
\]

POT 项把每个节点的 compactness 下界作为 logit，并对所有节点使用正目标 1。原 InfoNCE 仍然训练所有节点，传统节点级负样本池保留。

**机制上的重要区别：** POT 没有显式地给高 loss 节点设置更大的手工权重，也没有像 hard mining 那样移除 easy nodes。所有节点都进入 POT 正则，但 BCE 的梯度大小随该节点的 compactness logit 改变。按 BCE 对正目标的导数，较低的 logit 通常产生更大的梯度幅度，因此会形成一种由节点分数自然决定的隐式差异化作用。这是目标函数的数学结果，不应描述为作者显式执行了困难节点采样。

### 2.4 作者实验支持什么？

作者将 POT 插入 GRACE、GCA、ProGCL、COSTA，在 Cora、CiteSeer、PubMed、BlogCatalog、Flickr、Amazon Computers/Photo 和 WikiCS 等数据集上评估。

论文报告：
- POT 通常提高多个基础 GCL 方法的整体节点分类表现；
- 节点 compactness 的整体统计和按度数观察显示，不同方法/节点结构条件下 compactness 表现不同；
- \(\kappa\) 对结果有影响，说明原 InfoNCE 与 POT 正则之间存在权衡。

评价采用预训练后的固定 embedding，再训练 logistic regression；标签用于下游分类，不用于 POT 预训练。预训练目标没有使用真实类别数。

但作者没有直接证明：
- 原先 loss 较高的那些节点在加入 POT 后逐节点获得了更大的分类收益；
- compactness 提升与节点级分类正确率存在稳定对应；
- 节点 loss 差异主要由某一种结构或属性因素造成。

因此，POT 是三篇中最直接研究节点级训练信号异质性的工作，但其经验结论仍停留在训练信号分布、compactness 代理和总体下游性能之间，尚未完整建立“节点训练信号—节点表示变化—节点分类收益”的证据链。

### 2.5 理论推导与官方代码核查：必须保留的疑点

POT 的核心理论主张依赖 Appendix A.2 的 Theorem 2 下界推导。重新检查 Eq. (19) 到 Eq. (21) 时，发现一个明确的索引问题：

- Eq. (19) 中，第一层激活松弛系数写成 \(\lambda^{(1)}_{j_1,l}\)、\(\Delta^{(1)}_{j_1,l}\)，它们应依赖中间邻居节点 \(j_1\) 的第一层 pre-activation bounds。
- Eq. (20) 将其替换成只依赖目标节点 \(i\) 的 \(\Lambda^{(1)}_{i,l}\)、\(\Delta^{(1)}_{i,l}\)，并在 Eq. (21) 中得到同一组 \(\tilde W_i^{(1)}\)、\(\tilde b_i^{(1)}\) 作用于目标节点 \(i\) 的整个二跳邻域。
- 但第一层激活上下界通常随中间节点 \(j_1\) 而变化。除非能证明这些节点的松弛系数相同，否则 Eq. (19) 到 Eq. (20) 不能直接进行该替换。

这意味着论文打印的 Theorem 2 下界推导至少存在一个尚未解决的关键步骤。它使“所优化分数必然是定义中最坏情形 compactness 的有效下界”这一理论保证不能不加保留地接受。

仓库此前记录的四节点路径反例给出直接计算 0.207107、论文式计算 0.418105。本轮重新核查了符号推导，独立确认了索引依赖丢失的问题；但由于历史记录没有保留复现该组数字所需的完整特征、权重和增强参数，本轮没有声称重新复现了这两个数值。

官方代码也需要谨慎解读：
- POT 实现的核心 \`pot_loss\` 只支持两层 GCN；
- \`get_crown_weights\` 生成逐节点的 \(\tilde W^{(1)}\)、\(\tilde b^{(1)}\)，随后代码把每个节点自己的变换后特征送入两次邻接传播；
- 这与论文 Theorem 2 中固定目标节点 \(i\)、将同一个 \(\tilde W_i^{(1)}\) 和 \(\tilde b_i^{(1)}\) 应用于该节点二跳邻域的表达式并不显然相同。源码没有给出一个额外推导证明该实现修复了论文中的索引问题；
- 在 mini-batch 路径中，代码将邻接上下界同时按 \`node_list\` 的行和列裁剪，批次外邻居不会进入该次 POT 传播。这应视为大图 mini-batch 下的近似/实现边界，而不是全图定理直接覆盖的情况；
- 当前公开实现聚焦拓扑 edge dropping；论文 Appendix B 明确说明 feature augmentation 的完整推导仍在进行中。

**独立判断：** POT 的节点级 loss 异质性实证和“在原 InfoNCE 上加一个节点级稳定性正则”的方法思想仍有研究价值；但“provable lower bound”应保留理论疑点，不能把论文全部理论保证当作已经独立验证。该疑点不否定节点级 loss 分布确实存在差异，也不自动否定 POT 的经验性能提升。

## 3. HCHSM：通过 MI 判别代理给部分节点分配额外学习任务

### 3.1 基础框架与视图构造

HCHSM 面向 Graph Self-Supervised Pretraining，基础思想来自 DGI、MVGRL 一类的节点—全图/局部结构互信息最大化，而不是标准 GRACE 式 node-node InfoNCE。

它构造两种正视图：
1. 原始属性 \(X\) 与归一化原图邻接；
2. Laplacian smoothing 后的属性 \(X_L\) 与 PPR 扩散图。

两个视图使用结构相同、参数独立的 GCN 编码器。编码后的两个视图表示通过逐元素融合得到正的 consensus node embedding。

负样本不是从其他真实节点中建立标准 all-node negative pool，而是通过**按行打乱节点属性**生成 corrupted graph，再经对应视图编码得到负节点表示。每个节点的正、负表示分别与全图 summary、局部结构表示或自身视图表示形成 MI 判别对。

### 3.2 困难节点如何定义？

HCHSM 对每个节点估计正、负 MI agreement score：
- \(s_{\mathrm{pos},i}\)：节点正表示与全图 summary 的判别分数；
- \(s_{\mathrm{neg},i}\)：该节点 corrupted negative 表示与全图 summary 的判别分数。

两个视图的分数先加权融合，再定义：

\[
g_i=s_{\mathrm{neg},i}-s_{\mathrm{pos},i}.
\]

作者将 \(g_i\) 较大的节点视为 hard nodes，并选择 top-\(K\)。

这里的 hard 是**作者定义的 MI 判别困难代理**，不是标签监督下的分类困难，也不是 POT 的 node compactness 或 InfoNCE loss。

还要注意，\(s_{\mathrm{neg}}-s_{\mathrm{pos}}\) 并不严格等价于二元交叉熵损失。原始 BCE 同时依赖 \(-\log s_{\mathrm{pos}}\) 和 \(-\log(1-s_{\mathrm{neg}})\)；二者之差只是一种排序代理，不能保证与 BCE loss 的节点排序完全一致。它可以因为正分数偏低、负分数偏高或两者共同作用而变大。

### 3.3 三层目标如何共同优化？

HCHSM 的目标由三部分组成：

\[
\mathcal L
=
\mathcal L_{\mathrm{Graph}}
+\lambda\mathcal L_{\mathrm{Subgraph}}
+\gamma\mathcal L_{\mathrm{Node}}.
\]

- **Graph：** 所有节点参与 node-to-graph MI 判别，是基础目标。
- **Subgraph：** 第一轮被选中的 hard nodes 额外与结构增强的局部邻域表示进行 MI 判别。
- **Node：** 根据 node-to-subgraph 的第二轮分数再选出更小子集，继续参与 node-to-node 粒度的 MI 判别。

第一轮选取约 \(rN\) 个节点，第二轮选取约 \(r^2N\) 个节点。论文给出随训练进度减小的 \(r\) 日程，意图是逐渐把额外细粒度学习集中到更少的节点。

因此 HCHSM 不是“只训练困难节点”：所有节点始终参与 \(\mathcal L_{\mathrm{Graph}}\)，被选中的节点只是额外承担两个更细粒度的学习目标。它改变的是**节点获得额外训练任务的分配方式**，而不是对原 InfoNCE 的逐节点权重，也不是 anchor 子集采样。

### 3.4 作者实验支持什么？

论文在 Cora、CiteSeer、PubMed、CoraFull、OGB-Arxiv、Amazon Photo 和 Computers 上报告节点分类和聚类结果。消融逐步加入 Graph、Subgraph、Node 目标，并比较不同 MI 分数选择 hard nodes 的方式，支持完整层次目标和选择准则对总体表现有贡献。

但这些实验没有直接证明：
- 被选中的节点在冻结分类中单独获得更大收益；
- MI gap 与节点真实语义困难或分类错误具有稳定对应；
- 被选节点收益来自 hard selection 本身，而不是同时增加的局部结构目标；
- 额外目标在传统节点级 InfoNCE 框架中也会产生相同效果。

### 3.5 当前任务适配性与代码差异

HCHSM 的预训练目标不使用真实标签或类别数。类别数用于下游 logistic regression；训练/测试索引用于下游评估。论文报告固定表示后训练简单分类器，官方代码中 embedding 通过 \`.detach()\` 输出后再训练 LogReg，因此编码器被冻结。

但它**不满足本项目保留传统节点级负样本的硬约束**：HCHSM 的负样本是 row-wise feature-shuffled corrupted nodes，不是 InfoNCE 分母中的其他真实节点表示。它仍然有节点级正/负判别对，但不能把这等同于传统 all-other-node negative pool。

源码与论文还存在两项复现边界：
- 论文描述根据 validation loss plateau early stopping；公开 \`train.py\` 实际保存的是训练 loss 最低的 checkpoint，\`idx_val\` 在训练函数中未用于模型选择。
- 论文描述 Amazon 等无固定 split 数据集采用随机 7%/7%/86% 划分；公开代码的 \`select_DatasSet(labels)\` 是按标签类别顺序分层切分 10%/10%/80%。这些标签只用于下游划分和评估，不进入预训练损失，但论文与公开代码的评估协议并不完全一致。

公开仓库有可检查的核心源码，但 README 仍写着完整源码将来发布，且本轮没有运行代码，因此应将其标记为源码静态核查，而不是完整复现。

**独立判断：** HCHSM 值得作为“按模型内判别代理选择节点、给部分节点增加额外粒度目标”的邻近学习思想参考；但它不是当前传统节点级负样本框架下的直接方法，也没有直接证明被选节点获得了独立的下游收益。

## 4. GRADE：通过度数条件化拓扑增强改变不同节点的输入条件

### 4.1 研究动机与基础认识

GRADE 不是从“节点 InfoNCE loss 有长尾”出发，而是研究 GCN/GCL 的 degree bias：低度 tail nodes 往往比高度 head nodes 获得更差的下游表现。

作者先观察到 GCL 相比普通 GCN 已经表现出较小的度数表现差异，并从两个性质解释这一现象：
- 正样本对齐促进同一潜在 community 内表示集中；
- 对比目标与增强共同维持不同 community 的表示分离。

在这一理论框架下，增强决定了节点在不同视图中能获得怎样的邻域信息，因此作者提出针对 tail/head 的不同拓扑增强。

理论中的 community 是潜在群体，不需要真实标签参与训练。实际增强使用当前编码器表示的 cosine similarity 作为关系代理，而不是读取类别标签。

### 4.2 Tail 与 head 节点分别如何处理？

训练前 200 个 warm-up epochs 使用普通随机 edge/feature dropout。之后每轮先用当前编码器在原图上计算节点 embedding（代码中 detach），再依据度数和 embedding similarity 生成两个增强图。

- **Tail nodes（度数低于阈值 \(\zeta\)）：邻域插值。** 从全体节点中按当前表示相似度抽取一个相似节点，将 tail 节点自身的邻居分布与该相似节点的邻居分布插值。插值比例由两节点 embedding 相似度决定，且限制在 0.5 以内，以至少保留一半原邻域分布。新邻居数量从 head 节点的经验度数分布中采样，使 tail 节点获得更丰富的邻域。
- **Head nodes（度数不低于阈值）：邻域净化。** 论文定义的采样分布只在原始邻居集合内按 embedding similarity 加权，采样 \(d_{\mathrm{head}}(1-p_{\mathrm{edr}})\) 个邻居，倾向保留相似节点并去除低相似度邻居。

两种策略分别改变不同度数节点在增强视图中的结构输入条件。它们不改变 anchor 数量，也不改变对比损失中的正负关系定义。

### 4.3 保留的 GCL 机制与实验依据

GRADE 保留标准双视图节点级对比目标：
- 同一节点跨两个视图的表示是正样本；
- 其他节点在两视图中的表示是负样本；
- 所有节点都作为 anchor 参与对比；
- 使用共享 GCN encoder 和投影头；
- 训练目标仍是对称 InfoNCE。

因此 GRADE 保留了本项目要求的传统节点级负样本机制。预训练不使用真实标签或类别数；degree 直接由图结构计算，增强中的相似度来自当前表示。下游使用冻结 embedding 训练 logistic regression。

作者报告整体节点分类性能提升，并按度数分组计算每个 degree group 的平均准确率，再用这些组准确率的均值和方差衡量 group mean / bias。这个证据支持的是**节点组层面的下游表现差异**，不是每个节点的训练 loss、梯度或学习轨迹。

### 4.4 官方代码与论文的关键差异

源码静态核查发现一个实质差异：

- 论文中 head-node purification 的概率定义明确要求 \(u\in\mathcal N(v)\)，即只在原始邻居中按相似度采样。
- 公开代码的 \`degree_mask_edge\` 使用 \`sim[idx]\` 作为 multinomial 分布，没有将相似度乘以原图邻接掩码，也没有使用前面构造的 \`node_dist\` 限制候选。
- 因此按当前公开代码，head node 可能从全图相似节点中采样，而不只是从原有邻居中保留高相似度邻居。这会使它不仅是“删除异质邻居”，还可能引入原图中并不存在的连接。

这不是轻微的代码风格差异，而会改变 head augmentation 的实际语义。论文实验是否使用了相同代码版本、作者是否有未公开的修正版，本轮无法确认，因此应将其作为公开实现与论文公式不一致的待解释事项。

另外，论文称测试集为随机抽取的 1000 个 degree<50 节点；公开代码按节点索引顺序选取满足 \(0<d_i<50\) 的前 1000 个节点，不是随机抽样。代码 \`mode=part\` 也按每类前 50 个节点构建训练集，而论文半监督设置描述为每类 20 个节点。默认复现实验命令使用 \`mode=full\`，但这些差异仍会影响对分组公平性指标和半监督协议的复现判断。

**独立判断：** GRADE 是三篇中与当前任务最直接匹配的节点条件化学习机制之一。它的价值在于改变节点获得的结构输入条件，同时保留标准 InfoNCE。作者证据支持总体和度数组别的下游收益，但不直接证明每个 tail 节点的训练信号改善。公开代码 head purification 与论文公式不一致，后续引用其具体实现时必须保留这一限制。

## 5. 三篇论文的实质区别

| 比较维度 | POT | HCHSM | GRADE |
|---|---|---|---|
| 研究对象 | 每个节点的跨增强 GCL 训练信号 | 每个节点的 MI 判别困难代理 | 不同度数组别的结构输入条件 |
| 差异指标 | InfoNCE loss 分布、node compactness margin | \(s_{\mathrm{neg}}-s_{\mathrm{pos}}\) | Degree 与当前表示相似度 |
| 作用位置 | 对比目标/正则项 | 额外学习任务分配 | 图视图/拓扑增强 |
| 哪些节点受影响 | 所有节点都有 compactness 正则 | 所有节点有 Graph 目标；选中节点额外有 Subgraph/Node 目标 | 所有节点仍参与 InfoNCE，但增强邻域因度数不同 |
| 是否改变正负关系池 | 否 | 负例由 corrupted features 产生，不是传统 all-node InfoNCE pool | 否 |
| 是否保留传统节点负样本 | 是 | 否 | 是 |
| 节点差异的直接证据 | 节点级训练 loss 分布 | 节点级 MI proxy 与 hard selection | 节点组下游表现差异 |
| 冻结线性评价 | 是 | 是，代码为 detached embedding + LogReg | 是，固定 embedding + Logistic Regression |
| 主要证据缺口 | compactness 理论下界推导和逐节点分类收益 | hard proxy 与真实困难、选中节点独立收益 | 单节点训练作用证据；公开代码与论文 head augmentation 不一致 |

这三篇并没有共同证明“所有节点都应被赋予不同训练权重”。它们分别展示了三种不同的处理位置：目标正则、额外任务分配、结构输入条件。

## 6. 对节点间学习效果研究的实际认识

### 6.1 不同节点的训练信号差异不等于节点困难度

- POT 的 loss 是给定对比目标和增强下的训练损失；compactness 是跨增强的平均正负相似度 margin 下界代理。
- HCHSM 的 MI gap 是判别器给正负 corrupted pairs 的分数差。
- GRADE 的 degree 是结构条件，degree-group accuracy 是下游结果。

它们分别回答不同问题，不能用统一的 difficulty score 代替。

### 6.2 不同节点差异可以在不同位置被处理

- 输入端：GRADE 直接改变节点增强邻域。
- 目标端：POT 在保留原 InfoNCE 的情况下增加节点级正则。
- 参与端：HCHSM 保留全节点基础目标，但把额外粒度任务集中到 hard-node 子集。

这三种方式之间不是简单的技术替代关系。它们改变了不同环节，因而也会带来不同的副作用和任务适配边界。

### 6.3 节点级训练代理与最终分类收益仍缺直接证据链

POT 证明作者定义的节点级训练代理可被优化，HCHSM 证明 hard selection 与层次目标的组合提高整体表现，GRADE 证明度数组别的下游表现改善。它们都没有完整回答“某个节点因某种训练信号改变而获得了多少冻结分类收益”。

这仍是一个重要的分析缺口，但不能仅凭证据不足就宣布存在创新空白。

## 7. 本轮独立判断与下一步

### 已经理解较充分的部分

1. 标准 InfoNCE 下节点 loss 的差异来自节点特定正样本相似度和负样本相似度分布；相同候选数量并不意味着相同损失。
2. POT 的 compactness 不是分类质量，而是跨增强的最坏情形正—平均负 margin 代理；其原始 InfoNCE 和传统节点负样本保留。
3. HCHSM 的 hard node 是 MI gap 代理；所有节点仍有 Graph 目标，hard subset 额外承担局部目标；其负样本不是传统其他节点负样本。
4. GRADE 改变的是节点结构输入条件，所有节点仍在标准 InfoNCE 中作为 anchor 和负样本参与。
5. 节点差异的观察、节点特定机制、节点组下游表现是不同证据层级。

### 尚未解决的部分

- POT 的理论下界推导和官方实现之间是否存在可修复的一致形式，仍需更严格的独立推导；不能把数值反例当作本轮重新复现。
- HCHSM 的 MI gap 是否能稳定反映某类节点真正需要的额外学习任务，作者没有提供被选节点与未选节点的独立冻结分类收益。
- GRADE 的 head-node purification 公开代码与论文公式不一致，需要作者解释或修正版代码才能确认论文实验实际采用的邻域采样机制。
- 三篇论文都没有完整追踪节点作为 anchor、key 和 message source 的总作用如何共同影响最终冻结表示。

### 下一步建议

下一轮可以进入节点参与机制比较，优先研究：

- **E2Neg：** 改变哪些节点承担 anchor；
- **AdNGCL v2：** 改变每个 anchor 的负样本 key 预算；
- **NegAmplify：** 改变不同难度负样本 key 的数量与多样性。

比较时必须区分 anchor 曝光、key 曝光和辅助目标参与；同时检查非 anchor 节点是否仍作为 key 和 message source 参与学习，以及传统节点级负样本是否完整保留。

这是基于本轮结果提出的下一步建议，不是用户正式方向决策，也不代表这三个问题必然形成新方法。

本轮无新方法设计、无实验运行、无正式方向选择。
