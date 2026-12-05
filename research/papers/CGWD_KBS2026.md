# CGWD — Cluster-Guided and Weight-Decorrelated Contrastive Network for Graph Clustering

## Bibliographic information

- **Authors:** Shengxing Bai, Yuhong Zhang, Peng Zhou, Xindong Wu.
- **Venue:** Knowledge-Based Systems 347 (2026), 116322.
- **DOI:** [10.1016/j.knosys.2026.116322](https://doi.org/10.1016/j.knosys.2026.116322).
- **Publisher page:** [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0950705126010488).
- **Author code:** [shengxingbai/CGWD](https://github.com/shengxingbai/CGWD), statically checked at commit \`2a0a3a6f6e05d5a9dcdb4f0cc0b6c84372cf58cb\` (2026-02-14).
- **Evidence:** Publisher abstract and accessible methodology snippets, plus author code \`trainMoptWDnorm.py\`, \`main10times_WDnorm.py\`, \`model.py\`, \`utils.py\`, \`paramData.py\`, and \`kmeans_gpu.py\`, were checked. No code was run. The code snapshot predates the 2026 journal publication.

## 1. Why CGWD matters to F

CGWD is a recent example in which node-level and cluster-level contrastive objectives are explicitly separated by their comparison objects and optimized jointly. It is useful for understanding what changes when the negative objects at the node level are cluster centroids rather than other real nodes.

## 2. Paper-level framework

The paper describes three stages:

1. **Node-similarity-preserving encoding:** construct a kNN feature graph as a complementary view to the original topology, then encode both views.
2. **Dual-level cluster-guided contrast:** use high-confidence pseudo-cluster information to construct node-level and cluster-level contrastive objectives.
3. **Weight decorrelation:** regularize encoder weights toward orthogonality to reduce feature redundancy.

The paper's node-level objective uses:
- same-node representations across the two views as positives;
- centroids from other pseudo-clusters as negatives.

Its cluster-level objective uses:
- the same high-confidence cluster centroid across views as positive;
- different cluster centroids within and across views as negatives.

Thus, the two objectives share the encoder but compare different object types.

## 3. Author-code audit

### 3.1 Views and encoder

- The original graph is used to create smoothed node features.
- A kNN graph is constructed from node attributes, and its Laplacian-smoothed features form the complementary feature view.
- A shared linear encoder is applied to both views, producing normalized node embeddings \(z_1,z_2\).
- The same encoder weight matrix is also used in a weight-decorrelation regularizer.

### 3.2 Node-level loss: node positive, cluster-centroid negatives

In \`utils.py::FL_Loss\`:
- the diagonal of \(z_1 z_2^\top\) provides same-node cross-view positives;
- pseudo-cluster assignments define a mask over centroid candidates;
- centroids from other pseudo-clusters are the negative objects.

The denominator is therefore the same-node positive plus other-cluster centroids, not a pool of all other real node embeddings.

### 3.3 Cluster-level loss

In \`utils.py::CL_Loss\`:
- the same centroid across the two views is positive;
- other centroids in the opposite view and same-view centroid comparisons provide negative terms.

The cluster objective directly changes how group representations are separated, while the node objective uses those group centroids to distinguish node embeddings.

### 3.4 Training schedule in the public code

The public \`trainMoptWDnorm.py\` uses an initial stage (epochs 0–50) with a cross-view similarity-matrix MSE objective toward the identity matrix. After that it intends to introduce the high-confidence centroid-based node and cluster contrastive losses, together with weight decorrelation.

However, the public code has a serious static implementation issue:
- \`kmeans_gpu.kmeans\` returns a node-to-centroid distance matrix;
- \`torch.min(dis, dim=1).values\` therefore produces one confidence/distance value per node;
- \`np.argwhere(high_confidence < threshold)[0]\` selects only the first matching node index, not all high-confidence nodes;
- the following code builds a pseudo-cluster dictionary from that one selected node;
- if fewer than two pseudo-clusters are present, the loop executes \`continue\`, skipping the intended loss/backward/update for that epoch.

This is a code-path defect inferred from static inspection, not a runtime test. The repository commit predates the journal publication, so it does not prove that the final published experiments used this exact code.

## 4. Project-constraint boundaries

### 4.1 True class count

\`paramData.py\` presets \`cluster_num\` by dataset (Cora=7, CiteSeer=6, AMAP=8, BAT=4, EAT=4, UAT=4). These values correspond to the known dataset category counts and determine the K-means/cluster-head dimension. The public implementation therefore does not satisfy the no-real-class-count requirement.

### 4.2 Evaluation

- The code uses true labels in clustering evaluation.
- It updates the best reported ACC/NMI/ARI/F1 across epochs using ACC.
- The method's output is evaluated by clustering metrics; there is no frozen encoder plus linear classifier protocol.
- The public code is not treated as a faithful implementation of the final paper because of the high-confidence index issue and its pre-publication commit date.

### 4.3 Traditional node negatives

CGWD does **not** retain the traditional other-real-node embedding negative pool in its node-level loss. It replaces those negative objects with pseudo-cluster centroids. Its cluster-level loss also compares centroids, not real nodes.

## 5. Relation to F/E/B assets

| Method | Node-level negative objects | Separate group task | Main distinction |
|---|---|---|---|
| **CGWD** | Other pseudo-cluster centroids | Yes, cluster-centroid contrast across views and within view | Node and cluster tasks have distinct anchors/negative objects, but no traditional node negatives |
| **S3-CL (E)** | Other real nodes selected by different DPMM pseudo-prototypes | Node-to-prototype semantic contrast | Retains real node negatives and adds a separate prototype objective |
| **HALO ()** | Other real nodes in the cross-view denominator, weighted by assignment discrepancy | Swapped assignment consistency, not centroid contrast | Cluster relation changes pair weights while retaining node negatives |
| **gCooL (E)** | Other real nodes | Node-to-community objective | Node and group objectives coexist, but original K settings are category-dependent |
| **IGCL-CS (E)** | Community centroids replace node negatives | Community-level competition | Group-level comparison unit replaces the node negative pool |

## 6. Current judgment

CGWD provides a clear recent example of distinct node-level and cluster-level contrastive tasks jointly updating a shared encoder. It helps distinguish:
- node identity positives with centroid negatives;
- centroid identity across views with other-centroid negatives;
- weight decorrelation as a parameter regularizer.

It is not a direct project-compliant method because it uses a category-count-sized cluster head, replaces traditional node negatives with centroids, and evaluates clustering rather than frozen linear classification. The public implementation also has a likely high-confidence selection defect. Its value is as a neighboring method for cluster-aware comparison and a precise counterexample to the assumption that “two-level contrast” necessarily preserves traditional node negatives.
