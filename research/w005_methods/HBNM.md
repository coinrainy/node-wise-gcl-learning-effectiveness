# HBNM / HCL — Contrastive Learning with Hard Negative Samples

ICLR 2021, Robinson et al. [论文](https://arxiv.org/abs/2010.04592) · [v2 正文](https://arxiv.org/html/2010.04592v2) · [作者代码固定版本](https://github.com/joshr17/HCL/tree/7b4647fac271c78a2a9d619fe3f2929ecfaf33df)。B10-F2 核 §3.1、§5–6、附录B 及 image/main.py、graph/deepinfomax.py、graph/losses.py。跨领域基础；原论文图实验为图级 InfoGraph，不是无监督节点级分类。

## 完整机制
图像实现保留共享 ResNet 编码器、两增强、归一化投影、同实例正及其他真实实例负。困难分布 qβ∝exp(βl)p；对正分布也作相应倾斜，以重要性采样估计目标，再扣除潜在同类质量。β控制困难程度，β=0在匹配先验及实现下回到 DCL。image/main.py criterion 28–54 行：令 z_j=exp(l_j)，a_j=exp(βl_j)/Σexp(βl_k)，M=Σa_j z_j，H=N M（sum(imp*neg)/mean(imp)），G=max((H−NπP)/(1−π),N exp(−1/t))，L=log(P+G)−log P。无 detach；并非先选 top-k 难负或固定负权。代码 estimator=easy 为普通负和；可选向下 anneal。理论混合关系的先验与重要性权归一需区分，不能不经验证就移植到图相关候选。默认 τ+=.1、β=1、t=.5；训练读取真实标签只用于评价/类别数打印，不能据此认证先验完全独立于真实类别数。图像预训练每100轮报告测试 kNN、保存；严格选参隔离未核。

## 独立机制分析
固定独立负 logit，clamp 未激活：∂H/∂l_j=N a_j[(1+β)exp(l_j)−βM]。低分候选可能出现负的直接梯度，因归一化权本身参与反传，不可等同固定权重 InfoNCE 的全部正梯度。例如 β=1、z=(1,9)，M=8.2，低分项括号为 2−8.2<0。此为数学分析，不是实际 encoder 参数动态或实验增益证明；clamp 激活时负项直接梯度为零。与 AdaS 的非单调采样、极化与去偏以及 ProGCL 的可靠性×困难度权应分别理解，不能只比较某个权公式。

## 作者实验与图任务边界
图像 Fig4 比较困难学习/去偏/联合，体现联合学习的价值及超参数敏感性；TinyImageNet 表的 SimCLR 53.4、DCL 53.7、hard 57.0（%）非图上证据。图实验采用 InfoGraph/GIN，节点局部表示与同图摘要正、其他图摘要负，TUDataset、图级分类/SVM，作者报告部分图改善。graph/deepinfomax.py 与 graph/losses.py 实际使用 JSD_hard 及 local-global 目标，不是 image/main.py 的节点身份 InfoNCE。节点级迁移证据另见 H1 PyGCL、ProGCL、AdaS。原始图级指标不计入项目冻结节点分类成果。未运行、未形成候选。