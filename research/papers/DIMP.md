# DIMP — Self-Supervised Graph Neural Networks via Diverse and Interactive Message Passing

## 文献与实现

- Liang Yang et al., *Self-Supervised Graph Neural Networks via Diverse and Interactive Message Passing*, AAAI 2022.
- 原文：[AAAI PDF](https://cdn.aaai.org/ojs/20353/20353-13-24366-1-2-20220628.pdf)。
- 公开实现：[chensnail/DIMP](https://github.com/chensnail/DIMP)。本轮静态核对了节点任务的 model、训练与分类器代码；未确认该仓库为作者官方发布版本，因此只作为公开实现证据。
- 证据状态：原文完整；公开实现部分核。

## 完整学习框架

DIMP 的核心贡献是编码器中的 message passing，而不是新的对比任务。

普通 message passing 把源节点表示以相同方式发给不同邻居，并对各属性通道使用统一传播权重。DIMP 改为：

- 消息同时由源节点和目标节点的表示决定；
- 使用两个节点表示的逐元素乘积形成消息；
- 对不同通道使用不同的传播权重。

作者证明该更新与重叠社区检测的 EM 迭代存在等价关系。学得的节点向量可解释为节点在多个社区中的软成员分布；这属于编码器产生的表示结构，不等于模型另外设置了社区级对比任务。

## 实际自监督目标

DIMP 明确沿用 DGI 的 local-global Infomax 目标：

- 正样本：原图中节点表示 \(h_i\) 与全图 mean summary \(s\)；
- 负样本：将原图节点属性随机打乱后，经同一 DIMP encoder 得到的 \(\tilde h_i\)，再与原图 summary 比较；
- 判别器：双线性 node-summary 打分；
- 损失：BCE / JS 型局部—全局判别。

所以，DIMP 只有一个 node-global 任务。它没有独立 node-node、node-community 或 community-community 对比；重叠社区性质来自消息传递更新，而不是另一个训练损失。

## 评价及代码边界

- 原文使用自监督预训练，再以 SVM 对冻结节点表示进行下游分类；节点分类实验使用少量训练标签。
- 公开实现使用 Logistic Regression 评价，与论文所述 SVM 不完全相同。
- 公开代码的正、负输入通过同一 DIMP encoder 前向计算；代码中还存在未在主 forward 路径使用的备用成员/输入，不能把这些成员误读成额外任务。
- 未发现预训练使用真实节点标签或真实类别数的证据；但公开实现并非经作者官方仓库确认，不能将静态代码细节直接等同于论文全部实验配方。

## 对 W005-F 的意义

DIMP 展示了一个重要区别：编码器可以通过消息传递本身形成带有群体/社区结构的节点表示，但训练目标仍然只是 DGI 式 node-global 判别。

因此，“表示中包含社区结构”与“显式设置社区学习任务”是两件不同的事。DIMP 应作为编码器与任务分工的邻近参照，不应计为多任务对比方法，也不满足传统真实节点负样本要求。