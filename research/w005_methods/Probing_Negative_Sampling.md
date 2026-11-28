# Probing Negative Sampling for Contrastive Learning to Learn Graph Representations

Shiyi Chen, Ziao Wang, Xinni Zhang, Xiaofeng Zhang, Dan Peng. ECML PKDD 2021, LNCS 12976, pp.434–449. [Proceedings PDF](https://ecmlpkdd-storage.s3.eu-central-1.amazonaws.com/former-websites/2021/wp-content/uploads/2021/07/sub_704.pdf) · [DOI](https://doi.org/10.1007/978-3-030-86520-7_27). **节点级无监督方法，原文核心框架、算法1、损失及实验已核；未确认官方代码，未复现。** 此论文此前已在main历史索引C1-209及W001 R25完成完整研究（不是全项目新发现）；本轮将其正式纳入B专项方法目录，补充与B内ProGCL/AUGCL/FD4GCL等的机制比较。参见[W001 R25既有完整报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/W001_REPRESENTATIVE_NEGATIVE_SET_LEARNING_2026-11-28.md)。

## 研究问题和完整框架
作者指出节点实例对比有两个相互关联的问题：同类节点被当负（class collision），以及负样本嵌入密度不均导致anchor受密集区域过度影响。方法从节点中心出发，用两次随机游走采样得到的ego-subgraph作为两种观察，分别经GCN和readout得到同节点正表示；不是全图两增强直接取同一节点表示。两层GCN对诱导子图编码，readout为mean(H_i)+max(H_i)后sigmoid。无真实标签的预训练节点级InfoNCE，最终冻结/训练线性模型评估节点分类。

## 假负关系处理的完整过程
对每个anchor i，先以自身及K-hop邻居构成正集合S_i+，其余真实节点为负集合S_i−。这明确采用局部同配假设：邻居优先被当作正，并非通过算法独立验证每个邻居真实同类。对S_i+做Mixup，扩展正分布。随后每个anchor单独使用两套独立网络F_i+、F_i−拟合正/负嵌入分布（通过虚拟二元标签训练，不使用真实节点类别）。对候选负节点j，如果正/负拟合概率比p_i+(v_j)/p_i−(v_j)>α，则将其从负集合移除并转入正集合。它不是简单相似度阈值，也不是估计真实同类后验的校准证明；结果取决于初始邻居正集合及两套估计器的拟合质量。算法1对每个anchor遍历候选，更新S_i+/S_i−。**需要区分估计集合与最终对比目标：**原文Eq.(4)的分子仍只有跨观察的同一anchor正项f(h_i^q,h_i^k)；初始K-hop邻居、Mixup样本以及后来从负集合移入S_i+的节点，并没有逐个作为显式多正样本加入该分子。它们用于拟合正分布、识别并移除可疑负样本；最终InfoNCE分母使用DPP从剩余S_i−中选出的负样本并按相似度加权。因此，该方法是“分布估计辅助的负样本筛除与多样负选择”，不是最终目标中的多正样本对比。
完成筛除后，作者用DPP从剩余负集合选取彼此多样的负样本，减少负嵌入密度不均造成的方向偏置。DPP把anchor与各负的相关性设为常数，负—负之间以欧氏距离建相似/多样性核。最后对选出的负按anchor相似度加权，w_ij=h_i^q·h_j^k/τ_w，目标为
L=−Σ_i log[ exp(f(h_i^q,h_i^k)) / ( exp(f(h_i^q,h_i^k))+Σ_{j∈S_i−} w_ij exp(f(h_i^q,h_j^k)) ) ]。
因此完整方案不只识别假负：它同时依赖局部正扩展、分布似然比转正、DPP多样负选择和相似度加权。剩余真实负仍参与竞争，但其候选集合与贡献均已改变。公式中w_ij直接用点积/τ_w，原文未给负值截断及数值边界，不能补写稳定化细节。

## 作者实验与任务适配
Cora/CiteSeer/PubMed，原文表2 own 84.3/73.5/81.5%（50 runs），“ours w/o all”83.5/69.3/80.6；只加soft-margin 83.8/70.9/80.8，只加DPP 83.9/71.8/81.2，只加weight 83.8/70.1/80.9。作者报告预训练2000epoch、Adam .001、embedding512、随机游走25步、α=.9、dropout .7，batch 50–2000；遵循既有节点分类划分，最终使用线性模型。论文表2“ours”训练可用数据为X,A，真实Y仅用于下游评估；无真实类数用于训练估计。原文未交代split具体比例及独立encoder seed定义，不能替它补标准10/10/80。未找到确认作者实现，故无法验证每anchor两估计网络的实际参数/更新开销、DPP近似实现、梯度路径或最终checkpoint选择。

## 独立分析与研究价值
这是与项目目标高度相关的早期直接方法先例：用局部关系提供初始正依据，再以正/负分布对比识别不确定负，并通过DPP解决剩余负集合的多样性。与FD4GCL的属性+PPR阈值AND、ProGCL的BMM可靠性×困难度、AUGCL的anchor内相对亲和分区不确定性、GRAPE的跨层自表达关系、Node Similarity的独立正负软权不同。它的重要局限也很具体：K-hop邻居一开始就全部当正，局部误连会污染正分布；每个anchor两套估计网络可能计算/存储开销大；DPP与hardness weighting再叠加，无法从整体表2直接归因某一组件；负权是否非负、概率估计校准与测试选择细节待核。作者消融支持四组件配方有价值，但不证明所有节点都应按同一规则转正或DPP总有效。未训练、未定题。
