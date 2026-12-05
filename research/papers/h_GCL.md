# h-GCL — Multi-level Graph Contrastive Learning Based on Homophily Assumption

## Bibliographic information

- **Paper:** *Multi-level Graph Contrastive Learning Based on Homophily Assumption*.
- **Authors:** Jianwei Su, Qi Li, Wenhui Wu.
- **Venue/year:** International Journal of Machine Learning and Cybernetics, 17, article 233, 2026; published 30 March 2026.
- **DOI:** https://doi.org/10.1007/s13042-026-03056-x
- **Publisher page:** https://link.springer.com/article/10.1007/s13042-026-03056-x
- **Author code repository:** https://github.com/S-su-code/h-GCL
- **Evidence status:** Publisher abstract/introduction and publicly visible algorithm/architecture previews inspected. The full method equations and executable implementation were not available in this round.

## 1. Method outline supported by available evidence

The paper studies node representation learning under a homophily assumption. Its framework contains three relevant parts.

### Homophily-oriented graph refinement

The paper first constructs a refined adjacency A_h using structural diffusion and feature-based KNN information. The stated purpose is to make the graph structure more consistent with homophilous node relations.

The algorithm places this graph-refinement step before the iterative encoder training. It should therefore not be described as an epoch-wise task scheduler.

### Online and target encoders

The visible algorithm initializes online parameters theta and target parameters xi. It computes online representations H^theta and target representations H^xi, and uses a predictor on the target branch. The target parameters are updated from the online parameters during training.

The algorithm returns H^theta as the learned node representation. The target branch therefore supplies training references but is not the final readout branch.

### Node-, local- and global-level objectives

The algorithm explicitly lists construction of:

- node-level positive samples;
- local-level positive samples;
- global-level positive samples.

It then optimizes a multi-level contrastive term L_MCL, a global term L_GC, and two additional regularization terms L_OC and L_MI, with weights lambda_1 and lambda_2. The publisher appendix exposes the regularizer definitions: L_OC = ||Z^T Z - I||_F^2, an orthonormal constraint on the embedding dimensions; L_MI = -I(Hbar^theta, X_s) - I(Hbar^xi, X_s), maximizing mutual information between the online/target representations and a filtered feature signal X_s. These are collapse/generalization regularizers, not additional node/local/global semantic tasks. The exact construction of X_s and the full core L_MCL/L_GC equations remain unavailable in the preview.

The abstract and visible method overview describe the goal as jointly learning node-, local- and global-level information, while reducing local dimensional collapse.

The available preview does not expose enough of the core equations to reconstruct the exact positive sets, negative pools, normalization, or whether the three levels are independent losses or components of a shared contrastive objective. The two regularizer formulas are visible in the publisher appendix, but the core contrastive denominator remains unverified.

## 2. What this adds to the F map

- **C3:** the target encoder is used as a training reference, while the online encoder representation H^theta is returned for downstream use. This is a different training/readout asymmetry from MUX-GCL's intermediate-layer reference representations.
- **C4:** node, local and global levels are explicitly present in the learning organization. The exact object unit and contrastive denominator for each level still need full-text verification.
- **C6:** the online-target parameter update introduces training-time state through the target network. It is not the same as DiGCL's epoch-level task curriculum or AutoSSL's global task-weight optimization.

## 3. Project-constraint checks

| Check | Current evidence |
|---|---|
| Single-graph node representation learning | The paper describes node representation learning on graph benchmarks |
| Real labels/class counts in pretraining | The visible algorithm input contains graph structure and features, not labels; the full implementation has not been checked |
| Traditional real-node negatives | **Unknown.** The visible algorithm lists positive-sample construction but does not expose the negative pool |
| Frozen linear evaluation | Not confirmed from the available preview |
| Author implementation | The linked repository currently exposes a README indicating code will be released; no executable method implementation was available |

The general GCL introduction discusses positive and negative pairs, but that background statement is not sufficient evidence that this particular method retains traditional real-node negatives.

## 4. Evidence boundary and next verification

Do not count h-GCL as a method satisfying the project's full constraints until the following are checked from the full paper or code:

1. the exact equations for L_MCL and L_GC;
2. whether each level uses real other-node negatives, corrupted negatives, or only positive-pair consistency;
3. whether any true class labels or class counts enter graph refinement or task construction;
4. the final node readout and downstream classifier protocol;
5. the role and gradients of L_OC and L_MI.

**Current judgment:** h-GCL is a useful C3/C4/C6 candidate because it explicitly separates node/local/global learning and uses a training-only target representation. It is currently a partial-evidence reference, not a confirmed project-compliant method.
