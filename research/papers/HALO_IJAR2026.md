# HALO — Hardness-Aware Bilevel-Inspired Contrastive Graph Clustering

## Bibliographic information

- **Authors:** Yuchen Zhu, Kuang Zhou, Haishan Ye, Guang Dai, Ivor W. Tsang.
- **Venue:** International Journal of Approximate Reasoning 193 (2026), 109657.
- **DOI:** [10.1016/j.ijar.2026.109657](https://doi.org/10.1016/j.ijar.2026.109657).
- **Publisher page:** [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0888613X26000332).
- **Author code:** [H1nkik/HALO](https://github.com/H1nkik/HALO), statically checked at commit \`dc73ac0f40fdeef86979787a2504986eca1ff907\` (2026-03-08).
- **Evidence:** Publisher abstract/highlights and author code \`main.py\`, \`train.py\`, \`GAE.py\`, \`opt.py\`, and \`utils.py\` were checked. No code was run. The code commit predates the journal publication; paper and code must remain separate evidence sources.

## 1. Methodological relevance

HALO is useful because it does not simply append a cluster-centroid contrastive loss to node InfoNCE. It uses cluster assignment relations to modify the contribution of individual node pairs in an instance-level contrastive objective, while also training the cluster assignments through a swapped-prediction objective.

This gives a concrete example of **group information changing how the existing node comparison task is performed**, rather than replacing node negatives or necessarily adding a separate prototype contrastive objective.

## 2. Paper-level framework

The paper describes two cluster-level structural signals, treated as two views, and combines their assignment information with instance-level similarity to form a bilevel-inspired hardness measure. Pairs whose instance-level behavior conflicts with cluster-level structure are treated as informative hard pairs.

The framework also:
- obtains view-specific cluster assignments from a shared encoder and cluster head;
- uses an optimal-transport/Sinkhorn-style assignment alignment;
- applies a symmetrized swapped-assignment consistency objective;
- uses an equipartition constraint to avoid degenerate assignments.

The term “bilevel-inspired” describes the paper's hardness construction and gradient analysis. It should not be confused with a separately optimized bilevel outer/inner learning problem unless the exact equations establish one.

## 3. Author-code learning organization

### 3.1 Two views and shared node encoder

In the public code:
- two feature views are created by Gaussian feature noise;
- one view uses a PPR/diffusion adjacency;
- the other uses randomly edge-dropped adjacency;
- the same encoder and cluster head produce node embeddings \(z_1,z_2\) and soft cluster assignments \(c_1,c_2\).

The encoder can be configured as a three-layer GAE-style GNN or a GraphSAGE encoder.

### 3.2 Cluster-aware node-level contrast

In \`utils.py::calc_loss_a\`:
1. Compute the cross-view cosine similarity matrix between all node embeddings \(z_1\) and \(z_2\).
2. Compute pairwise L1 distances between cluster assignment vectors \(c_{1,i}\) and \(c_{2,j}\).
3. Add a constant and combine the assignment distance with node similarity. The diagonal (same-node cross-view pair) and off-diagonal (different-node pair) use different signs.
4. Normalize the resulting pair weights (row-wise for UAT, globally for other configured datasets).
5. Multiply the node similarity matrix by these weights and exponentiate the weighted logits.
6. Use the diagonal same-node cross-view entries as positives; all other cross-view real nodes remain in the denominator as negatives.

Thus, **the real node negative pool is retained**. Cluster assignments do not simply mask all same-cluster nodes or replace negatives with prototypes. They change the pairwise contribution of the node-level comparisons.

The exact code uses an L1 assignment-vector difference plus the instance similarity. It is safer to describe this as assignment-aware pair weighting than to assume it is exactly a calibrated probability of cluster uncertainty.

### 3.3 Cluster assignment objective

The code applies \`distributed_sinkhorn\` to each view's cluster scores, then computes a swapped cross-view assignment loss:
- the assignment from one view is used as the target for the other view;
- the reverse direction is also used, except for one dataset-specific branch;
- the two terms are combined with a coefficient.

This is a cluster-assignment consistency objective, not a second node-to-prototype InfoNCE. It directly trains the cluster head and shared encoder through the assignment outputs.

The total code objective is the node-level contrastive loss plus the weighted swapped-assignment loss.

## 4. Implementation and project boundaries

### 4.1 Cluster count

The public \`setup()\` in \`utils.py\` hardcodes \`n_clusters\` by dataset (e.g., EAT=4, UAT=4, ACM=3, Cornell=5, AMAR=5, Squirrel=5). The cluster-head output dimension is this value. These settings correspond to the dataset clustering categories; the method does not infer an unknown number of clusters. The data loader also reads labels and computes the unique-label count for reporting, although the main path uses the dataset-specific setup value.

### 4.2 Labels and evaluation

- True labels are passed to the clustering evaluation function each epoch.
- The code returns the last epoch's clustering metrics rather than selecting the best epoch by test accuracy.
- Nevertheless, the cluster count is supplied from dataset-specific category settings, so this is not a no-real-class-count pretraining protocol.
- The final task is clustering evaluation; there is no frozen encoder followed by logistic-regression node classification.

### 4.3 Other boundaries

- The cluster assignment vectors enter the node-pair weighting and swapped-assignment loss; the code does not construct a separate centroid-negative pool.
- The two graph views are formed by diffusion and edge dropping, so view construction is a substantial part of the framework.
- No experiment was run and no claim is made that the public code reproduces every publisher result.

## 5. Relation to related methods

| Method | How group information enters | Real node negatives | Difference |
|---|---|---|---|
| **HALO** | Cluster assignment discrepancy changes pair weights in node InfoNCE-like loss; swapped assignment consistency is a second objective | Yes, all other cross-view nodes remain in denominator | Group relation changes the contribution of node comparisons rather than replacing their negative objects |
| [S3-CL](S3_CL.md) | Pseudo-prototype assignment filters node negatives; node-to-prototype semantic contrast is a separate objective | Yes, selected from different pseudo-prototypes | Explicit node-to-prototype contrast, with DPMM-inferred K in the paper |
| [DPCAC](DPCAC.md) | Two clustering views change node negative weights and node-to-community targets | Yes | Uses dual partitions; public K is tied to true category count |
| [IGCL-CS](IGCL_CS.md) | Community centroids become the group-level comparison units | No traditional node negative pool | Group centroids replace node-level negative competition |
| [CGWD](CGWD_KBS2026.md) | Pseudo-cluster centroids are the negative objects in node-level loss and are contrasted at cluster level | No traditional other-node negative pool | Separate node/cluster losses, but centroid negatives replace node negatives |

## 6. Current judgment

HALO is a valuable 2026 example of combining cluster-aware assignment information with node-pair weighting:
- it preserves real node negatives;
- cluster relations affect the node-level negative comparisons;
- a separate assignment-consistency objective trains the cluster head;
- the pairwise relation is updated through the shared encoder.

It is not a direct project-compliant method because the cluster count is set from dataset categories and the evaluation is clustering rather than frozen linear node classification. Its most useful methodological contribution is the **coupling of cluster assignment relations with the node-level contrastive denominator**, rather than a new independent community contrastive loss.
