# PGCL — Prototypical Graph Contrastive Learning

Shuai Lin, Chen Liu, Pan Zhou, Zi-Yuan Hu, Shuojia Wang, Ruihui Zhao, Yefeng Zheng, Liang Lin, Eric Xing, Xiaodan Liang. *IEEE Transactions on Neural Networks and Learning Systems* 35(2), 2747–2758, 2024 (early accepted version 2022). DOI: [10.1109/TNNLS.2022.3191086](https://doi.org/10.1109/TNNLS.2022.3191086) · [Full paper PDF](https://www.atailab.cn/seminar2022Fall/pdf/2022_IEEE_Prototypical%20Graph%20Contrastive%20Learning.pdf) · [Author code](https://github.com/ha-lins/pgcl).

**Evidence status: full paper core method, Algorithm 1, Eq. (4)–(15), and main unsupervised graph-classification protocol checked.** This is a graph-level method, not a node-level attributed-graph method. It is included as a complete cross-granularity reference for how group assignments and individual negative instances jointly participate in contrastive learning.

## 1. Research problem and complete learning process

PGCL addresses sampling bias in graph-level contrastive learning: uniform negatives may include graphs with semantic structures similar to the query. Its framework jointly learns graph representations and a prototype-based partition of the graph-instance distribution.

1. **Two graph observations:** each input graph is independently augmented twice and encoded by a shared GIN encoder and projection head, producing two graph representations.
2. **Learnable prototypes:** a trainable prototype matrix assigns each graph representation to K prototypes through a softmax. The paper uses K=10 in its experiments.
3. **Cross-view assignment consistency:** the assignment of one augmentation predicts the assignment of the other. A swapped cross-entropy objective aligns assignments across views.
4. **Balanced assignment:** Sinkhorn optimal transport constrains the minibatch assignments to be evenly distributed across prototypes, avoiding the trivial solution in which all graphs select one prototype.
5. **Negative selection by group:** for a query graph, graphs assigned to the same prototype are excluded from its negative set; graphs assigned to other prototypes remain eligible as negatives.
6. **Negative weighting by group relation:** each remaining negative instance receives a weight based on the distance between its prototype and the query's prototype. The paper uses a Gaussian function centered at the mean prototype distance, so negatives from groups at moderate prototype distance receive larger weights, while very close and very distant prototype groups receive smaller weights.
7. **Joint training:** the reweighted instance-level contrastive objective and the cross-view assignment-consistency objective are optimized together with the encoder and prototypes. The paper initially freezes prototypes for a few epochs, then includes them in optimization.

The total objective is:
[
mathcal L=mathcal L_{mathrm{reweighted}}+lambdamathcal L_{mathrm{consistency}}.
]

For each query, the reweighted negative term is:
[
sum_{j
e i}mathbf 1[c_i
e c_j],w_{ij}exp(z_i^	op z_j'/	au),
]
where the group indicator masks same-prototype instances, and (w_{ij}) is determined by the distance between the query and candidate prototypes. The individual graph-instance similarity remains in the exponential term. Thus PGCL separates (a) which prototype groups can supply negatives, (b) how strongly a group pair contributes, and (c) how similar each individual negative instance is to the query.

## 2. What is important for the current project

PGCL provides a clear prior-art example of coarse-to-fine negative organization:
- group assignment determines whether a candidate instance is eligible as a negative;
- query-to-candidate prototype distance adjusts the negative contribution at the group-relation level;
- the query-to-instance similarity still determines the individual negative logit.

Therefore, the general idea “group relation controls negative participation while individual similarity controls the instance-level contrast” is not new as an abstract principle. It already appears in a mature graph-level GCL method.

However, PGCL's learning unit is an entire graph instance. Its prototype assignments and graph-level semantics cannot be assumed to transfer to nodes in one attributed graph. The node-level problem has a different candidate structure: each anchor competes with other nodes that share one graph's topology, may be connected by edges, and may occupy overlapping local roles.

## 3. Relation to node-level methods

- **NML-GCL:** learns an anchor-conditioned negative metric over individual node candidates and alternates between metric and encoder updates. It does not introduce an explicit prototype-group consistency objective like PGCL.
- **DPCAC:** is a direct node-level prior. It uses two clustering perspectives and adaptive contrast at node and group levels. This makes it a closer comparison than PGCL for any node-level hierarchical negative design.
- **GRAIL:** organizes hard negative candidates by pseudo-clusters, samples from non-anchor clusters, and proposes a balanced contrastive loss. Its core loss implementation is incomplete in the public repository, so the exact relationship to PGCL's prototype-distance weighting cannot be fully reconstructed.
- **ProGCL/AUGCL:** estimate individual negative reliability or uncertainty and alter the negative contribution without PGCL's explicit query-to-prototype group-distance weighting.
- **RELGCL:** compares sets of node instances using relative similarity preservation; it does not learn prototype assignments to partition a batch of graph instances.

## 4. Project boundary and evidence

PGCL's experiments concern unsupervised graph-level representation learning and downstream graph classification, using graph augmentations, GIN, projection heads and SVM evaluation. It is not evidence for frozen node-level linear classification on real homophilous attributed graphs. Its K=10 prototype count is a method hyperparameter, not the number of true classes in the reported experiments.

No author code was run or reproduced in this review. No PGCL result is transferred to the project.

## 5. Research implication

The current working idea of factoring a node's negative distribution into a group-level mass and a member-level conditional weight is insufficient by itself. For any flat normalized negative distribution (m_{ij}) over a partition of candidates into groups (B), it can be written exactly as:
[
q_{iB}=sum_{jin B}m_{ij},qquad
r_{ijmid B}=rac{m_{ij}}{q_{iB}},qquad
m_{ij}=q_{iB}r_{ijmid B}.
]
Substituting this factorization into the NML-GCL negative sum leaves the original objective unchanged. It is a factorization of the same distribution, not a new contrastive target. PGCL further shows that group-conditioned negative selection and group-distance weighting are already established at graph level, while DPCAC covers node/group adaptive contrast directly.

A worthwhile node-level development must therefore change more than the parameterization of negative weights. It must introduce a distinct, meaningful group-level learning role or a genuinely different way for multiple node members to jointly provide negative evidence, and show how this differs from DPCAC, GRAIL, PGCL, ProGCL and NML-GCL. The current note does not claim such a method has already been found.
