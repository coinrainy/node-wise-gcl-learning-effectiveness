# W005-B R3 后覆盖复核与研究范围重新开放

2026-11-28。用户指出仍有许多相关论文未充分研究。恢复B最新STATE、三轮阶段综合与方法目录，定向检查历史整合分支[文献索引](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/literature/INDEX.csv)、[A/B路线扩展](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/PHASE3_A_B_ROUTE_EXPANSION_2026-11-25.md)、[B内部综合](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/PHASE3_B_SYNTHESIS_2026-11-26.md)、[W001负竞争研究](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/W001_GROUP_SUPPORTED_NEGATIVE_COMPETITION_2026-11-27.md)、[W001群体任务研究](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/W001_GROUP_ORGANIZED_CONTRASTIVE_TASKS_2026-11-27.md)及B扩展记录；读取E/F最新方法目录，定向外部检索2024–2026相关论文/正式题录/摘要。未重新精读所有候选，不提高其既有阅读证据等级，不新增研究轮次或训练。本次为纠正范围与接续安排。

## 1. 对前次阶段判断的修正

前三组取得实质成果，12个主文档入口不变（含DropMix邻近、2份共享专篇）。它们可以作为部分成果供总协调调用，但不足以作为B宽泛方向当前已充分展开的依据。此前依据三个已选组完成情况推荐立即汇合/方法发展，存在将预先选组覆盖误当广泛研究覆盖的问题；第三组又较集中于混合/生成负样本。重要已有工作未进入B的完整关联研究，尤其不同关系如何被判断、暂缓、转换角色、组织损失和提供真正不同竞争作用。应重新打开B的关联研究范围；不撤销三轮具体机制证据，不把方向内阶段综合当最终结束，不因已有先例而排除方向。

## 2. 实际遗漏及证据状态（非论文阅读结果，非固定名单）

| 相关学习方式 | 重要未充分纳入本阶段的论文 | 当前可调用认识/证据边界 |
|---|---|---|
| 真实负关系识别与处理 | FD4GCL (2024, C1-108)；LocWGCL (2024, C1-156)；LAD (2026, C1-040) | FD4GCL历史全文：属性/PPR双条件转正，阈值日程文字/公式疑点；LocWGCL原文未得，后续作者GA-GCC复述一/二跳局部降负；LAD摘要/片段显示局部关系去偏及分布生成观察，增强非默认方向 |
| 不确定关系的不同职责 | CGDS (2024, DOI 10.1016/j.knosys.2024.112163)；PMGCL (2026, DOI 10.1007/s13042-025-02924-2)；IFL-GCL (SIGIR2025, C1-135) | CGDS历史摘要/部分证据：fuzzy zone与课程；PMGCL历史Alg1：warmup/BMM多正，未选节点负池待核；IFL原文机制已核，warmup后周期重选，代码/检查点待核。不同于只降负权，不转向纯正样本研究 |
| 负学习目标与不同困难响应 | AdaS (2024, C1-017)；SGCL (LoG2024/PMLR2025, C1-022，非ICDE同简称)；CaliGCL (NeurIPS2025, C1-055)；UGCL (IJCAI2025, C1-063)；PUGCL (2026, C1-019)；NeRS (2026, C1-020) | AdaS历史全文非单调权与极化/PU去偏，先验待核；SGCL历史原文/代码平滑掩码与跨视图平方损失，非普通InfoNCE；CaliGCL分块相似和一致性判别，历史方法已核；UGCL不确定性联动视图与损失，K待核；PUGCL摘要级成对不确定性；NeRS历史全文两个MLP与一/二跳关系负平滑，非逐对假负检测，冻结MLP层数/融合待核。多条直接影响如何学习的不同路径，不只增加采样 |
| 多负集合、全局负作用及参与角色 | E2Neg (AAAI2025, C1-021)；GRAIL (2025, C1-062)；B2-Sampling (KDD2023, C1-137)；GraphTP (2025, DOI 10.1016/j.patcog.2024.111160)；DPCAC (2025, DOI 10.1016/j.knosys.2025.114247) | E2Neg此前完整研究，但B-R2仅作为边界对照，谱中心同时改变anchor/key/消息源；GRAIL摘要/预览分非anchor簇等量选困难负及balanced loss，类别数/全文/代码待核；B2题录/摘要，完整任务待核；GraphTP历史全文原型筛负，K固定100、代码待核，增强主要；DPCAC历史代码双聚类/节点群体负作用，原文受限，E方向下一组也关注，优先共享主文档避免重复 |
| 关系证据、状态反馈及结构模式 | WLGCL (2026, C1-146)；PiGCL (AAAI2024, C1-016)；GA-GCC (2026)；E/F的RELGCL、DCMSL、HomoGCL、CSGCL等共享资产 | WLGCL已有全文和代码，交集正/XOR困难对象，公开默认extra_pos未启用，标签参数边界；PiGCL既有负mask随表示变化，保留D001对传播—对比冲突的排除，不主动重启，只在与当前独立负角色问题直接相关时参考；GA-GCC作者全文已有LocWGCL复述，聚类主任务为邻近，不直接当冻结分类；共享资产不重复建档 |
| 补充非混合式困难对象构造 | HiTCo-GCL (2025, C1-104)；DCGCL (2026)；CGC/CCGC (2023/2026, C1-180/181) | HiTCo已有摘要/引言、反事实负及拓扑正，真实负保留和评价待核；DCGCL控制拓扑/属性扰动、后段注入负，摘要级，正式卷期为2026年12月、2026年6月19日已在线；CGC/CCGC历史主要图级负图，不直接计节点分类证据 |

表内不是固定研究方向、必须逐篇阅读的名单或声称已完整核查。B内部曾经存在的其它相关入口（GPS、SIGNA、GCL-GATH等）按真实学习关系调用；GPS侧重正样本选择，不能代替负学习。定向搜索时核实GCNSS (2022, DOI 10.1016/j.ins.2022.09.024)明确为半监督联合训练，不能因题名直接纳入合规成熟底座。其它聚类/动态图/推荐/图级方法同样区分任务适配和学习思想价值。不以缺少全文当创新空间，不强制做图增强、聚类、概率推导或传播冲突主方向。

## 3. 本次新增外部核查来源（题录/摘要/可见片段，不新增全文结论）
- [FD4GCL正式页](https://www.sciopen.com/article/10.26599/TST.2023.9010043)、[LocWGCL DBLP](https://dblp.org/rec/journals/tcsv/LiuQLGWW24)、[AdaS作者页](https://shiruipan.github.io/publication/tnnls-23-wan/)、[SGCL PMLR](https://proceedings.mlr.press/v269/behmanesh25a.html)（LoG与论文集年份区分）。
- [CaliGCL正式NeurIPS页](https://proceedings.neurips.cc/paper_files/paper/2025/hash/b84cbefc3bebbb88811e2ead03c9ef0c-Abstract-Conference.html)、[UGCL IJCAI页](https://www.ijcai.org/proceedings/2025/629)、[PUGCL DOI](https://doi.org/10.1109/TCSS.2026.3713233)（摘要镜像确认，原文仍待核）、[NeRS正式页](https://doi.org/10.1016/j.patcog.2026.113714)。
- [GRAIL出版社预览](https://www.sciencedirect.com/science/article/pii/S0306457325001529)、[DPCAC出版社预览](https://www.sciencedirect.com/science/article/abs/pii/S0950705125012882)、[E2Neg作者预印本](https://arxiv.org/abs/2503.17908)、[GraphTP作者预印本](https://arxiv.org/abs/2407.16726)。
- [LAD](https://doi.org/10.1016/j.neucom.2025.131954)、[HiTCo-GCL](https://doi.org/10.1016/j.eswa.2025.127096)、[DCGCL PubMed](https://pubmed.ncbi.nlm.nih.gov/42349279/)、[CCGC](https://doi.org/10.1049/cit2.70102)、[GCNSS](https://doi.org/10.1016/j.ins.2022.09.024)。CGDS、PMGCL DOI直开失败；WLGCL OpenReview论坛验证受阻；PiGCL AAAI页面访问受阻。沿用既有证据或找替代来源，未获得正文不升级。
- GA-GCC作者全文链接来自W001历史记录 https://happyisac.github.io/PersonHomePage/paper/PR_2026_LiuXin.pdf ，本轮未重新精读。E/F最新目录已读取，E对DPCAC有独立后续安排；B侧若使用只按负竞争问题引用/补充，不平行建立重复主文档。

## 4. 更新后的研究任务
不设固定阅读篇数、强制穷尽或重新搭建大文献库；扩大真实学习思想的覆盖、利用历史已有原文代码证据，从不同脉络开展多轮关联研究，每轮继续积累核心论文主文档。重要相关方法已充分核查则调用/整理，缺口按价值补原文与代码。当前建议先进行 **B-R4：潜在假负和不确定负关系的实际学习角色**，从FD4GCL、LocWGCL、CGDS、PMGCL/IFL等关联工作选择真正不同的完整方法；重点弄清转正、降低排斥、暂缓关系、动态调整如何改变原有真实节点任务，以及最终H的分类依据。保留GRAPE、Node Similarity、ProGCL、F的RELGCL等已核参照。若原文受限不凭摘要补全，选择同学习思想下可取得可靠完整证据的替代；不将B变成单纯正样本研究。同步维护单篇文档与关联报告。
随后保留并展开（顺序按实际价值调整）：
- 不同负学习目标、困难响应与去偏/平滑（AdaS、SGCL、CaliGCL、UGCL、PUGCL、NeRS等）；
- 多负关系的平衡、区域与实际参与（E2Neg、GRAIL、B2-Sampling、GraphTP、DPCAC/共享DCMSL等）；
- 负关系依据和训练状态反馈、非混合构造（WLGCL、相关动态方法、HiTCo/DCGCL等；任务与D001边界保持）。
必要时再根据文献引文与新论文扩展，优先有真实机制差异者，不把每个名称当独立研究方向。完成这些关联组的实质理解和必要比较后，再评价覆盖、已有完整方式、可发展入口、剩余重要缺口；期间可以向总协调提交部分成果，但不再默认B已经充分完成。用户仍可提前选择某个有价值的方向发展，不把补核当一切构思的强制前置。
本次只修订B分支后续研究状态和历史综合的有效性说明，保留R1–R3固定记录和既有方法资产，不修改main、总分支、E/F或Suitable；待总体协调吸收本次范围修正。