# SCGAT — A Self-Supervised Contrastive Graph Attention Framework for Community Detection in Attributed Networks

## Bibliographic information

- **Authors:** Pratibha Joshi, Amulya Saxena, Manoj Kumar Singh, Adwitiya Sinha.
- **Venue:** Chaos, Solitons & Fractals, Volume 208, Part 3, July 2026, Article 118293.
- **DOI:** https://doi.org/10.1016/j.chaos.2026.118293
- **Publisher preview:** https://www.sciencedirect.com/science/article/pii/S0960077926004340
- **Evidence status:** Publisher abstract, highlights, introduction, framework description and experiment summary checked. The publisher full text is restricted; no confirmable author code was found in this round. Exact loss equations, denominator, K-means cluster-count selection and evaluation implementation remain unverified.

## 1. Complete framework supported by available evidence

SCGAT is designed for community detection in attributed networks. It contains four linked components:

1. **Two complementary feature views:** the intra-community-preserving (ICP) view applies mild feature dropout; the inter-community-disrupting (ICD) view applies stronger feature dropout. The graph topology is kept fixed. The names describe the intended effect of the feature perturbations; they do not mean that the method has access to true community labels when constructing the views.
2. **Attention-based node encoding:** each view is encoded by a two-layer GAT. Neighbor attention adaptively weights local structural information, and the resulting node embeddings are L2-normalized.
3. **Pseudo-community construction:** ICP embeddings are clustered with K-means to obtain community assignments and centers.
4. **Multi-level learning:** the paper describes three components:
   - node-wise consistency between ICP and ICD representations through an InfoNCE term;
   - cross-entropy alignment of ICD node embeddings with ICP community centers;
   - a role-aware regularizer that emphasizes agreement for high-degree nodes (hubs).

Fresh ICP/ICD views are sampled each epoch. After training, the learned node embeddings are clustered with K-means to obtain communities.

## 2. What the different objectives actually compare

The available evidence supports two distinct comparison units and one weighting/regularization mechanism.

### Node identity comparison

The InfoNCE term aligns the same node across ICP and ICD views. The exact denominator and negative candidate set are not exposed in the publisher preview. Although InfoNCE commonly uses other nodes as negatives, this paper's exact real-node negative pool must remain **unverified** until the formula or code is available.

### Node-to-community alignment

The ICD representation of a node is aligned to the community center obtained from ICP embeddings. This is a node-to-prototype objective. The publisher describes it as cross-entropy, not a separately confirmed community-to-community contrastive loss.

### Hub-aware regularization

A role-aware regularizer gives additional emphasis to high-degree nodes. The precise formula, whether it rescales node-wise losses or changes another representation relation, is not available in the current preview.

Thus, SCGAT is not accurately described as three independent contrastive tasks. The available evidence indicates one node-level InfoNCE task, one node-to-community-center classification/alignment objective, and one hub-aware regularizer.

## 3. Project-constraint checks

| Requirement | Current evidence |
|---|---|
| Single attributed graph | Yes; experiments include Cora, CiteSeer, PubMed and Cornell |
| True labels in pretraining | The paper describes self-supervised learning without community labels |
| True class count in pretraining | **Unresolved.** K-means is used to obtain community assignments, but the preview does not explain how the number of centers is selected |
| Traditional real-node negatives | **Unresolved.** Node-level InfoNCE is confirmed, but its exact denominator and negative candidate set are not available |
| Frozen linear node classification | Not confirmed; the target task and reported metrics are community detection |
| Author implementation | No confirmable public author repository found in this round |

The paper reports community detection metrics (ACC, NMI, ARI and F1), not frozen linear node classification. Its K-means output is the final community assignment, not the final project-style readout.

## 4. Author-reported evidence

The publisher preview reports the following Cora results:

- ACC: 0.8937 ± 0.0011
- NMI: 0.7488 ± 0.0018
- ARI: 0.7787 ± 0.0029
- F1: 0.8844 ± 0.0014

The authors also report results on CiteSeer, PubMed and Cornell. These are community detection results and cannot be compared directly with the project's frozen-linear node classification accuracy.

## 5. Relation to existing F/E assets

- **gCooL (E asset):** retains a node-level real-node negative objective and adds node-to-community learning. Its community assignments use a learnable K-dimensional center structure, and the original setup recommends K close to the true class count. SCGAT also combines node identity and node-to-community alignment, but uses ICP/ICD feature views and K-means pseudo-communities; its exact negative pool and K selection remain unknown.
- **DPCAC (E asset):** combines node-level cross-view contrast with node-to-community center objectives, but the public configurations set the cluster count equal to the dataset's real class count and the implementation has test-guided selection issues. SCGAT's K-means cluster-count rule remains unresolved.
- **IGCL-CS (E asset):** uses a community-centroid contrastive objective and community-level negatives, replacing the traditional node-level negative pool. SCGAT's described node identity InfoNCE is a distinct component alongside node-to-community alignment.
- **Community-CL (E asset):** uses node-level and community-level contrastive heads across graph views; its community representation is formed from assignment columns. SCGAT instead aligns node embeddings to ICP-derived K-means centers using cross-entropy.
- **GraphAD-CMCL (E asset):** node-community and node-graph objectives for anomaly detection, with synthetic anomalies explicitly used as negatives. SCGAT targets community detection and has a different node/prototype alignment mechanism.

## 6. Current judgment

SCGAT is a relevant 2026 adjacent method because it combines node identity consistency and node-to-community alignment in one self-supervised framework. It is useful for C3/C4 and for understanding how a group-level target can complement node-level learning.

It is not yet a confirmed project-compliant method:
- the exact real-node negative pool is unknown;
- K-means center count selection is unknown;
- the final output is a community clustering rather than a frozen-linear node representation;
- full equations and implementation are unavailable.

Do not claim that it retains traditional real-node negatives merely because the abstract mentions InfoNCE. Do not assume its K-means cluster count equals or differs from the real class count without evidence.

**Current status:** partial-evidence neighboring method; not a direct compliant baseline, not reproduced, and not used to design a new method.
