# W005-E14-M2 — Group Discrimination与真实成员集合学习的边界核查

> **当前GCL术语说明（2026-11-29）：** 本报告保留当轮研究记录。涉及节点级跨视图同一实例匹配时，当前统一称“节点实例对比”；“其他真实节点负样本”不表示已知语义异类。多视图、多尺度、多粒度和层次化按具体对象与结构分别理解，统一规则见[GCL术语与研究内容全面复审](W005_E_GCL_TERMINOLOGY_AND_CONTENT_AUDIT_2026-11-29.md)。

2026-11-28。执行E14-M1后续，继续覆盖审查B/C中“多个成员作为共同学习对象、群体间关系进入比较”的缺口。恢复main共同指导、E14-M1报告、E方法目录、B/F共享资产及FOSSIL/STAR/RELGCL主文档。此轮为第15轮实质研究，仍非正式综合/选题/实验。

## 1. 本轮实际证据
- [GGD](w005_methods/GGD.md)（[固定3fad96c](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/3fad96c730177f36543d08e1e47a4050486095af/research/w005_methods/GGD.md)）：NeurIPS2022正式PDF§2–3/5–6、公式/表、[官方代码固定7cf72db](https://github.com/zyzisastudyreallyhardguy/Graph-Group-Discrimination/tree/7cf72db392a758f041031c24207c747a496a5683) citation训练/推理路径静态核。完整主方法证据，不运行。
- [DGD](w005_methods/DGD.md)（[固定2d833f2](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/2d833f23a26f61f797a07c571825deb2a1d1a320/research/w005_methods/DGD.md)）：Neurocomputing2024 DOI 10.1016/j.neucom.2024.127952，出版社摘要/引言及方法章节片段。**部分核查**，未取得完整方法公式、作者表/附录或可确认作者代码。
- GA-GGD（Information Fusion2024, DOI [10.1016/j.inffus.2024.102465](https://doi.org/10.1016/j.inffus.2024.102465)）：取得出版社摘要、引言及方法/实验章节摘要片段，确认从GGD的原图—噪声图组别判别发展为语义攻击生成器+group discriminator；完整公式/代码/严格冻结协议仍未核，作为关联线索而非已完成方法文档。
- M3SGCL（Applied Soft Computing2025, DOI [10.1016/j.asoc.2025.113608](https://doi.org/10.1016/j.asoc.2025.113608)）：出版社页面可读摘要、引言及部分章节片段，确认多结构视图、采样子图集合、online/target Siamese、多路径multi-scale loss，节点分类五数据集。全文、精确loss、作者代码/冻结评价仍未得，未建立完整方法主文档。
- GCL-CCSE（IJCNN2025，DOI [10.1109/IJCNN64981.2025.11227153](https://doi.org/10.1109/IJCNN64981.2025.11227153)）：通过[作者东北大学主页](https://faculty.neu.edu.cn/wangdq/zh_CN/lwcg/38947/content/36018.htm)及[官方会议目录](https://www.proceedings.com/content/082/082657webtoc.pdf)核实准确题名、作者、会议及页码900–907（8页）。没有取得论文全文或作者代码；**除标题中的community/subgraph外，不将之前未核的“节点/社区/子图三层目标、正负构造”等描述当作已证机制。**
- CEGCL（arXiv:2311.11073）：仍只有作者摘要/引言线索，社区检测及personalized self-training任务定位明确，完整目标/代码/类别数边界待核；不当直接节点分类方法。
- 未运行作者代码或Suitable实验。M3SGCL/CCSE未获得完整证据，因此本轮不以论文名单替代机制研究。

## 2. GGD：完整机制已核，但“group”不是语义成员群体
GGD NeurIPS2022把DGI/MVGRL的原图/腐化图样本判别重新表述为Group Discrimination。原图/增强图得到positive samples；节点特征行随机置换后得到negative samples；共享Siamese GNN和projector对每个节点输出一个标量，BCE判别该样本来自正组还是腐化组。损失在2N个节点样本上逐样本计算。它不池化N个成员形成群体向量，不比较两个语义社区，不比较多个真实成员的集合相似度。
作者证明其GD目标可视为正、负样本嵌入分布的Jensen–Shannon divergence。其主要贡献是用原始/腐化来源分类替代大量节点对相似度计算，提升训练效率和可扩展性。论文§7还把“二元GD能否扩展到多组”列为未来工作。
**关键任务边界：** negative group成员是原图节点的corrupted feature views，不是原图中其他真实节点；没有传统节点身份正对/真实异节点负池。尽管预训练无标签且作者做冻结LR节点分类，它不满足本项目必须保留传统真实节点负的要求，也不是E14语义群体共同学习的直接证据。
固定citation代码进一步表明：一层Linear+邻接传播+PReLU，Linear projector后逐节点特征维求和为logit；BCE标签N个1/N个0。每轮feature-column dropout与feature-row shuffle，代码生成aug_adj但forward两个分支仍传同一sp_adj，edge-drop函数未在该主路径调用。推理冻结encoder后H加5-hop传播得到的global embedding；因此最终读出有额外推理期传播。标签/类别数只用于下游LogReg，预训练loss不读标签；固定脚本50个线性头、100epoch，val index未参与头选择。详见GGD主文档。
这说明**group discrimination（样本来源组判别）与group/member contrast（语义成员群体比较）必须分开**。不能把所有标题带Group的工作算作群体学习覆盖。

## 3. DGD与GA-GGD：group-discrimination家族的后续发展
- DGD沿GGD范式将消息传递与MLP特征变换解耦，用单层MLP配合多个hop传播视图；partial corruption构造难度可变的负向group，并用可学习参数聚合节点表示，最终BCE组别判别。它强调的是如何构造更有难度的腐化样本、利用多hop结构信息和可学习聚合，而不是明确让多个真实节点形成语义群体共同比较。由于完整公式/代码未得，不能断言具体partial corruption是否只改变节点特征、是否另含真实节点负；但目前也没有证据证明传统节点负被保留。
- GA-GGD指出GGD只会让表示区分原图和随机噪声图，可能无法区分不同的有意义语义分布；于是引入semantic attack generator产生与真实节点表示相似但语义错误的表示，group discriminator再区分原图样本与生成样本。它比GGD更接近“困难的语义负组”，但仍是原始/生成来源的二元group discrimination，不是群体之间的语义比较，也没有证据保留传统真实异节点InfoNCE。
这两项提供了“腐化负组难度/语义质量”的发展线索，但均不能替代本项目的真实节点负样本和真实成员群体任务。

## 4. 多成员与群体关系方法的不同对象
| 方法 | 实际学习对象 | 真实节点负/项目适配 | 重要边界 |
|---|---|---|---|
| GGD | 原图样本 vs 特征置换腐化样本的来源组 | 无传统真实节点负，不适配 | 每节点标量BCE，不是语义群体向量 |
| DGD | 原图/部分腐化样本组，含多hop视图 | 未证明保留传统真实负 | 完整机制未取得 |
| GA-GGD | 原图样本 vs 生成语义攻击样本组 | 未见真实节点负 | 对抗生成仍属来源组判别 |
| GSCL/RELGCL（E14-M1/F） | anchor对不同距离真实成员集合的指数质量 | 有远距离真实节点负，但无独立传统身份目标 | 集合相对比较，成员角色随任务改变 |
| Community-CL（E14-M1） | 全节点软社区归属列向量 | 不属于真实节点冻结分类，类别数设社区数 | 直接比较成员构成，不是社区均值 |
| DCMSL（E已有） | 节点实例对比目标+社区均值跨视图比较 | 保留真实节点负 | 社区均值共同向量；全文/匹配消融不足 |
| FOSSIL（E已有） | 局部子图属性/结构成员匹配+节点对比 | 保留节点真实负，但v2仅采样成员并集 | 当前最直接的集合对象+节点实例任务组合；作者缺同架构node-only隔离，简单池化有反例 |
| STAR（F已有） | 两个不同成员子集经set function编码后互为正，另有节点实例对比任务 | 预训练保留真实节点负 | 少样本meta-test/OT不是本项目冻结线性评价 |
| M3SGCL（待核） | 多结构视图、采样子图集合、online/target及多尺度路径 | 是否保留真实异节点负尚不清楚 | Siamese减少负依赖但摘要又称positive/negative pairs，需看完整loss |
| GCL-CCSE（待核） | 仅题名指向community与subgraph essentials | 完全未知 | 不把题名/摘要之外的三层目标推断当事实 |

当前有直接真实节点负与群体任务同时出现的成熟方法仍主要依赖FOSSIL/STAR/DCMSL等已有资产，且作者证据/评价协议各有局限。不能因为GGD/DGD用“Group”命名就把B/C覆盖判为充分。

## 5. 本轮新增候选与缺口
- **M3SGCL优先**：作者引言引用MEIRT（无负样本Siamese防坍塌）和MPGCL（Siamese+自适应正样本），但目前无法从引用片段可靠确认这两篇具体身份与机制。下一轮应先确认参考文献[15]/[16]的完整题名/版本，再追M3SGCL具体online/target更新、subgraph set如何生成、哪些尺度形成positive/negative、负对象是否真实节点或只用target一致性、loss各路径梯度及最终读出。五数据集包括非同配场景，作者报告Wisconsin相对第二名提升19.76%，不能外推真实同配属性图。
- **GCL-CCSE优先**：题录和页码已确认，但完整内容不可读。应通过IEEE Xplore、作者主页、会议作者材料或机构库找正式PDF/源码；先验证其实际学习对象究竟是community membership、subgraph set还是仅用community来组织视图，正负对象和节点任务是否仍保留真实实例负。
- **CEGCL/EA-MGCL/CGKS**仍按原覆盖报告状态处理；CEGCL更偏社区检测/个性化自训练，EA-MGCL全文/代码长期受限，CGKS全文缺口未解决。无新可靠来源时不反复打开同一失败链接。
- GGD/DGD/GA-GGD作为group-discrimination边界与历史发展脉络保留；不将其当直接适配方法。真实成员集合的表示/匹配、组间关系竞争、与节点实例目标的梯度协同仍需更强的普通图直接证据。

## 6. 本轮判断与下一项E14-M3
**E14-M2部分完成，不宣布B/C专项完成。** 本轮两份新方法文档（GGD完整、DGD部分），另核GA-GGD后续、M3SGCL正文片段、GCL-CCSE题录身份；38份增加到40份本地方法主文档（包含邻近与部分核查，非40个合规基线）。主要新增认识是厘清来源组判别与语义成员群体的区别；直接合规证据仍未显著扩充。
下一项E14-M3继续围绕真正的subgraph/member-set学习：
1. 优先取得M3SGCL完整论文或作者版本，追MEIRT/MPGCL准确引用，核多尺度loss和真实负样本。
2. 优先取得GCL-CCSE完整论文/代码，确认题名所指community/subgraph在训练中究竟如何参与。
3. 以FOSSIL、STAR、DCMSL为真实对照，判断是否有新方法在保留真实节点实例负的同时，让多个成员或群体间关系承担独立任务；比较作者同容量消融与最终冻结读出。
若两篇完整来源均不可得，转向有可靠全文的直接普通图方法，而非继续扩大只有摘要的候选。E14-M1/2发现待main/F共享协调；本轮仅更新E分支。无新实验、选题或正式综合。
