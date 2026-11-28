# FNC — Boosting Contrastive Self-Supervised Learning with False Negative Cancellation

Tri Huynh, Simon Kornblith, Matthew R. Walter, Michael Maire, Maryam Khademi. WACV 2022。[CVF原文](https://openaccess.thecvf.com/content/WACV2022/papers/Huynh_Boosting_Contrastive_Self-Supervised_Learning_With_False_Negative_Cancellation_WACV_2022_paper.pdf)，[固定实现 adf5da5d](https://github.com/google-research/fnc/tree/adf5da5d0b9e62a090c0bbf7db52e6195dc6daad)。**跨领域视觉SSL**，R8核§3.2/4.1 Eq2–3、Fig4–5/Table1/3及objective.py/run.py/README。不是GCL效果。原文两策略与公开默认代码区分。

## 学习方式
SimCLR v2式ResNet50、3层MLP投影，随机图像裁剪、颜色及模糊；同图像两个主观察为正，不同真实图像为负。为anchor同一图像生成额外support crops，以当前表示的最大或平均余弦相似度评分真实负。按top-k/阈值或交集选F。每批随当前编码器重新选择，没有持久的未知关系标签。
- elimination：保留同身份正，F从负分母移除；固定F时被选负logit直接梯度为零。
- attraction：F纳入额外正，原候选仍在完整分母，对所有正逐项平均负log-softmax；固定集合时dL/dl_j=p_j−1/|P|（正），不是始终吸引每个选中项。
两种利用应分开理解：一个停止排斥，另一个改变匹配目标。更多support本身不是额外学习目标（在仅用于关系检测的设置）；multi-crop变体才让support参加实际loss。
## 代码
objective.py blob 6ae270a1…：add_contrastive_loss拆为2+support_size视图，当前归一化向量全support max分数，排除同ID全部视图后，top-k与threshold取交集；所有视图轮流当anchor，分子对同ID的其余视图及F取平均logit，完整候选logsumexp（只屏蔽anchor自身）。最终按2/视图数缩放。memory变体利用当前EMA向量与memory计算mask；主损失query与memory比较，类似额外匹配。所读公开objective.py这两路径是**attraction+multi-crop**，不把其当原文独立elimination消融实现。run.py默认support_size8、fn_topk10、fn_threshold.7、memory_multiplier16，不等于表1最优配置；README linear eval通过固定encoder训练线性头。未运行，其他分支和发表配置未全认证。
## 作者证据
ImageNet100epoch、batch4096、LARS、冻结LR Table1：基线66.41，最佳报告elimination 67.43（max, support8, top8）、attraction 68.16（max, support8, top4）；不同top-k，非同集合严格因果对照。Fig4/5说明不可靠检测对attraction更敏感。Table3 multi-crop 68.50→70.42，加入momentum 69.16→71.43。不能跨视觉图任务排名。
## 研究认识
和B的IFL（原池全保留的额外匹配）、GRAPE的降权/增正、MDGCL的消除+剩余缩放、IFND的逐步关系采纳有直接比较价值。识别正确与否、利用行为、候选数量及梯度彼此相关；支持集合不自动等于更好分类。不默认移植图增强、support crops或视觉批量/记忆设置；图上多种结构关系与普通真实负共存的问题需单独研究。
