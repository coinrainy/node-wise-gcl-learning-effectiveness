# GL-GCL — Global Augmentation and Local-aware Multi-view Graph Contrastive Learning

Wen Li, Kairong Li, Kai Yang. *Physica A: Statistical Mechanics and its Applications* 673 (2025), Article 130685. DOI: [10.1016/j.physa.2025.130685](https://doi.org/10.1016/j.physa.2025.130685). [ScienceDirect article preview](https://www.sciencedirect.com/science/article/abs/pii/S0378437125003371) · [SSRN preprint record](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5204581).

**Evidence status: partial.** Publisher abstract/preview and SSRN metadata/abstract establish the overall architecture and four named contrastive perspectives. The 16-page SSRN PDF and publisher full text were inaccessible in this review; no confirmed author implementation was located. Do not infer exact denominators, positive/negative pools, loss weights, full training procedure, or final frozen readout from the abstract.

## 1. Research problem

The authors argue that existing GCL does not sufficiently model both global graph structure and local subgraph semantics, especially subgraph-to-subgraph relationships. GL-GCL is proposed to combine original and globally augmented graph levels, with local and global views at each level.

## 2. Framework confirmed by available sources

### 2.1 Two graph levels

- Level 1 is the original graph.
- Level 2 is a global-structure graph generated using graph augmentation.
- The publisher preview's conclusion snippet specifies that KNN is used to ensure each node has at least \(k\) neighbors when constructing the global-structure graph.
- The same preview specifies that PPR is used to construct local subgraphs for target nodes in both the original and global-structure graphs.

The exact augmentation candidates, ranking criteria, KNN construction, PPR thresholds, and subgraph sampling settings are not available in the accessible source.

### 2.2 Local representations

For each target node, GL-GCL constructs a semantic subgraph using node rankings; the selected subgraph is not restricted to first-order neighbors.

- Target-node embeddings are obtained by feeding the target nodes/subgraph inputs through a shared GNN encoder.
- A subgraph-level embedding is formed by average pooling the subgraph's node representations.

The available preview does not establish whether the target node is included in the pooled set in every path, how subgraph sizes are normalized, or whether the pooled embedding is projected separately.

### 2.3 Global representations

The global view uses a shared GNN encoder and an MLP to obtain node embeddings from the global-structure graph. The source describes the GNN encoder as shared across the framework; the exact parameter-sharing map and projection-head placement require the full paper.

### 2.4 Four contrastive perspectives

The abstract and article preview explicitly list four levels of comparison:

1. Global-level node–node contrast.
2. Local-level node–node contrast.
3. Local-level node–subgraph contrast.
4. Local-level subgraph–subgraph contrast.

The authors describe these as a multi-level contrastive loss maximizing common information between similar instances at multiple scales.

**Important evidence limit:** the source preview does not reveal the exact positive pair mapping, negative candidate pool, denominator, symmetry/direction, temperature, loss normalization, or weighting among the four terms. It is therefore not verified that all four objectives retain the full traditional real-node negative pool.

## 3. Author-reported evaluation

The publisher and SSRN abstracts report experiments on six real-world benchmark datasets for node classification and link prediction, and state that GL-GCL outperforms supervised and unsupervised baselines.

The accessible source does not expose the complete dataset list, numerical tables, ablations, pretraining label/class-count use, linear-probe protocol, or test-set selection rules. These claims must remain author-level abstract statements, not verified evidence of frozen linear classification under this project's protocol.

## 4. Relation to existing W005-E assets

| Method | Actual object organization | Difference from GL-GCL |
|---|---|---|
| GSC | Matches members and internal relations of original/generated subgraphs using Wasserstein and Gromov–Wasserstein distances | It compares member sets through transport; GL-GCL explicitly names pooled subgraph embeddings and node–subgraph/subgraph–subgraph contrast |
| FOSSIL | Fused Gromov–Wasserstein subgraph matching plus a real-node contrastive objective, with two-step parameter updates | FOSSIL does not simply mean-pool each subgraph and contrast the pooled vectors; it has an explicit node task |
| STAR | DeepSets-style set function builds a representation from a retrieved member subset; set InfoNCE is jointly learned with node identity contrast | STAR's set function enters final readout; GL-GCL's available description uses average pooling for local subgraph embeddings and four multi-level contrastive perspectives |
| N2N | Aggregates a node's neighborhood into a neighborhood representation and compares node/neighborhood objectives | GL-GCL adds explicit cross-level node–subgraph and subgraph–subgraph tasks, not just node versus aggregated neighborhood |
| NCLA | Each neighbor node separately participates in multi-head node contrast | GL-GCL also uses subgraph pooled objects, while NCLA keeps neighbors as separate node instances |
| M3SGCL | Multi-scale high-order/global subgraph views with online/target Siamese encoders and multiple subgraph-level paths; negative pool remains unverified | Both involve multi-scale subgraph learning, but the available GL-GCL description explicitly combines two graph levels, local/global views and four named objectives |
| CGKS | A graph pyramid of coarse-grained graph views, with pairwise contrast between coarse views | CGKS contrasts coarse graph scales; GL-GCL's available description includes node and local-subgraph objects at each of two graph levels |

These comparisons describe the documented learning objects, not a claim that the methods share the same losses or are direct descendants.

## 5. Project fit and independent assessment

GL-GCL is a direct graph contrastive learning paper with node-classification evaluation, and it is relevant to the E2/E4 question of how node, subgraph, and broader graph objects can jointly participate in learning.

However:
- Graph augmentation is a central component; it should be studied as part of the full method, not adopted as the default research direction.
- The four objectives' actual negative pools are unknown.
- Whether pretraining uses labels or class counts is not verified.
- Whether the reported node classification is frozen linear evaluation is not verified.
- The final node representation/readout and test-set selection protocol are not verified.
- The four losses' gradient interactions cannot be reconstructed from the abstract.

**Current judgement:** GL-GCL is a useful partial-evidence example of explicitly coupling node–node, node–subgraph and subgraph–subgraph tasks across original/augmented graph levels. It cannot yet be treated as a fully understood method, a project-compliant baseline, or evidence that these four tasks improve frozen node classification.

## 6. Priority evidence to obtain

1. Full paper sections for exact positive/negative pairs and all four loss equations.
2. Dataset list, pretraining protocol, class-count use and final node readout.
3. Ablations isolating each task and their interaction.
4. Author code or supplementary implementation, if available.
5. Whether the subgraph–subgraph task compares corresponding PPR subgraphs across graph levels or uses a broader candidate pool.

No code was run and no experiment was reproduced in this review.