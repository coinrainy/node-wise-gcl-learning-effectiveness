# GCLPS — Semantic Enhancement in Graph Contrastive Learning by Combining Topology and Features

Bowen Mao, Wenjun Wang, Wei Yu, Qiang Tian, Wenkai Wang, Jiye Liu, Han Bao, Nannan Wu. *Applied Soft Computing* 2026, Article 114773. DOI: [10.1016/j.asoc.2026.114773](https://doi.org/10.1016/j.asoc.2026.114773). [ScienceDirect abstract and method preview](https://www.sciencedirect.com/science/article/abs/pii/S1568494626002218).

**Evidence status: official abstract and publisher method snippet checked; full paper/author code not obtained.** The main positive-pair construction is visible, but exact formulas, loss denominator, hyperparameter protocol, ablations and frozen readout remain unverified.

## 1. Research problem

GCLPS argues that the usual rule—same node across two augmented views is positive, different nodes are negative—can create semantic drift:
- a node's two augmented representations may no longer be authentic positives;
- different nodes can have similar semantics but are treated as negatives.

The paper proposes Semantic-Aware Graph Contrastive Learning with Positive Sampling, using both topology and feature information to mine additional node-node positive pairs.

## 2. Positive-pair construction confirmed by the publisher preview

The publisher's abstract and method snippet describe two steps: graph augmentation and positive sampling. Two augmented graph views are encoded by a shared GNN.

### 2.1 Topology-based positive set

For each node, its one-hop neighbors in the original graph are selected as additional positive pairs. This is a structural local-dependence prior, not a learned community assignment.

### 2.2 Feature-based positive set

For nodes in the augmented views:
- extract each node's k-hop subgraph;
- use k-hop neighborhood feature aggregation to combine node features and structure;
- represent nodes using subgraph-level graph kernels;
- compute pairwise similarity and select pairs above a threshold.

The subgraph/kernel representation is used to score node-node relationships. The preview does not describe a separate subgraph embedding contrastive objective.

### 2.3 Intersection and negatives

The final positive-pair set is the intersection of topology-based and feature-based positive sets. The publisher preview explicitly states that the remaining node pairs in the two views are treated as negatives and used to calculate the contrastive loss.

Thus GCLPS is a multi-positive node-node contrastive method whose positive-pair decision uses a subgraph-level feature/structure representation. It is not a node-subgraph or subgraph-subgraph contrastive objective.

## 3. Author-reported evaluation

The publisher reports six benchmark datasets:
- citation networks: Cora, CiteSeer, PubMed;
- product co-purchase networks: Amazon Computers, Amazon Photo;
- co-authorship network: Coauthor-CS.

The publisher abstract reports improvements over most state-of-the-art baselines on downstream graph tasks. The full task list, numerical results, ablations, train/validation/test protocol and linear-probe details were not available in the accessible preview.

## 4. Relation to existing W005-E/B assets

- **SPGCL:** both alter the positive set while retaining other real node pairs as negatives in the described objective. SPGCL samples original edges using low-energy feature similarity; GCLPS intersects original one-hop topology candidates with feature-similar pairs scored by k-hop subgraph kernels.
- **GPS:** selects positive counterparts using multiple node-level similarity indicators (centrality, topology distance, neighborhood overlap and semantic distance); GCLPS uses an explicit intersection of a one-hop topology candidate set and a subgraph-kernel feature set.
- **HEATS:** constructs a global self-expressive block affinity and optimizes it jointly with contrastive learning; GCLPS uses a pairwise positive set from two evidence sources.
- **FCGL:** uses fuzzy community membership overlap to continuously weight node relationships; GCLPS selects discrete positive pairs.
- **SAMCL:** uses EMD to align two subgraph distributions and has a separate node-subgraph objective; GCLPS uses k-hop subgraph kernels only to decide which node pairs become positives.

## 5. Project fit and evidence limits

GCLPS is a direct ordinary attributed-graph node GCL candidate and its publisher preview explicitly states that the remaining node pairs are negatives. This is closer to the project's traditional real-node negative requirement than SAMCL.

Still unverified:
- exact loss denominator and whether every remaining real node is included symmetrically in both anchor directions;
- whether true labels or class counts enter any pretraining or model-selection step;
- the exact graph-kernel definition and whether its similarity is normalized;
- the exact augmentation and threshold selection protocol;
- final frozen node representation and linear evaluation;
- author code and implementation fidelity.

**Current judgement:** GCLPS is a high-priority direct method for E1/E2 and B cross-reference because it couples a topology-defined positive set with a feature/structure-derived subgraph-kernel positive set, then uses their intersection. It should not be misclassified as a subgraph-level contrastive objective merely because it uses k-hop subgraph kernels.

No code was run or experiment reproduced in this review.