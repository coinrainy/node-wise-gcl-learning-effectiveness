# ML²-GCL — Manifold Learning Inspired Lightweight Graph Contrastive Learning

## Bibliographic information

- **Authors:** Jianqing Liang, Zhiqiang Li, Xinkai Wei, Yuan Liu, Zhiqiang Wang.
- **Venue:** ICML 2025, Proceedings of Machine Learning Research 267, pp. 37222–37236.
- **Paper:** https://proceedings.mlr.press/v267/liang25h.html
- **Author code:** https://github.com/a-hou/ML2-GCL
- **Code snapshot inspected:** main, commit 41703a55061f3c85bfbe6780e6a495bf686ad9e8.
- **Evidence status:** Full paper, equations, hyperparameter tables, author code and evaluation implementation statically checked; code not run.

> **Name disambiguation:** ML²-GCL is distinct from MLG-CPC (IJCAI2023, Multi-level Graph Contrastive Prototypical Clustering) and MLGCL (Neurocomputing2024, Multi-level Graph Contrastive Learning).

## 1. Complete learning framework

ML²-GCL removes the need to construct two augmented graph views. It uses one original graph and a single GNN encoder.

For each anchor node i:

1. Construct a positive candidate set P_i from its k-hop neighbors.
2. Construct a negative candidate set N_i from the other real nodes.
3. Estimate a personalized weight for each positive candidate from the local feature geometry.
4. Give the negative candidates uniform weights.
5. Train a GCN with one weighted node-level contrastive objective.

The method does not introduce a separate graph-level, community-level or reconstruction objective. The manifold-learning component is used to determine how much each positive node contributes to the contrastive objective.

For node classification experiments, the paper selects k=1 for Cora, CiteSeer, PubMed, Amazon-Photo, Amazon-Computers and Wiki-CS. The reported node-classification results therefore use first-order neighbors as positive candidates.

## 2. Manifold-based positive weights

For anchor x_i and its positive neighbor feature matrix X_i, the paper solves:

\[
\min_{w_i}\left\|x_i-\sum_{j\in P_i}w_{ij}x_j\right\|_2^2
+\lambda\sum_{j\in P_i}w_{ij}^2
\]

subject to nonnegative weights and sum-to-one constraints.

The ridge-regularized unconstrained solution is:

\[
\hat w_i=(X_iX_i^\top+\lambda I)^{-1}X_ix_i.
\]

The paper then applies nonnegative truncation and normalization to obtain the positive weights w^p_ij.

The interpretation is important: two neighbors can both be structurally adjacent to the anchor, yet contribute differently depending on how well they jointly reconstruct the anchor's attribute vector. This is not simply a feature cosine threshold or a learned attention score.

The weights are computed from the input graph and features before encoder optimization. They are not updated online from the current contrastive embeddings.

## 3. Negative weights and the actual contrastive objective

The paper assigns uniform weights to negative candidates:

\[
w^n_{ik}=1/|N_i|,\quad k\in N_i.
\]

The node-level objective is:

\[
\ell_i=-\log
\frac{\sum_{j\in P_i}w^p_{ij}\exp(s(z_i,z_j)/\tau)}
{\sum_{j\in P_i}w^p_{ij}\exp(s(z_i,z_j)/\tau)
+\sum_{k\in N_i}w^n_{ik}\exp(s(z_i,z_k)/\tau)}.
\]

The total loss averages over all anchors.

This is a single weighted contrastive objective. It is not a multi-task model, and the positive nodes are not independent target heads. The individual positive weights determine their aggregate contribution to the same anchor-level comparison.

The negative candidates are other real node embeddings, not corrupted features, graph summaries or cluster prototypes. This is directly relevant to the project's traditional node-negative requirement.

## 4. Encoder, final readout and author evaluation

- The encoder is a GCN operating on the original graph.
- There is no graph-view augmentation.
- The output is a node embedding matrix Z.
- The author evaluation freezes Z and trains Logistic Regression.
- The paper reports 20 random splits for node classification, with validation used for classifier selection and test used for final evaluation.
- The node-classification hyperparameter table reports k=1 for all six datasets; λ, temperature, hidden dimension, learning rate and training epochs vary by dataset.

Author-reported node classification accuracy:

| Dataset | ML²-GCL |
|---|---:|
| Cora | 83.0 ± 1.3 |
| CiteSeer | 71.7 ± 1.0 |
| PubMed | 82.1 ± 1.8 |
| Amazon-Photo | 90.7 ± 1.6 |
| Amazon-Computers | 83.0 ± 2.1 |
| Wiki-CS | 73.3 ± 1.7 |

These are the paper's results, not a reproduction in this project.

## 5. Static inspection of the author implementation

Files inspected: main.py, weight.py, loss.py, model.py, process.py and evaluation utilities.

Confirmed:
- The implementation computes positive weights from the feature vectors of the neighbors returned by the input edge_index.
- It uses the same weighted positive / uniform negative objective described by the paper.
- The encoder is a two-layer GCN.
- Labels are loaded for downstream split construction and Logistic Regression, but the pretraining weight construction and contrastive loss receive features and graph edges, not labels or class count.
- The evaluation detaches node embeddings and trains Logistic Regression; validation is used for classifier C selection.

Important implementation details:
1. The paper defines P_i as k-hop neighbors. The node-classification hyperparameter table sets k=1 for every dataset, and the public implementation obtains neighbors directly from edge_index. This is consistent with the reported node-classification setting.
2. The code binarizes positive feature entries with X[X>0]=1 before computing the weights. This should be recorded when comparing exact preprocessing with other implementations.
3. The negative weight matrix is formed as the complement of the positive weight matrix. The code does not explicitly zero its diagonal. If the raw adjacency has no self-loops, the anchor itself can enter the negative complement. The exact raw dataset diagonal needs checking before claiming this happens in the reported runs.
4. A positive neighbor whose reconstructed weight becomes exactly zero after truncation is also zero in the positive weight matrix and therefore enters the code's complement-based negative mask. This may differ from the paper's conceptual distinction between the candidate set P_i and a zero-valued positive weight.
5. best_loss is initialized but not updated in the training loop. Consequently the early-stopping counter does not behave as intended; the code continues through the configured epochs and overwrites the checkpoint. The paper reports fixed epoch counts, so this is an implementation detail rather than proof that the reported results are invalid.
6. The code's default epsilon is 0.01, while the paper's node-classification table reports different λ values across datasets. Reproduction requires confirming the per-dataset command-line settings rather than assuming the default reproduces every table entry.

The code was statically inspected and not run.

## 6. Position in C1-C6

- **C3:** one shared node representation is optimized directly; there is no separate training-only reference representation.
- **C4:** the local neighborhood is a candidate set of real nodes, not a pooled subgraph or graph-level representation. The method does not create a separate group-level readout.
- **C5:** strong direct evidence for per-anchor positive-set organization. Different anchors obtain different reconstruction weights over their own neighbor sets.
- **C6:** not a dynamic schedule. Positive weights are computed before training and remain fixed; no epoch-level task or sample curriculum is described.

## 7. Relevance and limitations for this project

ML²-GCL is one of the directly relevant methods identified in the literature:

- single attributed graph;
- no true labels or class count in the described pretraining objective;
- traditional real-node negatives retained;
- no graph augmentation required;
- frozen node embeddings evaluated with Logistic Regression.

Its main contribution is a specific positive-sample organization: graph structure defines which nodes may participate, while local attribute reconstruction determines how strongly each candidate contributes.

It does not introduce independent node/local/global tasks, and its negative weights remain uniform. The paper's manifold assumption also deserves care: first-order neighbors on a homophilous graph are not automatically equally semantically valid, and the local linear reconstruction weights are not guaranteed to identify same-class neighbors.

**Current judgment:** a strong direct C5 method and an important baseline for positive-sample organization. It is not a multi-task method and does not by itself address the full C3/C4 task-organization question.
