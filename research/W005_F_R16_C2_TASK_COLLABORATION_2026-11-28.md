# W005-F R16 — C2专项补强：图自监督任务组合与协作机制

2026-11-28。按R15 STATE继续C2第二组，不开展总体综合、候选构思、选题或实验。恢复main共同指导/RESEARCH_TOPIC/SHARED_METHOD_DEVELOPMENT、W005路线/资产规范、F专项审查及B/E/F最新目录。以GraphTCM作者实验列出的AutoSSL、PARETOGNN为起点，核原文和固定作者代码，并回到F/E现有直接GCL多任务资产，避免把一般图SSL邻近方法误判为项目直接先例。

## 1. 新增两份完整关联方法资产
| 方法 | 论文/作者代码证据 | C2增量与边界 |
|---|---|---|
| [AutoSSL](w005_methods/AutoSSL.md) | Wei Jin et al., ICLR2022，[正式PDF](https://openreview.net/pdf?id=rFbR4Fv-D6-)；[固定代码a136cfdd](https://github.com/ChandlerBang/AutoSSL/tree/a136cfdd97606dab4cf974188b85efd812c17c0c)，核meta/ES搜索和五个任务 | 五任务共享一层GCN，任务权重按伪同配性代理搜索；ES为CMA-ES，DS为单步元梯度。仅DGI是互信息对比且负例为腐化特征，其他四项为预测/节点对关系任务；不具传统节点身份负InfoNCE。 |
| [PARETOGNN](w005_methods/PARETOGNN.md) | Ju et al., ICLR2023，[正式PDF](https://openreview.net/pdf?id=1tHAZRqftM)；[固定代码e6092b0a](https://github.com/jumxglhf/ParetoGNN/tree/e6092b0a3db0b93342482cfcc295162ae284d0c3)，核MGDA、模型五任务及数据/评价代码 | 五任务共享GNN、各自head和增强；每步只按共享encoder梯度求MGDA最小范数组合。MI-NSG保留同ID正和真实异节点负；另四项包括feature reconstruction、edge prediction、DGI腐化负、去相关，不是纯GCL。 |

固定主文档：[AutoSSL@2a9314be](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/2a9314be7de3e6e68e4117bdc7bbe6f3e7146e19/research/w005_methods/AutoSSL.md)、[PARETOGNN@5ea1aa45](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/5ea1aa45dfba809f797fe17109f7594597c972fe/research/w005_methods/PARETOGNN.md)。均为历史C1/GraphTCM线索补深，不计全新发现或直接合规基线。未运行复现。

## 2. AutoSSL：全局任务权重搜索
五项任务：DGI（节点-图互信息、shuffle corruption负）、CLU（Metis伪划分）、PAR（属性K-means伪类）、PAIRSIM（属性KNN正节点对及采样负节点对）、PAIRDIS（1/2/3跳距离伪类及采样远距负对）。共享encoder，任务专用head，按权重和共同训练。没有标准同ID正/异ID负InfoNCE；PAIRSIM/PAIRDIS虽涉及真实节点对负例，但其任务是预测关系伪标签。
- ES以CMA-ES搜索全局λ，每轮8候选，约束各λ∈[0,1]，非simplex固定总和。
- DS对加权loss做内层encoder更新，利用伪同配性外层目标的元梯度在线调λ。固定代码用单步近似、Adam可微更新，任务head单独优化；不是逐节点分配或任务时间调度。
- 伪同配性：当前表示K-means伪标签的边同类率；DS使用聚类中心soft assignment并最小化边两端概率差。作者代码K=5或10，按数据集设定；非真实类别数/标签。原文定理为二元且类平衡条件，实际多类聚类实现不能直接套用保证；作者也说明上界优化不保证MI最优。它优化的是结构平滑代理而非真实冻结分类。
- Table1 ACC（5 seeds）：Citeseer DGI71.64→AutoSSL-ES72.14/DS72.00；Computers最佳单任务PAR87.26→87.26/88.18；CoraFull DGI60.42→61.01/61.10；Photo DGI92.08→92.04/92.71；CS PAR92.75→93.26/93.35；Physics PAR95.07→95.57/95.13；ogbn-arxiv DGI67.95→68.31/69.13。多数改善但不是所有数据/搜索方式都优于最佳单任务。论文称搜索不用真实标签；标签用于下游线性分类/NMI评估。
- C2判断：任务价值具有数据依赖性，全局结构代理可以作为一种任务选择信号，但不能把伪同配性等同分类效果。对目标同配属性图，该先验并非天然无效；其局限在于只用一种代理、预设伪聚类数和预测任务池，无法证明所有有益任务都被保留。

## 3. PARETOGNN：共享编码器梯度的多目标协调
五项任务来自三类哲学：FeatRec遮蔽特征重建；TopoRec正边/负边预测；RepDecor同节点跨视图一致+维度去相关；MI-NG节点-图summary与corrupted nodes；MI-NSG同节点跨视图正、其他真实节点负的节点-子图InfoNCE。官方homophilic脚本启用全部五项，故虽然MI-NSG保留传统节点负，但完整任务池仍以重建/预测为主要组成之一。
- 作者先指出固定加权和可提升多任务泛化，却可能在某些下游任务落后于单任务专家，推测任务梯度冲突/尺度差异。MGDA在共享encoder参数θg上求非负、和为1的任务梯度凸组合，使其范数最小；每个训练step重新求权重，非全局静态超参、非任务block时间调度。
- 论文两任务例子允许解为某一任务权重0；故MGDA不保证每项任务每一步都实际获得正权重。代码逐任务反传只收集big_model共享encoder梯度，归一化并用Frank-Wolfe求权重，再重算加权loss更新encoder与任务头。task-specific heads并未独立执行MGDA。
- Table1四下游任务平均rank：PARETOGNN的节点分类1.9，w/o Pareto加权和2.1；节点聚类2.1 vs3.3、link prediction1.1 vs3.4、partition prediction1.3 vs2.4。节点分类具体图上存在反例：WikiCS PARETO82.87<w/o Pareto83.09，Computers90.75<90.81。作者结果支持多任务/梯度协调有助于广义任务，但不能夸大成普遍改善同配节点冻结分类。作者8同配+3异配图、4下游任务、冻结线性LR（聚类KMeans）、10 seeds；代码小图评估helper为20/80 train/test加5折C选择，和论文文字10/10/80不一致，未证明发表表格来自该固定helper。
- C2判断：PARETOGNN提供“固定联合任务→任务冲突→共享encoder梯度协调”的完整发展逻辑。MGDA协调的是预训练任务在共享参数上的局部更新，不等于直接优化下游分类；多目标Pareto最优也不自动意味着项目目标更优。

## 4. 回到直接节点级GCL：任务协作机制不能混成一个“多loss”类别
本轮复用F/E已有单篇资产和历史报告，不重建重复文档：
| 协作方式 | 现有代表资产 | 实际区分 |
|---|---|---|
| 同一框架内固定联合多个比较/辅助任务 | MERIT、Contrast-Reg、POT、Str-GCL、FB-GCL、HAGCL、DNGCL、COIN、GCL-LRR；E的ASP2023/ASP-adaptive、AMPGCL | 需要分清是多个真正不同目标、同一对比任务的不同分支/尺度，还是主对比加正则；损失系数、共享encoder及head梯度、最终读出各异。不能把每项辅助loss都计作一个独立任务。 |
| 节点级任务切换/课程 | F已有CurGL | 节点按状态/置信度由判别任务转向聚类任务；其任务定义、聚类数与负样本池变化和AutoSSL全局任务权重不同。CurGL文档已有，复用不重复精读。 |
| 任务关系测量及独立训练后组合 | GraphTCM | 交叉线性探头衡量单任务表示的迁移性，再预测相关矩阵、融合固定表示；不是联合训练或梯度兼容度。 |
| 全局任务权重代理搜索 | AutoSSL | 以伪同配性作为单一外层目标；不按真实标签/类数，但有结构平滑先验。 |
| 共享encoder梯度协调 | PARETOGNN | 每step MGDA；任务集包含一个真实节点InfoNCE和四个其他自监督目标。 |
| 任务执行时间分配 | ControlG | 每个block选择一个任务，和任务权重/梯度组合/逐节点切换不同；原任务池非传统节点身份负GCL。 |
| 直接多层级GCL | E待核EA-MGCL；F-R10的C-AFGCL入口 | EA-MGCL摘要为node/node-community/community多任务，E既有审查指出正式代码zip及任务负池/类数等证据缺口；C-AFGCL为local/global对比及self-information reconstruction，全文/代码未得。均应复用/补证，不因摘要宣告覆盖。 |

**任务协作至少包含两个不同问题：**（a）有哪些不同学习任务，是否学到可迁移/互补信息；（b）当任务共享参数时，如何协调它们的梯度、权重、节点参与或训练时间。GraphTCM测跨任务表示可迁移性，AutoSSL用结构代理选权，PARETOGNN协调梯度，三者不能互相替代，也不能单独证明真实下游互补性。当前直接GCL已有多个固定联合、主辅任务和节点课程先例，但缺少统一匹配预算、保留真实节点负并用冻结线性分类检验的系统比较。

## 5. 其他近邻与证据状态
- [Same Graph Cross-Task Transfer (ICML2026)](https://arxiv.org/abs/2607.28525)：node classification/link prediction跨任务监督迁移及方向性比较，代码可见；它不是无监督预训练，暂作邻近任务关系参考，不纳入直接GCL覆盖。
- EA-MGCL、C-AFGCL是直接GCL多任务的高价值未完结入口，具体目标/负池/类数/读出证据仍须补核。CurGL已有完整主文档但任务/评价适配边界保留。
- 本轮未全面重读所有F/E方法，未改写其他分支；所有旧资产作为证据复用。没有新实验或方法候选。

## 6. C2覆盖判断与下一项
C2由R15的GraphTCM任务迁移性，扩展到AutoSSL全局代理权重和PARETOGNN逐步共享梯度协调，任务协作的机制谱系更清晰；**不能据此判定C2充分**。尤其直接节点级GCL的多任务协作，在保留传统节点身份负、排除重建/节点预测核心、冻结线性分类及严格测试隔离条件下，仍缺完整、可比的成熟方法实证。一般图SSL邻近方法只提供任务组合机制，不代替直接证据。
下一轮继续C2第三组：围绕直接GCL任务协作补证，优先复用并核查EA-MGCL（E现有审查）、C-AFGCL（F-R10入口）、CurGL（F已有完整文档）及其他真实节点级多任务GCL论文；追踪其引用/后续发展和作者匹配消融，区分多层级任务、同一对比目标的多分支、辅助正则、节点级任务切换及负样本池变化。若全文/代码无法获得，明确证据等级，不以摘要代替。C1未核入口及C3–C6继续保留，顺序可调整。仍不进行整体综合、候选构思、选题或训练。仅更新F分支。
