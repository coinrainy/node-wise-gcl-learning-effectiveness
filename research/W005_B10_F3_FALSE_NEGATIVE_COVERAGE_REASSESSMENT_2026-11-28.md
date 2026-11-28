# W005-B10-F3 假负与困难负专项覆盖复查、关键方法补证

日期：2026-11-28；W005-B第14轮实质研究。接B10-F2及R9后专项覆盖审查。恢复main共同指导/任务定义/共享方法、W005整体路线/资产规范、B STATE/前13轮报告、E/F最新方法目录及历史文献索引。**本轮目标是专项证据复查，不是宣布穷尽、不自动定题或训练。**

## 1. 本轮最重要的新增核查和历史连续性修正

### 1.1 PNS（Probing Negative Sampling）不是全项目新发现
*Probing Negative Sampling for Contrastive Learning to Learn Graph Representations*（ECML PKDD2021）此前已在main历史索引C1-209，且在[W001 R25报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/W001_REPRESENTATIVE_NEGATIVE_SET_LEARNING_2026-11-28.md)实际核§3.3/Eq2、§4.1–4.4/Eq3–4/Alg1、§5.1–5.3/Table2/3和截图。**不是本轮首次发现或新精读。**此前没有纳入B本地方法目录和F1专项比较；本轮补建[B方法主文档](w005_methods/Probing_Negative_Sampling.md)，将其作为B的直接成熟资产调用，并核对完整学习职责。
核心框架是节点中心的随机游走诱导子图两观察、GCN+mean/max readout、K-hop初始正关系与mixup、每anchor正/负分布双网络拟合、似然比筛除并转正、DPP多样负采样及相似度权重。它明确是无真实标签节点级预训练，50次训练后线性评价。四个实际职责不能合并成“假负检测”：局部正先验、分布判断、剩余负的多样性、困难度权重。论文印刷Eq4的单正分子与算法转正文字之间存在待解释之处；每anchor两套网络和DPP的精确实现无官方代码确认。细节及作者Table2/3在主文档。历史报告已经足以作为成熟证据，不再重复计入新增论文数。
### 1.2 AUGCL节点级原文机制已完整补回，公开代码的范围必须说清
原文arXiv v2 §III-C/D、Eq1–7、IV-A、Table II已重核。GCA节点任务每anchor抽M≪N候选，anchor依赖的KMeans二分亲和关系，Deep Gambler不确定性估计器输出边界uncertainty，w=αu乘入InfoNCE真实负分母；高不确定性增强困难负，低不确定性减弱潜在假负，但不删除、不转正。估计器训练10 epoch、只训练一次。作者Table II GCA→AUGCL：Wiki-CS78.08→78.59、Computers87.80→88.94、Photo91.99→93.43，20个不同划分、DGI式冻结LogReg。**官方mala-lab/AUGCL固定8726f8可见代码只实现GraphCL图级TU路径，没有论文GCA节点级实现。**因此原文节点结果真实存在，不能误写成只有图级；代码的图级机制也不能冒充节点复现。更新原AUGCL文档。
### 1.3 两个直接名称相关但不符合无监督约束的节点方法
- GCNSS（Information Sciences2022）：正式摘要、作者代码MR9812/GCNSS固定3886bd43。训练显式使用train labels做CE，并以分类器预测top-k类别集合不重叠选择负样本；类数由labels决定，监督分类+对比联合。作为真实负选择的半监督先例，**不符合项目无标签预训练约束**，新建边界文档，不作为合规核心。
- NDSCL（Complex & Intelligent Systems2024）：此前main索引C1-179已有摘要，本轮补正式全文机制。分类器使用真实标签训练并产生伪标签，类别数和标签监督进入对比选择/多视图去偏；半监督任务，不能作为本项目合规预训练方法。新建边界文档，不重复计为新论文发现。
这两篇说明，题名中出现debiased/negative selection不代表无监督节点级GCL。不能用它们的监督伪标签策略支持本项目方法。
### 1.4 反向证据：NegAmplify不主张把所有假负清除
补读NegAmplify正式出版摘要/引言，作者指出过度纠结真假负识别有成本；只利用真实负可能降低未见数据鲁棒性，强调数量、质量、种类共同作用。作者论点与其easy/medium/hard池实验相关，但不等于已因果证明假负普遍有益。更新原文档。它是本专项的重要反向研究观点，不能将假负删除作为默认唯一目标。
### 1.5 FD4GCL原文/公式和实现边界修正
同作者中文PDF§2.2–2.6确认两个增强视图各自有专门GCN参数θ、φ及独立投影，不是共享GRACE编码器。属性阈值印刷式α+(0.9−α)t/T与文字“逐渐降低”冲突（α<.9时公式随t增加），保留矛盾。文字称疑似负转正、其他节点负，但可读Eq10–11仍是单身份正InfoNCE，正文指向Eq13的完整目标在可读解析中缺失；不能声称新增正如何进入分母已核。作者无标签预训练声明及其他四图80/10/10划分均记录。更新原文档。
### 1.6 新直接方法线索及任务边界
- LAD Neurocomputing2026摘要/引言：局部样本含属性kNN和一阶邻居，MLE拟合局部分布、生成局部观察，相关局部节点被作为anchor的潜在假负并减弱/加权其负作用。增强与去偏耦合，全文目标/实现未得，部分主文档。
- AD-RGCL ESWA2025摘要/引言：不对称处理不可靠对抗视图，并用weighted debiased negative contrast调节负向分布；官方仓库目前仅README占位，无训练源码，公式/角色边界未得，部分主文档。
- AGCL Neurocomputing2024摘要/引言：扩散关系与局部/全局视角，迭代选择正负节点对；AGCL-Light预选子集。作者SSRN入口仍403，精确损失、负池、真实K及读出未得，单列研究线索。
- PUGCL TCSS2026：正式题录/摘要称anchor相关affinity/estrangement样本和pairwise uncertainty estimator；不能推断实际转正、移除或降权公式，单列线索。
- ECLA IEEE TBDATA2026 online 2026-06-15（作者机构正式记录）：learnable edge weights、结构+属性联合关系、正负双权loss并端到端优化增强/表示；“severely limited label conditions”未说明标签是否进入预训练，故任务适配未知，单列线索。
- DAENS Computers & Electrical Engineering2024摘要/引言：2D特征mask+1D mask+edge drop，强调仅用跨视图负样本质量；主要贡献在增强/负池形成，不是识别假负，作为邻近参照。
- UDGCL（动态时序图）、HCUAN（动态异构图）、CGCEC（图聚类）、NDSCL/GCNSS（半监督）均不直接替代静态同配属性图无标签节点GCL证据。

## 2. 目前可确认的完整学习方式地图

| 学习问题/方式 | 直接或重要方法 | 当前证据与实际职责 |
|---|---|---|
| 负候选先验与分布判别 | PNS、ProGCL、FD4GCL、DGCL-PU | PNS局部正先验+双分布似然比；ProGCL BMM可靠性×困难度；FD4GCL属性/PPR AND（分母未核）；DGCL-PU原图伪簇+PU倾向，标签/真实K边界 |
| anchor依赖的关系不确定性 | AUGCL、Node Similarity、LAD、PUGCL、AD-RGCL、ECLA | AUGCL边界uncertainty降权；Node Similarity独立正负双权；LAD局部分布生成；PUGCL pairwise estimator摘要；AD-RGCL/ECLA双权摘要，后两者未核训练标签与完整目标 |
| 关系重新组织/动态反馈 | GRAPE、IFL、AGCL、CGDS、LocWGCL、PMGCL | GRAPE跨层自表达估计与mask/pos分路；IFL在线额外匹配；AGCL迭代关系选择线索；CGDS预排序课程；LocWGCL局部关系降权后续文献证据；PMGCL BMM正质量但正式全文缺 |
| 困难负程度与退出/限制 | PHASES、ProGCL、AUGCL、AdaS、NegAmplify、GraphRank、HBNM | 渐进屏蔽、软可靠度×难度、边界不确定权、非单调采样+极化、难度多样池、有限排序要求、跨域HBNM；区分语义识别与难度 |
| 负集合多样性/密度 | PNS、B2-Sampling、NegAmplify、GRAIL | PNS的DPP去除剩余负密度偏置；B2/GRAIL仍缺关键目标/实现；NegAmplify强调数量/质量/多样性 |
| 整体负分布去偏 | DCL、HBNM、DGCL-PU、AdaS | DCL全局先验修正，固定logit下不改变负间相对梯度；HBNM可微困难倾斜；DGCL-PU逐候选倾向；AdaS非单调采样+极化/PU |

## 3. 两专项质量复查结论

### 困难负样本专项
已有直接GCL/节点证据覆盖：ProGCL、AUGCL、AdaS、PHASES、NegAmplify、PNS、GRAPE、Hafidi GraphCL、GraphRank（预印本）、NML-GCL，以及PNS/GraphECL/RELGCL等共享资产。还存在ConCur、B2、GRAIL、LocWGCL、PUGCL、DCGCL等原文/关键实现缺口。统一图基准HNM/DCL/HBNM/CNS已纳入。**足以理解主要学习路线并开始具体方法发展，但不能声称论文已穷尽或每个新方法都有完整代码。** 尤其要继续区分高相似难度、真负适合性和实际分母梯度；作者实验表明困难负处理的收益高度依赖目标与图。
### 假负样本专项
已具备足以支持方法发展讨论的多种直接节点GCL机制：PNS分布筛除+DPP、ProGCL软可靠度、FD4GCL属性/结构AND、GDCL聚类硬筛选、DGCL-PU倾向加权、GRAPE自表达估计+mask/pos分路、Node Similarity独立正负权、IFL动态匹配、AUGCL亲和边界不确定权、PMGCL联合正质量（正式目标待核）、PHASES困难屏蔽，以及GraphRank有限比较（预印本）。新近LAD/AD-RGCL/AGCL/PUGCL/ECLA仍有证据缺口；GCNSS/NDSCL属于半监督排除项。**已足以开展开放式方法发展，但不足以声称最新文献已完全覆盖。**
### 关键的整体判断
1. 已经有多种不同的假负学习行为，不应再把研究问题简化成“更准地找假负”：同一估计可移除、转正、软降权、正负双权、延迟使用或只改变有限排斥要求；每种方法实际分母和梯度不同。
2. 假负并非越多清除越好。NegAmplify提出多样性/鲁棒性反向观点；PHASES降低最困难排斥；ProGCL/AUGCL更偏向区分可靠困难负；PNS/DPP还处理剩余负集合密度。要同时考虑有害排斥与真实异类区分能力。
3. 论文任务边界必须严格：PNS是直接无监督节点方法；GCNSS/NDSCL使用真实训练标签；DCL/HBNM是跨领域基础；DAENS/FEBaa是增强/负池邻近；ECLA训练标签未知；动态/异构/聚类论文不能直接当作项目效果证据。
4. 不要因AGCL/AD-RGCL/LAD/PUGCL/ECLA等未得全文而无限阻塞。缺口按未来候选真正相关性定向补证。现有完整机制已足够开始开放方法发展；继续补文献与方法发展可以并行，而不是只能二选一。

## 4. B分支下一步建议与用户决策
原B10-F3的覆盖复查已经完成。建议停止无目标扩充题录，转入**基于成熟完整框架的开放式假负/困难负方法发展**：从PNS、ProGCL、AUGCL、PHASES、GRAPE、Node Similarity、NegAmplify等不同实际学习方式出发，提出多个实质不同的完整GCL学习方式，重点核对其如何保留传统真实节点负、改变关系/比较任务、共同更新编码器及最终冻结H；对照W001/W003/W004项目反例，先做机制匹配和简单替代比较，不立即堆模块或启动训练。H/F中仍未核论文可在某候选确实需要时定向补证。
本轮不替用户决定是否开始方法发展；将此覆盖判断交W005总协调，由用户选择继续B专题补证或与E/F共同整合进入方法发展。仅B分支更新，不改main/E/F/Suitable，无新实验或正式选题。
