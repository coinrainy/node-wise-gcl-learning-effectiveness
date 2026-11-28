# W005-E R10 — 群体与个体双粒度共同学习

> **当前GCL术语说明（2026-11-29）：** 本报告保留当轮研究记录。涉及节点级跨视图同一实例匹配时，当前统一称“节点实例对比”；“其他真实节点负样本”不表示已知语义异类。多视图、多尺度、多粒度和层次化按具体对象与结构分别理解，统一规则见[GCL术语与研究内容全面复审](W005_E_GCL_TERMINOLOGY_AND_CONTENT_AUDIT_2026-11-29.md)。

2026-11-28。依据本分支 STATE R10，恢复 main 共同指导、共享经验、W005 路线及 B/E/F 最新方法目录。用户此前明确不要过早综合；本轮仍为关联成熟方法研究，无选题或训练。

## 1. 本轮范围与证据
原计划 CGKS、结构熵编码树 GCL、TKDE 多尺度注入：已核题录/摘要，但正文获取受限。基于可读证据改为作者明确关联的 StructComp 与 Dual-Kernel GCCL，再核查 CL-GCL 的公开同名实现。本轮实际深入的是节点—群体双粒度而非多层嵌套社区；不宣称原计划全部完成。
- [StructComp](w005_methods/StructComp.md)（[固定文档](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/be89dcb0bd8bc655cb0ef16ffed02757ef9b2a1f/research/w005_methods/StructComp.md)）：ICLR2024 原文 arXiv:2312.04865 与固定 fa5d0954 GRACE 路径，核公式、截图、训练/编码/读出、作者表。其他底座代码未逐项核。
- [Dual-Kernel GCCL](w005_methods/DKGCCL.md)（[固定文档](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/d65308f0585447b3dcdaaa1a63b23f2ffea0cd62/research/w005_methods/DKGCCL.md)）：AAAI2026 正式全文及 arXiv:2511.08287v1 附录，固定 992ba40a 实际主训练、核组合、分区、蒸馏、读出。明确作者与 StructComp 的研究联系及实现差异，不称直接代码继承。
- [CL-GCL](w005_methods/CL_GCL.md)（[固定文档](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/b4b6407c8ee2751f5dc99f6c8d705f1752b528e9/research/w005_methods/CL_GCL.md)）：ICML2026 [正式题录摘要](https://proceedings.mlr.press/v306/liang26y.html)，PMLR raw PDF 内容类型不支持/OpenReview 验证失败；固定 4d5ccef5 同名公开代码主路径，未独立认证为正式论文作者最终实现。无可核作者表。
三篇均未运行。本轮没有新增项目实测。

## 2. 真实机制联系与不同学习组织
| 方法 | 个体参与方式 | 群体参与方式 | 真实节点实例对比是否保持 | 最终读出 |
|---|---|---|---|---|
| StructComp-GRACE | 原特征均值，训练不直接保留成员身份 | 社区两观察对比，其他社区负 | 否，替换为社区实例 | 复制 MLP 参数至原图 GCN |
| DKGCCL | 每节点 q_i 与真实成员核贡献 | 群体核与个体核在同一比值内组合 | 有真实成员贡献，但非传统身份对比 | 原图多跳 target 或固定 encoder 后蒸馏 |
| CL-GCL 公开代码 | 原图个体向量作为所属社区正成员 | 粗图社区向量作为 anchor 与其他社区负 | 否，社区级负 | 原图共享 GCN 向量 |
| DCMSL（R3） | 真实节点实例对比 | 独立社区对比 | 是 | 原图表示 |
| FOSSIL（R2） | 实例对比与成员集合 | 局部子图关系匹配 | 是 | 原图表示 |
| TriCL（R8） | 节点级对比 | 超边对比及成员关系分别学习 | 是，超图协议需适配 | 节点表示 |

三种 R10 机制均不能直接作为当前任务底座。区别在于是否把群体替代个体、群体核和个体核是否共用一个比较任务、群体是否作为多成员的共同锚点。DKGCCL 附录 C.1 直接讨论 StructComp 的个体信息缺失；并非简单地增加一个社区 loss。IGCL-CS 同团队先例继续保留。与 DCMSL/FOSSIL/TriCL 的关系并非形式上的“多粒度”归类，而是其真实节点身份负任务和群体任务组织不同。

## 3. 关键核查认识
- StructComp 训练阶段均值压缩及 DropMember，GRACE 路径仍为对称实例损失但单位是社区；原图推理不同节点并不能证明训练中保留真实节点负。公开实现第二观察固定 floor(size/2) 抽取，单成员社区存在空均值静态风险。作者 Table1 GRACE→压缩版在五图有提升，不外推原项目配方。
- DKGCCL 实际乘积核可展开为真实节点贡献；同配图加和代码 pos_n 是所属社区均值，den_n 是全节点 sigmoid 特征和（含自身），不等同论文邻接群体公式；个体项与群体项组合且尺度不同。共享 Linear 与原文两投影、SmoothL1 蒸馏及最终 MLP 读出与论文残差有实际差别。作者 Table1 StructComp vs DKGCCL（Cora81.28/83.77、CiteSeer71.46/72.68、PubMed80.47/82.56、Photo92.62/93.86）。附录去图传播、去蒸馏均提示完整机制贡献不能单独归给双核。代码固定分区比率未直接读真实类数，但作者附录 D.3 的粒度选择涉及类数；线性头验证条件内 test-max 保留亦不合规。更正过往过于粗略的“仅社区负对象”：真实个体贡献存在，任务不是身份 InfoNCE。
- CL-GCL 公开实现共享 GCN 编码原图/粗图；成员标量 ridge 后自归一化得到恒1（正常有限值），成员正质量求和随群体规模变化、群体负均值，epsilon 默认10。实际不是自适应区分成员学习贡献，也不是全节点负。未获完整论文，不称作者全部实验有此问题，不伪造消融。
- 联系项目已有真实证据：W001 局部困难负集中失效、W004 成员辅助与自身辅助收益接近、H 关系组合正目标同配 Cora 匹配十种子+0.4746pp（main 共享基础）。这些提示成员机制必须实际改变学习行为，并与相同容量/读出/普通辅助目标区分。不是本轮新实验。现阶段不设想只修复权重、把社区换成邻域、恢复 D001 传播压缩、蒸馏或核/几何理论为新研究题。

## 4. 继续保留的研究入口（未完成全文）
- CGKS: Contrastive Cross-Scale Graph Knowledge Synergy, KDD2023, DOI [10.1145/3580305.3599286](https://doi.org/10.1145/3580305.3599286)，[作者机构题录摘要](https://research-information.bris.ac.uk/en/publications/contrastive-cross-scale-graph-knowledge-synergy)。图金字塔与跨尺度配对、拓扑感知目标；目前只核题录摘要，正文链接失败，未认证实际正负、梯度、评估和代码。
- Structural entropy based graph contrastive learning for node classification, Intelligent Data Analysis 30(4), 2026，DOI [10.1177/1088467X251395501](https://doi.org/10.1177/1088467X251395501)，2025-11-21 online。编码树及 graph-tree 对比、重加权视图，正文受限，保留待核。与 AAAI2024 结构熵图结构学习（含标签分类 CE）及 SEGA 图级增强区分。
- Multi-Scale Self-Supervised Graph Contrastive Learning With Injective Node Augmentation, TKDE 36(1):261–274 (2024)，DOI [10.1109/TKDE.2023.3278463](https://doi.org/10.1109/TKDE.2023.3278463)，2023 online。摘要多粒度节点、子图、图学习，IEEE 访问失败，实际正负及任务待核，不以增强作为主要入口。
- R9 的 LOCAL-GCL、GraphNP 等仍保留；B/F 新增 MDGCL、SMHCL、GCL-LRR 等按对方固定目录复用，避免重复。三条受限全文不反复无证据推断，有新入口再核。

## 5. 下一项 R11 — 潜在语义因素与多表示分工
继续扩大成熟方法研究，而非再次围绕社区压缩。关注不预先将节点划为社区的群体/语义组织：同一节点的潜在因素、不同语义表示或子空间如何分别学习，如何通过成员间共同关系形成最终节点判别表示。恢复旧记录及 B/E/F 方法目录，优先核 CDLG（arXiv:2306.11344，先确认准确题名版本）与有证据的普通图潜在语义/表示分工工作；F 已研究 COIN、ASPECT、E2GCL 等则复用并按实际机制区分，不假定全都符合本入口。GroupCL/GroupIG 等图级方法仅在存在明确可迁移学习机制时作邻近对照。保持 ASP2023、CGKS、结构熵等未核入口，不限定只做子空间或固定三篇。核实际任务对象、真实节点负、类数、编码器/分支交互、冻结读出与作者消融。正式综合/选题由用户判断，未授权实验；只更新 E 分支，跨分支证据待总体协调。

## 6. 本轮质量
三个方法资产，其中两篇原文与实际路径已核，一篇正式摘要+同名公开实现部分核；相较计划有真实研究进展但不覆盖嵌套层次的全部问题。本地累计27份（26份图相关、1份跨域视觉 QARe），不是合规基线数或覆盖充分的结论。保持未解决入口，继续拓展。
