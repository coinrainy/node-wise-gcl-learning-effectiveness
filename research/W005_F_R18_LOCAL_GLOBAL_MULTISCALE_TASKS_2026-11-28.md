# W005-F R18：局部、全局与多尺度任务组织的关联论文拓展（2026-11-28）

## 0. 本轮定位

继续 R17 对 C2 直接节点级 GCL 任务协作的研究。仍处于论文拓展阶段，不做整体综合、不设计新方法、不提出实验方案、不判断方向是否饱和。

本轮主要补充三类证据：
1. 明确设置多个跨视图对比任务的直接 GCL；
2. 多跳、扩散、图/超图结构进入视图，但实际仍只有一个节点级身份对比任务的方法；
3. 同一研究组围绕多跳、扩散和图/超图编码发表的不同论文及其真实引用关系。

## 1. 新增与补充的单篇方法资产

- [HyperGCL.md](w005_methods/HyperGCL.md)：IJCNN 2025 完整预印本。三种超图视图、三项跨视图节点级对比损失、NetCL 正负样本组织和真实标签监督项均已核查。
- [MDGCL_MULTIPLE_DIFFUSION.md](w005_methods/MDGCL_MULTIPLE_DIFFUSION.md)：Neural Processing Letters 2024 完整原文。PPR/Markov 扩散构造视图，但只保留 local-local 节点实例 InfoNCE；真实负样本和冻结线性评价已核查。
- [MHVGCL.md](w005_methods/MHVGCL.md)：Applied Soft Computing 2025。已确认多跳视图、同节点正向对应、不同节点负向比较及两个版本；全文和代码未取得，训练标签和完整负分母仍待核。
- [Topology_Preserving_Hypergraph_GCL.md](w005_methods/Topology_Preserving_Hypergraph_GCL.md)：Applied Intelligence 2025。摘要与附录 A 可读；确认一个节点级跨视图对比目标加结构敏感项，不能将图/超图来源直接理解为两个任务。
- 更新 [SMHCL.md](w005_methods/SMHCL.md)：补充训练目标中的 (L_{class}) 与第 4.3 节“无监督表示后接 LR”描述之间的矛盾。

## 2. 新的直接多任务实例：HyperGCL

### 2.1 三种视图与三个任务

HyperGCL 构造属性超图、局部结构超图和全局结构超图，分别形成属性、局部、全局节点表示。它明确列出三个节点级跨视图对比任务：

- 属性—局部；
- 全局—局部；
- 属性—全局。

三项损失共享同一套 NetCL 正负样本关系定义，并直接相加。每个视图表示参与两项损失，因此对应视图编码器接收来自两项任务的梯度。论文没有提出任务权重自适应或梯度冲突协调机制。

### 2.2 正负样本对象

NetCL 的正样本包括跨视图同一节点、原图邻居，以及在至少一个超图视图中与 anchor 同属超边的节点。负样本是其余真实节点，并通过图距离或属性余弦相似度选择 top-(t) 子集。

这不是三个不同粒度的任务，而是三个**视图对不同、节点级目标相同**的对比任务。社区/超边主要影响视图编码和节点正样本集合，并没有形成独立的社区向量对比目标。

### 2.3 约束不匹配

论文总目标明确为 (L_{con}+L_{sup})，其中 (L_{sup}) 使用真实类别标签。实验按 10% 训练、10% 验证、80% 测试划分进行端到端分类，不是无监督预训练后的冻结线性评价。因此它是一个很好的多任务组织参考，但不是本项目约束下的直接合规方法。

作者关于“移除全局视图后下降最大”的消融，同时移除了全局视图编码器和两项涉及全局视图的对比损失，不能把差异完全归因于单独的全局信息或单一全局任务。

## 3. 全局信息进入视图，不等于新增全局任务：MDGCL

MDGCL（Multiple Graph Diffusion Methods）用 PPR 与 Markov diffusion 构造两个结构视图，再使用 FeatureDrop/EdgeDrop。两个共享参数的 GCN 编码器输出后，采用同身份跨视图节点正样本和其他真实节点负样本的对称 local-local InfoNCE。

它没有独立 global loss。全局结构通过扩散邻接进入节点表示，训练目标仍然是传统节点实例对比。论文在 Cora、CiteSeer 上比较 local-local 与 local-global 变体，报告 local-local 更好；这是作者特定实验结果，不能泛化为所有 GCL 的结论。

MDGCL 的无监督预训练、冻结表示后的 L2 Logistic Regression 与目标评价较接近；但它仍依赖扩散视图和随机特征/边扰动。另需注意缩写冲突：B 分支的 MDGCL 是 *Debiased Graph Contrastive Learning with Knowledge of Model Discrepancy*，与本论文不是同一工作。

## 4. 多跳/图超图研究组：多视图不自动构成多任务

本轮补查了同一研究组的多个方法，不能将其合并为一个方法或默认视为连续改进：

| 论文 | 已确认的组织方式 | 证据状态 |
|---|---|---|
| MHVGCL（2025） | 多跳视图；同一节点跨视图为正、不同节点为负；MV/2V 两版本 | 摘要和后续论文引用可见，原文/代码不完整 |
| SMHCL（2025） | 多跳视图对比并加入谱特征增强 | 完整方法显示 (L_{class}) 使用标签；实验描述与方法目标存在矛盾 |
| UniGCL（2025） | 图/超图结构视图；一个节点级跨视图对比目标，附加结构敏感梯度项 | 摘要与附录 A 可见，完整主文/训练代码未取得 |
| MHGCL-HA（2026） | 多头 hop views；官方代码默认以 head 0 对比其他 heads，同身份为正、其他节点为负 | 已有 F 单篇文档和官方代码核查 |
| SDCL（2025） | Stepwise Diffusion Contrastive Learning | 已确认题录与同组作者，全文及实现仍未取得 |
| UniG-Encoder（2024） | 统一图/超图编码器 | 是编码器资产，不是独立 GCL 任务方法 |

目前能确认的直接引用关系是 SMHCL 明确引用 MHVGCL，并指出其多跳邻域信息利用方式以及自身新增的特征增强。其他同组论文的作者重合和时间先后不能替代引用证据；没有确认的直接引用关系不作推断。

## 5. 对已有论文的复用与边界

- F 分支已有：C-AFGCL、MS-CIA、MHGCL-HA、SMHCL 等单篇文档继续复用。
- E 分支已有：SLGGCL、M3SGCL、MTGCL 等方法文档继续复用，不重复建立第二份主文档。
- E 分支 EA-MGCL 审查继续复用。其公开代码仓库仅暴露 ZIP 压缩包，本轮未能检查内部源代码；社区数量、精确正负池、训练标签使用和冻结读出仍不能写成已确认。
- HAUL 等负样本自由的多层级对齐方法只作为邻近研究记录，不纳入保留传统节点负样本的合规方法集合。
- GLFormer/GCFormer 属于图 Transformer 的 local/global 对齐线索；当前未取得足够完整证据确认其是否为无监督预训练和真实节点负样本 GCL，不计入直接合规覆盖。
- G2CL 等消息传递—对比目标冲突研究作为任务交互邻近线索保留，不把它误当成 local-global 多任务的直接后续。

## 6. 当前覆盖认识（不是阶段综合）

本轮进一步确认：C2 的论文覆盖不能只统计 local/global/multi-scale 等词语，而应区分：

1. **不同视图、同一任务**：MDGCL、MHVGCL、MHGCL-HA、UniGCL；
2. **多个跨视图节点级任务**：HyperGCL；
3. **不同对象粒度的任务**：MS-CIA、EA-MGCL、M3SGCL 等仍需核实每项任务的真实 anchor/positive/negative 对象；
4. **主对比加辅助目标**：C-AFGCL、SMHCL 等需要分别核对辅助目标是否使用标签或重建；
5. **负样本边界**：HAUL 等负样本自由方法不符合当前约束，不能拿来替代传统节点负样本方法。

因此，本轮不是“方向已经覆盖完整”的结论。当前更明显的缺口是：SLGGCL、M3SGCL、MS-CIA、EA-MGCL 等多粒度方法的完整训练目标、负池、任务共享关系和冻结评价仍未完全核实。

## 7. 下一轮 R19

继续论文拓展，不做方法构思和整体综合。优先完成：

1. 尽可能取得 SLGGCL、M3SGCL 的完整原文或官方实现，核对它们的 local/global/subgraph 对比对象与负样本池；
2. 继续核查 MS-CIA、EA-MGCL：subgraph/graph/node 或 node/community/graph 是否分别有独立损失，社区数如何确定，是否用真实标签，是否保留节点级真实负样本，最终如何读出；
3. 追查 SDCL 的全文/代码，若无法取得则保留证据缺口，不根据题目推断；
4. 对新出现的相关论文保持开放，不因 HyperGCL 或 MDGCL 的发现而把后续研究范围锁定在这两种机制。

R19 仍然只做论文研究与单篇文档积累；是否进入综合、方法构思或实验由用户决定。

## 参考来源

- HyperGCL：<https://arxiv.org/abs/2502.13277>
- MDGCL（Multiple Graph Diffusion Methods）：<https://doi.org/10.1007/s11063-024-11672-3>
- MHVGCL：<https://www.sciencedirect.com/science/article/pii/S1568494625000948>
- UniGCL：<https://doi.org/10.1007/s10489-025-06491-5>
- MHGCL-HA 官方实现：<https://github.com/MinhZou/MHGCL-HA>
- UniG-Encoder：<https://github.com/MinhZou/UniG-Encoder>
