# DNGCL — Graph Contrastive Learning with Node-Level Accurate Difference

Pengfei Jiao, Kaiyan Yu, Qing Bao, Ying Jiang, Xuan Guo, Zhidong Zhao. *Fundamental Research*, 5(2), 818–829, 2025. [DOI: 10.1016/j.fmre.2024.06.013](https://doi.org/10.1016/j.fmre.2024.06.013)。  
证据状态：正式全文可读；未取得可核实作者代码。

## 1. 完整学习框架

DNGCL关注原图与增强图之间的差异，认为随机删边、属性mask等增强不一定完全保留原图语义。它使用原图与多种增强视图，经共享GCN编码器得到节点表示，再组合三个目标：
1. 原始节点与增强节点的判别目标；
2. 根据特征和结构差异约束节点表示距离的目标；
3. 节点表示与图级表示之间的跨尺度对比目标。

三个目标的总损失为：

\[
L=\lambda_1L_{ND}+\lambda_2L_{diff}+\lambda_3L_{cl}.
\]

## 2. 三种增强视图

作者将增强方式分为：
- **扰动式**：属性mask及边添加/删除；
- **重建式**：属性mask后通过SVD重建邻接矩阵；
- **生成式**：使用可学习view generator为每个节点选择增强操作。

论文说明生成式增强使用AutoGCL训练模型提取增强图；而AutoGCL的view generator训练过程包含下游任务分类器。因此，生成式增强组件是否完全不受真实任务标签影响，需要单独核实，不能仅凭DNGCL的自监督表述认证其严格无标签边界。

## 3. 差异学习不是传统节点级负样本学习

### 3.1 Node discriminator

作者使用node discriminator区分原始节点与不同增强视图中的节点。这里的判别对象是同一节点在不同视图中的表示，其目标是判断表示来自原始视图还是增强视图。

这不是标准节点级InfoNCE中“同一节点跨视图为正、其他真实节点为负”的身份对比任务。

### 3.2 Cosine dissimilarity约束

作者进一步用原始节点与增强节点的特征/结构余弦不相似程度估计差异，再约束表示空间中对应节点表示的距离，使其与估计的差异幅度相协调。论文Eq.(13)使用 \(s_i/d_i\) 的跨节点关系约束，其中 \(s_i\) 是原始与增强节点表示的L2距离，\(d_i\) 是输入层面的节点差异。

这一项改变的是同一节点跨视图表示应相距多远，而不是构造其他真实节点的负样本集合。

### 3.3 Cross-scale contrastive objective

DNGCL还使用Deep InfoMax式跨尺度对比：节点表示与另一视图的图级表示进行互信息最大化。作者说明，负样本通过对特征矩阵进行逐行shuffle生成。

因此，这里的负样本来自特征打乱形成的corrupted input，而不是传统节点级真实节点负样本。不能把该目标写成节点—节点InfoNCE。

## 4. 作者实验与项目适配

作者在六个数据集上报告节点分类、节点聚类等实验；节点分类使用冻结表示训练L2正则逻辑回归。Cora报告85.5±0.7，CiteSeer报告77.4±0.2；作者消融表明node discriminator、difference loss和cross-scale contrastive均有贡献。

**项目适配判断：**
- DNGCL是节点表示学习方法，使用无标签增强视图开展自监督训练；
- 其核心新增学习行为是原始/增强节点差异判别与差异幅度约束；
- 其cross-scale负样本是行打乱特征产生的corrupted samples，不是传统真实节点负样本；
- 没有证据表明它保留了标准节点身份负样本池；
- generation-based增强使用的AutoGCL训练模型含下游任务分类器，严格无标签来源需谨慎；
- 因此它是“视图差异学习与跨尺度判别”的邻近参考，不计作保留传统节点级真实负样本的直接方法。

本轮未运行、未复现。
