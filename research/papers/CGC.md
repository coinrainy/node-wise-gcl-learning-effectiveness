# CGC — Generating Counterfactual Hard Negative Samples for Graph Contrastive Learning

Haoran Yang, Hongxu Chen, Sixiao Zhang, Xiangguo Sun, Qian Li, Xiangyu Zhao, Guandong Xu. WWW 2023. [DOI: 10.1145/3543507.3583499](https://doi.org/10.1145/3543507.3583499)。 
论文：[作者机构存档PDF](https://opus.lib.uts.edu.au/bitstream/10453/177336/3/2-s2.0-85159261962%20%20%20%20%20%20%20am.pdf)。证据状态：论文完整方法与损失已核；作者代码链接为Dropbox，未核实现。

## 1. 负样本对象是整张图

CGC针对图级GCL生成两种负样本：
1. proximity-perturbed graph：扰动原图邻接结构；
2. feature-masked graph：对原图节点特征进行mask。

两者都是由原始图生成的**图级负样本**，不是节点级负样本表示。

## 2. 图级负图如何生成

作者使用图分类预测器 \(p(A)\) 输出图类别概率。生成目标同时要求：
- 原图与扰动图在结构/特征层面尽可能相似；
- 原图与扰动图的类别概率分布差异尽可能大。

具体生成包含邻接扰动矩阵和特征mask矩阵，并通过KL散度约束预测分布差异。作者将其称为counterfactual hard negative generation。

需要保留一个协议边界：方法依赖输出图类别概率的predictor；可见论文方法没有充分说明该predictor如何训练、是否使用真实图标签或类别数。因此不能仅凭“自监督GCL”表述认证生成阶段严格不使用标签。

## 3. 对比学习中的实际角色

CGC使用两个图编码器：
- \(q=g_p(A)\)：原图query；
- \(k_+=k_0=g_n(A)\)：原图正key；
- \(k_1=g_n(A')\)：结构扰动负图key；
- \(k_2=g_n(\widetilde A)\)：特征mask负图key。

然后在图级embedding上使用InfoNCE，两个生成负图作为负key。

所以CGC中的负样本单位是**图实例/图级表示**，而不是一张图内部的节点表示。

## 4. 项目适配判断

CGC是明确的图级counterfactual negative graph generation方法。其“通过小幅结构/特征扰动产生语义不同但结构相近的负对象”具有邻近参考价值，但不能作为本项目节点级GCL的直接覆盖证据：
- 负样本对象是整图；
- 对比目标是图级InfoNCE；
- 生成依赖图类别概率预测器，标签/类别数边界未认证；
- 实验主要在TUDataset图分类任务上。

本次核查未运行作者代码或复现。
