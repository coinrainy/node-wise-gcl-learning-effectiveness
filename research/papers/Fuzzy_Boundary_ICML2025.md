# Mitigating Local Cohesion and Global Sparseness in Graph Contrastive Learning with Fuzzy Boundaries

Yuena Lin, Haichun Cai, Jun-Yi Hang, Haobo Wang, Zhen Yang, Gengyu Lyu. *Proceedings of the 42nd International Conference on Machine Learning*, PMLR 267:37745–37761, 2025. [Official PMLR record](https://proceedings.mlr.press/v267/lin25b.html) · [PDF](https://proceedings.mlr.press/v267/lin25b.pdf).

**Evidence status: official PMLR abstract and accessible PDF-indexed excerpts for the pretraining, fuzzy-boundary construction/contraction and ablation sections checked.** The paper's full text is not represented here as a line-by-line audit; retain the scope below.

## 1. Research target

The paper addresses local cohesion and global sparseness in learned cluster distributions. Its “fuzzy boundary” is a representation-space region around K-means cluster prototypes, intended to bridge scattered local groups and pull isolated samples/groups into a more compact global cluster structure.

This is different from a node-level positive/negative/fuzzy-zone assignment for each anchor.

## 2. Main learning process confirmed by accessible paper excerpts

1. **GAE pretraining:** a GNN encoder and MLP decoder reconstruct the original node attribute matrix, using ℒ_rec = ||X - X_hat||_F. The authors choose feature reconstruction instead of adjacency reconstruction for computational reasons.
2. **Cluster prototypes:** K-means is applied to the pretrained node representations to obtain cluster prototypes; node representations are centralized by subtracting their corresponding prototypes.
3. **Fuzzy membership:** multiple learnable Gaussian membership functions assign coordinate-wise membership degrees to centralized node representations. A union operator combines these degrees.
4. **Boundary construction:** the membership degrees form fuzzy representations and corresponding boundary elements, extending the crisp cluster boundaries.
5. **Boundary contraction:** fuzzy representations are restored with prototypes, fuzzy prototypes are combined with crisp prototypes through an MLP, and a prototypical contrastive loss pulls boundary elements toward their assigned fused prototype while contrasting against other prototypes.
6. The reported ablation separately evaluates pretraining, fuzzy boundary, prototype contrastive loss and reconstruction loss.

The paper therefore uses fuzzy boundaries as additional prototype-level positive objects to shape global cluster distributions. It does not, from the accessible method excerpts, define the ordinary node-instance negative pool as “boundary nodes are weaker negatives”.

## 3. Author-reported evidence and project boundary

The official abstract reports improvements on downstream tasks and quantitative analysis. The accessible ablation table includes Cora, DBLP, Amazon Photo and Amazon Computers. These are author results, not project experiments.

This paper is a relevant prior-art boundary for fuzzy cluster memberships and representation-space cluster-boundary construction, but it is not a direct project method base:
- its pretraining uses attribute reconstruction as a core task, outside the project's chosen pretraining scope;
- the contrastive stage is prototype-based, not a standard node-instance contrastive objective with all other real nodes as negatives;
- its cluster count and exact downstream frozen-linear protocol are not certified here.

## 4. Relation to the current research

Do not conflate three different ideas:
- **Dynamic Division (Knowledge-Based Systems 2024):** an anchor-specific third fuzzy zone between positive and negative candidate nodes, progressively reduced through curriculum training.
- **Fuzzy Boundaries (ICML 2025):** a representation-space region constructed around K-means prototypes and contracted with a prototype contrastive objective.
- **Current group/member research:** how group relations may change the role and joint contribution of real node candidates in node-level GCL.

The ICML paper establishes that “fuzzy boundary” and fuzzy cluster membership are already used in GCL-related work, but its reconstruction-plus-prototype framework does not by itself resolve node-level false-negative handling or member-specific negative roles.

No code was run and no experiment was reproduced.
