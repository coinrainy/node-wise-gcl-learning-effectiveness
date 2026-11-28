# AutoSSL — Automated Self-Supervised Learning for Graphs

## 身份与证据
Ying Jin, Xuan Zhang, Shumin Deng, Wei Liu, Siheng Chen, Xin Wang, et al. ICLR 2022，[正式OpenReview论文](https://openreview.net/forum?id=rFbR4Fv-D6-)、[PDF](https://openreview.net/pdf?id=rFbR4Fv-D6-)；[作者代码固定提交a136cfdd](https://github.com/ChandlerBang/AutoSSL/tree/a136cfdd97606dab4cf974188b85efd812c17c0c)。F-R16，2026-11-28，历史C1-021线索及R14 C2补强任务，非首次发现。原文§3.1–3.2/4.1–4.3、Table1/2/4、Appendix C/E及核心代码auto_ssl.py/meta_auto_ssl_homo.py/train_es.py/train_meta.py与5个task实现已核；未运行。**这是一般图SSL任务组合框架，不是完整节点身份负样本GCL。**

## 完整学习框架与五项任务
单图X/A，共享一套一层GCN encoder，五项任务各有task-specific discriminator/预测头。每项任务的loss加权和更新共享encoder，任务头分别由各任务损失训练；任务权重不是编码器/任务分支独立训练。
1. **DGI**：原始节点表示与图级summary做互信息判别，负例由随机打乱节点特征形成腐化表示，不是其他真实节点身份负。
2. **CLU**：预测Metis图划分产生的节点伪标签。
3. **PAR**：对原始属性做K-means聚类并预测伪标签。
4. **PAIRSIM**：属性空间cosine KNN图上的正节点对，与从该KNN图补集采样的负节点对作二分类，输入为两节点表示绝对差。属于真实节点对关系预测，但不是标准InfoNCE的同ID正/异ID负池。
5. **PAIRDIS**：根据图中一、二、三跳关系为节点对赋距离类别，另采样图中三跳扩展图之外的负节点对，四分类。仍是关系预测，不是身份对比。
以上标签由图划分、属性聚类、特征KNN、最短路径或随机置换产生；预训练搜索不使用真实节点标签/真实类数。真实类别数仅用于下游分类头和NMI评价。代码中CLU固定10类；PAR按数据集固定nparts（Citeseer1000、Photo/Computers100、Wiki20、其他400）；PAIRDIS四类、PAIRSIM两类。它们都是预训练任务的伪标签/类别数超参，不是读取真实类数。

## 两种任务权重搜索方式
共同目标：L(θ,λ)=Σ_i λ_i L_i(θ)，以无标签的图结构代理衡量学到的表示是否“有意义”。
- **AutoSSL-ES**：CMA-ES搜索连续λ；每轮抽取8组候选，分别训练共享encoder并计算伪同配性，更新候选分布。论文约束λ_i∈[0,1]，不是必须和为1的simplex；作者将ES定位为直接寻找任务权重，搜索后可用权重重新训练。候选训练成本较高。
- **AutoSSL-DS**：可微分元梯度在线调整λ。原文从内层训练轨迹反传元梯度，公开代码采用一步近似：对加权loss做create_graph，使用自定义Adam计算并应用encoder更新，再将伪同配性梯度通过该参数更新向量传回λ；task heads由各任务优化器更新。代码将λ限制到[0,1]，未作sum-to-one归一，故各项总尺度也会变化。它是全图级任务权重更新，不是逐节点选择任务或训练时间调度。

## 伪同配性代理的实际含义及理论边界
论文先对当前节点表示做K-means，得到伪类别；硬伪同配性为图边两端伪类别相同的比例。DS的可微损失则使用聚类中心的softmax距离分配，最小化边两端概率向量的L1差；代码get_loss_homo对arxiv/Computers用10簇、其他数据用5簇，软概率尺度2σ²=0.001。真实标签不参与该代理，但代理直接偏好沿图边平滑的伪类别。对同配图可能合理，对异配图或不受同配偏好的下游任务不一定合适。
原文Theorem 1的表述条件为二元且类别平衡的伪标签/真实标签，而实际代码使用5/10个聚类的多类soft assignment；理论界不能不加说明地视为对代码多类实现的直接保证。作者也明确说明最大化上界不保证MI最优。代理提升不等同冻结线性分类必然提升。
任务权重不是简单根据单任务loss大小排序，而是依据加权训练后伪同配性的变化决定；然而它仍只提供一种单一结构代理，可能抑制与边平滑不一致但对其他下游任务有用的任务。

## 作者实验与证据
作者使用8个图（Physics、CS、Photo、Computers、WikiCS、Citeseer、CoraFull、ogbn-arxiv），一层GCN、hidden512、5 seeds；下游节点分类为冻结embedding上的logistic regression。论文Table1 ACC示例：
| 数据 | 最佳单任务 | AutoSSL-ES | AutoSSL-DS |
|---|---:|---:|---:|
| Citeseer | DGI 71.64 |72.14|72.00|
| Computers | PAR 87.26 |87.26|88.18|
| CoraFull | DGI 60.42 |61.01|61.10|
| Photo | DGI 92.08 |92.04|92.71|
| CS | PAR 92.75 |93.26|93.35|
| Physics | PAR 95.07 |95.57|95.13|
| ogbn-arxiv | DGI 67.95 |68.31|69.13|
AutoSSL多数图/变体超过最佳单任务，但Photo-ES略低于DGI、Computers-ES与PAR持平；不是所有数据和搜索方式都增益。论文观察不同单任务在不同数据上的强弱不同，说明任务价值依赖数据/下游任务。作者说labels never used for task search；NMI的聚类数按真实类数仅用于下游评价，不是预训练搜索输入。
代码路径： [auto_ssl.py](https://github.com/ChandlerBang/AutoSSL/blob/a136cfdd97606dab4cf974188b85efd812c17c0c/auto_ssl.py)、[meta_auto_ssl_homo.py](https://github.com/ChandlerBang/AutoSSL/blob/a136cfdd97606dab4cf974188b85efd812c17c0c/meta_auto_ssl_homo.py)、[train_es.py](https://github.com/ChandlerBang/AutoSSL/blob/a136cfdd97606dab4cf974188b85efd812c17c0c/train_es.py)、[train_meta.py](https://github.com/ChandlerBang/AutoSSL/blob/a136cfdd97606dab4cf974188b85efd812c17c0c/train_meta.py)。代码实际任务实现：CLU [clustering.py](https://github.com/ChandlerBang/AutoSSL/blob/a136cfdd97606dab4cf974188b85efd812c17c0c/selfsl/clustering.py)、PAR [partition.py](https://github.com/ChandlerBang/AutoSSL/blob/a136cfdd97606dab4cf974188b85efd812c17c0c/selfsl/partition.py)、DGI [dgi.py](https://github.com/ChandlerBang/AutoSSL/blob/a136cfdd97606dab4cf974188b85efd812c17c0c/selfsl/dgi.py)、PAIRSIM [pairsim.py](https://github.com/ChandlerBang/AutoSSL/blob/a136cfdd97606dab4cf974188b85efd812c17c0c/selfsl/pairsim.py)、PAIRDIS [pairdis.py](https://github.com/ChandlerBang/AutoSSL/blob/a136cfdd97606dab4cf974188b85efd812c17c0c/selfsl/pairdis.py)。下游评估读取真实标签，但预训练task search没有标签派生输入。

## 与PARETOGNN、GraphTCM及直接GCL的关系
AutoSSL的协调位置是**全局任务权重由伪同配性代理决定**；PARETOGNN则在每步用共享encoder的任务梯度做MGDA，不依赖同配代理；GraphTCM测量一个任务的冻结表示对其他任务的可迁移性，再后融合，不是共同训练。三者不是同一类“自动加权”。
AutoSSL作为C2邻近证据，说明任务权重可以随数据而变，但不直接证明适合项目的节点身份负GCL：五任务中只有DGI为MI对比且负例为特征腐化；PAIRSIM/PAIRDIS是节点对伪目标，不是传统同ID正/真实异ID负InfoNCE。它不能直接作为本项目底座，也不应把伪同配性代理当下游分类替代。无新训练。
