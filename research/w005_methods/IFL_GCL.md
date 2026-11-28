# IFL-GCL：InfoNCE Is a Free Lunch for Graph Contrastive Learning
## 来源与范围
SIGIR 2025，[DOI](https://doi.org/10.1145/3726302.3730007)，[作者预印本 v1](https://arxiv.org/html/2505.06282v1) §3.2 Eq20–27、Algorithm 1、§4 Table1/Fig3。本轮新增固定公开实现核查：[Camel-Prince/IFL-GCL@4ebb358c](https://github.com/Camel-Prince/IFL-GCL/tree/4ebb358c3e3344afe3ae44dedc1c536867808c51)，model.py、pre_train.py、main.py、eval.py、utils.py。代码静态核查，不运行训练，不确认论文全部表值来自此提交。
## 研究问题与作者思路
作者分析标准 InfoNCE 的最优得分与正关系的密度比及排序，认为普通实例训练有机会发现语义相关的真实节点，不必从一开始依赖额外聚类或属性/结构的人工筛选。其 IOD 单调排序假设比完全随机标记正关系的假设弱，但仍是理论前提；不能等同有限训练中的余弦分数是校准同类概率。
## 完整学习框架
保留 GRACE/GCA 的随机删边/特征掩蔽、共享 GCN、非线性 projection、同节点跨视图基础正例、同/跨视图真实节点候选、双向对比。先进行普通训练；warmup 后利用当前表示的相似分数和阈值发现 U+（同/跨视图），周期性重新计算，而非永久累加。增加对应实际节点的加权逐正例 log-softmax 项，沿用原候选分母。区别于先把相似节点彻底删除或把全部正例指数相加再取 log。最终使用原图编码器 H（不使用 projector）训练线性评估器。
## 目标、更新与重要实现发现
固定源码 GRACE.semi_loss：B 为跨视图 exp(cos/tau)，R 为同视图对应量，A=B.sum(1)+R.sum(1)−diag(R)。每个候选的 log 项为 −log(B/A) 或 −log(R/A)，同视图自身清零。打开 theroy_view，达到 start_debias_epoch 后，周期计算 detach 的 R_W、B_W：可按行除以对角或全局 (S−min)/max（不是严格 min-max）；低于阈值置零；beta 非零时缩放，stay_diag_eye==1 时跨视图对角置1。最终选 W>0 的逐项加权损失 concat 后按所有入选项数取均值，不是逐 anchor 等权，也不是除权重总和。未入选的真实节点仍在全分母，入选的额外正节点也留在分母。
对固定选择和权重的一行，p_j=exp(l_j)/sum exp(l)，总目标质量 T_i=sum_j w_ij，梯度为 T_i p_j−w_ij（再乘全局归一及方向系数）。因此入选并不保证对该 logit 净吸引；未入选项仍有竞争作用。新增项数和权重总和也改变 anchor 贡献。这是本轮代数分析，不是作者新增实验。不能将“重分类”简化成二值移除负样本。
另见源码 loss 双向连续调用 semi_loss(h1,h2) 与 semi_loss(h2,h1)，缓存文件名仅 dataset/model，未区分方向；刷新时后者覆盖前者，非刷新时双方读取同一缓存，方向权可能错配。batched 路径分母看全库但正项矩阵仅选 B[:,mask]/R[:,mask]，存在块内选正与归一对角索引差异；不能假定与非分块等价。未运行以确认实际影响。
## 实验、协议与边界
论文 Table1：GRACE→IFL-GR 的 Cora 83.97→85.40、CiteSeer 70.75→71.83、PubMed 86.34→86.54、Computers 88.51→89.00%；GCA→IFL-GC Cora 84.79→85.35、Photo 92.81→93.13%。论文称 1:1:8 和一次预训练、多次线性评估；不当成多个独立 encoder 种子。Fig3 诊断的同类比例/监督表示相似性先升后降，真实标签和监督模型用于作者诊断，不用于所读普通无标签 pretrain 路径。
代码 eval.py：原图 H detach，numpy L2 normalize，sklearn logistic CV；IID 随机划分实际为10/40/50，WikiCS 使用公开划分。class_weight 在划分之前由所有标签计算，存在下游测试类别分布信息泄露；不能沿用为项目严格协议。main.py 的 repeat_n_times_sft 按 mean_val_acc 选择预训练检查点并记录对应 test，每次调用可能重划分；不误称该路径用 test 指标直接选 checkpoint。其它配置、分块路径、数据文件与论文协议对应尚未认证。
## 研究价值
从成熟全节点竞争中学习关系，再反馈给逐项对比目标，是重要的不同学习方式。对 B 的价值不仅是挖正，而在于潜在负关系不必简单硬删除；对 E/F 共享的重点是全局任务归一化、同节点/其它真实节点不同角色及反馈。可能的方向是同样关系依据下比较消除排斥和改变匹配任务，不将增加正例数或训练历史相似度本身当成新贡献。严格固定划分、下游标签隔离、独立编码器种子后才可实验判断。
