# SACL — Similarity-Agnostic Contrastive Learning With Alterable Self-Supervision

Shuo Chen, Chen Gong, Jun Li, Jian Yang. *IEEE Transactions on Neural Networks and Learning Systems* (2025). DOI: [10.1109/TNNLS.2025.3570784](https://doi.org/10.1109/TNNLS.2025.3570784). [Author full paper](https://gcatnjust.github.io/ChenGong/paper/chen_tnnls25.pdf).

**Evidence status:** Full 12-page paper, core formulation, optimization algorithm and experiments were read. No author code was located or inspected; no code was run. The abstract mentions graph-related tasks, but the accessible main paper's detailed experimental sections report image and text experiments; no named node-level graph benchmark or graph-specific training protocol was found. Treat SACL as a cross-domain method reference, not a verified node-level GCL baseline.

## 1. Core idea

SACL argues that one pair of instances need not have only one fixed similarity relation. A pair can be useful to distinguish at a fine level while still sharing broader characteristics. Conventional contrastive learning typically uses one projection and one pairwise distance matrix: same-instance cross-view pairs are positive, and other instances are negatives. This creates one global similarity judgement for each pair.

SACL replaces this single judgement with multiple projection heads applied to the same base representation. Each head performs a conventional contrastive objective, but a different sparsity regularizer is imposed on its pairwise distance matrix. Lower heads receive weaker sparsity regularization; higher heads receive stronger regularization. The intended result is that a pair can remain far apart in one projection while becoming close in another, allowing the shared encoder to retain both instance-level differences and broader commonality.

## 2. Complete learning process

Let the base encoder and projection be φ_0 = P_0 Φ. SACL adds C projection matrices (P^{(k)}), each producing φ_k = P^{(k)}φ_0.

For every head k:
1. The same training instances and augmentation-defined positive pairs are used.
2. Other instances remain negative candidates in the contrastive objective.
3. A pairwise distance matrix (D^{(k)}) is calculated from the normalized outputs of that head.
4. A thresholded sparsity penalty is applied:
   [
   R_k = lambda_k left|max(D^{(k)}-	au,0)ight|_1.
   ]
   The regularization strengths increase with head index: (lambda_C>cdots>lambda_1>0).
5. The head-specific objective is (L_{mathrm{NCE}}(φ_k)+alpha R_k).

The paper formulates these as a vector-valued multiobjective problem. It then shows that minimizing the average of the head-specific objectives yields a scalar objective with the same optimum under its stated formulation. The SGD algorithm jointly updates the base encoder Φ and all projection matrices (P^{(k)}); the heads are not independently pretrained and then fused.

The final downstream representation is the shared base encoder output Φ(x), not the concatenation of all projection-head outputs. Thus, the multiple heads are training mechanisms that shape one shared representation.

The paper also applies the regularizer to a negative-free BYOL-style objective using MSE alignment. This demonstrates that the regularization idea is not intrinsically tied to InfoNCE, although the standard negative-based formulation is the clearest contrastive reference.

## 3. What the regularizer actually does

The thresholded penalty charges pairwise distances that remain above τ. Stronger regularization therefore encourages more entries of a head's distance matrix to fall below the threshold. It does not explicitly specify which pairs must become close, nor does it assign class labels or cluster identities to those pairs. Which pairs shrink is determined jointly by the base contrastive objective, the learned projection and the regularizer.

Consequently, SACL does not simply create several independent positive-sample sets. It creates several pairwise distance spaces with different degrees of sparsity, while all spaces influence the same encoder.

This distinction is important:
- A pair can be pushed apart by the instance-discrimination part of a head's NCE loss.
- The same pair can simultaneously be pulled closer by that head's sparsity regularizer.
- Across heads, the same pair can receive different distance outcomes.
- The shared encoder receives the sum of these different training signals.

The authors interpret the lower-to-higher sparsity pattern as capturing fine-grained distinctions and broader commonality. This is an author interpretation; sparsity alone does not guarantee that the closer pairs correspond to useful semantic or graph relations.

## 4. Author evidence and limitations

The paper reports image and text experiments, including SimCLR- and BYOL-based variants, and shows improvements as the number of projection heads increases from one to five in its image ablations. It also reports image transfer and text similarity/classification results.

The accessible main paper does not provide a named citation-network node classification experiment, graph-specific positive/negative construction, or a graph encoder adaptation. Therefore:
- SACL establishes a mature cross-domain learning organization, not a demonstrated improvement for homophilic attributed node classification.
- Its head count and regularization strengths are manually configured; it does not automatically infer a graph's number of semantic levels.
- The sparsity penalty can push many pairs close without guaranteeing that these pairs share useful graph context.
- Excessive regularization can produce a trivial solution in which all pairwise distances become small; the paper itself notes this limit.
- No evidence is available here for frozen node classification, graph-specific generalization or a project-compatible training protocol.

## 5. Relevance to graph contrastive learning

SACL provides a different way to think about node relationships: instead of deciding once whether node j is positive or negative for anchor i, a model can preserve more than one relationship between the same pair in different projection spaces.

This is distinct from:
- **HEATS:** learns one global block-structured positive affinity matrix and alternates it with contrastive representation learning.
- **GPS:** selects positive counterparts using several graph similarity measurements, then uses three contrastive objectives to combine and represent them.
- **Node Similarity:** applies attribute/structure-derived positive and negative weights within a single node-level comparison objective.
- **RELGCL:** compares nodes in structural-distance sets through relative-similarity objectives in one embedding space.
- **LCN/MUX-GCL:** compare the same node across different GNN layers or effective receptive fields; they do not explicitly learn multiple pairwise similarity matrices for the same node pair.

A possible graph-specific development would need to establish what different pairwise relations are useful in a real homophilic attributed graph, how graph context should influence the separate similarity spaces, and how the resulting objectives jointly improve the frozen base node representation. Merely adding multiple projection heads or increasing sparsity penalties would reproduce SACL's mechanism and would not constitute a new contribution.

**Research status:** important cross-domain method reference and a new method-development entry. Not a project method candidate or verified node-level graph baseline. No Suitable experiment or training was performed.
