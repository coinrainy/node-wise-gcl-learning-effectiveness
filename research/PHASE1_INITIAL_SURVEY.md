# Candidate One — Phase 1 Initial GCL Literature Survey

**Date:** 2026-11-25  
**Status:** Initial broad sweep; Phase 1 is still in progress. No research direction or method has been selected.

## 1. Research scope restored from the repository

Candidate One concerns differences in the learning effects produced when the same self-supervised node-level GCL mechanism is applied to different nodes: how the learning signals received by nodes differ, how the training process produces those differences, and how they are reflected in the final frozen node representations.

This is a research perspective, not a prior conclusion that node-wise differences are necessarily a defect, unfairness, or something that should be equalized.

Task constraints remain: unsupervised node-level GCL on real homophilous attribute graphs; no real labels or class counts in pretraining; retain node-level negative samples; evaluate frozen representations primarily with a linear classifier. Papers outside these constraints remain useful as adjacent references, but must be marked as such.

## 2. Historical research accumulation

The prior GCL literature workbook (v0.4) contains a broad historical collection (roughly 289 indexed records, with separate verification and core-reading layers). It is a source of prior work, not a substitute for candidate-one screening. The current repository's literature index was empty at the start of this round, so this survey begins a focused candidate-one pool rather than importing the old library wholesale.

Previously raised papers that should not be treated as new discoveries in this round:
- **POT** — already examined in earlier work. A four-node-path counterexample was previously recorded for the paper's printed node-compactness derivation: direct calculation gave 0.207107 versus 0.418105 from the stated expression; the discrepancy was traced to the neighbor-index-dependent term being lost between Eqs. (19) and (20). Do not spend another round re-deriving or re-running this issue. This challenges that derivation, not the broader possibility of node-wise differences in GCL.
- **NeCo, ROSEN, RELGCL** — already identified as relevant papers in the prior candidate-one discussion. They are included here as known candidates and their mechanisms are being placed in the wider GCL landscape, not presented as newly discovered papers.

## 3. Initial candidate pool

The following groups are temporary retrieval/indexing categories only. They are not fixed research directions.

### A. Papers that directly discuss node-wise learning difficulty, imbalance, or adaptation

1. **POT: Provable Training for Graph Contrastive Learning** (NeurIPS 2023) — node compactness and node-level training imbalance.
2. **HCHSM: Hierarchically Contrastive Hard Sample Mining for Graph Self-Supervised Pretraining** (IEEE TNNLS 2024) — estimates hard nodes using mutual-information agreement and gives selected hard nodes additional hierarchical objectives. It is a direct hard-node precedent, but its MI/corrupted-graph objective is not a drop-in preservation of standard GRACE InfoNCE negatives.
3. **ImGCL: Revisiting Graph Contrastive Learning on Imbalanced Node Classification** (AAAI 2023) — class-imbalance-focused sampling and pseudo-clustering; its cluster count is tied to the number of classes in the reported setup, so it is not directly compatible with the no-class-count constraint.
4. **G2CL: Gradient-guided Graph Contrastive Learning for Eliminating Message Contrastive Conflict** (Neural Networks 2026) — relates message/contrastive conflict to degree imbalance and under-training of low-degree nodes.
5. **MIRAGE: Hierarchical MI-Surrogate Regulation for Graph Contrastive Learning** (2026 submission; official publication status unverified) — highly relevant search lead on anchor-wise MI surrogate setpoints. The primary page was inaccessible in the second sweep. A third-party reproduction of author responses indicates two label-derived auxiliary options in the submitted implementation; the strict label-free path and actual selection protocol require primary-source confirmation. Do not treat this paper as a confirmed admissible precedent.
6. **ASPECT: Robust Graph Representation Learning via Adaptive Spectral Contrast** (2026 preprint) — node-level adaptive spectral fusion; a close example of per-node adaptation, but it adapts frequency mixtures rather than directly measuring each node's overall learning effectiveness.
7. **Enhanced Sample Selection in Graph Contrastive Learning with Attribute-Structure Fusion** (2026) — selects node-specific positive samples using attribute and structural evidence, with deep-clustering-based self-correction; cluster-count assumptions still need checking.
8. **Stage-Aware Graph Contrastive Learning with Node-oriented Mixture of Experts** (AAAI 2026) — node-oriented expert routing, but in text-attributed graphs; domain-specific adjacent evidence.
9. **Uncertainty-aware Dynamic Graph Contrastive Learning for Node Classification and Anomaly Detection** (EAAI 2026) — node uncertainty and temporal-window adaptation; temporal-graph setting, not static attribute graphs.
10. **Mitigating Degree Bias Adaptively with Hard-to-Learn Nodes in Graph Contrastive Learning** (Algorithms 2026) — directly studies degree bias and hard nodes, but uses label-derived information and is not an admissible unsupervised pretraining solution.

### B. Node-specific positive samples, neighborhoods, and structural relations

11. **Contrastive Learning Meets Homophily: Two Birds with One Stone (NeCo)** (ICML 2023) — learns node-specific neighbor sets and uses them both for message passing and group discrimination; it changes the graph/positive-set construction rather than merely adding a loss term. It uses negative nodes, but its single-view group-discrimination objective is not the standard two-view GRACE formulation.
12. **HomoGCL: Rethinking Homophily in Graph Contrastive Learning** (KDD 2023) — assigns different significance to neighboring nodes and expands the positive set; can be combined with a conventional contrastive objective.
13. **Neighbor Contrastive Learning on Learnable Graph Augmentation (NCLA)** (AAAI 2023) — learns graph views with attention and uses neighborhood-aware multi-positive contrast.
14. **Graph Contrastive Learning Reimagined: Exploring Universality (ROSEN)** (WWW 2024) — infers homophilic structure inside each node's ego network and uses the inferred graph for both encoding and localized contrast.
15. **Improving Graph Contrastive Learning via Adaptive Positive Sampling (HEATS)** (CVPR 2024) — learns a node-pair affinity matrix for positive sampling; its block-count hyperparameter is tied to the class count in the reported setup, so it is not directly compatible with the no-class-count constraint.
16. **Select Your Own Counterparts: Self-Supervised Graph Contrastive Learning with Positive Sampling (GPS)** (2025) — selects positive counterparts for each anchor using several structural and semantic criteria.
17. **Rethinking Graph Contrastive Learning Through Relative Similarity Preservation (RELGCL)** (IJCAI 2025) — uses each node's hop-wise neighborhoods to form relative-similarity groups. It replaces the usual cross-view InfoNCE formulation with a structural relative-similarity objective; it is relevant, but not a drop-in method retaining the exact GRACE negative-sampling setup.
18. **Revisiting Positive Samples in Graph Contrastive Learning: From the Perspective of Message Passing (SPGCL)** (ICML 2026) — separates feature dimensions by Dirichlet energy and uses them differently for propagation and positive-sample construction.
19. **Graph Contrastive Learning with Cohesive Subgraph Awareness (CTAug)** (WWW 2024) — uses cohesive subgraph structure to guide view construction, especially for high-degree graphs.
20. **Graph Contrastive Learning with Joint Spectral Augmentation of Attribute and Topology (GCL-JAM)** (AAAI 2025) — changes graph views through joint spectral treatment of attributes and topology.
21. **Beyond Homophily: Graph Contrastive Learning with Macro-Micro Message Passing (M3P-GCL)** (AAAI 2025) — changes message passing and the roles of macro/micro information.
22. **Smoothed Graph Contrastive Learning via Seamless Proximity Integration (SGCL)** (LoG 2024; PMLR 2025) — uses graph proximity to smooth pairwise contrastive penalties.

### C. Negative-sample selection, pairwise reliability, and anchor-specific contrast

23. **AdaS: Boosting Graph Contrastive Learning via Adaptive Sampling** (IEEE TNNLS 2024) — adaptively weights negative samples and regulates the negative-sampling distribution.
24. **Affinity Uncertainty-Based Hard Negative Mining in Graph Contrastive Learning (AUGCL)** (IEEE TNNLS 2024) — estimates pairwise affinity uncertainty and changes the contribution of anchor-negative pairs.
25. **Towards Expansive and Adaptive Hard Negative Mining: Graph Contrastive Learning via Subspace Preserving (GRAPE)** (WWW 2024) — uses cross-layer subspace-preserving evidence to identify likely false negatives; offers masking and positive-expansion variants while retaining a node-level contrastive framework.
26. **A New Mechanism for Eliminating Implicit Conflict in Graph Contrastive Learning (PiGCL)** (AAAI 2024) — code inspection shows a pairwise negative mask updated from changes in pairwise similarity, with a global compensation factor; it retains a GRACE-like two-view encoder and InfoNCE-style objective.
27. **NML-GCL: Negative Metric Learning for Graphs** (IJCAI 2025) — historical ADD-053, confirmed via https://ijcai.org/proceedings/2025/794. Alternating negative-metric network and encoder optimization; retains node-level negatives.
28. **Does Graph Contrastive Learning Need a Large Number of Negative Samples? (E2Neg)** (AAAI 2025) — selects a smaller representative negative set; negatives remain, but their number and selection are changed.
29. **NegAmplify: From Overfitting to Robustness: Quantity, Quality, and Variety Oriented Negative Sample Selection in Graph Contrastive Learning** (Applied Soft Computing 2025) — historical ADD-054; https://doi.org/10.1016/j.asoc.2024.112672. Adjusts quantities across negative difficulty pools.
30. **Pairwise Uncertainty-Based Graph Contrastive Learning (PUGCL)** (IEEE TCSS 2026) — estimates uncertainty for anchor-node pairs and adjusts pairwise contrastive contributions.
31. **Negative Relational Smoothing for Graph Contrastive Learning (NeRS)** (Pattern Recognition 2026) — smooths unreliable relational contrastive signals and uses local multi-hop relations.

### D. Message passing, gradients, optimization, and representation geometry

32. **ReGCL: Rethinking Message Passing in Graph Contrastive Learning** (AAAI 2024) — identifies conflicts between GNN message passing and the contrastive objective; changes both graph structure learning and pairwise InfoNCE weighting.
33. **GradGCL: Gradient Graph Contrastive Learning** (historical GCL-094, 2024) — formal title recovered from the historical index; primary source and mechanism remain unverified in this sweep.
34. **Incorporating Dynamic Temperature Estimation into Contrastive Learning on Graphs (GLATE)** (ICDE 2024) — adapts the contrastive temperature; the temperature is global, although its effect can differ across anchors with different similarity distributions.
35. **Feedback Control for Multi-Objective Graph Self-Supervision (ControlG)** (ICML 2026) — allocates training effort across objectives; objective-level rather than node-level adaptation.
36. **Exploitation of a Latent Mechanism in Graph Contrastive Learning: Representation Scattering (SGRL)** (NeurIPS 2024) — changes representation-space geometry and topology constraints; https://proceedings.neurips.cc/paper_files/paper/2024/hash/d0ffb35aaa7faa894afe5060c694d674-Abstract-Conference.html.
37. **Uncertainty-guided Graph Contrastive Learning from a Unified Perspective** (IJCAI 2025) — UGCL coordinates uncertainty-guided graph construction and contrastive weighting; core method checked in the second sweep, K-means cluster-count dependency remains to be checked.
38. **Boosting Graph Contrastive Learning via Manifold-Guided Representation Disentanglement (MGRD)** (NeurIPS 2026) — separates shared and complementary representation components; relevant to representation geometry, not explicitly node-wise.
39. **Adaptive Multi-view Graph Contrastive Learning via Fractional Continuous Dynamics** (NeurIPS 2026) — generates views through different diffusion dynamics; global dynamics can still affect nodes differently due to local structure.
40. **Architecture Matters: Uncovering Implicit Mechanisms in Graph Contrastive Learning** (NeurIPS 2023) — mechanism-analysis work on the role of the encoder and contrastive objective.
41. **Perfect Alignment May be Poisonous to Graph Contrastive Learning** (ICML 2024) — analyzes when stronger positive alignment can harm representation quality.
42. **Benchmarking Graph Self-Supervised Learning for Node-Level Tasks: Insights and a Strong Baseline** (NeurIPS 2026) — important for node-level evaluation and baseline selection, rather than a direct node-wise learning mechanism.

### E. Adjacent papers to retain with explicit scope flags

43. **Uncertainty-Aware Fuzzy Graph Contrastive Learning** (NeurIPS 2026) — title and venue verified; full mechanism still needs inspection.
44. **Multi-Level Hypergraph Contrastive Learning for Connected Component Awareness (CCAHCL)** (AAAI 2026) — studies component-size dominance and group-level contribution imbalance, but uses hypergraphs.
45. **Graph Contrastive Learning with Optimal Transport for Heterophilic Text-Attributed Graphs (GCL-OT)** (AAAI 2026) — text-attributed and heterophilic setting; transport-based pair relations may be informative, but the target domain differs.
46. **Dual-Kernel Graph Community Contrastive Learning** (AAAI 2026) — shifts some contrastive learning to community-level units; adjacent to node-level learning.
47. **Graph Contrastive Learning with Low-Rank Regularization and Low-Rank Attention for Noisy Node Classification** (UAI 2026) — noisy-label/transductive classification setting; not a direct unsupervised pretraining candidate.
48. **Vertex Entanglement-Enhanced Graph Contrastive Learning for Social Networks** (IEEE TCSS 2026) — uses structural node importance in view construction; social-network-specific.
49. **Structure-Preserving Spectral Graph Contrastive Clustering (SR-SPG)** (2026) — node-adaptive feature gating, but a clustering objective rather than the target node-level pretraining task.
50. **Graph Self-Supervised Learning via Proximity Distribution Minimization (PDM)** (UAI 2023) — useful proximity-based reference, but does not preserve the required traditional negative-sample mechanism.
51. **Feature-Universal Graph Contrastive Pre-Training (FUG)** (NeurIPS 2024) — useful for diverse node features, but its global uniformity formulation is not a direct fit for the negative-sample constraint.

## 4. Current framework-level observations

1. **The direct node-wise literature is real but not one unified problem.** POT studies a theoretical node-compactness quantity; HCHSM selects hard nodes; G2CL studies degree-related message/contrastive conflict; MIRAGE assigns anchor-wise MI targets; ASPECT adapts node-specific spectral mixtures. Their definitions of “node difficulty”, “node reliability”, and “learning effectiveness” are not interchangeable.

2. **The largest related body of work is pairwise and anchor-specific.** Positive sampling, negative mining, false-negative filtering, uncertainty weighting, and relative-similarity objectives already create different training signals for different anchors. A proposal cannot claim novelty merely because it uses node-specific weights or selects different positives/negatives for different nodes.

3. **Message passing and contrastive learning must be analyzed together.** A node can contribute to its own anchor loss and simultaneously affect many other nodes through message passing. ReGCL, PiGCL, G2CL, and SPGCL alter different parts of this interaction; they should not be collapsed into a generic “gradient conflict” category.

4. **Training signals and outcomes are distinct.** Per-node loss, gradient magnitude/direction, positive/negative composition, representation compactness/separation, and frozen linear-classification quality are different measurements. Improvements in one do not establish improvements in the others.

5. **Full-framework comparison is essential.** For each paper, continue recording its encoder, graph views/augmentations, positive construction, negative construction, objective, additional regularizers, optimization schedule, and evaluation protocol. The same mechanism can behave differently depending on what the paper retains from GRACE/InfoNCE and where it changes the pipeline.

6. **Task compatibility must be explicit.** Some relevant papers use the class count, real labels, pseudo-label clustering, temporal graphs, text-attributed graphs, heterophilic graphs, graph clustering, hypergraphs, negative-free objectives, or reconstruction branches. Other papers retain negative nodes but replace standard two-view InfoNCE with group discrimination, mutual-information estimation, or relative-similarity objectives; these are mechanism references, not automatically drop-in compatible baselines. These remain useful for understanding mechanisms, but are not automatically valid candidate solutions for this project.

## 5. Next work within Phase 1

Continue broad retrieval rather than selecting a method now. Prioritize completing full-method checks for MIRAGE, ASPECT, G2CL, SPGCL, ASFS, PUGCL, NeRS, and the positive/negative sampling papers. In parallel, keep searching for additional 2023–2026 work that changes node-wise training exposure, pairwise contrastive signals, message passing, or representation formation. Do not treat the temporary categories above as fixed directions, and do not begin method design until the literature pool is sufficiently broad and the mechanisms have been compared.


---

## 6. 2026-11-25 第二轮：候选池扩展与整体机制比较

### 6.1 本轮完成的工作及证据边界

- 恢复历史文件 GCL_论文主表_第一阶段整合_v0.4.csv：289 条，2023—2026 年记录 252 条。历史分类仅用于检索，不作为研究方向或全部已读的依据。
- 在唯一论文索引 [literature/INDEX.csv](../literature/INDEX.csv) 保留原有 30 条及其编号，增补 79 条经主题初筛的历史记录和 3 条额外核查记录，共 112 条。题录标准化后无完全同名重复。该数量不是已精读论文数，也不是 112 个符合硬约束的方法。
- 阅读状态：13 条 method_verified（含此前记录），1 条 code_checked（此前 PiGCL），39 条 abstract_read（含前轮），59 条 unread（待复核的题录线索）。13 条并不表示已经完整核查所有训练条件。2023/2024/2025/2026 分别 17/26/34/24 条，经典工作 11 条。部分旧 metadata_verified 仍继承历史状态，后续按官方源补齐；MIRAGE/GradGCL 已降级。
- 本轮原文重点核查 GRADE、CSGCL、UGCL、NML-GCL 的核心框架和机制，摘要/官方页面补足多项工作；没有运行新实验或复现。AAAI/CVF 部分原文、G2CL 出版商页面及 MIRAGE 官方页面访问受限。
- 不建立新论文总表、不迁移完整历史母库、不预设研究方向。

### 6.2 已核查核心机制（论文本身事实与分析分开）

| 工作与来源 | 基础及保留机制 | 具体改动及相互作用 | 本主题关联/限制 |
|---|---|---|---|
| [GRADE, NeurIPS 2022](https://proceedings.neurips.cc/paper_files/paper/2022/hash/d13565c82d1e44eda2da3bd00b35ca11-Abstract-Conference.html) | 双图增强、编码、对比学习 | 对低度节点融合相似节点邻域分布，对高度节点进行相似性引导的邻居筛减；首先改变编码的结构条件 | 作者分析度数与社区集中/散布；不能直接推广为所有节点学习差异均是公平性缺陷 |
| [CSGCL, IJCAI 2023](https://www.ijcai.org/proceedings/2023/0229) | 共享 GCN、投影器、同节点正对及视图内/间负对 | CAV、CED 依据社区强度调节属性与边增强；训练中逐步启用社区强度修正相似度，改变节点关系的相对竞争 | 社区条件贯穿视图和目标；社区强度不是独立节点学习效果测量 |
| [UGCL, IJCAI 2025](https://www.ijcai.org/proceedings/2025/629) | 共享编码器、多视图、同节点正对和节点负对 | 基于原图表示的聚类距离离散性估计不确定性，结合属性相似度生成多尺度图结构；不确定性同时调节对比中的节点对贡献 | 结构构造与损失协调；K-means 的 K 是否依赖真实类别数待核，不能先认定任务适配 |
| [NML-GCL, IJCAI 2025](https://ijcai.org/proceedings/2025/794) | 双增强、共享编码、显式节点负样本 | 负度量网络输出归一化的节点对权重，KL 正则约束；编码器和度量网络交替更新，对比分母调整 | 学习信号与表示互为条件；不等于直接解决节点整体学习效果差异 |

共同观察（本研究分析）：同一节点状态可以同时影响结构输入和对比目标，也可能形成反馈。关系估计在早期不可靠时是否引起误差放大，是待验证假设而不是论文共识。

### 6.3 其他机制覆盖与原始来源

下列条目主要来自题录/摘要与历史记录，不称为逐篇完整精读。它们补足整体认识，不是固定研究方向。

- 编码器与正对相互作用：[Architecture Matters](https://papers.nips.cc/paper_files/paper/2023/hash/5acf5a0ee5c17d372bfe7fdaeffd6e33-Abstract-Conference.html)、[SPGCL](https://proceedings.mlr.press/v306/shan26b.html)。消息传递已有隐式对齐作用；SPGCL 按特征的 Dirichlet 能量分工传播与正样本构造。结合历史 ReGCL、PiGCL、G2CL 看传播与对比优化的相互作用，而非将这些机制统称梯度冲突。
- 训练代理与最终表示：[Perfect Alignment May be Poisonous](https://proceedings.mlr.press/v235/liu24bd.html)、[Contrast-Reg](https://openreview.net/forum?id=LdSP6cvTS4)、[SGRL](https://proceedings.neurips.cc/paper_files/paper/2024/hash/d0ffb35aaa7faa894afe5060c694d674-Abstract-Conference.html)。对齐、散开、拓扑及下游泛化不等价，不能把节点损失低视为表示质量高。
- 关系定义及学习单位：[CaliGCL](https://proceedings.neurips.cc/paper_files/paper/2025/hash/b84cbefc3bebbb88811e2ead03c9ef0c-Abstract-Conference.html)、[GALE](https://proceedings.mlr.press/v267/wang25ez.html)、[RELGCL](https://www.ijcai.org/proceedings/2025/358)、[ML²-GCL](https://proceedings.mlr.press/v267/liang25h.html)、[CL-GCL](https://proceedings.mlr.press/v306/liang26y.html)、[Improving GCL with Community Structure](https://proceedings.mlr.press/v286/chen25a.html)。从分块相似度、节点等价关系、相对关系、局部流形到社区表示；需要区分传统节点负对、群体对比和替代目标。
- 难度及训练过程：[HCHSM](https://doi.org/10.1109/TNNLS.2023.3297607)、[Curriculum-guided dynamic division](https://doi.org/10.1016/j.knosys.2024.112163)、[DAMR](https://doi.org/10.1016/j.knosys.2025.114482)、[NegAmplify](https://doi.org/10.1016/j.asoc.2024.112672)、[GRAIL](https://doi.org/10.1016/j.ipm.2025.104211)。分别改变困难节点的训练信号、参与训练样本、增强调整、不同难度池及伪簇间负样本；类别不平衡、节点难度和结构条件是不同问题。
- 近期节点条件化：[ASPECT](https://arxiv.org/abs/2604.01878)、[ASTRA](https://doi.org/10.1016/j.knosys.2026.116803)、[HAGCL](https://doi.org/10.1016/j.patcog.2026.113328)、[NeRS](https://doi.org/10.1016/j.patcog.2026.113714)、[IRGCL](https://openreview.net/forum?id=ALz0Vyf6rh)。分别涉及节点谱信息融合、结构语义证据与温度、同质性/关系/频率适配、关系平滑及度感知目标。IRGCL 仅核实投稿信息，接收状态未确认。MIRAGE 仍为重要但未核实的线索。
- 表示几何和目标：[OS-GCL](https://www.ijcai.org/proceedings/2025/330)、[Fuzzy Boundaries](https://proceedings.mlr.press/v267/lin25b.html)、[BES](https://proceedings.mlr.press/v306/chen26fu.html)。实例分类代理、局部子簇和边界表示，提示应关注最终表示结构及线性分类；后两项任务适配及训练方式需明确核对。
- 其他新发现的检索线索（未按简称另建重复题录）：[CLEAR](https://www.sciencedirect.com/science/article/abs/pii/S0957417425038825) 的可学习数据相关排斥场和动态中心；[FDAGCL](https://doi.org/10.1007/s11063-026-11834-5) 的强弱特征视图；[COIN](https://doi.org/10.1007/s41019-025-00333-7) 的连续增强与一致性/多样性平衡；[GMNI](https://doi.org/10.1016/j.neunet.2024.106804) 的 InfoMin 对抗增强。后续核对正式题录、负样本与训练任务后决定是否增补索引。此前初筛报告中未迁移的条目仍保留为检索线索，不能视为全部排除。

### 6.4 整体理解（本研究的分析，不是已证实的新问题或方法）

节点级目标 L = (1/N) sum_a l_a。即使每个 anchor 的系数相同，InfoNCE 中节点对相似度梯度仍依赖各自正负相似度和 softmax 分布，而不相等。同一节点不仅是自己的 anchor，也是其他 anchor 的正负关系参与者，还是 GNN 邻域消息来源。设共享参数下节点表示为 z_i(θ)，一步更新的一阶近似为 Δz_i ≈ −η J_i sum_a ∇_θ l_a/N。J_i 是该节点表示对参数的 Jacobian。这说明单节点 loss、该节点梯度贡献、共享更新造成的表示变化以及最终冻结表示分类表现不能直接互换。它不是声称这种差异必然有害，也不推出应当均衡梯度或学习效果。

把 GCL 论文放回整个过程：图结构与属性及节点可获得的信息 → 视图和传播 → 表示及节点关系 → 对比目标和训练更新 → 随训练变化的表示与关系 → 冻结表示的分类判别能力。已有工作既改变前端学习条件，也改变关系定义、学习单位、对比目标、优化反馈与表示几何；同一项设计可能同时涉及多个位置。不同工作中的不确定性、节点度数、对齐、正负关系质量、社区强度和梯度冲突，不是统一的学习效果指标。

### 6.5 第一阶段当前状态和下一步

已经形成有依据的广覆盖候选池及初步整体框架认识，但尚未把 112 条候选全部落实到完整训练框架。下一轮仍处于第一阶段：利用已有历史核心阅读记录，补核关键未读论文的真实目标、结构与编码机制、正负样本、训练策略、标签/类别数依赖及冻结评价。重点不是无限扩充篇数，也不是提前确定方向；当不同机制的比较已有充分支撑后，再自然归纳值得探索的问题。暂不进行方法设计、实验或方向决策。

## 7. 第三轮：进一步扩大覆盖并核查完整机制（2026-11-25）

### 7.1 范围、证据与本轮进展
- 恢复第 6 节与原 112 条唯一索引，不重新建立论文库。新增 12 条题录（7 条摘要筛查、5 条官方会议题名线索）；其中部分前轮仅在正文提及但未登记。
- 当前为 124 条候选（2023—2026 年 113 条，经典工作 11 条）；15 条 method_verified、2 条 code_checked、50 条 abstract_read、57 条 unread。状态含历史继承；不是精读总数。将关键的 ASPECT、CaliGCL、SPGCL 提升到与实际证据一致的阅读状态；对若干历史未读候选补充摘要。未运行实验。
- NeurIPS 2026 尚未开会：仅以 [官方会议名单](https://neurips.cc/Downloads/2026) 确认题名，不称为已正式出版全文。MIRAGE 的会议身份得到进一步确认，原文与标签依赖仍待核。ASPECT v2 已改题名，保留原编号。对邻近任务或诊断文献标注范围，不能计作直接符合任务约束的 GCL 方法。

### 7.2 三个代表机制的完整框架比较
| 工作与证据 | 基础框架与保留机制 | 实质变化及相互作用 | 候选一关联与限制 |
| --- | --- | --- | --- |
| [SPGCL, ICML 2026](https://proceedings.mlr.press/v306/shan26b.html)；[同配图分类脚本](https://github.com/hedongxiao-tju/SPGCL/blob/main/model_homo/node_classification_homo.py)（静态代码核查，约 110–169、172–298、309–350 行） | 属性编码、图传播、节点对比，显式非邻居节点负样本；并非直接替换 GRACE 双视图目标 | 根据各属性维度 Dirichlet 能量分为高能量 GCN 分支与低能量无传播变换分支，共享线性参数，表示相加。后期按低能量属性相似度采样原图边；采样边既用于传播又作为多正样本，非邻居作为负样本，排除自身。训练结束用原图编码，可选额外传播，冻结逻辑回归评价。 | 作者指出传播可隐式对齐正样本；本研究理解：显式正关系的作用取决于编码器已实现的对齐。特征划分为全图维度级，不是直接节点级学习质量估计。评价协议需留意额外传播。 |
| [ASPECT, arXiv v2](https://arxiv.org/html/2604.01878v2)，2026-05-06 | 图增强、节点级 InfoNCE 与负样本、冻结线性评价 | 低高频分支编码及节点级融合门控；利用两分支各自的节点级对比损失产生停止梯度的软监督目标，影响融合表示；ASPECT-S 可加入扰动敏感性。 | 训练信号可反馈到节点表示构造，不必仅作损失加权。分支损失不是分类价值的直接度量，混合图与谱偏好差异假设不能无条件推广到真实同配图。 |
| [CaliGCL, NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/b84cbefc3bebbb88811e2ead03c9ef0c-Abstract-Conference.html)；原文方法与评价 | 保留双视图共享编码、对应节点及视图内/间节点对比 | 分块相似度经指数汇聚参与对比；由属性近邻、结构边等构造伪关系监督，训练 MLP 节点对判别器；后续自监督迭代中调整正样本，编码与关系判别相互影响。线性评价采用 10/10/80 划分。 | 模型当前关系判断改变不同 anchor 的对比信号，学习关系与表示共同演化。不能把语义伪监督等同于真实类别；类别数及完整实现尚需核。 |

### 7.3 其他原始来源补查（不建立固定研究方向）
- [Architecture Matters](https://papers.nips.cc/paper_files/paper/2023/hash/5acf5a0ee5c17d372bfe7fdaeffd6e33-Abstract-Conference.html)：原文讨论编码器隐式邻居对齐、ContraNorm 等隐式排斥，以及架构、显式目标与投影的交互；负样本自由变体作为解释机制证据，不作为任务方案。
- [G2CL](https://www.sciencedirect.com/science/article/pii/S0893608026000675)：出版商摘要/引言显示梯度变化参与消息传递与对比冲突识别，调整负关系与消息传播；完整损失和协议仍未复核。
- [NeRS](https://doi.org/10.1016/j.patcog.2026.113714)：多跳视图及不可靠对比关系平滑也涉及噪声正关系；不能仅凭名称理解为负样本筛除。[ASFS](https://doi.org/10.1016/j.array.2026.100795)：属性结构融合、自适应阈值、聚类自校正，尚待核查类别数。
- [PaGCL](https://doi.org/10.1145/3690624.3709307)：静态图增强视图在训练阶段中渐进变化，不等同于按节点难度重分配训练。[FA-GCL](https://www.sciencedirect.com/science/article/pii/S0893608025009256)：动态特征增强。[Sp2GCL](https://proceedings.neurips.cc/paper_files/paper/2023/hash/8e9a6582caa59fda0302349702965171-Abstract-Conference.html)：谱空间编码与 GNN 视图，和 SPGCL 区分。
- [Node Similarity](https://arxiv.org/abs/2208.06743)：KDD 2024 会议正式题名 Enhancing Contrastive Learning on Graphs with Node Similarity；节点相似性与对比关系的估计。另核查多跳视图、类别不平衡、文本图节点专家等旧条目摘要；其中后两类存在任务条件差异。
- 新增索引 C1-113–124：DPCAC（属性/结构双视角聚类与多尺度对比）、多头多跳 GCL、高阶结构表示、AAGCN（参数化增强）、node-level accurate difference（图级对比的邻近参考）、GraphProbe（表示诊断参考）、degree bias（直接相关但标签边界待核）、以及 NeurIPS 2026 五项题名线索（不确定性、流形解耦、多视图连续动力学、节点级基准、噪声消除）。完整题名和 DOI 见 INDEX.csv。

### 7.4 整体认识的推进（本研究的分析）
- 节点在编码器中经历的学习与在对比目标中经历的学习并非相互独立。传播已经产生的结构关系对齐，会改变显式正负关系的实际作用；对比学习也能反向指导表示构造。SPGCL、ASPECT、CaliGCL 提供了三种实质不同的交互实例。
- 节点级自适应并不是统一方法范式：改变节点的输入条件、表示生成、关系判断、对比信号以及共享更新的贡献，可能对应完全不同的实际机制。仅依据是否节点自适应、是否使用困难节点或是否修改损失，不足以判断研究空间。
- 训练动态值得结合已有机制理解：阶段式增强、关系判别迭代、负样本调节等体现训练信号可变。但现有摘要证据不足以断言它们已直接解决节点学习效果差异，或差异必然有害。
- 不把低对比损失、较大梯度、局部更紧密的表示自动等同于较好的冻结分类效果。理解作者的原始实验与任务设置，不能仅根据同名机制类比。
- 本轮记录仅用于第一阶段整体认识，不是研究方向归类或方法草案。

### 7.5 当前缺口与下一步
第一阶段继续开放。重点补核直接涉及困难节点、训练动态及梯度/学习信号变化的工作（包括 POT、HCHSM、G2CL、MIRAGE 的原文/实现边界），并对多尺度关系、表示目标与节点条件变化相关的重要未读候选做更广泛原文检查。优先恢复历史核心阅读证据，不要求对全部题录重复全文阅读。需要核实真实类别数、标签派生信息、显式节点级负样本、冻结线性评价。出版社或原文访问不完整的工作保留证据限制；会议题名不升级为方法结论。不进入方向确定、方法设计或实验。

## 8. 第四轮：节点困难性、训练动态与多层次机制（2026-11-25）

### 8.1 实际工作与证据层级

继续第三轮已有124条索引；对POT、HCHSM重新阅读方法，核查GradGCL、M3P-GCL、Dual-Kernel GCCL、HAR/SHARP核心机制，同时补核G2CL、ControlG、HAUL、LCN、Curriculum-guided dynamic division等原文可访问部分或出版摘要。新增10条去重候选C1-125—134，FDAGCL和COIN读到原文方法节，其余保持摘要级/预印本线索。无新实验、代码执行、研究方向选择。

### 8.2 直接相关机制：不要混同“难度”

| 工作 | 基础与保留机制 | 实质变化、作用位置及边界 |
|---|---|---|
| [POT](https://arxiv.org/abs/2309.13944) | 可与GRACE/GCA/ProGCL等原有节点对比结合 | 允许增强内最坏情形正相似度与负相似度均值之差及其可计算下界代理；作为额外正则约束节点对比稳定性，而非真类紧致度。作者报告节点InfoNCE分布不均及基线改进；不能把稳定性自动等同分类效果，历史理论反例提醒保留。 |
| [HCHSM](https://doi.org/10.1109/TNNLS.2023.3297607) | DGI/MVGRL式互信息、原图和PPR、属性平滑、独立GCN、属性打乱负例 | 全节点节点—图对比；按正负判别得分差筛困难节点参与节点—子图对比，再筛出困难节点参与节点级对比。原文第III节随迭代减少进入细粒度目标的比例。共同训练多个目标。并非传统真实节点负对框架；任务分配不同于加权。 |
| [GradGCL](https://sdiaa.github.io/papers/ICDE2024-ran.pdf) (ICDE 2024) | 保留表示空间对比 | 对表示u求梯度并形成梯度对比项（不是逐节点对共享参数梯度的归因），联合原对比训练。表VII：GRACE Cora 82.86→83.08、CiteSeer 71.53→71.92、PubMed 86.70→86.21；作者指出节点间依赖会限制逐实例梯度做法。不是本项目复现实验。 |
| [G2CL](https://doi.org/10.1016/j.neunet.2026.108605) | 节点级对比及图传播 | 预览：利用梯度变化识别消息—对比冲突，改变负关系和传播，而非对梯度直接对比。全文未核，不能把摘要当成完整机制验证。 |
| [HAR/SHARP](https://doi.org/10.3390/a19070517) | 度偏差与困难节点对比框架 | 真实标签参与正负关系构造、类别数进入权重、再引入伪标签。明确不符合无真实标签/类别数预训练约束，保留机制背景，不作为直接合规先例。 |

POT的最坏情形量、HCHSM的判别分差、GradGCL的表示梯度、G2CL的冲突证据不是同一指标，改变的学习环节也不同。仅凭“困难节点”“梯度”关键词不应合并为一种节点重加权方法。

### 8.3 训练动态：变化的对象不同

HCHSM细粒度任务参与范围随训练缩小；Curriculum-guided dynamic division（https://doi.org/10.1016/j.knosys.2024.112163）按结构/属性和阶段调整正负模糊节点对；此前核查PaGCL改变增强条件、CaliGCL改变正对、ASPECT改变节点表示融合；ControlG（https://proceedings.mlr.press/v306/grover26a.html）为目标级反馈控制而非节点级分配。全局时间调度可对节点产生异质影响，但不等于节点状态反馈。没有把任何上述机制提前确定为研究方向。

### 8.4 表示构造、传播与多层次对比补核

- FDAGCL（https://doi.org/10.1007/s11063-026-11834-5）：BN尺度和输入得分构造强弱节点掩码，保留共享GCN与投影头和节点级对比，强-强跨增强、强-弱对比共同训练。与SPGCL全图属性维度划分不同；硬阈值是否阻断尺度学习、公式求和排除自身与文字是否一致，需代码核查，不判定作者实现错误。
- Dual-Kernel GCCL（https://ojs.aaai.org/index.php/AAAI/article/view/38476）：METIS、节点及社区特征核组合，连接社区所含节点组成正对，负对分母因子化；编码变换预训练后再传播，并可用表示蒸馏降低推理成本。作者消融同配图线性组合更好，单节点核强于单社区核。冻结协议及社区数设置待核。标签同配性出现在理论解释，不能仅据此认定训练使用标签。
- M3P-GCL（https://ojs.aaai.org/index.php/AAAI/article/view/33751）：结构及属性kNN图主辅视图、ASP-SGC区分节点自身和邻居式传播、跨尺度对齐；保留InfoNCE真实节点负样本。原文使用标签派生edge homophily决定主辅角色，在本任务下应单列不直接合规。
- COIN（https://doi.org/10.1007/s41019-025-00333-7）：谱特征值与跨通道属性变换，增强器和共享编码器具有不同MI/一致性/充分性目标；改变增强器与编码器间的训练关系，不是节点专属机制。负样本估计器及协议未核。HAUL不使用显式负样本，LCN逐层对比的具体损失仍待原文。

### 8.5 新候选与边界

新增C1-125—134：FDAGCL、COIN、CLEAR、DCMSL、结构熵编码树GCL、高阶特征交互/对抗Wasserstein对齐、HyperGCL、LLM难负样本、异构图GBGCL、预印本SNGCL。后两类邻近场景与预印本未确认任务适配；不将题录数量等同有效方案数量。其他纯推荐/核心预测线索未加入。全文访问受限包括MIRAGE及若干Elsevier论文；M3P-GCL PDF文本可读但截图失败。未进行作者代码验证。索引中状态为累积阅读程度，并不表示全部方法约束已验证。

### 8.6 当前综合认识与后续

1. 相同训练目标不代表各节点获得同等学习条件；重要的是具体机制如何形成不同学习行为，不能将难度、损失、梯度、分类表现等同。
2. 既有工作确实涉及任务分配、关系调度、增强稳定性、梯度对比、表示构造、多层次关系和传播交互；这些是真实研究积累，而非预设的研究方向。
3. 下一轮继续补查已有索引中未阅读的关系构造、表示目标、结构传播、信息保留、难负样本等工作，尤其2025—2026原文；明确标签/类别数、真实节点负对和冻结线性评价。逐步评估第一阶段的机制覆盖，不以候选数作为完成标准。仍不进入方向选择、方法设计和实验。

累计索引：134条；2023—2026 123条，经典11条；核心机制核查21条，官方代码检查2条，摘要58条，未读53条。

## 9. 第五轮：节点参与、对比关系与整体覆盖度复盘（2026-11-25）

### 9.1 本轮实际工作及证据
从第四轮134条唯一索引恢复进度，静态检查E2Neg、SGCL、GALE、ML²-GCL、CL-GCL和SGRL的官方代码；核查IFL-GCL、MTGCL原文机制；补查8条未读工作摘要和5条新增工作摘要/局部正文。新增候选7条：C1-135 InfoNCE is a Free Lunch for Semantically Guided Graph Contrastive Learning；C1-136 Multi-scale tree-guided contrastive learning for structure-aware graph representation；C1-137 B2-Sampling: Fusing Balanced and Biased Sampling for Graph Contrastive Learning；C1-138 Similarity Preserving Adversarial Graph Contrastive Learning；C1-139 Beyond Smoothing: Unsupervised Graph Representation Learning with Edge Heterophily Discriminating；C1-140 Graph Contrastive Learning with Contextual Integration: Dual Random Walks for Contrastive Views；C1-141 Never judge a node by its neighbors: adaptive multi-perspective contrastive learning for heterogeneous graphs。累计141条（2023—2026 130条，经典11条）；核心机制23、官方代码检查8、摘要65、未读45。状态是累积证据层级，代码检查不等于运行验证或全文精读。无实验、无方向或方法决策。

### 9.2 完整学习框架和实质变化
| 工作、来源 | 保留/改变机制及任务边界 |
|---|---|
| [E2Neg](https://arxiv.org/abs/2503.17908)，[实现](https://github.com/hedongxiao-tju/E2Neg) | 谱聚类选代表节点、重组中心邻域，GCN编码并只在中心集合双向InfoNCE；非中心可作为传播来源而不直接作为对比对象。代码cluster=50默认独立于类别数，原图表示冻结线性评价10/10/80。公开augment原地修改，先改sub_x再编码sub_x和返回值，二者可能相同；svds未显式指定最小谱分量，与论文低频描述需核对。非实际复现。 |
| [ML²-GCL](https://proceedings.mlr.press/v267/liang25h.html)，[实现](https://github.com/a-hou/ML2-GCL) | 原属性局部拟合，权重非负归一化并在训练前生成；单图GCN/dropout，指数余弦加权多正对，零权重节点负对。节点专属关系≠动态反馈。代码稠密矩阵、self mask和best_loss更新变量需核实。 |
| [CL-GCL](https://proceedings.mlr.press/v306/liang26y.html)，[实现](https://github.com/a-hou/CL-GCL) | 原图与粗化图共享GCN，社区—成员正对、社区—社区负对，改变对比单位，不直接符合传统节点负样本。weight.py的单标量除以自身和或回退1，可能恒为1；不以此推断论文结果错误。 |
| [SGCL](https://arxiv.org/abs/2402.15270)，[实现](https://github.com/maysambehmanesh/SGCL) | 双增强与编码，图邻近性平滑正对掩码，负对掩码取补集；真实异节点排斥通过平方误差而不是InfoNCE分母实现，跨视图双向计算。代码节点批归一化、内积与掩码平方细节不同于论文的相似度简述。 |
| [IFL-GCL](https://arxiv.org/abs/2505.06282) | GRACE/GCA预训练，当前相似度周期性筛选潜在正对，修改多正样本目标并继续编码训练。不能把相似度排名当成真实语义概率，具体分母与算法正负集合语义须区分；冻结线性评价见原文，代码尚未核。 |
| [GALE](https://proceedings.mlr.press/v267/wang25ez.html)，[实现](https://github.com/fulowl/GALE) | 单图编码，以结构轨道等价及属性距离定义正对，其补集为负对，softplus内积对比，直接改变学习关系而非视图。结构等价、属性等价与真类等价不同。 |
| [SGRL](https://proceedings.neurips.cc/paper_files/paper/2024/hash/d0ffb35aaa7faa894afe5060c694d674-Abstract-Conference.html)，[实现](https://github.com/hedongxiao-tju/SGRL) | 目标编码器独立散开、在线编码器结构聚合及预测头对齐停止梯度目标，EMA连接，无显式传统节点负对。论文逐epoch测试取最好与本项目协议不同；公开脚本的损失检查点及线性划分也不同。单位向量平均平方散开=1-均值范数平方，不能独立保证均匀或类别可分（本研究数学分析，不否定整体方法）。 |
| [MTGCL](https://doi.org/10.1007/s40747-025-02219-7) | BFS多尺度树参与编码，结构/属性扰动、共享GCN及投影，全图跨视图同节点正对与异节点负对；辅助局部结构目标直接邻居正对，非邻居负对，边权重调节。两个目标可能赋予同一节点关系不同角色，但未证明实际梯度冲突。 |

E2Neg的代表节点参与和传播分工、HCHSM的困难节点多尺度任务分配不同；ML²静态关系、SGCL软关系、IFL/CaliGCL/PiGCL/NML的动态关系改变也不是一种机制。真实节点负对允许不同损失形式，但不将社区负样本、属性负样本、扰乱负例及完全无负样本等同于任务边界。

### 9.3 第一阶段整体复盘（覆盖诊断，不是方向划分）
| 学习过程 | 已有代表证据 | 未核实边界 |
|---|---|---|
| 原图/节点条件、增强 | GRADE、CSGCL、POT、ASPECT、FDAGCL、SP-AGCL | 近期方法标签或图类型依赖；增强稳定性不能代替分类效果。 |
| 编码与传播 | SPGCL、M3P-GCL、E2Neg、MTGCL、Architecture Matters | G2CL原文及实际梯度/传播交互；传播结构和训练评价一致性。 |
| 关系、对比对象与任务 | HomoGCL、NeCo、UGCL、NML-GCL、PiGCL、CaliGCL、IFL、ML²、CL、GALE、SGCL、HCHSM | PUGCL/NeRS完整损失；聚类数、节点负样本及标签边界；不同对象不能合并。 |
| 学习反馈、训练动态 | POT、HCHSM、GradGCL、ASPECT、IFL、PaGCL、ControlG | MIRAGE原文、G2CL全文及最新工作的直接证据；节点难度、损失、梯度贡献、表示变化与结果不是同一量。 |
| 表示与评价 | SGRL、ASPECT、CaliGCL、FDAGCL等 | 节点分类而非仅总体散开、对齐、损失改善；冻结线性评价与验证集/测试集检查点选择，具体机制与收益证据分开。 |

前五轮覆盖了相当多相关GCL学习机制，且已识别大量任务边界；不必无目标扩充索引或要求所有141条完整重读。现阶段仍建议一次聚焦收束补核：直接工作G2CL/MIRAGE/PUGCL/NeRS等原始证据，重要代表方法的类别数/标签/真实节点负样本/冻结评价条件，以及近期官方来源尚未发表全文的条目。分清可直接比较的任务内机制与可借鉴的邻近机制，不把已有关键词作为创新空间耗尽的证据。下一阶段的具体方向由后续综合发现、用户确认；本轮维持第一阶段，无实验或方法设计。论文全文/PDF部分访问受限，ML²/CL/GALE以摘要及代码为主；静态代码问题需要运行或作者版本核实。未穷尽全部GCL论文。

## 10. 第一阶段独立复盘（2026-11-25）

### 10.1 判断与复盘范围
以RESEARCH_TOPIC、STATE、INDEX、五轮SURVEY及独立原始来源检索为依据，不直接采用第9节“较充分”的主观覆盖评级。第一阶段的目标是形成能支持方向发现的整体学习机制认识，而非无限扩充论文、完整综述或提前确定方法。**当前已有广度基础，但不建议正式结束第一阶段。** 原因不只是少数近年论文未取得全文，而是核心机制解释、实验证据及任务适用性综合不足。允许开放讨论，不在本次复盘中固定方向。

### 10.2 审计事实（复盘前快照 fadd6cbdc2e1957949f066ce942e4e7296d70bf4）
- 141条候选：2023—2026年130；23条method_verified、8条code_checked、65条abstract_read、45条unread；31/141为机制或代码阅读状态，并非31个已证实合规方案。
- 40条verification_status=unverified，55条notes_path为空，88条作者字段为空，2条链接为空；7条机制/代码状态无notes_path（C1-006、C1-007、C1-010、C1-014、C1-015、C1-016、C1-029）。31条机制/代码阅读状态中24条仅标记metadata_verified。字段不一致不自动证明未读，但应恢复具体证据，而非按状态计数代替判断。
- 按年份：2023机制/代码5、摘要7、未读8；2024为7/10/10；2025为10/25/7；2026为8/23/10；经典1/0/10。既有历史题录多未转换为可追溯的实际机制认识。
- literature/papers仅模板和README，无独立精读记录；已有完整SURVEY及CSV短备注仍可使用，不要求批量复制记录。关键结论需要原文定位和可复用对比。

### 10.3 独立检索发现的遗漏与纠正
- [RGCCL](https://arxiv.org/abs/2312.04883)：社区结构偏差、表示局部收敛速度差异、下游偏差，直接契合当前研究视角。以2023 arXiv为已确认来源，不宣称正式接收。
- [GCIL](https://doi.org/10.1609/AAAI.V38I8.28738)：不变性学习与表征形成；[GraphECL](https://proceedings.mlr.press/v235/xiao24g.html)：MLP/GNN耦合与结构信息保留；[GraphFM](https://arxiv.org/abs/2406.08310)：图SSL基准及训练停止条件。后者是评价参考，前二者任务适用性待核。它们说明不能只搜节点级权重、难例、正负样本等关键词。
- [DNGCL](https://pmc.ncbi.nlm.nih.gov/articles/PMC11997587/) §5/Table4-5在6个属性图上进行节点分类和聚类；C1-117原“图级判别”归类错误，已纠正；是否合规仍取决于对比负例与训练协议。将前述4条遗漏登记为摘要级，复核[ProGCL](https://proceedings.mlr.press/v162/xia22b.html)与[GraphACL](https://papers.neurips.cc/paper_files/paper/2023/hash/3430bcc30cdaabd0bf6c5d0c31bda67c-Abstract-Conference.html)的摘要与题录，不提升为方法精读。更新后为145条（134条2023—2026）；机制23、代码8、摘要71、未读43。保留前轮历史计数。

### 10.4 核心不足与有针对性的收束工作（建议，不是固定流程）
1. 基础学习机制/分析型工作深度不足。GRACE、GCA、ProGCL、GRADE与Architecture Matters、Perfect Alignment、Contrast-Reg、RGCCL等联系起来，区分传统GCL已具备的能力和具体机制的实际增益。特别注意已有反向证据：GRADE报告GCL本身可缓解度偏差，Perfect Alignment指出低对比损失不必然有利泛化。
2. 原文与实验证据不足。优先提取作者直接观察、主要结果、关键消融/分组/机制分析、适用条件和反例。节点自身loss、节点参与其他anchor/传播、共享参数更新及最后分类效果区别清楚。比较同一学习问题的不同解决方式（如HCHSM困难节点与E2Neg代表节点的任务分配；关系可信度与权重、动态或静态关系），不要以模块名称代替实质比较。没有必要编造新问题或现在进行诊断实验。
3. 任务内与邻近工作应有明晰边界。部分已核查方法不保留真实节点负样本或使用标签/类别数；需对关键代表性方法补核是否符合当前预训练和冻结评价条件，核实关键消融的对照公平性与检查点选择。G2CL、MIRAGE、PUGCL、NeRS等优先尝试原文，不把不可访问的单篇论文设为无限阻塞条件。
4. 证据整合需跨论文：按照实际学习思想比较原框架、改变、保留、相互作用和支持效果的证据；能说明代表机制在整个GCL中的作用、现有研究共识与边界、直接证据与推断的区别。保持研究范围开放，不把这些审计维度固定为第二阶段研究方向。
5. 按需从已积累历史文献恢复证据，再针对缺口检索（核心机制分析、直接节点差异、训练与下游评价）；优先实际相关的论文，不能无目的追逐数量或硬性规定读完全部。可以在一到两轮聚焦补核后重新评估，但是否收束由证据而非轮次决定。

### 10.5 进入第二阶段的判断标准
能够以较可靠原文/实验说明代表性GCL方法的实际学习行为；对直接相关现象已有多来源认识（不以节点差异有害为前提）；理解不同解决方式与适用条件，明确主要任务约束/评价边界；对无法核实或不确定之处有标注且不影响大范围方向发现。并不要求穷尽全部论文、全面复现、提前找出创新点或所有节点指标。不以文献数为完成标准。复盘未执行新实验、未改变研究主题或任务约束，尚未切换阶段。本次为有针对性的抽查，并非对所有141条的逐一内容核验。

## 11. 第一阶段学习机制综合研究（2026-11-25）

### 11.1 范围与证据原则
依据§10独立复盘，不再扩充候选数量。恢复此前机制记录及历史证据，重点重新核对原论文的方法、分析、实验及消融。以下实验数字均为作者结果、来自各自论文协议，并非本项目复现实验；不能跨论文用原始准确率排列方法优劣。不把理论假设或诊断性真实标签用于本项目预训练。当前任务仍为真实同配属性图、无监督节点级GCL、传统实际节点负样本、冻结编码器线性分类；不提前选择方法或方向。

### 11.2 基础GCL机制：隐式对齐、负关系与传播条件
- [Architecture Matters, NeurIPS 2023](https://proceedings.neurips.cc/paper_files/paper/2023/file/5acf5a0ee5c17d372bfe7fdaeffd6e33-Paper-Conference.pdf) Table2、4：GRACE-GCN有/无显式正样本5数据集平均84.87/83.43，去负样本30.37，随机编码67.15；GRACE-MLP有/无正样本平均77.07/62.77，其中Cora67.72/56.10，Photo87.92/65.25。GCN传播承担部分隐式对齐，不能由此推出显式正样本在所有图/结构/框架无用。无负样本及ContraNorm等隐式排斥变体仅机制参考。结合此前SPGCL，正样本的作用依赖已有传播与表示状态。
- [ProGCL, ICML 2022](https://proceedings.mlr.press/v162/xia22b/xia22b.pdf) Fig1、Eq10–12、Table5–6：高相似度的负节点中可混入潜在同类节点；作者从采样的相似度混合分布拟合两成分模型，用相似度与估计可靠性构造负样本权重；mix额外合成负样本。GCA-Photo 92.55，DCL91.02、HCL91.48、MoCHi92.36、Ring91.33、ProGCL-mix93.64；BMM对照优于随机/逆相似度权重。真实标签用于作者诊断，混合成分解释依赖分布假设，不是已知真类概率或每个anchor单独拟合。保留基础双视图节点级对比。
- [ReGCL, AAAI 2024](https://ojs.aaai.org/index.php/AAAI/article/download/28698/29352) §3、4、5.1、5.3 Fig4：分析对输入特征x而非共享参数或单独表示z的梯度，节点经聚合参与多个正负项；GGSL利用复制的编码器估计（stop-gradient），学习边及高阶邻居，GW-NCE权衡InfoNCE分母权重，仍有真实节点负对。作者相对于双消融报告仅改loss约1.0%、仅改结构约1.4%提升；Photo/CS去除高阶邻居后甚至差于双消融。此处支持结构和目标相互依赖，不证明所有梯度冲突有害，也不能推导任一节点应得到相同梯度。冻结表示评价原文明确；未执行代码。
综合：传统GCL的结构传播可同时形成有益的对齐和会改变负样本语义的相关性。不能把正样本、负样本、编码器单独视作互不相关的改进位置。节点作为anchor、作为其他anchor的正负样本、作为消息传播信息源的作用必须区分。

### 11.3 节点差异：传播条件、结构区域与训练动态不是同一量
- [GRADE, NeurIPS 2022](https://proceedings.neurips.cc/paper_files/paper/2022/file/d13565c82d1e44eda2da3bd00b35ca11-Paper-Conference.pdf) Table2/Fig4：Cora按度分组的均值/差异指标GCN86.04/1.70、DGI89.26/0.67、GRACE89.91/0.70、GRADE92.87/0.48；这不是总体分类精度。GCL本身已有缓解度差异的表现。低度邻域丰富与高度邻域筛选共同改变两视图输入；随机采样与确定性近邻存在差异。理论基于特定模型和社区假设；标签用于度分组下游诊断，不自动推出低度一定困难。
- [RGCCL, arXiv 2023](https://arxiv.org/pdf/2312.04883) §3、Eq8–11、Table1/2、Fig5：局部谱分析描述不同社区随传播层深趋于局部稳定空间的速度，**纠正§10可能产生的误解：不是训练epoch收敛速度**。随机粗化、原始与对应粗化节点对齐、超级节点之间负对；因此不满足本项目保留传统节点负样本的要求，仍是高度相关的邻近机制。作者Cora acc/MacroF1 83.1/82.0 vs GGD81.9/80.5；Computers RGCCL81.2/80.2 vs CCA-SSG82.7/76.9，表明总体准确与宏F1可能不同步。Cora群体中心距离均值/标准差GRADE .1983/.0352，RGCCL .0942/.0084；仅为论文定义的表示统计，不排除尺度影响，宏F1也不是纯粹社区偏差指标。分类理论采用局部谱、分布等假设，不是所有真实图的冻结线性分类保证；正式发表状态未确认。
综合：差异可来自节点局部条件及区域传播特性。不同条件不必然有害，也不等于必须平衡训练损失或表示聚集程度。上述传播差异、优化过程差异、最终分类表现差异不可互换。

### 11.4 优化代理、关系质量与最终分类
- [POT](https://arxiv.org/pdf/2309.13944) Fig1/Table2：WikiCS采500对增强，GRACE/GCA/ProGCL节点平均InfoNCE长尾；添加最坏增强下正相似度对平均负相似度的margin代理。作者Micro-F1: GCA-CiteSeer 65.0→69.0；GRACE-Cora78.2→79.2；GRACE-WikiCS80.3→80.6；ProGCL-Photo92.1→92.4。仅证明存在对比表现差异及总体提升，不能识别高损失节点是否分类差、收益是否来自它们；未独立验证全部理论。
- [Perfect Alignment May be Poisonous, ICML 2024](https://proceedings.mlr.press/v235/liu24bd.html) Table1及理论/实验分析：保留节点级InfoNCE，信息保持和谱增强控制对齐与信息保留。GRACE平均83.25→84.28(I)/84.40(S)，GCA83.77→84.46/84.29；原文对应p=.155/.003和.089/.147，部分提升无常用0.05显著性支持。不能推出对齐均有害。POT强调增强稳定的相对margin而非把所有正样本无限拉近，两项发现不冲突。
- [Calibrating and Improving GCL / Contrast-Reg, TMLR 2023](https://openreview.net/forum?id=LdSP6cvTS4) Fig1–2/Eq7：训练loss降低与正样本真实语义概率及校准程度改善不总同步；保留原对比机制并用原始/扰动表示额外判别正则。GCA Photo92.07→93.13；其他数据也报告改善。范数与误差解释依赖具体相似度/判别假设，不能直接推广到所有归一化余弦框架。真实标签用于诊断，不能用于训练代理选择。
- [IFL-GCL, SIGIR 2025](https://arxiv.org/abs/2505.06282) §4.1/4.4.1 Fig3：暖启动后定期利用表示重建潜在正样本；SameClassRatio先增后降、峰值与较好检查点对应；监督相似度和真实标签用于作者诊断，训练代理是当前表示相似度。相关性不证明因果，检查点实际选择和标签是否流入超参数选择仍待官方代码核对。冻结线性分类协议的措辞需按实现确认。
综合：loss、正负分配质量、稳健margin、梯度、表示变化、线性分类是不同层次证据。改进一个优化代理不自动改善真实任务，现有总体准确率消融不能证明特定节点的受益链条。此前观察不应制造一个必须验证的新问题。

### 11.5 节点参与方式：困难样本分配与代表性学习
- [HCHSM, TNNLS 2024](https://lab-ant.github.io/Papers/2024/Hierarchically_Contrastive_Hard_Sample_Mining_for_Graph_Self-Supervised_Pretraining.pdf) Table4/Fig4/Algorithm2：保留全局图—节点基础学习并给筛选出的困难节点提供子图及节点级任务。Cora global→+subgraph→+node=83.3→83.8→84.0，PubMed78.9→80.0→80.4；困难比例过低损害学习覆盖；筛选和额外对比任务同时变化，不能隔离困难节点策略的增益或证明困难节点最终单独受益。扰乱节点/分层局部全局对比与当前传统异节点负样本框架不同，作机制参考。
- [E2Neg, AAAI 2025](https://arxiv.org/pdf/2503.17908) Table3/4 Fig2：选择谱聚类结构代表中心、重构图和增强；中心直接参与节点对比，其他节点通过传播参与学习。Photo随机/全节点/去增强/完整92.42/92.01/92.54/93.36；Computers87.83/88.17/88.18/88.72。代表中心与图结构、增强共同改变；不能认定只减少负样本必然有效，或所有非中心节点收益。原论文10/90划分与历史已核公开代码10/10/80不一致，统一评价后才能横比；聚类数量为调节超参数，需核查选取不依赖真实类别数；epoch计时可能不含聚类等前处理。历史记录中的代码疑点仍保留，本轮未运行。
综合：困难任务分配与代表性训练组织并不矛盾，也没有证明哪一种对所有节点更优。核心是学习对象、信息源及相互作用如何组织，不是简单决定哪些节点需要更多训练。

### 11.6 任务和评价边界、证据剩余缺口
- 保留传统真实节点负对的主要参考：GRACE/GCA及ProGCL、GRADE、POT、Perfect Alignment、Contrast-Reg、ReGCL等；具体代码/数据划分和超参数选择仍需按后续具体方案核对。RGCCL超级节点负对、HCHSM扰乱节点负对、Architecture Matters无负样本变体只作机制参考，不能直接认定任务合规。E2Neg/IFL-GCL需如上核对类别数依赖、检查点与代码。原文中真实标签分析与实际训练标签使用严格区别。
- [GraphFM, 2024](https://arxiv.org/html/2406.08310v2) §3、§4.4/Table6与附录C.4：统一数据处理与搜索预算，选择下游任务作为不同早停标准会改变结果；为评价协议证据，并非本项目直接方法。它不证明每种早停策略都适合本项目。预先明确仅预训练loss/固定轮次/明确允许的验证标准，不用测试标签选择检查点。
- C1-018 AUGCL DOI原错误，修正为10.1109/TNNLS.2023.3339770（[作者机构接受稿元数据](https://ink.library.smu.edu.sg/sis_research/8611/)）；摘要确认节点和图分类、学习亲和不确定性权重。仅核实摘要，不升级。
- G2CL、PUGCL、NeRS仅公开摘要/预览证据，MIRAGE OpenReview原文再次不可访问；不声称完全核实，不作为排除新方向的证据。Perfect Alignment、Contrast-Reg和ReGCL部分原文文本可读、PDF截图受网站访问限制，关键数值采用正文表格/段落核对；仍需后续具体方法相关核查。不是全面系统综述、代码复现或完整理论审计。未增加论文、实验或方法。

### 11.7 整体认识与阶段完成判断
跨论文证据已经能解释：GCL由原图结构与属性、视图/编码传播、关系与对比目标、共享优化及表示演化共同决定学习效果；同一节点既是学习对象又影响其他节点的学习。差异的来源、训练信号与表示结果相互关联但不可简单等同。原论文支持的现象与其改进收益存在适用条件和归因边界，不能将公平性、困难节点优先、均衡损失或更强对齐设为本研究的预设目标。以上是跨机制学习认识，不是第二阶段预定分类。

**独立判断：第一阶段核心目标已基本达到，具备进入第二阶段（开放式研究方向发现）的条件。** 与§10相比，补足基础机制解释、直接差异来源、原文实验/消融、跨机制比较与主要任务边界。继续无目标扩库或试图一次核实所有145条边际价值低。仍不具备直接确定最终创新问题、声称具体研究空白、完成方法或进入实验的条件；近期不完整论文和具体任务适配、评价协议等在第二/三阶段随拟探索方向优先核查，若新证据推翻认识则回到相应机制重查。第二阶段应由实际学习思想自然形成少量待比较方向，不将本节小标题直接变为课题、不以单篇论文已经做过某机制排除整方向、不预先锁定技术路线。阶段正式切换待用户确认。

索引保持145条（2023—2026年134条），阅读状态：method_verified 28、code_checked 8、abstract_read 66、unread 43。状态按实际核查升级；历史记录不追溯改写，未核查条目保持原状。研究结论以本节原文证据与后续具体核查为准，不以计数证明阶段完成。

## 12. 第一阶段整体知识成果

本阶段最终综合认识单独存于 [PHASE1_SYNTHESIS.md](PHASE1_SYNTHESIS.md)，作为第二阶段入口。本文件保留每轮研究及具体证据历史，不重复拼接最终综合报告。2026-11-25：独立判断第一阶段已完成知识目标，第二阶段正式启动待用户确认。详见综合文件末节及 STATE.md。


## 后续元数据修正（2026-11-26）

- **RGCCL / C1-142：** 本报告早期记录“正式发表状态未确认”是当时的历史状态。后续核实其最终版本已发表于 *Transactions on Machine Learning Research*（TMLR, 2025-12），最终标题为 *Understanding Class Bias Amplification in Graph Representation Learning*；早期 arXiv 版本标题为 *Understanding Community Bias Amplification in Graph Representation Learning*。正式题录与链接已更新至 literature/INDEX.csv。
- 任务边界维持原核查结论：RGCCL 的正对为原始节点与对应 supernode，负对只在 supernode 之间采样，不满足保留传统原始节点级负样本的当前任务约束。发表状态更新不改变其任务适配判断。
- 当前问题图谱中的使用方式见 [第四阶段审核修订版问题图谱](PHASE4_NODE_WISE_LEARNING_EFFECTIVENESS_PROBLEM_MAP_2026-11-26.md) 和 [独立审核报告](PHASE4_NODE_WISE_LEARNING_EFFECTIVENESS_AUDIT_2026-11-26.md)。
