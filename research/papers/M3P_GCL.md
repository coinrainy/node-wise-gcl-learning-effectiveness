# M3P-GCL — Beyond Homophily: Graph Contrastive Learning with Macro-Micro Message Passing

## Bibliographic information

- **Authors:** Yiyuan Chen, Donghai Guan, Weiwei Yuan, Tianzi Zang.
- **Venue:** AAAI 2025, 39(15), pp. 15948–15956.
- **DOI:** https://doi.org/10.1609/aaai.v39i15.33751
- **Paper:** https://ojs.aaai.org/index.php/AAAI/article/download/33751/35906
- **Public code snapshot inspected:** Yiyuan179/M3P-GCL, main, commit 81fbe0df0c2164c0783aa81e68f616a59a60f972.
- **Evidence status:** Full paper and public training/model/evaluation code statically inspected; not run.

## 1. Complete framework

M3P-GCL studies how graph structure and feature similarity should play different roles in message passing when homophily varies.

It constructs two views:

- a structural view from the original graph;
- an attribute view from a feature-based kNN graph.

The framework assigns one view as the **priority view** and the other as the **supporting view**. For a homophilous graph, the structural view is intended to be priority; for a heterophilous graph, the roles are swapped.

The macro-level component uses Aligned Priority-Supporting View Encoding (APS-VE). The priority view is encoded with an ASP-SGC network. The supporting representation combines local propagation on the supporting view with global-hop propagation from the priority view, using the supporting encoder.

The micro-level component, Adaptive Self-Propagation (ASP), changes how self-information and neighbor information are combined during message passing. It separates the self-loop role from ordinary neighbor aggregation.

These are changes to representation construction and view roles. They do not create independent node-level and graph-level contrastive tasks.

## 2. The actual contrastive objective

The paper uses one symmetric node-identity InfoNCE objective:

- positive: the same node's representation in the priority view and aligned supporting view;
- negatives: other real nodes from the priority view and other real nodes from the supporting view.

The denominator therefore contains intra-view and inter-view real-node negatives. It is not a node-to-global-summary or node-to-community objective.

The final node representation in the public code is the sum of the priority and aligned supporting embeddings.

## 3. The critical label-derived role-selection issue

The paper defines edge homophily using true node labels:

\[
h_e=\frac{|\{(u,v)\in E:y_u=y_v\}|}{|E|}.
\]

It uses this statistic to decide which view should be priority. The public training code explicitly computes:

- h = homophily(data.edge_index, data.y);
- args.ishomo = 1 if h >= 0.5 else 0;
- structural and attribute views are then assigned priority/supporting roles accordingly.

This occurs before contrastive pretraining and affects the training representation pathway. It is therefore label-derived pretraining information and violates the project's no-real-label / no-label-derived-signal requirement.

The contrastive loss itself does not use node labels; the violation is the label-derived graph-level role assignment.

## 4. Code and evaluation checks

Files inspected: train.py, model.py, run.sh and supporting utilities.

Confirmed:
- The structural and feature-kNN views are built from graph edges and node features.
- The two ASP-SGC encoders generate priority and supporting representations.
- The loss uses other real node embeddings from both views as negatives.
- The final embedding is formed from the priority and aligned supporting outputs.
- A Logistic Regression classifier is trained on detached embeddings.
- The training code uses the true-label-derived edge homophily ratio to select view roles.

The code runs multiple seeds and uses validation for downstream classifier selection; the pretraining loss itself does not use labels beyond the role-selection statistic.

## 5. Author experiments and project boundary

The paper evaluates both homophilous and heterophilous graphs, including Cora, CiteSeer and PubMed. It reports node classification with Logistic Regression on the learned embeddings.

The method is useful for understanding:
- priority versus supporting representation roles;
- local supporting propagation combined with global propagation from the priority view;
- real-node negatives across both views;
- the difference between encoder-level macro/micro changes and actual contrastive-task granularity.

However, because the view roles are selected using true-label homophily, the reported method is not a project-compliant unsupervised pretraining method.

## 6. Method design observations

- Two representation sources have asymmetric priority/supporting roles, and the final readout combines both.
- Global priority propagation is part of a node representation pathway, not a separate graph-summary contrastive task.
- View roles are assigned at the graph level rather than routed independently for each node.
- The view roles are selected before training; the method does not describe an epoch-level task curriculum.

**Terminology warning:** “macro-micro” refers to message-passing direction and self-loop processing, not to separate macro-level and micro-level contrastive tasks.

**Current judgment:** a useful reference for joint representation learning with real-node negatives and frozen linear readout, but excluded from strict project-compliant evidence because of explicit label-derived role selection.
