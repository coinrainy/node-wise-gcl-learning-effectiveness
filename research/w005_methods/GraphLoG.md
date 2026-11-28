# GraphLoG — Self-supervised Graph-level Representation Learning with Local and Global Structure

Minghao Xu, Hang Wang, Bingbing Ni, Hongyu Guo, Jian Tang. *ICML 2021*, PMLR 139. [arXiv:2106.04113](https://arxiv.org/abs/2106.04113)；[作者代码](https://github.com/DeepGraphLearning/GraphLoG)。

**证据状态：原论文全文（v1）及作者公开实现的预训练模型、局部目标、层次原型、在线 EM 训练路径已静态核查；未运行。** 这是多图 graph-level 表示学习方法，不是单张大图的节点级 GCL。

## 1. 研究目标与整体框架

GraphLoG 处理由许多独立图组成的数据集，目标是同时学习两类结构：

- **Local-instance structure**：保持不同图实例以及图内不同节点中心子图之间的局部相似关系；
- **Global-semantic structure**：让整个图数据集的表示形成层次语义簇。

作者认为只保持图实例之间的局部相似度不足以学习整个图数据集的语义结构，因此在 GNN 表示上加入层次原型，并用在线 EM 学习图与原型之间的潜在对应关系。

这里的“global”指**整个多图数据集的全局语义组织**，不是单张图内部的一个节点—图摘要。

## 2. Local-instance：图级和节点中心子图级两种任务

对每张输入图 G，通过随机遮蔽部分节点/边属性构造相关图 G'。同一个 GNN 分别编码 G 和 G'：

- 节点表示 h_v 由 L 层消息传递得到，表示以 v 为中心的 L-hop 子图信息；
- 图表示 h_G 由节点表示经 permutation-invariant readout 得到。

作者设计两个局部目标：

### 2.1 Graph-instance contrast

- Positive：同一原始图 G 与其属性遮蔽相关图 G' 的图级表示；
- Negative：从数据集取另一张真实图，替换正对中的图实例，形成跨图错配对。

作者公式通过正相关图对与负相关图对的相似度差进行优化。作者代码中的 inter_NCE_loss 对应同一图原始/遮蔽图表示为正，batch 中其他图的遮蔽表示为负。

### 2.2 Subgraph-instance contrast

- Positive：原图中以节点 v 为中心的 L-hop 子图，与遮蔽图中同一节点 v 对应的中心子图；
- Negative：原图中以节点 v 为中心的子图，与同一张图中另一个节点 u 为中心的子图错配。

因此，负样本单位是**同一张真实图中其他节点所对应的中心子图表示**，不是单图节点分类任务中标准的节点 embedding InfoNCE 负样本。作者代码中的 intra_NCE_loss 以遮蔽节点为 anchor/positive 索引，并在同一原图内其他被遮蔽节点对应的表示上构造负分母；GNN 节点表示作为中心子图表示。

局部目标为：

\[
\mathcal L_{\mathrm{local}}
=\mathcal L_{\mathrm{graph}}+\mathcal L_{\mathrm{sub}}.
\]

## 3. Global-semantic：层次原型与在线 EM

作者引入多层 prototype tree，每层有多个可学习原型。每张图对应一条从上层到下层的原型链，链上相邻原型具有父子关系。

- **E-step**：给定当前图表示与原型，先从顶层原型分布采样，再逐层从当前原型的子节点中采样，形成与图对应的层次原型链。
- **M-step**：优化图表示与采样原型链的联合似然。正对是图表示与当前采样原型链；负对保持图表示不变，每次随机替换链中某一层的原型为同层其他原型。
- 原型链本身还通过相邻层原型之间的相似关系约束层次一致性。

作者先用局部目标预训练 GNN，再对图 embedding 做 K-means 初始化底层原型，逐层聚类得到上层原型；随后在线执行 E/M 更新。全局目标与局部目标共同更新 GNN 和层次原型：

\[
\mathcal L_{\mathrm{total}}
=\mathcal L_{\mathrm{local}}+\mathcal L_{\mathrm{global}}.
\]

这里的 global negative 是**图—原型链错配**，不是其他真实节点负样本。

## 4. 作者代码与论文的实现边界

作者代码 pretrain_graphlog.py 中：
- mask_nodes 对每张图随机选择一部分节点，将其节点属性替换为额外 mask token；代码路径主要改节点属性，不做节点属性重建损失；
- intra_NCE_loss 使用同一图内被 mask 节点的跨原图/遮蔽图对应关系；
- inter_NCE_loss 使用同一图原始/遮蔽图的图表示匹配，batch 中其他图为负；
- proto_NCE_loss 对图表示与层次原型、以及相邻层原型关系进行对比；
- 代码中虽然定义了 gl_NCE_loss，但主训练路径没有调用，不能据函数存在就称实际训练含有 node-global MI 目标。

训练过程为：先只优化局部目标（默认 1 epoch）；随后初始化原型；再进行局部目标与全局原型目标的联合优化（默认 10 epochs）。作者论文描述以 K-means 初始化原型，公开代码的具体原型更新使用在线批次分配、移动平均和逐层匹配，不能把两者当成逐行完全相同的实现。

## 5. 作者实验与评价边界

作者在化学和生物图数据集上预训练，并在下游分子属性/生物功能任务上微调。论文报告化学八项任务平均 ROC-AUC 73.4，生物功能任务 ROC-AUC 72.9；作者强调相较 InfoGraph、GraphCL 等方法的提升。

**与本项目的关键差异：**
- 数据单位是多张独立图，最终表示是 graph embedding，不是单图节点 embedding；
- 预训练不使用图标签，但论文的超参数通过四个下游分子任务的验证集选择；
- 下游采用在预训练 GNN 上追加线性分类器并微调 GNN 的方案，不是冻结表示后的线性分类；
- 局部目标中的中心子图负样本和图级负样本，与本项目传统节点 embedding 负样本不是同一单位；
- 原文使用属性遮蔽构造相关视图，但没有把遮蔽位置作为重建目标。

## 6. 对 W005-F 的意义

GraphLoG 提供了一个成熟的多图层次组织案例：同一训练框架中，既有跨图实例关系，也有图内节点中心子图关系，还用层次原型组织整个图数据集的全局语义结构。

最值得准确保留的不是“它用了三种粒度”这一表面描述，而是**不同层次采用不同的正负对象**：
- 图级任务比较同一图与其他图；
- 子图级任务比较同一图内不同中心节点的局部子图；
- 全局语义任务比较图与原型链，以及原型链内部的层次关系。

它是理解多图 graph-level 局部/全局任务如何共同组织的参考，不应计为本项目单图节点级合规方法，也不应将图内中心子图负样本误称为传统节点 embedding 负样本。
