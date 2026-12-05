# B：节点级比较关系与负样本学习论文资产

本目录保存节点正负关系、候选比较和负样本学习相关的单篇论文研究文档。B是资料检索视角，不是当前研究路线、用户兴趣排序或方法候选清单。

B不只涉及负样本采样、筛选和加权，也包括节点正负关系的形成、比较对象和候选集合、真实节点及其他对象如何参与比较、不同比较目标如何组织，以及这些训练信号如何共同影响节点表示。不要仅因论文被放在B分支，就把它理解成只研究负样本处理。

B与E可能交叉：同一方法可以同时涉及节点正负关系和群体/成员学习。需要时应跨分支调用论文，不按存放位置限制方法理解；也不强制把B、E机制组合成一个方法。

- 当前活跃研究入口：[W005总体研究](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/phase2/w005-open-gcl)
- 项目目标与约束：[main RESEARCH_TOPIC](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/RESEARCH_TOPIC.md)
- 当前分支状态：[STATE](../STATE.md)

单篇文档的证据深度不同。具体论文事实、作者实现、作者实验和研究者分析应分别判断；未取得或未核实的内容以单篇文档标注为准。文档中的“研究价值”“可发展方向”“后续建议”等属于形成当时的研究者分析，不是当前研究指令；当前研究方向以 main 和 W005 最新状态及用户反馈为准。索引不再保留旧轮次和专题编号。


## 资料使用分层（请先阅读）

- **直接方法证据：** 优先查阅明确属于无监督节点级GCL、且能核实训练目标与冻结节点表示的论文。即使是这类论文，也要按单篇文档的证据状态判断，不能默认全部合规。
- **邻近方法：** 图级、超图、异构图、监督/半监督、异配图、重建/预测、跨领域方法，可用于理解某种学习思想或方法边界；不能直接当作本项目可用底座或项目效果证据。
- **不完整线索：** 仅摘要、出版社预览、二手资料或部分代码的条目，只能作为检索入口。不得据此补造完整损失、梯度路径或最终读出。
- **历史分析：** 单篇文档中的研究价值、可发展方向和后续建议是当时的研究者判断，不是当前路线或候选。当前研究以W005 STATE和用户最新要求为准。
- **收录不等于认可：** 论文数量、文档篇幅、代码静态核查均不等于复现，也不意味着论文适合本项目。

## 单篇论文文档

共 63 份。

| 论文/方法 | 内容摘要与证据提示 |
|---|---|
| [ACGA](ACGA.md) | AAAI2025论文与官方节点代码已核；度辅助生成正/负图，但代码节点分类路径使用真实标签且目标与论文有差异 |
| [AD-RGCL](AD_RGCL.md) | 正式摘要/引言已核：降低对抗视图学习信号，并估计负分布、提高真实负权重；具体正负项、分母和代码待核 |
| [AdaS](AdaS.md) | 作者原文采样/极化/去偏及消融，先验/源码待核 |
| [AGE](AGE.md) | 邻近图表示；正式原文+固定f5ee4195实现，在线全局pair排序及BCE边界，非普通身份GCL |
| [ArieL](ArieL.md) | ACM TKDD2024论文与固定官方node代码已核；对抗视图作为第三视图，保留真实节点负样本并冻结线性评价 |
| [AUGCL](AUGCL.md) | 原文节点级机制及结果已核；官方仓库仅图级GraphCL路径，节点GCA代码缺失 |
| [B2-Sampling](B2_Sampling.md) | 部分已核：正式摘要、作者主页/报告文字；新定位作者PDF但超时，全文/实现未得 |
| [BalanceGCL](BalanceGCL.md) | AAAI-26论文全文已核；按伪类别生成K−1个图级负图，类别数/分类器依赖，不计节点级直接覆盖 |
| [CCGC](CCGC.md) | CAAI Transactions 2026全文已核；压缩后的counterfactual图级负样本，仍为图级InfoNCE |
| [CGC](CGC.md) | WWW2023论文全文已核；生成结构扰动/特征mask图级负样本，非节点级负样本 |
| [CGDS](CGDS.md) | 部分已核：预处理关系排序与课程扩参与，全文目标/日程待核 |
| [ConCur](ConCur.md) | 部分已核：出版社摘要/引言、三路及课程记忆库意图；全文/实际负目标/源码待核 |
| [DAENS](DAENS.md) | 2024论文主张与官方训练代码已核；只使用跨视图其他真实节点负样本，不使用同视图负项，也未生成额外负样本表示；作者test选择协议有问题 |
| [DCGCL](DCGCL.md) | Neural Networks2026 online摘要/章节预览，双通道生成负及后期动态注入；全文公式/代码/真实节点负边界待核 |
| [DCL](DCL.md) | 跨域基础，NeurIPS2020原文/作者代码已核，整体去偏及实际梯度，严格先验/评价边界 |
| [DGCL-PU](DGCL_PU.md) | 正式PDF核心目标、算法及消融已核，标签/类数、权重实现与严格评价待核 |
| [DNGCL](DNGCL.md) | Fundamental Research2025全文已核，无代码；原始/增强节点差异与跨尺度MI，非传统节点—节点负样本机制 |
| [E2Neg](E2Neg.md) | 复用历史、原文与059c5baa主代码；训练图/中心身份、谱和增强alias边界 |
| [FD4GCL](FD4GCL.md) | 历史英文原文核查+同作者中文正文；阈值矛盾，完整分母、读出及代码待核 |
| [FNC](FNC.md) | 跨领域视觉SSL；正式原文及adf5da5d目标，公开attraction+multi-crop与论文消融区别 |
| [GALE](GALE.md) | 正式身份/原文及固定b2fd32bf节点实现；原图关系目标非普通身份分母 |
| [GCL-GT](GCL_GT.md) | 部分已核：2026在线全文多参照/真实负意图；关键公式、表值、严格读出/实现待核 |
| [GCNSS](GCNSS.md) | Information Sciences2022作者代码已核；半监督CE+预测top-k筛负，明确不符合无监督约束 |
| [gCooL](gCooL.md) | WWW2022论文与固定作者代码沿用W005 完整核查；节点实例对比、DeCA社区分配、节点—社区对比三目标，K与代码梯度/评价边界需注意 |
| [GDCL](GDCL.md) | 正式全文及公开train.py，真实标签checkpoint、类数/test选择不符合项目协议 |
| [GRAIL](GRAIL.md) | 论文明确伪簇等量困难负样本与balanced loss；固定作者主分支sel_pos/sel_neg为空、bal_loss未定义，核心实现不可复原；冻结LogReg评价代码已核 |
| [GRAPE](GRAPE.md) | WWW2024作者全文/表1/2及核心代码已核，论文/代码机制差异明确，未运行 |
| [GraphACL (NeurIPS 2023)](GraphACL_NeurIPS2023.md) | 正式论文与官方同配图代码已核；一跳邻居预测与online节点均匀性负项联合目标，预测任务为主，作为邻近参照 |
| [Hafidi GraphCL](GraphCL_Hafidi.md) | Signal Processing 2022作者稿，真实负采样与实证；源码、Eq2/3聚合待核 |
| [GraphRank](GraphRank.md) | arXiv v2核心排序目标及作者图表已核，正式身份/源码/严格读出待核，非KDD正式论文 |
| [GraphTP](GraphTP.md) | v1完整核心机制/作者实验，正式全文与源码/读出待核 |
| [GROC](GROC.md) | 2021早期节点级GCL全文/Algorithm 1/Eq.(1)已核；梯度驱动边添加/删除，节点实例对比的正负规则不变，无独立负向量生成 |
| [HBNM/HCL](HBNM.md) | 跨域基础，ICLR2021原文/作者代码，原图实验为图级；可微困难权与DCL关系 |
| [HCHSM](HCHSM.md) | TNNLS2024论文及公开训练/模型/判别器代码已静态核；多粒度任务与动态困难节点选择，但负样本为corrupted views，属邻近参考 |
| [HiTCo-GCL](HiTCo_GCL.md) | 正式预览/固定ZIP关键代码已核，论文全文/消融、入口与目标边界 |
| [HNGCL](HNGCL.md) | 正式题录/摘要及固定公开代码已核，正式全文/作者独立消融未得；配置及测试选择边界 |
| [HSAN](HSAN.md) | AAAI2023原文Eq3–11/Alg1及官方训练/模型/损失代码已核；每10 epoch动态更新正负pair权重，但真实类别数与标签checkpoint选择不符合项目约束 |
| [ID-MixGCL](ID_MixGCL.md) | v2正文/算法与作者实验已核，源码与严格冻结评价待核 |
| [IFL-GCL](IFL_GCL.md) | 原文及固定4ebb358c代码，完整分母、加权归一、方向缓存与评价差异 |
| [IFND](IFND.md) | 跨领域视觉SSL；正式原文及Table6，伪标签渐进接受/真实K限制，源码404 |
| [ImGCL](ImGCL.md) | 正式原文核心机制/实验，真实类别数及不均衡协议限制 |
| [LAD](LAD.md) | 正式摘要/引言已核：kNN与一阶邻居拟合局部分布生成视图，并对局部潜在假负施加加权惩罚；具体分母/权重公式和代码待核 |
| [LCN](LCN.md) | Neurocomputing2026原文核心目标/消融及官方主要训练代码已核；层内与跨层真实节点负共同进入同一分母，未运行 |
| [LocWGCL](LocWGCL.md) | 部分已核：原题录/摘要、同作者GA-GCC后续原文Eq3–5及截图，原2024全文与精确目标待核 |
| [M-Mix](M_Mix.md) | 原文与固定公开节点实现已核，混合位置/负分区/读出差异、数据加载依赖待补 |
| [MDGCL](MDGCL.md) | 匿名审稿稿，Eq9/10条件化简、两模型反馈，发表/实现待核 |
| [NDSCL](NDSCL.md) | 摘要资产，本轮补正式全文；监督伪标签，明确不符合无监督约束 |
| [NegAmplify](NegAmplify.md) | v1原文、固定主代码已核；补记作者反对过度清除假负的反向立场 |
| [NeRS](NeRS.md) | 作者全文signed目标/双关系任务，融合更新/严格线性待核 |
| [NML-GCL](NML_GCL.md) | IJCAI2025原文/算法/实验及官方32b6013代码已静态核；代码的pairwise度量参数化、E更新输入梯度和单预训练seed与论文描述/10次运行需区分，未运行 |
| [Node Similarity](Node_Similarity.md) | 早期预印本与作者官方38bc4549主实现/读出已核，正式ACM全文、版本差异及严格测试隔离待核 |
| [PHASES](PHASES.md) | TKDE2023题录及作者预印本核心框架/实验；Eq17–18代数核查，正式全文/源码待核 |
| [PMGCL](PMGCL.md) | 正式2026题录/算法图及同名匿名稿分层核查，正式全文/作者表/实现待核 |
| [PNS](PNS.md) | 正式身份、公开稿核心框架/消融已核；合法DPP核、官方代码及推理评价细节待核 |
| [ProGCL](ProGCL.md) | 核心机制/主非分块代码已核，部分实现待补 |
| [PyGCL困难负统一基准](PyGCL_Negative_Benchmark.md) | NeurIPS D&B2021正文/补充、固定早期/当前代码；基准证据而非新算法，具体论文实验路径未确认 |
| [Structure-Adaptive GCL（Zhao）](SAGCL_Zhao.md) | TNNLS2024、，原文核心机制已核，截图/代码/真实K与协议仍待核 |
| [SGCL](SGCL.md) | 原文及固定338e3646代码，项目历史pilot；相似目标/实现差异 |
| [SIGNA](SIGNA.md) | 及PHASES引用链，作者稿与固定3436157核心实现复核；近邻角色学习，非直接难负挖掘 |
| [SP-AGCL](SP_AGCL.md) | KDD2023论文与固定官方node代码已核；普通视图、特征kNN视图、对抗视图三组节点级对比，均保留身份正负规则 |
| [SUGRL](SUGRL.md) | 正式原文及固定367271f7小图实现，多重真实负要求/上界detach、归一及读出差异 |
| [UGCL](UGCL.md) | 正式主文及消融，附录/源码/K/读出待核 |
| [WLGCL](WLGCL.md) | 可读稿及固定7cd958dc实现，最终稿/实际依赖与真实类数输入边界 |

## 待补全文或实现的论文线索

以下文件仅为论文线索，不等同于完整方法核查：

- [AGCL](../w005_gcl_method_leads/AGCL.md)
- [ECLA](../w005_gcl_method_leads/ECLA.md)
- [PUGCL](../w005_gcl_method_leads/PUGCL.md)
