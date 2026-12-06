# GPS — Select Your Own Counterparts: Self-Supervised Graph Contrastive Learning With Positive Sampling

Zehong Wang, Donghua Yu, Shigen Shen, Shichao Zhang, Huawen Liu, Shuang Yao, Maozu Guo. *IEEE Transactions on Neural Networks and Learning Systems* 36(4), 6858–6872, 2025. DOI: [10.1109/TNNLS.2024.3388424](https://doi.org/10.1109/TNNLS.2024.3388424) · [PubMed record and abstract](https://pubmed.ncbi.nlm.nih.gov/38652626/) · [JoVE indexed abstract](https://visualize.jove.com/38652626-select-your-own-counterparts-self-supervised-graph-contrastive-learning-with-positive-sampling).

**Evidence status: bibliographic record and abstract checked only; full paper, exact three objectives, code and evaluation protocol not obtained.** This record intentionally preserves the limited evidence rather than inferring missing formulas.

## 1. Abstract-confirmed method outline

The paper proposes Graph Positive Sampling (GPS), using four complementary graph-derived similarity measurements to select positive counterparts for each node:
- node centrality;
- topological distance;
- neighborhood overlap;
- semantic distance.

The authors state that GPS does not use true labels and can be preprocessed. The paper also proposes three node-level contrastive objectives intended to fuse positive samples and improve representative selection in semantic space. The abstract reports three node-level models built with GPS and experiments against GCL baselines and debiasing methods.

## 2. What cannot yet be claimed

The accessible abstract does not specify:
- the exact definition, normalization or direction of each of the four measurements;
- how the four measurements are combined or whether they form separate candidate sets;
- how many positive counterparts are selected and how ties/empty sets are handled;
- the exact three contrastive objectives, their positive/negative sets and denominators;
- whether all other real nodes remain in the negative pool;
- whether the positive representatives are nodes, group summaries or other objects;
- the encoder, training schedule, frozen representation readout, label/class-count use in hyperparameter selection, or evaluation protocol.

Do not infer these details from the title or abstract.

## 3. Relation to the current research interests

GPS is direct prior art for multi-source positive counterpart selection. Therefore, “combine topology, centrality, neighborhood overlap and semantic similarity to choose positives” is not a new broad idea by itself.

The current research may still study how a trusted positive member set can participate beyond positive selection—for example, whether the relationships of candidate negative nodes to multiple positive members can help distinguish useful hard negatives from likely false negatives. This is a separate working hypothesis, not a claim about GPS or a confirmed novelty claim.

GPS should be revisited if the full paper or author code becomes accessible, especially to inspect the three objectives and their actual negative candidate pools.

No code was run and no experiment was reproduced.
