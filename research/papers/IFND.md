# IFND — Incremental False Negative Detection for Contrastive Learning

Tsai-Shien Chen, Wei-Chih Hung, Hung-Yu Tseng, Shao-Yi Chien, Ming-Hsuan Yang. ICLR 2022。[正式公开原文](https://openreview.net/pdf?id=dDjSKKA5TP1)，[arXiv v6](https://arxiv.org/abs/2106.03719v6)，[作者代码入口](https://github.com/tsaishien-chen/IFND)本次核查访问404，不能声称代码已核。**跨领域视觉SSL，核心原文已核**，R8读§3.1–3.3/4.1/4.4 Eq1–5、Table6、附录反馈说明。无本项目训练。

## 完整学习方式
ResNet50、三层128维projector、通常同图像两增强为正、其他实际实例负。ImageNet主实验基于MoCo v2及PCL、动量feature bank；§4.3消融用无memory的SimCLR实现。逐epoch以当前全部图像encoder表示做k-means，最接近中心产生伪标签；以该中心相似度指数占各中心指数和计算每个样本置信度（Eq2使用z而聚类处写f(i)，具体投影位置需源码）。仅对置信度最高的预定比例接受伪标签，其余赋各自独特的实例身份（不是把它们视作一个unknown组）。
接受比例随epoch线性0→100%，每次重新聚类/选择，某个实例的接受/伪标签不必永久保持。对于尚未接受的样本，保留普通实例学习与真实负角色，暂缓的是伪标签关系使用，不是暂缓节点/图像学习。接受且同伪标签的两个不同实例被视作潜在假负。多种k定义不同粒度，按各粒度loss平均；不是需要所有粒度一致才转关系。ImageNet主设置k=1000/3000/10000，其中1000等于该基准类别数；CIFAR100消融k=100，不能证明完全独立真实类数。
Eq3 elimination：保留身份正、去掉同接受伪标签的其他真实负；Eq4 attraction：以它们作额外正，完整分母保留，各正log概率平均；作者最终使用elimination。训练逐步形成表示并重新赋关系。冻结encoder线性评估；实际代码细节未确认。
## 作者实证与边界
CIFAR100 Table6（k=100，SimCLR型）：原身份71.5；从头100%接受+消除71.3；第100/1000 epoch一次性由0到100%+消除73.1；线性0→25/50/75/100%+消除72.5/73.0/73.5/74.0；同线性0→100%但吸引70.2。MTPR/MTNR以真实标签事后诊断，与训练关系区分。ImageNet200epoch MoCo v2 67.5、IFND69.7。不能把固定K及作者图像评估数字移为图节点证据。FNC表1不同最优top-k条件下吸引更好，IFND此控制下消除更好：不是矛盾的普遍结论，而是关系噪声、目标和设置共同影响。
## 可发展认识
与CGDS固定排序扩参与、AGE重排/收缩、IFL在线增正对照。逐渐让可靠关系影响原身份比较，不要求每个不确定对立刻确定为正或完全排除。该方式具有跨领域成熟证据，不能把日程或同簇消除直接当新颖GCL方法；若发展须保持真实负、独立真实类数、冻结H并匹配接受量、实际训练对象、刷新预算等成熟替代。
