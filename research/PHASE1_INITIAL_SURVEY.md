# Candidate One — Phase 1 Initial GCL Literature Survey

**Date:** 2026-11-25  
**Status:** Initial broad sweep; Phase 1 is still in progress. No research direction or method has been selected.

## 1. Research scope restored from the repository

Candidate One concerns differences in the learning effects produced when the same self-supervised node-level GCL mechanism is applied to different nodes: how the learning signals received by nodes differ, how the training process produces those differences, and how they are reflected in the final frozen node representations.

This is a research perspective, not a prior conclusion that node-wise differences are necessarily a defect, unfairness, or something that should be equalized.

Task constraints remain: unsupervised node-level GCL on real homophilous attribute graphs; no real labels or class counts in pretraining; retain node-level negative samples; evaluate frozen representations primarily with a linear classifier. Papers outside these constraints remain useful as adjacent references, but must be marked as such.

## 2. Historical research accumulation

The prior GCL literature workbook (v0.4) contains a broad historical collection (roughly 289 indexed records, with separate verification and core-reading layers). It is a source of prior work, not a substitute for candidate-one screening. The current repository's literature index was empty at the start of this round, so this survey begins a focused candidate-one pool rather than importing the old library wholesale.

Previously raised papers that should not be treated as new discoveries in this round:
- **POT** — already examined in earlier work. A four-node-path counterexample was previously recorded for the paper's printed node-compactness derivation: direct calculation gave 0.207107 versus 0.418105 from the stated expression; the discrepancy was traced to the neighbor-index-dependent term being lost between Eqs. (19) and (20). Do not spend another round re-deriving or re-running this issue. This challenges that derivation, not the broader possibility of node-wise differences in GCL.
- **NeCo, ROSEN, RELGCL** — already identified as relevant papers in the prior candidate-one discussion. They are included here as known candidates and their mechanisms are being placed in the wider GCL landscape, not presented as newly discovered papers.

## 3. Initial candidate pool

The following groups are temporary retrieval/indexing categories only. They are not fixed research directions.

### A. Papers that directly discuss node-wise learning difficulty, imbalance, or adaptation

1. **POT: Provable Training for Graph Contrastive Learning** (NeurIPS 2023) — node compactness and node-level training imbalance.
2. **HCHSM: Hierarchically Contrastive Hard Sample Mining for Graph Self-Supervised Pretraining** (IEEE TNNLS 2024) — estimates hard nodes using mutual-information agreement and gives selected hard nodes additional hierarchical objectives. It is a direct hard-node precedent, but its MI/corrupted-graph objective is not a drop-in preservation of standard GRACE InfoNCE negatives.
3. **ImGCL: Revisiting Graph Contrastive Learning on Imbalanced Node Classification** (AAAI 2023) — class-imbalance-focused sampling and pseudo-clustering; its cluster count is tied to the number of classes in the reported setup, so it is not directly compatible with the no-class-count constraint.
4. **G2CL: Gradient-guided Graph Contrastive Learning for Eliminating Message Contrastive Conflict** (Neural Networks 2026) — relates message/contrastive conflict to degree imbalance and under-training of low-degree nodes.
5. **MIRAGE: Hierarchical MI-Surrogate Regulation for Graph Contrastive Learning** (NeurIPS 2026) — assigns anchor-wise mutual-information surrogate setpoints and regulates per-node alignment budgets. Its core pretraining is label-free, but validation labels are used for global model selection; its node setpoints should not be conflated with an independently measured notion of learning quality.
6. **ASPECT: Robust Graph Representation Learning via Adaptive Spectral Contrast** (2026 preprint) — node-level adaptive spectral fusion; a close example of per-node adaptation, but it adapts frequency mixtures rather than directly measuring each node's overall learning effectiveness.
7. **Enhanced Sample Selection in Graph Contrastive Learning with Attribute-Structure Fusion** (2026) — selects node-specific positive samples using attribute and structural evidence, with deep-clustering-based self-correction; cluster-count assumptions still need checking.
8. **Stage-Aware Graph Contrastive Learning with Node-oriented Mixture of Experts** (AAAI 2026) — node-oriented expert routing, but in text-attributed graphs; domain-specific adjacent evidence.
9. **Uncertainty-aware Dynamic Graph Contrastive Learning for Node Classification and Anomaly Detection** (EAAI 2026) — node uncertainty and temporal-window adaptation; temporal-graph setting, not static attribute graphs.
10. **Mitigating Degree Bias Adaptively with Hard-to-Learn Nodes in Graph Contrastive Learning** (Algorithms 2026) — directly studies degree bias and hard nodes, but uses label-derived information and is not an admissible unsupervised pretraining solution.

### B. Node-specific positive samples, neighborhoods, and structural relations

11. **Contrastive Learning Meets Homophily: Two Birds with One Stone (NeCo)** (ICML 2023) — learns node-specific neighbor sets and uses them both for message passing and group discrimination; it changes the graph/positive-set construction rather than merely adding a loss term. It uses negative nodes, but its single-view group-discrimination objective is not the standard two-view GRACE formulation.
12. **HomoGCL: Rethinking Homophily in Graph Contrastive Learning** (KDD 2023) — assigns different significance to neighboring nodes and expands the positive set; can be combined with a conventional contrastive objective.
13. **Neighbor Contrastive Learning on Learnable Graph Augmentation (NCLA)** (AAAI 2023) — learns graph views with attention and uses neighborhood-aware multi-positive contrast.
14. **Graph Contrastive Learning Reimagined: Exploring Universality (ROSEN)** (WWW 2024) — infers homophilic structure inside each node's ego network and uses the inferred graph for both encoding and localized contrast.
15. **Improving Graph Contrastive Learning via Adaptive Positive Sampling (HEATS)** (CVPR 2024) — learns a node-pair affinity matrix for positive sampling; its block-count hyperparameter is tied to the class count in the reported setup, so it is not directly compatible with the no-class-count constraint.
16. **Select Your Own Counterparts: Self-Supervised Graph Contrastive Learning with Positive Sampling (GPS)** (2025) — selects positive counterparts for each anchor using several structural and semantic criteria.
17. **Rethinking Graph Contrastive Learning Through Relative Similarity Preservation (RELGCL)** (IJCAI 2025) — uses each node's hop-wise neighborhoods to form relative-similarity groups. It replaces the usual cross-view InfoNCE formulation with a structural relative-similarity objective; it is relevant, but not a drop-in method retaining the exact GRACE negative-sampling setup.
18. **Revisiting Positive Samples in Graph Contrastive Learning: From the Perspective of Message Passing (SPGCL)** (ICML 2026) — separates feature dimensions by Dirichlet energy and uses them differently for propagation and positive-sample construction.
19. **Graph Contrastive Learning with Cohesive Subgraph Awareness (CTAug)** (WWW 2024) — uses cohesive subgraph structure to guide view construction, especially for high-degree graphs.
20. **Graph Contrastive Learning with Joint Spectral Augmentation of Attribute and Topology (GCL-JAM)** (AAAI 2025) — changes graph views through joint spectral treatment of attributes and topology.
21. **Beyond Homophily: Graph Contrastive Learning with Macro-Micro Message Passing (M3P-GCL)** (AAAI 2025) — changes message passing and the roles of macro/micro information.
22. **Smoothed Graph Contrastive Learning via Seamless Proximity Integration (SGCL)** (LoG 2025) — uses graph proximity to smooth pairwise contrastive penalties.

### C. Negative-sample selection, pairwise reliability, and anchor-specific contrast

23. **AdaS: Boosting Graph Contrastive Learning via Adaptive Sampling** (IEEE TNNLS 2024) — adaptively weights negative samples and regulates the negative-sampling distribution.
24. **Affinity Uncertainty-Based Hard Negative Mining in Graph Contrastive Learning (AUGCL)** (IEEE TNNLS 2024) — estimates pairwise affinity uncertainty and changes the contribution of anchor-negative pairs.
25. **Towards Expansive and Adaptive Hard Negative Mining: Graph Contrastive Learning via Subspace Preserving (GRAPE)** (WWW 2024) — uses cross-layer subspace-preserving evidence to identify likely false negatives; offers masking and positive-expansion variants while retaining a node-level contrastive framework.
26. **A New Mechanism for Eliminating Implicit Conflict in Graph Contrastive Learning (PiGCL)** (AAAI 2024) — code inspection shows a pairwise negative mask updated from changes in pairwise similarity, with a global compensation factor; it retains a GRACE-like two-view encoder and InfoNCE-style objective.
27. **NML-GCL (historical shorthand; identity pending)** — this name appeared in prior research notes, but its authoritative title and publication record have not yet been re-identified; do not count it as a verified candidate until resolved.
28. **Does Graph Contrastive Learning Need a Large Number of Negative Samples? (E2Neg)** (AAAI 2025) — selects a smaller representative negative set; negatives remain, but their number and selection are changed.
29. **NegAmplify (historical shorthand; identity pending)** — the exact paper title and authoritative publication record still need verification; keep it as a search lead rather than a confirmed candidate.
30. **Pairwise Uncertainty-Based Graph Contrastive Learning (PUGCL)** (IEEE TCSS 2026) — estimates uncertainty for anchor-node pairs and adjusts pairwise contrastive contributions.
31. **Negative Relational Smoothing for Graph Contrastive Learning (NeRS)** (Pattern Recognition 2026) — smooths unreliable relational contrastive signals and uses local multi-hop relations.

### D. Message passing, gradients, optimization, and representation geometry

32. **ReGCL: Rethinking Message Passing in Graph Contrastive Learning** (AAAI 2024) — identifies conflicts between GNN message passing and the contrastive objective; changes both graph structure learning and pairwise InfoNCE weighting.
33. **GradGCL (historical shorthand; identity pending)** — this name appears in prior notes, but its authoritative title and publication record have not yet been re-identified; keep it as a verification task, not a confirmed paper.
34. **Incorporating Dynamic Temperature Estimation into Contrastive Learning on Graphs (GLATE)** (ICDE 2024) — adapts the contrastive temperature; the temperature is global, although its effect can differ across anchors with different similarity distributions.
35. **Feedback Control for Multi-Objective Graph Self-Supervision (ControlG)** (ICML 2026) — allocates training effort across objectives; objective-level rather than node-level adaptation.
36. **Exploitation of a Latent Mechanism in Graph Contrastive Learning: Representation Scattering** (NeurIPS 2024) — changes representation-space geometry and topology constraints; use the formal title until an acronym is verified.
37. **Uncertainty-guided Graph Contrastive Learning from a Unified Perspective** (IJCAI 2025) — models sample uncertainty and changes the contribution of contrastive pairs; full-method verification remains pending.
38. **Boosting Graph Contrastive Learning via Manifold-Guided Representation Disentanglement (MGRD)** (NeurIPS 2026) — separates shared and complementary representation components; relevant to representation geometry, not explicitly node-wise.
39. **Adaptive Multi-view Graph Contrastive Learning via Fractional Continuous Dynamics** (NeurIPS 2026) — generates views through different diffusion dynamics; global dynamics can still affect nodes differently due to local structure.
40. **Architecture Matters: Uncovering Implicit Mechanisms in Graph Contrastive Learning** (NeurIPS 2023) — mechanism-analysis work on the role of the encoder and contrastive objective.
41. **Perfect Alignment May be Poisonous to Graph Contrastive Learning** (ICML 2024) — analyzes when stronger positive alignment can harm representation quality.
42. **Benchmarking Graph Self-Supervised Learning for Node-Level Tasks: Insights and a Strong Baseline** (NeurIPS 2026) — important for node-level evaluation and baseline selection, rather than a direct node-wise learning mechanism.

### E. Adjacent papers to retain with explicit scope flags

43. **Uncertainty-Aware Fuzzy Graph Contrastive Learning** (NeurIPS 2026) — title and venue verified; full mechanism still needs inspection.
44. **Multi-Level Hypergraph Contrastive Learning for Connected Component Awareness (CCAHCL)** (AAAI 2026) — studies component-size dominance and group-level contribution imbalance, but uses hypergraphs.
45. **Graph Contrastive Learning with Optimal Transport for Heterophilic Text-Attributed Graphs (GCL-OT)** (AAAI 2026) — text-attributed and heterophilic setting; transport-based pair relations may be informative, but the target domain differs.
46. **Dual-Kernel Graph Community Contrastive Learning** (AAAI 2026) — shifts some contrastive learning to community-level units; adjacent to node-level learning.
47. **Graph Contrastive Learning with Low-Rank Regularization and Low-Rank Attention for Noisy Node Classification** (UAI 2026) — noisy-label/transductive classification setting; not a direct unsupervised pretraining candidate.
48. **Vertex Entanglement-Enhanced Graph Contrastive Learning for Social Networks** (IEEE TCSS 2026) — uses structural node importance in view construction; social-network-specific.
49. **Structure-Preserving Spectral Graph Contrastive Clustering (SR-SPG)** (2026) — node-adaptive feature gating, but a clustering objective rather than the target node-level pretraining task.
50. **Graph Self-Supervised Learning via Proximity Distribution Minimization (PDM)** (UAI 2023) — useful proximity-based reference, but does not preserve the required traditional negative-sample mechanism.
51. **Feature-Universal Graph Contrastive Pre-Training (FUG)** (NeurIPS 2024) — useful for diverse node features, but its global uniformity formulation is not a direct fit for the negative-sample constraint.

## 4. Current framework-level observations

1. **The direct node-wise literature is real but not one unified problem.** POT studies a theoretical node-compactness quantity; HCHSM selects hard nodes; G2CL studies degree-related message/contrastive conflict; MIRAGE assigns anchor-wise MI targets; ASPECT adapts node-specific spectral mixtures. Their definitions of “node difficulty”, “node reliability”, and “learning effectiveness” are not interchangeable.

2. **The largest related body of work is pairwise and anchor-specific.** Positive sampling, negative mining, false-negative filtering, uncertainty weighting, and relative-similarity objectives already create different training signals for different anchors. A proposal cannot claim novelty merely because it uses node-specific weights or selects different positives/negatives for different nodes.

3. **Message passing and contrastive learning must be analyzed together.** A node can contribute to its own anchor loss and simultaneously affect many other nodes through message passing. ReGCL, PiGCL, G2CL, and SPGCL alter different parts of this interaction; they should not be collapsed into a generic “gradient conflict” category.

4. **Training signals and outcomes are distinct.** Per-node loss, gradient magnitude/direction, positive/negative composition, representation compactness/separation, and frozen linear-classification quality are different measurements. Improvements in one do not establish improvements in the others.

5. **Full-framework comparison is essential.** For each paper, continue recording its encoder, graph views/augmentations, positive construction, negative construction, objective, additional regularizers, optimization schedule, and evaluation protocol. The same mechanism can behave differently depending on what the paper retains from GRACE/InfoNCE and where it changes the pipeline.

6. **Task compatibility must be explicit.** Some relevant papers use the class count, real labels, pseudo-label clustering, temporal graphs, text-attributed graphs, heterophilic graphs, graph clustering, hypergraphs, negative-free objectives, or reconstruction branches. Other papers retain negative nodes but replace standard two-view InfoNCE with group discrimination, mutual-information estimation, or relative-similarity objectives; these are mechanism references, not automatically drop-in compatible baselines. These remain useful for understanding mechanisms, but are not automatically valid candidate solutions for this project.

## 5. Next work within Phase 1

Continue broad retrieval rather than selecting a method now. Prioritize completing full-method checks for MIRAGE, ASPECT, G2CL, SPGCL, ASFS, PUGCL, NeRS, and the positive/negative sampling papers. In parallel, keep searching for additional 2023–2026 work that changes node-wise training exposure, pairwise contrastive signals, message passing, or representation formation. Do not treat the temporary categories above as fixed directions, and do not begin method design until the literature pool is sufficiently broad and the mechanisms have been compared.
