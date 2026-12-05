# ConGM — Contrastive Graph Matching for Graph Self-Supervised Learning

Hongxiang Lin, Lei Wang, Huiying Hu, Xiaoqing Lyu. *Proceedings of the 34th ACM International Conference on Information and Knowledge Management (CIKM 2025)*, pp. 1809–1818. Published 10 November 2025. DOI: [10.1145/3746252.3761312](https://doi.org/10.1145/3746252.3761312). [ACM record](https://doi.org/10.1145/3746252.3761312), [official CIKM 2025 proceedings program](https://cikm2025.org/program/proceedings).

**Evidence status:** The ACM record and official CIKM proceedings program confirm the bibliographic information and abstract. The full paper was not obtained in this review; exact equations, algorithms, ablations, datasets, evaluation protocol and frozen-node readout are therefore unverified. A publicly discoverable repository [ConGMdemo/ConGM](https://github.com/ConGMdemo/ConGM) was inspected statically, but its ownership by the paper authors and correspondence to the final paper are not established. No code was run.

## 1. Confirmed contribution from the official abstract

The paper proposes Contrastive Graph Matching (ConGM) to address the mismatch between how GNNs aggregate neighboring nodes and how traditional GCL treats other nodes as negatives.

The official abstract identifies three components:
1. **Linear node matching**.
2. **Quadratic edge alignment**.
3. **Bi-level negative sample selection** for the edge-alignment task.

The authors state that the node- and edge-level matching mechanisms allow some neighboring nodes to play both positive and negative roles, rather than uniformly treating all neighboring nodes as negatives. The edge-alignment negative selection is designed to address the imbalance between positive and negative edge samples.

The abstract does not establish the exact matching matrices, edge-pair labels, candidate pools, or whether the method is a direct node-level pretraining method under a frozen linear-evaluation protocol. Do not infer these details from the component names.

## 2. What makes this paper relevant

ConGM is an important recent prior-art boundary because it explicitly combines node matching with edge matching. It means that a future method cannot claim novelty merely by saying that node identity comparisons and structural edge comparisons should be learned together, or that neighboring nodes may play different positive/negative roles in different objectives.

A useful distinction from other edge-centric methods is visible at the level of the stated design:
- **AFECL (AAAI 2025):** one graph view; an edge representation is built by concatenating its endpoint node embeddings; two edges sharing an endpoint are positive, while other edges are negative. The method contrasts edge instances and does not retain a separate conventional node-instance InfoNCE objective. See [AFECL.md](AFECL.md).
- **ConGM (CIKM 2025):** the abstract explicitly describes linear node matching together with quadratic edge alignment and a two-level hard-negative selection strategy. This is a joint node/edge matching design, not simply AFECL's line-graph edge contrast.
- **GSC/FOSSIL:** compare subgraphs as sets of member-node representations and internal structures. Their matching unit is a sampled subgraph, not an edge pair. FOSSIL also includes a separate node-instance contrastive objective. See [GSC.md](GSC.md) and [FOSSIL.md](FOSSIL.md).

The shared research insight is that preserving a relation between two nodes does not always require directly pulling the two endpoint node embeddings together. A relation or edge can itself be the object whose correspondence is learned. This is a researcher interpretation, not a claim that ConGM's exact objective has been verified.

## 3. Static inspection of the discoverable public repository

The repository root contains `README.md`, `model.py`, `train.py`, `augmentation.py`, `eval.py`, `eval_utils.py`, `config.yaml` and dataset loaders. The README describes random-walk subgraph views, but it does not identify the paper authors or explicitly link this repository to the CIKM paper. The following are code observations only; they do not establish the paper's actual implementation.

The visible code has material inconsistencies:
- `ConGM.forward(view1, view2, A1, A2, ...)` refers to `Au` and `Av`, which are not defined in the method, rather than using its `A1` and `A2` arguments.
- `train.py` passes `views1.batch` and `views2.batch` as the third and fourth arguments; these are PyG batch-assignment vectors, not adjacency matrices.
- `graph_matching_loss` is defined but is not called by the visible `forward` method.
- The visible GCN returns a two-dimensional node-embedding matrix for a PyG batch, while `edge_contrastive_loss` uses three-dimensional batch operations such as `transpose(1, 2)`.
- The visible `ConGM` class has no `embed` method, although `eval_utils.eval` calls `model.embed(data)`.
- The README references `test_runs.py`, but that file is absent from the inspected repository root.

These inconsistencies mean the repository cannot be used as evidence that the paper's stated node/edge matching framework has been faithfully implemented. They may reflect an incomplete demo or a code snapshot that does not correspond to the final paper. No execution was attempted.

## 4. Project relevance and unresolved questions

ConGM is relevant to direction one because it makes the role of a neighboring node depend on whether the comparison concerns node matching or edge matching. It is relevant to direction three insofar as graph views/subgraphs and their internal edge relations may form the objects being matched. However, the exact extent of that relationship remains unknown until the full paper is read.

Before considering any method development based on this work, the following must be verified from the paper itself:
- How are the two graph views or subgraphs sampled, and how are node identities matched?
- What exactly is the linear node-matching objective and its positive/negative candidate pool?
- How are edge correspondences derived from node matches in the quadratic alignment objective?
- Which edge pairs are positive, ordinary negative, or hard negative?
- How does the bi-level negative selection estimate and select hard negatives?
- How do the node and edge objectives jointly update the encoder?
- What representation is used for downstream node classification, and is it frozen?
- Are labels or the true class count used anywhere in pretraining or checkpoint selection?

Until these points are verified, ConGM is a confirmed recent prior-art lead, not a fully audited baseline or a project-compliant method. No Suitable experiment or training was performed.
