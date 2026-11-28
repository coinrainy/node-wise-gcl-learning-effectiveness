# E14-M9 第二轮：子图对齐与子图核引导的节点关系学习

> **当前GCL术语说明（2026-11-29）：** 本报告保留当轮研究记录。涉及节点级跨视图同一实例匹配时，当前统一称“节点实例对比”；“其他真实节点负样本”不表示已知语义异类。多视图、多尺度、多粒度和层次化按具体对象与结构分别理解，统一规则见[GCL术语与研究内容全面复审](W005_E_GCL_TERMINOLOGY_AND_CONTENT_AUDIT_2026-11-29.md)。

日期：2026-11-28  
分支：phase2/w005-e-group-learning  
轮次：第24轮（E14-M9第二轮，部分完成）  
状态：深入研究SAMCL的节点—子图/子图—子图组织及论文关联代码；补核GCLPS出版社摘要/方法片段，形成与SAMCL不同的子图核引导节点正样本方法。复用GSC/FOSSIL/STAR/NCLA/N2N/SPGCL等资产。本轮不进入正式方向综合、不构思新方法、不启动训练或选题。

## 1. 本轮研究目标

继续M9跨粒度对象学习，不重复GSCL/RELGCL、GL-GCL或E14-M9第一轮。重点区分：
- 一个节点与自己的局部子图表示如何共同学习；
- 两个不同成员集合如何在成员不对齐时建立整体比较；
- 子图结构/特征信息也可能只用于判断节点对是否适合成为正样本，而不形成独立子图任务。

## 2. SAMCL：节点—子图与非对齐子图—子图比较

新增[SAMCL主文档](w005_methods/SAMCL.md)。

论文：Jingtao Hu et al., *SAMCL: Subgraph-Aligned Multi-View Contrastive Learning for Graph Anomaly Detection*, IEEE TNNLS 36(1), 2025, 1664–1676, DOI 10.1109/TNNLS.2023.3323274。论文摘要指向[代码仓库](https://github.com/hujingtao/SAMCL)，其原始仓库为[wangsiwei2010/SAMCL](https://github.com/wangsiwei2010/SAMCL)。

### 2.1 论文摘要确认的三部分

- **Inter-view subgraph-aligned contrastive module**：为同一target node采样不同邻域子图；针对不同大小/不同节点索引导致的nonalignment，使用考虑节点表示分布和拓扑信息的EMD相似度对齐。
- **Intra-view node-subgraph contrastive module**：每个视图内比较目标节点与其局部子图。
- **Node reconstruction**：从masked subgraph恢复目标节点，测量局部变化。
- 三部分共同形成节点异常分数；作者报告GAD基准上最高6.36%的ACM提升。

### 2.2 代码静态核查

固定检查论文链接仓库main代码；仓库最后推送时间为2022-12-22，早于2025最终期刊版。没有运行。

- 两个视图的子图可用1-hop/1-hop、1-hop+2-hop或RWR生成；默认1+2。每个目标节点的两个子图大小可不同，邻居不足时允许重复采样。
- 共享GCN分别编码两个视图。每个子图插入mask token和目标节点位置。
- Intra-view CoLa-style目标：average readout（默认）聚合子图成员，和目标节点embedding做bilinear正判别；其他batch中目标节点对应的子图摘要通过循环置换构造负判别。
- Inter-view目标：Sinkhorn/EMD对齐同一target node的两个子图成员分布。运输边缘由成员与target node的相似度决定；原图最短路距离通过sigmoid因子调整成本矩阵。
- Reconstruction decoder根据被mask目标以外的子图成员embedding恢复目标原始特征。
- 总损失是reconstruction、inter-view subgraph alignment、intra-view node-subgraph三项加权和；同一GCN由三项共同更新。
- 代码中transport plan在torch.no_grad()下计算，梯度只经过固定transport plan下的cost/similarity；inter-view负分数被detach转成NumPy后再组成分母，负分数不向encoder回传梯度。代码还按相似度升序取前K负项，按其返回分数含义看可能选到容易负样本；这些是静态实现行为，不直接等同论文公式。
- 代码的最终输出不是冻结节点表示分类，而是结合CoLa判别、重构误差和OT相似度形成异常分数。

### 2.3 项目适配边界

SAMCL是GAD任务，重构是核心目标，负对象为batch subgraph summaries/mismatched subgraphs，而非完整真实节点负池；不采用冻结线性节点分类。它只能作为跨粒度学习机制邻近参考，不能计为项目直接合规方法。

## 3. GCLPS：子图核只用于节点正样本关系筛选

新增[GCLPS主文档](w005_methods/GCLPS.md)。

论文：Bowen Mao et al., *Semantic Enhancement in Graph Contrastive Learning by Combining Topology and Features*, Applied Soft Computing 2026, Article 114773, DOI 10.1016/j.asoc.2026.114773。

### 3.1 出版社摘要/方法片段确认

- 两个增强视图通过共享GNN编码。
- **Topology positives**：原图每个节点的一阶邻居作为正样本。
- **Feature positives**：抽取两个增强视图中节点的k-hop子图，用k-hop邻域特征聚合结合节点特征与结构，再用subgraph-level graph kernels表示/比较节点；相似度超过阈值的节点对成为正样本。
- **Final positive set**：拓扑正样本集合与特征正样本集合取交集。
- **Negatives**：出版社片段明确剩余节点对被视为两个视图中的负样本，进入contrastive loss。
- 六个数据集为Cora、CiteSeer、PubMed、Computers、Photo、Coauthor-CS。

### 3.2 关键定位

GCLPS虽然使用k-hop subgraph kernel，但其学习对象仍然是node-node pair：子图核只负责评价两个节点是否形成正样本关系，没有形成独立的node-subgraph或subgraph-subgraph contrastive task。

### 3.3 证据边界

ScienceDirect全文访问403；当前未获得精确kernel公式、阈值选取、负分母归一化、预训练类数使用、冻结线性评价、完整消融或作者代码。它是比SAMCL更接近本项目的直接节点级GCL候选，但目前只能部分核查。

## 4. 两种“使用子图”的方式不能混淆

| 方法 | 子图实际作用 | 对比对象 | 任务边界 |
|---|---|---|---|
| SAMCL | 子图本身作为成员分布参与OT对齐；池化表示参与节点—子图判别 | node-subgraph、subgraph-subgraph | 图异常检测，另含重构 |
| GCLPS | 子图核/邻域聚合为节点对打分，筛选节点正样本 | node-node | 普通属性图GCL候选，负池明确但完整分母/读出待核 |
| GL-GCL/LS-GCL | 子图均值表示进入node-subgraph及跨粒度目标 | node-node、node-subgraph、subgraph-subgraph | 现有完整公式/负池仍有缺口，GL-GCL复用历史报告 |
| GSC/FOSSIL | 通过WD/GW/FGWD运输匹配子图成员和内部关系 | subgraph pair/member transport；FOSSIL另保留node objective | 子图匹配任务与节点目标的协同 |
| STAR | DeepSets将成员聚合成set representation并做set InfoNCE | node identity、set-set | 集合表示进入最终读出，少样本评价边界 |

本轮新增的认识不是“子图也可以对比”，而是：子图可以承担完全不同的角色——直接作为比较对象、提供集合表示、进行成员分布对齐，或者仅作为节点对相似度的计算依据。

## 5. 补充边界：ArieL的graph-level不等于单图内的subgraph-level

ArieL（ACM TKDD 2023/2024）全文可读。其graph-level扩展把一个batch中的多个独立图合并成block-diagonal graph，并将每个图实例视为node-level框架中的super-node；图级正样本是同一图的两个增强视图，负样本是batch中其他图实例。它不是单张图中一个节点的局部子图或社区对象。ArieL同时有node-level真实节点InfoNCE、graph-level图实例InfoNCE、对抗视图和information regularization；主创新偏对抗增强，不作为本轮核心资产。这个边界说明“graph-level”必须先明确图实例单位，不能自动等同节点—全局图summary或子图—子图关系。

## 6. 本轮独立判断

1. **SAMCL提供了真实的非对齐子图—子图比较机制**，但其GAD任务、子图负池和重构目标限制了直接迁移。
2. **GCLPS把子图结构转化为node-pair正样本判断**，更接近普通节点级GCL；其拓扑与特征集合取交集，可能比单独采用邻居或属性相似更保守，但是否改善冻结线性分类仍需完整实验和消融证据。
3. 子图作为对比对象与子图作为关系评分器是两种不同学习组织，不能仅凭“subgraph-level kernel/contrastive”归为同类。
4. 当前M9研究已经扩展出集合相对排序（GSCL/RELGCL，历史已核）、node-subgraph/subgraph-subgraph多目标（LS-GCL/GL-GCL，历史已核）、粗图视图间协同（CGKS，摘要级）、非对齐子图OT（SAMCL，GAD邻近）和子图核引导node-node正样本（GCLPS，摘要/方法片段级）。
5. 仍缺直接证据回答：在普通同配属性图节点级GCL中，显式node-subgraph/subgraph-subgraph任务是否能在保留传统真实节点负的同时改善冻结线性分类。现有邻近工作不能证明该收益。

## 7. 质量与下一项

本轮目标部分完成：
- 新增2份方法主文档：SAMCL、GCLPS；
- SAMCL论文摘要与论文链接代码静态核查，未运行；GCLPS出版社摘要/方法片段核查，全文和代码未得；
- 复用GL-GCL历史报告、LS-GCL、GSC/FOSSIL/STAR/N2N/NCLA/SPGCL等资产；
- 无训练、无复现、无正式综合或选题。

下一轮继续E14-M9第三轮：
1. 优先补充GCLPS全文/代码新来源，核实其正样本交集、对比损失分母中的负样本项、类数、读出和消融；没有新来源不重复访问ScienceDirect 403。
2. 继续寻找普通属性图节点级GCL中真实node-subgraph/subgraph-subgraph任务，并区分其负对象是节点、子图还是图实例。
3. 对SAMCL仅保留EMD非对齐成员对齐、target-conditioned marginals等机制参考，不迁移异常检测、重构或其代码问题。
4. 可进一步核查ArieL等图实例级目标作为边界参照，但不将多图graph-level任务混同单图群体学习。
5. E1—E5继续开放，不进入正式方向综合；若新方法证据仍仅摘要级，明确记录而不把摘要扩写成已核全文。

本轮只更新E分支，不修改main、B、F或Suitable。