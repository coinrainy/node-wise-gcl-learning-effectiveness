# MASS — Multi-Semantic Aware Self-Supervised Learning for Multi-Label Node Classification

## 身份与证据
Jiayu Zhang, Jitao Zhao, Dongxiao He, Cuiying Huo, Zhiyong Feng. IJCAI 2026, 3205–3213, [正式全文](https://ijcai.org/proceedings/2026/0356.pdf), DOI [10.24963/ijcai.2026/356](https://doi.org/10.24963/ijcai.2026/356)。[作者代码固定提交 d109bc8a](https://github.com/hedongxiao-tju/MASS/tree/d109bc8a90f14943f2b13b6639f60dd79a64a56f)。F-R11 新研究入口，核正式 PDF §4.1–4.3、Eq.1–13、Fig.2、Table 1 及 train.py/model.py/utils.py。多标签邻近研究，**不是合规无监督单标签冻结线性 GCL 基线**。

## 完整机制（原文与代码）
- GCN 从原属性和图得到 Zf；设置 C 个投影头，每节点有 C 个投影 r_i^c。每个语义头配 K 个可学习 codebook，注意力加权得到一个原型 p_c。节点与其相应原型的 dot score 经 sigmoid 得置信分数，用阈值区分高/低置信节点；高置信最小化 1-cos、低置信最小化 cos。不是用真实节点标签直接监督各投影，也不是传统实例对比。阈值来自模型自身，不能断言对应真实语义；头独立参数不等于学得独立语义。代码对所有头的高/低计数分别聚合后取均值（外加常数 1），与逐头等权汇总有区别。
- 学习一致性：原文用 sigmoid 分数构造平滑、锐化的语义分布，KL 约束。代码使用未经 sigmoid 的 diag dot logits，softmax 分别除 T 和 T*.5，锐化目标 detach；F.kl_div(pseudo_probs, sharpened_probs.detach(), reduction='batchmean') 的 input 是概率而非 log-probability。实际项不是标准 KL；固定 target 时等价于 target 与概率点积的负项加常数，不能直接把作者 KL 解释套到代码。
- 属性图表示另外有分离项（归一化表示方差的负项，代码 1-mean var）与图边两端平方差聚合项（代码逐维平均，非完整范数）。不把方差项称为真实节点负。
- 固定 DeepWalk 结构向量 U（代码 Word2Vec sg=1、negative=5、epochs=5，缺失时随机回退），可训练 MLP 得 Zs，再 projector 得 Hs。特征—结构任务 Eq.12：同一真实节点的 Zf/Hs 做 1-cos，所有其他真实节点做 ReLU(cos) 负向约束（分数 ≤0 停止惩罚，无 softmax）。代码把对角清零后按 N² 平均，而非 N(N−1)，差异为缩放。该任务存在真实异节点负，不能与语义原型任务混称。
- 所有学习任务联合 Adam 更新 GCN、语义投影、codebook、结构 MLP 及 projection 等参数，原图无增强是该路径特点。最终拼接 Zf 和 Zs（结构 projector 前），不是拼接 C 个语义头，也不是拼接原型。辅助多语义目标通过共享 GCN 改变最终一般表示。

## 任务边界与作者证据
train.py 明确令 n_classes=graph.ndata['label'].shape[1]，传给 MASSModel 控制语义头数与 codebook 第一维。因此预训练使用真实类别数；不能称满足本项目无类数约束。未发现真实类别成员关系直接进入该预训练损失，不应误称有监督分类预训练。划分通过标签覆盖检查多次随机采样（下游 split，不等同直接训练监督）。encoder 冻结，但 utils.py 下游 classifier 为两层 MLP + ReLU/dropout，不是线性探针。Blogcatalog 使用随机属性。正式主表的 multi-label 指标不可与同配单标签准确率混比。

作者 Table 1 的 micro-AUC (%):
| 数据 | GRACE | MASS |
|---|---:|---:|
| Humloc |81.39|85.67|
| PCG |69.12|71.63|
| Blogcatalog |73.63|77.72|
| PPI |75.54|78.06|

表注为三次运行、文字另有 20 次描述，代码默认 runs=3；准确协议存在不一致，未运行。上述不是项目效果证据。

## 关联认识
与 CaliGCL 的学习职责、gCooL 的原型任务、CoMM/Sp2GCL 的多来源和互补表示、SGCL 类有限负向要求相关。它展示多个潜在语义空间作为训练辅助而最终读出共享表示的完整组织，不等同简单拼接或多个同构 loss。真实类数与非线性下游边界不可忽略；代码 KL 需要核实作者真实实验版本。暂作邻近方法资产，不设计无类数替代、不启动实验。