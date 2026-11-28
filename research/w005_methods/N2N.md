# N2N — Node-to-Neighbourhood Alignment（CVPR 2022 → TPAMI 2024）
会议版：Wei Dong, Junsheng Wu, Yi Luo, Zongyuan Ge, Peng Wang, *Node Representation Learning in Graph via Node-to-Neighbourhood Mutual Information Maximization*, CVPR 2022. [正式原文](https://openaccess.thecvf.com/content/CVPR2022/html/Dong_Node_Representation_Learning_in_Graph_via_Node-to-Neighbourhood_Mutual_Information_Maximization_CVPR_2022_paper.html)。
期刊版：Wei Dong, Dawei Yan, Peng Wang, *Self-Supervised Node Representation Learning via Node-to-Neighbourhood Alignment*, TPAMI 46(6), 2024. [DOI](https://doi.org/10.1109/TPAMI.2024.3358541)、[正式全文公开副本](https://openreview.net/pdf/05663bc21779a3b5f80fb53d0368c86a81bf0bfe.pdf)、[arXiv 2302.04626](https://arxiv.org/pdf/2302.04626)、[固定代码 d3df730](https://github.com/dongwei156/n2n/tree/d3df730eb060b569a71758baf17caf1d30eeec25)。
W005-E R9。**期刊/会议核心框架、实际旧版URL训练和TAPS已核，正式PDF正文可读但截图验证受阻；作者预印本截图补核（索引3/4/5/10）。期刊完整复现代码未单独确认。** 复用[历史direction-2比较](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/direction-2/research/phase2/direction-2/MECHANISM_COMPARISON.md)及[群体关系报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/direction-2/research/phase2/direction-2/GROUP_RELATION_REVIEW.md)，纠正将JL、URL、NF混用或将TAPS-1视为多成员的风险。未运行。
## 机制及版本
- 输入普通属性图X,A；节点编码MLP，不要求在每层做图传播。TAPS用两个邻接指示行的二元联合概率/互信息估计结构依赖，仅在已有相邻节点对中排序，离线确定邻居；TAPS-1选择一个，TAPS-k选多个，N2N使用全邻域。k是邻居数不是类别数。
- 原文§III surrogate InfoNCE：同层节点h_i与所选邻域表示a_i比较，分子exp(sim(h_i,a_i)/τ)，分母Σ_j exp(sim(h_i,h_j)/τ)，包括自身。其他真实节点负样本竞争保留，但不是常规双视图同一节点跨视图正样本项；聚合a_i甚至不一定作为独立key进入分母。TAPS-1时选中的正邻居也进入分母。与NCLA先比较每个成员再求和不同，N2N在表示层形成一个组合对象。
- 期刊§V/Fig1说明先构造输入层邻域均值、共享MLP编码两套输入；§III的目标以隐藏节点/邻域均值表述。非线性下MLP(mean X)≠mean MLP(X)，不武断把两种路径认作完全相同。公开旧URL采用后一种聚合编码向量的路径。原文讨论图平滑及表征学习，但实际关系对比与图传播应分开，不重启D001。
- JL是联合监督路径：分类CE与对比加权，不能作为无监督预训练证据。URL独立无监督学习后冻结表示分类。期刊另新增NF-N2N，通过节点邻域对齐及图信号去相关（whitening/auto/cross-correlation等）避免坍塌，缺少传统节点实例对比中的其他真实节点负样本机制，不纳入本项目直接框架。README中明确区分CVPR路径和NF路径。
## 实际公开URL实现
[unsupervised_representation_learning_main.py](https://github.com/dongwei156/n2n/blob/d3df730eb060b569a71758baf17caf1d30eeec25/unsupervised_representation_learning_main.py)、[mut_sampling.py](https://github.com/dongwei156/n2n/blob/d3df730eb060b569a71758baf17caf1d30eeec25/mut_sampling.py)、[tools.py](https://github.com/dongwei156/n2n/blob/d3df730eb060b569a71758baf17caf1d30eeec25/tools.py)、README。
- Dense/ReLU隐藏层默认512，训练dropout，末层Dense(num_classes)。返回末层y及末层前隐藏H；TAPS-1由预存index gather对应H/y，多成员分支用预存稀疏邻接矩阵乘H/y；mut_sampling先估计邻接行MI、选择top-k并对A mask，再由get_L_DA构造稀疏矩阵；k=None使用全邻域。没有每轮在线聚类。
- 训练同时对H和y计算loss_dot_product，均为未显式归一化的点积指数，区别原文cos描述。分母含全体（或预设连续partition内）真实节点及自身；分子邻居/邻域聚合，后者未必在分母。两个loss、两端梯度经同一MLP更新，无detach。Keras L2 regularizer被挂到Dense但所见custom GradientTape未显式加model.losses，不能默认实际执行L2。CLI is-sampling-one为type=bool，字符串False不是可靠切换方式；不能凭参数名字认定聚合分支实际执行。
- **类别数硬约束**：labels.npy的one-hot维度直接用于末层num_classes，并参与预训练loss；虽训练目标不输入真实类别索引，仍不合规。此为公开旧URL实现事实，不能直接归于期刊所有实验。若未来适配应使用不依赖真实类别数的固定维度并独立验证，不能把修复直接称新方法。
- 固定预训练达到pretext_reduction_epochs（默认510）后model(features,training=False)返回隐藏H作为冻结读出；脚本有交互继续输入。下游Dropout+单Dense，固定预存train/val/test，停止依据训练loss历史，逐轮打印test；未见按test挑预训练checkpoint，外部调参和dropout运行态未实测。默认一个预训练及一次下游运行；num_run为后者重复。不能把作者JL或NF性能用于URL主张。
## 作者证据（明确版本）
arXiv 2302.04626 Table2 URL Micro-F1（%）：Cora/CiteSeer/Photo，随机1=82.50/75.06/86.07；TAPS-1=84.66/77.44/89.40；TAPS-3=87.96/78.36/90.61；全邻域=88.20/79.54/91.08。PubMed TAPS-5 89.88，高于全邻域89.30；不称邻居越多越好。作者划分与普通项目10%/验证协议未匹配，公开脚本真实类数及期刊实验代码对应仍待核。作者标签一致性/平滑分析为诊断，不当训练依据。正式PDF截图受阻，以上精确表值按预印本，不冒充终版逐表视觉确认。
## 研究价值
保留节点级异节点竞争时，可以将真实局部成员的组合表示作为学习对象，而非简单给多个节点同时设正关系；需区别单邻居、多个成员、实际共享encoder路径和最终读出。历史H/Z正关系组合、FOSSIL集合匹配、NCLA多成员分别比较均有实际联系而非同一种机制。历史W001局部负集中与W004自身辅助近似收益提示，不预设邻域群体必然提供独立收益。无新训练或选题。
