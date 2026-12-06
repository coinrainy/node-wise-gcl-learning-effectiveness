# MSCH — Multi-scale Contrastive Learning with Cluster-aware Hard Sample Mining for Attributed Graph Clustering

## Bibliographic information

- **Authors:** Lijuan Zhou, Mengqi Wu, Xinhang Xu, Xinran Li, Changyong Niu, Bin Wu.
- **Venue:** Applied Soft Computing 193 (2026), 114758.
- **DOI:** [10.1016/j.asoc.2026.114758](https://doi.org/10.1016/j.asoc.2026.114758).
- **Publisher page:** [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S1568494626002061).
- **Author homepage:** [Bin Wu's publication list](https://wubinzzu.github.io/).
- **Evidence:** Publisher abstract, highlights, introduction and method overview snippets are accessible. The publisher full page/PDF returns 403 in this review; no verified author code repository was located. Full equations, exact denominators, K selection and final readout remain unverified.

## 1. Why MSCH is relevant

MSCH is a 2026 attributed-graph clustering method that combines graph-to-node and node-to-node contrastive tasks, cluster-guided sample selection, and a staged training schedule. It is a useful neighboring method for studying how graph-to-node and node-to-node objectives can be organized with cluster-guided sample selection, but the accessible evidence is incomplete.

## 2. Confirmed paper-level organization

The publisher's abstract, highlights and introduction confirm:
- neighborhood information aggregation using stacked Laplacian filters;
- a graph-to-node contrast module comparing local node and global graph representations;
- a self-supervised clustering module that generates high-confidence pseudo-cluster information;
- a node-to-node contrast module;
- high-confidence pseudo-cluster information guiding positive and negative sample selection;
- a sample-weight regulation function that increases the contribution of hard pairs and reduces the contribution of easy pairs.

The paper describes graph-to-node and node-to-node as complementary local/global and node/node learning tasks. It does not merely concatenate multiple propagation depths and apply one unchanged node identity loss.

### 2.1 Staged task organization

The introduction explicitly states that MSCH first trains with graph-to-node contrast alone, then adds node-to-node contrast and self-supervised clustering. The stated motivation is to reduce the effect of inaccurate early pseudo-labels on positive/negative sample construction.

This is an actual change in which learning objectives participate over training time:
- early stage: graph-to-node contrast;
- later stage: graph-to-node plus node-to-node contrast and self-supervised clustering.

The exact epoch/trigger rule, loss weights and whether the schedule is fixed or adaptive were not available in the accessible text.

### 2.2 Negative objects and sample selection

The publisher highlights state that different cluster centers are selected as negative samples. The abstract says high-confidence cluster pseudo-labels guide positive/negative sample construction and that cluster difficulty regulates pair weights.

However, the accessible source does not establish:
- whether the node-to-node objective's denominator retains all other real node embeddings;
- whether cluster-centroid negatives are used in graph-to-node, node-to-node, or both;
- the precise anchor and positive objects in graph-to-node contrast;
- whether the high-confidence cluster count uses true class count;
- how pseudo-labels are initialized and updated.

These details remain unknown and must not be inferred from the phrase “graph-to-node”.

## 3. Author-reported evaluation

The publisher reports six attributed-graph datasets and an average ACC gain of 1.2% over the best existing method. The task is attributed graph clustering. This is an author-reported clustering result, not evidence of frozen node classification improvement.

## 4. Relation to related methods

- [MHGC](MHGC_IPM2025.md): node-node, node-subgraph and subgraph-subgraph tasks are jointly used; the author code uses true class count. MSCH instead emphasizes graph-to-node and node-to-node tasks, cluster-guided hard-pair selection and staged activation.
- [S3-CL](S3_CL.md): node identity contrast and node-to-prototype semantic contrast are jointly optimized; MSCH's accessible text does not yet establish a node-to-prototype contrastive objective.
- [HALO](HALO_IJAR2026.md): cluster assignment discrepancy modulates node-pair weights while retaining real node negatives in the code; MSCH's exact negative pool remains unknown.
- [DiGCL](DiGCL.md): changes the view/task difficulty over time while keeping the same node identity objective; MSCH changes which distinct objectives are active over time.

## 5. Project boundary and current judgment

MSCH is a valuable partial-evidence example of local/global task organization and staged task participation. It is not yet a confirmed project-compliant method:
- exact traditional real-node negative pool is unknown;
- K selection and no-real-class-count compliance are unknown;
- frozen linear node classification is not confirmed;
- complete method equations and author code were not obtained.

Retain MSCH as a partial evidence asset. Revisit only if a new accessible full text, supplement or verified author implementation becomes available; do not repeatedly retry the inaccessible publisher page.


## 2026-12-07 补充：出版社可检索方法章节片段

本次定向检索获得出版社页面中比此前摘要更完整的引言与方法章节片段，补充确认：

- MSCH 的高置信伪标签来自节点表示与聚类中心的相似度，并通过阈值确定；它们用于指导正、负样本选择。
- 随后使用样本权重调节函数，根据聚类难度提高困难样本权重、降低容易样本权重。
- MSCH 包含 graph-to-node 与 node-to-node 两种对比任务，分别承担全局图表示与局部节点表示学习。
- 训练组织不是从一开始同时启用所有任务：早期先训练 graph-to-node 对比；后期再加入 node-to-node 对比和自监督聚类。作者明确将此设计解释为降低早期不可靠伪标签对正负样本构造的影响。
- 作者还使用堆叠 Laplacian filter 聚合邻域节点特征；不同聚类中心作为负向对象的具体使用位置，仍需完整公式确认。

**证据边界：** 以上来自出版社可检索的引言和方法章节片段，不是完整论文逐式核查；负样本分母是否保留全部真实节点、伪簇数如何确定、各损失准确公式、冻结节点线性分类读出及作者代码仍未核实。MSCH的主要任务是属性图聚类，不将其作者聚类结果当作本项目冻结分类证据。

**对当前研究的影响：** MSCH进一步说明，cluster-aware hard sample mining 已经与高置信伪簇、难度权重和多粒度任务结合。当前候选不能以“在每个群体中找困难负样本”作为充分贡献。更需要说明：固定无标签结构社区作为候选组织单位，如何通过集合级负向分数改变真实节点共同参与比较的方式；同时必须证明它没有把社区伪装成类别标签，也没有放大同配图中的假负样本。
