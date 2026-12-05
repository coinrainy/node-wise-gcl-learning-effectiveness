# SR-SPG — Contrastive Graph Clustering with Structure-Robust Learning and Stable Prototype Guidance

Yuanfu Ding, Xiufang Xu, Sen Xu, Xuesheng Bian, Shanliang Yao, Naixuan Guo, Wei Wang, Tian Zhou, Yuyang Shen. Neural Networks 202 (2026), Article 109056. [DOI](https://doi.org/10.1016/j.neunet.2026.109056) · [Publisher article page](https://www.sciencedirect.com/science/article/pii/S0893608026005162) · [PubMed record](https://pubmed.ncbi.nlm.nih.gov/42090868/) · [Institutional research news](https://xinxi.ycit.edu.cn/info/1131/21232.htm).

**Evidence status: partial.** The publisher preview, PubMed abstract and institutional research notice confirm the central framework and the role of its components. The full paper's detailed equations, update schedule, ablations and author code have not been independently inspected. Do not fill in missing formulas or claim this is a fully verified implementation.

## 1. Research problem

The paper identifies two instability problems in contrastive graph clustering on high-dimensional attributed graphs:

1. Globally shared feature weights do not account for node-wise differences in feature importance, which may weaken inter-cluster separability.
2. Clustering targets derived only from current predictions lack temporal consistency; this can cause assignment fluctuations and prototype drift during optimization.

The paper proposes SR-SPG to combine node-adaptive feature gating with temporally smoothed prototype guidance.

## 2. Confirmed framework components

### 2.1 Structure-Robust learning / SR-CAG

The publisher preview and institutional notice describe node-adaptive feature gating using three priors:

- neighborhood consistency prior;
- Fisher-discriminative prior;
- adaptive learning prior.

These priors are integrated to reweight feature dimensions before representation learning. The accessible sources do not provide enough verified detail to reproduce the exact formulas or establish which parameters receive gradients from each prior.

### 2.2 Stable Prototype Guidance / SPG

The confirmed description states that SPG:

- maintains stable cluster prototypes through EMA updates;
- uses prototype-guided assignments;
- constructs temporally smoothed self-training targets.

This explicitly targets assignment fluctuations and prototype drift. The accessible sources do not expose the precise EMA update equation, target sharpening rule, prototype initialization, refresh frequency, or whether the assignment target is computed per view or from a shared embedding.

## 3. Author-reported evaluation

The publisher preview lists six attributed-graph clustering datasets: Cora, ACM, DBLP, Amazon Photo, Amazon Computers and HHAR. It states that ground-truth labels are used for evaluation and not for training.

The accessible abstract and institutional notice report improved clustering effectiveness and robustness, but the detailed result tables and component ablations were not available for this review. No exact gain or independent contribution is recorded here.

## 4. Relation to existing group-based GCL methods

| Method | What changes over time | What is stabilized or matched |
|---|---|---|
| gCooL | Current representations and learned centers affect subsequent hard community assignments | No explicit temporal assignment smoothing was confirmed in the inspected implementation |
| HomoGCL | K-means is recomputed from current representations; soft assignment similarities affect node learning | No historical assignment target was confirmed |
| DPCAC | Two view-specific partitions are recomputed; their co-membership affects node-negative weights | Cross-view agreement, not temporal stability |
| MCGRL | Different topology views form partitions and match groups through member overlap | Cross-topology group correspondence, not historical smoothing |
| CueGCL | Medoids are periodically selected and pseudo-supervision is incrementally introduced | Periodic representative refresh; no verified EMA smoothing |
| SR-SPG | EMA-updated prototypes guide temporally smoothed self-training targets | Explicit temporal stabilization of prototype-guided assignments |

This comparison distinguishes temporal smoothing from cross-view agreement. Agreement between two views says that two current observations support a similar relation; it does not by itself show that the relation remains stable across training epochs.

## 5. Independent analysis and project boundary

**What the available evidence supports:** SR-SPG is a recent attributed-graph clustering framework that explicitly treats assignment fluctuation and prototype drift as training problems, and uses EMA-updated prototypes to smooth self-training targets.

**What it does not yet establish for this project:**

- whether the exact training objective preserves a traditional node-node real-negative InfoNCE term;
- whether the cluster count is selected independently of the true number of classes;
- whether its final evaluation freezes the encoder and trains only a linear classifier;
- whether the prototype target improves node-level classification rather than clustering metrics;
- whether EMA smoothing is independently responsible for the reported gains under a matched ablation.

**Important distinction:** temporal consistency is not the same as assignment correctness. Smoothing can reduce abrupt changes, but it can also preserve an earlier incorrect assignment or delay adaptation when the representation improves. This is an analysis of the mechanism, not a reported failure of SR-SPG.

SR-SPG is therefore a useful adjacent reference for studying how prototype updates and assignment smoothing affect the training-time stability of cluster assignments in graph clustering methods. It is not currently a verified project-compliant GCL baseline.

No author code was located or run. No experiments were conducted in this review.