# W005阶段1资产身份核对R2：七组同名论文及主入口判断

日期：2026-11-29  
分支：\`phase2/w005-open-gcl\`  
状态：**七组同名候选已完成论文身份核对；提出每篇论文的W005主入口与补充文档。未合并、删除或修改B/E/F源文件。**

## 1. 本轮范围

本轮只处理R1发现的七组同名候选：
- LCN（B/E/F三份）
- gCooL（B/E两份）
- DNGCL（B/F两份）
- CDLG（E/F两份）
- DCMSL（E/F两份）
- Str-GCL（E/F两份）
- SubG-Con（E/F两份）

核对依据为各分支当前单篇方法文档中的正式题名、作者、DOI/arXiv、会议/期刊信息、固定作者代码版本及文档实际覆盖内容；公开出版页或arXiv用于核实论文身份。没有把同名或相同缩写本身当作身份依据。

**本轮未使用W001–W004历史研究、Suitable实验或main SHARED_METHOD_DEVELOPMENT。** 对单篇文档中混合引用上述资料的段落，不将其作为本轮判断依据。

## 2. 核对结果总表

| 论文 | 核对后的正式身份 | 出现分支 | 建议W005主入口 | 补充文档 |
|---|---|---|---|---|
| LCN | *Layer-wise Contrastive Network for Unsupervised Graph Representation Learning*；DOI 10.1016/j.neucom.2026.132736 | B/E/F | E | B、F |
| gCooL | *Graph Communal Contrastive Learning*；arXiv:2110.14863 v2；DOI 10.1145/3485447.3512208 | B/E | B | E |
| DNGCL | *Graph Contrastive Learning with Node-Level Accurate Difference*；DOI 10.1016/j.fmre.2024.06.013 | B/F | B | F |
| CDLG | *Contrastive Disentangled Learning on Graph for Node Classification*；arXiv:2306.11344 v1；DOI 10.1109/CYBER59472.2023.10256657 | E/F | E | F |
| DCMSL | *Dual influenced community strength-boosted multi-scale graph contrastive learning*；DOI 10.1016/j.knosys.2024.112472 | E/F | F | E |
| Str-GCL | *Str-GCL: Structural Commonsense Driven Graph Contrastive Learning*；DOI 10.1145/3696410.3714900 | E/F | E | F |
| SubG-Con | *Sub-graph Contrast for Scalable Self-Supervised Graph Representation Learning*；arXiv:2009.10273；ICDM 2020 | E/F | E | F |

七组均确认是**同一论文在不同分支的重复主文档**，不是七组不同论文，也未发现它们分别代表不同论文版本。部分文档确实保留了不同的原文核查范围、代码分析或作者实验信息，因此不能直接删除副本或只保留一份而丢弃其他内容。

## 3. 逐篇身份和主入口判断

### 3.1 LCN

**正式身份：** Xianglu Zhu, Zhang Zhang, Zilei Wang, Liang Wang, Tieniu Tan. *Layer-wise Contrastive Network for Unsupervised Graph Representation Learning*. Neurocomputing 671 (2026), Article 132736. DOI: [10.1016/j.neucom.2026.132736](https://doi.org/10.1016/j.neucom.2026.132736)。

三个分支均指向同一正式论文和作者代码：
- B：[LCN.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/LCN.md)，blob \`d5d17275a581cc5e66a39ba19608034bb42961b6\`
- E：[LCN.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/LCN.md)，blob \`ef4c6ca59bba11dddd85d40db6b9e564826186de\`
- F：[LCN.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/LCN.md)，blob \`f8109b86b4642a7bd7f2e782a80fb4276aa19958\`

**建议主入口：E。** E文档同时保留正式论文的层间目标、作者消融表（包括层深、不同负样本来源和架构对照）及固定作者代码的训练、读出和Wide LCN核查，适合作为论文事实和作者实验的主入口。

**保留补充：**
- B文档突出层内与跨层其他真实节点负样本共同进入同一分母，以及Table 6不同负样本来源的结果；作为负样本学习视角的补充。
- F文档对基础版与Wide LCN的代码路径、残差输出位置和单向损失分支有更细的实现说明；作为代码实现补充。

三份文档都不应被计为三篇论文。作者代码静态核查不等于运行复现。

### 3.2 gCooL

**正式身份：** Bolian Li, Baoyu Jing, Hanghang Tong. *Graph Communal Contrastive Learning*. Proceedings of The Web Conference 2022, pp.1203–1213. arXiv:2110.14863 v2. DOI: [10.1145/3485447.3512208](https://doi.org/10.1145/3485447.3512208)。

B/E两份文档均使用arXiv:2110.14863 v2及同一固定作者代码 \`85c2151d\`，因此是同一论文。

**重要元数据错误：** B、E两份文件标题均写作“Graph Contrastive Learning via Learnable and Optimal Community Assignment”。但arXiv正式记录、WWW 2022论文和DOI对应的正式题名是 **Graph Communal Contrastive Learning**。gCooL是该论文方法简称，不应把简称展开成前述错误题名。该错误同时出现在两个分支，需要后续在源文档元数据中纠正；本轮不直接修改源分支。

- B：[gCooL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/gCooL.md)，blob \`5c3e79c646275ca8b61e95356cf4fc8c40122439\`
- E：[gCooL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/gCooL.md)，blob \`183b9e54ca32e031650e74c3b93c4ee523c9e035\`

**建议主入口：B。** B文档对DeCA、节点实例目标、节点—社区目标及代码实现差异记录更完整，并保留作者Table 7具体消融结果。E文档作为简洁的群体学习视角补充保留。

**后续修订要求：** 主入口和E补充文档的论文题名、作者、会议和DOI应统一为正式书目信息；不要仅替换标题而遗漏引用和目录显示名。

### 3.3 DNGCL

**正式身份：** Pengfei Jiao, Kaiyan Yu, Qing Bao, Ying Jiang, Xuan Guo, Zhidong Zhao. *Graph Contrastive Learning with Node-Level Accurate Difference*. Fundamental Research 5(2), 818–829 (2025). DOI: [10.1016/j.fmre.2024.06.013](https://doi.org/10.1016/j.fmre.2024.06.013)。

- B：[DNGCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/DNGCL.md)，blob \`42f9e1dd592dfde814291a1ae3ef90cb5be2ad0c\`
- F：[DNGCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/DNGCL.md)，blob \`d272508913554f5b09ed2a1a52cf1cf18ad6e9eb\`

**建议主入口：B。** B文档基于正式全文，覆盖完整框架、三种增强方式、节点判别/差异约束/跨尺度目标及作者Table 6消融。F文档主要是对部分正文、公式和任务边界的补充，明确指出若干公式和实现细节仍未取得；不应与B的正式全文证据等同。

**保留补充：** F文档对差异比例约束、节点—图跨尺度目标及未知公式/符号的谨慎分析有补充价值。它是部分核查，不是第二个独立方法。

### 3.4 CDLG

**正式身份：** Xiaojuan Zhang, Jun Fu, Shuang Li. *Contrastive Disentangled Learning on Graph for Node Classification*. arXiv:2306.11344 v1 (2023)；IEEE CYBER 2023, pp.23–28. DOI: [10.1109/CYBER59472.2023.10256657](https://doi.org/10.1109/CYBER59472.2023.10256657)。

- E：[CDLG.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CDLG.md)，blob \`8333b276a9b0cb75f5b0362f4562bf1966f9e42f\`
- F：[CDLG.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/CDLG.md)，blob \`e55aed622694b3f8967e366de3c8b2939ab9d799\`

**建议主入口：E。** E文档较完整地记录了通道形成、Node Specificity、Channel Independence、公开代码的实际损失路径和作者结果；也明确保留了论文公式与代码实现的差异。

**保留补充：** F文档对预印本版本、公式和代码的简洁记录可作补充。正式出版全文未独立取得这一证据边界应保留，不把arXiv v1无条件等同于正式版全部内容。

### 3.5 DCMSL

**正式身份：** Han Chen, Yuhua Li, Philip S. Yu, Yixiong Zou, Ruixuan Li. *Dual influenced community strength-boosted multi-scale graph contrastive learning*. Knowledge-Based Systems 304 (2024), Article 112472. DOI: [10.1016/j.knosys.2024.112472](https://doi.org/10.1016/j.knosys.2024.112472)。

- E：[DCMSL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/DCMSL.md)，blob \`6c330e4cf1ef6577ded3ac122e8266447d959739\`
- F：[DCMSL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/DCMSL.md)，blob \`5c7f46f893e3bb5962150681d089f63dcfd6b5be\`

**建议主入口：F。** F文档对固定作者代码中的节点级目标、社区池化比较、实际delta配置、参数梯度路径和评价边界记录更完整；F文档也明确记录了E/F并行建档的情况。

**保留补充：** E文档对出版社预览、作者问题和公开代码路径的初始核查仍有补充价值。两份文档都标为部分已核：正式全文和作者数值消融未取得，不得把代码静态分析写成作者论文事实，也不能把两份部分核查拼成“全文已核”。

### 3.6 Str-GCL

**正式身份：** Dongxiao He, Yongqi Huang, Jitao Zhao, Xiaobao Wang, Zhen Wang. *Str-GCL: Structural Commonsense Driven Graph Contrastive Learning*. WWW 2025, pp.1129–1141. DOI: [10.1145/3696410.3714900](https://doi.org/10.1145/3696410.3714900)，作者预印本arXiv:2507.07141。

- E：[Str_GCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/Str_GCL.md)，blob \`028e1f591a7a2c8819fe72e687046e8ca3a745e0\`
- F：[Str_GCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/Str_GCL.md)，blob \`7a2b5168d3b3410835ba6b27fb8406f135ea8aca\`

**建议主入口：E。** E文档对论文原文的规则定义、辅助表示、训练目标、代码路径及作者Table 2/3结果记录更完整。

**保留补充：** F文档对固定代码中的归一化后标量相消、矩匹配并非逐节点对应等实现分析可作补充。E/F两份文档均为静态代码核查，未运行；不得将数学分析或代码差异解释成作者实验已证实的机制。

### 3.7 SubG-Con

**正式身份：** Yizhu Jiao, Yun Xiong, Jiawei Zhang, Yao Zhang, Tianqi Zhang, Yangyong Zhu. *Sub-graph Contrast for Scalable Self-Supervised Graph Representation Learning*. IEEE ICDM 2020. arXiv:2009.10273。

- E：[SUBG_CON.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/SUBG_CON.md)，blob \`85b4077a793f0c866b7d55cebde870f2a77d077d\`
- F：[SubG_Con.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/SubG_Con.md)，blob \`447ccd994498a482de1ae4b6eab78891e80e12c7\`

两份文档指向同一ICDM 2020论文和同一作者代码仓库；E文档明确固定代码提交 \`8b66f252\`，并记录了PPR采样、margin目标、论文公式与代码差异、作者表格和评价路径。

**建议主入口：E。** E文档是更完整的原文/实现记录。F文档是简明的node–subgraph学习方式说明，可保留为F方向的检索补充，但不另计论文。

## 4. 去重后的计数影响

七组重复关系中：
- LCN有B/E/F三份文档，形成2份额外副本；
- 其余6组各有两份文档，形成6份额外副本。

因此，七组共涉及15份本地文档实例（LCN三份，其余六组各两份），对应7篇不同论文；若仅在文件名层面把这些重复实例归并，214份本地文件会减少8份，得到206个文件名组。

**206仍然不是唯一论文总数。** 不同文件名可能指向同一论文；12项跨分支共享引用、B的线索记录、旧报告引用以及项目/邻近/跨领域资产仍需分别核对和分类。

## 5. 本轮决策与未执行事项

1. 七组同名候选全部确认是同一论文的跨分支重复文档。
2. 已提出每篇论文一个W005主入口，并保留其他分支文档作为补充；该选择用于后续总索引导航，不改变源分支文件归属。
3. gCooL两份文档存在正式论文题名错误，需后续修正元数据。
4. 本轮未合并正文、未移动文件、未删除副本、未修改B/E/F README或单篇文档。
5. 本轮未进行方法综合、研究问题判断或方法候选提出。

## 6. 下一步（只做下一项）

继续核对R1发现的 **12项跨分支共享方法引用**：
- B目录指向E/F的8项：CaliGCL、DPCAC、DCMSL、RELGCL、NCLA、GraphECL、SimGRL、C2F；
- E目录指向F的2项：G-Zoom、MERIT；
- F目录指向E的2项：IGCL-CS、S3-CL。

DCMSL已在本轮完成身份核对，下一轮只需确认其共享入口和补充文档关系，不重复研究。其余11项逐项确认正式身份、目标文件是否存在、是否另有同名本地副本、主入口及证据补充关系。指向旧\`phase2/integrated-review\`的3项历史报告不属于这12项，不纳入本轮证据。

## 7. 核验来源

- LCN正式出版记录：[Elsevier/Neurocomputing](https://doi.org/10.1016/j.neucom.2026.132736)
- gCooL正式论文/arXiv：[arXiv:2110.14863](https://arxiv.org/abs/2110.14863)，[WWW 2022 DOI](https://doi.org/10.1145/3485447.3512208)
- DNGCL正式出版记录：[Fundamental Research](https://doi.org/10.1016/j.fmre.2024.06.013)
- CDLG预印本：[arXiv:2306.11344](https://arxiv.org/abs/2306.11344)，正式DOI见论文记录
- DCMSL正式出版记录：[Knowledge-Based Systems](https://doi.org/10.1016/j.knosys.2024.112472)
- Str-GCL作者预印本：[arXiv:2507.07141](https://arxiv.org/abs/2507.07141)，正式DOI见论文记录
- SubG-Con作者预印本：[arXiv:2009.10273](https://arxiv.org/abs/2009.10273)
