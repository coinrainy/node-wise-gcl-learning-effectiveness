# InfoGraph — Unsupervised and Semi-supervised Graph-Level Representation Learning via Mutual Information Maximization

Fan-Yun Sun, Jordan Hoffmann, Vikas Verma, Jian Tang. *International Conference on Learning Representations (ICLR 2020)*. [arXiv:1908.01000](https://arxiv.org/abs/1908.01000)；[作者代码](https://github.com/sunfanyunn/InfoGraph)。

**证据状态：原论文和作者公开代码中的无监督模型、局部—全局损失及图级读出已核。** 这里仅讨论无监督 InfoGraph；InfoGraph* 是单独的半监督扩展，不与无监督版本混为一谈。

## 1. 任务对象与适用数据

InfoGraph 面向由许多独立图组成的数据集，例如分子图和社交图数据集。它的主要目标是学习每个输入图的 graph-level representation，服务于图分类，而不是单张大图上的节点分类。

这点与 DGI 的单图节点—全局摘要任务不同：
- DGI 通常在一张图内，用节点表示和整图摘要建立关系，并通过腐化输入构造负样本；
- InfoGraph 在一个 batch 中有多张真实图，每张图都有自己的图级表示，局部节点表示可以与其他图的摘要错配形成负样本。

## 2. 编码与读出

作者代码使用多层 GIN：
- 每层得到节点表示；
- 将各层节点表示拼接，形成多尺度 local/patch representation M；
- 对每层节点表示分别做 graph-level pooling，再拼接成每张图的 graph representation y。

不同 GIN 层具有不同感受范围，因此局部 patch 表示可以保留不同层次的结构信息；代码没有把它们实现为三个互相独立的 node/edge/triangle InfoNCE 任务，而是将多层输出整合到统一的局部—全局判别中。

## 3. Local–Global mutual information objective

对 batch 中每张图：
- Positive：该图中的节点 patch 表示与其所属图的 graph representation；
- Negative：同一节点 patch 表示与 batch 中其他图的 graph representation。

作者代码通过 batch assignment 将每个节点映射回所属图，并使用 JSD 风格的 local-global loss 进行判别。可选的 prior discriminator 用于对 graph embeddings 施加额外先验正则，但默认无监督训练配置中不启用该项。

因此，InfoGraph 的负样本单位是**其他图的全局表示**，而不是同一张图内的其他真实节点实例。它属于 multi-graph graph-level representation learning。

## 4. 预训练与下游评价

无监督 InfoGraph 的预训练目标不使用图标签。预训练后提取冻结 graph embeddings，再使用 Logistic Regression、SVM 等下游分类器评价图分类表现。半监督 InfoGraph* 另有标签监督分支，不能把该分支的监督信号归到无监督 InfoGraph。

## 5. 与本项目的关系

- 它是理解多图数据中局部—全局比较关系的重要成熟方法；
- 它说明“负样本”可以是其他图的全局表示，而不一定是同一图中的其他节点；
- 但其最终对象是图表示，数据单位是多张图，不能直接计为本项目所要求的单图节点级真实节点负样本方法；
- 它与 DGI、MVGRL、G-Zoom、SubG-Con 的任务单位不同：局部节点表示在这里是 graph-level objective 的局部 patch，而非最终要评价的节点 embedding。

**研究价值判断：** InfoGraph 是 R21 区分单图节点任务与多图图级任务的基准性参考。不能因为它使用 node embeddings 就将其误归为 node-level GCL。
