# GBGCL — Multi-Granularity Graph Contrastive Learning Framework via Granular Ball on Heterogeneous Graphs

Guan Wang, Shuyin Xia, Cheng Tan, Chao Huang, Sen Zhao, Yi Liu, Yi Wang, Wei Wang, Guoyin Wang, Xinbo Gao. *IEEE Transactions on Pattern Analysis and Machine Intelligence* 48(11), 14828–14841, November 2026. [DOI](https://doi.org/10.1109/TPAMI.2026.3720194) · [IEEE record](https://ieeexplore.ieee.org/document/11644145) · [PubMed record](https://pubmed.ncbi.nlm.nih.gov/42566369/).

**Evidence status: official publisher/PubMed bibliographic record and abstract checked; full text, equations, algorithm, code and evaluation details not obtained.** This note records only the publisher-confirmed method outline and its task boundary.

## 1. Research task and method outline

GBGCL targets graph contrastive learning on heterogeneous graphs. The authors argue that a graph can contain local regions at different granularities, and that nodes connected within a local region may share useful semantic information even when they do not belong to the same class.

The abstract confirms the following method organization:

1. An adaptive granular-ball augmentation strategy identifies homogeneous regions at multiple granularities.
2. Nodes belonging to the same granular ball are treated as positive pairs.
3. Nodes belonging to different granular balls are treated as negative pairs.
4. Original graph node features and semantic information from feature-space similar nodes are integrated.
5. Multiple objectives are jointly optimized to learn node representations.

The accessible abstract does not specify how granular balls are constructed, whether they overlap, how their granularity changes, the exact node/group losses, the negative candidate pool, or the final representation readout. These details must not be inferred.

## 2. Relation to the project

GBGCL is a recent example of using multi-granularity node groups to determine positive and negative roles. It reinforces that group membership need not be a fixed, one-scale partition.

However, the paper explicitly targets heterogeneous graphs and motivates positive pairs among locally connected nodes that may belong to different classes. The current project targets general real homophilous attributed graphs. Therefore GBGCL is an adjacent multi-granularity method, not direct evidence that the same grouping strategy is appropriate for this project.

It should be compared with CAP, MGDRL, TriCL, HPoolGCL, DPCAC and other group/member methods if the granular-ball construction and member-level training become relevant. Its exact relation to overlapping groups and the traditional node-instance negative pool remains unverified.

## 3. Current use

Use GBGCL as evidence that adaptive multi-granularity grouping remains an active research direction in 2026. Do not claim that granular-ball grouping itself is a new contribution, and do not transfer its heterogeneous-graph results to homophilous node classification.

No code was run and no experiment was reproduced.
