# ASPECT v2 — Node-Level Adaptive Spectral Fusion for Graph Contrastive Learning

> **版本说明（2026-12-01）：** 本文档只记录arXiv:2604.01878v2。该arXiv编号已于2026-11-26更新为v3，题名改为 *Why Node-wise Gates Fail Without Labels: A Bias–Variance Analysis of Spectral Graph Contrastive Learning*，方法改为AlignGate。v3已单独建立[AlignGate_v3.md](AlignGate_v3.md)。不得混用v2的ASPECT/ASPECT-S目标与v3的AlignGate目标和实验。
Li, Yang, Chen, arXiv:2604.01878v2（2026，预印本，未确认正式发表）。[修订稿v2 HTML](https://arxiv.org/html/2604.01878v2)，[初稿v1](https://arxiv.org/html/2604.01878v1)。**完整原文核心机制已核（v2 §3–4、Eq8–20、Table1/3、附录E.5–6）；官方源码未取得**。正文HTML可读，指定PDF访问失败，未获得PDF截图；不将附录伪代码称为运行过的实现。v1将鲁棒minimax作为核心，v2将ASPECT干净学习与可选ASPECT-S分开；以下结果和目标均来自v2，不混用v1。

## 完整学习组织
作者从PolyGCL可学习频率滤波出发，不假设同一图上各节点适合相同低/高频比例。原图和随机删边/特征mask增强图分别经两个滤波通道，使用共享投影网络f_theta。Eq8：Z_c=f_theta(sum_{k=0}^K w_k^c T_k(Ltilde) X)，低/高频采用各自滤波参数，非两个完全独立编码器。门控MLP从同一节点两路表示拼接计算m=sigmoid(g([z_L||z_H]))，融合z=m z_L+(1-m) z_H；原图和增强图同样处理。Eq11标准节点InfoNCE以同节点原/增强融合表示为正、其他真实节点为负；论文附录描述候选含正负key，§3.3大图采样评分，不能声称所有数据都用全图分母或确定双向、同侧负的实现细节。最终冻结原图融合表示，线性分类。
核心变化不是对每路分别加一个NCE并共同优化，而是Eq12每节点每通道的NCE作为效用证据；在两路联合范围归一得b_L,b_H，softmax(-b_c/tau_g)得到目标低频比例m_tilde。Eq16 BCE(m,m_tilde)，Eq17 L=L_std+lambda_pol L_pol。作者附录明确目标构造no_grad：不会直接经通道损失、成本或软目标更新模型；融合标准NCE更新滤波/共享投影/门控。门控预测的输入表示是否在真实代码中detach无法确认；不能仅凭目标detach声称整个policy loss只对门控参数有梯度。若输入未detach，BCE仍能经门控输入回传至两路编码。不依赖训练过程中按epoch更新的反馈，也没有显式通道互补性正则。
例：A的归一低频成本0.2、高频0.7，目标倾向低频；B相反。即使均在同配图，两个节点可以采用不同组合。此为机制示例非实际数据。损失低是当前身份比较相对容易，非语义可靠度/类相关特征量的证明；可能选择捷径，或压低本可提供互补信息的较难通道。
可选ASPECT-S：内循环固定encoder和干净门控，最大化按门控加权的扰动通道—原图融合NCE加Rayleigh频率偏置，产生结构/属性扰动；外循环最小化干净NCE、稳定性NCE和policy loss，软目标成本另含归一扰动前后通道距离。预热及间隔生成扰动，非每轮皆执行。与v1不同，普通ASPECT无需对抗分支。ASPECT-S是可选鲁棒扩展，普通ASPECT是基础方法；两者的训练目标和结果应分开描述。

## 作者证据与边界
v2 Table1 ASPECT clean ACC%：Cora88.94±1.10、CiteSeer81.82±.90、PubMed87.75±1.03；Table3 ASPECT/global fusion/w-o policy regularizer Cora88.94/87.49/87.15、PubMed87.75/86.93/85.40、Actor42.64/41.61/41.76、Squirrel59.39/57.05/57.92。支持作者配方内节点门控与通道证据的实际价值；Actor扰动下global37.07高于ASPECT36.14，不泛化全部条件。ASPECT-S clean Cora88.69/PubMed86.92低于普通ASPECT，扰动Cora85.30高于84.08。作者10个60:20:20随机划分、干净验证选Optuna超参；HLCL结果来自PolyGCL而非重跑；不视为独立encoder十种子已证。表7的不同参数组、训练轮数和早停有图差异，不与本项目118/其他论文直接排名。作者扰动评估Metattack使用训练标签，是外部鲁棒评价，不能输入本项目无标签预训练。普通ASPECT原文目标无真实类数/标签、传统真实负与冻结线性符合任务层面；源码未找到，实际归一、候选库、参数组/选择协议待核。未复现作者实验；目前没有可确认的Suitable独立ASPECT实验结果。
研究者分析：把通道任务作为学习证据而非独立优化目标，有别于FB-GCL的融合表示直接优化、FOSSIL的独立门控训练以及WCL的双模型相对距离。该方法可用于理解通道学习结果如何影响最终表示，但节点门控不同本身不能证明通道具有互补判别能力。评价此类设计时，应与固定比例融合、无辅助目标的可学习门控及相同最终读出进行比较；不能把门控或代理指标改善直接视为分类收益。
