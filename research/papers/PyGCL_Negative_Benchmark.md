# 图对比困难负学习的统一基准证据：An Empirical Study of Graph Contrastive Learning

## 来源与范围

Yanqiao Zhu 等，NeurIPS Datasets and Benchmarks 2021. [正式论文](https://datasets-benchmarks-proceedings.neurips.cc/paper/2021/file/0e01938fc48a2cfb5f2217fbfb00722d-Paper-round2.pdf)，[补充材料](https://sxkdz.github.io/files/publications/NeurIPS/PyGCL/Supplementary.pdf)，[PyGCL作者仓库](https://github.com/PyGCL/PyGCL)。本次核查核查正文§2.2、§3.3 Fig.6，补充§D Fig.S1、§F.4及相关设置，实际查看相关PDF页图。此文件是基准证据资产，不是一个新GCL算法。 

## 统一比较为何重要

论文以固定ND+FM图增强、L-L对比及InfoNCE为背景，在Wiki-CS、Coauthor-CS、Amazon-Computers上比较难负策略；Coauthor-Physics因内存限制未进入此图的比较。标准节点任务仍是同一节点跨视图正、其他真实节点负、线性评估。Fig.6是柱图，无可靠逐柱精确标签，不人为补造数字。 

| 策略 | 原始学习思想 | 论文中的图上比较意义 |
|---|---|---|
| HNM | [Hard Negative Mixing (MoCHi), NeurIPS2020](https://arxiv.org/abs/2010.01028)：增加高困难度的插值对象 | 附加负对象不是原始真实负身份；补充Eq.S11的对象写法与原始MoCHi两类合成未必完全一致 |
| DCL | [Debiased Contrastive Learning, NeurIPS2020](https://arxiv.org/abs/2007.00224)：依据混合分布与正先验校正负期望 | 改分母估计而不直接给每个候选可靠标签；补充使用tau+=.1 |
| HBNM | [Contrastive Learning with Hard Negative Samples, ICLR2021](https://arxiv.org/abs/2010.04592)：指数倾斜困难候选，加去偏校正 | 不只是单调给固定相似度加权；实际归一、去偏、梯度需区分 |
| CNS | [Conditional Negative Sampling, ICLR2021](https://arxiv.org/abs/2010.02037)：按相似度条件采样中间/环带区域 | 直接排除太易/太难候选，与HNM、DCL不同 |

本文未逐篇重审四篇原始视觉/通用对比论文全部实验与代码；表为图上基准及补充材料的机制入口。作者报告相似度困难挖掘总体收益有限。补充Fig.S1用Wiki-CS随机选出的一个anchor分析真实类别与相似度，提示高相似负可能同类；真实标签用于事后诊断，不应进入本项目预训练。该图不是所有节点和所有图的统计证明。

## 公开代码静态核查及不可越过的边界

已读固定[2021-12-18版本6a5c6dde](https://github.com/PyGCL/PyGCL/blob/6a5c6dde85e64a5bf9150f31c2d0afd82c57b9b4/GCL/loss/infonce.py)（早期路径 GCL/loss/infonce.py，blob b75d3415）和[当前版本aa238b34](https://github.com/PyGCL/PyGCL/blob/aa238b34a3f917db02dfc4e9562f036f28a46183/GCL/losses/infonce.py)（GCL/losses/infonce.py，blob 00d5b3e0），以及对应sampler/contrast_model、当前GRACE示例和线性评估。
- 普通dense InfoNCE的实际正负掩码、同/跨视图拼接真实节点池可从代码理解。
- 两版本DebiasedInfoNCE、HardnessInfoNCE含全局neg_mask.int().sum()，并非逐行数量；按当前可见形状，pos+ng为一维，随后sum(dim=1,keepdim=True)不符合该形状；返回loss.mean缺普通负对数符号。早期API还有compute与contrast_instance调用不一致。Hardness权重均值包含掩码外位置。 
- HardMixingLoss引用未在构造函数设置的self.tau、候选排序未显式排除同身份/自身，固定插值系数并减去未指数化的自身相似度。RingLoss接受真实y来统计假负数，但该诊断不进入返回loss；实际区间及分母与严谨CNS原始目标的对应仍需核实。
- 未执行任何代码，未确认生成2021论文Fig.6的确切脚本/提交与超参；这些是已读公开路径的静态问题，不证明作者当年实验错误，不把论文当已复现基准，也不能拿这两版代码直接替代准确原始DCL/HBNM/CNS/MoCHi。需独立核对实际实验路径及等价性。

## 与ProGCL和AdaS的作者证据交叉

[ProGCL ICML2022](https://proceedings.mlr.press/v162/xia22b/xia22b.pdf) Table5（GCA协议，准确率%，按数字而非表内箭头）：
| 方法 | Photo | Computers | CS |
|---|---:|---:|---:|
| GCA | 92.55 | 87.82 | 92.40 |
| DCL | 91.02 | 86.58 | 92.36 |
| HCL | 91.48 | 87.21 | 93.06 |
| MoCHi | 92.36 | 87.68 | 92.58 |
| Ring | 91.33 | 84.18 | 92.48 |
| ProGCL-mix | 93.64 | 89.55 | 93.67 |

与[已有AdaS作者证据](AdaS.md) TableIII对照：GRACE Cora/CiteSeer/PubMed 80.31/69.35/78.67；HBNM+GR 83.02/70.72/79.30，DCL+GR 81.33/70.65/79.50，AdaS+GR 83.51/72.19/79.86。不能跨论文直接排名。后两项研究提示负策略的价值受数据、配方及目标影响；不能把早期统一比较的有限收益当作整个方向不成立。PyGCL与ProGCL研究关联，也不能简单当互相独立复现实证。

项目[既有负样本对照真实负集合报告](https://github.com/coinrainy/Suitable/blob/90178214d6fd5531de994a5447bd0c04b26d1128/reports/w001_negative_set/report.md)中三seed开发验证、同K64/背景32/候选256：随机82.7654、质量83.0000、简单多样性83.0864、facility82.9012。更强配方seed0随机83.9630/质量81.8148/简单多样性82.1481。该项目实验来自另一训练框架，并非上述论文的复现。它显示在该预算设置下，质量筛选和简单多样性与随机策略的差距有限，较复杂的facility策略没有带来稳定收益；更强配方下的单seed结果也不足以作稳健结论。因此该结果只作为项目实验的边界证据，不能代替对论文方法的独立评价。比较不同负样本方法时，需要同时核对实际候选预算、可靠性估计、困难度、集合选择、损失权重及梯度作用。 

本次核查没有新训练，亦没有复现原始基准。


## 2026-12-07 补充：正文§3.3负样本挖掘结论与结构研究启示

本次重新核对NeurIPS 2021正式论文正文§3.3（PDF第8页附近）：
- 作者在固定ND+FM增强、local-local对比和InfoNCE设置下，比较HNM、DCL、HBNM、CNS等负样本策略。
- Observation 7明确报告：基于节点表示相似度的负样本挖掘总体收益有限；某些超参数下有轻微改善，但整体很少达到其他对比目标的最佳结果。
- 作者解释，图中节点嵌入相似度不等同于语义相似度；GNN也可能让相邻节点产生相似表示，因此仅按嵌入相似度挖掘困难负样本可能选中潜在正样本。
- 论文结尾明确提出，如何利用丰富的图结构信息建立更好的负样本分布仍值得研究。

**证据边界：** 这是作者在2021年固定实验设置下对所比较策略的经验结论，不意味着所有后续负样本方法都无效，也不否定ProGCL、E2Neg、GRAIL等采用不同完整学习方式的研究。它尤其不能被扩展成“结构信息一定优于表示信息”的结论。

**对当前研究的影响：** 当前按锚点相似度选择每个社区top-k困难成员的设计，正好依赖了该基准指出的薄弱信息来源。因此应降为集合级比较基准，不继续把embedding-hard mining作为当前方法的核心。下一步优先研究如何用原图中节点之间的邻接模式相似关系，识别哪些负样本携带重复的结构证据，再决定它们是否应共同形成一个负向比较单位。该方向仍需与E2Neg、CSGCL、GRAIL、PamC、DKGCCL等完整方法区分，不能仅以“结构分组”宣称贡献。
