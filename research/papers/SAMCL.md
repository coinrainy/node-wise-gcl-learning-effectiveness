# SAMCL — Subgraph-Aligned Multi-View Contrastive Learning for Graph Anomaly Detection

Jingtao Hu, Bin Xiao, Hu Jin, Jingcan Duan, Siwei Wang, Zhao Lv, Siqi Wang, Xinwang Liu, En Zhu. *IEEE Transactions on Neural Networks and Learning Systems* 36(1), 2025, pp.1664–1676. DOI: [10.1109/TNNLS.2023.3323274](https://doi.org/10.1109/TNNLS.2023.3323274). [IEEE abstract](https://ieeexplore.ieee.org/abstract/document/10310240) · [PubMed record](https://pubmed.ncbi.nlm.nih.gov/37934640/) · [paper-linked code repository](https://github.com/hujingtao/SAMCL) · [original repository](https://github.com/wangsiwei2010/SAMCL).

**Evidence status: abstract + paper-linked author code statically inspected; full paper equations/ablation tables were not obtained and code was not run.** The paper's abstract clearly states the three modules and their roles. The code repository was last pushed on 2022-12-22, before the final journal publication; code behavior is therefore reported separately from the paper's abstract-level claims.

## 1. Research problem

SAMCL targets graph anomaly detection (GAD). It argues that existing GCL-based anomaly detection mainly uses node-node and node-subgraph comparison, while failing to compare subgraph pairs. It also notes that independently sampled subgraphs around the same target may have different sizes and different node indices, so direct index-wise comparison is not meaningful.

SAMCL proposes:
- multiple local subgraphs around each target node;
- subgraph alignment based on Earth Mover's Distance (EMD), accounting for node embedding distributions and topology;
- intra-view node-subgraph contrast;
- a target-node feature reconstruction task;
- a combined anomaly score from these three modules.

This is an adjacent GCL learning-organization reference, not an ordinary node-classification method.

## 2. Complete organization visible in the abstract and code

### 2.1 Two local subgraph views per target node

The paper abstract confirms that different neighbors are captured to form contrasting subgraph pairs. The paper-linked code implements:
- 1+1: both views sample first-order neighbors;
- 1+2 (default): view 1 samples first-order neighbors; view 2 samples approximately half first-order and half second-order neighbors;
- random: two random-walk-with-restart subgraphs with different restart probabilities.

Subgraphs are fixed to configured sizes. If a node has too few neighbors, the code may sample with replacement. The target node is retained in each subgraph.

### 2.2 Intra-view node-subgraph contrast (CoLa-style)

Within each view:
- a GCN encodes the sampled subgraph;
- a readout (default average) aggregates the subgraph member representations;
- the target node embedding is compared with its own subgraph summary as the positive pair;
- negatives are produced by cyclically shifting subgraph summaries across the minibatch and comparing them with the original target-node embeddings;
- a bilinear discriminator and BCE-with-logits loss optimize the objective.

This is a genuine node-to-subgraph comparison, not a node-to-each-neighbor contrast. The negative candidates are other batch subgraph summaries, not the full set of real graph nodes.

### 2.3 Inter-view subgraph-subgraph alignment

For the two subgraphs sampled around the same target node, SAMCL aligns their member embedding distributions with an EMD/Sinkhorn-style transport procedure.

The inspected code:
- computes pairwise cosine similarity between members from the two subgraphs;
- forms a cost matrix \(1-\mathrm{sim}\);
- derives row/column marginal weights from member-to-target-node similarities;
- optionally rescales the cost using the original graph's shortest-path distances through a sigmoid topology factor;
- obtains a transport matrix using Sinkhorn iterations;
- computes an aligned subgraph similarity by summing transported member similarities.

The subgraphs do not need identical member indices or the same number of members; transport is used to align distributions rather than compare corresponding positions.

### 2.4 Subgraph negatives in the code

When have_neg=True (the code default), the model cyclically permutes subgraph pairs across the minibatch and computes mismatched subgraph alignment scores. It also evaluates both view directions.

**Static implementation caveats:**
- Sinkhorn computes the transport matrix inside torch.no_grad(). Gradients therefore pass through the similarity/cost matrix under a fixed transport plan, not through the transport-plan optimization itself.
- Negative alignment scores are converted to NumPy arrays with detach before being put back into a tensor. Consequently, the negative-score denominator does not backpropagate through the encoder in this code path.
- The code sorts negative similarities in ascending order before taking the first neg_top_k; because the returned aligned score is a transported similarity, this appears to select lower-similarity/easier negatives rather than the most similar hard negatives. This is a static code reading, not a runtime-confirmed result.
- neg_top_k is declared as a float CLI argument but used as a Python slice bound in the visible implementation; this is a potential execution issue and was not tested.

These code behaviors must not be silently treated as the exact paper formulation.

### 2.5 Target-node reconstruction

The code inserts a zero-feature mask token before the target node. The decoder uses the other subgraph member embeddings to reconstruct the target node's raw feature vector. The reconstruction loss is mean-squared error.

This is not a minor implementation detail: reconstruction is one of the three main components of the overall SAMCL objective and contributes to the final anomaly score.

### 2.6 Joint training and anomaly score

The training objective in main.py is:
\[
L=\alpha_{\mathrm{recon}}L_{\mathrm{recon}}
+\alpha_{\mathrm{inter}}L_{\mathrm{inter}}
+\alpha_{\mathrm{intra}}L_{\mathrm{intra}}.
\]

The shared GCN is updated by all three terms. The code chooses the checkpoint with the lowest total training loss.

At inference, the anomaly score combines:
- the intra-view node-subgraph discriminator score;
- target-node reconstruction error;
- inter-view aligned subgraph similarity.

It averages scores over 256 random subgraph-sampling rounds by default and evaluates ROC-AUC against anomaly labels.

## 3. Label and evaluation boundary

The code loads node class labels and anomaly labels. The visible training loss does not use either label array; anomaly labels are used for final ROC-AUC evaluation. Class labels are converted to one-hot in the loader but are not used in the visible training path.

This does not make SAMCL a project-compliant node GCL:
- the task is anomaly detection, not frozen node classification;
- there is no frozen linear probe;
- negative objects are batch subgraph summaries/mismatched subgraphs, not the traditional full real-node negative pool;
- masked target-feature reconstruction is a core objective, which is outside the project's preferred main path;
- the final output is an anomaly score, not a reusable node representation evaluated by the project's readout.

## 4. Relation to related subgraph and group methods

| Method | How the subgraph/group object participates | Difference from SAMCL |
|---|---|---|
| GL-GCL / LS-GCL | Average-pooled semantic subgraph representation participates in node-subgraph and/or subgraph-level contrast | SAMCL aligns two non-aligned subgraph member distributions using EMD; GL-GCL's visible description uses average pooling |
| GSC | WD/GW compares member feature distributions and internal structures of original/generated subgraphs | SAMCL uses target-conditioned EMD alignment and an intra-view node-subgraph task; its code's transport plan is detached |
| FOSSIL | FGWD combines cross-subgraph feature and within-subgraph structure costs under one transport plan, plus a real-node objective | SAMCL is an anomaly detector with node-subgraph, subgraph-subgraph and reconstruction components; no standard real-node InfoNCE |
| STAR | DeepSets aggregates retrieved members into a set embedding and trains set InfoNCE alongside node identity contrast | SAMCL uses EMD matching of member distributions and a discriminator-based node-subgraph objective, not a learned set function as the final readout |
| N2N | Aggregates neighborhood members into a neighborhood representation and compares it with the target node | SAMCL adds explicit alignment between two sampled subgraphs and a separate reconstruction task |
| NCLA | Each neighbor remains an individual node contrast candidate | SAMCL's subgraph is treated as a set/distribution, not a list of independent positive nodes |

## 5. Independent assessment

SAMCL is useful because it makes two distinct object-level tasks concrete:
1. target node versus its own local subgraph summary;
2. one sampled subgraph versus another sampled subgraph around the same target, with non-aligned members handled through transport.

This is different from:
- selecting multiple node positives from the neighborhood;
- mean-pooling a subgraph and contrasting the pooled vector;
- matching two subgraphs with a fused feature/structure cost;
- constructing a set representation for final readout.

However, SAMCL's EMD-based subgraph alignment is embedded in a GAD framework whose final objective also depends on reconstruction and anomaly-specific scoring. It is not evidence that the same subgraph-subgraph objective improves ordinary homophilous node classification or can replace the project's node-level negative objective.

The paper's abstract reports up to 6.36% improvement on ACM for its anomaly-detection setting. This is an author-reported GAD result, not a node classification gain.

No code was executed or reproduced in this review.