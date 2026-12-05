# POT — Provable Training for Graph Contrastive Learning

## 身份及证据
Yue Yu, Xiao Wang, Mengmei Zhang, Nian Liu, Chuan Shi. NeurIPS 2023. [正式PDF](https://proceedings.neurips.cc/paper_files/paper/2023/file/9d75de47462ffe77addaa7b985fc6d8e-Paper-Conference.pdf)。历史C1-001及[完整历史机制报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/PHASE4_NODE_TRAINING_SIGNAL_COMPARISON_POT_HCHSM_GRADE_2026-11-26.md#2-pot从节点级-infonce-异质性到最坏情形-margin-正则)（blob d6b1c0db）；F-R14建立主文档，复用已核理论问题并补核当前[作者代码ad4910b9](https://github.com/VoidHaruhi/POT-GCL/tree/ad4910b9b400a51c14d5f4205a0d2a633da3e610) GRACE路径model/train/my_utils/eval/config。核原文Def1/2、Eq3–5/Alg1/Table2及截图3/6。**原文核心框架与GRACE实际代码已核，未复现；不宣称最坏情况理论保证成立。** 其他三个插件实现沿用历史证据/未逐一重审。

## 学习组织
保留基础GCL的双观察共享GCN和身份正、真实异节点负及普通NCE。原文对两层GCN、允许的拓扑删边范围建立传播矩阵元素界及激活线性松弛。对每节点在另一视图构造W_i=normalize(z_i)-mean_{j≠i}normalize(z_j)，即同ID正与平均真实负的差向量。固定该观察，尝试为另一观察的anchor z_i·W_i计算最坏情况的下界；交换两观察再计算。不同于最大困难负或原InfoNCE的log-sum-exp。用两个方向各自的compactness分数作为BCE logit、全1为目标（非真实标签），联合(1-kappa)L_NCE+kappa L_POT，原真实负竞争保留。低分数的BCE对logit梯度绝对值较大，但不保证整体参数梯度或真实类别收益；不做节点困难采样，不是训练轨迹反馈。

单视图最小值(另一观察固定)与两视图同时取最小的定义不同；后者≤前者。边界传播近似并非实际穷举全部增强；不能把每步POT分数称为严格下界或证明所有增强下每个负均可分。原文平均负不等于最困难负。WikiCS上500对增强的loss差异仅证明自监督loss异质性，不证明高loss节点真实分类更弱。

## 实际GRACE代码和本轮补核
[train.py](https://github.com/VoidHaruhi/POT-GCL/blob/ad4910b9b400a51c14d5f4205a0d2a633da3e610/GRACE/train.py) blob193fa008；[model.py](https://github.com/VoidHaruhi/POT-GCL/blob/ad4910b9b400a51c14d5f4205a0d2a633da3e610/GRACE/model.py) blobe7754df1；[my_utils.py](https://github.com/VoidHaruhi/POT-GCL/blob/ad4910b9b400a51c14d5f4205a0d2a633da3e610/GRACE/my_utils.py) blob47d56566；[eval.py](https://github.com/VoidHaruhi/POT-GCL/blob/ad4910b9b400a51c14d5f4205a0d2a633da3e610/GRACE/eval.py) bloba0d72eef。
- 两次独立删边，属性dropout注释掉；编码器全图两层，GRACE InfoNCE使用两层projector后余弦，同/跨侧真实负，双向。POT分数直接作用于未投影表示/GCN参数，Wcl用对侧normalize(z)构造，无detach；两方向联合Adam，非教师冻结。重要的学习位置差异：H用于POT，Z用于原对比。PubMed/Computers/WikiCS固定4096节点子集进入NCE，pot_batch可进一步选子集，实际并非所有图每步全部anchor。Wcl取该子集的真实节点均值；边界矩阵及实际增强邻接按同node_list裁剪行列，排除批外消息。不能将之称全图鲁棒保证。
- 历史已确认Appendix A.2 Eq19→20中间邻居j1激活松弛系数被替为目标i系数的索引依赖丢失；旧四节点反例数字不重现。当前代码get_crown_weights按节点生成权重，XW_tilde逐节点算后用实际增强邻接两次传播，不等同论文固定目标i权重应用于整个二跳范围；此外第二层preactivation界使用原图固定首层H计算HW，并未完整传播首层扰动界，最后分数直接使用sampled edge_index_1而非对区间邻接求最坏值。仅静态事实，不能视为严格认证，也不以修正理论为论文新贡献。代码的PReLU松弛alpha取activation.weight.item()，斜率在此计算路径停止梯度。
- 最终原图encoder eval、detach线性LogReg，固定epoch结束报告且每100epoch评价；主要新发现：train.py L173–174给引文图的preload_split为(train_mask,val_mask,test_mask)，eval.py L32却按(train_mask,test_mask,val_mask)解包。因此所核引文图普通log_regression路径在真实test上选classifier epoch并返回真实val的对应结果。非引文图generate_split返回(train,test,val)与解包相合。此为固定公开代码确定的split次序不一致；未运行，不断言论文作者表由该路径产生。完整超参/其他插件待核，项目严格评价不能照搬。
- Cora作者代码config隐藏128/投影128，200epoch，tau .7；Photo 256/64、1000epoch、tau .2。kappa默认0.5另有参数，不能当所有正式表配置。

## 作者实证（原文）
Table2 Micro-F1%，Cora/CiteSeer/Photo：
GRACE78.2/66.8/91.2→79.2/68.7/91.8；GCA78.6/65.0/91.5→79.6/69.0/92.0；ProGCL77.9/65.9/92.1→79.9/67.7/92.4；COSTA79.9/66.8/91.5→80.5/67.9/92.2。均为作者配方结果，引用图公开划分、其余随机10/10/80，冻结分类声明；前述公开split问题使不能认证作者表实际评价完全严格。Computers各方法改善亦有，但不证POT对原先高loss节点逐节点收益。作者边界推导主要覆盖拓扑删边，属性增强附录尚未完成。
## F关联
POT保留普通竞争且在另一表示位置增加稳定判别要求，连接H/Z历史有效位置认识、SimGRL/RELGCL有限比较与Contrast-Reg辅助判别。不是IFM统一margin的行权等价，也不是必须采用复杂bound的方案。既有理论疑点不否定实证或宽泛研究方向；保持经验机制和证据边界，未重新训练或选题。