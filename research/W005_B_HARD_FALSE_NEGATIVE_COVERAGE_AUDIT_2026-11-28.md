# W005-B 困难负样本、假负样本专项文献覆盖复核（R9后）

2026-11-28。用户质疑困难负样本、假负样本相关论文收集是否真正合格。本次是专项覆盖审查，不新增实质精读轮次，不开始方法设计或训练。核B最新44入口目录/STATE/R3后覆盖复核、整合分支literature/INDEX.csv（blob 095b9757，210行含表头等）及既有研究记录；重新定向搜索hard negative mining/masking/generation、false negative/debiased、negative sampling/difficulty/node classification，检查NML-GCL正式论文相关文献、PHASES作者稿以及统一基准研究。不是全数据库穷尽检索，不承诺精确召回率，不将搜索结果计作精读。

## 1. 独立结论：专项收集未达到充分支撑后续方法发展的质量
前九轮整体GCL相关学习方式覆盖增加，部分成熟方法具有真实原文/代码证据，值得保留。但44入口含群体/多任务、跨域、邻近、部分核查等，不能替代两个专项的直接文献覆盖。出现三个具体问题：
- 文献发现不够系统：直接核心论文PHASES未出现在B目录及实际检查的历史索引，NML-GCL（已读）正式参考文献直接列出该文；旧阶段未沿引用充分追踪。统一图对比基准研究也未系统纳入专项证据。
- 证据与推进顺序不匹配：LocWGCL、B2、GRAIL、CGDS、PUGCL等多轮仍只部分核实，却将关联组完成或资产增长当作继续向外扩展的主要依据。不能因访问受限而自动换成相邻机制后宣布原专题充分覆盖。
- 研究组织偏离：B6–B9逐渐转向群体/不同任务及视觉近邻，形成有价值的独立认识，却没有先把“困难程度与真实负适合性”“假负发现与真实利用”各自的研究发展、直接先例、负面结果和后续引用连起来。应纠正B10默认综合安排，不否定已完成的实际成果。

## 2. 专项最低核查地图（代表性，非论文总数或硬性精读清单）
| 学习问题 | 已有主要资产（证据等级见对应文件） | 重要缺口与后续优先度 |
|---|---|---|
| 困难负的定义、普通目标已具备的困难度偏好、统一对照证据 | ProGCL、Hafidi GraphCL、AdaS部分基准、W001项目反例 | 新纳入证据入口：An Empirical Study of Graph Contrastive Learning（NeurIPS D&B 2021）§3.3/Fig6/附录D；原始DCL、Hard Negative Samples、Conditional Negative Sampling、MoCHi等作为成熟比较思想，与图上实际结果关联，不当新GCL |
| 识别更有价值的真实困难负 | ProGCL（原文/关键代码）、AUGCL（原文，节点代码未核）、AdaS（原文，先验/源码待核）、NML、GRAPE（代码） | PHASES（正式TKDE2023、作者稿可读，缺失主文档及完整机制核查）；LocWGCL（TCSVT2024，已有历史线索，仍缺完整原文）；GRAIL（IPM2025，完整平衡损失/选择代码缺失）；PUGCL（TCSS2026题录/摘要） |
| 困难负随训练的使用和退出 | NegAmplify、AdNGCL v2预印本、PNS、IFL | PHASES渐进屏蔽与ConCur（Neurocomputing2023 easy→hard，原文未得）、CGDS预排序扩参与（完整目标未得）、B2迭代覆盖/纠错（部分）作专题关联；不能只讨论增加数量和多负组 |
| 图上假负识别与利用 | FD4GCL（英文历史/同作者中文，精确分母待核）、DGCL-PU、GDCL（公开实现有真类数/测试边界）、Node Similarity、GraphTP、IFL-GCL、NML、GRAPE、AdaS、UGCL | LocWGCL、AGCL、PMGCL、LAD、PUGCL、AD-RGCL（正式摘要但完整公式未核），以及PHASES的渐进负屏蔽。不将仅转正论文一概算作专门假负研究；要区分假负识别依据与实际损失 |
| 局部/全局关系与训练信号 | E分支HomoGCL、DPCAC；B的GRAPE、Node Similarity等 | 旧库ReGCL(C1-015)、PiGCL(C1-016)、G2CL(C1-003)、HEATS(C1-010)等要按实际负关系机制定向调用，不是完全未收集。PiGCL/G2CL仍维持已明确暂停的传播—对比冲突方向，仅登记直接负机制/边界，不重启；HEATS需真实类别数上界。HCHSM为corrupted负的邻近参照，不当传统节点负证据 |
| 额外困难负对象 | ProGCL-mix、HNGCL（关键代码）、HiTCo（ZIP代码）、WLGCL、M-Mix等 | DCGCL正式2026在线全文/实际负池待核；CGC/CCGC实际主要图级，非同类节点性能证据。生成对象与真实节点负分别核，不能用混合/反事实名目代替节点任务 |

证据分层：A=直接节点级问题与原文核心目标可追溯，B=直接相关但目标/关键证据不全，C=邻近任务/跨域/不合规可参考。发表状态单独列（AdNGCL v2是预印本，MDGCL匿名审稿稿不是正式发表）。不因源码缺失自动否定可靠原文机制，但核心分母、真实负角色和评价未知必须保留；不把部分证据升格。后续按真实学习思想组织而不是重复建全量库。

## 3. 本次实际外部证据及明确遗漏
- **PHASES**：Qingqiang Sun, Wenjie Zhang, Xuemin Lin, [Progressive Hard Negative Masking: From Global Uniformity to Local Tolerance](https://doi.org/10.1109/TKDE.2023.3269795), IEEE TKDE 35(12):12932–12943, 2023。已读[2022作者预印本](https://doi.org/10.36227/techrxiv.21203096.v1)的[可访问PDF](https://d197for5662m48.cloudfront.net/documents/publicationstatus/164233/preprint_pdf/806cccb2a640ad481a8c32458e51b45a.pdf)§3.3渐进策略、§4.1、§4.6与表2等可见文字：较早利用多数真实负，之后逐渐增大最困难候选的屏蔽范围，比较线性/凹/凸日程，作者讨论保留未屏蔽负的竞争；以GRACE为实例，5个真实节点分类图，非只研究正样本或图级。正式版本身份确认，预印本截图502，未核完整公式/版本差异及代码，不建主文档冒称完整精读。该文被已研究的[NML-GCL](https://ijcai.org/proceedings/2025/0794.pdf)参考文献Sun et al. 2023直接引用（正式PDF p7144/截图8页），并与AUGCL、GRAPE、AdaS、LocWGCL、B2等同列。必须作为下一轮优先核心。
- **统一基准遗漏**：[An Empirical Study of Graph Contrastive Learning](https://datasets-benchmarks-proceedings.neurips.cc/paper_files/paper/2021/hash/0e01938fc48a2cfb5f2217fbfb00722d-Abstract-round2.html), NeurIPS Datasets and Benchmarks 2021；[正式PDF](https://datasets-benchmarks-proceedings.neurips.cc/paper/2021/file/0e01938fc48a2cfb5f2217fbfb00722d-Paper-round2.pdf) §3.3 Fig6，截图索引8已核。同L-L/InfoNCE及ND+FM设置，对3图比较HNM/DCL/HBNM/CNS，作者指出总体改善有限且相似度困难与语义关系可能不一致。不能外推所有后来GCL负方法；应与ProGCL作者诊断、PHASES、W001同预算反例对读。附录D/完整实现及详细参数留下一轮。跨域基础比较也不能只登记FNC/IFND，而遗漏这些已经实际在图上比较的原始负学习思想。
- **此前直接相关线索未转为足够研究**：LocWGCL [DOI](https://doi.org/10.1109/TCSVT.2024.3370149) 确认正式题录；PUGCL [DOI](https://doi.org/10.1109/TCSS.2026.3713233) 确认DBLP 13(5):5891–5906；[GRAIL](https://doi.org/10.1016/j.ipm.2025.104211) 正式摘要复核；[ConCur](https://doi.org/10.1016/j.neucom.2023.126525)、[AD-RGCL](https://doi.org/10.1016/j.eswa.2024.126345)、[AGCL](https://doi.org/10.1016/j.neucom.2023.127019)、[LAD](https://doi.org/10.1016/j.neucom.2025.131954)为实际直接候选。当前仍仅部分证据；不重做无效受限链接循环。之前记录的CGDS/PMGCL/DCGCL/B2等依然保留。
- **身份去重与任务边界**：CCGC参考文献16的2021 DGCL arXiv:2110.02027现v3为ProGCL，不再将旧题名计为独立论文；区别GDCL IJCAI2021与DGCL-PU。GCNSS (Information Sciences 2022)正式预览明确联合半监督节点分类；不能据题名算合规底座。[G2CL](https://doi.org/10.1016/j.neunet.2026.108605)含语义/拓扑假负机制但主体消息对比冲突，不重启已暂停路线。LLM负难度(IJCNN2025,10.1109/IJCNN64981.2025.11227568)为文本属性条件，旧库已登记；推荐/图级/聚类研究单列。不将这些直接称符合项目目标。

## 4. 修订接续安排
暂缓原B10方向内发展综合，改为分开的专项补强。不是否定多负任务或封存已有九轮成果。
**B10-H（下一项具体任务）：困难负样本主线补强。** 先完整核PHASES正式版本/作者稿、作者实现若可得及真实目标/负池/读出/作者实验，关联PyGCL基准、ProGCL、AdaS、AUGCL、GRAPE；沿PHASES/NML/ProGCL等核心论文的参考文献、后续引用和实验比较对象追踪ConCur、B2/GRAIL、AdNGCL等实际直接近邻。核难度、真假负判断、选择/权/生成/屏蔽、训练日程及实际负贡献，明确HCL/HBNM等成熟替代的来源，不默认改变目标或底座。产出独立主文档及困难负专题关联报告/候选证据更新。不是规定本轮读完所有候选，可根据可靠证据分轮。
**后续B10-F：假负样本主线补强。** 以GDCL/ProGCL→FD4GCL、DGCL-PU、Node Similarity、LocWGCL、GRAPE、NML/IFL及近期PUGCL/LAD等为实际证据链，重点补完整原文/作者实现可得项，结合AGCL、CGDS、PMGCL、AD-RGCL及其他检出的直接方法。比较关系识别、实际去偏/屏蔽/转正/延迟利用及冻结分类证据，而非纯正样本研究。共享E/F已有文档，不重复建立。若用户更愿并行，两专题可明确分工（本B分支仍顺序更新，避免并发改同一STATE）。
每组实质新增直接学习方式、重要遗漏和已核/受限边界；专题质量检查关注真实代表覆盖、引用/后续链、相互比较与实际实验依据，尤其区分已有认识、作者实验、项目反例，不按论文数验收。不要求所有闭源都拿到全文，不无期限阻塞方法发展；达到相应研究价值后将两个专题和已有B1–B9成果综合供用户选择。已有跨方向工作仍可提前共享，正式定题/实验由用户决定。仅更新B的专项复核报告、STATE、LOG及目录导航；不改main、总协调、E/F或Suitable，不增加44主文档计数，不将本次收集审计当第十轮实质精读。
