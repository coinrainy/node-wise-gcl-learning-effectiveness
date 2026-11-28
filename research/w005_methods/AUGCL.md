# AUGCL — 基于不确定性的有效困难负样本学习
TNNLS，2024在线，arXiv:2301.13340 v2。状态：论文核心机制、节点作者结果已核；公开GraphCL图级实现静态核查，节点GCA实现未取得。整理于2026-11-28。
来源：[原文](https://arxiv.org/pdf/2301.13340) §III-B–E Fig2 Eq1–7、TableII/IV/VI；[代码](https://github.com/mala-lab/AUGCL) main.py blob f7a02b9aa386fd9f542c54d53ff5c291df136197、uncertaintymodel.py blob 25e80663fd28a11aff11ffda76c67ee53ef3247b；[B-R1 §3.3](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/4819ef29015c0f2407ccb4c31e794acf03d2b6d2/research/W005_B_R1_NEGATIVE_SUITABILITY_HARDNESS_UTILIZATION_2026-11-28.md)。

## 学习问题与机制
仅依靠相似度挑困难负，可能强调同类；作者从anchor相对的整体关系划分找边界对象。先划分靠近anchor与另一组（两个关系组而非真实类别），用Deep Gambler网络学习伪二元关系，并输出第三个不确定性通道。边界不确定性作为负学习困难权，而不是预测同类真值。

## 完整节点框架
GCA式双增强、共享图编码器与节点对比，保留同ID正和真实负项。先普通对比获得嵌入，从候选相似关系二分；训练辅助不确定性估计器，节点任务抽样M个候选控制成本。估计器训练一次，后续使用其不确定性u_ij给负指数项乘w_ij=alpha*u_ij，继续训练节点表示；最终学习后表示作正则逻辑回归评价。原节点编码器的职责仍是身份对比，辅助网络用于分配负样本学习作用，不是新的群体表示任务。高不确定性不保证真负，也可能是错误划分边界。

## 代码与评价边界
公开GraphCL图级路径：每行跨观察余弦作一维KMeans(2)，同ID所在簇记1；普通预训练→10轮估计器训练→固定估计器对当前观察算uncertainty→逐行均值归一且detach，正对角置1，再乘分母。此路径不等于论文节点GCA实现；不得把图级训练长度、网络输入和权归一原样写成节点事实。论文K=2与真实类别数无关；节点参数及最终选参协议仍待核。

## 作者实验及发展空间
作者TableII GCA→GCA+AUGCL：WikiCS 78.08→78.59，Computers87.80→88.94，Photo91.99→93.43。TableIV同协议ProGCL-weight 78.33/88.68/93.01。TableVI不确定性估计消融是图级，不能当节点组件独立证据。可继承相对边界困难性和固定估计器/学习反馈差别；与ProGCL可靠困难软权、NML联合学习比较。注意整体划分仍可能仅来自单一相似度，并不保证额外语义；区分困难估计与实际训练作用，不把两个分数乘积当研究贡献。