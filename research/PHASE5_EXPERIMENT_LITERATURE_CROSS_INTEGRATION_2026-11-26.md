# 第五阶段：实验成果与已有 GCL 研究的深化交叉整合

日期：2026-11-26  
研究分支：phase2/integrated-review；起始 HEAD：474ce30d9d5b0f6cfc700780826c7b9ba65364ad  
实验分支：coinrainy/Suitable，codex/cora-relations-training；证据快照：2241a0276ee83248dc4fa20096b6a0552b8e34fe（2026-11-26 17:35:42 UTC+8）  
性质：研究知识综合与后续方法研究判断；非正式选题、方法方案或新实验。

## 0. 结论与本轮范围

第四阶段已有[实验—文献交叉整合](PHASE4_EXPERIMENT_LITERATURE_CROSS_INTEGRATION_2026-11-26.md)，其 Suitable 快照是 f2619e349ed1d00b4f915194392b3f4c884a7914。本轮不重复此前全部文献核查或实验总结。GitHub compare 表明，至本轮快照实验分支新增 28 次提交，涉及负样本库诊断与训练、条件矩读出、表示提供者加权、排除公共节点的邻域 transport、PCGrad、共识群体与森林算子。以既有原文/代码研究记录和新增实验源码、配置、汇总及配对记录相互验证。历史实验仅恢复关键对照，未重新逐项审计全部 runs，未访问远程二进制、运行训练或复现作者结果。

**最重要的认识：关系依据的质量、学习目标的质量和最终表示的分类价值不是一回事；关键是关系在完整 GCL 学习中承担的职责。** 新增实验分别改善过分组同类比例、局部估计误差、负向力近似误差，或改变梯度，但没有显示一致的冻结分类增量。这些结果不是所有关系方法失效的证据，而是帮助我们识别当前研究容易把关系估计和数学操作本身当作方法贡献的局限。

此前第五阶段的节点—属性组合对比、邻域集合对比仍是历史候选，未由用户选定。以下分析重新评估其研究基础，不为保留候选而安排变体。本轮也不另立一个必须解决的节点差异代理问题。

## 1. 从实际框架理解实验间的联系

### 1.1 多数近期实验共享 H/Z 学习框架，而非彼此独立的全新 GCL 方法

依据 [scripts/predictive_gcl.py](https://github.com/coinrainy/Suitable/blob/2241a0276ee83248dc4fa20096b6a0552b8e34fe/scripts/predictive_gcl.py)、[scripts/cora_relations.py](https://github.com/coinrainy/Suitable/blob/2241a0276ee83248dc4fa20096b6a0552b8e34fe/scripts/cora_relations.py)、[configs/predictive_gcl/cora.json](https://github.com/coinrainy/Suitable/blob/2241a0276ee83248dc4fa20096b6a0552b8e34fe/configs/predictive_gcl/cora.json)、[configs/predictive_gcl/citeseer.json](https://github.com/coinrainy/Suitable/blob/2241a0276ee83248dc4fa20096b6a0552b8e34fe/configs/predictive_gcl/citeseer.json)：

- 输入原始属性 X、边 A，构造两组边/特征 dropout 视图，共享 GCN 产生 H；投影头产生 Z。
- Z 目标为原 GRACE 形式的双向对比（CiteSeer 还使用固定的负关系 logit prior）；同节点跨视图正对与其他节点的同视图/跨视图负对保留。
- H 目标直接以归一化的节点编码表示为 query。原始属性经过图扩散，生成固定属性核、中心化谱与 ridge shrinkage 算子 T。每次训练从当前视图 H 得到 c=normalize(T normalize(H))；T 固定，但 c 随模型更新，且此路径没有 detach，梯度传到构成目标的 H。
- H 目标为双向跨视图交叉熵：同节点的 key 可用 c 代替 H；其余节点的 key 也可独立选择 c 或 H。最终损失为 L_Z + λ L_H；两个目标作用于同一编码器，只有 Z 经投影头。下游通常在原图计算 raw H、L2 归一化后冻结 LR，不把 c 或 Z 默认拼入最终表示。
- Cora 当前 profile 为 H positive-only、λ=8、两层 GCN 拼接读出、150 epochs，无额外 gate/prior；CiteSeer 为 H both-context、λ=0.03、末层读出、200 epochs，并使用 edge gates 与 Z 先验。二者温度、增强等也不同。因此在图内配对对照中理解机制，不能将 Cora/CiteSeer 结果差异直接归因于图性质或 H 权重；λ 也不等于实际梯度贡献。

之前研究分别尝试关系 mask、直接吸引、anchor 分配、教师回归、后处理和 Kernel DU 目标替换。新实验主要在这个 H/Z 框架中继续改变候选对象、H 正目标的提供者、H/Z 参数更新、H 群体结构算子，或另做冻结读出诊断。Observed-attribute 是独立替换任务，不属于同一个 H/Z 配对实验。

### 1.2 一个关系可能承担多个不同作用

用节点 j 为例：

- j 的自身 anchor 行是一种学习任务；作为其他 anchor 的真实负 key 是另一种作用。
- 若 H 的正目标是 c_i，j 还可经 T_ij 贡献给 i 的目标；T 具有全图非局部、可能有符号的系数，不能简单理解成邻居概率。固定算子不代表固定教师。
- j 仍可作为 GCN 消息来源；共享参数使上述作用一起改变后续所有节点表示。
- 最终分类 H 的质量不等于 c 的质量，也不等于它在某条关系中的受欢迎程度。

因此，anchor 权重、provider 权重、key 采样概率、群体大小权重分别干预不同计算位置。不要将其合并为“节点重要性”或“节点难度”。

## 2. 新实验的实质机制与证据

以下共同参照是 Suitable 已选完整 H/Z profile 的 seed0 冻结分类：Cora 85.7518%、CiteSeer 73.6725%。不是原版 GRACE 成绩。新增六类匹配训练共 20 个 GCN（4+4+2+2+4+4），每配置一个编码器种子、10 个固定 1:1:8 分类划分；所有后期训练记录有 test_guided_development=true。分类器 C 由验证集选择不消除测试反馈参与研发的事实。下表保留四位小数，pp 为百分点。

| 改动及对应原始记录 | Cora (%) | CiteSeer (%) | 图内实际比较 |
|---|---:|---:|---|
| 原完整 H/Z 参照 | 85.7518 | 73.6725 | 非 GRACE 原始基线 |
| [负库：uniform / noise-HT](https://github.com/coinrainy/Suitable/blob/2241a0276ee83248dc4fa20096b6a0552b8e34fe/runs/noise_negative_bank/results.json) | 85.6411 / 85.7103 | 73.5862 / 73.6500 | noise 比同预算 uniform +0.0692 / +0.0638 pp；均未超 full bank |
| [提供者：稳定性加权 / 打乱](https://github.com/coinrainy/Suitable/blob/2241a0276ee83248dc4fa20096b6a0552b8e34fe/runs/provider_precision/results.json) | 85.7057 / 85.6734 | 73.5937 / 73.6538 | 正确权重身份相对打乱 +0.0323 / -0.0601 pp |
| [提供者：PRESS 加权](https://github.com/coinrainy/Suitable/blob/2241a0276ee83248dc4fa20096b6a0552b8e34fe/runs/press_provider/results.json) | 85.7887 | 73.4548 | 相对均匀参照 +0.0369 / -0.2178 pp |
| [共享 GCN：PCGrad](https://github.com/coinrainy/Suitable/blob/2241a0276ee83248dc4fa20096b6a0552b8e34fe/runs/pcgrad_context/results.json) | 85.7749 | 73.5824 | +0.0231 / -0.0901 pp |
| [群体目标：重复中心 / 去重中心](https://github.com/coinrainy/Suitable/blob/2241a0276ee83248dc4fa20096b6a0552b8e34fe/runs/group_consensus_training/results.json) | 82.8275 / 82.4631 | 73.6463 / 73.4848 | 去重 -0.3644 / -0.1615 pp；两者均低于原参照 |
| [森林目标：平均算子 / 逐轮采样](https://github.com/coinrainy/Suitable/blob/2241a0276ee83248dc4fa20096b6a0552b8e34fe/runs/forest_context_training/results.json) | 84.4004 / 84.3266 | 73.5374 / 73.6237 | 采样 -0.0738 / +0.0864 pp；两者均低于原参照 |

多个实验共享相同初始化、增强 RNG 或前 25 epoch 的日志/模型，保存了模型、表示及分类器复核记录；这些使局部比较更有解释力，但不能当作多种子独立验证。群体目标从训练开始替换 H；森林、负库、提供者、PCGrad 在相应 warmup 后干预；不要把所有行都说成完全相同的训练轨迹。以下展开真正有区分力的观察。

### 2.1 负样本选择：近似原有学习任务与改变学习任务是两件事

[scripts/negative_bank_diversity.py](https://github.com/coinrainy/Suitable/blob/2241a0276ee83248dc4fa20096b6a0552b8e34fe/scripts/negative_bank_diversity.py)、[scripts/negative_bank_importance.py](https://github.com/coinrainy/Suitable/blob/2241a0276ee83248dc4fa20096b6a0552b8e34fe/scripts/negative_bank_importance.py)、[scripts/noise_negative_bank.py](https://github.com/coinrainy/Suitable/blob/2241a0276ee83248dc4fa20096b6a0552b8e34fe/scripts/noise_negative_bank.py) 与 [scripts/train_noise_negative_bank.py](https://github.com/coinrainy/Suitable/blob/2241a0276ee83248dc4fa20096b6a0552b8e34fe/scripts/train_noise_negative_bank.py) 显示三个连续步骤：

1. 冻结模型上用 embedding kernel 或跨增强 key 差分的相关性选择 256 个 key。贪心 log-det 为 MAP 近似，不是随机 DPP；初次结果中 noise 的方差较小但偏差增大，tangent MSE 相对 uniform 为 1.462/1.558（Cora/CiteSeer），未获得更好近似。
2. 改成有明确 inclusion probability 的投影 DPP，利用 Horvitz–Thompson 权重。冻结诊断中 noise-HT 对 clean full bank 的 tangent MSE 比率为 0.884/0.811；但该诊断是固定 query 的负向 log-partition 梯度，不是全 InfoNCE、key 端或共享参数梯度。见 [runs/negative_bank_diversity/probe.json](https://github.com/coinrainy/Suitable/blob/2241a0276ee83248dc4fa20096b6a0552b8e34fe/runs/negative_bank_diversity/probe.json)、[runs/negative_bank_importance/probe.json](https://github.com/coinrainy/Suitable/blob/2241a0276ee83248dc4fa20096b6a0552b8e34fe/runs/negative_bank_importance/probe.json)。
3. 在 H 和 Z 各自使用同预算 256 个真实节点的全局共享负库（不是 per-anchor 池），排除各行自身 key，正项始终完整。前 25 epoch 用原 full-bank，之后 noise 库每 50 epoch 更新基底；采样概率不回传，logits 加 -log π_j，Z 同/跨视图负项及原 prior 保留，H 原正负表示角色保留。全库退化时损失和梯度有数值核查。HT 可令未取 log 的负指数和在固定表示/包含概率条件下无偏，但 log、比值及非线性梯度不自动无偏。训练 MSE 改善没有保证对下游有益。

实际冻结分类仅略接近 full-bank，noise 训练记录时间 Cora 42.37 s vs uniform 3.11 s，CiteSeer 62.14 vs 7.72 s（该实现及设备的记录，不声称普遍复杂度或相对 full-bank 加速）。若研究目标是降低计算并保留 full-bank 性能，这属于合理的近似/效率问题；若研究目标是提高冻结分类，则更准确地逼近现有负向目标未必提供新的有益学习作用。

**文献联系：** 第四阶段 E2Neg 同时限制 anchor/key/训练图，AdNGCL v2 与 NegAmplify 保留全部 anchor、按各行组织负 key；后两者的调度为全图共享，作用主要是改变参与及难度，并不保证逼近同一全库梯度。本实验则主动近似既有 full-bank 竞争。ProGCL、Node Similarity、GRAPE、FD4GCL 的研究动机还包括负对语义/关系作用修正，不只是估计效率。这些属于同一重要问题的不同解决路径。不能把噪声 DPP 的小增量解释为负样本研究没有空间，也不把更高精度的负力近似当成分类新贡献。文献证据见[节点参与机制比较](PHASE4_NODE_PARTICIPATION_MECHANISM_COMPARISON_E2NEG_ADNGCL_NEGAMPLIFY_2026-11-26.md)及[B 综合](PHASE3_B_SYNTHESIS_2026-11-26.md)；AdNGCL 无官方代码，NegAmplify/E2Neg 既有代码边界保留。

### 2.2 正目标提供者：能否提供可靠表示，与能否提供有用的分类学习信号不同

[scripts/provider_precision.py](https://github.com/coinrainy/Suitable/blob/2241a0276ee83248dc4fa20096b6a0552b8e34fe/scripts/provider_precision.py) 与 [scripts/provider_prediction_error.py](https://github.com/coinrainy/Suitable/blob/2241a0276ee83248dc4fa20096b6a0552b8e34fe/scripts/provider_prediction_error.py)：

- 先在共同的第25 epoch 模型上获得16个增强表示，用同分布视图差分估计节点的增强方差；以 median(v)/(v+median(v)) 生成权重，均值归一化。按给定权重重新拟合带截距的 ridge 算子，重新选择正则强度以匹配中心化有效容量，而不是只乘一个 anchor loss 权重。改变 H 的正目标提供者贡献；H 全部 query 等权、负目标及 Z 保持原样。权重冻结，目标表示随 H 变化并可回传。
- 稳定性权重与其固定置换是有价值的身份控制：比较同一权重分布是否用在“正确”的节点，而不只与均匀比较。
- PRESS 使用固定算子删除自身观测后的跨视图平方残差，估计节点表示在该模型/算子下的可预测性；对方差和 PRESS 分数均不能称为真实语义可靠性。留出视图上，PRESS 评分与实际误差的 Spearman 为 0.889/0.899，稳定性为 0.570/0.510。PRESS 权重加权后的 held-out error 与均匀的比例为 0.969/0.814，打乱为 1.000/1.001。注意这是按权重平均同一批 held-out 节点误差，主要说明权重排序能把质量较低的观测降权，不是已经验证加权重新拟合后每个目标的预测误差都下降。
- 真实训练中两种加权没有形成一致分类增益；CiteSeer 的 PRESS 反而比均匀低 0.2178 pp。

因此，本项目已有“提供者质量代理本身具有预测效度、但其用于目标构造没有产生稳定收益”的具体反例；它比仅观察权重与度数相关更有信息。低误差节点或高稳定节点不一定最能提供分类有用的信号；选择可预测观测、降低估计方差、维持判别关系是不同目标。该结果并不证明所有可靠性机制无效，只有该权重/算子/学习框架受到限制。

**文献联系：** N2N 从结构依赖选择邻域并对齐中心；HomoGCL 根据当前表示的软关系估计邻居显著性、增加正向关系；NCLA 直接让多个邻居进入正集合；Str-GCL 的规则分支通过分布匹配辅助主表示。它们改变的是不同类型的学习信号及学习任务，不是同一回归目标上的观测质量筛选。Node Similarity/GRAPE 等将关系依据映射到实际正负作用，已有直接先例。POT、HCHSM、ASPECT 的风险/难度/门控代理也各对应不同任务，不能视为通用节点进展指标。该联系支持从已有完整学习目标出发研究关系用途，而不是继续找更精确的 provider score。

原始诊断：[runs/provider_prediction_error/probe.json](https://github.com/coinrainy/Suitable/blob/2241a0276ee83248dc4fa20096b6a0552b8e34fe/runs/provider_prediction_error/probe.json)；训练见上表。此前 masked-attribute pair utility 的负结果形成一致的证据边界：优化代理对应自己的任务，而非自动测量语义或分类价值。

### 2.3 邻域关系和群体：同类比例、覆盖范围与对比对象职责需分开

**排除公共成员的邻域比较。** [runs/exclusive_neighbor_ot_precise/results.json](https://github.com/coinrainy/Suitable/blob/2241a0276ee83248dc4fa20096b6a0552b8e34fe/runs/exclusive_neighbor_ot_precise/results.json) 在固定结构/属性候选中，去掉两个端点及公共邻域成员，再用原属性余弦、邻域均值余弦、跨成员余弦均值或精确 transport 排序；tight LP 修复数值容差而未改分数定义（[runs/exclusive_neighbor_ot/failure_diagnosis.json](https://github.com/coinrainy/Suitable/blob/2241a0276ee83248dc4fa20096b6a0552b8e34fe/runs/exclusive_neighbor_ot/failure_diagnosis.json)）。Cora/CiteSeer 外部支持覆盖为 60.09%/43.23%。union 子集上，transport top1 同类率 73.57%/70.38%，跨成员余弦为 74.50%/70.12%；保留 ego 的均值点积控制为 76.59%/70.51%，端点排除为 75.66%/71.04%（[runs/exclusive_neighbor_controls/results.json](https://github.com/coinrainy/Suitable/blob/2241a0276ee83248dc4fa20096b6a0552b8e34fe/runs/exclusive_neighbor_controls/results.json)）。因此没有证据表明更精细的匹配或排除共同节点稳定改善关系排序；也没有 GCN 训练，不可解释为分类收益。只在固定 test split0 端点做事后诊断，关系选择前不读标签；这些统计不是独立节点对样本的显著性结论。

**共识群体。** 由原属性、结构条件化属性分别构建 FINCH-style 层次，选择 AMI 最大的两个非平凡层次，再取交集分组；无真实标签/类别数，先冻结划分后读 test 标签。见 [scripts/group_consensus.py](https://github.com/coinrainy/Suitable/blob/2241a0276ee83248dc4fa20096b6a0552b8e34fe/scripts/group_consensus.py) 与 [runs/group_consensus_probe/results.json](https://github.com/coinrainy/Suitable/blob/2241a0276ee83248dc4fa20096b6a0552b8e34fe/runs/group_consensus_probe/results.json)：

| 数据集 | 原属性组同类对率 | 结构条件组同类对率 | 交集组同类对率 | 交集组数 / 非单例节点占比 |
|---|---:|---:|---:|---|
| Cora | 36.23% | 54.60% | 71.13% | 623 / 90.55% |
| CiteSeer | 56.45% | 73.11% | 78.26% | 2206 / 56.93% |

交集保留更少的组内测试节点对（Cora 238381/77368→20809，CiteSeer 5341/4276→1035），不能在不同 pair 集合之间把纯度提升解释成对同一批关系的精度提升，也不能把 coverage 与 purity 合并为一个“群体质量”量。

关键更正：[scripts/group_consensus.py](https://github.com/coinrainy/Suitable/blob/2241a0276ee83248dc4fa20096b6a0552b8e34fe/scripts/group_consensus.py) 的 nodes bank 并非真实逐节点 embedding 作为 key，而是每个群体中心按其成员数重复；groups bank 使用唯一群体中心。正目标在两边都是同一群体的跨视图归一化中心，全节点为 query，中心可回传，Z 仍是节点级对比。因此本对照不是节点级对比 vs 群体级对比，而是 H 群体目标中的 multiplicity 权重比较。固定划分下，若群体 k 大小为 n_k，q 对各中心的 logits 为 a_k，重复库的单行 CE 等于：
log(Σ_k n_k exp(a_k)) - a_{g(i)}；
与 logits 加 log n_k 的群体 CE 相差常数 log n_{g(i)}，其梯度完全一致。仓库有数值核查。去重改变的是分母的群体先验质量而非节点 query 数量；大组仍贡献更多 query 行。不能将去重解释为均衡所有节点的学习。

两种群体目标相对原 H/Z 参照均下降；Cora 明显下降。较高的事后纯度没有保证这种将不同节点共享成一个正目标并改变竞争单位的方式改善 H。对照不孤立证明下降由群体划分、角色替换还是 H 作用强度造成；组内差异可能丢失只是机制假设，当前无逐节点证据。CiteSeer 与 Cora 原 H 角色/λ 不同，不能只用分组大小解释差异。

**文献联系：** Node Similarity 的不同正负权重、GRAPE/FD4GCL 的关系 mask/增正和 NCLA/HomoGCL 的多正关系并不要求把节点正目标变成唯一群体中心。N2N 的局部邻域目标可随中心变化；LS-GCL 的局部语义子图编码和层次对比、RELGCL 多 hop 群体相对关系、AUAR 组中心对齐及 uniformity、TriCL 的节点/群体/成员不同任务也不是固定交集组中心替换。CSGCL 利用社区强度组织目标而非直接把同社区节点合并成同一 key；见[第四阶段综合](PHASE4_NODE_WISE_LEARNING_SYNTHESIS_2026-11-26.md)。这些工作说明群体的用途有多条实质不同的路线：提供聚合正目标、组织节点间关系、作为独立粒度目标、或形成最终表示。当前失败限定在固定分组+中心目标+此 H/Z 配置，不能否定群体或集合学习方向。LS-GCL/GL-GCL/H²CL 的未核实部分和 AUAR 类别数依赖仍按既有记录保留；不把不同任务的作者结果直接当作本项目实验证据。

### 2.4 随机结构集合：先形成表示再对比与在不同结构对象上分别学习

森林实验从原有边（权重 1+max(0, raw attribute cosine)）生成 16 个 rooted forest 划分，每个以同树成员均值形成算子。q 由期望树根数匹配原 capacity+1，均不使用标签或真实类别数。均值算子是有限库的均值，非精确无限分布期望；随机信号下相对解析 resolvent 误差 0.289/0.095。小图验证了先对算子平均再计算损失与对各森林损失取期望的损失和梯度不同，但没有普遍优劣或符号保证。见 [scripts/forest_context.py](https://github.com/coinrainy/Suitable/blob/2241a0276ee83248dc4fa20096b6a0552b8e34fe/scripts/forest_context.py) 和 [runs/forest_context_probe/results.json](https://github.com/coinrainy/Suitable/blob/2241a0276ee83248dc4fa20096b6a0552b8e34fe/runs/forest_context_probe/results.json)。

匹配训练前25轮原始目标，之后一支固定均值算子，一支依固定随机排列周期使用单个森林算子；同一有限库、同样 Z/H 权重及角色、无新增参数。见 [scripts/train_forest_context.py](https://github.com/coinrainy/Suitable/blob/2241a0276ee83248dc4fa20096b6a0552b8e34fe/scripts/train_forest_context.py) 和 [runs/forest_context_training/paired_comparison.json](https://github.com/coinrainy/Suitable/blob/2241a0276ee83248dc4fa20096b6a0552b8e34fe/runs/forest_context_training/paired_comparison.json)。这是比较表示聚合发生在损失前还是随机目标在训练中发生，不是普通输入边 dropout，也不是两者完全一致的随机优化轨迹；sample 还带来训练时波动、有限排列及非线性归一化。结果两支均低于原核 H/Z 参照，且采样相对均值的差值跨图异号。**截至快照，四组训练已完成并重放40个冻结分类器，无待完成森林训练。**

**文献联系：** ASP 2023 与 2025（同团队不同工作，不擅称直接版本链）体现先学习不同视图再协调、先融合视图再对比两种完整学习方式；SIGNA 则随机改变邻边正负角色，并非改变森林算子；NCLA 正集合的指数和与逐正对 log 平均也产生不同学习梯度。它们在不同任务上说明运算发生的位置有实质意义，数学上的不等价本身不是改善分类的证据。森林实验使这个区别得到更具体的验证，但没有支持继续将森林/采样算子作为默认主线。不要将其改写为 D001 已排除的传播—对比协同方向。

### 2.5 目标协调和最终读出：梯度处理不能代替合理学习任务

**PCGrad：** [scripts/pcgrad_context.py](https://github.com/coinrainy/Suitable/blob/2241a0276ee83248dc4fa20096b6a0552b8e34fe/scripts/pcgrad_context.py) 在前25 epoch 原目标后，对共享 GCN 参数的 Z 梯度和已乘 λ 的 H 梯度在内积为负时做标准两目标对称投影并求和；Z 私有投影头梯度、前向目标值不变。Cora 后125轮有2轮冲突、平均余弦0.493；CiteSeer 175轮有27轮冲突、平均0.274。分类相对原目标 +0.0231/-0.0901 pp。此前直接 pairwise attraction 有强冲突但有益/有害种子均出现负余弦；此处是不同目标与不同轨迹，不能混作同一个因果实验。参数余弦反映当前两个任务的局部关系，不证明谁更有用；消除负内积并不保证 Adam 实际更新或泛化收益。没有证据支持把通用梯度冲突消除变成当前方法的核心问题。

**条件矩读出：** 在冻结 H 上对中心化单位表示及其逐维平方分别使用固定 T，比较均值、均值拼接平方、均值拼接 T 作用后的平方、打乱第二块。见 [scripts/conditional_moments.py](https://github.com/coinrainy/Suitable/blob/2241a0276ee83248dc4fa20096b6a0552b8e34fe/scripts/conditional_moments.py)、[runs/conditional_moment_probe/results.json](https://github.com/coinrainy/Suitable/blob/2241a0276ee83248dc4fa20096b6a0552b8e34fe/runs/conditional_moment_probe/results.json)。Cora mean 85.3875，mean+predicted square 85.4889；CiteSeer 73.8603→73.6200。打乱块更差，但两块等范数拼接改变维度和几何；T 有符号，T(H²)-T(H)² 不能当作 PSD 方差。没有编码器训练或更新，属于推理期固定算子/冻结特征诊断，不能说改进了 GCL 训练。此前直接过滤与教师回归的区别在这里再次出现。

**文献联系：** Str-GCL 在保留 GRACE 主目标的情况下训练规则分支并匹配分布，最终只读 GNN；LCN 利用输入—浅层、浅层—深层的任务共同优化，最后读深层；ASPECT 的节点条件门控改变最终表示构造，并通过 detached 的对比代价软目标训练门控；ASP 与 FB-GCL 在表示来源和组合位置有不同学习职责。MGRD 的共享/互补分工启发可保留但当前全文证据有限，不能精确复述未核公式。这些工作的研究价值不是“多损失总要相互正交”，而是设计有实际意义的表示学习职责及其联系。此前 Str-GCL 作者在 Cora 84.89 vs GRACE 83.96、Photo 93.90 vs 91.92（作者自身协议）是相关机制的积极依据，不可与 Suitable 数值直接比较。见[A 综合](PHASE3_A_SYNTHESIS_2026-11-26.md)和[第四阶段综合](PHASE4_NODE_WISE_LEARNING_SYNTHESIS_2026-11-26.md)。

## 3. 将不同实验与 GCL 研究合起来：三个实质认识

### 3.1 改善关系不是唯一途径，也不是最终目的

此前 Cora 的10编码器种子 matched 2×2 对照：identity 85.0844、H positive-only 85.5590、negative-only 85.1112、both 85.4530；CiteSeer 为73.8141、73.8802、73.8487、73.9587。见[第四阶段交叉整合](PHASE4_EXPERIMENT_LITERATURE_CROSS_INTEGRATION_2026-11-26.md)及 [runs/context_roles/comparison.json](https://github.com/coinrainy/Suitable/blob/2241a0276ee83248dc4fa20096b6a0552b8e34fe/runs/context_roles/comparison.json)。这是同一关系来源改变正负作用位置的较强探索性证据，优于最新单种子的微小差异，但仍受开发协议影响。

结合现在的 provider、group、transport 对照，可以区分“关系估计如何得到”“关系到底作为正目标、直接正对、负项、排除依据还是表示组成部分”“该学习任务与其他目标如何配合”。已有 GCL 正关系研究提供多种有效推进途径：NCLA 的多正对象、HomoGCL 的软显著性、Node Similarity 的独立连续权重、FD4GCL 的重分类、GRAPE 的屏蔽与增正、SIGNA 的随机角色。这些不需要一个共同的语义真值估计器。Node Similarity 的作者 GRACE 消融中 Cora P-only 优势较大、CiteSeer N-only 优势较大、DBLP N-only 84.89 高于 P+N 84.77；该结果与本项目角色效应相呼应，支持正负作用需分别理解，但不证明具体最优组合或逐节点因果。

因此，未来完全可以在经典正负关系问题上开展工作；价值可能来自改变学习对象、目标内部组织或正负作用，而不必发明更复杂的相似度。也可以在有直接证据的情况下继续改进关系估计。不能将这里的认识反向变成“以后禁止关系估计”的规则。

### 3.2 表示学习的职责与信息来源应一起理解

对同一个节点，直接使它接近某个图条件化目标、使多个相关节点互为正对、让辅助分支学习另一种关系并影响主表示、在最终读出拼接不同来源，都是不同的学习方式。不是“添加更多结构信息”的四种实现。此前 context teacher 回归、KDU H objective 替换、当前 group/forest 目标替换和条件矩读出分别有证据，表明计算出的表示、被训练的表示与最终读取的表示需要区分。

A 路线的 Str-GCL、LCN、ASP/ASPECT 等为成熟框架上的实质学习推进提供参考。B 路线的 NCLA/Node Similarity/GRAPE 等为在保留节点级判别时组织有用关系提供参考。二者的联系在于学习任务如何塑造 H，并非必须拼出一个 A 模块和一个 B 模块。群体关系或属性对象也只是可选学习对象。后续可以从已有成功方法的完整机制出发，也可以从成熟学习思想出发；不应把 Suitable 的 H/Z+固定核限定为新方法唯一框架。

### 3.3 原始“节点间学习效果”主题仍成立，但不需要定义万能分数

本轮比旧 anchor allocation 更清楚地区分了 query、key、目标提供者和群体成员的学习作用。负库改变许多 anchor 的 key 曝光；provider 权重改变许多目标中的表示贡献；群体中心改变多个节点的共享目标；PCGrad 改变共享参数更新。它们都影响节点表示形成，但没有测量每个节点的真实总学习效果。POT/GRADE/HCHSM 从不同节点条件出发的作者研究为原始主题提供依据；ASPECT 则说明不必直接给节点损失乘权，也可以改变节点形成表示的方式。

不预设节点差异有害或必须消除，不要求为所有新方法建立逐节点因果链。若新方法声称改善特定节点群，才需要相称分组/机制证据；若目标是更有效的完整节点级 GCL，则在满足任务约束下以可信冻结分类及必要消融评价。不要再从某个 loss、纯度、梯度代理出发，反复验证它是否等于节点分类效用。

## 4. 重新评估第五阶段的两个历史候选

### 4.1 节点—属性组合对比

第五阶段报告已核查 GRASS IJCAI2025：其正对是 node-attribute inclusion，负项来自混合对象，并非标准 node-only InfoNCE；原论文与作者代码有边界（详见[第五阶段第一轮](PHASE5_OPEN_METHOD_IDEA_EXPLORATION_2026-11-26.md)）。本轮恢复 Suitable 旧 observed-attribute 实验 [scripts/observed_attribute_contrast.py](https://github.com/coinrainy/Suitable/blob/2241a0276ee83248dc4fa20096b6a0552b8e34fe/scripts/observed_attribute_contrast.py)、[runs/observed_attribute_gcl/comparison.json](https://github.com/coinrainy/Suitable/blob/2241a0276ee83248dc4fa20096b6a0552b8e34fe/runs/observed_attribute_gcl/comparison.json)：

- 使用同一 GCN、可训练属性 prototype、500 更新；对 all/masked 可见性与 joint/bipartite 边缘分布进行三种子对照。joint 是整个对象池的 DV-style normalizer，包含非对角 node-node、attribute-attribute 和双向 cross-type；bipartite 仅 node-attribute；两者都不是标准同节点跨视图 InfoNCE。不能说 joint 完全没有节点负对，也不能说它已检验了原候选保留节点级 InfoNCE 的联合机制。
- Cora all joint/bipartite 82.1802/78.6424，masked joint/bipartite 83.4994/81.5175；CiteSeer 为70.9701/68.9072、71.8613/70.8286。joint 优于 bipartite，但同时增加两种同类型对象的竞争，不能只归因于 node-node 负对。masked 监督目标在当前输入中被遮蔽，属于历史实验，不据此重启用户不做的遮蔽重建/预测路线。历史结果不是 GRASS 复现、也不是当前候选直接实验。

该证据应在候选评估中优先恢复，避免重新做“用属性对比替代原节点级任务”和 visibility/marginal 的旧试错。节点—属性对象参与保留 node-only InfoNCE 的不同学习方式仍可能有价值；现有证据不支持直接实现或自动优先。连续稠密属性适配和重复输入监督仍是实际限制。候选保留开放，不以其优先级作为下一轮任务的固定边界。

### 4.2 邻域集合对比

新增 transport、共识中心、森林实验已研究集合关系估计、共享中心目标及随机群体聚合三个具体方面。没有检验第五阶段候选真正的可学习成员交互编码器，不能称该候选已失败。它们却提醒：更精细的成员匹配、群体纯度、数学上不同的集合算子都不足以单独说明判别学习价值。若自然地改变集合与节点学习任务的联系，该宽泛思想仍可探索；不建议只是将固定均值改为注意力、再加入一个相似损失。N2N/LS-GCL/HCHSM 的先例及任务边界继续保留。

## 5. 下一阶段投入判断

**建议完成本次补充整合后，直接回到开放式方法思想发展，而不是开始第三次大范围复盘、补齐所有论文或延续 Suitable 的变体链。** 当前论文知识、正负角色实验、辅助目标、群体与采样/优化控制已足以服务于提出具体方法；仍未形成有证据的正式核心方法。下一轮应以真实同配属性图的冻结节点分类为目的，寻找能够明确描述完整训练行为、自然适配任务、有研究基础的少量核心思想，并自主将最有价值的思想向完整学习方式发展。选择不预设 A/B、H/Z 或某个创新位置。

可优先利用两类知识（是有依据的切入点，不是固定方向）：
- 从有明确 GCL 研究基础的关系组织出发，比较节点实例判别与相关节点的正负作用如何共同形成有效训练任务。可以在成熟正负关系研究上继续推进，既不要求更精准的语义估计器，也不排除有价值的关系构造。重点是方法如何实际学习。
- 从表示形成和辅助任务的成功案例出发，研究不同学习对象、表示职责或训练路径怎样协同改变最终 H。可从 Str-GCL、LCN、ASP、NCLA 等完整方法得到启发，但不预设新增分支、群体、属性对象或叠加损失。其他训练过程、关系/状态反馈等有依据的路径同样开放。

暂不主动延续 noise-DPP 精度、PRESS/稳定性重新评分、transport 距离替换、固定共识中心 multiplicity、forest 混合/平均顺序、PCGrad 的常规变体；这仅是对当前具体实验继续投入的建议，不关闭负样本、节点关系、群体、表示学习或优化方向，也不是用户正式去留决策。若出现能够改变判断的新研究依据，可重新考虑。

当候选确有吸引力后，应明确其完整学习对象、保留机制、参数更新、最终读出及最接近已有方法；只对会改变研究判断的文献做定向补核，再由用户决定是否进入 Codex。未来验证应先固定开发和独立最终评价边界（禁止以测试标签/测试准确率选方法、训练检查点或超参数），使用同协议有竞争力的对照、多独立编码器种子与多个代表同配图。现有 test-guided 实验用于机制认识，不作为盲测。

## 6. 本轮边界与资料导航

- 本轮对实验分支固定快照相较第四阶段的全部新增提交做主题级恢复，结合关键源文件、配置、汇总与已有交叉整合，不声称逐一核验每次提交的所有二进制和全部历史实验。实验产物的重放/核验是原记录声明，本轮仅静态查阅。
- 论文机制来自前期已核实的原文/代码报告，保留各自证据等级；本轮无新增论文或全文/代码复现，不将邻近方法描述为已确认同任务合规。关键来源：[A综合](PHASE3_A_SYNTHESIS_2026-11-26.md)、[B综合](PHASE3_B_SYNTHESIS_2026-11-26.md)、[论文持续改进](PHASE3_GCL_RESEARCH_PROGRESSION_STUDY_2026-11-26.md)、[第四阶段交叉整合](PHASE4_EXPERIMENT_LITERATURE_CROSS_INTEGRATION_2026-11-26.md)、[第四阶段综合](PHASE4_NODE_WISE_LEARNING_SYNTHESIS_2026-11-26.md)、[第五阶段第一轮](PHASE5_OPEN_METHOD_IDEA_EXPLORATION_2026-11-26.md)。
- 原文入口（已有研究）：[Node Similarity](https://arxiv.org/abs/2208.06743)、[NCLA](https://arxiv.org/abs/2301.01404)、[SIGNA](https://arxiv.org/html/2412.09261v1)、[N2N](https://doi.org/10.1109/TPAMI.2024.3358541)、[Str-GCL](https://arxiv.org/abs/2507.07141)、[ASP 2023](https://ojs.aaai.org/index.php/AAAI/article/view/25858)、[ASP 2025](https://doi.org/10.1109/TNNLS.2025.3545111)、[LCN](https://doi.org/10.1016/j.neucom.2026.132736)、[ASPECT v2](https://arxiv.org/html/2604.01878v2)、[AUAR](https://doi.org/10.1145/3616855.3635789)、[GRASS](https://ijcai.org/proceedings/2025/393)。
- 实验原始文件链接在各节固定到 2241a0276ee83248dc4fa20096b6a0552b8e34fe，方便后续按需要恢复，而不是反复读取不断变化的分支。新增提交范围：[GitHub compare](https://github.com/coinrainy/Suitable/compare/f2619e349ed1d00b4f915194392b3f4c884a7914...2241a0276ee83248dc4fa20096b6a0552b8e34fe)。
- 未运行训练、未创建正式方法、不改变研究主题、硬约束、用户正式决策及其他分支。更新 STATE、LOG、机制索引以反映本轮实质认识；199条论文索引不变。
