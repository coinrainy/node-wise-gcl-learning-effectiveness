# W005-F R15 — C1/C2 专项补强：实际比较任务及任务协作（2026-11-28）

## 1. 范围及资产
按R14后专项审查进入C1/C2第一组实际补核，仍属于W005路线A。已恢复main指导、总协调STATE/路线、F STATE、F/B/E最新目录及历史文献记录、R14后覆盖审查。目标是按学习问题补足遗漏而不是延长固定候选链。此次补强三个原文机制及主要作者实现，复用B统一基准资产并补读其目标比较实验。新增F主文档：[Architecture Matters](w005_methods/Architecture_Matters.md)（[固定1d54aeef](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/1d54aeef84cc5b7c4348e4662efac59b7ac6a421/research/w005_methods/Architecture_Matters.md)）、[UGCL(ICDM2022)](w005_methods/UGCL_2022.md)（[固定6735f483](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/6735f48392c73a34362f999a9bb078f5fb9ecdb2/research/w005_methods/UGCL_2022.md)）、[GraphTCM](w005_methods/GraphTCM.md)（[固定52d83eac](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/52d83eac77a5e6ea53c0ebf9be7a98a4056d49f8/research/w005_methods/GraphTCM.md)）。前两篇已有历史入口，后一篇R14覆盖复核已登记线索；不计三篇首次发现。未训练或复现。

## 2. 统一基准补充证据（共享论文，不重复建主文档）
Zhu et al., An Empirical Study of Graph Contrastive Learning, NeurIPS Datasets and Benchmarks 2021，[正式论文](https://datasets-benchmarks-proceedings.neurips.cc/paper_files/paper/2021/file/0e01938fc48a2cfb5f2217fbfb00722d-Paper-round2.pdf)，[补充材料](https://sxkdz.github.io/files/publications/NeurIPS/PyGCL/Supplementary.pdf)。已核§2.2/3.2、Table4/Fig5（PDF页图）和supp A.1/B。B拥有[PyGCL统一基准负学习资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/PyGCL_Negative_Benchmark.md)，F只补本轮相关内容，待总协调决定如何并入共享文档。
Table4a准确率%，固定ND+FM增强类型；L-L节点—节点、G-L图—节点：
| 目标 | WikiCS LL/GL | CS LL/GL | Physics LL/GL | Computers LL/GL |
|---|---|---|---|---|
| InfoNCE |79.09/77.73|92.45/90.60|95.95/93.23|88.15/76.24|
| JSD |78.83/78.71|92.18/91.31|94.32/94.12|82.02/78.27|
| Triplet |78.42/76.53|91.91/90.11|94.11/92.78|69.67/76.38|
| BL |76.83/75.34|93.10/88.55|94.81/94.09|87.79/85.43|
BT LL 80.41/94.16/96.55/86.86；VICReg LL80.79/93.46/95.59/86.39。BL/BT/VICReg不是传统真实身份负学习，不改项目任务。作者结果支持LL InfoNCE作为重要直接节点学习对照，不是所有目标/图都优于GL（Computers Triplet是反例），也不是任何比较模式下InfoNCE均最优。图分类结果不并入节点证据。作者统一框架跨视图负与GRACE额外同视图负不同；训练参数按图/目标网格选择（LR/目标相关温度等），训练loss早停patience50；冻结L2逻辑回归、10随机10/10/80划分，不能用分类器重复推断10独立编码种子。未重新运行或逐行核该基准所有原始实现，验证/测试选参边界未认证。
C1由原先方法间对照补充到同一实验框架内的对象与目标区别；C2仍缺多任务联合且匹配预算的作者证据，不能把该基准当任务互补实验。

## 3. 三项机制补强及实际关联
| 论文 | 学习职责 | 核查新增 | 证据/任务边界 |
|---|---|---|---|
| Architecture Matters | 直接正/负任务与编码器隐式作用 | NeurIPS2023正式原文、固定612131e6 GRACE代码/配置/评价；NO Pos实际保留同ID跨侧项在分母；GCN/MLP对照 | 真实类数创建未使用的class_head；作者脚本增强率/温度不全匹配；NO Neg不合规；未运行 |
| UGCL(2022) | 同一真实节点与不同范围聚合参照，保留其他真实主节点竞争 | 正式题录、作者稿v1及固定406840a1核心训练/读出；训练(I+A)^n、读出A^n；主辅助独立编码而最终只读主编码 | 最终IEEE原文未单独获得；实际自环、采样及负分母与GRACE不同；预训练不读真实类别，严格验证/测试隔离及早停路径未认证 |
| GraphTCM | 跨任务探头量化任务关系、固定任务表示组合 | ICML2024正式题录、作者托管稿/预印本、固定e742bda7代码；关系有方向、不是联合训练因果；比较multi-loss、AutoSSL、ParetoGNN、拼接 | 邻近图SSL，主池无普通真实身份负GCL；公开Combiner属性命名错误、组合目标与原文不同、默认MLP及可拼X；不把作者表当严格合规证据 |
Architecture Matters作者GRACE Cora/CiteSeer/Computers完整84.67/73.47/89.01，NO Pos82.65/73.50/84.40，GCN与MLP作用依赖结构/数据；不默认重开无正样本、无负样本或几何专题。与LCN、H/Z的分工相连：理解原有框架已实现的功能后再讨论辅助目标。
UGCL作者Table1 Cora/CiteSeer/PubMed84.7/74.1/81.6，Table5无graph power80.8/71.4/79.5；与RELGCL真实集合相对要求、C2F关系参照、Local-GCL局部及全节点竞争、GraphECL多编码职责等有区别；不把范围变化等同多任务、不恢复单独正样本或多跳路线。E已有群体/邻域研究复用。
GraphTCM作者Table5 Cora/CiteSeer/Photo完整81.50/72.83/92.06；multi-loss57.76/52.74/90.06，拼接76.30/67.92/91.07。不同任务独立编码与共享训练、读出维度、总预算不同，不能孤立证明任务互补估计的贡献；当前结合MERIT、Contrast-Reg、POT、Str-GCL、E的ASP2023→2025与项目H/Z、W004证据判断任务关系，保留简单辅助控制和固定编码器比较。作者相关工作及实际基准列有AutoSSL、ParetoGNN，作为下一轮原文入口，而非已精读两项。此前研究也非随机选论文，本次变化是增加覆盖核查与按实际问题组织证据。

## 4. 当前覆盖判断与下一项
| 专项 | 本轮前后差异 | 未完成 |
|---|---|---|
| C1对比任务本身 | 基础基准、架构隐式功能、柔性比较范围三个缺口已补实，与历史单篇相连 | InfoGCL、AUAR、OS-GCL及Architecture Matters引用的SCE等重要入口尚未充分核，继续查其真实机制及引用/后续证据 |
| C2任务联系及协作 | 由额外任务配方补至直接任务关联研究，明确任务可迁移性、联合训练增益、后融合是不同问题 | AutoSSL/ParetoGNN及直接GCL的多任务完整框架与匹配控制未充分研究；下一轮重点补强 |
| C3/C4/C5/C6 | C3有关联证据增量，其余保留R14审查 | 未作本轮全面专项复核，不提前宣告充分 |
实际完成C1/C2第一组，不宣布两专项充分、未穷尽重要前向引用。F现36篇图相关主文档（包括邻近）、3篇跨域、1项H/Z内部资产；共享基准不重复计数。下一轮继续C2：由GraphTCM作者实际对照和ControlG文献脉络补核AutoSSL、ParetoGNN等有价值的任务组织研究，沿直接GCL原文与比较对象补多目标协作证据，复用E ASP与F MERIT/Str-GCL/H/Z/W004，不以邻近图SSL替代真实节点GCL。明确共享编码器联合、独立表示组合、梯度/任务选择、先后更新与评价控制的区别；按真实证据确定研究数量，不预定优化路线。C1未核重点保持，后续返回；C3–C6保持，专题顺序允许调整。仍不进入整体综合、候选构思、选题及训练。仅F更新。
