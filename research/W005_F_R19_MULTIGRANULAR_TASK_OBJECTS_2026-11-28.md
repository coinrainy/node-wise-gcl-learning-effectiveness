# W005-F R19：直接多粒度 GCL 的任务对象与负样本证据补强（2026-11-28）

## 0. 本轮任务与完成程度

继续 R18 预定任务：补查 SLGGCL、M3SGCL、MS-CIA、EA-MGCL 的多粒度任务组织；追查 SDCL 全文/代码。保持 W005-F 处于论文拓展阶段，不进行整体综合、方法构思、选题或训练。

**本轮部分完成。** 获得了 SLGGCL、M3SGCL、EA-MGCL 出版页面更具体的章节/摘要信息，并找到 MS-CIA 的一个重要二级分类线索；但四篇方法的关键公式、真实正负样本池和最终冻结读出仍有较大缺口。SDCL 仅补充正式题录与 DOI，未获得可读全文或代码。没有把摘要或二级分类推断成完整机制。

## 1. SLGGCL：明确有 local-local 与 local-global 两种 MI 学习关系，但对象细节仍未知

论文：Shuai An et al., *Simultaneously local and global contrastive learning of graph representations*, Engineering Applications of Artificial Intelligence 145 (2025), 110203. DOI: [10.1016/j.engappai.2025.110203](https://doi.org/10.1016/j.engappai.2025.110203)。

### 已确认的作者机制

出版社页面的摘要、引言及章节摘要显示：
- local views 通过 edge perturbation 和 attribute masking 形成 subgraphs；
- global views 通过 graph diffusion 形成 diffusion graphs；
- 框架包含 view generation、encoder、contrastive loss 三个模块；
- 作者明确称同时最大化 local-local 之间、local-global 之间的 mutual information。

因此，SLGGCL 至少不是“多种视图但只有一种 local-local 任务”的简单例子；作者明确提出了两种不同层次的 MI 学习关系。

### 仍不能确认的关键点

当前可读页面没有提供足以核实下列内容的公式和完整算法：
- local-local 的 anchor 是节点、局部子图，还是局部子图摘要；
- local-global 的 global 对象是整图 summary、扩散后节点表示，还是扩散图级别的表示；
- 两项任务各自的 positive/negative 如何构造；
- MI 具体使用 JS、InfoNCE、DGI 式判别器或其他估计器；
- 是否存在逐节点真实负样本，或只用腐化图/局部子图作负样本；
- 两个任务是否共享同一个编码器及梯度如何合并；
- 预训练标签边界、最终冻结线性读出和测试集隔离。

作者称无需额外标签成本，但这不足以代替完整训练目标及评价协议核查。E 分支已有 [SLGGCL 单篇文档](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/SLGGCL.md)，本轮只补充其任务层次证据，不重复建档或修改 E 分支。

## 2. M3SGCL：多路径 Siamese 子图对比已确认，但真实负池仍无法还原

论文：Rende Hong et al., *Multi-Scale Sub-graph View Generation and Siamese Contrastive Learning for Graph Representations*, Applied Soft Computing 182 (2025), 113608. DOI: [10.1016/j.asoc.2025.113608](https://doi.org/10.1016/j.asoc.2025.113608)。

### 已确认的框架增量

出版社页面进一步确认：
- view generation module 引入 multiple structure views 和 sampled sub-graph sets，形成 high-order 与 global augmented views；
- Siamese module 使用 online encoder 和 target encoder，输出多尺度表示；
- contrastive module 建立 multiple contrastive paths，并以 subgraph-level embeddings 构造 multi-scale loss；
- 作者声称这些表示能够提供更丰富的 positive/negative sample pairs，同时减少对传统 negative sample pairs 的依赖。

论文引言把 Siamese 的动机与 MERIT 等工作联系起来，并将“利用 online 与 target 两套网络的信息”作为其多尺度对比模块的理由。引言把 MERIT 拼写成“MEIRT”，高度可能是排印错误；但在没有完整参考文献表的情况下保留为待确认，不把拼写直接当成新的方法。

### 需要纠正的表面理解

作者一方面强调降低对 negative sample pairs 的依赖，另一方面又明确说多尺度表示用于形成高质量 positive 和 negative pairs。因此，不能将 M3SGCL 描述成 negative-free 或完全不使用负样本。

目前不能确认：
- high-order/global subgraph 的精确构造；
- 子图集合是否以每个节点为中心，还是包含多种采样单位；
- 每条 contrastive path 的 anchor、positive、negative；
- 负样本究竟是其他真实节点、其他子图、target 表示，还是混合候选；
- target encoder 是否 EMA 更新，哪些路径 stop-gradient；
- multi-scale loss 的具体公式及各路径如何共享梯度；
- 是否使用真实标签/类别数；
- 最终读出是否冻结节点表示做线性分类。

作者在讨论中强调非同质/低同配数据集上的表现，Wisconsin 相对第二名提升 19.76% 是作者报告，不代表 19.76 个百分点，也不能外推为真实同配属性图上的收益。该论文仍是重要的多尺度子图任务组织参考，但当前证据不能证明其满足本项目约束。

E 分支已有 [M3SGCL 单篇文档](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/M3SGCL.md)，本轮将出版页面增量记录在本报告，不重复建档或修改 E 分支。

## 3. MS-CIA：出现“节点实例 InfoNCE + 节点—图 JS”双类型线索，但仍非原文公式

论文：Haonan Zhang et al., *Multi-Scale Self-Supervised Graph Contrastive Learning With Injective Node Augmentation*, IEEE TKDE 36(1), 261–274 (2024). DOI: [10.1109/TKDE.2023.3278463](https://doi.org/10.1109/TKDE.2023.3278463)。

作者摘要再次确认：
- injective node augmentation 使用每个节点及其邻居组成的子图，增强节点视图的可区分性；
- subgraph-level objective 比较 augmented 与 original node views；
- graph-level 与 node-level objectives 分别使用原图 global 与 local information；
- 作者报告四个真实世界数据集的节点分类实验。

本轮新增一个重要二级分类线索：Newiz430 的 *A Survey on Self-Supervised Graph Foundation Models: Knowledge-Based Perspective* 配套文献表把 MS-CIA 同时列在：
- node instance discrimination（InfoNCE）；
- node-graph discrimination（JS）。

这提示 MS-CIA 可能同时包含节点实例对比和节点—图/全局表示判别，而不是三个完全同构的 InfoNCE 目标。它与摘要中的多粒度描述相互呼应，但仍是**二级综述分类**，不是作者公式或代码证据。当前不能把 InfoNCE/JS 分别映射到三个目标，也不能确定每项目标的真实负样本池、全局对象、损失权重和共享梯度。

本轮已将该线索补入 [MS-CIA 单篇文档](w005_methods/MS_CIA.md)。全文、公式和作者实现仍未取得；冻结线性评价、标签/类别数边界及同配图适配仍未知。

## 4. EA-MGCL：出版页面增加了社区中心与两种社区任务的证据，但核心未知仍未解决

论文：Xiaoyu Wang et al., *Encoder augmentation for multi-task graph contrastive learning*, Neurocomputing 630 (2025), 129650. DOI: [10.1016/j.neucom.2025.129650](https://doi.org/10.1016/j.neucom.2025.129650)。

本轮通过出版社页面的框架片段和预备知识片段，补充确认：
- Data Augmentation 使用 attribute masking 和 edge dropping 生成两个视图；
- Encoder Augmentation 使用 multi-layer information weighting aggregation；
- 作者明确提出 node-level、node-community-level、community-level 三项 contrastive strategies；
- 社区相关部分的贡献描述进一步提到 density-based community contrastive tasks 和 pooling community contrastive tasks；
- 预备知识定义社区中心矩阵 (C\in\mathbb{R}^{n_C\times d})，其中 (n_C) 为社区中心数量。

这些增量说明作者确实显式建模社区中心，并提出密度型与池化型社区对比任务；但不能据此直接断定两者与 node-community/community 两个目标的具体公式对应关系。社区数 (n_C) 的确定方式、社区检测算法、节点/社区正负样本对象、传统节点负样本是否保留、三项损失权重/更新顺序、真实类别数使用和冻结线性读出仍未核实。

E 分支 2026-11-25 的 [EA-MGCL 机制审查](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/direction-2/research/phase2/direction-2/EA_MGCL_AUDIT_AND_DIRECTION_DECISION_2026-11-25.md)仍是该论文的主要机制边界记录：官方 GitHub 仓库只有约 24.6 MB ZIP，当前环境无法解包读取内部代码；此前也未取得可读全文。此次出版页面增量不改变原报告对关键未知项的判断，也不重复创建 EA-MGCL 主文档或修改 E 分支。

## 5. SDCL：正式题录确认，全文和代码仍受阻

论文：Junheng Zhang, Yutong Wang, Ren Cao, Minhao Zou, Siyang Leng, Chun Guan, *Enhancing Node Classification on Graphs via Stepwise Diffusion Contrastive Learning*, IJCNN 2025, pp. 1–8. DOI: [10.1109/IJCNN64981.2025.11227693](https://doi.org/10.1109/IJCNN64981.2025.11227693)。

本轮通过 DBLP 作者出版列表确认题录、作者、会议与 DOI。IEEE Xplore 页面目前只返回 JavaScript 验证页面；精确题名、作者和 GitHub 仓库检索未找到可确认的公开全文或官方代码。不能仅凭 Stepwise Diffusion 题名推断它是多个训练任务、多个视图，或只是扩散视图中的单一节点身份任务。暂列“正式题录已核、机制未核”。

## 6. 本轮关联认识与覆盖判断

本轮更清楚地看到几种不同的任务组织：
1. **local-local + local-global**：SLGGCL 作者明确提出两类 MI 关系，但具体对比对象和负池未知。
2. **Siamese 多路径子图对比**：M3SGCL 将 online/target、多尺度子图表示与多条对比路径结合；真实负池和路径目标未知，不能称为 negative-free。
3. **节点实例 + 节点—图判别的混合线索**：MS-CIA 的二级 survey 分类提示 InfoNCE 与 JS 两种判别类型并存，但必须由原文公式确认。
4. **节点—社区—社区层次多任务**：EA-MGCL 出版页面确认社区中心、密度型和池化型社区任务主张，但精确任务对象与真实节点负样本仍未知。

这些方式不能简单合并为“多尺度对比”，也不能仅凭任务数量判断有实质互补。当前真正缺少的是各项任务的 anchor/positive/negative、实际负池、共享参数/梯度路径和最终读出证据。

### 本轮质量判断

- SLGGCL、M3SGCL：从摘要级推进到出版页面章节/引言层面的框架证据，但未取得完整损失。
- MS-CIA：新增双类型任务分类线索，发现原有“InfoNCE 单类型”二级记录不充分；仍待原文确认。
- EA-MGCL：新增社区中心矩阵和 density/pooling 任务描述；核心实现未知未变。
- SDCL：只补题录，没有机制进展。

因此 R19 **部分完成**。本轮没有足够证据宣布 C2 覆盖充分，也没有依据把这些论文统一归为满足项目约束的直接方法。未训练、未复现、未选题、未进行方法构思或整体综合。

## 7. 下一轮 R20：继续拓展节点—图/子图判别及多粒度任务脉络

不把 R20 限定为继续重复追索这五篇论文。建议从已知任务对象出发继续扩展可获得完整证据的直接 GCL：
- 节点—图/全局表示判别；
- 节点—子图/局部结构判别；
- 节点实例对比与 node-graph discrimination 联合；
- 同一方法内不同粒度任务的联合更新及最终节点读出。

优先复用历史 DGI、MVGRL、DIMP、DGSI、SPAN、MVMI-FT、HCHSM 等线索，按实际完整机制与任务约束选择代表，不重复已核内容。也继续留意其他新的成熟 GCL 组织方式。目标是理解不同对象如何形成训练正负关系、任务如何共同更新节点表示，而不是把每篇标题含 multi-scale/local-global 的论文都计为直接证据。

对 MS-CIA、EA-MGCL、SLGGCL、M3SGCL、SDCL 的未核项继续保留；若获得全文/代码再按证据价值补核。仍不进入整体综合、方法构思、选题或实验。
