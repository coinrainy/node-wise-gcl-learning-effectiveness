# SAGCL — Stage-Aware Graph Contrastive Learning with Node-oriented Mixture of Experts

## Bibliographic information

- **Authors:** Xiangkai Zhu, Yeyu Yan, Saiqin Long, Chao Li, Guanwen Chen, Longsheng Su.
- **Venue:** AAAI 2026, 40(19), pp. 16548–16556.
- **DOI:** https://doi.org/10.1609/aaai.v40i19.38695
- **Paper:** https://ojs.aaai.org/index.php/AAAI/article/download/38695/42657
- **Author code:** https://github.com/boshizhu/SAGCL
- **Code snapshot inspected:** master, commit 3af9df9e0cce57a67182877455479124d56ac512.
- **Evidence status:** Full paper and visible code statically inspected; code is incomplete and was not run.

> **Name disambiguation:** This AAAI2026 SAGCL is distinct from the F-branch asset SAGCL_Zhao.md (Structure-Adaptive Graph Contrastive Learning, TNNLS2024).

## 1. Research setting and complete framework

SAGCL studies text-attributed graphs (TAGs), where each node has a textual description. It uses multiple LLMs to encode node text and then aligns the LLM semantics with GNN representations.

The method has two linked components:

1. **Node-oriented Mixture of Experts (NodeMoE):** for each node, learn a different mixture of several LLM expert embeddings. The weights are node-specific and are computed through a low-rank reparameterization.
2. **Stage-aware contrastive learning:** split GNN message passing into a feature-transformation stage (FT) and a feature-propagation stage (FP), then align representations across the LLM, FT and FP stages.

NodeMoE changes which semantic source contributes to each node's reference representation. It does not assign different semantic task types to different nodes: all nodes still participate in the same stage-aware alignment objectives.

## 2. Stage-specific representation roles

Let h_i be the feature-transformation representation, z_i^gnn the feature-propagated GNN representation, and z_i^llm the NodeMoE-fused LLM representation.

The paper defines three main same-node alignment relations:

- **L_ft:** align z_i^llm with h_i.
- **L_fp1:** align z_i^gnn with h_i.
- **L_fp2:** align z_i^gnn with z_i^llm.

Each relation uses a margin-based contrastive/ranking objective. The positive pair is the same node across two stages. Negative examples are obtained by shuffling node representations, so the negative objects are embeddings of other real nodes rather than corrupted features or cluster prototypes.

The paper also adds an upper-bound term for the feature-propagation alignment to constrain excessive drift during message passing. The total loss combines the three stage relations and this upper-bound term.

The final node representation is the GNN feature-propagation output. The LLM/NodeMoE representation is a training-time reference, not the final readout.

## 3. Real-node negative and label boundaries

- The pretraining objective is described as self-supervised and does not use true node labels or the number of classes.
- Negative examples are created by shuffling rows of real node representations. This retains real-node negative objects, but differs from a full all-other-node InfoNCE denominator.
- A random permutation can contain fixed points; the paper/code do not visibly exclude every anchor from its shuffled negative counterpart.
- The method uses three LLM experts and does not require the graph's true class count for NodeMoE.

## 4. Project-constraint boundary

SAGCL is a text-attributed graph method. Its expert sources are LLM embeddings derived from textual descriptions, not generic feature vectors available in an ordinary attributed graph. It is therefore a useful adjacent reference for per-node representation-source selection and stage-specific learning, but not a general method for arbitrary homophilous attribute matrices.

The paper evaluates node classification, node clustering and link prediction on eight TAG datasets, including Cora, CiteSeer, PubMed, WikiCS, Amazon-Photo, Amazon-Computers and ogbn-arxiv.

## 5. Static inspection of the author implementation

Files inspected: README.md, models/SAGCL.py, train_cora.py and args.yaml.

Confirmed:
- The training script loads multiple precomputed LLM embeddings and passes them to NodeMoE.
- The pretraining loss uses shuffled node representations as negatives.
- Labels are used in the visible Cora script for downstream Logistic Regression evaluation, not in the stage-aware pretraining loss.
- The downstream readout uses the GNN feature-propagation representation. The embed method accepts an LLM embedding argument but returns the GNN representation; this is consistent with the paper's training-reference/readout asymmetry.

Important reproducibility/code issues:
1. The README states that core GAugLLM files are missing, and the repository contains hard-coded Windows paths to external data and precomputed LLM embeddings.
2. project_embeddings creates new nn.Linear layers inside each forward call and stores them in a plain Python list rather than a registered ModuleList. They are reinitialized on each call and are not included in the model optimizer. This makes the visible implementation of the LLM projection path unstable and not faithfully trainable.
3. The public training script covers Cora with hard-coded paths, not the full eight-dataset experimental setup.
4. The visible evaluation uses fixed train/test masks and repeated Logistic Regression fits, but does not expose a full validation-based classifier-selection protocol.

These are code-snapshot findings, not evidence that the paper's intended method is invalid. The repository was not run.

## 6. Position in W005-F C1-C6

- **C3:** strong adjacent evidence for training-only reference representations: LLM/NodeMoE representations guide the GNN, while the final readout is the GNN FP representation.
- **C4:** feature transformation, feature propagation and LLM semantic representation are distinct node-level sources, not node/local/global graph summaries.
- **C5:** NodeMoE uses node-specific expert weights; this is per-node representation-source routing, not per-node task-type assignment.
- **C6:** the stage-specific objectives are jointly optimized; there is no epoch-level curriculum in the described framework.

**Current judgment:** a useful C3/C5 adjacent method for node-wise source routing and stage-aware alignment. Its TAG/LLM setting and incomplete implementation prevent treating it as a directly reusable method under the project's general attributed-graph constraints.
