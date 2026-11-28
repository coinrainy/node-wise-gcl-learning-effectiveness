# W005-E R4 — 群体形成方式与实际学习用途
2026-11-28，W005总体路线A部分，E3首组。恢复main共同指导/共享基础、W005路线和资产规范、E STATE、三个子分支最新目录及[旧EA-MGCL审查§2.3/2.5](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/direction-2/research/phase2/direction-2/EA_MGCL_AUDIT_AND_DIRECTION_DECISION_2026-11-25.md)。按已记录任务选择DPCAC与IGCL-CS，不另做大规模搜索；同时利用F已经研究的STAR补充重叠集合形成方式，非新增主文档。未获新训练/正式选题授权。

> **当前GCL术语说明（2026-11-29）：** 本报告保留当轮研究记录。涉及节点级跨视图同一实例匹配时，当前统一称“节点实例对比”；“其他真实节点负样本”不表示已知语义异类。多视图、多尺度、多粒度和层次化按具体对象与结构分别理解，统一规则见[GCL术语与研究内容全面复审](W005_E_GCL_TERMINOLOGY_AND_CONTENT_AUDIT_2026-11-29.md)。

## 1. 本轮资产与证据
- [DPCAC主文档](w005_methods/DPCAC.md)（[固定40655b5](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/40655b558eeab6d5e4e35ede3b16214fbea05d36/research/w005_methods/DPCAC.md)）：KBS 2025 [正式预览](https://www.sciencedirect.com/science/article/pii/S0950705125012882)确认双视角聚类和多尺度自适应负学习的作者动机；全文与数值消融仍不可得。[固定作者代码1073eddb](https://github.com/elianafang/DPCAC_CSC/tree/1073eddb08e7871cf38e51f4d7a0c2d18079af40) README指定main_new39.py、model_new39.py、functional.py、eval_new.py、四数据集配置已实核。
- [IGCL-CS主文档](w005_methods/IGCL_CS.md)（[固定4868c0e](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/4868c0e990feaabbcec13278ebe55e3e212b912c/research/w005_methods/IGCL_CS.md)）：UAI2025 [正式题录](https://proceedings.mlr.press/v286/chen25a.html)、[原文可读版](https://openreview.net/pdf/aa9ac4d13602d35a2ee199cd0a8f5d444b513f4b.pdf)§3 Eq3–7/Alg1/§4 Table5/Fig3–4/App.B.2；PMLR PDF下载链接content-type不支持，OpenReview正文可读、截图索引3/5/6均触发验证；未视觉核表。[固定作者代码829891c](https://github.com/chenx-hi/IGCL-CS/tree/829891cade83063650770bdb9b0b369beb790e39)中型同配主路径实核。
- [F分支STAR](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/STAR.md)（本次读取blob 6a6c757d）：KDD2025图少样本预训练中以在线表示top-k检索成员、拆分同源集合为集合正对；保留普通节点实例负，训练集合函数，最终拼接H和集合读出；真实类划分、support/query运输及少样本评估不等于本项目普通冻结分类，直接复用F主文档，不作新读全文/源码主张。
- 并行去重问题：E R3已创建[DCMSL固定主文档](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/64256bb78a6a26467d163f5a862f1d6c1680a87a/research/w005_methods/DCMSL.md)，F R3同时形成[F的DCMSL资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/DCMSL.md)（本次读取blob a3374b85）。两者使用同一作者提交a8d7a1e；F有跨组边权非对称式及任务联系，E有实际四配置delta<1行为及更详细代数说明。存在并行重复建档，不新增第三份、不改他分支。建议总协调指定E已有主文档为唯一入口，吸收F新增证据、保留原报告并把F目录指向主文档；最终归属由总协调确认。两份只算同一论文。

## 2. 群体形成怎样与学习职责匹配
| 方法 | 群体来源 | 群体实际承担的学习职责 | 节点负与最终读出 |
|---|---|---|---|
| gCooL R1实际代码 | 在线结构密度分配，固定K | 形成社区，成员与中心对比（key detach） | 原跨视图身份负；原图GCN |
| HomoGCL R1实际代码 | 在线原图H聚类，软分配 | 相似成员关系指导邻居正及同配损失，软分配可微 | 非邻居真实负；原图GCN |
| CSGCL/DCMSL R1/R3 | 固定Leiden结构社区 | CSGCL固定候选先验；DCMSL同时组织节点竞争和群体均值对比 | 真实节点负；原图GCN |
| S3-CL R3论文 | 在线表示原型推断，动态K | 投影层多尺度实例任务+最终H语义任务 | 真实节点负；混合尺度H；公开代码简化差异保留 |
| DPCAC R4实际代码 | 在线结构约束分配、在线KMeans分配 | 双归属一致调节真实节点负，前期DeCA和node-community对比 | 真实跨视图异节点；原图GCN |
| GSC/FOSSIL R2 | 中心节点固定规模重叠局部子图采样 | 成员及内部关系共同匹配；FOSSIL联合身份任务 | GSC无传统节点负、FOSSIL保留；GCN/融合H |
| STAR（F共享） | 在线检索集合拆分，成员可重叠 | 同源不同成员集合对比，训练集合函数 | 真实节点负；H和训练过的集合读出，少样本评价边界 |
| IGCL-CS R4 | 固定METIS图划分，组数比例×n | 群体共同学习、成员参照及相邻群体关系，替代节点全量比较 | 无传统节点负；训练权重转原图传播读出 |

不同来源不自动对应同一种群体学习。例如A与B在两种划分均同组，A与C只在结构划分同组，A与D均不同组。DPCAC对A-B负项降权、A-C与A-D保持，群体在这里提供关系证据而非共同任务本身；gCooL依单组中心建立共同学习目标；FOSSIL即使A/B/C的群体身份重叠，也以整体成员关系匹配学习。IGCL-CS则以组内所有成员提供同一中心的平均正参照，群体作为独立训练单位，组间邻接亦有组织作用。群体关系可重叠或多来源，不需要与真实类别一一对应；更可靠的划分、更多群体、群体纯度高都不是分类效果的充分证明。

## 3. 本轮实质新增机制认识
### 3.1 DPCAC：群体关系形成与后续利用有不同训练职责
两个聚类都从在线投影H获得信息，非原始X与A两独立证据。第一侧center由DeCA更新，h.detach；第二侧KMeans每轮重算；co-membership交集不需对齐簇编号。跨视图负分母仅在两侧都同组时乘fn_thod，其他权1，正分数保持；s21=s12重复方向，非双向转置。节点—社区key停止梯度，默认指数点积负中心分数加0.1q，q为内边总占比及人数占比的组合；R_aug=R1+0.1q未再归一化。最重要的是fit的总系数a=max(0,1-t/(.2*stride))，前期社区两项随后退出，实际Photo/Computers/CS/WikiCS在100/200/100/100轮退出，总训练2900/2900/1000/1500轮。后期仍每轮生成双聚类和负权，群体可作为持续关系提供者而非持续直接loss。不是已证新训练日程贡献，不把一致当真实同类。公开K均等于类别数，需独立无标签定粒度；test最大值/停止策略不符合项目，主代码未见保存最佳encoder，应准确说测试驱动结果选择与停止。
### 3.2 IGCL-CS：群体共同训练与个体推理可以分离
论文Eq7基于群体内部目标、邻社区关系及群体区别；原始/生成随机双视图不是必要机制。训练时固定分区上的成员均值，EMA目标仍为单个节点表示；最终换真实原图传播读取个体。论文§4 Table5同配图CiteSeer/PubMed/Photo：full 74.2/82.8/93.8；w/o Lcr 70.8/45.7/90.2；w/o Lcn 72.7/80.9/93.3；w/o inference GC 69.5/76.2/88.3。说明作者配方中成员关系和实际读出均重要；不证明以群体替代所有实例负最适合本项目。图划分率和方法影响结果，不能把结构熵或METIS的优势直接外推。
关键新增代码差异：pos_score形状(m,1)、exp(neg_score).sum(1)形状(m,)，实际加法广播成(m,m)。分母将每组成员正分数与每一组竞争质量组合，而非与自身行配对。coarse_g@neg_score也是(m,m)，平均所有列而非按论文邻组单独比较。主文档给代数式，非作者公式；即lambda=0仍有分母广播。Cora公开配置lambda=0；不能说所有图都使用相邻社区目标。未运行作者代码或证明差异影响。公开主代码先训练一个encoder再20次线性头，默认类别平衡随机划分，且val条件下保留max test；不能当20个独立encoder种子或严格测试隔离。论文与代码边界需分别保留。该方法缺真实节点负且传播压缩为核心，D001及非预测/重建边界下只作邻近学习思想，不把改传播作为后续研究主线。

## 4. 与已有研究相联系的发展空间（不是定稿）
使用main共享固定证据：历史十seed H关系正目标Cora+0.4746pp、仅改负库+0.0268pp；W001局部困难负集中有反例；W004 V12成员逐对85.0000 vs自身属性辅助84.9136且CiteSeer未超GRACE。数据为原协议及开发验证，非新盲测。没有证据保证某种群体划分本身改善分类；不同学习职责应有实际匹配关系。
- **群体关系的多样性与实际职责。** DPCAC以两种在线群体交集指导负向学习，与HomoGCL单一软关系和CSGCL/DCMSL固定先验不同。后续可研究不同群体证据适合哪些学习对象与比较任务，不把交集降权或更复杂聚类本身当新贡献。不预设所有群体判断都用在正/负/社区任务。
- **群体形成与群体学习如何共同发展。** 前期关系形成、后期利用，以及节点训练改变后续关系，是DPCAC、gCooL、HomoGCL/S3-CL的不同真实组织；不能认为动态必优、早期关系必然可靠或仅换日程就形成论文。群体任务与最终节点表示可能有互补，也可能只重复同一信息。
- **跨群体/成员共同学习与个体区别。** IGCL-CS用群体级参照和群体间关系学习参数，FOSSIL保留成员内部关系，STAR用不同成员的同源集合并在最终读出使用集合函数，DCMSL直接池化对比。实际区别在谁承担任务、哪些关系被共享、如何形成分类表示，而非群体数量。后续完整方法发展保留传统真实节点负，结合E1/E2/E4与B/F积累，不默认接回压缩传播、OT或固定GRACE。对实际分类增益的主张须与同容量同读出及简单成熟对照区分。

## 5. 完成质量与下一项
E3首组基本完成：两种实际不同的群体形成/利用组织和完整代码，关键差异、作者证据及适配边界可追溯；DPCAC原文/消融不全，IGCL-CS PDF截图受阻且公开代码与论文存在差异；未运行代码、未重新训练、未穷尽所有群体形成与关系学习（多粒度/跨群体/其他非社区方法仍开放）。两者不视作合规新基线。四个关联组均已取得首组研究进展，继续无目的加论文的边际价值有限，已经具备E方向内综合的基础；不意味着全部成熟方法或方向已穷尽，也不意味着已有满意的完整新方案。
**下一项：E方向内综合。** 恢复R1–R4四份关联报告、九篇主文档及F的STAR、FB-GCL/HZ、必要的旧成员学习证据；围绕共同/个体学习职责、成员作为实际比较对象、不同表示形成/读出、群体形成和任务匹配，横向比较有实际依据的完整学习方式及其相互作用、作者实验与历史反例。形成少量实质不同、可具体说明“如何学、保留什么、可能发展什么、为何值得做”的发展入口，标注适配和关键未核证据；不要将其写成新一轮论文列表、固定候选评选或直接定公式。必要时只补影响判断的具体缺口。建立可供W005总协调吸收的方向综合报告，用户决定优先发展入口与实验投入。E分支仅写本地研究资产、STATE/LOG和待整合清单；不并发写main或总分支，不自行定题/训练。
