# Curriculum-Guided Dynamic Division Strategy for Graph Contrastive Learning

Yu-Xi Lin, Qi-Rong Zhang, Jin Li, Xiao-Ting Gong, Yang-Geng Fu. *Knowledge-Based Systems* 300 (2024), Article 112163. Published 27 September 2024. [DOI](https://doi.org/10.1016/j.knosys.2024.112163) · [ScienceDirect publisher record and accessible abstract/introduction](https://www.sciencedirect.com/science/article/pii/S0950705124007974) · [Fuzhou University publication record](https://ccds.fzu.edu.cn/info/1207/8490.htm).

**Evidence status: official publisher abstract and introduction-level method description checked; full method equations, detailed algorithm, appendices and author code not obtained.** Do not infer exact similarity formulas, weighting coefficients, thresholds or curriculum schedule from the abstract.

## 1. Research problem and complete method idea confirmed by accessible text

The paper argues that a binary positive/negative assignment is too restrictive: some candidate nodes are neither reliable positives nor useful negatives for a given anchor. It explicitly introduces a third set, called the **fuzzy zone**, containing nodes not selected as either positive or negative.

The authors combine two sources of evidence:
- graph-structure similarity;
- node-feature similarity.

The introduction states that structure is particularly important for homophilous graphs, while feature similarity is considered more informative in heterophilous graphs. The method trades off these two sources to obtain positive and negative candidate sets.

## 2. Dynamic division and curriculum organization

The publisher's accessible introduction confirms the following training organization:

1. For each anchor node, first select a relatively small set of the most promising positive and negative candidates.
2. Keep the remaining nodes in the fuzzy zone instead of forcing them into either role.
3. Gradually expand the positive and negative sets as training proceeds, causing the fuzzy zone to shrink.
4. Organize this expansion through an easy-to-difficult curriculum, treating the sample set at each iteration as a training task.
5. The accessible text says positive and negative samples are sorted for each node during preprocessing; it does not provide enough detail to reconstruct the exact sorting and update implementation.

This is a direct prior-art boundary for any proposal that merely assigns uncertain candidates to a third unselected zone and progressively introduces them as training becomes harder.

## 3. Author-reported evaluation

The publisher lists nine datasets: Cora, CiteSeer, Amazon Computers, Amazon Photo, WikiCS, Texas, Wisconsin, Cornell and Actor. The abstract reports node representation experiments, while the accessible introduction says the evaluation includes node classification, link prediction and node clustering.

These are author-reported task and dataset descriptions. The exact downstream protocol, frozen linear evaluation, pretraining label/class-count boundary, numerical tables and ablations were not available in the accessible material. No results are transferred to this project.

## 4. Relation to the current research

- **CAP:** CAP uses a community partition and representative subgraphs to select node positives, with other-community real nodes as negatives. Dynamic Division instead uses anchor-conditioned structural and feature evidence to divide candidates into positive, negative and fuzzy-zone sets, then changes their participation over training.
- **GCLS²:** the inspected mini-training path uses motif-supported high-level edges to define additional node positives; it does not, from the inspected path, establish the same three-way fuzzy-zone curriculum.
- **NML-GCL:** NML learns a soft negative distribution over all candidate nodes through an alternating encoder/negative-metric process. Dynamic Division explicitly leaves uncertain candidates outside both positive and negative sets and progressively expands the selected sets.
- **RELGCL:** RELGCL aggregates candidate sets inside a set-level contrastive objective; Dynamic Division concerns which candidate nodes enter positive/negative sets and when.
- **GRAIL/DPCAC:** these methods use pseudo-clusters or group assignments to organize negative candidates or weights. Dynamic Division's accessible description is based on anchor-specific structure/feature similarity and does not establish a group-level negative budget.

## 5. Implication for the current method development

The broad idea that a node need not be forced into positive or negative status, that uncertain candidates can be held in a third zone, and that this zone can shrink through easy-to-difficult training is already directly present in a GCL paper.

Therefore, “treat cross-group boundary members as weaker negatives or temporarily leave them unselected” is not sufficient as an independent method idea. A future method must develop a materially different complete learning organization, not merely rename the fuzzy zone or change its similarity score.

A possible distinction still worth checking is whether group-level relations can organize the **total negative competition allocated to different candidate groups**, while a separate member-level mechanism determines how the negative contribution is distributed among actual nodes within each group. This is not a confirmed novelty claim: the full Dynamic Division equations remain unavailable, and the relationship to GRAIL, DPCAC and NML-GCL must be checked carefully.

## 6. Evidence limits

- Exact structure-similarity and feature-similarity definitions not verified.
- Exact weighting, thresholding, positive/negative ranking and fuzzy-zone expansion schedule not verified.
- No author code was found in this review.
- True-label and true-class-count use in the full training pipeline not verified.
- Frozen node representation and linear-evaluation protocol not verified.
- No code was run and no experiment was reproduced.
