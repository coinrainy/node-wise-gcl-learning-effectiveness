# MHGC — Multi-scale Hard Sample Mining for Contrastive Deep Graph Clustering

## Bibliographic information

- **Authors:** Tao Ren, Haodong Zhang, Yifan Wang, Wei Ju, Chengwu Liu, Fanchun Meng, Siyu Yi, Xiao Luo.
- **Venue:** Information Processing & Management 62(4), 104084 (2025).
- **DOI:** [10.1016/j.ipm.2025.104084](https://doi.org/10.1016/j.ipm.2025.104084).
- **Publisher preview:** [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0306457325000263).
- **Author code:** [sodarin/MHGC](https://github.com/sodarin/MHGC), checked at commit \`875bb84d38ccb03a6abb9e8eb5fab436e0015f0b\` (last commit 2024-07-16, before the 2025 journal publication).
- **Evidence:** Publisher abstract/highlights and author code \`train.py\`, \`train_v2.py\`, \`our_model.py\`, \`our_model_v2.py\`, \`utils.py\`, and \`opt.py\` were statically checked. No code was run. The code has two training paths; do not assume they both match the final paper.

## 1. Paper-level learning organization

MHGC targets deep attributed graph clustering. Its key change is not merely adding more GNN layers: each anchor node is associated with a random-walk-with-restart sampled subgraph, and contrastive learning is organized at multiple object granularities.

The paper describes:
- two graph views: the original graph and an edge-modified graph;
- RWR subgraphs centered at anchor nodes;
- a node representation and a pooled subgraph representation for each anchor;
- a hierarchical multi-scale contrastive objective;
- a two-component Beta mixture model fitted to clustering loss to estimate high-confidence nodes and regulate hard/easy pair weights;
- a clustering layer that aligns representations with pseudo-cluster assignments.

## 2. Three comparison objects in the author implementation

The newer \`train_v2.py\` / \`our_model_v2.py\` path exposes three losses:

1. **Node–node (\(L_{nn}\)):** the same anchor node across the two graph views is positive; other real node embeddings in both views are negatives.
2. **Node–subgraph (\(L_{ns}\)):** the anchor node representation is compared with its own pooled RWR subgraph representation across views; other sampled subgraph representations are negatives.
3. **Subgraph–subgraph (\(L_{ss}\)):** the same anchor's subgraph representations across views are positive; other sampled subgraph representations are negatives.

The code constructs a \(2N\times2N\) similarity matrix for each object type, masks the diagonal, and uses the cross-view same-anchor entries as positives. Therefore \(L_{nn}\) explicitly retains traditional real-node negatives, while \(L_{ns}\) and \(L_{ss}\) use real sampled subgraph embeddings as their negative objects.

All three losses share the same model/encoder and are jointly optimized. The final clustering-oriented objective also includes a KL assignment loss.

## 3. Hard-sample weighting

The code computes soft assignments \(q\) to learned cluster centers and a sharpened target distribution \(p\). A Beta mixture model is fitted to a per-node clustering-loss/confidence quantity. Pseudo-cluster assignments form a same/different-cluster relation matrix \(Q\). Pair weights for node-node, node-subgraph, and subgraph-subgraph similarities are adjusted using the discrepancy between \(Q\) and the corresponding similarity matrices.

This is not simply a global hard-negative weight. The same estimated cluster confidence and pairwise relation information changes the contribution of three different object-level contrastive losses.

## 4. Project-constraint boundaries

### True class count

The author code's \`load_graph_data\` sets:

\`cluster_num = len(np.unique(label))\`

That value determines the cluster layer dimension and K-means cluster count. Thus the public implementation uses the true number of classes during training, contrary to the project's no-real-class-count requirement.

### Evaluation

The code evaluates clustering ACC/NMI/ARI/F1 every epoch and updates the best result according to ACC. This is label-guided epoch selection. The method does not provide frozen encoder plus logistic-regression node classification.

### Two code paths

- \`train_v2.py\` constructs features propagated on the original and edge-modified graphs and calls the newer \`our_model_v2.py\`, matching the paper's two-view description more closely.
- \`train.py\` uses one filtered feature tensor with two adjacency matrices and calls \`our_model.py\`. The two paths are not identical. The repository snapshot predates the journal version, so the exact code path used for the published tables is not established here.

## 5. Relation to F assets

MHGC is a concrete multi-object task organization:
- it preserves node-instance competition;
- adds node-to-subgraph and subgraph-to-subgraph comparisons;
- lets all three tasks update a shared encoder;
- uses cluster confidence to adjust pair contributions at each object level.

This is materially different from S3-CL's node-to-prototype semantic objective and from RGC's reinforcement-learning cluster-number controller. However, MHGC uses the true class count and clustering evaluation, so it is a neighboring method rather than a compliant project baseline.
