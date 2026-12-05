# StructComp：结构压缩与节点表示学习

## 身份、来源与证据状态
Shengzhong Zhang, Wenjie Yang, Xinyuan Cao, Hongwei Zhang, Zengfeng Huang. **StructComp: Substituting propagation with structural compression in training graph contrastive learning.** ICLR 2024。[原文](https://arxiv.org/pdf/2312.04865)；[OpenReview](https://openreview.net/pdf?id=a4DBEeGfQq)；[固定代码](https://github.com/szzhang17/StructComp/tree/fa5d095444f750e9bdd72b600e8e11e9b24a6e58)。R10 核查正式稿正文、公式与关键页图，核查 GRACE 路径的 train/networks/utils/classification。未运行代码。OpenReview PDF 截图受限，使用 arXiv 正文页核对。

## 完整框架
- 输入属性图 A、X，固定 METIS 分区。设 P 为按群体规模归一化的节点到社区矩阵。用 Xc=P^T X 得到各社区的平均特征，Ac=P^T A P 得到粗图结构（在依赖邻接关系的单视图目标中使用）。
- 原文不是新增一套普适对比损失，而是保留 SCE、COLES、GRACE、CCA-SSG 等原方法的学习目标，将训练对象换为社区；训练阶段使用 MLP 替代 GNN 的逐层消息传播。单视图方法用粗图关系组织任务；多视图方法用 DropMember 从同一社区抽取成员并重新均值，形成对应社区的两种观察。GRACE 版本的正对象为同社区另一视图，负对象为其他社区（同/跨视图）；CCA-SSG 本身无负样本。
- 训练完毕，将 MLP 权重用于原图 GNN 推理，读出节点向量，投影器不用于最终分类。不能把“最终每个节点有不同表示”理解为训练阶段仍有逐节点实例判别。理论依赖结构低秩等假设，不认为任意分区都精确等价原图传播。

## 固定代码核查（GRACE）
[src/grace/train.py](https://github.com/szzhang17/StructComp/blob/fa5d095444f750e9bdd72b600e8e11e9b24a6e58/src/grace/train.py)、[networks.py](https://github.com/szzhang17/StructComp/blob/fa5d095444f750e9bdd72b600e8e11e9b24a6e58/src/grace/networks.py)、[classification.py](https://github.com/szzhang17/StructComp/blob/fa5d095444f750e9bdd72b600e8e11e9b24a6e58/src/grace/classification.py)：
- METIS 默认 cluster=300，去重空 partptr。view1 是全部成员平均，view2 每轮 random.sample 无放回抽 floor(size/2) 个成员（与论文 Bernoulli DropMember 描述并非逐字一致）。若产生单成员社区，空集合均值可能为 NaN，静态风险，未执行确认。
- 一层 Linear+PReLU，二层投影 ELU，温度 .5；GRACE 双向分母包括全部跨视图社区及同视图其他社区。训练中没有传统节点实例对比中的其他真实节点负样本池。
- 周期性复制 lin1 权重和 bias、PReLU 至原图 GCNConv；无需再训练 GCN。no_grad 读取，model_test 未显式 eval，但该 GCN 路径无 dropout/BN，不能据此声称结果错误。
- classify 加载预存 train/test split 文件，50 次 LogisticRegression；每 10 epoch 及第 1 epoch 评价，未见自动 test-max 保存，但有周期性测试暴露。训练目标和分区参数未见直接读取真实类数；完整调参协议未独立核验。单视图代码本轮未逐一审计。

## 作者实验与判断
正式稿 Table 1 同作者协议（每类20标签，其余测试；50次划分/运行，不能当50独立预训练种子）：GRACE→GRACE+StructComp：Cora 78.5→79.7，CiteSeer 68.9→70.5，PubMed 76.1→77.2，Computers 76.2→80.6，Photo 85.1→90.0。作者报告平均提升2.6pp。其他底座总体有收益但非每个数据集均升（SCE CiteSeer71.7→71.5、COLES Computers79.5→79.4）。协议与本项目不直接匹配，不是我们实测。

## 研究资产
从个体任务改成社区共同训练再迁移到个体推理，是一条明确的学习组织方式。与 IGCL-CS、DKGCCL 联系：前者以群体压缩任务替代节点比较；后者明确指出纯群体表示弱化个体信息。不能因此恢复 D001 的传播压缩创新路线；此处只保留群体作为学习单位与个体作为读出单位的区分。当前 GRACE 压缩路径不满足传统节点级负样本要求，不能作直接合规底座。
