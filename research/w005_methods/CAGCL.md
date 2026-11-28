# CAGCL — A Community-Aware Graph Contrastive Learning Model for Social Bot Detection

Kaihang Wei, Min Teng, Haotong Du, Songxin Wang, Jinhe Zhao, Chao Gao. CIKM 2025, pp.3282–3291. [DOI](https://doi.org/10.1145/3746252.3761411) · [CIKM官方论文目录](https://www.sigweb.org/toc/cikm25.html) · [作者公开代码](https://github.com/cgao-comp/CAGCL)。

**证据状态：正式会议目录摘要及作者公开代码静态核查；论文全文未取得；代码未运行。** 该方法是社区引导节点级正负关系学习的直接邻近例子，但属于有监督异构社交机器人检测，不满足本项目的无监督预训练要求。

## 1. 作者框架与公开实现范围

作者摘要确认CAGCL分为三个主要组成：
- 利用潜在社区结构发现群体模式；
- dual-perspective community enhancement模块，增强结构感知与社区内部拓扑一致性，支持更深的社区内消息传递；
- community-aware contrastive learning模块：同社区节点作为正样本对，不同社区节点作为负样本对。

公开仓库固定检查版本为[main@50ece328](https://github.com/cgao-comp/CAGCL/tree/50ece328e47d0516bfdc9fc1b8d28500c9479a2f)。以下是代码实际实现，不冒称与论文全文逐式一致。

## 2. 社区形成：结构重构后再做二类聚类

作者公开的DANMF.py和danmf_*.py显示：
1. 初始节点输入由归一化节点度和随机非负特征组成，不使用节点属性或真实标签作为DANMF输入；
2. 通过图邻居聚合、逐层非负自编码器及整体重构损失学习节点结构表示；
3. 最终表示通过KMeans形成社区。

但三个数据集的公开生成脚本均设置layers=[128,64,2]并调用get_communities(n_clusters=2)。这与社交机器人检测的二分类任务类别数一致。即使聚类训练本身没有直接读真实标签，**社区数2仍然使用了任务类别数信息**，不符合本项目“预训练不使用真实类别数”的要求。

社区分析脚本还会读取标签并统计每个社区的bot/human比例，写入community_data.json；当前主训练脚本不读取该JSON，故这部分属于分析输出，不应误说它直接参与模型训练。

## 3. 节点编码与社区增强

以Cresci15版本model.py为例：
- description、tweet、numerical、categorical四类属性分别经MLP映射；
- 社区one-hot embedding也经MLP映射，并与其他属性表示拼接；
- 两层RGCN（两种关系类型）编码异构社交图；
- 第一层RGCN后，代码对同社区边额外聚合源节点输入表示：edge_community_weight大于0.5的边被选中，按weight乘x[src]乘0.1累加到目标节点的第一层表示；
- 代码将同社区边权设为1、跨社区边权设为0.2，但由于额外增强只保留大于0.5的边，跨社区0.2不会进入该额外增强路径；原RGCN仍按原边类型消息传递。

因此，社区信息并非只用于对比样本选择：它还作为显式输入特征进入编码器，并改变同社区边上的消息聚合。

## 4. 社区引导节点对比损失（公开代码）

compute_contrastive_loss对全体节点或最多5000个节点计算表示相似度。超过5000时使用固定步长索引抽样，不是每轮随机抽样。

- 社区one-hot向量两两点积大于0，得到同社区mask；
- 去除对角线后，同社区其他真实节点为positive；
- 不同社区真实节点为negative；
- 节点投影表示经L2归一化，点积除以temperature得到logit；
- 代码计算每个anchor的同社区平均正logit、异社区负logsumexp，组合为负正均值加负logsumexp；
- 另加node_similarity_weight加权的同社区相似度项和L2正则，再乘contrastive_weight。

这不是跨视图同身份正样本的GRACE式目标，也不是社区原型InfoNCE。公开代码没有target encoder或独立community-level对比损失。

## 5. 完整训练目标与读出

三个数据集的main脚本都执行：
总损失 = 训练节点真实bot/human标签的CrossEntropyLoss + community contrastive loss。

其中交叉熵直接使用训练节点的真实标签；对比损失同时优化共享RGCN、属性映射、社区特征映射、投影头等参数。最终使用分类头输出bot检测结果，没有“无监督预训练后冻结编码器再训练线性分类器”的流程。

因此：
- 社区对比项本身是无监督的真实节点正负关系目标；
- 整个CAGCL训练过程是监督分类与对比学习联合优化；
- 不能把它归为无监督节点级GCL预训练方法。

## 6. 作者代码的评价边界

每个数据集脚本先用validation accuracy选择epoch checkpoint；随后分别运行5个随机种子，并在脚本末尾按test accuracy选出最高的seed作为“Best Result”。这是公开代码的测试集参与最终结果选择边界，不应将该脚本输出直接视为严格独立测试的均值。没有运行作者代码，不推断论文正式表格必然完全由当前仓库脚本生成。

## 7. 与E/B已有方法的区别

- **CAP**：社区代表子图筛选同社区真实节点正样本、异社区真实节点负样本；CAGCL还把硬社区信息输入编码器，并在同社区边上增加消息增强，同时联合监督分类。
- **GDCL（B）**：从可学习表示聚类形成伪簇，聚类目标与节点实例对比反馈更新；CAGCL的社区标签由独立DANMF结构聚类预先生成，主模型中固定。
- **gCooL**：有节点—社区中心目标；CAGCL没有独立社区中心对比，而是同/异社区真实节点对比。
- **Community-CL**：比较跨视图社区成员归属列向量；CAGCL直接比较节点表示，并以硬社区标签确定正负集合。
- **DCMSL**：节点实例对比和社区池化对比共同优化；CAGCL不做社区均值表示对比，社区主要改变节点输入、消息传递和节点正负关系。

## 8. 项目适配与可发展价值

CAGCL提供一个具体的社区作用组合：社区成员关系既可以直接定义真实节点的正负集合，也可以影响输入表示和消息传递。它说明“社区仅作为负样本筛选器”并非唯一实现方式。

但它不适合直接迁移为本项目方法：
- 使用真实训练标签进行监督分类；
- 社区数硬设为2，使用任务类别数；
- 社交机器人数据是异构社交网络，不是一般同配属性图；
- 公开代码按测试集选择五个seed中的最佳结果；
- 没有冻结节点表示线性分类评价。

值得保留的是完整机制事实及其不同作用位置，而不是把其监督性能当作无监督GCL证据。未运行代码或复现作者结果。