# W005-E R12 — 结构模式所形成的成员群体与实际学习任务

> **当前GCL术语说明（2026-11-29）：** 本报告保留当轮研究记录。涉及节点级跨视图同一实例匹配时，当前统一称“节点实例对比”；“其他真实节点负样本”不表示已知语义异类。多视图、多尺度、多粒度和层次化按具体对象与结构分别理解，统一规则见[GCL术语与研究内容全面复审](W005_E_GCL_TERMINOLOGY_AND_CONTENT_AUDIT_2026-11-29.md)。

2026-11-28。恢复main AGENTS/共同基础、W005整体路线/资产规范、E STATE、B/E/F最新目录及PASCAL/FOSSIL。按用户要求继续拓展，不正式综合或选题，无新训练。

## 1. 研究范围及证据
原计划CTAug、GCHL及可关联方法，MHGCL先核任务边界。CTAug节点路径已实际深入；GCHL/MHGCL正文受限，改选结构模式直接参与辅助任务的InfoMotif，以及在局部成员整体关系上推断学习对象的ROSEN。三者是不同机制对照，不声称直接继承关系。
- [CTAug](w005_methods/CTAug.md)（[固定3bfa7e5](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/3bfa7e53099b19d94f7f2f51ab19610d9838530c/research/w005_methods/CTAug.md)）：WWW2024 [arXiv v2 HTML](https://arxiv.org/html/2401.17580v2) §3、Table4；[00c5fe1公开节点代码](https://github.com/wuyucheng2002/CTAug/tree/00c5fe11a4b2e370587a54afdc2fa443c89ab145)实际训练、权重、编码和线性评价。PDF受限，HTML可读，未执行。
- [InfoMotif](w005_methods/InfoMotif.md)（[固定0e2b897](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/0e2b8974b5e319bf507c0eed9dc1499d70c2e419/research/w005_methods/InfoMotif.md)）：ICDM2020/KAIS2022扩展版[正式作者托管全文](https://sundaram.cs.illinois.edu/pubs/2022/2022_Sankar_neural.pdf)，Eq3–4、6–13、Algorithm1、Tables4/7；截图超时，依据可读正文；[会议版代码cca1ffa](https://github.com/CrowdDynamicsLab/InfoMotif/tree/cca1ffa14cc94408a5c4c50b7b1707c608e3bc9b)明确版本，核实际学习对象、共享参数、权重detach和监督阶段。邻近半监督任务，不作为合规GCL。
- [ROSEN](w005_methods/ROSEN.md)（[固定f73b040](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/f73b04008849d152066e2550182cea3f1b87e344/research/w005_methods/ROSEN.md)）：WWW2024 [作者托管正式PDF](https://yangliang.github.io/pdf/www24-zhuo.pdf) Eq5–12、Algorithm1、Table1/4及Fig4，关键页截图2/3/4/6已核；源码未找到，精确最终对比池和读出待核。原文作者标题页Zhu、页眉Zhuo，文档按引用格式。
- 复用E的PASCAL/FOSSIL/TriCL及F的[Local-GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/Local_GCL.md)、[GTCA](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GTCA.md)、B的GRAPE等主文档。F新增CDLG与E-R11重复主文档，E保留准确CI实现证据（仅最后跨通道项加最后NS，非所有跨通道项平均），待总协调归并，未改对方文件。

## 2. 真实学习组织比较
| 方法 | 群体或模式的实际角色 | 学习对象 | 读出/边界 |
|---|---|---|---|
| CTAug | 原图固定凝聚结构提供观察与编码先验 | 原有双视图节点实例比较，真实节点负保留 | 原图节点/可选两模型拼接，公开test选encoder |
| PASCAL（R8） | 每中心motif成员计数聚合 | 普通节点实例对比 | 原图节点，作者代码缺失 |
| InfoMotif | 同中心多个motif实例、不同类型各自学习 | 实例/摘要判别，腐化属性负；监督分类共同训练 | 按节点的类型融合及监督头，非合规 |
| ROSEN | ego-network的成员整体关系推断 | 中心与推断邻居加权正，其他节点负，传统身份目标未确认 | 具体读出/冻结待核，k搜索真类数上界 |
| FOSSIL（R2） | 局部子图成员及内部关系作为群体对象 | 真实节点实例对比＋子图匹配 | 原图融合H，代码评估边界 |

例：A/B/C与A/D/E分别构成三角形。CTAug可据凝聚参与程度降低边删除率；PASCAL将多个结构实例组织成编码输入；InfoMotif让A的不同实例共享同类型学习任务，另有不同motif类型；ROSEN在A的局部成员整体关系中推断哪些原邻边可信，再用作节点比较依据；FOSSIL则把完整子图作为额外比较单位。这些分别改变观察、表示形成、辅助任务或实际关系，不是简单同类机制。多个成员存在共同结构不等于真实类别相同。

## 3. 本轮实际增量与作者依据
- CTAug原文保留基础节点对比，作者Table4 CS/Physics/Computers GRACE92.83/95.56/86.96→CTAug92.96/95.68/87.59、GCA92.89/95.55/87.48→CTAug92.98/95.61/88.30；作者指出子图级凝聚信息在图级更明显。公开代码GRACE设uniform后不使用预计算的凝聚删边权重；可选结构标识和两套模型分别训练拼接，不能将作者提升全归于该公开路径的凝聚权重。真实节点负保留，未见预训练用真类数；外层周期test选择与空if分支静态风险明确记录。
- InfoMotif不同类型的成员结构辅助任务直接关联最终融合，但完整任务半监督。会议版公开Attention先对每实例成员加权、再对同中心实例平均；DGI readout沿中心batch取均值，实际判别各中心摘要与批次类型摘要，不是期刊版逐实例中心内部判别。返回用于任务/样本权重的跨类型attention副本detach，而融合本身可微。训练先BCE，后加监督CE；真标签val选择、非冻结。期刊Table4 20%训练GCN→InfoMotif Cora81.6→85.7、CiteSeer75.8→77.7、PubMed85.7→87.5，不能作为无监督节点分类实证。成员同属不同结构模式可对应不同任务的机制值得保留，不照搬腐化负或监督权重。
- ROSEN原文的局部自表达块关系估计不同于逐对阈值，取中心关系回原图；交替估计与encoder训练。Eq11/12分别关系进入编码与局部加权正/其余节点负；非独立的传统身份目标，具体两视图分母实现未知。Table4 Cora/CiteSeer local GCL84.65/73.68、仅对比用推断关系85.77/73.94、仅编码用85.63/73.79、完整87.72/74.13。作者类别数指导k搜索上界，精确读出和代码待核；不把作者结果认成严格未知类数协议，不恢复D001。
- 与历史W001局部困难负反例、W004成员逐对85.0000与自身辅助84.9136接近且CiteSeer未超GRACE、同配置10seed Cora关系组合正目标+0.4746pp联系：群体结构先验、真实成员学习职责与实际最终表示收益需分别判断。并非结构越复杂越有价值，不能由同一关系作用于两环节便推出新贡献。所有本轮代码仅静态审计，无新实验。

## 4. 保留的其他研究入口
- GCHL (*Graph contrastive high-order structure representation learning*, Neurocomputing 670, 2026，[DOI](https://doi.org/10.1016/j.neucom.2025.132566))：出版社预览提及结构关系编码、注意力和RRWP，全文403，具体对象、真实负、梯度和读出未核，不补写机制。
- MHGCL (*Combining Motif and Homogeneity in graph contrastive learning*, WWW journal 2025，[DOI](https://doi.org/10.1007/s11280-025-01361-z))：摘要指向motif与节点聚类、KMeans/GMM及扩展正关系，任务/真实类数与冻结协议未核，非直接普通节点冻结证据，不与F的MHGCL-HA混同。
- H-GCL (*Multi-level graph contrastive learning based on homophily assumption*, IJMLC 2026，[DOI](https://doi.org/10.1007/s13042-026-03056-x))：题录摘要；[公开仓库固定8eab604](https://github.com/S-su-code/h-GCL/tree/8eab604989870e9454f348ca5819296788773a37)已查询文件树，在本轮过滤出的代码/README清单中只有README，未确认完整实现；保留待核。
- LineGCL [DOI](https://doi.org/10.1016/j.jksuci.2024.102011) 原图/线图表示线索，出版社全文受限；CL-LRPE [DOI](https://doi.org/10.1016/j.knosys.2025.114037)偏异配与重建，SOLA-GCL [arXiv:2503.10100](https://arxiv.org/abs/2503.10100)为图级增强邻近线索。非已精读，不因此建空文档。CGKS、结构熵编码树、TKDE多尺度注入、MGRD、GCLPS等未核入口继续开放。

## 5. 下一项 R13 — 跨来源表示与关系学习的协调
R12已经从结构群体到不同实际任务获得新认识，但继续沿motif或结构推断容易只重复增强、传播和正样本调整。横向拓展不同来源的节点表示（原属性、原图结构、另一关系图、不同尺度表示）怎样分别承担并共同形成实际学习任务及最终节点表示。优先恢复ASP2023原论文（与ASP-adaptive 2025区分）和有真实关联的新近普通属性图工作；GCLPS、LineGCL或其他近邻按完整证据选择，必要时换有可靠原文的工作，非固定名单。复用F的MUL/FB-GCL/GTCA/ASPECT、E的ASP-adaptive/LCN/FOSSIL等，核实独立表示的比较关系、任务配合、节点负保留、最终冻结读出及消融，而非再次只研究图增强、属性图构造或正样本选取。MGRD/CGKS等缺证入口仅有新来源再核。维持正式综合和选题由用户决定，未授权训练。只更新E分支。

## 6. 质量判断
本轮三份主文档（CTAug完整节点主路径、InfoMotif期刊原文+会议代码邻近、ROSEN完整核心原文无源码），本地累计33份，含图级/超图/半监督/跨域/部分核查，非33个合规方法。完成不同结构模式学习组织的对照，但GCHL/MHGCL未完成，真正以不同结构类型的多个成员直接共同训练且保留原真实节点实例对比任务的普通图证据仍可扩大。R12研究对象调整是依据证据可访问性的独立判断，不代表排除这些方向。无新训练、正式综合或选题。
