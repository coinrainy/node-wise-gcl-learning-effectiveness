# RCLG — Robust Contrastive Graph Clustering with Adaptive Local-Global Integration

## Bibliographic information

- **Authors:** Lei Zhang, Fubo Sun, Haipeng Yang, Zhong Guan, Likang Wu.
- **Venue:** IJCAI 2026 Main Track, pp. 3214–3222.
- **DOI:** [10.24963/ijcai.2026/357](https://doi.org/10.24963/ijcai.2026/357).
- **Official paper:** [IJCAI proceedings and full text](https://www.ijcai.org/proceedings/2026/357).
- **Code linked by the proceedings:** [vege12138/w2](https://github.com/vege12138/w2), checked at commit \`c0638ba0b5f9ac74e5c657ab4ae1c3e9c3b8b04a\` (last commit 2025-05-08, predating the 2026 proceedings version). The repository snapshot therefore cannot automatically be treated as the final paper implementation.
- **Evidence:** Full proceedings text and the linked repository's \`main.py\`, \`Train.py\`, \`model.py\`, \`opt.py\`, and \`utils.py\` were statically checked. No code was run.

## 1. Paper-level framework

RCLG targets attributed graph clustering and combines three representation roles:

1. **Multi-scale local representation:** repeatedly propagates node features over the normalized adjacency, stacks representations from different propagation depths, and uses max-pooling plus multi-head attention to adaptively fuse the different receptive fields for each node.
2. **Global semantic context:** periodically obtains cluster centers from the locally fused node representations and uses them as keys/values in a multi-head attention module. Each node attends to global cluster prototypes, then combines the result with its local representation.
3. **Representation and clustering objectives:** the paper describes an instance-level InfoNCE loss, a neighbor-supervised loss based on adjacency, and a clustering alignment loss between soft assignments and a sharpened target distribution.

The global cluster centers are therefore primarily a **representation context source** in the architecture. They are not described as a separate node-to-prototype contrastive loss or a community-community contrastive task.

## 2. Node negatives and group roles

The paper explicitly describes the instance-level objective as pulling the same node together across two views and pushing apart different node pairs. The official code implements this with:
- two view-specific node embedding matrices;
- a \(2N\times2N\) similarity matrix;
- a diagonal mask;
- cross-view same-node positives;
- all other real node embeddings in the two views as negatives.

Thus, the instance-level component retains real node negatives.

The cluster centers play a different role: they are global attention keys/values that inject cluster-level semantic context into each node representation. The clustering alignment loss is a KL-style assignment objective. This should not be mislabeled as an independent community contrastive task.

## 3. Official-code audit and project boundaries

### 3.1 True class-count dependence

The public \`main.py\` sets:

\`opt.num_classes = len(torch.unique(data.ndata['label']))\`

The model uses \`opt.num_classes\` as the number of global cluster centers, and its K-means call uses that value. Therefore the public code directly uses the true number of classes to determine the number of clusters during pretraining. This violates the project's no-real-class-count constraint.

### 3.2 Objective difference

The paper describes a neighbor-supervised loss \(L_{ns}\) that encourages adjacent nodes to have similar embeddings. The public \`Train.py\` instead:
- computes node-node similarities;
- applies row-wise min-max scaling and normalization;
- treats the resulting similarities as adjacency logits;
- applies binary cross-entropy against the original adjacency matrix.

This is an adjacency reconstruction/prediction-style objective in the code, not merely a pairwise neighbor-similarity term. The project's core pretraining task excludes edge prediction/reconstruction.

The public training objective is \`infoNEC + loss_adj + lambda_pq * pq_loss\`. The code therefore should not be assumed to implement the paper's stated objective exactly.

### 3.3 Other implementation differences

- The \`GlobalMultiHeadAttention\` stores cluster centers in a plain Python dictionary containing an \`nn.Parameter\`; the centers are replaced by K-means outputs every five epochs. The dictionary parameter is not registered as a normal module parameter, and the code does not implement the paper's stated jointly learned center update in the straightforward way.
- The class named \`VAE\` does not use its \`encoder_fc_mu\`, \`encoder_fc_log_var\`, or decoder in the forward path; the actual path applies an MLP and Gaussian noise.
- Clustering ACC/NMI/F1 are computed every epoch against true labels, and the best metrics are tracked across epochs. The public script does not provide a frozen-linear node-classification protocol and uses labels for evaluation selection.

### 3.4 Project assessment

RCLG is not directly compliant because the public implementation uses the true class count, includes adjacency BCE reconstruction, and evaluates clustering rather than frozen linear classification. Its methodological relevance is the distinction between:
- **cluster centers as attention context** that alter the node representation pathway; and
- **cluster centers as explicit contrastive objects** that enter a node-to-prototype or prototype-to-prototype loss.

These are different task organizations. RCLG is a useful neighboring method for comparing representation roles and learning objects, not a direct project baseline.
