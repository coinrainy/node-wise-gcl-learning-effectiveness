# W005阶段1：202篇论文前序关系与贡献覆盖台账对照（R3-6 R2）

日期：2026-11-30  
分支：phase2/w005-open-gcl  
状态：**第二批5项R主入口完成主要前序关系核查；3项可标记主要前序关系已核，2项保留资料/版本限制。**

> **历史批次说明：** 本报告记录R3-6该批次完成时的核查状态和交接安排；后续批次R3-6 R2—R10均已执行，阶段1已于2026-11-30通过最终验收并正式关闭。文末“下一步/下一批”仅表示当时计划，不是当前待办。当前总体结论以[阶段1总体GCL研究认识](W005_STAGE1_FINAL_OVERALL_GCL_UNDERSTANDING_2026-11-29.md)、[全量论文台账](W005_STAGE1_ALL_PAPERS_REVIEW_REGISTER_2026-11-29.md)和[最终验收意见](W005_STAGE1_FINAL_ACCEPTANCE_REVIEW_2026-11-30.md)为准。

## 0. 本轮目标

继续按202篇论文身份台账顺序，对P052、P057、P058、P060、P062核对论文自身前序工作、作者明确的问题定位、实际新增机制和证据边界。

本轮优先使用单篇资产、已有POSREL/NEGREL及原论文/作者资料；不重新精读无关论文，不扩大论文池。

---

## 1. 第二批核查结果

| 台账ID | 论文 | 主要前序/相关工作 | 与前序工作的关系 | 台账处理 |
|---|---|---|---|---|
| P052 | PMGCL | ProGCL、NCLA、GRACE、GraphCL、GCA、MVGRL等 | 明确引用ProGCL；两者均使用BMM思想，但PMGCL估计潜在正对，ProGCL估计真实负样本可靠性，不能认定算法直接继承 | 资料受限，保留待核 |
| P057 | SGCL（Smoothed Graph Contrastive Learning） | GRACE、GraphCL、CSSL、DGI、InfoGraph、MVGRL、BGRL、GBT、ProGCL、AUGCL、GSCL | 作者明确将这些方法作为不同GCL路线讨论；SGCL以几何邻近信息平滑正负关系，不直接继承其中某一算法 | 主要前序关系已核 |
| P058 | SIGNA | GRACE、GraphCL、DGI、MVGRL、MERIT、NCLA、SUGRL、AFGRL、Local-GCL、GSCL、GraphCL-NS、GMI，以及PHASES对应论文 | 明确把SUGRL作为邻居感知方法进行比较，并进一步允许部分邻居在训练轮次间改变正负角色；PHASES只确认出现在参考文献中 | 主要前序关系已核 |
| P060 | SUGRL | DGI、GMI、GRACE、GCA、MVGRL、GIC等 | 作者将其作为先前无监督图表示方法进行比较；通过multiplet目标去掉常规图增强和判别器，不是直接扩展某一单篇GCL算法 | 主要前序关系已核 |
| P062 | WLGCL | MoCHi等困难负样本混合方法，以及WL结构关系学习 | 明确借鉴MoCHi的困难负样本插值，再适配到WL双视图和结构/属性不一致节点的多正/困难负任务 | 匿名审稿稿，保留待核 |

---

## 2. 关键关系判断

### 2.1 ProGCL与PMGCL：BMM角色不同，不能仅凭相同模型认定继承

正式PMGCL出版社页面确认其使用Beta Mixture Model估计节点对成为真实正关系的概率，并在参考文献中引用ProGCL。

但两者的估计对象相反：
- ProGCL：根据anchor与候选负节点的相似度分布，估计真实负样本可靠性，并结合困难程度调整负项；
- PMGCL：根据节点对相似度分布，估计潜在正样本概率，并构造多个正样本。

因此，当前可以确认“明确引用＋相近的混合模型关系估计思想”，不能确认其完整算法直接继承ProGCL。PMGCL正式全文仅有摘要、参考文献和算法图等预览信息；详细公式仍依赖匿名稿，正式版与匿名稿的一致性未核。故P052继续保留待核。

来源：[PMGCL正式出版社页面](https://link.springer.com/article/10.1007/s13042-025-02924-2)、[ProGCL正式论文](https://proceedings.mlr.press/v162/xia22b.html)。

### 2.2 SGCL与GSCL：名称相近但不是同一论文

本轮核对正式论文附录A.2：
- **SGCL**：Smoothed Graph Contrastive Learning via Seamless Proximity Integration，使用Taubin、bilateral和diffusion smoothing，把图几何邻近信息引入正负节点对的学习惩罚；
- **GSCL**：Graph Soft-Contrastive Learning via Neighborhood Ranking，依据邻居/距离排序构造相对相似度目标。

SGCL明确讨论GSCL，并指出其需要稠密测地距离矩阵、在大图上计算成本较高；同时SGCL也比较ProGCL和AUGCL的困难负样本估计方式，强调自身不是概率估计或完全忽略负样本，而是通过几何邻近关系改变正负配对的惩罚。

这是作者明确的问题定位与不同解决方式，不是SGCL直接继承GSCL的排序损失。

来源：[SGCL正式PMLR论文](https://proceedings.mlr.press/v269/behmanesh25a.html)、[作者完整稿及附录](https://www.lix.polytechnique.fr/~maks/papers/LOG2024_SGC_learning.pdf)。

### 2.3 SUGRL→SIGNA：作者明确的邻居学习问题递进

SIGNA正式论文在相关工作中明确说明SUGRL的邻居学习方式：对anchor节点，利用GCN输出及邻居的MLP输出形成正向比较。

SIGNA进一步指出，直接信任邻域关系可能使模型过度依赖不确定的邻居信息，因此提出soft neighborhood awareness：
- 通过dropout形成结构相关但随机扰动的表示组合；
- 每轮随机改变部分邻居的正负角色；
- 不把所有原图邻居永久固定为正样本。

因此，这一关系可以标记为**作者明确讨论的前序问题与机制递进**。但SIGNA没有直接继承SUGRL的multiplet loss；两者的比较目标、正负组织和单视图训练方式不同。

来源：[SIGNA正式AAAI论文](https://ojs.aaai.org/index.php/AAAI/article/download/34282/36437)、[SUGRL正式AAAI论文](https://cdn.aaai.org/ojs/20748/20748-13-24761-1-2-20220628.pdf)。

### 2.4 PHASES→SIGNA：只确认引用关系

SIGNA正式论文的参考文献列有Sun等人2023年的《Progressive hard negative masking: From global uniformity to local tolerance》，即PHASES对应论文。

但SIGNA没有在正文中将自身方法描述为PHASES的扩展，也没有采用PHASES逐步屏蔽当前最相似负样本的同一训练日程。SIGNA主要改变原邻居的正负角色，作用对象和训练行为不同。

因此维持“引用关系/相关工作”，不升级为直接方法继承。此前R3-2的关系判断仍成立，但应补充其准确证据是参考文献，而不是SIGNA正文明确提出算法承接。

### 2.5 WLGCL→MoCHi：跨领域机制借鉴，不是图GCL算法继承

WLGCL匿名稿明确说明，其困难负样本构造受MoCHi启发：先依据结构/属性两种视图的不一致选择困难负样本，再通过anchor-hard和hard-hard表示插值产生更难的样本。

WLGCL的图上新增是：
- 以Weisfeiler-Leman结构关系和属性表示共同形成双视图；
- 以两种视图不一致的节点构造困难负样本；
- 在多正关系目标中使用混合困难负样本。

MoCHi提供的是困难负样本插值机制来源，不是图上的前序方法。WLGCL仍是匿名TMLR审稿稿，最终发表版本、完整代码和类别数/负池边界未确认，P062继续保留待核。

来源：[WLGCL匿名审稿稿](https://openreview.net/attachment?id=uuk14WVKyj&name=pdf)。

---

## 3. 本轮台账更新

本轮已更新202篇身份台账：
- P057 SGCL：主要前序关系已核；
- P058 SIGNA：主要前序关系已核；
- P060 SUGRL：主要前序关系已核；
- P052 PMGCL：保留待核，明确正式版仅预览且BMM正/负作用与ProGCL不同；
- P062 WLGCL：保留待核，记录MoCHi跨领域机制借鉴及匿名稿限制。

更新后，台账中明确标记“前序关系仍需逐篇核验”的R主入口由16项减少为13项：
P021、P038、P048、P050、P052、P062、P090、P122、P150、P151、P173、P184、P194。

**这13项仍只是台账中明确标记的子集，不是全部剩余工作数量。** 其他条目仍需按专题状态、资料限制和单篇证据逐项判断。

---

## 4. 对既有发展关系报告的增量

本轮新增或细化了三项跨论文认识：
1. ProGCL与PMGCL均使用BMM思想，但估计对象分别为负样本可靠性和正样本概率；
2. SGCL与GSCL是不同论文，SGCL明确将GSCL作为排序型相对学习前序参照，并指出计算边界；
3. SUGRL→SIGNA属于作者明确的问题递进；PHASES→SIGNA只确认参考文献引用，不是算法继承。

这些关系应同步补入POSREL/NEGREL及R3报告的交叉索引，避免同一关系在不同专题中出现不同标签。

---

## 5. 当时下一批（已完成）与当前接续

P090、P122、P150、P151、P173已在[R3-6 R3第三批报告](W005_STAGE1_R3_REGISTER_RECONCILIATION_R3_2026-11-30.md)完成对照。

**当时交接的下一批（后续已完成）：** P184、P194，并继续检查其他专题状态中未核或资料受限的论文。继续复用已有单篇资产与专题报告，不重新扩大论文池。
