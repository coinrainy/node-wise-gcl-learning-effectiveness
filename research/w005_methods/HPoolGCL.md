# HPoolGCL — Augmentation-Free Cross-Granularity Graph Contrastive Learning With Hierarchical Pooling
Fenglin Cen, Shijie Liu, Quan Feng, Tiantian He, Ji Xu. CAAI Transactions on Intelligence Technology 11(2), 610–632, 2026-01-19 online. [DOI及正式开放全文](https://doi.org/10.1049/cit2.70096)、[固定作者代码@ab39573](https://github.com/Heycen/HPoolGCL/tree/ab3957358d359a686abb73c0aaf3ca69a42b3821)。W005-E R6。**论文核心机制及公开训练/目标/读出代码已核，公开实现不完整，实际池化层文件缺失。** 原文HTML §3.3–3.5 Eq1–8、Fig2说明、Table3/4/8、§4.7（图示消融作者描述）；未解析PDF，不宣称重核每个理论证明/图数值；无训练或复现。历史E3线索及GL-GCL报告相关比较作为起点。

## 研究目的及完整论文机制
区别群体平均/聚类式coarsening：这里保留真实节点的逐层子集而不是将多个成员映射成一个新超节点。图层次改变同一节点的结构观察与实际参与角色。无随机图增强。以当前共享GCN编码原图H0；SAGPool在当前层H上用GCN计算重要性，按固定比例p取top-k，原输入特征/邻接按保留索引形成诱导粗图；共享编码器重编码，迭代K层。论文兼容gPool、MVPool等选择池化；并非任意聚类池化都能直接保留同一节点实例的跨层对应关系。K是池化层数，p是保留比例，均非真实类数。每层独立投影器产生Z_k。上一迭代原图H作为停止梯度目标（不使用EMA或独立学习target）。每层均对原图目标，而非仅与上一层对比。
- Eq3最细粒度 L0=log N−mean cos(z_0i, target_i)/tau；N是常数，不是实际负分母。没有传统真实节点实例负。
- Eq4粗粒度：对保留节点i的投影，原图目标中的自身为正，其余已被该层累计舍弃的全部真实节点为负；其他仍保留节点不参与负分母。不同层保留/舍弃决定任务对象。Eq5 MGC=alpha L0+beta mean_k Lk。
- Eq6–8 HiCR：相邻层的逐维二阶矩对角差平方＋lambda 跨层匹配节点矩阵的Frobenius范数平方；后一项惩罚整个跨层矩阵（包括对角），并非只去除off-diagonal。论文称协方差/方差但字面定义H^T H未中心化归一，和实际代码差异如下。总损失MGC+gamma_p HiCR。模型意图是共同学习多层结构中的节点表示及信息保留，最终原图投影前H直接线性评价。论文声称池化学习效果，须与实际梯度分开。
- 举例：A/B/C/D/E/F原图，一层保留A/B/C/D、二层保留A/B。A在两层都参与正向自身任务；C/D第一层是保留节点，第二层变为真实负；E/F两层为负。不同层保留者之间没有常规实例竞争，不能把粗粒度真实负称为完整传统节点负池，也不代表舍弃节点与保留节点必然不同类。此为例示。

## 实际公开代码
[models/HPoolGCL.py](https://github.com/Heycen/HPoolGCL/blob/ab3957358d359a686abb73c0aaf3ca69a42b3821/models/HPoolGCL.py)、[embedder.py](https://github.com/Heycen/HPoolGCL/blob/ab3957358d359a686abb73c0aaf3ca69a42b3821/embedder.py)、[main.py](https://github.com/Heycen/HPoolGCL/blob/ab3957358d359a686abb73c0aaf3ca69a42b3821/main.py)、[utils.py](https://github.com/Heycen/HPoolGCL/blob/ab3957358d359a686abb73c0aaf3ca69a42b3821/utils.py)静态核查。
- coarsen实际固定2层、3投影器；共享Encoder（GCNConv及BN等），按perm1及perm1[perm2]抽原始x及池化边重编码，x_p1/x_p2弃用。neg_all_indices2用原图累计删除索引，Eq4的实际真实目标负池正确匹配所见论文结构；loss_fn使用exp(cos/tau)/N+eps，无异节点分母。target每次AdamW step后在eval/no_grad中从同一online encoder重算（不是EMA），下次当前训练使用。代码loop外仅调用一次model.train()，每轮末eval()后未恢复，故后续forward一般在eval模式（仍可反传，但BN/训练态不同），不能认定作者结果由此版本生成。
- **实际池化梯度重点**：可微返回值x_p1/x_p2弃用，fitness传入loss_fn、loss_pool但从未使用，剩余连接仅整数perm和edge_index的选择。按可见标准离散索引路径，loss没有到评分值/池化打分参数的直接可微梯度；共享encoder变化会改变下一轮分数/索引，不等于pool评分参数本身通过loss训练。仓库缺import的models/layers_pyg.py，无法核自定义SAGPool内是否另有特殊路径或副作用，故不宣称实跑梯度为零，也不证明论文消融无效。main.py相对导入及类名PoolGCL_ModelTrainer与实际HPoolGCL_ModelTrainer也不一致；不能直接声称原版可运行。若未来借鉴需核完整实现及实际评分梯度。
- loss_pool实际对x、y、x_pool分别中心化，C0/C1除各自n−1/m−1，对角差用mse；C_xz=(x_pool_centered^T y_centered)/(n−1)，注意分母仍上层n而非保留m，redundancy=mean(C_xz^2)。lam乘方差项而非论文lambda乘冗余项；gam默认1。论文公式、实现归一化/系数、层数均需分别记。该项经H对共享encoder可微，不因此证明可微训练top-k打分模块。
- embedder.infer_embeddings原图encoder.eval+detach，线性LogSoftmax头，20固定划分（非20独立encoder种子）；每划分固定头训练轮次，不按val选择头，外层best_epoch直接按平均test_acc最大，记录对应val；严格违反项目测试隔离。主训练损失不输入标签、类数；标签仅用于下游分类/聚类等评价，K=2不是真类数。但**缺传统真实节点实例任务**且删节点成为负的假设不保证语义可靠，不能作为合规源框架。

## 作者证据与价值
Table4作者完整CS/Physics/Computers/Photo/WikiCS=93.61/95.89/90.23/93.52/80.74%，属于作者协议；Table8 random pooling=93.23/95.22/88.74/92.55/78.67，TopKPool=93.37/95.60/89.77/93.17/79.81，加HiCR=93.53/95.72/89.92/93.35/79.84，说明简单层次选择也有较强比较价值，HiCR边际不大。Fig4作者描述去MGC、去粗层负RN、改为传统全异节点负(w/o SE)、去HiCR均下降；未提取图中的精确数值，不能说传统负一定不利：原方法仅粗层改变负池且与其他组件配合，公开测试选择/评分梯度未解决。Table3 hidden 1024–2048、独立投影等配置，不能直接与历史小容量GRACE排名。
与[HCL](HCL.md)同属节点选择产生嵌套粗图：HCL每层节点-图摘要判别，HPoolGCL不同层的同一节点实例对应关系，粗层负来自累计舍弃节点。与IGCL-CS固定分区均值代替个体、DCMSL社区摘要可微损失实质不同。值得保留的是不同层次改变节点实际学习职责、层次选择和目标相互作用的完整组织；若发展项目方法必须保留传统节点实例对比中的其他真实节点负样本，不默认池化删掉节点就是可靠负、不以传播/增强重做D001，不把代码修复当新贡献。无新增实验、未定题。
