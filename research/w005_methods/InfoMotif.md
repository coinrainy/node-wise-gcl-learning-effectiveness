# InfoMotif — Beyond Localized Graph Neural Networks: An Attributed Motif Regularization Framework

Aravind Sankar, Junting Wang, Adit Krishnan, Hari Sundaram. ICDM 2020 pp.472–481 [DOI](https://doi.org/10.1109/ICDM50108.2020.00056)；KAIS 2022扩展版 [DOI](https://doi.org/10.1007/s10115-022-01694-5)，[作者托管PDF](https://sundaram.cs.illinois.edu/pubs/2022/2022_Sankar_neural.pdf)；[会议版官方固定代码cca1ffa](https://github.com/CrowdDynamicsLab/InfoMotif/tree/cca1ffa14cc94408a5c4c50b7b1707c608e3bc9b)。W005-E R12。**邻近半监督节点分类方法，不是本项目合规GCL。** 期刊版正文Eq3–4、6–13、Algorithm1及作者表可读；PDF截图超时，表值据正文；公开代码明确引用2020会议版，不将二者逐项等同，未运行。

## 原文完整学习组织
共享基模型GNN先生成节点表示。多个motif类型（有向结构等）各自有可重叠实例，每个中心节点可属于同类型多个实例。结构类型t的门控线性变换产生节点的类型相关表示，中心及成员向量经注意力池化得到每个实例向量；同中心的多个同类实例产生摘要。motif正/负任务通过类型专属判别器区别真实属性结构实例和属性被扰乱的相同拓扑实例；属于同一中心和同类模式的成员为共同摘要提供信号。作者Eq3/4、6–13以互信息判别正则表示不同motif结构学习，负例不是全部其他真实节点向量之间的传统实例竞争。各类型学习共享基础编码器参数。
分类使用不同类型表示的节点敏感加权组合：跨motif注意力产生α_vt，辅助正则也根据节点具有哪些类型及其任务权重组织。另根据训练节点的注意力分布与平均分布的偏离程度设置novelty/样本权重。算法同时考虑监督节点分类和motif判别；辅助无标签学习并不意味着完整训练为无监督。最终监督分类器与编码器共同优化，非冻结后线性探针。真实类数用于分类头；无监督预训练任务不保留传统节点实例对比中的其他真实节点负样本。

## 会议版公开实现与期刊描述的边界
[train.py](https://github.com/CrowdDynamicsLab/InfoMotif/blob/cca1ffa14cc94408a5c4c50b7b1707c608e3bc9b/train.py)、[models/model.py](https://github.com/CrowdDynamicsLab/InfoMotif/blob/cca1ffa14cc94408a5c4c50b7b1707c608e3bc9b/models/model.py)、[layers/dgi.py](https://github.com/CrowdDynamicsLab/InfoMotif/blob/cca1ffa14cc94408a5c4c50b7b1707c608e3bc9b/layers/dgi.py)、[attention.py](https://github.com/CrowdDynamicsLab/InfoMotif/blob/cca1ffa14cc94408a5c4c50b7b1707c608e3bc9b/layers/attention.py)、[encoder_attention.py](https://github.com/CrowdDynamicsLab/InfoMotif/blob/cca1ffa14cc94408a5c4c50b7b1707c608e3bc9b/layers/encoder_attention.py)、[readout.py](https://github.com/CrowdDynamicsLab/InfoMotif/blob/cca1ffa14cc94408a5c4c50b7b1707c608e3bc9b/layers/readout.py)、[utils/data_process.py](https://github.com/CrowdDynamicsLab/InfoMotif/blob/cca1ffa14cc94408a5c4c50b7b1707c608e3bc9b/utils/data_process.py)：
- 每类型一个DGI模块，dense sigmoid逐元素门控共享GCN的真/腐化向量。按预枚举实例索引取成员，每实例沿成员轴attention求和，再沿该中心的实例轴取平均，得每中心类型向量；AvgReadout(positive,None)沿中心batch求均值，sigmoid得批次摘要。Bilinear判别真实/腐化中心类型向量与该批次摘要。这与期刊版中心内部实例级判别不完全相同，不能说会议公开实现保证逐实例关系对应。腐化通过全图属性行随机置换再编码，未强制每个成员属性都不同。
- 同类型attention的评分为中心与成员拼接后单线性，softmax沿成员轴；同实例中心线性项对成员相同而抵消。仍有成员自身权重和类型门控，不等于全模型没有注意力。跨类型attention用于实际分类融合，返回用于辅助BCE权重和监督样本权重的副本clone().detach()；因此这部分权重不直接经BCE求导，但分类融合路径仍可训练。
- 初始pre_train阶段仅motif BCE，之后加真实标签CE（alpha .7/.3，同一Adam更新共享编码、类型模块、监督头）；并非期刊算法严格交替训练。预训练也有val标签评估/模型选择，不视为严格无标签编码器选择。预测取共享GCN、类型门控、跨类型attention及监督分类头；代码softmax后传CrossEntropyLoss，实际输入非原始logits，未运行。
- 数据先保留最大连通分量，随机20% val，训练比例由testing参数决定；作者期刊Cora2485节点，非普通Planetoid2708配置。代码版本存在旧依赖及硬编码CUDA等可运行边界，未修复。

## 作者实验与可继承价值
期刊Table4 20%训练节点时 GCN→InfoMotif-GCN：Cora81.6→85.7、CiteSeer75.8→77.7、PubMed85.7→87.5；40%时82.0→87.4、76.6→78.5、86.1→88.3。作者Table7文字报告删除novelty weighting约下降1%、删除task weighting约下降2%，不同任务权重均有作者依据，但这些是半监督结果，不证明无监督冻结分类的收益或具体公开会议代码版本相同。PASCAL主要在编码中使用motif计数，InfoMotif另为不同结构类型设置辅助学习任务，且任务/读出有实际配合。值得保留的是同一个节点可以同时参与多个不同结构模式的共同学习，而非照搬腐化负、监督头或多任务权重。和FOSSIL/TriCL有群体学习对象方面的关联，但真实节点负与普通图适配不同。不以图增强、传播或重建为默认路线。
