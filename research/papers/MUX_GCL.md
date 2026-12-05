# MUX-GCL — Multiplex Graph Contrastive Learning with Soft Negatives

## Bibliographic information

- **Paper:** Zhenhao Zhao, Minhong Zhu, Chen Wang, Sijia Wang, Jiqiang Zhang, Li Chen, Weiran Cai. *Multiplex Graph Contrastive Learning with Soft Negatives*.
- **Venue:** Electronics, 2025, 14(2), 396.
- **DOI:** https://doi.org/10.3390/electronics14020396
- **Full text:** https://www.mdpi.com/2079-9292/14/2/396
- **Author code linked by the paper:** https://github.com/MUX-GCL/Code
- **Evidence status:** Full paper method, experiments and ablations checked; public code statically inspected. The published code snapshot is incomplete and was not run.

## 1. Problem and complete framework

MUX-GCL starts from the observation that ordinary node-level GCL mainly contrasts the final representation of a node across two augmented views. However, a GNN's intermediate layer representations already contain information from smaller receptive fields. The paper treats the representation of node i at layer k as an **effective patch** representing the k-hop ego-network around i.

This is not an explicit subgraph encoder followed by pooling. The patch is represented by the node's intermediate-layer embedding.

The complete framework retains a GRACE-style two-view setup:

1. Construct two augmented graph views from the original attributed graph.
2. Encode both views with the same multi-layer GCN.
3. Keep the output of every GCN layer, not only the final layer.
4. Apply cross-scale contrast between the final-layer representation and each layer representation from the other view.
5. Estimate positional affinity between effective patches from a topology-only embedding, then use it to weight negative contributions.
6. Jointly optimize the shared encoder with the weighted multi-scale objective.

Graph augmentation is retained from the base GCL framework. It is not the central contribution of MUX-GCL.

## 2. Multiplex Patch Contrast (MPC)

Let U^(k) and V^(k) be the k-th layer representations from the two views, and let L be the final encoder layer.

For each anchor node i, the paper contrasts:

- U_i^(L) with V_i^(k), for every k from 0 to L;
- V_i^(L) with U_i^(k), symmetrically.

The positive pair is the same central node across views, but the two representations can come from different encoder depths.

For each other node j != i, both its same-view and cross-view k-th layer representations enter the negative denominator. Thus the method does not replace the node identity objective with a node-subgraph classification objective. It extends the same-node identity comparison across representation scales.

Intermediate representations are transformed by feed-forward layers to make their dimensions compatible with the final representation. The scale-specific objectives are combined with coefficients lambda_k, where their sum is one.

For a two-layer GCN, the paper has three comparison scales:

- k=0: projected original node attributes;
- k=1: representation after one message-passing layer;
- k=2: final representation after two message-passing layers.

The important asymmetry is that the final layer is always one side of the comparison, while the other side ranges over all layers. This is not an all-pairs comparison among every layer.

## 3. Patch Affinity Estimation (PAE) and negative samples

The paper argues that two effective patches may overlap in their receptive fields. Therefore, treating every other node as an equally strong negative may push apart nodes whose local structural regions share information.

PAE constructs a topology-only representation using Node2Vec or VGAE. It then pools the topology embeddings of nodes inside each k-hop ego-network to obtain a representation of the corresponding effective patch. Similarity between these pooled topology representations estimates positional affinity.

The paper defines the negative weight as:

- omega_ij^(Lk) = 1 - eta(h_i^(L), h_j^(k)),
- eta is a normalized inner product between topology-only patch representations.

The weight is used in the negative denominator. High positional affinity therefore produces a smaller negative contribution; low affinity leaves a stronger negative contribution.

**Terminology precision issue:** the paper text describes omega as a measure of the likelihood of being a false negative, but Equation (6) defines it as one minus affinity and Equation (2) uses it as the retained negative contribution weight. These roles are inverse in wording. For mechanism description, it is safer to call omega the *negative contribution weight*, not the false-negative probability itself.

The negative candidates remain representations of other real nodes from the two graph views. PAE changes their contribution; it does not replace them with corrupted features or remove the traditional node-negative objective.

## 4. Which representations are trained and which are read out?

- The final-layer node representation is the desired downstream representation.
- Intermediate-layer representations act as training-time comparison targets.
- The topology-only PAE representation supplies negative weights; it is not the final node representation.
- The cross-scale losses all update the shared GCN encoder.
- The paper's downstream protocol uses the learned node embeddings with an L2-regularized logistic-regression classifier. The author code's get_embedding path returns the final GCN output rather than the projected contrastive representation.

Thus, MUX-GCL is a concrete case where intermediate representations help train the final representation without being concatenated into the final readout.

## 5. Author experiments and evaluation protocol

The paper reports experiments on Cora, CiteSeer, PubMed, Amazon-Photo and Amazon-Computers.

- Pretraining is unsupervised and uses the whole graph with node features.
- The main split is 10% training, 10% validation and 80% testing; public citation-network splits are also reported in the appendix.
- Node classification uses L2-regularized logistic regression on the learned embeddings.
- Node clustering is evaluated with KMeans, NMI and ARI.
- The ablation compares same-scale output contrast, cross-scale MPC without PAE, and the complete model. The authors report that both MPC and PAE contribute, with the complete model performing best.
- Their lambda sensitivity experiment reports that cross-scale terms improve over final-layer-only contrast and that the projected input-feature layer is beneficial across the tested datasets.

These are the authors' reported experiments, not a reproduction in this project.

## 6. Static inspection of the linked implementation

Files inspected: model.py, train.py, eval.py, gae.py and config.yaml in the linked MUX-GCL/Code repository.

Confirmed from the visible code:

- The encoder returns the final representation and intermediate representations.
- The same projection MLP is applied to the different layer outputs.
- The loss code contains cross-layer directions for 0-to-final, final-to-0, 1-to-final, final-to-1, and final-to-final comparisons.
- DS matrices weight the negative terms.
- get_embedding returns the final GCN output, not the projection-head output.

Important reproducibility gaps:

1. train.py imports incomplete_negative from pre_train.vgae, but the current repository tree does not contain pre_train/vgae.py. The visible gae.py does not define that imported function.
2. The training entrypoint defaults to config/config40.yaml, while the visible root contains config.yaml and no matching config/config40.yaml path.
3. The parser defaults lambda0=1.0 and lambda2=0.0, making lambda1=0 under the code's lambda1=1-lambda0-lambda2 convention. Running with parser defaults therefore activates only the 0-to-final scale term, not the complete multi-scale objective. This does not establish which command-line overrides were used for the paper's reported results.
4. eval.py uses a 20/80 train-test split, while the paper describes a 10/10/80 train-validation-test split. The training path selects the best embedding/checkpoint using the reported test accuracy over late epochs. This is a code-level test-selection concern and should not be silently treated as the paper's stated protocol.
5. The missing incomplete_negative implementation prevents verification of the exact DS construction and the paper-to-code correspondence of PAE.

The repository is therefore useful for checking the loss organization, but the currently visible snapshot is not a clean runnable reproduction.

## 7. Position in C1-C6

- **C3 — representation responsibilities and sharing:** strong evidence. Intermediate representations participate in training, while the final encoder representation is used for downstream evaluation.
- **C4 — node and multi-scale learning:** strong evidence for cross-layer node identity comparison and implicit k-hop effective patches. It is not a separate graph-level or community-level task.
- **C5 — per-node task assignment:** not addressed. Every node participates in the same scale-wise objective.
- **C6 — training dynamics:** not a curriculum or dynamic task-routing method. PAE is described as one-time preprocessing; the paper does not schedule different tasks over epochs.

## 8. Relevance and limitations for the project

MUX-GCL is unusually close to the project constraints at the paper level:

- unsupervised node representation pretraining;
- no real class labels or class counts in the described pretraining objective;
- traditional other-node negative candidates retained;
- frozen embedding evaluation with logistic regression;
- evaluation on standard homophilous attributed graphs.

Its main contribution is not merely adding more losses. It changes which encoder representations are compared and how the existing real-node negatives contribute across those comparisons.

Limitations that must remain visible:

- It retains GRACE-style graph augmentations.
- Its cross-scale tasks are still variations of the same node-identity objective, not independent semantic tasks.
- The positional affinity is a structural proxy for patch overlap, not a guarantee of semantic same-class membership.
- The paper's code snapshot has missing dependencies/configuration and a test-selection issue; it has not been reproduced here.
- The paper's reported gains and ablations do not establish that the same behavior will transfer to every homophilous attributed graph.

**Current judgment:** MUX-GCL is a strong, directly relevant C3/C4 literature asset. It should be compared with LCN and existing node-global/node-community methods without being mislabeled as a node-to-graph or independent group-task method.

## 9. Comparison with the related method LCN

LCN is an established related method, not a newly introduced paper in this record. The two methods share the idea that shallow/intermediate representations can act as training references while the final deep representation is used downstream, but their learning organizations differ:

- **LCN:** contrasts shallow and deep representations on the original graph, with an additional input-feature-to-shallow-layer contrastive term in the inspected implementation; it does not rely on the same two-view GRACE-style augmentation path as MUX-GCL.
- **MUX-GCL:** uses two augmented views and compares the final layer with every encoder scale. It additionally estimates effective-patch positional affinity and weights the real-node negative contributions.

Thus, MUX-GCL is not simply another name for LCN or a duplicate of its two-level comparison. Both support C3, while MUX-GCL adds a broader scale-wise comparison and explicit soft weighting of negative nodes. Neither method assigns different semantic tasks to different nodes or creates a separate community-level readout.

## 补充核查：跨尺度与负样本学习两条前序线索（2026-11-30）

Electronics正式全文Related Work将前序研究分成两条：
1. **跨尺度GCL：** DGI的node-patch/graph-summary、InfoGraph的不同尺度子结构、MVGRL的扩散增强patch-to-graph；
2. **负样本处理：** ProGCL、AUGCL的可靠性/不确定性估计，以及HomoGCL将邻居作为正样本的关系调整。

作者明确认为已有跨尺度方法可能因大尺度patch引入不一致信息而污染表示；同尺度负样本方法则不能直接处理跨尺度patch重叠导致的假负问题。

### MUX-GCL实际改变的学习组织

- 将同一GCN的每一层节点表示视为以该节点为中心的“effective patch”，不是显式池化生成的子图摘要；
- 最终层表示与另一增强视图中的各中间层表示建立跨尺度正关系；
- 不同中心节点的跨层表示仍进入负向比较；
- 用Node2Vec或VGAE得到的纯拓扑表示，池化成不同hop patch的结构表示，再以位置亲和度给负项赋权；
- 所有层级仍围绕同一节点身份任务组织，不是节点—社区、节点—图摘要或多个独立语义任务。

### 前序关系判断

- **DGI/InfoGraph/MVGRL：** 明确的跨尺度研究先例，MUX-GCL发展的是patch对象构造和比较组织；不应称为MVGRL的直接算法版本。
- **GRACE/GCA：** 同尺度节点InfoNCE的基础参照；MUX-GCL扩展其比较尺度。
- **ProGCL/AUGCL/HomoGCL：** 负样本可靠性/关系调整的相关前序；MUX-GCL把拓扑位置亲和度用于跨尺度patch负项，属于问题适配，不是沿用其BMM/不确定性估计器。
- **LCN：** 本次核查同主题比较资产而非MUX-GCL原文直接前序。LCN在单图浅深层之间比较同一节点；MUX-GCL在两增强视图间由最终层对各中间层比较，并另设patch亲和度负权。

### 贡献与证据边界

MUX-GCL的贡献是将跨尺度patch表示与拓扑软负样本组织结合起来，而不是增加不同语义任务。其ω=1−η是结构亲和度代理权重，不能当作经过校准的真实假负概率。作者代码快照缺少依赖/配置且存在test-selection边界，未运行；作者实验不证明该权重在所有同配图上都能提升冻结分类。
