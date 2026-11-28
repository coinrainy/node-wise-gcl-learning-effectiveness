# AUAR — Towards Alignment-Uniformity Aware Representation in Graph Contrastive Learning

Rong Yan, Peng Bao, Xiao Zhang, Zhongyi Liu, Hui Liu. WSDM 2024, pp.873–881. DOI: [10.1145/3616855.3635789](https://doi.org/10.1145/3616855.3635789). [Official WSDM proceedings](https://www.sigweb.sigweb.hosting.acm.org/toc/wsdm24.html) · [Accessible full-text copy](https://www.researchgate.net/publication/378732158_Towards_Alignment-Uniformity_Aware_Representation_in_Graph_Contrastive_Learning).

**Evidence status: full main-paper text and core equations/experiments checked; supplementary appendix B.1 and confirmed author implementation not obtained.** This document expands the earlier AUAR mechanism note in the [2026-11-26 experiment–literature cross-integration report](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/PHASE4_EXPERIMENT_LITERATURE_CROSS_INTEGRATION_2026-11-26.md). It does not claim a new discovery of AUAR.

## 1. Research problem and framework

AUAR argues that conventional GCL depends on random graph augmentation to form positives and indiscriminate negative sampling to promote uniformity. It proposes a two-channel representation framework without random graph-view augmentation:
- a **Graph Mask Convolutional Network (GMCN)** produces one node representation channel and learns which existing neighbor messages should be retained;
- an **Adaptive Graph Signal Filter (AGSF)** produces another node representation channel, using clustering-derived pseudo-labels to mix low- and high-frequency signals;
- an alignment–uniformity objective aligns the two node channels and the node with a cluster centroid, while regularizing node–centroid distances.

The two channels are different learned processing paths on the same graph, not two randomly augmented graphs. The method still changes message propagation through a learned mask and frequency filtering; “without graph augmentation” should not be read as “without any change to graph propagation.”

## 2. GMCN: learnable neighbor-message mask

The paper starts from a PPR/teleport-style propagation rule:
\[
H^{(k+1)}=(1-\alpha)\hat A H^{(k)}+\alpha X,
\qquad
\hat A=D^{-1/2}AD^{-1/2}+I.
\]

It then introduces a learnable mask \(M\):
\[
H=\sigma\left((1-\alpha)(M\odot\hat A)H^{(k)}+\alpha X\right)\Theta.
\]

The stated mask objective makes \(M\) approximate \(\hat A\odot(HH^\top)\) under a Frobenius-norm penalty. The paper also describes nonnegative projection and thresholding to obtain a mask. Thus GMCN learns which existing propagation links are useful according to current representation similarity, rather than sampling an independent graph view.

## 3. AGSF: cluster assignment guides low-/high-frequency signal mixing

### 3.1 Centroid initialization and soft assignment

A two-layer GCN produces node representations \(z_i\). The \(C\) cluster centroids \(\{\mu_c\}\) are initialized by K-means and then described as being updated by backpropagation.

The soft assignment is distance-based:
\[
P_{ic}=
\frac{(1+\|z_i-\mu_c\|_2)^{-1}}
{\sum_{c'}(1+\|z_i-\mu_{c'}\|_2)^{-1}}.
\]

A sharpened target distribution is then formed:
\[
T_{ic}=
\frac{P_{ic}^2/\sum_j P_{jc}}
{\sum_{c'}P_{ic'}^2/\sum_jP_{jc'}}.
\]

The paper defines a KL objective \(L_c=KL(T\|P)\) for optimizing soft assignments and centroids. It also defines hard pseudo-labels:
\[
\hat y_i=\arg\max_c P_{ic}.
\]

**Evidence boundary:** the main text refers to Appendix B.1 for centroid updating, but that appendix was not obtained. The final stated overall objective in Eq. (20) is \(L=L_{\mathrm{align}}+L_{\mathrm{uniform}}\), while \(L_c\) is separately introduced as the clustering-layer optimization objective. Whether \(L_c\) is jointly included, optimized in a separate stage, or alternated is not fully specified in the accessible main text. No code was found to resolve this.

### 3.2 Hard pseudo-labels change how neighbors contribute

For adjacent nodes, the paper defines \(q_{ij}=1\) if \(\hat y_i=\hat y_j\), and \(0\) otherwise. This is a hard same-pseudo-cluster indicator, not the original soft assignment probability.

The graph signal filters are:
\[
F_L=\omega I+D^{-1/2}AD^{-1/2},
\qquad
F_H=\omega I-D^{-1/2}AD^{-1/2}.
\]

They produce low- and high-frequency components \(s_i^L\) and \(s_i^H\). The AGSF output is described as:
\[
s_i=\omega x_i+
\left(\frac{\sum_{j\in N_i}q_{ij}}{d_i}\right)s_i^L+
\left(1-\frac{\sum_{j\in N_i}q_{ij}}{d_i}\right)s_i^H.
\]

Therefore, the proportion of neighbors sharing the target's current pseudo-cluster determines the low-/high-frequency mixture:
- more same-pseudo-cluster neighbors increases the low-frequency contribution;
- fewer same-pseudo-cluster neighbors increases the high-frequency contribution.

A two-layer GCN then processes \(S=\{s_i\}\) to produce the second node representation channel \(Z\).

**Important distinction:** \(P\) is soft and distance-based; \(Q\) is hard and obtained after argmax. The filter uses \(Q\), not a fully differentiable soft edge weight. The cluster assignments therefore affect the forward representation through a discrete gate. Changes in \(z\) and \(\mu\) can change \(P\), and then \(Q\), in subsequent forward passes, but gradients do not pass through the argmax operation itself.

## 4. Alignment, uniformity and the real-node negative pool

The paper describes three terms:

1. **Intra-alignment:** pull a node representation \(z_i\) toward its assigned centroid.
2. **Inter-alignment:** align the same node across the GMCN and AGSF channels. The denominator sums over \(j=1,\ldots,N\):
   \[
   L_{\mathrm{inter}}=-\frac{1}{N}\sum_i
   \log\frac{\exp(\mathrm{sim}(h_i,z_i))}
   {\sum_{j=1}^{N}\exp(\mathrm{sim}(h_i,z_j))}.
   \]
   Thus, although the paper says it does not perform negative *sampling*, the inter-alignment objective does compare each anchor with the representations of all other real nodes in the denominator. It is not accurate to classify AUAR as wholly negative-free. The uniformity component is centroid-based, but the inter-channel alignment still has an all-node contrastive denominator.
3. **Centroid uniformity:** the paper defines a log-average of \(\exp(-2\|z_i-\mu_c\|_2^2)\) over nodes and centroids, intended to push node representations away from centroids and improve global spread.

The paper's accessible text renders Eq. (16) with a leading negative sign before the squared-distance term, while the surrounding prose says to narrow the distance between each node and its assigned centroid. If interpreted as a minimized loss, these directions conflict. Without the original formula image or author code, this sign should be treated as an unresolved source/notation issue rather than silently corrected.

There is also a conceptual interaction to check: Eq. (19) sums over every node–centroid pair and does not visibly exclude a node's assigned centroid, while intra-alignment pulls the node toward that assigned centroid. The two objectives therefore appear to compete on at least that pair under the printed formula. This is a formula-level observation, not an experimentally verified failure.

## 5. What the cluster feedback actually changes

The AUAR cluster layer is not merely a downstream clustering head:
- current node representations determine soft assignments \(P\);
- centroids are learnable parameters and are updated through backpropagation as described by the paper;
- hard assignments \(Q\) determine the low-/high-frequency mixture used to form the AGSF channel;
- the resulting representation participates in node-centroid alignment, inter-channel node alignment and centroid uniformity;
- changes in the encoder and centroids can alter later assignments and therefore later signal filtering.

This forms a representation–group–representation feedback loop. However, the edge-level gating is hard, and the exact role of the separately defined \(L_c\) in the final optimization remains unclear.

## 6. Author-reported evaluation

The paper evaluates Cora, CiteSeer and PubMed. It reports:
- GMCN: 500 epochs, Adam learning rate 0.001, early-stop tolerance 50;
- AGSF: up to 300 iterations, Adam learning rate \(3\times10^{-4}\);
- five independent runs followed by a logistic classifier.

Reported node-classification accuracy is 87.3% / 74.2% / 81.5% on Cora / CiteSeer / PubMed. The paper reports ablations where removing AGSF, inter-alignment, intra-alignment or uniformity reduces accuracy. These are author results under their stated protocol, not a reproduction under this project's frozen-linear evaluation.

The paper lists dataset class counts (7/6/3), but the accessible main text does not explicitly establish whether the clustering-layer \(C\) is set independently of the true class count. The source also does not make the precise frozen-readout protocol fully explicit. These remain task-compatibility questions.

## 7. Relation to W005-E group-formation assets

| Method | How groups are formed | How group information changes node learning |
|---|---|---|
| gCooL | Learnable centers with DeCA; hard assignments from detached node representations | Node–community objective and DeCA update centers; assignment is recomputed as representations evolve, but the assignment path itself is not differentiable in the inspected code |
| HomoGCL | K-means centers recomputed from current original-graph representations; soft assignment similarities | Differentiable assignment similarity weights neighbor-positive terms and an edge homophily objective, sending gradients back through the assignment scores to node representations |
| DPCAC | One learnable-center soft assignment from detached representations plus a second K-means partition | Cross-view co-membership changes real-node negative weights; node–community objectives use detached group keys; the direct community objective decays early while assignments and negative weights continue to be recomputed |
| MCGRL | K-means partitions for each of three topologies | Group membership revises local graphs and cross-topology group matching creates community objectives; true class count is used as the number of clusters in the paper |
| AUAR | K-means initialization followed by learnable centroids, soft \(P\), and hard pseudo-label \(Q\) | \(Q\) controls low-/high-frequency signal mixing; centroids and node representations participate in alignment/uniformity objectives |

The key comparison is not simply “hard versus soft clustering.” It is the complete feedback path:
- whether current node representations change future assignments;
- whether gradients pass through the assignment scores;
- whether groups change message aggregation, node-pair weights, or group-level objectives;
- whether the group representation itself sends gradients back to its members;
- whether real-node negatives remain in the instance-level objective.

## 8. Project fit and independent assessment

AUAR is a direct node-level GCL paper and its inter-alignment denominator uses all real node representations as candidates, despite the phrase “without negative sampling.” The method does not use random graph augmentation, but it does substantially alter propagation through GMCN and AGSF. The described training objectives use learned cluster assignments rather than true labels; however, the number of clusters \(C\), the exact role of \(L_c\), the Eq. (16) sign and the final frozen-readout protocol remain unresolved.

**Current judgement:** AUAR is a useful and relatively direct example of jointly learning cluster prototypes and node representations, with pseudo-cluster relations changing how neighbors contribute to the representation. It cannot yet be treated as a fully verified project-compliant baseline. Its value to M10 is the explicit feedback mechanism, not a claim that centroid alignment or uniformity is a new research gap.

No author code was located or run. No experiment was reproduced in this review.