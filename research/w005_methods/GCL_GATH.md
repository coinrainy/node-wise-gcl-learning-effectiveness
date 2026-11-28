# GCL-GATH — Graph Contrastive Learning with Adaptive Graph Augmentation and Topology-Feature-Level Homophily

## Bibliographic information

- **Authors:** Shuo Sun, Zhongying Zhao, Gen Liu, Qiqi Zhang, Lingtao Su.
- **Venue:** International Journal of Machine Learning and Cybernetics, 16(7–8), 4235–4249 (2025); published online 28 December 2024.
- **DOI:** https://doi.org/10.1007/s13042-024-02507-7
- **Publisher page:** https://link.springer.com/article/10.1007/s13042-024-02507-7
- **Author code repository:** https://github.com/ZZY-GraphMiningLab/GCL-GATH
- **Evidence status:** Publisher abstract, Figure 1, Figure 2 and Algorithm 1 preview checked. The public repository currently exposes a single GCL-GATH.zip archive; the archive's source files were not inspected in this round. Full equations and exact implementation remain unverified.

## 1. Method outline supported by the publisher preview

GCL-GATH addresses two related issues:

1. Random edge dropping may isolate nodes and damage useful graph structure.
2. Positive nodes should be selected using both topology and feature information, rather than treating every neighbor as equally useful.

The publisher abstract describes two main changes:

- assign different weights to edges during graph augmentation, aiming to preserve the global topology;
- use both structural and feature information to select positive samples from neighboring nodes.

Figure 1 illustrates selective edge removal. Figure 2 shows two augmented graph views passing through GCN encoders, followed by a topology-feature-level homophily constraint. The figure labels several relation types: element-wise view consistency, intra-view positive pairs, inter-view positive pairs, intra-view negative pairs and inter-view negative pairs.

These figure labels establish that the framework considers several relation categories. They do not expose the exact equations, candidate sets or loss aggregation, so this document does not infer the precise gradient or denominator from the diagram.

## 2. Position in W005-F

- **C5 — sample participation:** the method is a candidate for node-specific positive-neighbor selection using topology and feature information. It changes which neighboring nodes participate as positives; the available evidence does not show that different nodes are assigned different task types.
- **C6 — training dynamics:** edge weights influence graph augmentation. This changes view construction, not necessarily the training schedule or the set of learning tasks.
- **C3/C4:** the available preview does not establish separate representation roles or independent node/local/global tasks.

## 3. Project-constraint checks

The publisher's data-availability section lists Cora, CiteSeer, PubMed, Amazon-Photo, Amazon-Computers and ogbn-arXiv.

| Check | Current evidence |
|---|---|
| Node-level graph contrastive learning | Supported by title, abstract and method overview |
| Topology/feature-based positive-neighbor selection | Explicitly supported by abstract |
| Adaptive edge augmentation | Explicitly supported by abstract and Figure 1 |
| Real labels/class counts in pretraining | Not established by available preview |
| Traditional real-node negative pool | Not established; Figure 2 labels negative-pair categories but does not expose their candidate set |
| Frozen linear node classification | Not established by available preview |
| Author implementation | Repository exists, but only a ZIP archive was visible and was not inspected |

## 4. Comparison with existing F assets

- **NHGMI:** per-node positive/negative candidates are selected from a similarity matrix across heterogeneous meta-path/schema views. GCL-GATH instead describes topology-feature-level positive-neighbor selection in a graph contrastive framework with adaptive edge augmentation. The exact sample-selection rules are not yet available for a formula-level comparison.
- **CurGL:** assigns a node to one of two task types. GCL-GATH's available evidence concerns positive sample selection, not task routing.
- **DiGCL:** changes the view/task difficulty over training epochs. GCL-GATH changes edge weights during view construction; this is not evidence of epoch-level task scheduling.

**Current judgment:** GCL-GATH is a relevant C5/C6 candidate from ordinary attributed-graph GCL. It is not yet counted as a verified project-compliant method because the exact negative pool, label/class-count use and frozen readout remain unknown.
