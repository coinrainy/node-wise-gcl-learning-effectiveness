# E14-M9 第一轮：跨粒度节点—子图—图对象学习

> **当前GCL术语说明（2026-11-29）：** 本报告保留当轮研究记录。涉及节点级跨视图同一实例匹配时，当前统一称“节点实例对比”；“其他真实节点负样本”不表示已知语义异类。多视图、多尺度、多粒度和层次化按具体对象与结构分别理解，统一规则见[GCL术语与研究内容全面复审](W005_E_GCL_TERMINOLOGY_AND_CONTENT_AUDIT_2026-11-29.md)。

日期：2026-11-28  
分支：phase2/w005-e-group-learning  
轮次：第23轮（E14-M9第一轮，部分完成）  
状态：纠正历史重复安排；复用既有GL-GCL/LS-GCL历史研究报告，新增核查CGKS和TKDE injective multi-scale GCL，复用GSC/FOSSIL/STAR/N2N/NCLA/M3SGCL/HPoolGCL等资产。两篇新增论文均仅有摘要级证据。本轮不进入正式方向综合、不构思新方法、不启动训练或选题。

## 1. 本轮范围修正：不重复GSCL/RELGCL

原计划曾建议重新研究GSCL与RELGCL。恢复E14-M1后确认该组已在第14轮深入核查：
- GSCL arXiv v3与RELGCL IJCAI2025正式原文已作版本及机制关系核查；
- 两者核心组织、主要作者和主要同配结果/消融高度重合，不作为两次独立实证；
- Pairwise/Listwise目标、真实成员集合的相对比较及GSCL均匀/PageRank成员采样实验已记录；
- E14-M1明确不另建GSCL主文档，避免重复计数。

本轮因此不重复GSCL/RELGCL。E14-M9转向与hop-shell集合相对排序不同的学习对象：节点、节点诱导子图、池化子图、粗化图视图之间的跨粒度比较任务。

## 2. GL-GCL：复用既有机制研究，不重复建档

**GL-GCL不是本轮新发现，也不是本轮首次研究。** main历史分支已有[GL-GCL机制研究及LS-GCL发展脉络报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/PHASE3_A_GLGCL_MECHANISM_REVIEW_2026-11-26.md)，其中已根据出版社预览核查两层图视图、KNN补结构、PPR子图、三类表示、四种对比对象，并完整补读LS-GCL v1原文及其与GL-GCL的差别。本轮直接复用该报告和E分支[LS-GCL主文档](w005_methods/LS_GCL.md)，不再建立GL-GCL副本。下面仅摘取与本轮跨粒度比较直接相关的内容。

论文：Wen Li, Kairong Li, Kai Yang, *Global Augmentation and Local-aware Multi-view Graph Contrastive Learning*, Physica A 673 (2025), 130685, DOI 10.1016/j.physa.2025.130685。

### 已核机制（历史报告已记录，本轮复用）

出版社摘要/预览和SSRN元数据/摘要确认：
1. 两个图层次：原始图，以及通过图增强生成的global-structure graph；出版社结论片段说明用KNN确保每个节点至少k个邻居。
2. 两个图层次都形成local和global两种观察。
3. local侧：通过节点排名形成语义子图，不局限一阶邻居；目标节点/子图经共享GNN编码得到local target-node embedding；对局部子图节点表示进行average pooling得到subgraph embedding。
4. global侧：使用共享GNN encoder与MLP得到global node embeddings。
5. 作者明确提出四种对比视角：global node-node、local node-node、node-subgraph、subgraph-subgraph。

### 证据边界

ScienceDirect全文及SSRN 16页PDF访问受限，未取得公式/附录/代码。正负对象、四项分母、正样本对应方式、任务权重、增强细节、最终读出、预训练是否用真实标签/类别数、冻结线性评价均未核。没有确认作者官方代码。

### 与已有方法的区别

- GSC/FOSSIL：使用WD/GW/FGWD运输匹配子图成员及内部结构；GL-GCL的预览明确以average pooling形成子图向量，并设置node-subgraph/subgraph-subgraph对比。
- STAR：DeepSets形成集合表示并做set InfoNCE，且有node identity目标、集合表示进入最终读出；GL-GCL的可见框架是平均池化和四个多层次对比任务。
- N2N/NCLA：前者先聚合邻域，后者逐邻居比较；GL-GCL额外明确subgraph-subgraph任务。
- M3SGCL：multi-scale high-order/global subgraph views、online/target Siamese及多路径loss；GL-GCL明确原图/全局增强图两层、local/global两类观察和四个任务。
- CGKS：图金字塔中粗粒度图视图两两对比，不等于GL-GCL的节点—子图与子图—子图任务。

### 项目适配

GL-GCL是直接GCL且报告节点分类/链路预测，但增强是核心构成；真实节点负、无标签/未知类别数和冻结线性读出都未核。它是重要的多对象任务组织参照，不是已确认合规基线。



### 与LS-GCL的既有发展脉络（复用E分支主文档及历史报告）

E分支已有[LS-GCL主文档](w005_methods/LS_GCL.md)，main历史报告也已核查LS-GCL v1：
- LS-GCL以PPR排序为每个中心节点构造top-K语义子图，使用共享GNN得到全图节点表示 \(g_i\)、局部子图中心表示 \(l_i\)、子图成员均值表示 \(s_i\)。
- 三个目标分别比较 \(l_i\) 与 \(s_i\)（L_NS）、\(l_i\) 与 \(g_i\)（L_NG）、\(g_i\) 与 \(s_i\)（L_SG）；同中心对象为正，其他节点/子图对象构成负比较。LS-GCL v1的margin hinge符号与通常最小化方向存在疑点，正式版/代码未核。
- GL-GCL公开预览显示：在原图之外增加KNN构造的global-structure graph；两个图层级都抽取PPR子图；在节点—节点、节点—子图、子图—子图三个关系类型基础上，形成global/local四种对比视角。
- 两篇论文共享作者Kai Yang，且问题叙述与局部/全局多粒度框架高度相关；但作者组合不同，GL-GCL全文未取得，不能确认它是LS-GCL的直接后续版本、代码继承或逐项扩展。可确认的只是公开框架层面的发展联系。
- 这条脉络说明：PPR子图、中心节点—子图均值以及三种节点/子图关系在LS-GCL中已经出现，不能将它们当成GL-GCL或本项目的新机制；GL-GCL公开可见的推进是增加第二图层级及跨图层的四类对象组织，但精确配对和负池仍未知。

详见[历史GL-GCL/LS-GCL机制报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/PHASE3_A_GLGCL_MECHANISM_REVIEW_2026-11-26.md)和[LS-GCL主文档](w005_methods/LS_GCL.md)。

## 3. CGKS：粗化图金字塔之间的跨尺度协同

新增部分核查主文档[CGKS](w005_methods/CGKS.md)。

论文：Yifei Zhang et al., *Contrastive Cross-scale Graph Knowledge Synergy*, KDD 2023, pp.3422–3433, DOI 10.1145/3580305.3599286。

### 已核机制

官方KDD proceedings与作者/学校记录确认：
- 建立由多个coarse-grained graph views组成的graph pyramid；
- 每个图视图由topology-aware graph coarsening layer生成，方法扩展Laplacian Eigenmaps并使用negative sampling；
- 不同coarse-grained graph views之间建立pairwise contrastive loss，联合优化cross-scale knowledge synergy；
- 作者主张该目标促进尺度间知识共享并稳定训练。

### 关键边界

目前只有官方摘要/作者记录，ACM全文403，未定位作者代码。特别要区分：coarsening layer中的negative sampling不等于传统节点级InfoNCE的真实节点负样本池。下游任务是否包括节点分类、节点与粗图的映射、正负分母、冻结读出、类别数依赖及作者消融都未核。

### 与已有方法的区别

- StructComp/IGCL-CS：社区/图粗化改变训练对象；CGKS强调多个粗图视图之间的pairwise cross-scale synergy。
- HPoolGCL：层次池化和跨粒度目标；CGKS以拓扑感知coarsening生成图金字塔。
- Mazi：跨层parent社区表示与节点表示交替更新，但不是GCL；CGKS没有已核node-parent语义目标。
- GL-GCL：明确node-node/node-subgraph/subgraph-subgraph任务；CGKS当前可核证据是coarse-view-to-coarse-view对比。

CGKS是E4跨尺度图视图协同的重要线索，但目前不能归入合规节点级GCL直接证据。

## 4. TKDE 2024：Injective Node Augmentation多粒度学习

新增部分核查主文档[Injective Multi-Scale GCL](w005_methods/Injective_MultiScale_GCL.md)。

Haonan Zhang et al., *Multi-Scale Self-Supervised Graph Contrastive Learning With Injective Node Augmentation*, IEEE TKDE 36(1), 2024, pp.261–274, DOI 10.1109/TKDE.2023.3278463。

IEEE摘要确认：
- 以每个节点及其邻居组成子图，提出理论上injective的可训练node augmentation；
- subgraph-level目标比较augmented与original node views；
- graph-level和node-level目标分别从原图提取global与local contextual information；
- 作者在四个真实数据集上报告node classification结果。

全文、具体公式、负样本、三任务梯度、标签/类别数使用、最终冻结读出和代码均未核。该工作是直接的多粒度节点GCL线索，但目前只能作为摘要级资产。

## 5. 三种跨粒度组织方式的区别

| 方法 | 跨粒度对象 | 主要关系 | 当前证据 |
|---|---|---|---|
| GL-GCL | node、pooled subgraph、global node；原图与增强图两层 | 四个node/node-subgraph/subgraph-subgraph对比任务 | 摘要/预览，完整公式与负池未核 |
| CGKS | graph pyramid中的多个coarse-grained graph views | 任意两粗图视图的pairwise cross-scale contrast | 官方摘要，任务单位和负池未核 |
| TKDE Injective Multi-Scale GCL | augmented node view、node-induced subgraph、原图node/global context | subgraph、node、graph三种粒度目标 | IEEE摘要，完整损失与读出未核 |

它们都被称为multi-scale/multi-granularity，但不是同一种学习方式：
- GL-GCL是多个局部/全局对象之间的对比；
- CGKS是粗化图视图之间的跨尺度知识协同；
- TKDE工作是以injective node augmentation构造子图级观察，并与原图node/graph context共同学习。

不能把它们统称为“多尺度池化”，也不能把CGKS coarsening中的negative sampling当作节点负样本保留的证据。

## 6. 与已有E资产的联系

- **GSC/FOSSIL**：局部子图内部成员的结构/属性匹配与真实节点任务；
- **STAR**：成员集合函数及set contrastive，最终读出也使用集合表示；
- **N2N/NCLA**：邻域先聚合与邻居逐个比较；
- **M3SGCL**：多尺度子图视图、online/target和多路径目标；
- **HPoolGCL/HCL/MTGCL**：层次池化、不同结构层级及树/多跳任务；
- **StructComp/IGCL-CS**：图粗化、社区对象与原图节点表示；
- **GSCL/RELGCL**：已在E14-M1完成的hop-shell成员集合相对排序，本轮不重复。

这组资产说明，跨粒度任务至少涉及成员匹配、集合表示、node-subgraph对比、subgraph-subgraph对比、粗图视图协同和层次池化等不同学习对象。它们的负样本单位、梯度路径和最终读出仍需要逐方法核实。

## 7. 本轮质量判断

**目标部分完成。**
- 纠正了重复研究GSCL/RELGCL的安排，严格复用E14-M1，不重复建档。
- 新增2份部分核查方法主文档：CGKS、TKDE Injective Multi-Scale GCL；GL-GCL复用main历史报告及E分支LS-GCL主文档，不重复建档。
- 形成GL-GCL/LS-GCL、CGKS和TKDE三种跨粒度学习对象组织的实质区分，并与GSC/FOSSIL/STAR/N2N/NCLA/M3SGCL/HPoolGCL等已有资产对照。
- 重要缺口仍在：两篇本轮新增方法（CGKS、TKDE Injective Multi-Scale GCL）都未取得完整损失与负池证据；尚不能判断其是否保留传统真实节点负、是否不依赖真实类别数、是否采用冻结线性读出。GL-GCL的完整机制缺口沿用历史报告，不作为本轮新增方法。
- 没有作者代码运行、复现、训练、正式方向综合或选题。文档数量不代表研究覆盖完成。

## 8. 下一项E14-M9第二轮

继续研究跨粒度对象之间的完整学习方式，不回到GSCL/RELGCL重复阅读，也不重复访问GL-GCL/CGKS/TKDE已确认受限的同一入口。优先：
1. 寻找TKDE Injective Multi-Scale GCL、CGKS的新全文/作者实现来源；GL-GCL仅在出现新可读来源时补核，原有机制继续引用历史报告。重点核对正负对象、负池、损失交互、类别数及冻结读出。
2. 寻找其他完整证据更充分的普通属性图节点级方法，重点关注node-subgraph、subgraph-subgraph、graph-pyramid及节点与群体跨层关系，不能仅因题名含multi-scale就收录。
3. 复用GSC/FOSSIL/STAR/M3SGCL/HPoolGCL/MTGCL/StructComp等文档，比较实际成员是逐个参与、被匹配、被池化，还是作为粗图视图之间的关系对象。
4. 对每种方法单独核查传统真实节点负、无标签/未知类别数、冻结线性分类及作者消融。不能把负采样、腐化样本或粗图负对象当成同一类负样本。
5. 继续开放E1—E5，不因本轮三篇跨粒度方法而将E方向收窄为子图对比或图粗化。

本轮仅更新E分支，不修改main、B、F或Suitable。