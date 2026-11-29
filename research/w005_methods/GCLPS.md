# GCLPS — Semantic Enhancement in Graph Contrastive Learning by Combining Topology and Features

Bowen Mao, Wenjun Wang, Wei Yu, Qiang Tian, Wenkai Wang, Jiye Liu, Han Bao, Nannan Wu. *Applied Soft Computing* 2026, Article 114773. DOI: [10.1016/j.asoc.2026.114773](https://doi.org/10.1016/j.asoc.2026.114773). [ScienceDirect abstract and method preview](https://www.sciencedirect.com/science/article/abs/pii/S1568494626002218).

**Evidence status: official abstract and publisher method snippet checked; full paper/author code not obtained.** The main positive-pair construction is visible, but exact formulas, loss denominator, hyperparameter protocol, ablations and frozen readout remain unverified.

## 1. Research problem

GCLPS argues that the usual rule—same node across two augmented views is positive, different nodes are negative—can create semantic drift:
- a node's two augmented representations may no longer be authentic positives;
- different nodes can have similar semantics but are treated as negatives.

The paper proposes Semantic-Aware Graph Contrastive Learning with Positive Sampling, using both topology and feature information to mine additional node-node positive pairs.

## 2. Positive-pair construction confirmed by the publisher preview

The publisher's abstract and method snippet describe two steps: graph augmentation and positive sampling. Two augmented graph views are encoded by a shared GNN.

### 2.1 Topology-based positive set

For each node, its one-hop neighbors in the original graph are selected as additional positive pairs. This is a structural local-dependence prior, not a learned community assignment.

### 2.2 Feature-based positive set

For nodes in the augmented views:
- extract each node's k-hop subgraph;
- use k-hop neighborhood feature aggregation to combine node features and structure;
- represent nodes using subgraph-level graph kernels;
- compute pairwise similarity and select pairs above a threshold.

The subgraph/kernel representation is used to score node-node relationships. The preview does not describe a separate subgraph embedding contrastive objective.

### 2.3 Intersection and negatives

The final positive-pair set is the intersection of topology-based and feature-based positive sets. The publisher preview explicitly states that the remaining node pairs in the two views are treated as negatives and used to calculate the contrastive loss.

Thus GCLPS is a multi-positive node-node contrastive method whose positive-pair decision uses a subgraph-level feature/structure representation. It is not a node-subgraph or subgraph-subgraph contrastive objective.

## 3. Author-reported evaluation

The publisher reports six benchmark datasets:
- citation networks: Cora, CiteSeer, PubMed;
- product co-purchase networks: Amazon Computers, Amazon Photo;
- co-authorship network: Coauthor-CS.

The publisher abstract reports improvements over most state-of-the-art baselines on downstream graph tasks. The full task list, numerical results, ablations, train/validation/test protocol and linear-probe details were not available in the accessible preview.

## 4. Relation to existing W005-E/B assets

- **SPGCL:** both alter the positive set while retaining other real node pairs as negatives in the described objective. SPGCL samples original edges using low-energy feature similarity; GCLPS intersects original one-hop topology candidates with feature-similar pairs scored by k-hop subgraph kernels.
- **GPS:** selects positive counterparts using multiple node-level similarity indicators (centrality, topology distance, neighborhood overlap and semantic distance); GCLPS uses an explicit intersection of a one-hop topology candidate set and a subgraph-kernel feature set.
- **HEATS:** constructs a global self-expressive block affinity and optimizes it jointly with contrastive learning; GCLPS uses a pairwise positive set from two evidence sources.
- **FCGL:** uses fuzzy community membership overlap to continuously weight node relationships; GCLPS selects discrete positive pairs.
- **SAMCL:** uses EMD to align two subgraph distributions and has a separate node-subgraph objective; GCLPS uses k-hop subgraph kernels only to decide which node pairs become positives.

## 5. Project fit and evidence limits

GCLPS is a direct ordinary attributed-graph node GCL candidate and its publisher preview explicitly states that the remaining node pairs are negatives. This is closer to the project's traditional real-node negative requirement than SAMCL.

Still unverified:
- exact loss denominator and whether every remaining real node is included symmetrically in both anchor directions;
- whether true labels or class counts enter any pretraining or model-selection step;
- the exact graph-kernel definition and whether its similarity is normalized;
- the exact augmentation and threshold selection protocol;
- final frozen node representation and linear evaluation;
- author code and implementation fidelity.

**Current judgement:** GCLPS is a high-priority direct method for E1/E2 and B cross-reference because it couples a topology-defined positive set with a feature/structure-derived subgraph-kernel positive set, then uses their intersection. It should not be misclassified as a subgraph-level contrastive objective merely because it uses k-hop subgraph kernels.

No code was run or experiment reproduced in this review.

## R3-6前序关系与prior-art补充（2026-11-30）

### 作者引用的主要前序

出版社索引可读的Introduction确认，作者主要讨论：
- GCA、JOAO：图视图增强策略，主要改变观察构造；
- GDCL：伪簇筛选负样本；
- NCLA：利用邻居节点作为额外正样本；
- GIB local-dependence assumption：局部条件独立建模背景。

其中NCLA是最接近的节点正关系前序。GCLPS进一步要求候选节点对同时满足原图一跳拓扑关系和k-hop子图图核相似条件，再取交集形成正关系。该关系是**作者明确的问题递进/筛选细化**，不等于完整算法或代码直接继承。

### 重要概念边界

GIB的local-dependence assumption是条件独立假设，并不等于“一个节点与其邻居通常属于相同语义类别”的保证。它可以作为局部建模背景，不能证明所有一跳邻居都适合作为正样本。GCLPS的拓扑与特征相似交集是一个无标签关系筛选代理，不是真实语义标签。

### 早期公开专利线索

发现公开专利 **CN119202713A《基于语义感知进行正样本采样的引文网络分类方法及系统》**：
- 申请/优先权日期：2024-09-03；
- 公开日期：2024-12-27；
- 早于GCLPS可访问的2025-06-14预印本；
- 专利描述与GCLPS在原图一跳拓扑候选、k-hop子图图核特征/结构相似度、正关系交集以及其余节点对负关系方面高度相似。

当前可见专利发明人/申请主体与GCLPS论文作者名单不同；没有证据证明双方存在直接关系或论文作者受其影响。专利中对逐节点阈值的描述比出版社索引可见的论文方法概述更具体，尚不能逐式确认两者完全相同。因此仅将其标记为**高度相似的早期公开技术方案/潜在prior-art线索**，不推断抄袭，不作法律新颖性或侵权结论。该专利不是论文，不计入202篇身份台账。

### 当前贡献判断

在NCLA前序下，GCLPS“拓扑一跳与特征子图核相似交集”的方法设计有明确的问题递进；但由于存在早期公开专利的高度相似技术流程，不能仅凭论文发表时间把该组合视为独立首创。需取得论文完整公式、专利权利要求和可核实现后再判断精确差异。作者代码、完整损失分母和冻结读出仍未取得。

来源：[CN119202713A](https://patents.google.com/patent/CN119202713A/zh)、[GCLPS出版社索引](https://www.sciencedirect.com/)、[GCLPS单篇资产](GCLPS.md)。

## R3-6 R6与WLGCL的近邻方法补充（2026-11-30）

WLGCL（TMLR 2026）是GCLPS在“特征关系与结构关系共同定义正样本”方面的重要近邻，不能只比较GCLPS与NCLA而忽略它。

两者共同点：都将两种来源的节点关系取交集形成正关系，而不是只依赖一种相似度。

实际差异：
- GCLPS用原图一跳拓扑候选，与k-hop子图图核得到的特征/结构相似候选求交；其余节点对作为负关系。
- WLGCL论文层面保留原图一跳邻居集合P_v，并将特征相似与WL结构相似的交集P_inter=F∩S加入扩展正关系P_extend=P_v∪P_inter；F△S作为困难负来源，再使用MoCHi式插值。注意这只是论文可读稿的目标定义：当前官方代码默认没有把P_v或P_inter加入正样本mask，详见WLGCL单篇方法文档。

因此，WLGCL不是GCLPS的简单版本升级：它更换结构关系来源，并增加显式不一致候选和MoCHi困难负样本组织。但两者在“特征关系与结构关系取交集定义正样本”这一核心设计上高度接近。GCLPS的可访问预印本/正式在线时间早于WLGCL正式TMLR发表；WLGCL匿名稿可读Related Work未发现GCLPS条目。当前标记为较早近邻方法/未确认影响关系，不推断直接继承或抄袭；WLGCL最终TMLR版引用列表仍需核对。

## R3-6 R6补充：与WLGCL的正样本组织关系（2026-11-30）

WLGCL（TMLR 2026）是GCLPS在“特征关系与结构关系共同定义正样本”方面的重要近邻。

- GCLPS的正关系是原图一跳拓扑候选与k-hop子图图核特征/结构相似候选的交集；其余节点对作为负关系。
- WLGCL的论文正关系是原图一跳邻居集合与feature/WL结构相似交集的并集；feature与WL相似集合的对称差另作为hard-negative来源，并加入MoCHi插值。
- 因此两者共享“多个关系来源共同组织正样本”的思想，但集合定义不同：GCLPS要求拓扑与子图核相似同时成立；WLGCL保留全部一跳邻居，并额外加入feature/WL交集。
- WLGCL匿名稿可读Related Work未发现GCLPS条目；GCLPS公开时间早于WLGCL正式发表。当前只能标记为较早近邻方法/未确认影响关系，不推断直接继承或抄袭。
- 另需注意WLGCL当前作者代码默认没有把论文定义的P_v和P_inter加入正样本mask，详见WLGCL单篇方法资产；不能将其作者结果直接当作这类正样本交集机制的实现证据。


### R3-6 R6补充：WLGCL论文集合定义修正

对照WLGCL可读匿名稿，论文扩展正集合是原图一跳邻居集合P_v与特征/WL交集P_inter=F∩S的并集，而不是只保留F∩S。前文“特征关系与结构关系取交集定义正样本”是对P_inter内部构造的概括，不能替代完整P_extend定义。

此外，当前WLGCL官方代码默认没有把P_v或P_inter加入pos_mask：P_v没有在训练loss路径构造，P_inter虽计算为extra_pos但默认topN_pos=None而未使用。故论文层面的集合关系与代码实际训练必须分开，不以作者代码证明该扩展正集合已被实现。

## R3-6 R7补充：CN119202713A专利公开流程对照（2026-11-30）

对专利公开文本进一步按技术步骤梳理后，可确认其与GCLPS论文公开描述在以下流程上高度相似：
1. 对原始图构造两份图观察；
2. 根据原图一跳邻居关系形成拓扑正候选；
3. 为节点提取k-hop子图，并用图核计算跨视图子图相似度；
4. 根据相似度阈值形成特征/结构正候选；
5. 将拓扑候选与子图核相似候选取交集作为正关系；
6. 其余节点对作为负关系，进行对比预训练。

专利进一步明确描述逐节点阈值与同节点跨视图相似度的关系；GCLPS出版社索引可读内容只显示阈值筛选，完整公式未取得，故不能确认两者阈值规则逐式相同。专利还包含面向引文网络的具体特征与下游分类步骤，不能把整个专利方案与GCLPS论文视为完全相同。

当前判断：**技术流程层面高度相似已确认；公式、阈值、权利要求覆盖及两者关系仍未确认。** 专利发明人/申请主体与论文作者名单不同；没有证据证明影响、合作或抄袭。该比较仅用于研究贡献和公开先例梳理，不构成法律新颖性/侵权判断。
