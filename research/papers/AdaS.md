# AdaS — Boosting Graph Contrastive Learning via Adaptive Sampling

证据状态：作者全文核心机制、实验及公式已核；未取得可确认官方代码，严格无标签先验设置、实际负权梯度和数值实现待核。TNNLS 35(11), 15971–15983, 2024，DOI 10.1109/TNNLS.2023.3291358；[作者接受稿](https://gcatnjust.github.io/ChenGong/paper/wan_tnnls23.pdf)。复用[历史方向发现](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/PHASE2_DIRECTION_DISCOVERY.md)，B-R5实际复读 §III C–E Eq3–8、Alg1、Fig3、TableIII/VII/VIII及设置。不是论文复现。

## 研究目的与完整框架
原有实例对比只区分同节点/其他节点，单调困难采样会强化潜在同类假负。作者发展非单调采样分布和极化正则，使当前编码器学习与后续采样互相影响，而非另建真实类别分类器。GRACE版本：原图两次增强、共享原编码框架、同节点跨视图正、同/跨视图其余真实节点负，双方向合并；保留基础模型表示形成和原图冻结读出。论文 f 表示比较用编码结果，具体 projection、分批实现待代码确认；另有 MVGRL 版本，节点—图判别职责不同，不能与GRACE的真实节点竞争机制混同。

## 学习目标及反馈
- Eq3：困难度 D=f(x)·f(x')/σ，采样分布 q_alpha(x')∝exp(−(D−α)^2)p(x')。在 α 附近重要性较大，而非单调强化最大相似负。其目的分布应限制真实异类，但训练不能观测该条件，需后续去偏。
- Eq4：PoR=log[sum exp(ReLU(α−D))/sum exp(ReLU(D−α))]。在固定候选与独立 D 的分析下，最小化使 α 以下 D 增大趋近阈值、以上 D 继续升高；并非直接把所有真实负推远。结合非单调采样，使过易负进入有效范围、过度相似负离开高采样区域。实际编码器梯度叠加主损失、共享表示及采样相关导数；不能从PoR单项断言语义效果。
- Eq6–8：用 PU 式混合分布校正，q^−=(q−τ^+ q^+)/τ^−，τ^−=1−τ^+；Monte Carlo/重要性采样近似进入对比目标。保留真实节点竞争，不把估计先验当真标签。作者称先验可估计/设超参，实际选择、截断、有限样本保护、权重是否停止梯度等没有官方实现可认证。训练L_con为双方向平均的校正对比目标+λPoR。
- 独立分析：即使暂忽略校正和归一，w(D)exp(D)=exp(−(D−α)^2+D)的最大点在α+0.5（若在允许范围内），不在α；真实负贡献不等于采样概率。不能把曲线峰值当梯度峰值。

## 作者结果
TableIII（Cora/CiteSeer/PubMed ACC%）GRACE 80.31/69.35/78.67；HBNM+GR 83.02/70.72/79.30；DCL+GR 81.33/70.65/79.50；AdaS+GR 83.51/72.19/79.86。TableVII去PoR 82.79/71.12/79.35，完整83.51/72.19/79.86。TableVIII MVGRL 81.82/70.90/76.70，去PoR 82.05/71.23/76.78，完整82.81/73.16/80.47。作者20 train/class、30 val/class、其余test，10次重复，不推定10独立encoder种子。敏感性图报告测试表现；实际选参是否隔离test待核。属于作者协议内证据，不跨论文排名。

## 可发展认识
相比ProGCL按估计可靠性×相似度、AUGCL不确定性、NegAmplify/AdNGCL参与难度日程，AdaS同时发展改变负学习区域的正则与采样目标。值得研究整体编码目标怎样使后续竞争有价值，而不是再设计一个相似度函数；与NML-GCL的学习负度量、IFL的重新匹配形成不同反馈方式。独立比较须包含普通目标、仅采样、极化/去偏各机制、原图冻结表示及真实负作用；不默认迁移PU推导、α或GRACE，不宣布实际分类提升。

## R6逐篇梳理补充：问题形成、前序工作与贡献边界（2026-11-29）

**正式题录：** Sheng Wan, Yibing Zhan, Shuo Chen, Shirui Pan, Jian Yang, Dacheng Tao, Chen Gong. *Boosting Graph Contrastive Learning via Adaptive Sampling*. IEEE TNNLS 35(11), 15971–15983 (2024). DOI: [10.1109/TNNLS.2023.3291358](https://doi.org/10.1109/TNNLS.2023.3291358)。[PubMed正式题录](https://pubmed.ncbi.nlm.nih.gov/37440376/)；[作者全文](https://gcatnjust.github.io/ChenGong/paper/wan_tnnls23.pdf)。

### 研究问题和完整机制的精确理解

标准节点级GCL保留同一节点跨视图正样本，并把同/跨视图的其他真实节点放入负项。AdaS面对两种冲突：均匀负样本中易负信息有限；最相似负样本又可能是假负。它不把相似度越高直接等同于越困难、越值得强化。

对anchor i和候选负j，定义 (D_{ij}=f(x_i')^Tf(x_j^-)/\sigma)，用
[
q_\alpha(x_j^-)\propto\exp[-(D_{ij}-\alpha)^2]p(x_j^-)
]
构造在相似度α附近权重最大的非单调采样分布。随后以PU分解
[
q^-_\alpha=(q_\alpha-\tau^+q^+_\alpha)/\tau^-,
\quad \tau^-=1-\tau^+
]
定义理论真实负分布，再通过重要性采样进入pairwise contrastive loss。

PoR为
[
L_{pr}(x_i')=
\log\frac{\sum_j\exp(\operatorname{ReLU}(\alpha-D_{ij}))}
{\sum_j\exp(\operatorname{ReLU}(D_{ij}-\alpha))}.
]
对D低于α的项，减小PoR的方向是提高D并趋近α；对D高于α的项，减小PoR的方向也是提高D、进一步超过α。结合qα后，低于α的候选向采样峰值移动，高于α的候选采样权重下降。**PoR本身不是把所有负样本推远，也不是逐一识别假负；它与原有对比损失共同作用，改变当前及后续的负样本重要性。**

### 前序工作与真实新增

- **HBNM（Robinson et al.）**：以单调方式提高高相似负样本权重；AdaS改为以α为中心的非单调分布，并加入PoR。
- **DCL（Chuang et al.）**：PU方式修正总体负质量；AdaS将PU分解用于相似度调整后的qα分布。
- **LMCL（Chen et al., ICML 2021）**：AdaS作者团队此前已提出Distance Polarization regularizer。LMCL对一般样本对归一化距离使用双阈值，惩罚落入中间间隔的距离；AdaS则将极化思想改为单阈值α、anchor—负样本相似度上的PoR，并与非单调采样耦合。**极化思想本身不是AdaS首次提出，AdaS的贡献是面向图GCL负样本分布的适配和联合组织。**
- **ProGCL**：以Beta混合后验估计真实负可靠性，并结合相似度形成权重、增加混合困难负；AdaS没有逐负样本可靠性模型，使用相似度核分布和PoR。
- **AUGCL**：按每个anchor的候选负亲和关系二分并用Deep Gambler估计不确定性；AdaS没有逐anchor学习的关系估计器，而使用统一α控制相似度分布。

ProGCL和AUGCL是本次独立交叉比较，并非AdaS原文明确引用的前序来源。

### 作者证据与边界

作者Table II的GRACE→AdaS-GR结果：Cora +3.20pp、CiteSeer +2.84pp、PubMed +1.19pp、Computers +0.21pp、Photo +6.17pp、Coauthor CS −0.02pp（基本持平）。MVGRL→AdaS-MV六个数据集分别提高0.99、2.26、3.77、1.91、4.69、1.52pp。作者Table VII/VIII显示，加入PoR相对仅使用AdaS采样，在Cora、CiteSeer、PubMed均有增益。作者报告10次重复、20 train/class和30 val/class，冻结表示后逻辑回归；严格的encoder seed和超参数test隔离细节仍不充分。α需要人工调整，λ过大可严重损害表现。

**PU/实现缺口：** Eq.(6)–(8)需要τ+和q+_α期望；论文说τ+可估计或设为超参数，但Algorithm 1只列X、A、T、α、λ，未充分交代无标签节点任务中τ+与q+_α的具体估计。作者公开仓库master提交 `3e0dfd9b13abff596a6af3096f5bbb25c70d096a` 的递归文件树272项、code目录55项，未找到AdaS训练实现；仅找到论文PDF。

**独立理论检查：** 论文Eq.(12)的MI下界推导使用“λLpr>0”，但Eq.(4)本身不保证PoR非负：若所有负样本D>α，分子为N，分母大于N，因此Lpr<0。故该下界至少需要额外条件；不能从现有公式推出其对任意训练状态成立。这不否定实验表现，但应收窄理论保证的表述。

完整逐篇分析见[W005 R6-4报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/W005_STAGE1_ALL_PAPERS_R6_04_B_P005_ADAS_2026-11-29.md)。代码未运行。

**后续发展比较（非AdaS前序）：** NML-GCL（IJCAI 2025）进一步将负关系度量交给可训练网络，与图编码器交替优化；AdaS则使用解析形式的qα和PoR，不训练单独的负度量网络。两者都改变负向比较的作用，但一个是全局α控制的非单调采样，一个是数据驱动的逐anchor负度量。详见[W005 R6-4报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/W005_STAGE1_ALL_PAPERS_R6_04_B_P005_ADAS_2026-11-29.md)。
