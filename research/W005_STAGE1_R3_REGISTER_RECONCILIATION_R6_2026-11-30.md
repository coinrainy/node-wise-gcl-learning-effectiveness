# W005阶段1：202篇论文前序关系与贡献覆盖台账对照（R3-6 R6）

日期：2026-11-30  
分支：phase2/w005-open-gcl  
状态：**P052 PMGCL的正式发表元数据和主要引用前序已核；P062 WLGCL的TMLR正式发表身份及MoCHi/WL前序已核，且发现论文多正样本机制与当前作者代码存在关键差异。P090 GCLPS与WLGCL之间存在重要的同主题近邻关系，已补入比较。两篇最终版全文仍有访问限制。**

## 0. 本轮目标与范围

本轮接续R3-6 R5，处理P052 PMGCL和P062 WLGCL的正式版本、引用前序及实际方法边界，并把WLGCL与P090 GCLPS放在一起比较。

资料来源：
- PMGCL：Springer正式发表页、官方参考文献和Algorithm 1图像；此前已取得的匿名ICLR 2025稿及单篇方法核查；
- WLGCL：TMLR正式目录、作者主页、匿名投稿全文、作者GitHub当前main和固定旧提交；
- ProGCL、NCLA、MoCHi、GCLPS等已有单篇资产及原始论文；
- 没有运行代码或训练，不使用Suitable实验或W001–W004历史结果。

本轮区分正式发表元数据、正式论文可见部分、匿名稿全文、作者代码静态检查和研究者比较，不把匿名稿公式自动当成正式版本已逐式确认。

---

## 1. P052 PMGCL：把BMM从负样本可靠性估计转向正样本识别

### 1.1 正式发表身份与作者前序

正式版本为 *Positive mining in graph contrastive learning*，Guodong Zheng、Yongli Cheng，International Journal of Machine Learning and Cybernetics 17, article 98，2026年2月16日发表。Springer正式页面可见摘要、参考文献和Algorithm 1图像；正文公式及完整消融仍受订阅限制。

正式参考文献明确包括：
- **ProGCL**：图上困难负样本学习；
- **NCLA**：基于可学习图增强的邻居对比学习；
- DGI、MVGRL、GRACE/GCA、SimGRACE等标准GCL基础；
- Beta分布及Beta-mixture相关方法。

### 1.2 ProGCL是最接近的估计器前序，但关系角色相反

ProGCL对当前节点与候选负样本的相似度分布拟合BMM，估计候选成为可靠真实负样本的后验，再用于负项加权或混合负样本构造。

PMGCL将BMM应用于跨视图节点对相似度分布，估计候选正关系的后验，并在warm-up后选择多个正样本。正式Algorithm 1图像确认：在指定epoch E拟合BMM，随后训练阶段依据估计概率选择正样本并使用新的对比目标。

因此，PMGCL的主要发展是**把BMM估计从负样本可靠性转向正样本关系识别**。这是对ProGCL估计器的机制借鉴/角色扩展，不是ProGCL完整算法的直接继承。BMM本身也不是PMGCL新发明。

### 1.3 NCLA与其他正关系方法

NCLA以拓扑邻居作为额外正样本；PMGCL依靠跨视图相似度分布和BMM后验选择正样本，关系来源不同。

与其他近邻方法相比：
- Node Similarity用原始属性/PPR相似度估计anchor条件正负分布；
- IFL-GCL用InfoNCE表示相似度和IOD排序假设发现潜在正关系；
- GCLPS用拓扑一跳与子图图核相似交集构造正关系；
- WLGCL用一跳邻居、特征/WL结构相似交集和MoCHi困难负组织学习。

这些方法都涉及正样本扩展或关系估计，但不是一条连续升级链。

### 1.4 证据边界

正式Algorithm 1图像支持BMM在指定epoch拟合、后续用于正样本选择；正式正文付费墙阻止完整公式和逐项消融核验。具体损失公式、阈值/Top-k细节和最终读出仍以匿名ICLR 2025稿为机制线索，不升级为正式版已逐式确认。未找到作者公开代码。不能把整体作者结果全部归因于BMM正样本选择，也不能把BMM后验称为真实类别概率。

---

## 2. P062 WLGCL：MoCHi机制适配、WL结构关系与多正样本构造

### 2.1 正式发表与作者前序

TMLR正式目录已列出 *Graph Contrastive Learning via Weisfeiler-Leman Dual-View Sampling*，作者为Ziyu Wu、Daniele Malitesta、Giannis Nikolentzos、Fragkiskos D. Malliaros，正式发表时间为2026年8月。当前可直接读取的方法正文仍是OpenReview匿名投稿稿，最终去匿名PDF尚未取得。

匿名稿Related Work明确指出，作者将MoCHi（CVPR 2020）作为hard-negative mining前序，并说明其工作是在图上将MoCHi式负样本插值发展到structure-aware multi-positive setting。该关系应标记为**明确的跨领域机制适配**，而非全新发明负样本插值。

另一条前序是Weisfeiler-Leman算法、WL-subtree kernel及GNN表达能力研究。它们提供结构相似度依据，不是GCL算法继承关系。GRACE、DGI、BGRL、MUSE、PolyGCL、EPAGCL和FOSSIL主要是GCL背景/比较对象。

### 2.2 论文定义的正负关系

匿名稿定义：
- \(P_v\)：原图一跳邻居集合；
- \(P_{feat}\)：当前节点表示中的特征相似候选；
- \(P_{struct}\)：WL refinement得到的结构相似候选；
- \(P_{inter}=P_{feat}\cap P_{struct}\)；
- \(P_{extend}=P_v\cup P_{inter}\)；
- \(N_{hard}=P_{feat}\triangle P_{struct}\)。

因此，WLGCL的完整论文正样本不是单纯的两种相似集合交集，而是**一跳邻居与特征/WL交集的并集**；两种相似来源不一致的候选形成hard-negative集合，再加入MoCHi式负样本插值。

### 2.3 与GCLPS（P090）的近邻关系

WLGCL和GCLPS都将两种不同来源的节点关系用于正样本构造，但集合定义不同：

- **GCLPS：** 原图一跳拓扑候选与k-hop子图图核特征/结构相似候选求交；正关系是两者交集，其余候选作为负关系。
- **WLGCL：** 原图一跳邻居本身进入基础正关系，另加特征相似与WL结构相似的交集；两种相似集合的对称差作为hard-negative来源，再加入MoCHi插值。

GCLPS更严格地要求拓扑一跳与子图核相似同时成立；WLGCL保留全部一跳邻居，并额外加入feature/WL交集。两者是**同主题下不同的集合组织方式**，不是同一公式的简单替换。

GCLPS可访问预印本/正式在线时间早于WLGCL正式TMLR发表；WLGCL匿名稿可读Related Work未发现GCLPS条目。当前只能标记为较早近邻方法/未确认影响关系，不推断直接继承或抄袭；最终TMLR版参考文献仍需核对。

### 2.4 作者代码与论文多正目标的关键差异

对官方仓库main与固定旧提交7cd958d的train.py、custom_loss.py、models/wlhn.py、utils.py逐文件比较，内容完全一致。既有静态实现审查仍适用于当前公开main：

1. 论文定义的额外正关系来自特征相似集合与WL结构相似集合的交集，并与一跳邻居集合合并。
2. 代码通过标准get_masks/DualBranchContrast构造pos_mask和neg_mask；当前路径的正样本是同节点跨视图身份对应，负样本是其他真实节点，并没有把论文定义的P_v一跳邻居加入pos_mask。
3. 代码虽然计算extra_pos交集和extra_neg对称差，但默认self.topN_pos=None，且train.py没有传入topN_pos，因此extra_pos不会进入损失。
4. 若手动设置topN_pos，当前分支从safe_idx取样；safe_idx来自extra_neg对称差，而不是extra_pos交集。因此该可选分支也不能正确实现论文所述的交集正样本。
5. 默认negative_mask仍保留原有真实节点负样本，MoCHi插值产生的合成负样本额外进入损失。

**实现判断：** 当前公开main默认没有实现论文的P_v一跳邻居正样本，也没有实现P_inter额外正样本；其实际训练更接近身份正样本、真实节点负样本、WL/特征不一致hard-negative及MoCHi合成负样本的组合。不能把作者结果当作额外交集正样本机制已被正确实现且有效的证据。

train.py向WLHN传入dataset.num_classes以构造分类器层，但预训练调用return_embedding=True，forward在分类器前返回嵌入，当前对比损失路径不使用该分类器或类别标签。该参数仍形成不必要的类别数配置依赖，项目实现时应移除或明确隔离。

### 2.5 贡献边界

WLGCL的论文贡献主要是：将WL结构相似度与特征表示相似度结合，形成多正关系与结构不一致hard-negative，并将MoCHi式插值带入图对比学习。它不是首次使用负样本插值，也不是首次将结构信息用于正样本构造。

但由于当前作者代码默认未将论文定义的P_v和P_inter加入正样本损失，作者实验不能直接证明多正样本扩展按论文公式实现且有效。代码对hard-negative和MoCHi合成负样本的路径则实际存在。论文主张、匿名稿公式和当前代码必须分开记录。

---

## 3. 放回正关系学习的整体脉络

| 方法 | 关系信息来源 | 正关系组织 | 负关系组织 | 主要前序/关系 |
|---|---|---|---|---|
| NCLA | 原图邻居 | 邻居逐个作为正样本 | 其他节点参与负向比较 | 邻居正样本路线 |
| ProGCL | 负相似度分布 | 保留基础身份正关系 | BMM估计可靠真实负并加权 | BMM负样本可靠性 |
| PMGCL | 跨视图表示相似度 | BMM估计真实正关系并选择多正 | 真实节点候选仍参与对比 | ProGCL估计器的正向适配；NCLA邻居正样本背景 |
| Node Similarity | 原始属性与PPR | anchor条件正分布 | anchor条件负分布 | 连续相似度分布估计 |
| IFL-GCL | InfoNCE学习后的表示相似度 | IOD排序下周期性发现潜在正关系 | 原有真实节点候选仍留在分母 | NaP明确同团队前序 |
| GCLPS | 一跳拓扑与子图图核 | 两类候选取交集 | 其余候选作为负 | NCLA问题递进；另有早期专利线索 |
| WLGCL | 一跳邻居、特征表示与WL结构相似 | 一跳邻居并集feature/WL交集 | 两相似集合对称差及MoCHi插值 | MoCHi机制适配；与GCLPS为较早近邻 |

这组方法说明，正关系扩展至少有不同的信息来源：拓扑邻居、原始属性/PPR、当前编码表示、BMM后验、子图图核和WL结构等价。它们进入正样本集合、采样分布、逐项损失或signed target的位置不同，不能只按“正样本挖掘”归为一个问题。

---

## 4. 本轮完成判断与剩余工作

**本轮已完成：**
- P052正式发表身份、参考文献及ProGCL/NCLA前序边界；
- P062正式TMLR发表身份、MoCHi/WL前序及与GCLPS的近邻关系；
- 对WLGCL当前公开代码与固定旧提交逐文件比较，确认关键代码未变；
- 发现并核实WLGCL默认代码未实现论文定义的两类额外正样本；
- 将P052、P062、P090放入同一正关系研究脉络比较。

**仍未完成：**
1. PMGCL正式论文正文的完整公式、消融和最终readout仍受订阅限制；
2. WLGCL最终去匿名TMLR全文及正式版参考文献仍待直接取得；
3. P050 Node Similarity正式KDD版与预印本差异仍待核；
4. P090与CN119202713A的逐项技术差异和权利要求对照仍待核；
5. 其他专题论文的前序关系和证据边界尚未全部核查；
6. N专题R7-6严格盲审及阶段1总体独立反向审查仍未完成。

**下一步：** 优先补核P050正式KDD版与P090专利逐项差异；随后继续检查其他专题中仅完成第一轮综合或资料受限的论文。阶段1保持开放。
