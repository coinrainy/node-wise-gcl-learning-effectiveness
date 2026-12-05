# RGC — Reinforcement Graph Clustering with Unknown Cluster Number

## Bibliographic information

- **Authors:** Yue Liu, Ke Liang, Jun Xia, Xihong Yang, Sihang Zhou, Meng Liu, Xinwang Liu, Stan Z. Li.
- **Venue:** ACM Multimedia 2023, DOI [10.1145/3581783.3612155](https://doi.org/10.1145/3581783.3612155).
- **Paper:** [arXiv:2308.06827](https://arxiv.org/abs/2308.06827).
- **Author code:** [yueliu1999/RGC](https://github.com/yueliu1999/RGC), statically checked at commit \`209dec8943c683abea98c3a4a2e9bac04c921a47\`.
- **Evidence:** Main paper text and official code for encoder, training, clustering, and Q-network were checked. The HTML-extracted paper does not expose Appendix A.1–A.4 formulas in full; code supplies implementation details. No run or reproduction was performed.

## 1. Why it matters

RGC is a concrete example of combining:
- a node-level instance contrastive objective with real other-node negatives;
- an automatically selected cluster number rather than a fixed ground-truth class count;
- cluster assignments, cluster centers, and a cluster-quality reward that feed a reinforcement-learning controller.

This is a useful neighboring method for combining node-level instance contrast with cluster-state learning. It is a graph-clustering method, not a frozen-linear node-classification method.

## 2. Paper-level learning organization

### 2.1 Node representation and instance contrast

The paper first learns node representations using a two-view contrastive pretext task. The same node in the two views is positive; different nodes are negatives. The encoder objective combines:
- an InfoNCE contrastive term \(L_{con}\);
- a clustering-guidance term \(L_{clu}\), which aligns current cluster assignments with a sharpened target distribution.

The official code makes the negative unit explicit. It concatenates two view embeddings into a \(2N\)-node matrix, computes the full \(2N\times2N\) similarity matrix, masks only the diagonal, and uses the cross-view same-node entries as positives. Every other real node embedding in either view remains in the negative sum. Thus the node-instance task retains traditional real-node negatives.

### 2.2 Dynamic cluster-number selection

After encoding, K-means produces:
- a node-to-cluster assignment;
- cluster centers formed by averaging member node embeddings.

The paper constructs a state from both node embeddings \(Z_t\) and cluster embeddings \(C_t\). A quality network evaluates candidate cluster numbers, and an \(\epsilon\)-greedy policy selects the next cluster number.

The reward is designed to:
- reduce distances between nodes and their assigned cluster centers;
- increase distances between different cluster centers.

The quality network is trained with experience replay. The node encoder is trained by \(L_{con}+\alpha L_{clu}\); the Q-network learns the cluster-number policy from the cluster-quality reward. The reward does not itself constitute a separate node-to-prototype InfoNCE loss.

### 2.3 What the cluster task contributes

RGC does not simply add another contrastive loss between nodes and prototypes. It uses cluster assignments and centers in two distinct ways:
1. the sharpened assignment loss \(L_{clu}\) updates node representations;
2. node and cluster states plus a clustering-oriented reward train a separate controller to select K.

This is different from S3-CL's node-to-prototype semantic contrastive objective and different from a community-centroid negative pool replacing node negatives.

## 3. Official-code audit

### 3.1 Encoder and node negatives

In \`train.py\`:
- graph information is first incorporated through Laplacian-smoothed features;
- the encoder contains two independent linear projections (\`lin1\`, \`lin2\`) of the smoothed node features;
- the two outputs are normalized;
- InfoNCE uses the concatenated \(2N\) real-node embeddings, with the diagonal masked and cross-view same-node pairs treated as positives.

The code therefore retains real node negatives, including other nodes in the same view and the other view.

### 3.2 Cluster guidance and K policy

- The code initially assigns a dataset-specific \`cluster_num\`, but overwrites it before training with a random value in \([2,10]\).
- The Q-network has nine output actions; action \(a\) maps to \(K=a+2\). The learned K is therefore selected within a bounded candidate range, rather than being unbounded.
- K-means assignments and cluster centers are recomputed using the selected K.
- \`pq_loss\` is a KL divergence between a distance-based soft assignment and its sharpened target distribution. It is added to InfoNCE and updates the encoder.
- The reward is computed from inter-center distances minus node-to-nearest-center distances, then used to train the Q-network.

The training reward and the K policy do not require true labels.

### 3.3 Evaluation boundary

The code passes true labels to the clustering routine to calculate NMI and ARI. It updates \`best_nmi\` and \`best_cluster\` when a policy-selected K improves NMI. Thus, although the Q-policy's training reward is label-free, the reported K is selected across epochs using label-based NMI. This is a test-label-guided evaluation/selection problem in the public implementation.

RGC reports clustering metrics (NMI/ARI and related clustering scores), not a frozen encoder plus logistic-regression node-classification protocol.

## 4. Relation to S3-CL and project constraints

| Method | Unknown K | Real node negatives | Group-level mechanism | Final evaluation |
|---|---|---|---|---|
| **S3-CL (AAAI 2023, E asset)** | DPMM infers prototype count | Yes; negative nodes are sampled from different inferred prototypes | Node-to-prototype semantic contrastive loss directly updates the encoder | Paper reports linear evaluation; official main code does not faithfully implement the paper path |
| **RGC (MM 2023)** | RL chooses K from a bounded range | Yes; other real nodes in both views are negatives | Cluster KL guidance plus cluster-state/reward-based K controller | Clustering metrics, with test-NMI selection in code |
| **gCooL (E asset)** | Original configuration uses K close to true class count | Yes | Node-to-community contrastive objective | Linear evaluation, but original K setting is not compliant |

RGC is an important independent paper-level example that unknown-K selection and real node-instance negatives can coexist. However, its group contribution is cluster-guidance and K-policy feedback rather than an independent node-to-prototype contrastive objective. It does not establish the project's frozen-linear classification effectiveness.

## 5. Current judgment

RGC should be retained as a **relevant neighboring method**, not a direct compliant baseline:
- positive evidence: unknown-K policy, real node negatives, joint node representation and cluster-state learning;
- limitations: only clustering evaluation, bounded K range, and code selects reported K using NMI calculated from true labels;
- it does not directly demonstrate frozen-linear node classification.

It complements S3-CL as a distinct example of unknown-K node/prototype contrastive learning, while using a different cluster-selection mechanism.
