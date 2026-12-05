# UGCL — Uncertainty-guided Graph Contrastive Learning from a Unified Perspective

## Bibliographic information

- **Authors:** Zhiqiang Li, Jie Wang, Jianqing Liang, Junbiao Cui, Xingwang Zhao, Jiye Liang.
- **Venue:** IJCAI 2025, paper 0629.
- **Paper:** https://www.ijcai.org/proceedings/2025/0629.pdf
- **Evidence status:** Full paper and equations checked. No author implementation was located in this round.

> **Name disambiguation:** This is the IJCAI2025 UGCL and is distinct from the F/B asset named UGCL from ICDM2022.

## 1. Complete learning organization

UGCL argues that graph augmentation and the contrastive objective should not be optimized independently. It introduces one pairwise uncertainty matrix and uses it in both places:

1. Generate initial node embeddings from the original graph using a parameter-shared GCN.
2. Use K-means centers to estimate the uncertainty of each node from its distances to the centers.
3. Combine pairwise uncertainty with a feature-derived similarity matrix to form a homogeneity matrix.
4. Use the homogeneity matrix to construct multiple augmented graph views.
5. Use the same uncertainty matrix to weight the real-node negative terms in the contrastive loss.

This is a coordinated view-construction and negative-weighting mechanism, not a collection of independent semantic tasks.

## 2. Node and pair uncertainty

For each node i, the paper calculates distances to k K-means centers and takes the standard deviation of those distances:

\[
\sigma_i=\sqrt{\frac{1}{k}\sum_{j=1}^{k}(d_{ij}-\bar d_i)^2}.
\]

The paper interprets smaller standard deviation as higher node uncertainty.

Pair uncertainty is defined as:

\[
U_{ij}=\exp\left(-\frac{\|z_i-z_j\|\sigma_j}{C}\right).
\]

A nearby node with high node uncertainty receives a high pair uncertainty and is treated as a potentially difficult negative for anchor i.

**Equation/text inconsistency:** the formula uses sigma_j, while the explanatory sentence says sigma_i is small. Thus U_ij is directional/asymmetric as written. The paper does not clearly resolve this index mismatch.

## 3. How uncertainty changes augmented views

The paper first computes P=softmax(MLP(X)) and a pairwise similarity matrix S from P. Similarities below the median are masked to zero.

It then forms:

\[
H_{ij}=(1-U_{ij})S_{ij}.
\]

For each view m, the method retains a top-ranked set of edges from H, with the edge count controlled by an edge-retention parameter K and the number of views M. It also randomly masks feature dimensions to obtain the augmented feature matrix.

The key coupling is:

- A pair with high U_ij receives a low H_ij score and is less likely to be connected as a positive edge in the augmented view.
- The same pair receives a larger negative weight in the contrastive objective.

Thus the method tries to avoid turning a difficult negative into an augmentation-induced positive, while still allowing it to contribute strongly as a negative.

The edge-retention K in this step is distinct from the lowercase k used for K-means centers.

## 4. Weighted contrastive objective and real-node negatives

For anchor i and two views a,b, the positive is the same node across views. The negative contribution is:

\[
Neg(u_i^{(a)},v_i^{(b)})
=\sum_{k\ne i}U_{ik}
\left[
\mathcal{F}(u_i^{(a)},v_k^{(b)})
+\mathcal{F}(u_i^{(a)},u_k^{(a)})
\right].
\]

Therefore:
- negatives are other real node embeddings;
- both cross-view and same-view negative representations enter the denominator;
- their contributions are weighted by pair uncertainty U_ik.

The total objective averages the symmetric node-identity contrast over all ordered pairs of distinct views.

This preserves the traditional real-node negative pool. It does not introduce a separate node-to-community or node-to-global contrastive task.

## 5. Project-constraint checks

| Requirement | Evidence |
|---|---|
| Single attributed graph node representation learning | Yes |
| True labels used in pretraining | The stated objective uses graph features and embeddings, not true labels |
| True class count used in pretraining | Not established; the method uses K-means with k centers, but the paper does not clearly state how k is chosen or whether it is independent of dataset class count |
| Traditional real-node negatives | Yes; Eq.14 sums over all k != i |
| Frozen linear evaluation | The paper describes unsupervised node embeddings followed by Logistic Regression |
| Graph augmentation | Yes; multiple top-k graph views and feature masking |
| Author implementation | Not located in this round |

The cluster count k is a material unresolved point. The paper does not explicitly equate it with the real class count, so it should not be declared non-compliant; however, it also cannot yet be certified as independent of the true class count.

## 6. Author experiments

The paper reports 10%/10%/80% train/validation/test splits and Logistic Regression for node classification.

Reported accuracy:

| Dataset | UGCL | GRACE |
|---|---:|---:|
| Cora | 85.8 ± 0.35 | 83.2 ± 0.75 |
| CiteSeer | 73.7 ± 1.01 | 72.1 ± 1.51 |
| PubMed | 87.7 ± 0.20 | 86.7 ± 0.19 |
| DBLP | 85.3 ± 0.19 | 84.1 ± 0.34 |
| Computers | 88.5 ± 0.26 | 86.8 ± 0.32 |
| Photo | 93.7 ± 0.31 | 91.8 ± 0.15 |

These are author-reported results, not a reproduction in this project.

## 7. Method design observations

- The method uses one shared node representation and no separate training-only reference readout.
- It does not introduce an independent group/global representation task; the multiple views remain views of the same node-level objective.
- Pair uncertainty changes how each anchor treats its real negative nodes.
- The same uncertainty measure jointly controls edge retention in view construction and negative weights during training. This is a cross-component coordination mechanism, not an epoch-level curriculum.

## 8. Relevance and limitations

UGCL is a strong cross-W asset for both F and B:

- it retains real-node negatives;
- it does not state a need for true labels;
- it couples view construction and negative utilization through one uncertainty measure;
- it uses frozen Logistic Regression evaluation.

The cluster-count choice remains unresolved, and the formula/text mismatch in U_ij should be preserved rather than silently corrected. Its main contribution is the coordination of augmentation and negative weighting, not multi-task learning in the strict sense.

**Current judgment:** a useful method for studying how pair uncertainty coordinates view construction and real-negative weighting. Its contribution is not a separate semantic multi-task framework.
