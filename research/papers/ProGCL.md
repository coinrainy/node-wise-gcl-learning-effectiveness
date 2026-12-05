# ProGCL — 负样本可靠性与困难负学习
ICML 2022，ProGCL: Rethinking Hard Negative Mining in Graph Contrastive Learning。状态：完整核心机制已核，作者主非分块weight/mix代码既有静态核查；其他分块实现与全部选参协议待核。整理于2026-11-28，复用已有证据，不新增训练。
来源：[论文](https://proceedings.mlr.press/v162/xia22b.html)、[PDF](https://proceedings.mlr.press/v162/xia22b/xia22b.pdf) §3.3–3.5、Table5；[固定代码3580f640](https://github.com/junxia97/ProGCL/tree/3580f640b3e0c73dde6757b9a4196d5dba008ebd)、[W003 R8 §4](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w003-open-gcl/research/W003_R8_EVIDENCE_AND_COMPARISON_2026-11-27.md)、[B-R1](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/4819ef29015c0f2407ccb4c31e794acf03d2b6d2/research/W005_B_R1_NEGATIVE_SUITABILITY_HARDNESS_UTILIZATION_2026-11-28.md)、[W005 R1](../W005_R1_NEGATIVE_GROUP_MIXING_2026-11-28.md)。

## 研究问题与学习思想
GNN聚合使相似节点成为困难负对象，但高相似度也可能意味着潜在同类。直接挑最相似负不保证有用。作者将可靠性估计与当前困难度共同考虑，发展软权和额外困难负构造；目的仍是有效节点实例对比，不是识别真实类别。

## 完整训练与表示
原图A/X→两次增强→共享GNN得到H→投影得到Z→计算同/跨视图指数余弦分数；同ID跨视图为正，其他实际节点作为原有负对象，双向对比更新编码器和投影。**BMM不是每轮重新拟合：**作者Algorithm 1指定拟合轮次E，在该轮从一个方向的跨视图相似度中抽取M≪N²个值，归一化后拟合二分量Beta mixture并计算后验；训练其余轮次沿用该后验。作者按较大混合权重、较低均值将其中一个成分解释为真负分布，因此后验是无标签代理估计，不是真实类别概率的校准保证。weight按Eq.(10)定义 w(i,k)=p(c_t|s_ik)s_ik / [(1/(N−1))∑_{j≠i}p(c_t|s_ij)s_ij]：对每个anchor将后验真负概率与相似度相乘，再用该anchor全部负候选的平均值归一化；同一权重用于跨视图和同视图负项。它不删除负样本、不改变身份正项，原真实负候选池保留。mix则依据该指标选取当前最困难的N′个**跨视图**负样本，从中两两凸组合生成额外负表示并加入分母；原有跨视图、同视图负项仍保留，未被整体替换。最终原图编码器H冻结用于线性分类。
对固定w，负logit梯度为 w exp(s)/(exp(s_pos)+sum w exp(s))。可靠度、权和最终梯度不是一个量。mix也改变负项质量与总分母，不能把额外负项收益单独归为可靠性估计。

## 论文和代码边界
论文§3.5按候选可靠后验的比例混合跨视图负表示：先以Eq.(10)的可靠性×相似度指标选出N′个困难跨视图负，再按Eq.(14)的后验比例决定两端表示的凸组合系数，形成新的负表示加入分母。**固定作者代码@3580f640的非分块路径与论文公式并不完全相同：**它在epoch_start拟合一次BMM，使用第一方向跨视图相似度得到的B=后验×归一化相似度，并将B复用于两个方向及同/跨视图负项；weight路径通过按行加权求和实现归一化权重的总作用。mix路径按B排序候选，并对两个相似度分数做B加权平均后再指数化加入分母，而不是按论文Eq.(13)显式构造并编码凸组合后的负向量。分数凸组合不超过两端分数范围。该代码差异不能反过来改写论文机制，也不能把静态代码检查称为复现。二分量不是真实类别聚类；预训练不应使用标签或真实类数，线性评价及严格验证选参需按具体脚本复核。

## 证据与可继承资产
作者Table5 GCA→ProGCL-mix Photo 92.55→93.64，Computers +1.73pp、CS +1.27pp；作者协议，不能等同本项目复现。项目[W001负集合](https://github.com/coinrainy/Suitable/blob/90178214d6fd5531de994a5447bd0c04b26d1128/reports/w001_negative_set/report.md)将类似可靠估计转成硬top：强配方单seed开发验证随机83.9630、质量81.8148；已知训练/验证端点同类重复曝光18.50%→25.61%。这不是原weight/mix复现，也不是全图语义真值。说明学习方式依赖实际表示分布与软权/硬选择。可继承完整可靠性—困难—竞争组织，而非把BMM当语义认证；与AUGCL边界困难、NML度量反馈及后续多负集合研究比较。新分类收益仍未证。