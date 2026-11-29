# W005阶段1资产盘点 R1：B/E/F目录基线与文件名级重复检查

日期：2026-11-29  
分支：`phase2/w005-open-gcl`  
状态：**第一步完成：目录级资产盘点与文件名级重复候选识别。尚未完成论文身份去重、主文档归属确认或内容整合。**

## 1. 本轮做了什么

本轮只核对三个来源分支当前的 `research/w005_methods/` 目录、对应 `README.md` 索引，以及B分支的 `research/w005_gcl_method_leads/` 目录。

- 以GitHub目录实际文件为本地资产计数依据；
- 以各分支README为证据状态和关联记录的导航依据；
- 对三个目录中的文件名进行大小写不敏感的初步交叉检查；
- 检查README是否重复登记同一链接、是否存在目录文件未登记或登记路径不存在；
- 不阅读或改写所有单篇论文，不判断方法之间的研究关系，不把文件名相同直接认定为同一版本。

**本轮不使用W001–W004历史研究或Suitable实验。** README中指向旧`phase2/integrated-review`的记录只作为目录引用列出，不作为本阶段研究证据。

## 2. 目录级资产规模

| 来源分支 | `w005_methods/`本地Markdown文件 | README登记情况 | 额外说明 |
|---|---:|---|---|
| B | 64 | 74个不同链接目标：64个本地文件 + 10个外部引用 | README另有摘要/线索记录；DAENS线索文件是导航指针 |
| E | 66 | 69个不同链接目标：66个本地文件 + 3个外部引用 | 目录说明其中64份图相关、2份跨领域 |
| F | 84 | 105行表格记录、86个不同链接目标：84个本地文件 + 2个外部引用 | F README有19个链接目标被重复登记，不能把105行当作105项资产 |

三个目录共包含 **214份本地Markdown资产文件**。这不是唯一论文数，也不是符合项目约束的节点级GCL论文数：目录中还包括项目内部资产、基准、跨领域参考、图级/超图/监督或半监督方法、邻近任务，以及部分核实和摘要级材料。

B README声明64份本地方法/项目主文档、10项跨分支共享入口及3项有效摘要/线索级记录。B线索目录实际有4个文件：AGCL.md、DAENS.md、ECLA.md、PUGCL.md；其中DAENS已迁为完整方法文档的导航指针，实际仍有效的摘要/线索为AGCL、ECLA、PUGCL三项。

E README声明66份本地方法主文档，其中64份图相关、2份跨领域；另有3项跨分支复用入口。

F README及STATE声明84份本地方法/项目Markdown资产，F-S3.1 R2已将84项纳入其方向内部任务—机制映射；其中包含H/Z项目内部资产、跨领域方法和邻近任务，不等于84篇完整GCL论文。

## 3. 文件名级重复候选

在三个本地目录中，按文件名（忽略大小写及`.md`后缀）发现 **7组重复候选**。由于各分支的文件内容SHA均不同，这些不是相同Git blob的简单重复；它们可能是同一论文的不同分支研究版本、互补分析或尚未同步的文档。

### B—E
- **lcn**：d5d17275a5 / ef4c6ca59b（两个分支的文件内容SHA不同）
- **gcool**：5c3e79c646 / 183b9e54ca（两个分支的文件内容SHA不同）

### B—F
- **dngcl**：42f9e1dd59 / d272508913（两个分支的文件内容SHA不同）
- **lcn**：d5d17275a5 / f8109b86b4（两个分支的文件内容SHA不同）

### E—F
- **cdlg**：8333b276a9 / e55aed6226（两个分支的文件内容SHA不同）
- **dcmsl**：6c330e4cf1 / 5c7f46f893（两个分支的文件内容SHA不同）
- **lcn**：ef4c6ca59b / f8109b86b4（两个分支的文件内容SHA不同）
- **subg_con**：85b4077a79 / 447ccd9944（两个分支的文件内容SHA不同）
- **str_gcl**：028e1f591a / 7a2b5168d3（两个分支的文件内容SHA不同）

其中LCN在B、E、F三个分支均有本地文档。合并三个分支的重复关系后，共有7个不同文件名候选、9次两两重叠记录；考虑LCN三份记录后，相比214份本地文件有8份额外副本，按文件名归并得到206个名称组。

**注意：206只是文件名归并数，不是去重后的论文数。** 不同文件名可能指向同一论文或不同版本；同一文件名也可能存在题名、版本、公式或实现范围差异。下一步必须核对论文正式题名、DOI/arXiv及版本，并比较单篇文档内容，不能据此删除任何文件。

## 4. README中的跨分支复用与历史引用

这些引用指向其他位置的既有资产，不应再作为新论文重复计数。

### B目录的10项外部引用

- **AdNGCL v2** — [原目录登记链接](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/7943c98e6b2883c64dff2f4187be8ca58832d9aa/research/PHASE3_B_ADNGCL_V2_MECHANISM_REVIEW_2026-11-26.md)（README 第18行）
- **DropMix** — [原目录登记链接](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/7943c98e6b2883c64dff2f4187be8ca58832d9aa/research/PHASE3_B_DROPMIX_MECHANISM_REVIEW_2026-11-26.md)（README 第22行）
- **CaliGCL** — [原目录登记链接](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/536857ffd0f152ad8ef8990d2000e8c54d177c30/research/w005_methods/CaliGCL.md)（README 第31行）
- **DPCAC** — [原目录登记链接](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/a88479277577710f6cd88dcbeee70b484ee4df63/research/w005_methods/DPCAC.md)（README 第37行）
- **DCMSL** — [原目录登记链接](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/536857ffd0f152ad8ef8990d2000e8c54d177c30/research/w005_methods/DCMSL.md)（README 第38行）
- **RELGCL** — [原目录登记链接](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/536857ffd0f152ad8ef8990d2000e8c54d177c30/research/w005_methods/RELGCL.md)（README 第39行）
- **NCLA** — [原目录登记链接](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/86fe9f02e2f6abb711590971749a86245d2d8cec/research/w005_methods/NCLA.md)（README 第51行）
- **GraphECL** — [原目录登记链接](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/e2481074cd0e57e8a8f146887b70c31937c5b2ae/research/w005_methods/GraphECL.md)（README 第52行）
- **SimGRL** — [原目录登记链接](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/e2481074cd0e57e8a8f146887b70c31937c5b2ae/research/w005_methods/SimGRL.md)（README 第53行）
- **C2F** — [原目录登记链接](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/e2481074cd0e57e8a8f146887b70c31937c5b2ae/research/w005_methods/C2F.md)（README 第54行）

其中CaliGCL、DPCAC、DCMSL、RELGCL、NCLA、GraphECL、SimGRL、C2F指向E/F分支的既有方法文档；AdNGCL v2和DropMix指向旧`phase2/integrated-review`中的机制研究文档。后两项只作目录来源记录，受阶段0资料隔离约束，不能直接把旧报告整体当成本阶段证据。

### E目录的3项外部引用

- **G-Zoom（F分支共享资产）** — [原目录登记链接](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/G_Zoom.md)（README 第28行）
- **GL-GCL（复用历史机制报告）** — [原目录登记链接](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/PHASE3_A_GLGCL_MECHANISM_REVIEW_2026-11-26.md)（README 第73行）
- **MERIT（F分支共享）** — [原目录登记链接](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MERIT.md)（README 第84行）

G-Zoom和MERIT指向F分支方法文档；GL-GCL指向旧`phase2/integrated-review`机制报告，需遵守阶段0资料隔离。

### F目录的2项外部引用

- **IGCL-CS（E分支主文档）** — [原目录登记链接](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/IGCL_CS.md)（README 第251行）
- **S3-CL（E分支主文档）** — [原目录登记链接](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/S3_CL.md)（README 第266行）

IGCL-CS和S3-CL指向E分支主文档。

合计为 **12项跨B/E/F分支的共享方法文档引用**，以及 **3项指向旧integrated-review的历史报告引用**。这些都是既有资产的复用入口，不是新增论文。

## 5. README登记质量检查

- B：64个本地目录文件全部在README表格中登记；另有10个外部链接目标。未发现目录文件漏登记或重复链接目标。
- E：66个本地目录文件全部在README表格中登记；另有3个外部链接目标。未发现目录文件漏登记或重复链接目标。
- F：84个本地目录文件均在README表格中出现；但README有105行方法表格记录，只有86个不同链接目标。以下19个链接目标各出现两次，属于目录重复登记，不是额外文件：
- `LCN.md`：第25、168行
- `MUX_GCL.md`：第52、198行
- `h_GCL.md`：第53、199行
- `UGT_GCL.md`：第54、200行
- `USAF_GCL.md`：第55、201行
- `MLG_CPC.md`：第57、216行
- `GCL_GATH.md`：第58、217行
- `ML2_GCL.md`：第60、230行
- `UGCL_IJCAI2025.md`：第61、231行
- `M3P_GCL.md`：第62、232行
- `SAGCL_AAAI2026.md`：第63、233行
- `GRASS.md`：第64、234行
- `SCGAT_2026.md`：第65、250行
- `RCLG_IJCAI2026.md`：第66、269行
- `MSCH_ASOC2026.md`：第67、281行
- `CGWD_KBS2026.md`：第68、280行
- `HALO_IJAR2026.md`：第69、279行
- `MHGC_IPM2025.md`：第70、268行
- `RGC_MM2023.md`：第71、267行

因此，F目录的本地文件数应按实际目录84项计算，不应按README表格行数105计算。

## 6. 本轮形成的可靠结论

1. B/E/F当前共有214份本地Markdown资产文件；三个README分别承担各自分支的资产导航和证据状态说明。
2. 三个分支之间至少存在7个同名论文文档组，其中LCN在三个分支都有记录。文件内容并不相同，暂时不能机械合并。
3. 另有12项明确的跨分支共享方法文档引用，及3项旧integrated-review历史报告引用。
4. B有3项有效摘要/线索级记录；DAENS旧线索文件是导航指针，不应重复计数。
5. F README存在19项重复登记的链接目标；不影响84份实际本地文件计数。
6. 目录中的资产类型混合，不能将214解释为214篇直接合规的无监督节点级GCL论文。

## 7. 尚未完成的事项

本报告**没有**完成以下工作：
- 按正式题名、DOI/arXiv、会议/期刊版本对214份文件进行论文身份去重；
- 确定同一论文的主文档归属，或判断不同分支文档是否包含互补证据；
- 逐篇统一证据等级或重审原文、作者代码和作者实验；
- 判断哪些论文已经足以支持后续研究比较；
- 形成新的总体GCL研究认识。

## 8. 下一步（只做下一项，不提前展开）

**下一步：论文身份与主文档归属核对。**

先处理本报告发现的7组同名候选，以及12项明确共享引用。按正式题名、DOI/arXiv、发表版本和单篇文档实际内容判断：
- 是否为同一篇论文；
- 是否存在不同版本或不同实现；
- 哪个文档适合作为主入口；
- 其他分支的内容是重复、补充，还是存在事实冲突。

本步骤只确认资产身份与归属，不重新撰写方法、不建立统一GCL分类，也不开始总体认识综合。未核实的保留为待确认，不删除或覆盖源分支文档。

## 9. 原始目录与索引快照

- B目录：`phase2/w005-b-negative-learning`；README blob SHA：`d00d2d7cda3d3715f4538d16037795131d75c898`。
- E目录：`phase2/w005-e-group-learning`；README blob SHA：`8a66f78a8b85d17cccafbd77708359a8ba24db9e`。
- F目录：`phase2/w005-f-task-organization`；README blob SHA：`b51b546558bbd291d1679bcc0bf830c6e6dfa321`。

### B本地文件（64项）

- [ACGA.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/ACGA.md)
- [AD_RGCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/AD_RGCL.md)
- [AGE.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/AGE.md)
- [AUGCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/AUGCL.md)
- [AdaS.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/AdaS.md)
- [ArieL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/ArieL.md)
- [B2_Sampling.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/B2_Sampling.md)
- [BalanceGCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/BalanceGCL.md)
- [CCGC.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/CCGC.md)
- [CGC.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/CGC.md)
- [CGDS.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/CGDS.md)
- [ConCur.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/ConCur.md)
- [DAENS.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/DAENS.md)
- [DCGCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/DCGCL.md)
- [DCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/DCL.md)
- [DGCL_PU.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/DGCL_PU.md)
- [DNGCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/DNGCL.md)
- [E2Neg.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/E2Neg.md)
- [FD4GCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/FD4GCL.md)
- [FNC.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/FNC.md)
- [GALE.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GALE.md)
- [GCL_GT.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GCL_GT.md)
- [GCNSS.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GCNSS.md)
- [GDCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GDCL.md)
- [GRAIL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GRAIL.md)
- [GRAPE.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GRAPE.md)
- [GROC.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GROC.md)
- [GraphACL_NeurIPS2023.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GraphACL_NeurIPS2023.md)
- [GraphCL_Hafidi.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GraphCL_Hafidi.md)
- [GraphRank.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GraphRank.md)
- [GraphTP.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GraphTP.md)
- [HBNM.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/HBNM.md)
- [HCHSM.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/HCHSM.md)
- [HNGCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/HNGCL.md)
- [HSAN.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/HSAN.md)
- [HiTCo_GCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/HiTCo_GCL.md)
- [ID_MixGCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/ID_MixGCL.md)
- [IFL_GCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/IFL_GCL.md)
- [IFND.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/IFND.md)
- [ImGCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/ImGCL.md)
- [LAD.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/LAD.md)
- [LCN.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/LCN.md)
- [LocWGCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/LocWGCL.md)
- [MDGCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/MDGCL.md)
- [M_Mix.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/M_Mix.md)
- [NDSCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/NDSCL.md)
- [NML_GCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/NML_GCL.md)
- [NeRS.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/NeRS.md)
- [NegAmplify.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/NegAmplify.md)
- [Node_Similarity.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/Node_Similarity.md)
- [PHASES.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/PHASES.md)
- [PMGCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/PMGCL.md)
- [PNS.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/PNS.md)
- [ProGCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/ProGCL.md)
- [Probing_Negative_Sampling.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/Probing_Negative_Sampling.md)
- [PyGCL_Negative_Benchmark.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/PyGCL_Negative_Benchmark.md)
- [SAGCL_Zhao.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/SAGCL_Zhao.md)
- [SGCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/SGCL.md)
- [SIGNA.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/SIGNA.md)
- [SP_AGCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/SP_AGCL.md)
- [SUGRL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/SUGRL.md)
- [UGCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/UGCL.md)
- [WLGCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/WLGCL.md)
- [gCooL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/gCooL.md)

### E本地文件（66项）

- [AMPGCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/AMPGCL.md)
- [ASP_2023.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/ASP_2023.md)
- [ASP_adaptive.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/ASP_adaptive.md)
- [AUAR.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/AUAR.md)
- [Bayes_MIL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/Bayes_MIL.md)
- [CAG.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CAG.md)
- [CAGCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CAGCL.md)
- [CAMEL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CAMEL.md)
- [CAP.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CAP.md)
- [CCCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CCCL.md)
- [CDLG.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CDLG.md)
- [CGKS.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CGKS.md)
- [CL_GCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CL_GCL.md)
- [CL_OND.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CL_OND.md)
- [CSGCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CSGCL.md)
- [CTAug.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CTAug.md)
- [Community_CL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/Community_CL.md)
- [CueGCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CueGCL.md)
- [DCL_GFD.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/DCL_GFD.md)
- [DCMSL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/DCMSL.md)
- [DGCL_graph.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/DGCL_graph.md)
- [DGD.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/DGD.md)
- [DKGCCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/DKGCCL.md)
- [DPCAC.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/DPCAC.md)
- [FCGL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/FCGL.md)
- [FOSSIL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/FOSSIL.md)
- [GCLPS.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/GCLPS.md)
- [GCL_CCSE.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/GCL_CCSE.md)
- [GGD.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/GGD.md)
- [GLPACO.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/GLPACO.md)
- [GSC.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/GSC.md)
- [GraphAD_CMCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/GraphAD_CMCL.md)
- [H2CL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/H2CL.md)
- [HCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/HCL.md)
- [HPoolGCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/HPoolGCL.md)
- [HomoGCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/HomoGCL.md)
- [IGCL_CS.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/IGCL_CS.md)
- [InfoMotif.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/InfoMotif.md)
- [Injective_MultiScale_GCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/Injective_MultiScale_GCL.md)
- [LCN.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/LCN.md)
- [LS_GCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/LS_GCL.md)
- [M3SGCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/M3SGCL.md)
- [MCGRL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MCGRL.md)
- [MEDC.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MEDC.md)
- [MGDRL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MGDRL.md)
- [MLGCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MLGCL.md)
- [MSSGCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MSSGCL.md)
- [MTGCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MTGCL.md)
- [MUSE.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MUSE.md)
- [Mazi.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/Mazi.md)
- [N2N.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/N2N.md)
- [NCLA.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/NCLA.md)
- [PASCAL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/PASCAL.md)
- [QARe.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/QARe.md)
- [ROSEN.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/ROSEN.md)
- [S3_CL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/S3_CL.md)
- [SAMCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/SAMCL.md)
- [SLGGCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/SLGGCL.md)
- [SMDGCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/SMDGCL.md)
- [SPGCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/SPGCL.md)
- [SR_SPG.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/SR_SPG.md)
- [SUBG_CON.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/SUBG_CON.md)
- [Str_GCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/Str_GCL.md)
- [StructComp.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/StructComp.md)
- [TriCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/TriCL.md)
- [gCooL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/gCooL.md)

### F本地文件（84项）

- [ASPECT.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/ASPECT.md)
- [AdaGCL_Plus.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/AdaGCL_Plus.md)
- [Architecture_Matters.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/Architecture_Matters.md)
- [AutoSSL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/AutoSSL.md)
- [C2F.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/C2F.md)
- [CDLG.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/CDLG.md)
- [CGWD_KBS2026.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/CGWD_KBS2026.md)
- [COIN.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/COIN.md)
- [C_AFGCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/C_AFGCL.md)
- [CaliGCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/CaliGCL.md)
- [Contrast_Reg.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/Contrast_Reg.md)
- [ControlG.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/ControlG.md)
- [CurGL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/CurGL.md)
- [DCLN.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/DCLN.md)
- [DCMSL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/DCMSL.md)
- [DGI.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/DGI.md)
- [DGSI.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/DGSI.md)
- [DIMP.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/DIMP.md)
- [DNGCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/DNGCL.md)
- [DiGCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/DiGCL.md)
- [E2GCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/E2GCL.md)
- [FB_GCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/FB_GCL.md)
- [GCL_GATH.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GCL_GATH.md)
- [GCL_LRR.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GCL_LRR.md)
- [GMI.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GMI.md)
- [GRASS.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GRASS.md)
- [GTCA.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GTCA.md)
- [G_Zoom.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/G_Zoom.md)
- [GradGCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GradGCL.md)
- [GraphECL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GraphECL.md)
- [GraphLoG.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GraphLoG.md)
- [GraphTCM.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GraphTCM.md)
- [HAGCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/HAGCL.md)
- [HALO_IJAR2026.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/HALO_IJAR2026.md)
- [HDMI.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/HDMI.md)
- [HZ_project_asset.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/HZ_project_asset.md)
- [HeGCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/HeGCL.md)
- [HyperGCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/HyperGCL.md)
- [IDEAL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/IDEAL.md)
- [IFM.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/IFM.md)
- [InfoGraph.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/InfoGraph.md)
- [LCN.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/LCN.md)
- [Local_GCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/Local_GCL.md)
- [M3P_GCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/M3P_GCL.md)
- [MASS.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MASS.md)
- [MDGCL_MULTIPLE_DIFFUSION.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MDGCL_MULTIPLE_DIFFUSION.md)
- [MERIT.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MERIT.md)
- [MHGCL_HA.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MHGCL_HA.md)
- [MHGC_IPM2025.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MHGC_IPM2025.md)
- [MHVGCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MHVGCL.md)
- [ML2_GCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/ML2_GCL.md)
- [MLG_CPC.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MLG_CPC.md)
- [MSCH_ASOC2026.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MSCH_ASOC2026.md)
- [MS_CIA.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MS_CIA.md)
- [MUL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MUL.md)
- [MUX_GCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MUX_GCL.md)
- [MVGRL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MVGRL.md)
- [MVMI_FT.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MVMI_FT.md)
- [NHGMI.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/NHGMI.md)
- [PARETOGNN.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/PARETOGNN.md)
- [POT.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/POT.md)
- [RCLG_IJCAI2026.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/RCLG_IJCAI2026.md)
- [RELGCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/RELGCL.md)
- [RGC_MM2023.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/RGC_MM2023.md)
- [RGRL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/RGRL.md)
- [SAGCL_AAAI2026.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/SAGCL_AAAI2026.md)
- [SCGAT_2026.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/SCGAT_2026.md)
- [SMHCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/SMHCL.md)
- [SPAN.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/SPAN.md)
- [SSD.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/SSD.md)
- [STAR.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/STAR.md)
- [SUGAR.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/SUGAR.md)
- [SimGRL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/SimGRL.md)
- [Sp2GCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/Sp2GCL.md)
- [Str_GCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/Str_GCL.md)
- [SubG_Con.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/SubG_Con.md)
- [Temperature_Schedules.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/Temperature_Schedules.md)
- [Topology_Preserving_Hypergraph_GCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/Topology_Preserving_Hypergraph_GCL.md)
- [UGCL_2022.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/UGCL_2022.md)
- [UGCL_IJCAI2025.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/UGCL_IJCAI2025.md)
- [UGT_GCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/UGT_GCL.md)
- [USAF_GCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/USAF_GCL.md)
- [WCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/WCL.md)
- [h_GCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/h_GCL.md)
