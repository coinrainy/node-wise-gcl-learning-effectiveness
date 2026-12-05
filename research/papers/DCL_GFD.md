# DCL-GFD — Dynamic Neighborhood Modeling via Node-Subgraph Contrastive Learning for Graph-Based Fraud Detection

Zhizhi Yu, Chundong Liang, Xinglong Chang, Dongxiao He, Di Jin, Jianguo Wei. AAAI 2025, pp.13115–13123. DOI: [10.1609/aaai.v39i12.33431](https://doi.org/10.1609/aaai.v39i12.33431). [Official AAAI paper page](https://ojs.aaai.org/index.php/AAAI/article/view/33431) · [Full PDF](https://ojs.aaai.org/index.php/AAAI/article/download/33431/35586).

**Evidence status: full paper and core equations/experiments checked; no confirmed author code located in this review.** This is a partially supervised fraud-detection GNN, not an unsupervised node-level GCL method. It is a useful adjacent reference for how a node-subgraph relation can guide member grouping and message aggregation.

## 1. Research problem

Fraud graphs contain a mixture of homophily and heterophily and are highly class-imbalanced. Fraud nodes may camouflage themselves among benign nodes, so ordinary message passing can wash out rare abnormal signals.

DCL-GFD uses a node-subgraph comparison to estimate whether a target node is benign-like or fraud-like. This estimate then determines how each neighbor contributes to the target node representation.

## 2. Full learning framework

### 2.1 RWR subgraph and target-node anonymization

For each target node \(v_i\), sample a k-step local subgraph using random walk with restart (RWR). The target node's feature is set to zero inside the sampled subgraph so the subgraph representation is not trivially dominated by the target's own feature.

A GCN encodes the subgraph members. Average pooling forms the subgraph representation:
\[
s_i=\frac{1}{|\mathcal{S}_i|}\sum_{v_j\in \mathcal{S}_i} h_j.
\]

A separate feed-forward network maps the target node's original feature to a target embedding \(t_i\). The cosine similarity
\[
\alpha_i=\operatorname{sim}(t_i,s_i)
\]
is treated as a node abnormality signal: higher similarity indicates more benign-like behavior; lower similarity indicates greater fraud tendency.

This is not a generic learned membership probability. It is a task-specific feature-consistency score under the fraud-detection assumption.

### 2.2 Label-aware node-subgraph contrastive objective

The authors use partially observed benign/fraud node labels to guide the similarity score. Let \(V_b\) and \(V_f\) denote labeled benign and fraud nodes. The paper's objective is:
\[
L_{\mathrm{CL}}=-\log
\frac{\frac{1}{|V_b|}\sum_{v_i\in V_b}e^{\alpha_i}}
{\frac{1}{|V_f|}\sum_{v_j\in V_f}e^{\alpha_j}}.
\]

This encourages higher target-subgraph similarity for labeled benign nodes than for labeled fraud nodes.

**Important:** this is not a standard node-level InfoNCE denominator over all other real nodes. The comparison groups are constructed from partially observed fraud/benign labels. The objective is therefore supervised/partially supervised and does not meet the project's no-label pretraining constraint.

### 2.3 Abnormality-guided dynamic neighborhood grouping

The node-subgraph similarity is then converted into a benign tendency:
\[
\hat{\alpha}_j=(1+\alpha_j)/2.
\]

For each target node \(v_i\), its neighbors are aggregated through two different learned transformations:
- benign-like message: weight each neighbor by \(\hat{\alpha}_j\), then transform with \(W_{\mathrm{be}}\);
- fraud-like message: weight each neighbor by \(1-\hat{\alpha}_j\), then transform with \(W_{\mathrm{fr}}\).

The two messages are combined and concatenated with the target node's ego representation. Thus the target node retains its own information while receiving neighbor information through two distinct channels.

This is the most important cross-component relationship in DCL-GFD:
**node-subgraph comparison → neighbor abnormality score → two-way member grouping → target-node representation.**

The subgraph comparison is not merely an auxiliary loss; its output changes how the neighbors participate in message passing.

### 2.4 Joint objective and prediction

The final objective is:
\[
L=L_{\mathrm{FD}}+\lambda L_{\mathrm{CL}},
\]
where \(L_{\mathrm{FD}}\) is weighted binary cross-entropy over labeled nodes and \(L_{\mathrm{CL}}\) is the label-aware node-subgraph objective.

The final node representation is fed to an MLP and sigmoid to predict fraud probability.

## 3. Author experiments

The paper evaluates Weibo, Amazon, YelpChi and T-Finance fraud graphs. It uses a 4:2:4 train/validation/test split and five runs, reporting AUC and Macro-F1.

The paper reports that DCL-GFD is best on three of four datasets and second on T-Finance. It reports AUC improvements over the best baseline of 2.03% on Weibo, 0.07% on Amazon and 0.28% on YelpChi; Macro-F1 improvements of 2.62%, 0.73% and 0.95% on those datasets.

These are author-reported fraud-detection results under partial supervision, not unsupervised frozen node classification results.

## 4. Relation to W005-E assets

| Method | Node-subgraph relation role | Difference from DCL-GFD |
|---|---|---|
| LS-GCL / GL-GCL | Node and pooled semantic subgraph embeddings enter multi-level contrastive objectives | DCL-GFD uses node-subgraph similarity as a task-specific abnormality score, then feeds it into neighbor aggregation |
| SAMCL | Node-subgraph contrast plus inter-view EMD alignment of two sampled subgraphs and reconstruction | DCL-GFD has no subgraph-subgraph transport objective; its key effect is abnormality-guided two-channel message passing |
| N2N / NCLA | Neighborhood aggregation or independent neighbor comparisons | DCL-GFD first estimates each neighbor's benign/fraud tendency from its own subgraph, then groups messages by that score |
| GCLPS | k-hop subgraph kernels score node-node positive relationships | DCL-GFD scores a node against its own subgraph and uses the score to change the node's subsequent neighborhood learning |
| FOSSIL / GSC | Transport-based matching of subgraph member sets | DCL-GFD uses a simple mean-pooled subgraph representation; no optimal transport |

## 5. Project fit and independent assessment

DCL-GFD is not a direct candidate for the project's final method:
- it explicitly uses partially observed fraud/benign labels in both the node-subgraph contrastive objective and the supervised detection loss;
- it is designed for fraud graphs with homophily-heterophily mixture and severe class imbalance;
- its evaluation is supervised fraud detection, not frozen linear classification;
- it does not preserve the traditional real-node InfoNCE negative pool.

Its value as an adjacent method is different: it demonstrates that a node-subgraph relationship can be used to estimate the role of each neighbor, and that this estimate can directly determine how different neighbor groups contribute to a target node representation.

This is more than simply adding a node-subgraph contrastive loss. It couples a node-level relation estimate with the actual formation of the target representation. The label dependency is a hard boundary, but the complete learning organization is useful for understanding the possible roles of node-subgraph relations.

No author code was located or run in this review.