# GraphACL (NeurIPS 2023) — Simple and Asymmetric Graph Contrastive Learning without Augmentations

Teng Xiao, Huaisheng Zhu, Zhengyu Chen, Suhang Wang. NeurIPS 2023, pp. 16129–16152. [正式论文PDF](https://papers.neurips.cc/paper_files/paper/2023/file/3430bcc30cdaabd0bf6c5d0c31bda67c-Paper-Conference.pdf)，[arXiv](https://arxiv.org/abs/2310.18884)，[作者官方代码](https://github.com/tengxiao1/GraphACL)，固定main代码树SHA \`c3aa4b2ba8b901c630140c7ab689a8cb4a693457\`。  
**注意：** 本文与TKDD 2024同名的图级GraphACL（Graph Adversarial Contrastive Learning）不是同一篇论文。  
证据状态：NeurIPS正式全文、Eq.(3)–(5)、Appendix A.1、官方同配图代码homo/main.py、model.py、utils.py已核；未运行代码。

## 1. 完整学习目标：邻居预测与负样本均匀性

GraphACL不使用两张随机增强图，也不使用同一节点跨视图身份匹配。作者将节点表示学习组织为两个相互配合的要求：

1. **邻居表示预测（prediction）**：对中心节点 \(v\)，在线编码器得到 \(v=f_\theta(G)[v]\)，预测器输出 \(p=g_\phi(v)\)；目标编码器为一跳邻居 \(u\in\mathcal N(v)\) 提供正目标表示 \(u=f_\xi(G)[u]\)。目标是让中心节点的预测表示与其一跳邻居的目标表示保持较高相似度。邻居集合是正目标，不要求邻居与中心节点的原始表示直接相等。
2. **负样本均匀性（uniformity）**：从同一个online encoder得到其他节点表示 \(v^-=f_\theta(G)[v^-]\)，作为负样本参照，鼓励节点表示在表示空间中保持分散，防止所有节点坍缩为相同向量。

作者先写出预测目标与均匀性目标的组合 \(L_{COM}=L_{PRE}+L_{UNI}\)，并指出直接最小化该组合存在表示范数退化问题；随后利用上界推导得到最终GraphACL目标Eq.(5)：

\[
\mathcal L_A=-\frac{1}{|V|}\sum_{v\in V}\frac{1}{|\mathcal N(v)|}
\sum_{u\in\mathcal N(v)}
\log
\frac{\exp(p^\top u/\tau)}
{\exp(p^\top u/\tau)+\sum_{v^-\in V}\exp(v^\top v^-/\tau)}.
\]

因此，**最终训练不是简单地把两个独立loss并列相加**，而是把邻居预测正项与在线节点表示的均匀性负项整合在一个目标分母中。论文Appendix A.1说明该目标近似对应邻居预测与uniformity要求的联合优化。

## 2. 负样本究竟是什么？

GraphACL中的 \(v^-\) 是同一online encoder产生的节点表示，来源为节点空间 \(V\)。作者的均匀性损失可通过随机采样K个节点近似；固定官方同配图代码则直接计算全体节点之间的相似度矩阵并求和。

这与传统节点级InfoNCE有重要区别：
- 正目标是中心节点的一跳邻居表示，不是同一节点的另一视图表示；
- 负样本来自同一个online encoder，而不是另一增强视图；
- 均匀性项面向整个节点表示集合，不是先对每个anchor筛选一组语义负样本；
- 代码计算全体节点的相似度和，包含对角线自相似项；没有按常规InfoNCE方式显式排除anchor自身；
- 同一个节点表示既可能作为中心节点参与预测，也可能作为其他中心节点的负样本参照。

因此，GraphACL的负样本更准确地说是**用于节点表示均匀性约束的真实节点表示**，不能直接说它保留了GRACE式跨视图身份实例负样本任务。

## 3. 非对称编码器与梯度路径

GraphACL使用：
- online encoder \(f_\theta\)；
- target encoder \(f_\xi\)，由online encoder初始化并通过EMA更新；
- predictor \(g_\phi\)，只作用于online encoder的中心节点表示。

梯度路径：
- 邻居预测项通过 \(p=g_\phi(v)\) 更新online encoder和predictor；
- 正目标邻居表示 \(u=f_\xi(G)[u]\) 来自target encoder，不通过该目标反向传播；
- uniformity负样本 \(v^-\) 来自online encoder，因此均匀性项会共同更新online encoder产生的节点表示；
- target encoder参数通过EMA更新，而不是由对比损失直接更新。

因此，同一个online节点表示同时受到“预测其他节点邻居目标”和“与全体节点表示保持分散”两种要求；target encoder则提供相对平稳的一跳邻居目标。

## 4. 官方同配图代码核查

固定版本主要文件：
- [homo/main.py](https://github.com/tengxiao1/GraphACL/blob/c3aa4b2ba8b901c630140c7ab689a8cb4a693457/homo/main.py)
- [homo/model.py](https://github.com/tengxiao1/GraphACL/blob/c3aa4b2ba8b901c630140c7ab689a8cb4a693457/homo/model.py)
- [homo/utils.py](https://github.com/tengxiao1/GraphACL/blob/c3aa4b2ba8b901c630140c7ab689a8cb4a693457/homo/utils.py)

代码实现与论文的对应关系：
- \`Model.pos_score\`：对每条图边计算target encoder源节点表示与online predictor目标节点表示的相似度，并对每个中心节点的邻居得分取平均；这实现一跳邻居预测目标。
- \`Model.neg_score\`：用online encoder的全部节点表示计算两两指数相似度矩阵，并对每个节点求和；再对邻居边对应的正项与该负样本相似度和进行log-sum-exp聚合。
- \`Model.forward\`：返回 \(-pos\_score+neg\_score\)，即Eq.(5)的实现形式。
- \`update_moving_average\`：在每次online optimizer step后，以EMA更新target encoder。
- \`get_embedding\`：只返回online encoder在原图上的节点表示并detach，投影/predictor输出不作为最终节点表示。

预训练循环调用 \`model(graph, feat)\`，没有把真实标签或类别数传入模型损失。数据加载会读取labels和num_class，但这些变量只用于后续LogReg评价。线性评价在固定train/val/test划分上训练LogReg，验证准确率选择分类器训练轮次，测试准确率在验证改善时记录；没有用test选择预训练encoder checkpoint。

## 5. 作者实验与项目适配边界

论文报告GraphACL在同配与异配图上均有表现，目标是从一跳邻居模式和二跳monophily中学习节点表示。官方代码提供同配图与异配图两套入口。

**对本项目的定位：**
- 它是直接节点级自监督表示学习方法，预训练损失不使用真实节点标签；
- 负样本来自真实节点表示，但不是传统同节点跨视图InfoNCE负样本；
- 正目标是邻居表示预测，属于用户不希望作为主要方向的预测式学习任务；
- 其uniformity项是理解负样本如何与另一学习目标共同塑造节点表示的重要参照；
- 因此本项目将其作为主题四的邻近比较目标案例，不作为直接方法底座或已满足传统节点级负样本约束的合规候选。

本轮未运行、未复现。
