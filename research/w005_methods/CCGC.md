# CCGC — Generating Compressed Counterfactual Hard Negative Samples for Graph Contrastive Learning

Haoran Yang et al. *CAAI Transactions on Intelligence Technology*, first published 2026-02-09. [DOI: 10.1049/cit2.70102](https://doi.org/10.1049/cit2.70102)。[Wiley全文](https://ietresearch.onlinelibrary.wiley.com/doi/full/10.1049/cit2.70102)。  
证据状态：论文全文与核心公式已核；未取得可核实作者代码。

## 1. CCGC相对CGC的主要变化

CCGC是CGC的压缩扩展。它保留两类counterfactual hard negative graph：
- proximity-perturbed graph；
- feature-masked graph。

新增压缩模块以降低保存增强图的空间开销。压缩模块包含：
1. GCN encoder-decoder对原图特征矩阵进行自监督重建；
2. encoder不同层之间的teacher-free self-distillation，以减轻低维压缩表示的信息损失。

这部分是负图生成前的特征压缩，并非节点级负样本对比目标。

## 2. 负图生成与损失

与CGC相同，CCGC使用图分类predictor输出图类别概率，生成时同时要求扰动较小、预测类别分布发生差异。邻接扰动通过可学习矩阵与原邻接矩阵相乘，再经sigmoid阈值化；特征负图通过可学习mask矩阵对压缩特征进行逐元素mask。

生成后：
- 原图embedding作为query；
- 原图在另一图编码器中的embedding作为正key；
- 结构扰动图与特征mask图的图级embedding作为两个负key。

最终使用图级InfoNCE。论文明确将生成对象称为graph negative samples，且使用TUDataset等图分类数据集。

## 3. 项目适配边界

CCGC与本项目的核心差别不是是否使用GNN或是否生成节点特征，而是**对比对象单位仍是整张图**。其负样本是图级embedding，不是单图内部的节点级负样本。

另外：
- 生成依赖图类别概率predictor，predictor的训练标签/类别数边界未充分说明；
- 压缩模块包含特征重建目标，不适合作为本项目核心预训练任务；
- 论文下游任务是图分类/迁移，不是冻结单图节点表示线性分类。

因此CCGC作为图级负图生成邻近参考，不计入项目直接节点级负样本方法覆盖。
