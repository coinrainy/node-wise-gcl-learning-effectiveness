# 第三阶段 B 路线第三轮：HGMS 完整机制与官方源码核查（2026-11-26）

## 0. 证据、范围

恢复 phase2/integrated-review 的 AGENTS、RESEARCH_TOPIC、STATE、DropMix、AdNGCL v2、A/B 整合、B 扩展及 GRAPE/FD4GCL 记录。本轮研究 B 第一批第三篇，不设计新方法、不进行 A/B 交叉。

正式题录：Haosen Wang, Chenglong Shi, Can Xu, Surong Yan, Rong Xie, Pan Tang. Enhancing Homophily in Heterogeneous Graph Contrastive Learning via Connection Strength and Multi-view Self-Expression. SIGIR 2025, 709–718. [DOI](https://doi.org/10.1145/3726302.3729968)，[SIGIR 官方摘要](https://sigir2025.dei.unipd.it/detailed-program/paper?paper=792c7b5aae4a79e78aaeda80516ae2ac)。

全文依据为同一工作 [Homophily-aware Heterogeneous Graph Contrastive Learning, arXiv:2501.08538v1](https://arxiv.org/html/2501.08538v1)，2025-01-15，五名作者，正式题录增加 Rong Xie。完整 HTML 方法、理论与实验表格可读。ACM 正式全文403，OpenReview验证/API不可访问，arXiv PDF 大小超限，slides下载类型不支持。以下公式和实验均指预印本，不宣称最终版已逐式核查。

[官方实现](https://github.com/senllh/HGMS) main，检查时 head db1fd4831209e2f17fde47fbaa590d1f3480f7a7（2025-04-08）；追踪 main.py、modules/model.py、modules/mp_encoder.py、modules/contrast.py、utils/load_data_DGL.py、utils/params.py、utils/evaluate.py、utils/logreg.py，补查 [HeCo 数据正样本脚本](https://github.com/liun-online/HeCo/blob/main/data/pos.py)。code_checked 仅表示预印本+官方源码静态审计，正式会议全文仍待取得；未运行、未复现、未加载 pickle 或验证外部数据文件字节。

## 1. 核心结论与完整 GCL 框架

HGMS 采用 HeCo 类元路径异构图编码与节点级跨视图对比，而不是直接以 GRACE 为基础。目标节点属性经过 MLP，每个元路径有独立的一层 GCN，全图共享的语义注意力 beta_m 加权融合；两个增强视图共享编码器，Contrast 内共享两层投影头。先删除原始异构边，再构造元路径子图；同时从原图各元路径表示估计自表达关系 S，用来构造第三训练视图，以及论文预期的假负样本抑制。下游冻结原图融合表示，不拼接第三视图。

**核心发现：官方 Contrast.forward 的实际负项为 A*(1-pos*S)，对真正处于负样本集合的节点（pos=0）权重恒为1；默认 ACM/IMDB pos=I 且 S 对角强制为1，直接退化成标准跨视图单正样本 InfoNCE。** 自表达矩阵仍通过第三视图实际改变学习，不能把间接表示作用称作已实现的假负样本降权。

## 2. 连接强度与增强（预印本 §3–5.1；model.py 24–34、181–350）

MCS 指指定元路径连接两个目标节点的路径数，例如共享作者 n 人的 PAP 有 n 条两跳路径。作者观察到较高 MHR 的元路径通常对应较好下游结果，但低同配视图也可能提供互补价值；三数据集五种元路径上 MCS 较大通常同配率较高。标签用于诊断，不是训练信号。

代码对原始异构边 Bernoulli 随机删除，再通过关系矩阵乘积重建元路径，非直接按 MCS 给每条元路径边分配采样权重。长度2的 n 条边独立路径，保留至少一条的概率为 1-(2p-p²)^n；一般长度 l 公式 1-[1-(1-p)^l]^n 仍要求边独立，长路径共享边时不成立。结构强度不是语义同类保证。

源码保留路径乘积计数，默认 ACM use_normalize=False，增强图不做归一化、不显式补自环（乘积自带对角可能存在），原始 mps 则已归一化，不完全等同论文 Eq.2。活跃 forward 使用 drop_feature（列级遮蔽），非文字所称 node dropping；mp_random_aug/mp_pathsim_aug 仅定义、主路径注释。DBLP/Academic 有特殊乘积处理。增强不作为当前新研究主线。

## 3. 自表达关系如何学习（§5.2–5.3，Eq.2–12）

每个元路径表示 H_m 通过其他节点线性组合重构，H_m ≈ S_m H_m；beta_m 融合 S=Σ beta_m S_m。Eq.7 对各视图重构/正则加权，并以属性 kNN 图 K 与强结构关系图 P 为先验约束融合 S。自表达系数是联合重构关系，不是已知同类概率。P 的预印本文字 if/otherwise 都为1，是定义疑点，不能假定最终版已修复。

实际先验：main.py 105–116、load_data_DGL.py 1048–1082 中 K 由原始属性余弦全矩阵、排除自身 topk、邻接加转置并加I得到，互选边可取2；并非严格二值。P 使用加载的 pos，而非另求统一 delta 的 MCS 矩阵；use_pos=False 只影响其后对比正掩码，并不阻止 pos 作为自表达先验。ACM/DBLP/AMiner/Freebase 加载外部 pos.npz；上游 HeCo data/pos.py 由行归一化的元路径矩阵相加后选 top 结构邻居，不使用标签，但没有核实实际二进制文件来源。IMDB 由归一化元路径计数和取 top50 后加I；Academic 由各路径计数之和>50 后加I（load_data_DGL.py 675–694、874–876），对角可能已有1而加为2。默认 ACM/IMDB 对比仅同节点正对，其他部分配置用 pos。

### N版：自表达网络

model.py 479–493、587–667。每轮原图 encoder 的各元路径表示 zs 和注意力 beta 在 no_grad 中计算（训练态 dropout 仍可能存在）。各元路径独立 Expressive_MLP，tanh 输出，内积经可学习共享软阈值 sign(t)ReLU(|t|-bias) 再乘1/d，清除对角，得 C_m；beta 融合。重构项和 Elastic Net 直接跨 m 求和、不是论文逐视图 beta 加权，beta 用在融合。S-K、S-P 平方差加入 self_loss，除以N。代码 c=C[i].detach() 后才计算 Elastic Net，所以其数值进入总 loss/early stopping，但无直接系数正则梯度。

raw S 行 minmax、取绝对值并对称。S_=normalized S.clone().detach() 用于 Contrast；随机最多2000行×2000列子矩阵估 quantile1，保留高值、强制对角1，再 z_S=S.detach()@h，其中 h 为第一增强视图 MLP 输出。S_ 未做第三视图稀疏化，两个 quantile 各有用途。未行和归一化，是加权和非凸组合；minmax 无 epsilon，常值行数值风险待实测。模型参数与 N 无关但显式 M×N×N 的 C 仍二次内存/计算。

### C版：闭式解

model.py 429–445、494–506。加权拼接 Hcat=[sqrt(beta_m)H_m]，G=Hcat Hcat^T，c=alpha+lambda1+lambda2，R=lambda1 P+lambda2 K。对共享 S 的行向重构目标 ||Hcat-SHcat||_F²+c||S||_F²-2<S,R>，正规方程 S(G+cI)=G+R，解 (G+R)(G+cI)^(-1)。预印本 Eq.9/11 把逆放在左，通常与代码右乘不等价；代码符合共享 S 的目标。Eq.7 的独立 S_m 与 C 版共同 S 不是完全相同的自由优化问题。Eq.12/23 Woodbury 展开少内侧 c^(-1)，源码实现 c^(-1)I-c^(-2)Hcat(I+c^(-1)Hcat^THcat)^(-1)Hcat^T 符合恒等式。此为独立代数核查，只针对预印本。代码 alpha1 对 K、alpha2 对 P，与论文 lambda2/lambda1 命名交换。

C版估 quantile1 和 outlier，剔除极端高值、保留其余高分位值，z_S=截断 raw S@h；未先 minmax 或强制自环。供 Contrast 的 S_ 才做 minmax/对称化，因此 z_S 与 S_ 不是同一归一化矩阵。默认 ACM-C alpha1=alpha2=0，不实际使用两个先验。C版 self_loss=0；原图输入 no_grad，闭式求解不回传 encoder。预印本 Eq.19 文字说去除低值、分段公式却写 >=threshold 置0；源码保留高值（C额外去极端值）。

## 4. S 的两种用途与实际损失（§5.4–5.5，contrast.py 31–88，model.py 465–541）

论文：学习关系图 S 稀疏化后 H^S=Ŝ X̂；L_pre=L_s(H',H'')+L_s(H',H^S)，N版加 mu L_SE。作者沿用 HeCo 的强元路径正关系，试图以 S 降低疑似假负样本作用。

预印本 Eq.16 实际把 (1-Scheck) 放在 exp 内、乘 cosine logit：Scheck=1 时 exp(0)=1，不是删除负样本；cos<0 时缩小负 logit 绝对值反而增大负项。Eq.27 逐项不等式不适用于负 cosine；Eq.32 分子/分母不等式方向也有疑点。因此不接受“严格更紧 MI 下界/保证分类提升”的论证；不能自动外推到未取得的正式版。

源码实际公式：令 A 为 exp(cos/tau)，M 为正掩码，S* 为阈值化且对角=1的关系矩阵。
$$p_i=\sum_j A_{ij}M_{ij},\quad n_i=\sum_j A_{ij}(1-M_{ij}S^*_{ij}),\quad \ell_i=-\log\frac{p_i}{p_i+n_i}.$$
- M=0 的实际负对系数恒1，不受 S 影响。M=1 的原有正对可能再次进入分母；S 只改变这些正对的额外分母贡献。在非二值 pos 情况甚至可能出现负系数，不认定所有数据集都发生。
- 默认 ACM/IMDB use_pos=False 将 M=I，而 S* 对角为1，M⊙S*=I，严格退化为标准跨视图单正样本 InfoNCE（忽略数值边界）。quantile2 和 S 不直接调节任何负样本。S 仍通过 z_S 间接影响对比对象。
- Contrast 共享 projection MLP，矩阵 A21=A12.T；两方向使用同一 pos/S，不转置潜在非对称 pos。无 same-view 负样本。
- 总损失 L(z1,z2)+gamma L(z1,z_S)+sigma self_loss，gamma 固定或线性增加至上限；默认 ACM gamma=.2、sigma=.5，与 Eq.20 两项等权不一致。Academic batch128 内对比，额外一项不传 S 的 L(z1,z2)，仍计算全图 S。
- 梯度：原图关系输入 no_grad；N版对比所用 S_ 及 z_S 中 S 停止梯度；z_S 仍对 h 的 MLP 反传，普通增强视图对元路径 GCN、注意力及 MLP 回传，projector 共享。关系网络从重构和先验约束得到梯度（正则项已 detach），不从 GCL loss 直接优化。关系随下次 encoder 更新而变化；同一 optimizer step，并非严格交替优化算法。Contrast.py 另有 GRAPE/HomoGCL/Proto_Contrast 类但没有被 HGMS 活跃调用。

## 5. 任务适配与评价

main.py 72–148：label/nb_classes 早期加载但未进入模型构造、forward 或预训练 loss。filter_noise 有定义未调用；IMDB cal_homophily(mam,label) 只作诊断，返回未反馈。Academic 读取标签长度用于节点数信息。外部 pos 的实际数据文件未单独核验，不把无标签审计说成全数据链路绝对保证。预训练保留传统其他真实目标节点跨视图负样本，Academic 为 batch 内；不要求全图所有节点始终为负。HGMS 面向异构图，邻近参考而非一般同配属性图直接证据。

训练 Adam，按训练总 loss 记录 best_model，patience 达到才保存；若跑满 epoch 无 early-stop，循环后无另存，可能加载旧 pkl 或文件缺失。仓库含 strategy3_acm.pkl 未核来源；best_S 存盘但下游未加载。get_embeds 用原属性/原始 mps 返回 detach 的融合 embedding，不拼 S 视图或 projector。

evaluate.py 19–115、logreg.py：每 split 五次线性层训练，CE、250次迭代；每轮记录 val/test 指标，分别用验证 Acc/Macro/Micro 最优迭代选相应测试指标，AUC 来自验证 Micro 最优迭代。未见以最高 test F1 选择，但每轮测 test，非严格仅最终一次测试协议；指标可能来自不同 checkpoint。超参数选择未见完整验证搜索脚本；作者报告十次实验不等于单次脚本的五个 probe。下游 KMeans 使用类别数，不反馈预训练。

params.py 5–6、828–848：全局 dataset/self_express 默认 ACM/network 决定参数函数，仅 CLI --dataset 不必然切换模板；IMDB closed 函数默认 network、sigma=0，需正确额外配置，不能据当前脚本直接复现 C 版结果。CUDA相关调用多，未运行。

## 6. 作者实验与证据边界（均 arXiv v1）

六数据集 ACM、DBLP、AMiner、Freebase、IMDB、Academic；十次实验、A100 80GB；每类20/40/60标注训练，val/test 各1000；Macro/Micro-F1、AUC。Table2 ACM 20 labels/class，GTC Ma-F1/Mi-F1 90.20/90.64，N版93.11/92.74，C版93.07/92.77；表列名CTC与正文GTC不一致。DBLP 20 Ma-F1 C版93.88、N版93.21、基线93.12。

Table4 Macro-F1，20 labels/class：
| 数据/版本 | w/o HGA | w/o SEV | w/o FNF | w/o SEV&FNF | Complete |
|---|---:|---:|---:|---:|---:|
| ACM N |91.71|92.43|92.85|92.18|93.11|
| ACM C |91.59|92.84|92.82|92.34|93.07|
| AMiner N |73.37|74.26|74.52|73.82|75.16|
| AMiner C |73.94|73.07|73.91|72.62|74.88|
| IMDB N |47.40|48.35|49.16|48.39|52.21|
| IMDB C |47.64|49.03|50.52|49.61|51.86|

总体支持多个机制在作者实验中的价值，但 IMDB C 去掉 FNF 的 Mi-F1 53.77 > 完整51.40；Table5 IMDB MP-PathSim Ma-F1 52.41 > HGMS-N 52.21，不能称全部消融下降/增强策略始终最好。Table4 正文称联合去除SEV&HGA、表头SEV&FNF，使用表头并记录冲突。当前默认 ACM 的 FNF 路径数学上失效，不能将表格收益归因为已验证的直接负样本降权，未知实际生成结果的版本。

Fig.5 作者按真实标签排列每类500节点的 S 热图，报告同类块结构（本轮仅读正文/图注，不宣称独立核实图像或量化精度）。K/P 先验本身也可能带来块结构；需和先验单独对照才可判断自表达增量。Fig.2 同配诊断、Fig.6 拓扑攻击鲁棒性、Fig.7 参数敏感性，均作者报告，不直接验证当前代码错误分支或一般属性图适用性。N版 M×N×N 内存，C版 Woodbury 降求逆维度仍构造 N² 矩阵，不是整体线性复杂度。

## 7. 相关工作与研究价值

- GRAPE（C1-014）：当前 GNN 表示、K-hop 候选、残差驱动支持集、Elastic Net 自表达，positive strategy 扩展正关系，mask strategy 屏蔽负关系，已全文+代码核查。HGMS 的论文推进是多元路径关系估计、属性/结构先验与同一 S 双用途，不是首次自表达识别假负。源码不具有 GRAPE 已审计的负掩码功能，仍保留关系聚合表示的研究价值。
- FD4GCL：属性余弦+PPR 双条件，疑似假负转正，其余节点保留为负；阈值公式方向与文字冲突，无代码核查。与 HGMS 的联合多视图表示求解及额外聚合视图不同。
- HGMS 作者将 HERO 视为最近异构图先例，声称其仅从属性侧自表达；本轮未复核 HERO，不将作者叙述升级为独立事实。HEATS 也是全局自表达关系先例，已有记录表明块数搜索依赖真实类别数，不重复研究。
- DropMix 改变负样本表示，AdNGCL 改变参与量与身份，HGMS 将关系估计用于训练表示与预期对比关系。三者不同，不是要组合三个方法。异构图特有元路径/MCS 不直接适配普通属性图；一般性学习思想是多种表示的关系估计与训练之间的相互作用。

## 8. B第一批阶段判断

DropMix（论文+代码、实际节点—图BCE）、AdNGCL v2（正文、无代码/S1、全图共享难度调度）、HGMS（预印本+代码、S视图存在、FNF实现差异、正式版待核）均完成当前证据可及程度。结合 Node Similarity、GPS、FD4GCL、GRAPE、CGDS、GraphTP、LocWGCL、PMGCL、NegAmplify、HomoGCL 等，已足以进入 **B路线内部综合研究**，不是全部研究问题已解决。

下一轮比较重要问题的发展脉络：结构/属性/表示如何形成关系证据，正负/软/不确定关系怎样确定并进入训练，多正样本、屏蔽/降权、负样本生成/动态参与的实际影响、实验和适用条件。前三篇偏负样本，应充分恢复已有正样本与软关系积累，而非继续机械选新论文。仅针对影响判断的证据缺口补少量工作（AD-RGCL、C-AFGCL、IGCLAPS 等候选，非固定必读）。不做 A/B 交叉、不设计新方法、不判断方向饱和；待内部复盘后再决定后续。

## 9. 仓库记录

本轮报告与状态、日志、A/B整合、B-NEW-04、机制索引及正式论文索引更新。正式编号以最新分支实际索引分配，避免与同期 A 路线冲突。仅更新 phase2/integrated-review，保留 A 路线同期 H²CL 成果及其他分支，不修改 main。
