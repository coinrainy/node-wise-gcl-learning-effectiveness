# W005阶段1：202篇论文前序关系与贡献覆盖台账对照（R3-6 R3）

日期：2026-11-30  
分支：phase2/w005-open-gcl  
状态：**第三批5项R主入口完成主要前序关系核查；4项可标记主要前序关系已核，1项因资料受限保留待核。**

> **历史批次说明：** 本报告记录R3-6该批次完成时的核查状态和交接安排；后续批次R3-6 R2—R10均已执行，阶段1已于2026-11-30通过最终验收并正式关闭。文末“下一步/下一批”仅表示当时计划，不是当前待办。当前总体结论以[阶段1总体GCL研究认识](W005_STAGE1_FINAL_OVERALL_GCL_UNDERSTANDING_2026-11-29.md)、[全量论文台账](W005_STAGE1_ALL_PAPERS_REVIEW_REGISTER_2026-11-29.md)和[最终验收意见](W005_STAGE1_FINAL_ACCEPTANCE_REVIEW_2026-11-30.md)为准。

## 0. 本轮目标

继续核查P090、P122、P150、P151、P173的论文自身前序工作、作者明确的问题定位、实际新增机制及证据边界。优先复用单篇方法文档、专题关系报告和原文/作者资料，不重复精读已核机制。

---

## 1. 第三批核查结果

| 台账ID | 论文 | 主要前序/相关工作 | 关系判断 | 台账处理 |
|---|---|---|---|---|
| P090 | GCLPS | SPGCL、GPS、HEATS、FCGL、SAMCL等近邻方法已在单篇资产中比较；正式全文/作者代码不可得 | 机制比较已完成，但论文自身完整相关工作和贡献边界无法充分核实 | 资料受限，保留待核 |
| P122 | SPGCL | HEATS、GPS、ASFS、HiTCo-GCL、HSAN、UGCL、ProGCL等正样本/成员质量和负样本方法 | 以message-passing pre-alignment为问题切入，结合Dirichlet energy区分特征传播与正样本采样；未确认直接继承某一方法 | 主要前序关系已核 |
| P150 | GRASS | DGI、GMI、GRACE、GCA、MVGRL等图自监督/对比框架；视觉领域Self-contrastive Learning | 借鉴视觉自对比思想，将节点—属性包含/不包含关系变为对比对象；属于跨领域思想适配和不同对比对象组织 | 主要前序关系已核 |
| P151 | GTCA | DGI/MVGRL、GRACE/InfoNCE、BGRL/AFGRL、GCA/GCS等 | 明确讨论AFGRL的k-means正样本采样及其随机性，进一步用GCN/NodeFormer表示近邻与拓扑近邻交集构造正关系 | 主要前序关系已核 |
| P173 | ML²-GCL | DGI、InfoNCE、BGRL、MVGRL、GRACE、NCLA；局部线性/流形学习 | 将manifold learning/local linear reconstruction引入单视图节点对比，形成个性化正样本权重；属于跨领域思想适配 | 主要前序关系已核 |

---

## 2. 关键关系判断

### 2.1 GCLPS与SPGCL：同一正样本质量问题下的并行解决方式

两者都改变了节点正样本的构造，但机制明显不同：

- **GCLPS：** 先由原图一跳邻居形成拓扑候选，再以增强视图中的k-hop子图核相似度形成特征候选，最终取两者交集作为正样本。未被选中的节点进入负向比较。
- **SPGCL：** 以原图边作为正样本候选；低Dirichlet-energy特征用于估计正样本采样概率，高能量特征进入GCN传播，以缓解message-passing pre-alignment对正样本学习信号的削弱。

二者都涉及正样本选择，但GCLPS依赖拓扑与子图核证据交集，SPGCL依赖特征能量分工及原边概率采样。现有证据不支持把SPGCL视为GCLPS的扩展，也不支持反向继承关系。

**GCLPS的限制：** 正式出版社页面仅有摘要和部分方法/实验预览，完整公式、相关工作、负分母、冻结读出和作者代码未取得。因此P090不能因为与SPGCL等方法完成机制比较就标记为前序关系已核。

来源：[GCLPS正式出版社页面](https://www.sciencedirect.com/science/article/pii/S1568494626002218)、[SPGCL正式PMLR页面](https://proceedings.mlr.press/v306/shan26b.html)。

### 2.2 AFGRL→GTCA：作者明确的问题递进，而非算法直接继承

GTCA正式论文Related Work明确说明：
- AFGRL在BGRL基础上采用augmentation-free策略，并用k-means采样正样本；
- k-means随机性可能影响下游表现；
- GTCA因此采用GCN和NodeFormer两套编码器，分别构造表示近邻，再与拓扑近邻取交集，形成共同正样本集合。

这是**作者明确的问题递进与正样本机制发展**。不能写成GTCA直接继承AFGRL代码或完整算法：GTCA使用两种编码器共同判断正关系，并加入拓扑近邻交集；AFGRL使用聚类分配产生正关系，训练目标和模型结构不同。

GTCA还在Related Work中回顾DGI/MVGRL、GRACE/InfoNCE、BGRL及GCA/GCS等基础路线。这些属于其研究定位和相关前序，不代表GTCA直接继承这些方法的全部实现。

来源：[GTCA正式AAAI论文](https://ojs.aaai.org/index.php/AAAI/article/download/34054/36209)。

### 2.3 GRASS：视觉自对比思想适配到节点—属性对象

GRASS在正式论文中明确受到视觉领域Self-contrastive Learning（Bae et al., 2023）的启发，但其图上实现不是将图像的多出口网络直接搬到节点实例对比。

它把属性维度视为另一类节点，构造节点—属性二部关系：
- 节点与其包含的属性形成正关系；
- 节点与未包含的属性形成负关系；
- 节点表示来自原图邻接矩阵；
- 属性表示来自属性共现PPMI矩阵。

作者同时回顾DGI、GMI、GRACE、GCA、MVGRL等既有图自监督/对比方法，但没有证据表明GRASS直接继承某一图GCL算法。其贡献主要是改变对比对象单位及关系依据。

**项目边界：** GRASS没有显式传统node-node InfoNCE负样本池；node-node共包含关系是理论上的隐式结果，不能等同于显式其他真实节点负样本机制。因此它是重要的替代目标参照，不是直接满足项目节点级GCL要求的底座。

来源：[GRASS正式IJCAI论文](https://ijcai.org/proceedings/2025/0393)。

### 2.4 ML²-GCL：流形学习机制进入单视图节点对比

ML²-GCL正式论文的相关工作回顾DGI、InfoNCE、BGRL三类GCL范式，并讨论MVGRL、GRACE和NCLA等方法。作者将局部线性拟合/流形学习引入图对比学习，形成：
- 原图单视图训练；
- k-hop邻居作为正样本候选；
- 局部线性重构估计正样本个性化权重；
- 其他真实节点仍作为负样本；
- 最终冻结节点表示进行Logistic Regression评价。

当前没有证据支持ML²-GCL是GRACE、NCLA或MVGRL的直接算法继承。更准确的定位是**跨领域流形学习思想与GCL节点级正样本加权的结合**。它的具体贡献不是“首次使用邻居正样本”，而是把邻居贡献写成由anchor局部属性重构决定的个性化权重。

来源：[ML²-GCL正式PMLR页面](https://proceedings.mlr.press/v267/liang25h.html)。

---

## 3. 本轮台账更新

本轮已更新202篇身份台账：
- P122 SPGCL：主要前序关系已核；
- P150 GRASS：主要前序关系已核；
- P151 GTCA：主要前序关系已核；
- P173 ML²-GCL：主要前序关系已核；
- P090 GCLPS：保留待核，明确正式全文、完整相关工作和作者实现尚不可得。

更新后，明确标记“前序关系仍需逐篇核验”的R主入口由13项减少为9项：
P021、P038、P048、P050、P052、P062、P090、P184、P194。

**这9项仍只是台账中明确标记的子集，不是全部未完成关系数量。** 其他条目仍需根据专题覆盖、资料限制和单篇证据逐项判断。

---

## 4. 本轮增量关系

1. GCLPS与SPGCL属于正样本选择问题下的并行路线，不是前后继承；
2. AFGRL→GTCA属于作者明确的问题递进：由聚类正样本采样发展到双编码器近邻与拓扑交集；
3. GRASS将视觉Self-contrastive Learning适配为节点—属性自对比，改变对比对象单位；
4. ML²-GCL将局部线性重构/流形学习用于节点正样本个性化加权，不是直接继承某一GCL算法。

这些关系补充到POSREL及R3-6后续总表时，应保持上述证据强度，不将引用、思想借鉴或问题递进升级为算法继承。

---

## 5. 当时下一批（已完成）与当前接续

P184 RELGCL与P194 SimGRL已在[R3-6 R4第四批报告](W005_STAGE1_R3_REGISTER_RECONCILIATION_R4_2026-11-30.md)完成主要前序关系核查。

**当时识别的剩余待核项目（后续已定向核查；资料限制仍按台账保留）：** P021、P038、P048、P050、P052、P062、P090。前四项有完整原文但自身相关工作仍需逐项追溯；后三项存在正式版本、匿名稿或全文资料限制。继续按台账逐项处理，不把7项误认为全部剩余工作。
