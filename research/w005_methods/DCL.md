# DCL — Debiased Contrastive Learning

NeurIPS 2020, Chuang et al. [论文](https://arxiv.org/abs/2007.00224) · [v3 正文](https://arxiv.org/html/2007.00224v3) · [作者代码固定版本](https://github.com/chingyaoc/DCL/tree/7d6345f6a2e4e2615e63f39966ad0dad3f54f954)。B10-F2 核原文 §3–5、Eq5–8 及 main.py/model.py/linear.py；跨领域基础机制，不计作新的节点级 GCL 方法。

## 完整机制
原图像框架保留同实例两次增强、共享 ResNet50、归一化投影、同实例正样本及其他实例真实负样本。原始采样分布被看作真负与潜在同类混合；用正类先验 π=τ+ 和正样本期望估计修正整体负指数质量，不需要判断哪个负样本是假负。单正、M=1 实现：P=exp(l+)，S=Σ_j exp(l_j)，N 为负数，温度 t，G=max((S−NπP)/(1−π), N exp(−1/t))，L=log(P+G)−log P。下界来自单位归一化相似度。理论另允许 M 个正样本估计，不能把单正代码等同所有理论设定。π 为同类先验而非温度；其值及正分布代理的可靠性是迁移到图时的实际前提，不可用真实类别数设置本项目先验。

## 代码和梯度
固定版本 main.py:get_negative_mask/train 16–59 行，两个增强各自排除自身与对应正，N=2B−2；直接计算 Ng、clamp 和 log-ratio，没有 detach。默认 B=256，t=.5，π=.1，500 epoch；STL10 train+unlabeled。每25轮测试 kNN、保存 checkpoint；不能认证严格测试隔离。linear.py 冻结 encoder 参数，但调用 net.train()，BN 运行缓冲可能变化；不等同项目要求的完全固定 H。训练读入标签、打印类别数，损失未使用 target；默认π与真实类数关系不能据此认证独立性。

独立分析（固定 logits，未触发 clamp）：dL/dl_j=exp(l_j)/[(1−π)(P+G)]，任意两负的梯度比例仍是 exp(l_j−l_k)。不是逐节点假负识别/相对权重修正；触发 clamp 时该项的直接负梯度全为零（不代表共享参数或其他比较零梯度）。M=1 未 clamp 的正 logit 梯度为 −S/[(1−π)(P+G)]。图相关性、每节点不同同类比例和代理正分布会影响估计；不能把统计去偏宣称为图上语义认证。

## 证据与联系
论文图像实验非节点分类证据。GCL 上的直接比较沿用 H1 的 PyGCL 基准、ProGCL、AdaS 作者表；原始方法不能替代这些证据。与 DGCL-PU（逐节点估计倾向并调整权重）、ProGCL（可靠性×困难度）、GRAPE-mask（选择特定节点退出）、PMGCL（疑似同类进入正关系）不同。DCL 对照应保持相同真实负池和冻结读出，核先验、clamp 频率及实际贡献，不默认引入重统计路线。未运行、未形成新候选。