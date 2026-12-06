# SCGAT — A Self-Supervised Contrastive Graph Attention Framework for Community Detection in Attributed Networks

Pratibha Joshi, Amulya Saxena, Manoj Kumar Singh, Adwitiya Sinha. *Chaos, Solitons & Fractals* 208 (2026), Article 118293. [DOI](https://doi.org/10.1016/j.chaos.2026.118293) · [ScienceDirect publisher record](https://www.sciencedirect.com/science/article/pii/S0960077926004340).

**Evidence status: official publisher abstract, highlights and accessible introduction/method/experiment snippets checked; full equations, complete tables, appendix and author code not obtained.** Do not infer the exact role-aware regularizer, contrastive negative pool, K-means K-selection or downstream frozen-readout protocol from the abstract.

## 1. Research problem and complete method outline

SCGAT targets community detection in attributed networks. The authors combine node-level consistency, pseudo-community alignment and a node-role regularizer in one self-supervised framework.

The accessible publisher text confirms the following training organization:

1. **Two graph observations:** construct an intra-community-preserving (ICP) view using mild feature dropout and an inter-community-disrupting (ICD) view using stronger feature dropout. The original graph topology is kept fixed in both views.
2. **Node representations:** a shared two-layer GAT encodes the two views and produces normalized node embeddings.
3. **Pseudo-community assignment:** cluster the ICP embeddings with K-means to obtain community assignments and community centers.
4. **Node-level contrast:** an InfoNCE term encourages consistency between the ICP and ICD embeddings of the same node.
5. **Node-to-community alignment:** a cross-entropy term aligns ICD node embeddings with the ICP-derived community centers/assignments.
6. **Role-aware regularization:** an additional term gives special emphasis to high-degree nodes (described by the authors as hubs) to encourage role agreement.
7. The three objectives are optimized end-to-end; fresh ICP/ICD observations are generated each epoch. Final communities are obtained by clustering the learned embeddings.

The accessible material does not provide enough detail to reproduce the exact loss equations, the way positive and negative nodes enter InfoNCE, how the role-aware term is normalized, or how the number of K-means clusters is selected.

## 2. Author-reported results and task boundary

The publisher reports experiments on Cora, CiteSeer, PubMed and Cornell, with community-detection metrics ACC, NMI, ARI and F1. For Cora, the authors report ACC 0.8937, NMI 0.7488, ARI 0.7787 and F1 0.8844. These are author-reported community-detection results, not frozen linear node-classification results.

The paper is a relevant recent complete-method reference for combining:
- ordinary node-instance consistency;
- node-to-community-center alignment;
- node-role-aware regularization.

It is not a direct project baseline because the target task is community detection, not frozen node representation classification. The exact pretraining label/class-count boundary, negative pool and downstream evaluation protocol remain unverified from the accessible material.

## 3. Relation to existing project methods

- **IGCL-CS:** both use group/community representations as learning objects. IGCL-CS uses group-member consistency, group-neighbor attraction and group-level uniformity; SCGAT uses node-instance InfoNCE, pseudo-community center alignment and hub-role regularization.
- **gCooL/DPCAC:** these also jointly use node-instance and community-related objectives. SCGAT's publisher description adds an explicit hub-role term, but its exact learning effect cannot be assessed without the formula and ablations.
- **MGDRL/TriCL:** these organize actual member sets or overlapping subgraphs/hyperedges as learning objects. SCGAT's accessible description instead uses K-means community centers.
- **CAP:** CAP uses representative community subgraphs to select node-level positives and other-community real nodes as negatives; SCGAT uses pseudo-community centers as a separate alignment target.

## 4. Research value and limits

SCGAT is useful evidence that recent GCL research continues to combine node-level instance contrast with a community-level alignment task and a role-specific objective. It reinforces that a future method cannot claim novelty merely by adding a community-center alignment term or a hub-aware weighting term.

Its community-detection objective and center-based alignment do not resolve how multiple groups should jointly contribute negative evidence in the project's frozen node-classification setting. The paper should be used as a complete neighboring method, not treated as a project-compliant solution.

No code was run, no author result was reproduced, and no Suitable experiment was started.
