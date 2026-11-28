# Multi-Scale Self-Supervised Graph Contrastive Learning With Injective Node Augmentation

Haonan Zhang, Yuyang Ren, Luoyi Fu, Xinbing Wang, Guihai Chen, Chenghu Zhou. *IEEE Transactions on Knowledge and Data Engineering* 36(1), 2024, pp. 261–274. DOI: [10.1109/TKDE.2023.3278463](https://doi.org/10.1109/TKDE.2023.3278463). [IEEE Xplore abstract](https://ieeexplore.ieee.org/abstract/document/10130468) · [ResearchGate metadata/abstract](https://www.researchgate.net/publication/370969527_Multi-Scale_Self-Supervised_Graph_Contrastive_Learning_With_Injective_Node_Augmentation).

**Evidence status: abstract-level mechanism only.** IEEE's abstract and author metadata confirm the three granularities and the role of injective node augmentation. The full paper and author implementation were not obtained in this review; exact objectives, negative pools, label/class-count use, and frozen readout remain unverified.

## 1. Research problem

The authors argue that random graph-view sampling can produce overly similar views and incomplete node contextual information. They propose trainable injective node augmentation using subgraphs consisting of each node and its neighbors.

## 2. Framework confirmed by available abstract

The abstract describes three granularities:
1. **Subgraph-level:** contrast between augmented and original node views, intended to improve node discrimination.
2. **Graph-level:** a global-context objective derived from the original graph.
3. **Node-level:** a local-context objective derived from the original graph.

The method is evaluated on four real-world datasets for node classification, according to the abstract.

## 3. What remains unverified

- The exact injective augmentation mapping and its proof assumptions.
- The precise positive and negative objects for each of the three objectives.
- Whether the graph-level objective uses a graph summary, global node candidates, or another object.
- Whether the node-level objective uses all real nodes as negatives.
- Whether the three losses share an encoder and how their gradients interact.
- Whether labels/class counts enter pretraining.
- The final frozen node representation and linear evaluation protocol.
- The datasets, numerical results and component ablations.
- Author code and implementation fidelity.

## 4. Relation to existing W005-E assets

The paper is relevant to E4 and E2 because it combines subgraph, graph-global and node-local learning. It differs conceptually from:
- **GL-GCL:** GL-GCL uses original and globally augmented graph levels, with four named node/node-subgraph/subgraph-subgraph perspectives; the TKDE abstract describes injective node augmentation and three granularity objectives.
- **CGKS:** CGKS contrasts coarse-grained graph views in a graph pyramid; this paper's abstract emphasizes node-induced subgraphs and graph/node context.
- **N2N/NCLA:** those focus on node-neighborhood comparisons; this paper adds a subgraph augmentation objective and a graph-level context objective.
- **M3SGCL:** M3SGCL uses high-order/global subgraph views with online/target encoders; the TKDE paper's abstract emphasizes injective node augmentation and original-graph node/graph contexts.

These are abstract-level distinctions only; the complete objectives are required before detailed comparison.

## 5. Current judgement

This is a direct and important cross-granularity GCL lead, but not yet a fully understood method or a project-compliant baseline. The phrase "multi-scale" does not tell us whether the graph-level and node-level tasks preserve traditional real-node negatives, nor whether the final evaluation is frozen linear classification.

No code was run and no experiment was reproduced in this review.