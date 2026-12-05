# NeuCGC — Trustworthy Neighborhoods Mining: Homophily-Aware Neutral Contrastive Learning for Graph Clustering

Liang Peng, Yixuan Ye, Cheng Liu, Hangjun Che, Man-Fai Leung, Si Wu, Hau-San Wong. *IEEE Transactions on Knowledge and Data Engineering*, 38(1), 679–693 (January 2026). Online publication: 17 October 2025. DOI: [10.1109/TKDE.2025.3622998](https://doi.org/10.1109/TKDE.2025.3622998). [IEEE Xplore](https://ieeexplore.ieee.org/abstract/document/11206540), [arXiv v1](https://arxiv.org/abs/2512.15027), [official code](https://github.com/THPengL/NeuCGC).

**Evidence status:** Full arXiv v1 method, equations, algorithm and experimental protocol were read; official repository main files `model.py`, `train.py`, `clustering.py`, `utils.py`, `configure.py`, and `evaluation.py` were statically checked. No code was run. The readable arXiv v1 is not assumed to be textually identical to the final IEEE version. The method is a graph-clustering framework, not a direct fit to the project's frozen linear-evaluation protocol.

## 1. Complete learning framework

NeuCGC studies how neighborhood relations should participate in contrastive graph clustering when graph homophily varies. Its central contribution is the use of **neutral pairs**: original graph neighbors are neither treated as fully positive nor as negative; they contribute as weighted positives. The method also adds high-confidence pseudo-cluster neighbors as further weighted neutral pairs.

The model uses two parameter-unshared MLP encoders on the same original node attribute matrix:
`Z^(1)=F_Theta1(X)` and `Z^(2)=F_Theta2(X)`.
It does not use a GNN encoder or conventional random graph augmentation in the inspected main path. Three objectives jointly update both MLPs:

1. **Global Feature Distribution Alignment (GDA):** symmetric KL divergence aligns the global distributions of the two embedding matrices and the node-specific distributions for corresponding nodes.
2. **Neighborhood Contrastive Alignment (NCA):** the same node across the two encoders is the positive pair; original graph neighbors are neutral pairs with a graph-level weight eta; non-neighbors provide the remaining comparison mass.
3. **Adaptive Feature Consistency (AFC):** K-means on concatenated embeddings identifies high-confidence pseudo-cluster members. The high-confidence graph H includes same-pseudo-cluster pairs among selected nodes and weighted original graph edges. The cross-view InfoNCE-like numerator contains the same-node positive and H-weighted neighbor/pseudo-neighbor terms; the denominator contains all cross-view node pairs.

The total objective is:
`L = L_NCA + lambda1 * L_AFC + lambda2 * L_GDA`.
All three objectives are computed each epoch and jointly update the two MLP encoders. The output is used for clustering rather than a frozen linear node classifier.

## 2. How neutral relationships are established

### 2.1 Coarse neighborhood weight

For each epoch, the code computes the cross-view cosine similarity matrix S. Each row is min-max normalized, then restricted to original graph edges:
`S_N = norm(S) odot A`.
The threshold is the mean normalized diagonal value:
`xi = trace(norm(S)) / N`.
The global neutral factor eta is the average, over nodes, of the fraction of each node's original neighbors whose normalized cross-view similarity is at least xi.

In NCA, eta weights every original neighbor in the same way. It is a graph-level factor, not a separate confidence estimate for each anchor-neighbor pair. The loss uses pairwise symmetric KL divergence rather than a standard InfoNCE log-softmax:
`L_NCA = mean_i [ ((K_ii + eta * sum_{k in N_i} K_ik) / (|N_i|+1)) / (sum_{j != i} K_ij / (N-1)) ]`,
where K_ij is the cross-view SKL divergence between the node-specific output distributions.

### 2.2 Fine-grained high-confidence graph

The method applies K-means to the concatenation [Z^(1), Z^(2)] and ranks nodes by distance to their assigned cluster center. It keeps a configured fraction of high-confidence nodes. For a pair i,j:
- H_ij = 1 if both nodes are retained and assigned to the same pseudo-cluster;
- otherwise, if (i,j) is an original graph edge, H_ij is the normalized cross-view cosine similarity;
- otherwise H_ij = 0.

The AFC objective is:
`L_AFC = mean_i -log[(exp(S_ii) + sum_{k in Nhat_i} H_ik exp(S_ik)) / sum_j exp(S_ij)]`.
Thus original neighbors can remain weighted neutral pairs, while high-confidence pseudo-cluster members can add nonlocal neutral pairs. H is updated from current embeddings and pseudo-clustering each epoch.

## 3. Actual public implementation and task boundaries

The official repository main path confirms the following:
- `train.py` loads `data['n_classes']` from the dataset and passes it as the K-means cluster count. The pretraining objective does not directly use true label values, but the cluster count is taken from the known dataset class count. This violates the project's no-true-class-count requirement.
- Each epoch runs K-means with that class count, computes ACC/NMI/ARI/F1 against the ground-truth labels, and updates the retained best result whenever ACC improves. Thus test labels are used for epoch selection; this is not a frozen linear evaluation protocol.
- The encoder is two parameter-unshared MLPs, not a GNN. The method's neighborhood information enters the losses, not message passing.
- `NCA_loss` uses the SKL divergence matrix and global eta. `AFC_loss` uses the weighted high-confidence graph H in the numerator while retaining all nodes in the denominator. `GDA_loss` aligns global and node-specific distributions.
- The main training path does not use true labels in the three loss calculations, but labels and class count enter the clustering/evaluation path described above.

These are static code observations; the code was not executed. The final IEEE experiments are not assumed to have been generated by this exact repository snapshot.

## 4. Author evidence and project relevance

The paper reports graph-clustering results on homophilic and heterophilic datasets. Its experiments and evaluation are clustering-oriented; they do not establish performance under the project's frozen-encoder linear classification protocol.

**Research relevance:** NeuCGC establishes that a generic “neutral pair” concept is already present in recent graph contrastive clustering. It distinguishes fully positive, weighted neutral, and negative relationships; the coarse neutral factor is graph-level, while AFC adds pairwise weights through a pseudo-cluster graph.

**Project boundary:** the method cannot be adopted directly because it uses the true class count for K-means and selects epochs using label-based clustering ACC. Its neutral-pair idea is prior art, not a new contribution by itself. A possible future direction must specify a genuinely different relationship organization—for example, how topology-only and attribute-only evidence should create distinct roles—rather than merely renaming weighted neutral positives.

## 5. Sources and verification boundary

- Final publication metadata: IEEE Xplore, DOI 10.1109/TKDE.2025.3622998.
- Detailed method evidence: arXiv:2512.15027v1, especially Definitions 1–4, Eqs. (4)–(15), Algorithm 1 and the discussion of NCA/AFC.
- Implementation evidence: official repository main, especially `model.py`, `train.py`, `clustering.py`, `configure.py`, and `utils.py`.

No experiment or code execution was performed.
