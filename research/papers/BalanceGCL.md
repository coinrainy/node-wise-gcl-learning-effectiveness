# BalanceGCL — Graph Contrastive Learning with Balanced Hard Negatives and Fine-grained Semantic-aware Positives

Hongshan Pu, Haoxu Zhang, Ye Liu, Hongmin Cai. AAAI-26. [正式论文PDF](https://ojs.aaai.org/index.php/AAAI/article/download/39674/43635)，[作者代码](https://github.com/YeLiu-Lab/BalanceGCL)。 
证据状态：正式论文全文方法已核；本次核查未核作者代码。

## 1. 负样本对象与生成方式

BalanceGCL是图级GCL方法。其Balanced Hard Negative (BHN)模块针对每个原始图，先由预训练分类器得到伪标签 \(p_i\)，再针对其余每个类别构造一个困难负图：
- 对邻接矩阵进行结构扰动；
- 对节点特征矩阵进行特征扰动；
- 尽量保持原图结构/特征接近；
- 同时将预测概率从原伪类别推向指定目标类别，并维持其他类别预测相对稳定。

因此，每个原始图可生成 \(K-1\) 个图级困难负样本，负样本类别来源被设计为均衡分布。

## 2. 与CGC/CCGC的关系

CGC/CCGC也通过结构与特征扰动生成图级counterfactual negative graphs。BalanceGCL进一步明确按预测类别逐类生成负图，并增加fine-grained semantic-aware positive graph generation，分析哪些图区域对预测类别有正向、负向或不重要的贡献。

这仍是图实例级比较：
- query是原图embedding；
- positive是增强后的同一图embedding；
- negative是生成的其他类别图embedding。

并非单图内部的节点级负样本构造。

## 3. 项目适配边界

BalanceGCL虽是2026年较新的图级生成负样本方法，但不计作本项目直接节点级覆盖：
- 负对象单位为整图；
- 生成需要分类器输出维度 \(K\)，显式依赖类别数；
- 生成器使用预训练分类器的伪标签，分类器训练与标签边界需单独核；
- 任务是图分类与迁移，不是冻结节点表示线性分类。

可保留的邻近认识是：图级负样本生成可以进一步控制不同目标类别的负样本分布，而不只是控制扰动难度。但不能将其直接迁移为节点级负样本机制。
