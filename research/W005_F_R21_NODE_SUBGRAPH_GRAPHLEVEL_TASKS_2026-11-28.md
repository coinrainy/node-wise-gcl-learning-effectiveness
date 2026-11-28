# W005-F R21：节点—邻域/子图、节点—全局与多图图级任务拓展（2026-11-28）

## 0. 本轮任务与完成程度

按 F 分支 R21 任务，继续沿 SubG-Con、InfoGraph、SUGAR 的引用脉络，研究 G-Zoom、HDMI、DCLN、HeGCL、InfoMotif，并补充其他重要节点—子图/图级对比方法。重点区分：
- 单图节点级预训练；
- 多图数据上的节点级跨视图预训练；
- 多图数据上的图级表示预训练；
- 只在下游做图级读出的方法；
- 名称含 self-supervised/MI、但整体训练实际使用标签的方法。

**本轮完成。** 新增 6 份单篇方法文档：G-Zoom、HDMI、DCLN、HeGCL、InfoGraph、SUGAR。InfoMotif 复用 E 分支已有主文档，不重复建档。补充检查作者论文、代码及任务协议。未训练、未复现、未构思新方法、未进行方向综合或选题。

## 1. G-Zoom：单图节点级三尺度联合任务，micro 保留真实节点负样本

论文：Yizhen Zheng et al., *Toward Graph Self-Supervised Learning With Contrastive Adjusted Zooming*, IEEE TNNLS 35(7):8882–8896 (2024). [DOI](https://doi.org/10.1109/TNNLS.2022.3216630)，[arXiv](https://arxiv.org/abs/2111.10698)。

### 完整机制

两个图视图分别来自原图采样和图扩散采样，共享 GNN 编码器。每轮抽取目标节点、top-k 重要邻居及随机补充节点，构成采样子图。Neighborhood Register 通过 PPR/随机游走重要性保存每个目标节点的 top-k 邻居。

三个目标共同训练：

1. **Micro node-node**：同一目标节点跨视图表示为正，两个视图中其他目标节点的真实表示为负。它保留传统真实节点实例负样本，负池范围受目标 batch 限制。
2. **Meso node-neighborhood**：节点表示与另一视图的 top-k 邻域聚合表示匹配；负样本由特征行打乱产生的腐化节点表示构造。
3. **Macro node-subgraph**：节点表示与另一视图的采样子图摘要匹配；负样本仍是腐化节点表示。这里的 macro 是 batch 采样子图摘要，不是整张图的 summary。

总目标为三个损失的加权和。三个目标在同一训练轮次联合优化；progressive zooming 指比较对象从节点、邻域到子图的粒度层次，不是先后切换的训练课程。推理表示为两个视图节点 embedding 的相加。

### 重要证据与边界

作者 Table IV 的 Cora 消融：micro 单独 77.3、meso 单独 83.7、macro 单独 83.4、完整模型 84.7；去掉 micro、meso、macro 分别为 83.7、84.4、84.3。该结果说明在作者 Cora 协议下，三任务联合优于单任务，但不能推广成所有数据集均有同样互补性；ogbn-arxiv 的消融并非每项都严格改善。

论文使用无标签属性/结构预训练并报告 linear node classification，符合本项目主要任务形态。关键边界是只有 micro 使用真实节点负样本，meso/macro 使用腐化负样本。当前没有找到可确认的作者官方代码，机制证据来自完整论文，不声称代码已核。

单篇文档：[G_Zoom.md](w005_methods/G_Zoom.md)。

## 2. HDMI：节点—全局、节点—属性、节点—联合对象三种 MI 目标

论文：Baoyu Jing, Chanyoung Park, Hanghang Tong, *HDMI: High-order Deep Multiplex Infomax*, WWW 2021. [DOI](https://doi.org/10.1145/3442381.3449971)，[arXiv](https://arxiv.org/abs/2102.07810)，[作者代码](https://github.com/baoyujing/HDMI)。

HDI 是单层 attributed network 版本；HDMI 扩展到 multiplex networks。

三种学习信号：
- Extrinsic：节点表示与全局 readout；
- Intrinsic：节点表示与自身属性；
- Joint：节点表示与全局摘要和自身属性的联合对象。

代码中三项均用 BCE 判别器。Extrinsic 和 Intrinsic 的负样本由特征行打乱得到的腐化节点表示构造；Joint 的负样本则通过腐化属性构造。没有传统其他真实节点实例负样本池。

**理论—实现差异：** 论文先将高阶互信息写成两个正向 MI 项减去 joint MI，但作者在训练目标中实际以正权重最大化三项 MI，理由是实验发现最大化 joint MI 也有帮助。因此不能只按高阶 MI 的理论表达式推断真实训练目标。

HDMI 对每个关系层计算三种目标，再对注意力融合后的节点表示计算三种目标。注意力融合和各层损失共同更新编码器。最终读出为节点特定的 attention-fused embedding。

该方法是有价值的多目标节点表示学习实例，但所有负样本都来自 corruption；同时 HDMI 的 multiplex 结构与本项目普通同配属性图并不相同。单层 HDI 是更接近单图任务的部分。

单篇文档：[HDMI.md](w005_methods/HDMI.md)。

## 3. DCLN：真实节点负样本课程与特征维度对比共同训练

论文：Xin Peng et al., *Dual Contrastive Learning Network for Graph Clustering*, IEEE TNNLS 35(8):10846–10856 (2024). [DOI](https://doi.org/10.1109/TNNLS.2023.3244397)，[PubMed 摘要](https://pubmed.ncbi.nlm.nih.gov/37027267/)，[作者代码](https://github.com/XinPeng97/TNNLS_DCLN)。

本轮未取得完整论文正文，故严格区分作者摘要和代码事实。摘要确认 DCCM 将节点相似矩阵与高阶邻接关系联系，将特征相似矩阵与单位矩阵联系，并通过双层课程缓解样本不平衡。

作者代码显示完整目标包括：
1. 原图邻接与 PPR diffusion 两个 GCN 分支的 DGI 式节点—全局腐化判别；
2. 节点级 DCCM：以高阶邻接（默认 A²）形成正关系，从当前真实节点表示的相似矩阵中按 rank 采样负节点；
3. 特征维度级 DCCM：以相似矩阵对角线作为同维度正关系，从其他表示维度采样负维度。

节点级负样本来自其他真实节点表示，按当前相似度排序并随训练推进扩大 rank 区间。它不是标准 InfoNCE，而是正项与采样负项比值形式的自适应对比目标。特征维度级任务不是节点负样本。DGI 项的负样本则仍是 corruption。

代码核查还发现两个必须保留的实现边界：
- 相似矩阵先对 cosine 取平方再指数化，rank 排序依据的是相似度绝对值，而不是带符号 cosine；因此“由易到难”不能简单等同于由低正相似度到高正相似度。
- 负候选没有显式屏蔽 A² 正关系节点，存在负样本与高阶正关系重叠的可能。

预训练损失没有使用真实标签或类别数；标签/类别数用于下游 Logistic Regression。代码对 detach 的最终表示进行线性分类评价。该方法同时涉及图聚类与节点分类评价，完整论文协议仍待补核。

单篇文档：[DCLN.md](w005_methods/DCLN.md)。

## 4. HeGCL：全局 outline 视图与 meta-path 节点语义的跨视图匹配

论文：Gen Shi, Yifan Zhu, Jian K. Liu, Xuesong Li, *HeGCL: Advance Self-Supervised Learning in Heterogeneous Graph-Level Representation*, IEEE TNNLS 35(10):13914–13925 (2024). [DOI](https://doi.org/10.1109/TNNLS.2023.3273255)，[作者代码](https://github.com/shigen97/HeGCL)。

完整论文正文未取得，本轮静态核查作者 ACM 节点分类和 Molecule 图分类代码。

- Outline view：RGCN 编码异构关系图，再经 SALayer。SALayer 在目标节点类型内构造全连接关系并使用 GAT，因此输出的是包含非局部交互信息的节点表示，不是单一图级 readout。
- Meta-path view：多个 meta-path 图分别经过 GCN，得到对应节点的语义表示。
- 正样本：同一个节点的 outline 表示与其 meta-path 表示。
- 负样本：随机置换 meta-path 节点表示后形成的其他真实节点错配表示。
- 多个 meta-path 的正负分数被拼接后交给共享 BCE 判别目标，不是每条 meta-path 都独立拥有完全独立损失。
- ACM 推理只返回 outline 节点表示；meta-path 分支主要在训练时提供语义参照。
- Molecule 图分类任务仍先进行图内节点级跨视图匹配，再对 outline 节点表示按类型求和得到 graph embedding。没有证据表明它另有 graph-to-graph 预训练对比任务。

因此，HeGCL 的 global/outline 是全局结构交互视图，graph-level 主要是下游读出任务；不能仅因论文标题或图分类实验将其归类为 graph-level contrastive objective。其负样本确实来自其他真实节点，但方法面向异构图，不是普通同配属性图直接基线。

单篇文档：[HeGCL.md](w005_methods/HeGCL.md)。

## 5. InfoGraph：多图数据上的 graph-level local-global MI

论文：Fan-Yun Sun, Jordan Hoffmann, Vikas Verma, Jian Tang, *InfoGraph: Unsupervised and Semi-supervised Graph-Level Representation Learning via Mutual Information Maximization*, ICLR 2020. [arXiv](https://arxiv.org/abs/1908.01000)，[作者代码](https://github.com/sunfanyunn/InfoGraph)。

InfoGraph 处理的是一个 batch 中的多张独立图。GIN 各层节点表示被拼接为 local/patch representations；每层再做 graph-level pooling，拼接为每张图的 global representation。

正关系是某张图中的局部节点 patch 与该图自己的 global representation；负关系是同一 patch 与 batch 中其他图的 global representation。负样本单位是其他图的摘要，不是同一张图内的其他真实节点。

无监督 InfoGraph 预训练不使用图标签，冻结 graph embeddings 后做图分类。InfoGraph* 是单独的半监督扩展，不能混入无监督版本。

InfoGraph 是理解 multi-graph graph-level local-global objective 的重要参考，但不能计为单图节点级真实节点负样本方法。

单篇文档：[InfoGraph.md](w005_methods/InfoGraph.md)。

## 6. SUGAR：带 self-supervised MI 辅助项的监督 graph classification

论文：Qingyun Sun et al., *SUGAR: Subgraph Neural Network with Reinforcement Pooling and Self-Supervised Mutual Information Mechanism*, WWW 2021. [DOI](https://doi.org/10.1145/3442381.3449822)，[arXiv](https://arxiv.org/abs/2101.08170)，[作者代码](https://github.com/RingBDStack/SUGAR)。

SUGAR 从每张输入图提取多个子图，编码后用 intra-subgraph attention 得到子图表示；通过 Q-learning 选择 top-k 子图，再构建由重叠子图连接而成的 sketched graph，并用 inter-subgraph attention 建模子图关系。

MI 辅助目标将当前图的子图表示与该图 global summary 作为正关系，将其他图的子图表示与当前 global summary 错配作为负关系；SUGAR-MICorrupt 另有腐化图负样本变体。

但完整训练目标还包含图分类交叉熵，强化学习 pooling 的 reward 由分类准确率决定。作者代码还使用图标签选择不同类别的替代图作为 MI 负样本。因此该方法整体是监督 graph classification，不能因为包含 self-supervised MI 就认定为无监督方法。

SUGAR 是图级子图—全局组织参考，不是本项目的无监督节点级 GCL。另需注意同名缩写的其他 SUGAR 工作不应混合。

单篇文档：[SUGAR.md](w005_methods/SUGAR.md)。

## 7. InfoMotif：复用 E 分支，不重复建档

复用 [E 分支 InfoMotif 主文档](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/InfoMotif.md)。该工作通过 motif-specific MI/DGI 正则组织不同 motif 的局部学习，但完整训练包含监督节点分类，且负样本由腐化视图构造。它是 motif 任务组织的邻近参考，不是本项目严格无监督、保留传统真实节点负样本的直接方法。

## 8. 本轮形成的任务类型地图

| 方法 | 数据/下游任务 | 预训练实际比较对象 | 负样本来源 | 与本项目关系 |
|---|---|---|---|---|
| G-Zoom | 单图节点分类 | 节点、节点—邻域、节点—采样子图 | Micro 为真实节点；Meso/Macro 为 corruption | 直接相关，部分任务保留传统节点负样本 |
| DCLN | 单图节点表示/图聚类 | 节点、特征维度、节点—全局摘要 | 节点级为真实节点 rank 采样；DGI 为 corruption | 直接相关，完整论文仍待补 |
| HDI/HDMI | 单图或 multiplex 节点表示 | 节点—全局、节点—属性、节点—联合对象 | corruption | 任务组织邻近，不保留真实节点负样本 |
| HeGCL | 异构图节点分类/图分类 | Outline 节点—meta-path 节点 | 其他真实节点的错配表示 | 异构图邻近；graph-level 是下游读出 |
| InfoGraph | 多图图分类 | 局部 node/patch—所属图摘要 | 其他图的摘要 | graph-level 邻近，不是节点级负样本 |
| SUGAR | 多图监督图分类 | 子图—图摘要 | 其他图子图；代码用标签选不同类 | 监督邻近，不合规 |
| InfoMotif | 单图节点分类 | motif-specific 局部互信息 | corruption | 监督邻近，不合规 |

## 9. 覆盖判断与质量复盘

本轮确实拓宽了 C1/C2 的任务对象：从节点—图摘要扩展到节点—邻域、节点—采样子图、节点—属性/联合对象、跨 meta-path 节点匹配、multi-graph local-global 和 graph-level subgraph-to-global。

其中最值得保留的直接节点级证据是：
- G-Zoom：真实节点 micro 竞争与腐化 meso/macro 任务并存；
- DCLN：真实节点 rank-selected negatives 与特征维度任务、DGI 目标并存；
- HeGCL：异构图中的真实节点错配负样本，以及训练参照分支与最终读出分支不对称。

但本轮不宣布 C1/C2 覆盖充分。G-Zoom 无作者代码，DCLN 与 HeGCL 的完整论文正文仍待补；图级/多图方法只是邻近任务，不能用来填充单图节点级合规覆盖。C3 获得了融合和读出职责的新证据；C4–C6 仍未完成独立覆盖，InfoMotif/SUGAR 的监督限制不能被忽略。

**研究质量判断：** 本轮有实质增量，尤其纠正了三种容易混淆的情况：图级下游读出不等于图级预训练目标；节点—全局不必然是节点—图摘要对比；self-supervised MI 辅助项不代表整体训练无监督。下一轮仍应扩展和补证，不进入总体综合、方法构思或实验。
 
## 10. 下一轮 R22

继续开放拓展，不因本轮出现 G-Zoom 或 DCLN 就收敛到这两篇。优先：
1. 继续寻找 2023–2026 年单图节点级 node-neighborhood/node-subgraph/local-global 多任务方法，尤其核查哪些任务保留真实节点负样本；
2. 扩展多图 graph-level 的多尺度子图/全局任务脉络（例如 GraphLoG 及更新的 multi-scale subgraph contrast 方法），明确它们与单图节点任务的边界；
3. 若获得可读来源，补核 DCLN、HeGCL 的完整原文，并继续寻找 G-Zoom 作者代码；
4. 回查 C1/C2 之外尚未充分覆盖的 C3–C6，但不要求一轮完成全部专题。

保持论文拓展与完整机制研究，不做整体综合、方法构思、选题或训练。
