# GRASS — Universal Graph Self-Contrastive Learning

## Bibliographic information

- **Authors:** Liang Yang, Yukun Cai, Hui Ning, Jiaming Zhuo, Di Jin, Ziyi Ma, Yuanfang Guo, Chuan Wang, Zhen Wang.
- **Venue:** IJCAI 2025, pp. 3534–3542.
- **DOI:** https://doi.org/10.24963/ijcai.2025/393
- **Paper:** https://www.ijcai.org/proceedings/2025/0393.pdf
- **Author code:** https://github.com/YukunCai/GRASS
- **Code snapshot inspected:** main, commit 76823ec49f18a17683d303056f3c801527d7ff8.
- **Evidence status:** Full paper, theoretical argument, experiments and visible author code statically inspected; code not run.

## 1. Complete learning framework

GRASS proposes augmentation-free node-attribute self-contrast.

It treats attributes as another type of node and constructs a node-attribute bipartite graph:

- original graph nodes form one side;
- feature dimensions/attributes form the other side;
- an edge exists when a node includes an attribute.

The method then creates two representation sources:

1. Node-side representations from the graph topology adjacency matrix A.
2. Attribute-side representations from a PPMI matrix M that captures attribute co-occurrence.

The paper applies separate MLPs to A and M to obtain node and attribute embeddings. The bipartite inclusion matrix determines positive and negative pairs.

## 2. Actual positive and negative objects

- **Positive pairs:** node i and attribute u when X_iu is nonzero.
- **Negative pairs:** node i and attribute u when X_iu is zero.

The contrastive objective maximizes mutual information between node and attribute representations using inclusion and non-inclusion relationships.

There is no explicit node-node InfoNCE objective and no traditional other-node embedding negative pool.

The paper's theoretical result is that two-hop neighbors in the node-attribute bipartite graph correspond to original graph nodes sharing attributes. Optimizing node-attribute self-contrast therefore implicitly encourages some node-node co-inclusion consistency.

This is a meaningful alternative object organization, but implicit node-node attraction through shared attributes is not equivalent to explicitly contrasting an anchor against other real node embeddings as negatives.

## 3. Labels, class count and downstream readout

- The paper describes the method as self-supervised and augmentation-free.
- The pretraining objective is built from graph topology, feature co-occurrence and node-attribute inclusion; no true labels or class count are specified in the objective.
- The paper evaluates node classification on six homophilous and six heterophilous datasets.
- The reported homophilous results include Cora 84.93, CiteSeer 73.47, PubMed 85.18, Wiki-CS 81.35, Amazon-Computers 89.76 and Amazon-Photo 93.26.
- The paper uses Logistic Regression on learned node representations.

These are author-reported results, not a reproduction in this project.

## 4. Static inspection of the author implementation

The public repository exposes Model.py, train.py, loss.py, eval.py and related utilities.

Important observations:
1. The visible recon_feature module initializes topology and PPMI projection matrices with requires_grad=False.
2. The optimizer includes those frozen parameters, but they do not receive gradients. The visible trainable parameters are in the decoder.
3. The downstream get_emb path constructs node/attribute embeddings from the frozen projections and bipartite adjacency, then concatenates node-side and attribute-derived representations. It does not use the trained decoder.
4. Therefore, in this visible code snapshot, the pretraining updates to the decoder do not alter the embeddings returned for downstream Logistic Regression. This is a substantial paper-to-code discrepancy or implementation defect; it must not be interpreted as a failure of the paper's intended method.
5. The visible negative sampler draws random node-attribute pairs and does not explicitly exclude pairs already present in the bipartite inclusion graph, so sampled negatives may include true inclusion edges. This differs from the paper's stated non-inclusion negative set.
6. The visible code applies an edge mask and samples random negatives; the returned remaining-edge set is not used in the shown forward path.

The repository has no README in the visible tree. The code was statically inspected and not run.

## 5. Method design observations

- Node-side and attribute-side representations are jointly involved in one self-contrast objective.
- The second comparison object is an attribute node, not a graph summary, subgraph, community or prototype.
- The comparison candidate unit is node–attribute inclusion/non-inclusion, rather than node–node identity contrast.
- No task schedule or dynamic routing is described; the core framework is a fixed bipartite self-contrast objective.

**Current judgment:** a useful reference for alternative comparison objects and joint representation learning, but not a project-compliant node-level negative-learning method. The paper's theoretical implicit node-node co-inclusion should not be conflated with an explicit real-node negative pool. The public code snapshot has a major readout/training discrepancy and should not be treated as a validated reproduction.
