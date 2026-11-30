# Research Log

本文件按时间追加有实质内容的研究记录。不要覆盖或重写历史记录。

---

## 记录模板

```markdown
## YYYY-MM-DD — Session N

### 本轮目标

### 主要工作

### 新增文献与证据

### 研究发现

### 当前判断

### 尚未解决的问题

### 对研究状态的影响

### 下一步
```

---

## 2026-11-25 — 研究主题与任务边界确认

### 本轮目标

确认新仓库的研究目标、任务定义、基本约束和研究开放性原则。

### 主要工作

- 确认研究主题描述，保持其开放性，不预设具体技术路线。
- 明确真实同配属性图、无监督节点级 GCL、训练标签边界、节点级负样本保留要求及冻结表示线性分类评价。
- 区分任务硬约束、评价规范、研究偏好和历史研究决策。
- 明确研究问题应有文献、实验或成熟学习思想依据，避免凭空制造问题。
- 明确不把节点间学习效果差异预先理解为公平性问题或必须消除的差异。

### 新增文献与证据

本轮未新增或核验论文，不记录新的文献结论。

### 当前判断

研究主题与任务边界已经确认。具体研究问题、方法机制和历史研究成果仍需后续逐项核对。

### 尚未解决的问题

仓库结构、研究记录模板和历史材料的迁移范围尚待确定。

### 对研究状态的影响

更新了研究主题、任务边界、协作规则和当前状态。

### 下一步

完成仓库结构与基础模板，再开始候选一的正式研究。

---

## 2026-11-25 — 仓库结构与记录模板搭建

### 本轮目标

在开始正式研究前，完成简单、完整且可持续使用的仓库结构。

### 主要工作

- 完成研究、文献、方法和实验目录的职责划分。
- 增加论文阅读、方法设计和实验记录模板。
- 完善根目录导航、各目录使用说明和协作规则。
- 明确历史资料按需迁移，不批量导入旧论文库、旧方法或已结束项目。
- 不建立单独的历史总档案，不预设具体方法或研究分支。

### 新增文献与证据

本轮未开展文献研究，不新增论文记录。

### 当前判断

仓库结构和基础模板已具备使用条件。具体研究内容将在后续研究中逐步形成并确认。

### 尚未解决的问题

候选一的具体研究问题和相关工作边界尚未在本轮重新开展研究。

### 对研究状态的影响

完成仓库导航、文献/方法/实验模板和协作规则；更新当前研究状态。

### 下一步

开始候选一研究，根据实际问题核查必要文献，不批量迁移历史材料。

---

## 2026-11-25 — 补充跨领域借鉴与相关工作判断原则

### 本轮目标

明确跨领域论文与具体技术的借鉴方式，并纠正根据单篇 GCL 论文过早否定整个研究方向的问题。

### 主要工作

- 明确其他机器学习领域的论文、学习思想、成熟技术、算法和具体实现均可作为研究参考。
- 允许借鉴成熟实现，不因其已在其他领域使用就排除；同时要求结合节点级 GCL 的任务特点完成适配。
- 明确源论文不是必须迁移的对象，迁移不自然或价值不足时可以放弃。
- 区分宽泛研究方向、具体问题、核心机制和技术实现。
- 建立直接覆盖、部分覆盖、邻近参考和证据不足的相关工作判断层次。
- 要求说明已有论文实际覆盖的范围及尚未覆盖的部分，不以“某论文做过”直接判定整个方向不可研究。
- 同时避免为了保留方向而制造表面差异；若具体方案与已有工作实质相同，应放弃该方案。

### 新增文献与证据

本轮没有新增论文核查，不形成新的文献结论。

### 当前判断

今后评价相关工作时，既不因表面相似而过早排除，也不因技术形式不同而忽视实质重叠。判断应落到研究目标、核心机制、任务条件和实际贡献上。

### 尚未解决的问题

尚未针对候选一开展新一轮具体文献核查。

### 对研究状态的影响

更新了 `AGENTS.md` 中的研究问题判断、跨领域借鉴和方法构思规则。

### 下一步

正式开展候选一研究时，按上述原则核查相关 GCL 工作和可借鉴的跨领域机制。

---

## 2026-11-25 — 确认从 GCL 整体学习过程分析研究机会

### 本轮目标

明确研究机会的思考方式，避免只根据单篇论文或单个模块判断研究空间。

### 主要工作

- 确认分析 GCL 方法时应从完整学习过程出发，理解图输入与结构处理、节点编码与消息传播、表示构造、节点关系与正负样本、学习目标、优化训练及下游评价之间的联系。
- 明确上述环节只是整体分析视角，不是固定流水线，也不要求每种方法包含全部环节。
- 阅读论文时，分析其基础框架、实际修改、保留部分、核心机制、对其他环节的影响，以及实验真正支持的结论。
- 明确研究机会不等于寻找尚未被修改的模块位置；也可以来自已有问题的其他合理解决方式、具体机制未覆盖的情况、环节间的相互作用，以及跨领域成熟学习思想。
- 要求候选方法说明其在完整 GCL 学习过程中改变了什么、为何可能有效，以及如何形成适合节点级 GCL 的完整机制。

### 新增文献与证据

本轮没有新增论文核查，不形成新的文献结论。

### 当前判断

研究机会应建立在对 GCL 整体方法和学习过程的理解上。分析重点不是给论文贴单一模块标签，而是理解其设计如何影响完整学习过程，并据此比较不同解决方式。

### 尚未解决的问题

尚未开始候选一的新一轮具体研究和论文核查。

### 对研究状态的影响

在 `AGENTS.md` 中增加“从 GCL 整体学习过程分析方法”原则。

### 下一步

开始候选一研究时，以整体 GCL 学习过程为分析视角，理解相关方法的修改位置、机制作用和环节间关系。

---

## 2026-11-25 — 仓库隐形问题检查与最后一轮修正

### 本轮目标

结合此前 GCL 研究中反复出现的问题，检查仓库是否存在会导致研究偏移、重复工作或错误判断的隐形问题，并完成必要修正。

### 主要修改

- 精简协作规则，减少重复和机械检查要求，同时保留整体 GCL 方法分析、相关工作判断和跨领域借鉴原则。
- 明确单篇论文对具体机制的覆盖不等于整个研究方向被关闭；同时要求避免为了保留方案而制造表面差异。
- 完善论文模板，增加基础框架、整体流程、具体改变、保留部分、机制联系和原文证据定位。
- 完善方法模板，明确整体 GCL 方法变化、独立贡献、最接近工作比较和关键验证。
- 完善实验模板，明确待验证假设、可能支持或否定假设的结果、冻结线性评价协议和机制诊断。
- 完善决策模板，区分具体实现、方法机制、具体研究问题和宽泛研究方向的决策范围。
- 修正预训练与冻结线性评价的标签使用表述：预训练不使用真实标签；冻结表示后可使用下游训练集标签训练线性分类器，但不更新预训练编码器。检查点选择协议须预先明确，测试集不得用于选择。

### 新增文献与证据

本轮未开展文献研究，不新增论文记录或研究结论。

### 当前判断

仓库的基础组织和必要研究规则已具备使用条件。后续不再预先扩展规范，只有实际研究出现问题时才按需调整。

### 下一步

开始候选一的实质研究。

---

## 2026-11-25 — 确定候选一的研究推进方式

### 本轮目标

确定候选一后续研究的总体组织方式，兼顾研究广度、方法理解和具体方向的深入程度。

### 确认的研究方式

采用“整体认识 → 方向发现 → 具体阅读 → 综合比较 → 方法形成”的推进方式：

1. 先利用已有研究积累并针对性补充文献，理解候选一相关 GCL 方法的整体发展和完整学习机制。
2. 不预先划分固定研究类别；根据论文实际采用的学习机制，自然归纳少量具有不同学习思想的研究方向。
3. 针对值得研究的方向，选择代表性论文深入阅读，必要时核查官方实现和其他领域的成熟工作。
4. 比较不同方向的研究价值、已有工作覆盖程度、学习机制和潜在方法空间。
5. 从有依据的核心思想出发形成完整 GCL 方法，再进入实现和实验。

### 研究组织原则

- 不重新开展大规模、无目的的 GCL 综述；优先恢复已有论文阅读记录，只补充缺失和未核实内容。
- 不把论文中出现的模块名称直接当作研究方向；方向应对应有意义的研究问题或不同学习机制。
- 不要求每个方向都必须保留，也不急于确定唯一主攻方向。
- 不因单篇论文做过某种机制就否定整个方向；也不为保留方向制造表面差异。
- 跨领域研究与 GCL 研究可以并行，根据实际需要借鉴成熟思想和具体实现。
- 各阶段按研究进展灵活推进，不机械规定论文数量和对话轮次。

### 新增文献与证据

本轮未开展新的论文核查，不形成新的文献结论。

### 当前判断

该研究方式兼顾整体 GCL 方法理解、方向探索和深入阅读，避免过早预设研究分类或受少量初始论文限制。

### 下一步

开展第一阶段：利用已有研究积累，针对性补充候选一相关 GCL 工作，建立整体方法认识；在此基础上展示自然归纳的研究方向，再决定深入研究对象。


## 2026-11-25 — Candidate One Phase 1: initial broad literature sweep

- Restored the active topic and constraints from the current repository; the earlier literature master was treated as historical evidence, not copied wholesale.
- Created `research/PHASE1_INITIAL_SURVEY.md` with an initial broad pool across node-wise difficulty/imbalance, positive/negative sampling, neighborhood relations, message-passing conflict, representation geometry, and optimization.
- Identified direct/close precedents: POT, HCHSM, G2CL, MIRAGE, ASPECT; and a wider mechanism pool including NeCo, HomoGCL, NCLA, ROSEN, HEATS, GPS, RELGCL, GRAPE, ReGCL, PiGCL, SPGCL, AdaS, AUGCL, PUGCL, and NeRS.
- Checked PiGCL's public implementation: the loss retains a GRACE-like two-view contrastive objective and updates a pairwise negative mask from changes in pairwise similarity; the mask is not a node-level learning-quality measurement.
- Recorded task-fit caveats: class-count-dependent clustering in ImGCL; class-count-dependent block count in HEATS; label-derived information in the degree-bias paper; domain shifts in temporal/text-attributed/heterophilic settings; and negative-free or reconstruction-based methods as adjacent references rather than direct candidates.
- No method or research direction selected. Phase 1 remains open; continue broad retrieval and primary-source method checks.

---

## 2026-11-25 — 候选一第一阶段第二轮：扩展与整体机制综合

- 恢复历史 v0.4 文献母库（289 条），按候选一的相关性初筛；保留原 30 条索引编号，增加 82 条条目，形成 112 条唯一索引。共 101 条来自 2023—2026 年，11 条经典论文；13 条 method_verified、1 条 code_checked、39 条 abstract_read、59 条 unread，含历史继承状态，不夸大精读数量。
- 原文核查 GRADE、CSGCL、UGCL、NML-GCL 的核心框架，补足社区机制、节点条件化视图/目标、关系学习反馈、编码与正样本相互作用、训练动态及表示几何等认识。
- 修正 NML-GCL、NegAmplify、SGRL、CaliGCL 历史身份/简称；MIRAGE 主要来源受限，降级为待核线索，第三方镜像显示提交实现中的标签派生辅助选项需要核对；IRGCL 仅确认投稿信息。
- 在 PHASE1_INITIAL_SURVEY.md 第 6 节记录文献来源、核心机制比较、任务边界、整体分析和未完成事项。更新 STATE.md 与 INDEX.csv；不增加冗余论文总表。
- 不认定节点差异必然有害，不把损失、梯度贡献、表示变化及分类结果等同。尚未形成方向决策，无方法和实验变更。
- 局限：部分原文受限，59 条题录级候选尚待机制核查，若干近期工作需确认类别数、节点级负样本及冻结评价协议。仍处于第一阶段。

---

## 2026-11-25 — 候选一第一阶段第三轮：编码—目标交互与继续扩展

- 原索引去重后登记 12 条新候选（包括前轮尚未登记线索）：124 条候选（2023—2026 年 113 条，经典工作 11 条）；15 条 method_verified、2 条 code_checked、50 条 abstract_read、57 条 unread。保持唯一索引及原编号。部分为邻近任务/诊断参考，非直接方法候选。
- 重点核查 SPGCL 官方同配图脚本、ASPECT v2、CaliGCL 原文；补查 Architecture Matters、G2CL、NeRS、ASFS、PaGCL、FA-GCL、Sp2GCL 等。以完整框架比较编码、表示构造、关系与学习目标之间的相互作用。
- 核实 NeurIPS 2026 会议名单五条题名及 MIRAGE 身份；不将会议题名当已发表全文。不掩盖标签协议、完整损失/原文缺失等未核项。
- 更新 PHASE1_INITIAL_SURVEY.md 第 7 节、INDEX.csv、STATE.md；无新实验、方法及研究方向决策。第一阶段继续，补查困难节点及训练动态等机制。

### 2026-11-25｜第一阶段第四轮
- 恢复第三轮124条候选，扩展去重10条至134条；累积机制21、代码2、摘要58、未读53。
- 重点核查POT/HCHSM/GradGCL/G2CL、训练动态、多粒度表示、FDAGCL/COIN及标签依赖边界。对MIRAGE、G2CL等未取得完整原文保持待核查状态。详见SURVEY第8节。
- 无方法决策和实验；继续第一阶段。

### 2026-11-25｜第一阶段第五轮：节点参与、关系机制及覆盖复盘
- 恢复134条索引，新增去重7条至141条（2023—2026 130条，经典11条）；核心机制23、官方代码检查8、摘要65、未读45；升级6条官方代码核查及8条摘要。IFL-GCL、MTGCL核心原文方法核查。
- 比较E2Neg、ML²-GCL、CL-GCL、SGCL、GALE、SGRL和动态关系学习，记录公开实现与论文描述/评价协议差异，不进行复现实验。
- 详见SURVEY第9节；以完整GCL过程复盘覆盖和实际缺口，不固定研究方向。第一阶段继续聚焦收束，待用户确认阶段切换。

### 2026-11-25｜第一阶段独立复盘
- 审计141条索引和五轮记录，独立检索发现RGCCL等实质遗漏、DNGCL任务归类错误；补4条摘要级候选、修正C1-117，核对ProGCL与GraphACL题录/摘要。
- 记录第10节：真正缺口在基础学习规律、机制解释、实验依据、任务适配和整体比较；第一阶段未充分完成，建议聚焦补核后再判断阶段切换，不设固定阅读数量、不开展新实验。

## 2026-11-25 — 第一阶段学习机制综合研究及阶段评估

- 依据独立复盘，不扩充145条索引；核对原始论文关键实验和消融，按证据更新阅读状态（机制28、代码8、摘要66、未读43）。修正AUGCL DOI。
- 详见 `research/PHASE1_INITIAL_SURVEY.md` §11：从传播与对比的耦合、局部结构和传播差异、优化代理与分类、困难及代表节点参与等实际学习机制形成综合理解，明确RGCCL传播深度及超级节点负对边界，纠正潜在误解。GraphFM补查评价协议。作者实验与独立推断区分，未运行实验。
- 结论：第一阶段核心目标基本达到，具备进入开放式方向发现的条件；阶段正式切换待用户确认。近期全文缺失及具体代码/评价协议按后续方向补核，未作方法或方向决策。

## 2026-11-25 — 第一阶段整体知识整合及收束

- 恢复研究主题、145条索引、五轮文献研究、第10节独立复盘和第11节机制综合。建立独立的 `research/PHASE1_SYNTHESIS.md`，将机制、学习行为、实验及证据边界综合为后续研究的知识基础；不是简单汇总论文或固定方向分类。
- 补核GRACE/CSGCL损失代码、HomoGCL/NeCo/RELGCL/NML-GCL/CSGCL/ASPECT原文与实验；以CSGCL公共anchor偏置抵消、NML度量与ASPECT门控的反馈差异等说明实际学习作用，更新既有文献记录，未增篇数。当前27机制、10代码、67摘要、41未读，合计145。
- 独立判断第一阶段知识目标已达到，可结束一般性第一阶段研究；第二阶段正式启动待用户确认。保留近期原文、实际训练/冻结评价和具体创新边界的不确定性，不进行实验、方法或正式方向选择。

## 2026-11-25 — 候选一第二阶段第一轮：开放方向发现

- 用户正式确认进入第二阶段。恢复研究主题、整体知识、145条索引及历史记录；不重复一般综述。
- 新建 research/PHASE2_DIRECTION_DISCOVERY.md，从已有研究归纳图传播与对比协同、面向判别性表示的节点关系学习、适应节点学习进程、节点间协同学习与训练组织四类开放候选；前三优先级高，四继续探索，方向一与三建议优先比较。不是模块分类、不是最终选题。
- AdaS（C1-017）与CurGL（C1-045）原文核心机制及作者实验核实；SAGCL部分原文、E2Neg补核，G2CL/NeRS/PUGCL/Fuzzy Boundaries/MIRAGE保持证据边界。AdaS类别先验及CurGL类别数/聚类中心负对需特别区分。
- 更新STATE及唯一索引（145条，29机制、10代码、65摘要、41未读）；不新增论文、代码、实验或正式方向去留决策。
- 下一步具体阅读比较方向一与三，同时保持二、四开放；必要时补核最相关近期研究。

## 2026-11-25 — 候选一第二阶段第二轮：排除方向一

- 用户明确要求排除“图传播与对比学习的协同”，原因是此前已经尝试且认为不太好做。
- 恢复此前相关研究：SPGCL传播预对齐/属性能量分工、ReGCL传播与InfoNCE梯度冲突、PiGCL动态冲突负对处理、传播依赖相似度校正构思，以及曾撤回的对比收益引导自适应传播方案。此前已明确不继续消息传播—对比冲突及传播依赖校正路线。
- 将方向一标记为当前候选一研究范围内已排除，不外推为所有传播—对比协同方法均已被科学证伪；常规GNN消息传播仍可作为编码器基础机制。
- 当前保留方向二（节点关系学习）、方向三（适应节点学习进程）和方向四（节点间协同学习与训练组织）。后续优先比较方向二与三，方向四继续开放；不主动重启方向一。
- 新增 D001 决策记录；更新方向发现文档、STATE 与 LOG。无新增论文、实验或方法设计。


## 2026-11-28 — W001—W004 整体研究整合

用户授权整体整合与研究方式调整。本分支同步共同AGENTS、STATE及证据入口；main维护[共同研究基础](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/SHARED_METHOD_DEVELOPMENT.md)，集中保存成熟完整方法、正面实验、反例及实际发展方式。取消全局默认GRACE底座，不设替代强底座；历史记录与独立研究空间保留。本次未新增实质方法轮次、正式选题、训练或远端任务变更；未修改Suitable。后续用户决定实际研究投入。


## 2026-11-28 — 明确跨分支、跨仓库更新归属

用户指出后续有些更新不能仅写入当前W。替换main及四活跃W的AGENTS研究连续性段，明确main为共同指导和项目级知识权威入口，W为具体工作状态入口，Suitable为实际实验记录入口；共享研究认识、全局反馈和重大状态变化分别同步main及受影响分支，按影响范围选择文件而非机械全量同步。五份AGENTS内容一致（blob 52bfd1d2769546d2f576a2f46c816dd1f57755d5）。未更改方法状态、实验或正式研究方向。


---

## 2026-11-28 — W005 R1

从main建立独立分支。恢复共同研究、W001已覆盖候选及Suitable有关反例；定向核ProGCL-mix、M-Mix作者论文及近邻。形成[先构造群体负对象再进行困难竞争](W005_R1_NEGATIVE_GROUP_MIXING_2026-11-28.md)完整初始原型，保留原始真实负和H读出。比较原ProGCL-mix、M-Mix、普通组均值与关系打散；明确组混合不等于已证分类收益。未跑实验、未定题。累计1轮；按用户判断开放发展或转向。


---

## 2026-11-28 — W005 R2

恢复main与W005、定向核W001历史群体任务及Suitable历史匹配10seed结果/损失。确认历史H对角正目标关系组合不同于多正soft target。补核i-Mix、M-Mix及DACL图级边界；从构造困难负key转向相关竞争节点共同承担两层对比任务：[R2报告](W005_R2_SHARED_COMPETITOR_TASKS_2026-11-28.md)。保留原完整H/Z与真实负，H匹配组合关系目标、Z软身份区分；说明共同query梯度及简单成熟替代。当前为未验证原型，不宣称共同特征、分类提升或发表贡献。未训练、未改Suitable；累计2轮。


---

## 2026-11-28 — R2 后研究思想质量复核（不新增轮次）

> **R2 后用户反馈与独立复核（2026-11-28）**：用户指出具体构思与正常论文思想仍有差距。重新判断：R1/R2具有可实现机制，但仍从机制组合出发，核心学习价值与可归因贡献偏弱。补核[ID-MixGCL](https://arxiv.org/abs/2304.10045)预印本§III-D–F，已有表征混合后投影、混合实例身份目标（Eq8–10/14–19）、近邻LocalMixup及原始跨视图真实候选；作者报告LocalMixup在Cora、RandomMixup在CiteSeer更好（§IV-D3）。这是R2的直接成熟GCL近邻，W004 R7已有核查，R2遗漏，应纠正。R2的Z附加任务实质为该成熟身份混合机制的发展，不宜以此作为新贡献；H关系目标及原完整训练保留有具体差异，但没有建立独立分类价值。R1相关成员混合亦未解决为什么比普通困难负/组均值更有判别价值。本次撤回R1/R2作为优先实验候选的助手建议，不否定宽泛负样本或群体学习，不作正式排除，不自动重启混合变体。后续应直接发展具完整论文思想的学习方式：可从成熟完整方法、重要既有问题或实际学习成果自然产生核心推进，再选择合理实现；无需强求新问题、全新框架或人为复杂化，不将本反馈变成新的固定阶段或穷尽式审查。当前仍为2轮研究，未训练，用户尚未正式选题。


---

## 2026-11-28 — W005 R3

[第3轮：负样本关系的可复用判别学习](W005_R3_REUSABLE_NEGATIVE_DISCRIMINATION_2026-11-28.md)。暂离混合学习，围绕多个实际负关系共享判别依据开展方法发展。选定可具体判断的完整原型：真实负参考对(i,j)提供同一比较依据h_i-h_j，利用原图属性/结构相关成员U/V（排除端点/重叠/明显歧义）对多个其他实际成员对作相对判别；原完整节点对比和真实负库保留，训练后只冻结同一H。不是新的负权、几何方向对齐或固定伪类学习；公式等价于正确/交换对应总分的二项对比，核心在负关系组织与共享判别任务。历史W001 support/query是直接思想前身，原型/同关系普通多正等是必要强替代；不能主张首创可复用判别、语义保证或已证分类增量。定向核ProGCL、RELGCL、gCooL、对比特征抑制、WCL、PC-CLIP及DNGCL可见原文/摘要等（详细边界见报告），部分PDF截图失败，未重审作者代码/穷尽查重。未训练或正式选题。当前研究价值：比R1/R2更直接围绕共享线性判别能力，仍需判断用户兴趣及实际独立增量。


---

## 2026-11-28 — W005 R4

[第4轮：从gCooL与GraphECL完整框架发展方法](W005_R4_MATURE_FRAMEWORK_DEVELOPMENT_2026-11-28.md)。按用户要求先读两篇完整原文的机制/消融/读出及作者公开代码，再构思。gCooL原论文节点/DeCA/社区三项及WikiCS消融支持联合学习；代码存在detach分配、实际成员均值、单方向重复、社区项早期退场、真实类数附近设K和test最大值评价边界。GraphECL原跨模型邻域正与两类负及MLP读出，代码实际负分区索引/方向不同，两个编码器共同训练；Suitable固定结果每图一encoder seed，不可排名。具体发展A：保留gCooL节点对比与DeCA，替换社区对比为软群体参照组织实际节点的两级竞争；由群体间概率与组内真实节点条件概率共同识别实际节点，最终仍读GCN。无标签粒度定K、保留普通真实节点负，说明普通softmax退化及历史条件任务近邻。B：GraphECL从其实际负职责出发，将原GNN内负作用发展为完整GNN实例对比、保留跨模型邻居学习，联合读出但与历史多来源接近；不强行组合。A优先深化，未确认独立论文贡献或分类收益。未训练/运行作者代码/穷尽近邻。当前4轮，不另开方式复盘。


---

## 2026-11-28 — R4 后研究范围反馈（不新增轮次）

> **R4 后用户反馈（2026-11-28）**：原研究兴趣较广，但近期实际构思陷入局部。R1–R4虽分别研究混合负对象、共同任务、跨成员判别和成熟框架发展，实际均较集中于群体成员/竞争；R4选择完整方法的进步应保留，但不将gCooL或任何已有原型当后续默认路线。下一轮应在构思入口上主动横向拓展，兼顾假负识别与利用、有效困难负、多个负对象的竞争组织、多层次表示及学习任务等不同研究兴趣，不要求将它们都解释为群体关系。少量成熟方法精读是单个入口的研究深度，而非整个W005的研究边界。可先从实质不同的完整学习方式中自主选择有价值的少数进行发展，允许各思想独立或自然交叉；不要求每轮覆盖全部兴趣、不重新开展大规模文献综述、不强行固定分工或新阶段。此前gCooL/GraphECL等完整方法研究成果保留，可按价值调用或以后深化。本次为局部研究反馈及接续调整，不新增研究轮次、正式排除、实验或全局规则。


---

## 2026-11-28 — R4 后持续研究安排与质量接续（不新增轮次）

用户认可按相互关联的成熟完整GCL学习方式开展多轮关联研究，再从真实积累发展方法；要求每次执行指令明确当前任务、后续研究、完成质量。main AGENTS已补充共同执行及质量接续方式，并同步W001–W005的共同指导；保留各W独立状态，不新增正式任务边界。W005 STATE建立当前B/E/F开放入口、R4目标部分达成及证据/覆盖不足判断、下一项具体任务和用户参与节点。暂定默认R5为B入口的第一组关联研究：负样本适合性、困难程度和实际利用方式；以已有完整研究为起点按重要性补核相关方法，不固定论文名单或要求一轮全覆盖，完成后按证据及用户判断确定具体下一步。E/F及其他自然交叉入口继续保留。此为协作安排，不是正式选题、实际R5结果或新实验；未改Suitable、未新审全部论文或运行训练。当前仍累计4轮。


---

## 2026-11-28 — W005-B 独立工作准备（0轮）

依据[W005整体研究路线](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/W005_RESEARCH_ROADMAP.md)，从W005共同快照 50fb6de6d738c8fcf6787e6767039d5c2f78202c 建立负样本学习子工作。STATE已记录首轮关联研究任务、质量判断和汇合入口。继承R1–R4历史成果供调用；本次只建立分工和接续入口，无新文献研究、候选、实验或正式选题。


---

## 2026-11-28 — W005-B R1：负关系适合性、困难程度及实际利用

恢复main共同指导、W005总体路线和本分支0轮STATE，形成轻量地图并完成第一组关联研究。[固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/4819ef29015c0f2407ccb4c31e794acf03d2b6d2/research/W005_B_R1_NEGATIVE_SUITABILITY_HARDNESS_UTILIZATION_2026-11-28.md)。调用既有ProGCL/Node Similarity原文记录，新核AUGCL v2方法/节点实验与图级实现、GRAPE官方四个代码文件（原文403）、NML正式PDF/Alg1/消融；直接读取Suitable W001负集合与W003固定报告的有关反例。实质增量：区分负可靠性、困难性、真实负梯度/角色、学习反馈；更正GRAPE连续软mask及weight正项仍含原负竞争；AUGCL公开图级代码不认证节点实现；NML反馈不保证语义正确。作者实验与项目结果、推断、假设分别保留。本轮目标达到可接续程度，未穷尽近邻，GRAPE作者原文/消融、AUGCL节点实现、Node Similarity正式实现及NML源码等仍有缺口；未做新训练、定稿或正式选题。累计1轮。下一组研究多负对象竞争及负集合组织，以PNS、NegAmplify、AdNGCL等真实学习联系及W001反例为基础；保留本组深核及其他入口。仅更新B分支，报告固定提交4819ef29015c0f2407ccb4c31e794acf03d2b6d2，待总协调吸收共享成果。


---

## 2026-11-28 — W005-B 单篇方法资产组织调整（不新增轮次）
用户要求B/E/F均同步积累重要相关论文的完整方法文档。按[W005共同规范](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/W005_METHOD_ASSET_GUIDE.md)，整理首轮ProGCL、Node Similarity、AUGCL、GRAPE、NML-GCL（5篇），见[固定资产目录](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/3dee571bfea6cb308522f54b7bd98530529a0aa1/research/w005_methods/README.md)。复用既有报告/原文/代码证据，明确各文档完整机制与未核边界，不冒称新精读、复现、分类增益。关联报告加资产链接，STATE新增接续规则，既有研究轮次和下一项研究任务保持，未新训练、正式选题或修改全局任务。后续读取三个目录去重，主文档归属与共享证据由总协调按实际情况管理。


---

## 2026-11-28 — W005-B R2：多负样本竞争与集合组织

恢复main、W005路线与资产规范、三个子分支方法目录、B R1 STATE。核PNS正式出版身份/公开稿框架与消融（代码和精确DPP核未得），复核NegAmplify v1原文及固定公开主代码，复核AdNGCL v2 PDF正文并复用已有独立完整专篇（部分截图错返v1，未用作v2证据，源码/S1未得）。新增PNS、NegAmplify主文档、登记共享AdNGCL，形成[固定关联报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/d149f697879e6ed2cd7cbbf927ff2174d6fc5b2d/research/W005_B_R2_NEGATIVE_SET_ORGANIZATION_2026-11-28.md)。与Suitable W001 R25实际同预算反例联系，区别同轮负间多样性、难度覆盖、跨轮身份刷新、候选与实际参与、节点不同角色和实际梯度/计数混杂。第二组达到可接续质量，仍未穷尽近邻或证实新效果；未训练、未选题。累计2轮。下一组研究负对象构造及不同学习作用（不恢复旧混合候选），之后阶段检查。只写B分支，待总协调吸收共享认识。


---

## 2026-11-28 — W005-B R3：负对象构造与学习职责；三轮阶段综合

恢复main共同指导、W005总路线与STATE、B/E/F最新方法资产目录和历史混合/真实负研究。核M-Mix原文及固定f853f484公开node实现、ID-MixGCL v2正文/算法、HNGCL正式题录与固定f335acbb主代码（正式全文403），复用ProGCL与历史DropMix完整主文档。新增M-Mix、ID-MixGCL、HNGCL三份主文档，共享登记DropMix；当前12个方法入口，含10份本分支文档、2份共享及明确邻近任务边界。完成[第三组关联研究](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/37ce5242f1af24f89cecb56b7b26afe410d86e78/research/W005_B_R3_NEGATIVE_OBJECT_CONSTRUCTION_2026-11-28.md)及[三轮阶段综合](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/7a19d99003df402287f0201368626ef5f4ae8115/research/W005_B_PHASE_SYNTHESIS_2026-11-28.md)，区分附加负、混合身份/查询、表示改变与可学习负对象；联系既有项目真实反例。未复现或确认分类增益，保留数据/原文/源码/冻结协议及新近文献缺口。B达到阶段性汇合质量，非穷尽或定题；建议总协调比较B/E/F后由用户选择方法发展，若继续B则针对真实负角色/反馈有限补核，不机械新增组次。仅写B分支，无实验、无正式选题或其他分支改动；待总体吸收。累计3轮关联研究。


---

## 2026-11-28 — W005-B R3后覆盖复核（不新增实质研究轮次）
用户指出相关论文覆盖仍不足。实际核对本分支阶段综合、历史文献索引/研究报告及E/F最新资产目录，定向复核2024–2026正式题录、摘要及可见片段；发现重要完整学习方式尚未纳入，尤其假负/模糊关系角色、损失与困难响应、不同负对象参与及状态反馈。详见[固定复核](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/713b9e7d55e21f969fc52de0696326dd1a710903/research/W005_B_COVERAGE_REASSESSMENT_2026-11-28.md)。撤回默认收束建议，保留前三组实际成果与开放发展入口，STATE将B-R4设为假负及不确定负关系实际学习角色，保留后续其它关联组。未重新精读所有候选、不升级原证据、不新训练或正式选题；仅B分支更新，共享范围修正待总协调吸收。


---

## 2026-11-28 — W005-B R4：潜在假负关系实际学习角色及反馈

恢复B覆盖复核、共同任务、总路线、资产规范及三个目录。核FD4GCL既有英文记录与同作者中文正文（截图失败/英文访问受限）、IFL-GCL原文及4ebb358c源码、DGCL-PU正式PDF算法/目标/实验、GDCL正式原文及公开train.py。四份新增单篇主文档，16个入口（14本分支、2共享，含不同证据级别/不完全合规/邻近）。[固定关联报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/59846150f0899c419c15b9b4802118753b93ee99/research/W005_B_R4_FALSE_NEGATIVE_ROLE_AND_RELATION_FEEDBACK_2026-11-28.md)。IFL完整真实候选分母中的加权匹配不同于硬移除，发现全局计数归一及方向缓存差异、下游全标签class_weight；DGCL-PU保留真实负并融合预计算倾向和在线难度，K/标记/梯度待核；GDCL公开代码真实类数、标签checkpoint与测试选epoch不合规；FD4GCL阈值方向矛盾，精确分母待补。LocWGCL、CGDS、PMGCL/LAD部分/访问受限证据保留，不新增空壳文档，不宣布B4穷尽。未运行、未正式定题、未确认项目增益。累计4轮。B5下一轮先研究不同负学习目标及困难响应（AdaS、SGCL、CaliGCL等及实际关联近邻），保留B4剩余及B6/B7。仅B分支修改，待总体吸收。


---

## 2026-11-28 — W005-B R5：负学习目标与困难响应

恢复main、W005总路线/STATE、B/E/F目录、B覆盖复核及既有原文研究。读AdaS作者全文、SGCL v2及固定338e3646代码、NeRS作者全文、UGCL正式PDF主文，复用F固定536857ff CaliGCL独立主文档并复核原图示；PUGCL原文完整目标未得。新增AdaS/SGCL/NeRS/UGCL四份主文档，共享登记CaliGCL，累计21入口（18本分支/3共享，非完全合规/复现计数）。[固定关联报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/299a77303e78aa2fff38f16a4f1e44ae41a4538e/research/W005_B_R5_NEGATIVE_OBJECTIVES_AND_DIFFICULTY_RESPONSE_2026-11-28.md)。区分非单调采样+极化反馈、平方相似目标、signed target额外排斥、分块比较与判别反馈、观察及负分母协调；直接核Suitable SGCL CiteSeer历史pilot70.5708（1encoder seed、10划分、历史test-guided）。记录作者消融、SGCL论文/实现差异、AdaS先验及NeRS融合/严格线性/UGCL K与读出及CaliGCL公式边界，不能推断项目增益。第五组达到可接续质量，不宣布全部B覆盖或选择方向。下一组B6多真实负竞争、区域均衡及参与，恢复E2Neg并按实际关联研究GRAIL/B2-Sampling/GraphTP及共享DPCAC/DCMSL等，B4/B5未核与B7开放。仅B更新，待总协调吸收；无训练、正式选题或新候选。


---

## 2026-11-28 — W005-B R6：多真实负竞争、区域均衡和参与

恢复main、总路线、B/E/F最新方法目录与B6任务、历史E2Neg/项目负集合证据。核E2Neg原文及059c5baa固定主代码、GraphTP v1完整核心原文、ImGCL正式原文，取得原GRAIL迁移仓库ccxu0226/GRAIL@a1e1f24d（sel_pos/sel_neg空、bal_loss缺失及eval导入未定义），B2正式摘要/作者主页和会议报告描述（ACM/Drive全文代码未获）。新增E2Neg/GraphTP/ImGCL及部分已核GRAIL/B2五份方法记录；共享登记DPCAC、DCMSL、RELGCL，E/F重复DCMSL待总协调归并，B不新建。累计29入口（23本分支、6共享，含部分/不合规/邻近）。[固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/3068cc44fb3d9f3887d193c5ad155e10bac89767/research/W005_B_R6_MULTI_NEGATIVE_COMPETITION_AND_REGIONAL_BALANCE_2026-11-28.md)。区分代表节点同时承担anchor/key与消息图、全图编码后的整体参与均衡、各anchor负区域等量采样、全局原型概率筛选和不同群体/实际集合任务；等量负节点不等于等梯度贡献。复核W001同预算R25反例，不把复杂采样或局部代码问题当方向否定。B6取得可接续质量，保留全文/源码/实际均衡等缺口。B7下一轮研究负关系形成、训练反馈及非混合式困难对象（WLGCL、HiTCo/DCGCL及真实相关近邻），之后阶段覆盖检查而非自动结束；B4/B5/B6仍可补。仅B更新，无新实验/选题，待总协调吸收。

---

## 2026-11-28 — W005-B R7：负关系形成、比较职责及非混合负对象；阶段覆盖检查

恢复main共同指导、总路线、B6状态及三个子分支最新方法目录；核HiTCo出版社预览及固定9bbfc049 ZIP实际解压文件（CRC32/长度验证，未执行pickle），WLGCL可读稿及固定7cd958dc训练/目标、GALE ICML2025论文及b2fd32bf节点代码、Hafidi GraphCL Signal Processing 2022作者稿方法与表3截图。新增四份主文档，累计33入口（27本分支、6共享，含部分/邻近/不合规）。[固定关联报告及阶段覆盖检查](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/f36750d7cc0530ce77ce59cb50606db5b93f90c8/research/W005_B_R7_RELATION_FORMATION_AND_NON_MIXED_NEGATIVES_2026-11-28.md)。HiTCo额外负与邻居位置关联、非标准多正分母及1/2入口差异；WLGCL默认交集正不进入loss、XOR供detach混合负且原负池仍在，真实类数/依赖shape/正式稿未证；GALE原图独立关系判别及真实负，Hafidi固定真实负关系采样与原文公式边界。DCGCL及AGCL/AD-RGCL仍是部分线索。联系W001/W003真实反例，区分关系证据与不同学习要求、梯度与最终H。七轮覆盖显著扩展，暂缓/重新组织、多负职责及近年非混合机制仍有缺口；不宣布B整体充分或自动转选题。下一轮B8研究不确定关系的保留、暂缓及后续重组织，针对可获完整证据的成熟方法，必要时跨领域假负取消比较；保留B6/B7其它入口。仅B更新，待总协调吸收；无训练/新方法定稿/新效果。

---

## 2026-11-28 — W005-B R8：不确定关系的保留、暂缓与重新组织

恢复main、总路线/STATE、B/E/F最新目录、历史B4/B5/R7证据。CGDS可见预览（预排序/动态边界）部分核；MDGCL匿名审稿稿Eq6–10/Alg1及表，正式发表和源码未证；AGE KDD2020原文与f5ee4195主代码，FNC WACV2022原文与adf5da5d objective实现，IFND ICLR2022原文及Table6（代码入口404）。新增5份主文档，累计38入口（32本分支/6共享，含部分/审稿稿/邻近/视觉SSL）。[固定关联报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/f31c989a53a8517c24928657b565bbe91d77cb8f/research/W005_B_R8_UNCERTAIN_NEGATIVE_ROLE_AND_REASSESSMENT_2026-11-28.md)。区别直接pair暂缓与保留普通负职责/延迟采用伪关系、消除负与额外匹配；MDGCL按Eq10选中比例代入Eq9条件下化简为删除选中负及缩放剩余；AGE在线重排缩两端、独立BCE logits及聚类K边界；FNC公开attraction+multi-crop与原文消融不同；IFND作者视觉渐进消除74.0/吸引70.2/原71.5，K100，不当图增益。联系IFL/GRAPE等及F C2F/CurGL/RGRL和历史项目反例。R8部分达成，CGDS/LocWGCL/PMGCL/LAD/PUGCL/AGCL仍缺直接完整目标/实现；保留后续按需补核。B9转回多真实负的互补判别学习，优先SUGRL及关联NCLA等（仅核题录/原文/源码入口，未精读），复用成熟不同任务和W001反例，不预设底座/机械扩论文。仅B分支更新，待总协调吸收，无训练、选题或新效果。

---

## 2026-11-28 — W005-B R9：多真实负对象的比较要求

恢复main共同指导/主题/历史证据、总路线/STATE、B/E/F最新目录及B9任务。核SUGRL正式原文及固定367271f7小图训练/模型/参数/读出，GCL-GT 2026在线全文部分；复用E NCLA及F GraphECL/SimGRL/C2F/RELGCL完整已有记录。新增2主文档、登记4共享入口（RELGCL已登记），44入口（34本分支/10共享，含部分/邻近/跨域/不完全合规）。[固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/0c5d7f1c1672c11e7a16417a7b9d20fdf2fdd9da/research/W005_B_R9_MULTI_NEGATIVE_COMPARISON_REQUIREMENTS_2026-11-28.md)。SUGRL同负不同参照及过远负上界，实际MLP后传播、非平方L2/stopgrad及不同归一尺度，Photo K1、原图聚合读出；固定距离要求不总相容，不能以多目标当不同负互补实证。NCLA多头真实竞争、GraphECL不同模型负分区、RELGCL真实集合相对任务、C2F同负关系目标，区别实际学习作用。联系W001同预算facility反例及历史读出/辅助控制。GCL-GT部分公式/结果协议，ConCur/CGDS/PUGCL等未得完整目标，CGEN混合及聚类/GRASS属性目标保留边界。B9达到可接续质量但真实负互补覆盖仍部分；下一项B10方向内综合并比较具体发展入口，必要有限补核，不自动收束、选题或训练。仅B更新，待总体吸收，无项目新实验/增益。

---

## 2026-11-28 — W005-B R9后困难负/假负专项覆盖复核（不新增实质轮次）

用户质疑两个专题收集质量。核44入口、B STATE/R3覆盖复核、历史文献索引；定向外部搜索及核NML-GCL正式参考文献、PHASES作者稿、NeurIPS D&B2021 §3.3/Fig6。确认PHASES（TKDE2023）重要遗漏、统一图上HNM/DCL/HBNM/CNS对照未系统纳入、LocWGCL/GRAIL/B2/ConCur/CGDS/PUGCL等证据不充分；旧库已有ReGCL/PiGCL/G2CL/HEATS按任务边界利用，DGCL早期arXiv与ProGCL去重。详见[专项覆盖复核](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/5bb1124c466c5b9a403efffd9444835ab5952e13/research/W005_B_HARD_FALSE_NEGATIVE_COVERAGE_AUDIT_2026-11-28.md)。独立判断专项收集不够合格，不以44入口替代；保留前九轮证据，暂缓原B10综合，下一项B10-H困难负专项、之后B10-F假负专项，按引用链和学习机制补强。没有新增主文档或精读轮次、训练/选题；仅B更新，待总协调吸收。

---

## 2026-11-28 — W005-B 第10轮（B10-H1）：困难负渐进屏蔽与统一基准

接续专项复核，实际核PHASES正式题录及作者预印本可读核心目标/日程/实验、NeurIPS D&B2021正文及补充负挖掘对照、PyGCL早期6a5c6dde与当前aa238b34固定源码、SIGNA历史C1-192作者稿和3436157静态主实现。新增3资产（1直接方法/1基准/1历史近邻），47入口（37本分支/10共享），不是专项充分覆盖数。PHASES预印本Eq17–18的正梯度比率在固定mask/logit时小于1，剩余负大于1；不外推共享参数/正式版。公开PyGCL部分负目标维度/计数/符号/掩码疑点不等于论文实验错误，确切实验实现未确认。SIGNA随机邻居转负不等于渐进难负屏蔽，保持原任务边界。联系ProGCL/AdaS作者对照及W001项目反例。ConCur/B2/GRAIL/LocWGCL/PUGCL等未核核心仍优先H2，B10-F假负专题后续，原综合暂缓。不新增训练/选题；仅B分支，待总协调吸收。[固定关联报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/1ff3cfa0df6a0deeb4a1037abf0d96c50f59adb5/research/W005_B10_H1_HARD_NEGATIVE_PROGRESSIVE_MASKING_AND_BENCHMARK_2026-11-28.md)。

---

## 2026-11-28 — W005-B 第11轮（B10-H2）：困难负关系发现与动态选择

恢复共同指导、B/E/F最新索引和H1任务。取得GRAPE作者WWW2024全文（OpenReview正文/表可读，截图验证页阻塞），核Eq8–14/Table1/2/Algorithm1并复核相同blob公开代码，区分跨层自表达与最后层detach实现、Bernoulli与软mask、pos分母差异；oracle标签实验仅诊断。LocWGCL原始全文未得，复核同作者GA-GCC 2026 §3.3与截图，区分后续聚类K先验；ConCur出版社摘要/引言明确课程记忆库，原目标未得。新增2部分主文档，更新GRAPE/B2；49入口（39本分支/10共享）。B2作者PDF入口超时，GRAIL/PUGCL等核心仍未核；图级/异构不充作同配节点证据。H2实质补深、目标部分完成，不宣布专项充分。下一项F1假负研究，H未完成项继续开放；仅B更新，无训练、正式选题或项目新效果。[固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/248b805b88e7eba58a7049f29459203f507f02fc/research/W005_B10_H2_HARD_NEGATIVE_RELATION_AND_DYNAMIC_SELECTION_2026-11-28.md)。

---

## 2026-11-28 — W005-B 第12轮（B10-F1）：假负角色与有限比较

按F1恢复共同指导、B/E/F索引、H2及专项审查。核GraphRank 2024 v2原文/图表、有限排序及零margin退化边界（正式发表与源码未核，稿首页DOI错误）；补Node Similarity KDD2024身份、2022预印本公式/消融、作者官方SimEnhancedGCL固定38bc4549的GRACE+/GCA+实际训练/读出，原图身份PPR及属性独立双权、先聚合logit再exp与早期稿差异，batched目标及测试隔离边界。PMGCL正式算法图与同名匿名稿Eq1–12/Alg1正文证据分开，未认证最终公式/表/实际刷新。新增2主文档（1预印本、1部分），更新Node Similarity；51资产入口（41本分支/10共享）。AGCL/CGDS/AD-RGCL/LAD/PUGCL等仍缺完整原文/实现，F1部分达成。下一项F2继续假负专项，H缺口开放，不宣称整体充分，无训练或正式选题。[固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/360ca68757792082368fb7b215f16f0cb355380b/research/W005_B10_F1_FALSE_NEGATIVE_ROLE_AND_FINITE_COMPARISON_2026-11-28.md)。

---

## 2026-11-28 — W005-B 第13轮（B10-F2）：整体去偏与关系反馈

恢复共同指导、B/E/F目录及F1。核DCL/HBNM原文与固定作者图像/图代码，区分整体去偏、可微困难分布及逐候选权；原HBNM图实验是图级，记录先验、clamp、梯度、冻结/测试边界。补历史C1-077未读TNNLS2024结构自适应GCL可读正文/Alg1，继承GDCL筛负并以伪簇关系监督结构、双层对比；代码/真实K未核，未恢复结构或传播冲突主线。修订FD4GCL/DGCL-PU协议及目标缺口。AGCL SSRN全文仍403，ECLA仅新线索，其余直接缺口保持。新增3文档（1直接、2跨域基础）、更新2，54入口（44本分支/10共享）。F2部分达成，F3定向补证与两专项覆盖复查，不以数量宣布完成，无训练/正式选题。[固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/a2d6acbe63ab546f6ec6fd88d157f8fb8b46e483/research/W005_B10_F2_FALSE_NEGATIVE_DEBIASING_AND_STRUCTURE_FEEDBACK_2026-11-28.md)。


---

## 2026-11-28 — W005-B 第14轮（B10-F3）：假负/困难负专项覆盖复查

恢复main共同指导、W005路线、B/E/F目录、B前13轮报告及历史文献索引。确认PNS已在main C1-209/W001 R25完整研究，不是新发现；补归档B并与假负方法比较。完整补核AUGCL原文节点机制（anchor-dependent KMeans二分+Deep Gambler不确定性、权重乘真实负InfoNCE，估计器仅训练一次；官方代码只图级）、GCNSS固定作者代码确认半监督标签CE+top-k预测选负、NDSCL历史摘要扩展为正式全文确认半监督伪标签。补NegAmplify作者反对过度清除假负的立场；FD4GCL中文原文明确两套独立编码器、属性阈值公式/文字冲突及InfoNCE多正目标未核。新建PNS B归档、GCNSS/NDSCL边界资产、LAD/AD-RGCL部分主文档和AGCL/PUGCL/ECLA/DAENS四份线索文档；更新AUGCL/NegAmplify/FD4GCL。累计63资产入口（53本分支/10共享）。[F3专项覆盖复核报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/4824a14f295766a1e57799dd2a0ba5f22ccc9241/research/W005_B10_F3_FALSE_NEGATIVE_COVERAGE_REASSESSMENT_2026-11-28.md)。结论：两专题主要学习方式已足以进入开放方法发展，但不是文献穷尽；ConCur/B2/GRAIL/LocWGCL及近期AGCL/AD-RGCL/LAD/PUGCL/ECLA仍有部分原文/实现缺口，按候选价值补证。未训练/正式选题；F3完成，等待用户决定继续补证或进入W005总体整合/方法发展，仅B更新。


---

## 2026-11-28 — W005-B 第15轮（R15）：训练过程中的动态负样本调整

用户要求补充“训练过程中的动态负样本调整”覆盖缺口。恢复B STATE、H1/H2/F1/F2/F3报告及相关单篇方法文档，按动态变化对象和触发来源重组已有证据：PHASES动态重排/渐进屏蔽、AdNGCL v2难度组active数量与刷新、ConCur课程记忆库、CGDS预排序后的边界扩展、AdaS分数驱动非单调采样、GRAPE周期关系重估、IFL warm-up后周期角色调整，并纠正ProGCL关键BMM后验在指定轮次拟合一次而非每epoch重拟合。补核ConCur出版社可见完整引言/章节摘要，更新ConCur主文档但保留部分证据等级；补DCGCL（Neural Networks 2026 online）正式题录、摘要和方法章节预览，新增部分主文档；核HCHSM论文与WxTu/HCHSM公开训练/模型/判别器代码，新增邻近方法文档，明确其动态选择的是困难节点参与多粒度BCE任务、负样本是corrupted views而非真实节点负。跨领域curricular weighting与temporal CurNM只作边界参考。形成[固定R15报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/e153e40bb2393a67b504469088fa453f86fb3c77/research/W005_B_R15_DYNAMIC_NEGATIVE_ADJUSTMENT_2026-11-28.md)。动态机制地图达到可支持方法研究质量，但ConCur/CGDS/DCGCL仍有全文/实现缺口；无训练/新候选/正式选题。当前累计15轮实质研究，仅更新B分支。

---

## 2026-11-28 — W005-B 第16轮（R16）：不同负样本比较任务的协同

用户要求补充“不同负样本比较任务的协同”。复用B/F/E已核的GraphECL、SUGRL、NCLA、C2F、RELGCL、SimGRL完整方法文档，补充并核实LCN（Neurocomputing2026）原文核心公式、层内/跨层真实节点负的共同分母、Table6消融及XiangluZhu/LCN主要训练代码；新增LCN完整主文档。进一步核HCHSM论文及作者代码，确认节点—图、节点—子图、节点—节点三层判别任务和动态嵌套困难节点选择，但负样本来自corrupted views，作为邻近参考并非传统真实节点负池。形成不同负来源共同分母、同一负集合承担不同比较要求、关系角色变化和多粒度任务四种协同方式；明确多个loss不自动意味着互补，必须分析负身份重叠、分母/目标归一、共享梯度及最终读出。形成[固定R16报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/b0a9ca3cf761d03e685ea7ffbe01b2c88924d8c4/research/W005_B_R16_NEGATIVE_COMPARISON_TASK_COORDINATION_2026-11-28.md)。协同方式地图达到可接续方法研究质量，不代表穷尽或项目分类增益；无训练/正式选题。累计16轮实质研究，仅更新B分支；R15/R16待W005总协调吸收。


### R15追加补证（2026-11-28）：HSAN与动态pair权重

在R15报告固定后，继续补充HSAN（AAAI2023）作为动态负权/样本权重的图聚类邻近方法。核对AAAI原文Eq.(3)–(11)、Alg.1及作者yueliu1999/HSAN的train.py、model.py、utils.py、setup.py、opt.py：每10 epoch重新编码、K-means伪聚类、选择高置信节点并根据当前属性—结构相似度与伪关系更新pair权重；困难正对（同伪簇低相似）和困难负对（异伪簇高相似）均增权，容易pair降权，完整真实节点pair候选仍在InfoNCE中。关键不合规边界：代码由真实标签计算cluster_num，并每10 epoch用真实标签ACC/NMI/ARI/F1评估且以ACC更新最佳结果，因此不符合本项目无真实类别数/无标签checkpoint选择/冻结线性分类约束。新增[HSAN主文档](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/HSAN.md)，并修订R15报告和B目录。另记录HBSAN（IPM2025）出版社摘要：对不可靠hard-boundary pair动态调权/屏蔽，作为摘要级图聚类邻近线索，不升级完整机制；UDGCL（Engineering Applications of AI2026）摘要称以temporal contrast uncertainty调节时间窗口和多尺度负权，属于动态图任务，暂作邻近线索。当前研究资产入口从66增至67（本分支57、共享10）；R15结论仍为动态机制地图可支持方法研究，但不代表全部直接合规或穷尽。


---

## 2026-11-28 — W005-B 阶段3工作安排（非实质研究轮次）

用户询问B分支是否可以进入阶段3、如何开始、是否应结合单篇论文文档以及下一步任务安排。恢复main最新AGENTS/RESEARCH_TOPIC/SHARED_METHOD_DEVELOPMENT、W005整体路线及B最新STATE、R15/R16报告和单篇方法资产规范。确认B已经完成16轮关联研究及两个补充专题，具备开展方向内部知识整合的条件；但尚未进行阶段3实质综合。

建立[W005-B阶段3工作安排](W005_B_STAGE3_INTEGRATION_PLAN_2026-11-28.md)，明确以单篇方法文档作为具体机制事实入口、R1–R16关联报告作为跨论文比较基础、main共同研究基础和Suitable历史实验作为项目级证据。阶段3分为：S3.1统一学习过程地图；S3.2跨方法联系与实质差异比较；S3.3整合作者消融和项目历史正反证据；S3.4形成B方向整体综合报告及多个发展入口。明确不逐篇重写、不重新精读全库、不把67个资产入口视为同等证据、不要求文献穷尽，不在本阶段定稿方法或启动训练。

当前第一项任务明确为B-S3.1：从完整GCL训练过程提取方法的关系依据、负对象/候选池、实际参与、比较目标与角色、动态更新、共同优化、最终读出和作者证据，形成可追溯工作底图。阶段3计划已写入B分支STATE；本次仅为工作安排，不新增实质研究轮次、方法候选、选题或实验授权。


---

## 2026-11-28 — W005-B 阶段3.1：建立统一学习过程地图

### 本轮目标
正式进入方向内部知识整合，执行B-S3.1。按阶段3计划，以单篇方法文档作为具体机制主要依据，以R1–R16关联研究报告作为跨论文比较基础，恢复main共同指导/任务定义/共同研究基础及W005整体路线，建立B方向统一学习过程底图；不写最终综合、不提出新方法、不启动训练。

### 实际恢复与材料
- main：AGENTS、RESEARCH_TOPIC、SHARED_METHOD_DEVELOPMENT。
- W005：W005_RESEARCH_ROADMAP、总协调STATE。
- B：STATE、阶段3计划、单篇方法目录、R1–R9、R3阶段综合、困难负/假负覆盖复核、B10-H1/H2/F1/F2/F3、R15/R16。
- 单篇方法文档：直接检查ProGCL、Node Similarity、AUGCL、GRAPE、NML-GCL、PNS、NegAmplify、M-Mix、ID-MixGCL、HNGCL、FD4GCL、IFL、DGCL-PU、GDCL、AdaS、SGCL、NeRS、UGCL、E2Neg、GraphTP、GRAIL、B2-Sampling、ImGCL、HiTCo-GCL、WLGCL、GALE、Hafidi GraphCL、CGDS、MDGCL、AGE、SUGRL、GCL-GT、NCLA、GraphECL、SimGRL、C2F、PHASES、PyGCL benchmark、SIGNA、LocWGCL、ConCur、GraphRank、PMGCL、DCL、HBNM、SAGCL、LCN、HCHSM、HSAN、DCGCL，以及共享CaliGCL、DPCAC、DCMSL、RELGCL等。对部分文件按其核心章节、机制与证据边界定向读取；未对所有文档/论文重做逐式逐代码全量审计。

### 主要形成的地图认识
1. 将完整学习过程拆成可交叉观察的环节：输入/观察与编码、负关系依据、候选池、实际参与/anchor集合、比较目标与角色、动态更新、共同优化、最终冻结读出。
2. 区分关系证据来源：原图/属性固定关系、当前表示相似度、相似度分布/伪关系、学习度量/关系判别器、群体/结构距离；这些来源不能统一叫作一个“负样本质量分数”。
3. 区分候选容量、每轮active负集合、直接产生损失的anchor集合和仅提供消息/结构的节点。E2Neg、ImGCL、AdNGCL、NegAmplify等改变的是不同集合/路径。
4. 区分负样本权重、从分母mask、增加正匹配、转正、构造新负对象和替代比较目标；这些操作对分母、梯度和表示的作用不同。
5. 多种比较目标的真实组织包括：不同负表示来源进入同一分母（LCN/GraphECL）、同一负集合满足不同参照要求（SUGRL/C2F）、节点关系角色变化（NCLA/RELGCL/IFL等）、非InfoNCE pairwise/signed/triplet/set目标（SGCL/NeRS/SimGRL/RELGCL/GALE/AGE等）、节点与社区/图/子图的多粒度任务（DPCAC/DCMSL/HCHSM等）。多个loss不自动构成互补。
6. 动态变化至少区分候选身份、active数量、权重、正负角色、负对象本身、anchor集合和训练图；并区分当前模型反馈、一次性估计器、周期刷新与预设课程日程。ProGCL/AUGCL/PMGCL的一次性估计不能误称每epoch在线重拟合。
7. 最终读出是完整学习过程的一部分。GraphECL、SGCL、M-Mix、SUGRL、NCLA、E2Neg、DPCAC、DCMSL、HCHSM、NeRS等最终使用的表示路径不同，不能默认都是投影头输出或拼接。
8. 记录任务适配与证据风险：GDCL/ImGCL/GCNSS/NDSCL/HSAN有明确标签或真实类数边界；DPCAC的K配置与真实类别数相同，GRAIL的K设置独立性未认证，SAGCL真实K边界未核；DCMSL公开评价路径存在test指标参与NNI选择风险。部分方法/线索仍缺原文、完整分母、代码或冻结读出。

### 新增工作产物
[W005_B_STAGE3_LEARNING_PROCESS_MAP_2026-11-28.md](W005_B_STAGE3_LEARNING_PROCESS_MAP_2026-11-28.md)：第一版统一学习过程地图。同步更新B方法目录增加地图入口，并更新STATE记录S3.1完成和S3.2接续任务。

### 目标达成与质量
- **完成**：建立了可追溯的第一版底图，覆盖B方向主要完整学习方式与关键证据边界，符合S3.1“先建工作底图，不先写最终综合”的目标。
- **未完成**：尚未统一比较所有方法的公式/梯度、作者消融与Suitable项目正反证据；未形成B方向整体综合报告；没有新方法定稿或训练。
- **质量判断**：主要增量是将负关系、候选/参与、对象构造、比较任务、动态反馈、共享编码器和最终读出连接到同一完整GCL坐标，而非再按历史专题/轮次复述。当前图仍有方法证据不对称和若干关键缺口，不能据此宣称文献穷尽或方向综合完成。

### 下一步
执行B-S3.2跨方法联系与实质差异比较，优先三组：
1. ProGCL/AUGCL/Node Similarity/GRAPE/NML-GCL/AdaS/UGCL/DGCL-PU：关系估计如何转化为负权、mask、额外正与实际梯度；
2. PNS/NegAmplify/AdNGCL/PHASES/GraphTP/E2Neg/GRAIL/B²：候选池、active预算、anchor/key身份和区域/难度参与；
3. LCN/GraphECL/SUGRL/C2F/NCLA/SimGRL/RELGCL/NeRS/SGCL：多负来源、同负多要求、不同参照和非标准比较目标如何共同影响同一表示。
按实际证据分多轮进行，受限论文按比较需要补核。仅B分支更新，待W005总协调吸收。


---

## 2026-11-28 — W005-B 阶段3.2结构调整与主题一第一轮：关系证据如何决定节点的学习角色与作用

### 用户要求与范围
用户认可将S3.2从三个宽泛比较方向调整为四个比较主题，并要求按该方案开始推进。本轮先修订B阶段3工作安排和统一学习过程地图，再直接开展主题一第一轮实质比较。未开展新实验、未提出正式方法候选或选题。

### 研究安排调整
将S3.2改为**四个比较主题 + 三个贯穿观察维度**：
1. 关系证据如何决定节点的学习角色与作用；
2. 负样本集合如何形成、选择和组织；
3. 负样本对象如何构造与组合；
4. 不同比较目标与学习任务如何共同形成节点表示。
三个贯穿维度：训练动态与反馈、不同学习目标的相互作用、节点表示与最终读出。主题非互斥，一篇论文可在多个主题中调用；三个维度贯穿所有主题，不另建论文分类。
更新阶段3整合计划及统一学习过程地图。

### 主题一实际比较材料
恢复并对照单篇方法主文档：
- B：ProGCL、AUGCL、Node Similarity、GRAPE、NML-GCL、AdaS、UGCL、FD4GCL、PNS、IFL-GCL；
- F共享：CaliGCL；
- 同时读取R1、R4、R5、R8关联研究报告，核对原有机制关系与证据边界。
本轮未重读所有论文全文/代码；对完整机制已核的论文复用既有原文与固定代码核查，部分证据不升级。

### 形成的实质比较认识
1. 关系证据来源并不相同：固定原始属性/PPR、当前相似度分布、anchor相对边界不确定性、当前表示自表达/关系判断器、可学习负度量、聚类中心离散性等。
2. 同类证据可以转化为不同实际学习行为：Node Similarity以独立正负软权同时调整吸引与排斥；FD4GCL主张双条件阈值角色重分配但完整多正分母未核；ProGCL/AUGCL主要改变现有负项权重；AdaS改变非单调采样分布并用PoR影响后续表示；GRAPE提供mask与pos两种不同关系利用；IFL增加逐项匹配但候选仍在原分母；CaliGCL以关系判断器交替改变角色但公式有歧义；NML-GCL学习负度量而非语义假负分类；UGCL同一不确定性同时影响观察关系与负权；PNS估计潜在负关系后对剩余负做集合选择，S+并未证实进入对比正分子。
3. 关系可靠性、困难程度、不确定性、负权和实际梯度不是同一个量；不能把所有方法统一称作负样本质量评分或假负检测。
4. 降低负权、移出负分母、增加正匹配、硬角色重分配、改变采样分布及学习负度量的分母/梯度/归一化作用不同，必须按完整目标比较。
5. 关键证据边界：FD4GCL阈值日程与完整多正目标仍有矛盾；CaliGCL Eq12/13与代码未核；PNS合法DPP核/更新细节待核；NML代码及输入权梯度待核；UGCL K、刷新和读出未认证。AUGCL节点论文已核但官方仓库当前可读实现是图级GraphCL路径，不冒充节点GCA代码。

### 新增产物与仓库更新
新增主题一第一轮报告：W005_B_S3_2_THEME1_RELATION_EVIDENCE_TO_LEARNING_ROLE_2026-11-28.md。
更新：
- W005_B_STAGE3_INTEGRATION_PLAN_2026-11-28.md：S3.2四主题及三贯穿维度、当前主题一进度；
- W005_B_STAGE3_LEARNING_PROCESS_MAP_2026-11-28.md：新增四主题结构和主题一报告入口，更新下一步；
- research/STATE.md：标记主题一第一轮完成及第二轮任务；
- research/w005_methods/README.md：增加阶段3.2导航；
- 本LOG记录本轮。
仅更新B分支，没有修改main、W005总分支、E/F或Suitable。

### 目标达成与质量判断
**本轮完成：** 完成四主题结构修订；主题一第一轮从关系证据来源一直比较到实际负/正作用和反馈路径，覆盖了多种不同学习行为，不是单纯的论文分类或负权公式对比。
**尚未完成：** 主题一还没有深入比较不同处置方式的实际分母、梯度和归一化；部分论文关键实现仍缺；作者消融和Suitable正反证据尚未统一归因（留待S3.3）；其余三个主题尚未开展。
**质量判断：** 已形成主题一的实质差异框架，但还不能得出哪种关系证据/处置方式更优，也不能据机制分析推断冻结分类收益。下一轮应先深入比较软降权、mask、额外正匹配、角色重分配、采样分布五类处置对完整目标的不同作用，而不是立即转入主题二。

### 下一项
继续B-S3.2主题一第二轮：优先对照Node Similarity、ProGCL/AUGCL、GRAPE-mask/pos、IFL、CaliGCL、FD4GCL，分析分母是否保留、正项是否改变、权重/选择是否停止梯度、目标归一如何改变以及同一候选能否同时处于正负两侧。对公式/实现有歧义的方法明确标为未核，不作补写。之后再判断主题一是否完成，再进入主题二。无训练授权、未正式选题。


---

## 2026-11-28 — W005-B 阶段3.2主题一第二轮：关系处置方式与梯度作用比较

### 本轮目标与材料
按B STATE接续主题一第二轮，比较关系证据转化为不同训练作用后的分母、logit梯度、归一化和反馈差异。恢复main AGENTS/RESEARCH_TOPIC/SHARED_METHOD_DEVELOPMENT、W005总路线、B阶段3计划与地图、主题一第一轮报告。以B单篇主文档ProGCL、AUGCL、Node Similarity、GRAPE、IFL-GCL、FD4GCL、AdaS及F分支CaliGCL为事实入口；复用已核原文和固定代码，不混合论文/代码版本，不运行训练。

### 主要比较与分析
1. **软降权（ProGCL/AUGCL）**：在固定权重的加权InfoNCE中，负logit直接梯度为w exp(s)/D_w；权重改变相对竞争及共同分母，不等于把原梯度简单乘w。若权重依赖当前表示且未detach，还需考虑权重导数。ProGCL的BMM在指定轮次拟合一次，权重按anchor平均归一不等于指数分母保持不变；AUGCL节点论文估计器训练一次，但节点实现是否detach未认证。
2. **Node Similarity双向关系作用**：作者固定代码中W+与W-独立参与分子和分母，同一节点对可能同时有正聚合和负竞争作用，不能归类为纯负降权或硬角色重分配。正负权非互补概率；W+在S<0时可能为负，故不能无条件解释为正向吸引。代码Q为加权logit先求和再exp，与预印本Eq18不同。
3. **Mask（GRAPE-mask）**：硬mask将被选负项从该anchor分母移除，使其在该负角色上的直接logit梯度为0，同时重归一其他候选；节点仍可经其他anchor/任务/消息传递更新。论文按关系概率Bernoulli选择节点，代码用连续S减项；随机mask期望损失不等于确定软权损失。
4. **增加正匹配（GRAPE-pos/IFL）**：GRAPE-pos是共同分母下的MIL-NCE多正目标，选中候选作为正项且留在分母归一，不等于仍将它作为负标签。IFL不同：基础实例目标保留，再增加逐正log-softmax项，选中候选同时在基础目标竞争和辅助目标匹配；辅助梯度为T_i p_ik−a_ik，叠加基础目标后可能仍净排斥。全局入选项数平均也改变anchor权重。
5. **硬角色重分配（FD4GCL/CaliGCL）**：理想多正目标下，被转正候选从负向目标变为正向目标，但仍处于共同归一分母；只移出负分母而无正目标是mask，不是转正。FD4GCL完整多正目标/分母与CaliGCL Eq12/13仍有公式/实现缺口，不给它们补写已验证梯度。
6. **采样分布（AdaS）**：q_alpha改变候选被抽到的频率，PU校正q^-和PoR进一步改变目标与表示反馈；采样概率不是逐节点负权，也不等于softmax概率或实际梯度。有限采样/校正实现待核，不虚构精确单节点梯度。

### 关键增量认识
- 软权、mask、额外正匹配、硬角色重分配和采样分布调整是不同的目标操作。
- “在分母中”不等于“仍是负样本”：正样本也进入softmax分母作归一；要判断其角色须看是否进入正目标、是否仍被基础负目标惩罚。
- IFL与GRAPE-pos不同：前者保留基础实例目标并额外匹配，后者是共同分母下的多正目标。
- 单个anchor的logit梯度不等于该节点在共享GNN中的总梯度；其他anchor、其他目标和消息传递仍可更新同一节点。
- 关系分数、权重、采样概率、分母份额及最终梯度不可混为一谈。

### 新增产物与同步
新增[主题一第二轮报告](W005_B_S3_2_THEME1_TREATMENT_GRADIENT_COMPARISON_2026-11-28.md)。同步更新B阶段3整合计划、STATE、主题一第一轮报告的下一步入口、统一地图、方法目录README和本LOG。仅更新B分支，没有修改main、W005总分支、E/F或Suitable。

### 完成度与质量
**本轮完成**：五种实际处置方式已按分母、梯度、归一化和反馈路径比较，完成本轮原定目标。
**未完成**：没有统一归因各方法作者消融；FD4GCL/CaliGCL/AUGCL节点代码/ProGCL权重梯度/AdaS有限采样仍有证据边界；PU/伪簇、局部结构/邻居和群体关系等证据来源尚未检查是否带来新处置方式。
**质量判断**：本轮从关系证据来源推进到实际目标作用，机制差异有实质增量；不据此判断哪种处置能改善冻结分类，也不把理想化梯度公式当作未核论文的真实实现。

### 下一项
开展有边界的主题一覆盖检查：定向查看DGCL-PU、GDCL、SAGCL-Zhao、MDGCL/PMGCL、LocWGCL、CGDS、PNS，以及DPCAC/DCMSL中与节点负角色直接相关的部分，判断它们是否引入不同于软权、mask、正匹配、角色重分配、采样分布的学习作用。优先复用已有主文档/关联报告，只有关键机制缺失时才补原文或代码；不以增加论文数为目标。若只是已知操作的近似变体，记录边界即可。之后再决定主题一是否阶段性收束并进入主题二。无训练授权、无正式选题。


---

## 2026-11-28 — W005-B 阶段3.2主题一覆盖检查：PU/伪簇、局部结构与群体关系

### 本轮目标
按B STATE完成主题一有边界的覆盖检查，判断PU/伪簇、模型间差异、局部结构/邻居、群体/社区及预排序模糊关系是否带来不同于已有关系处置方式的实际学习行为。不是新增无边界论文搜索，不开展训练或方法构思。

### 实际恢复材料
恢复main AGENTS/RESEARCH_TOPIC/SHARED_METHOD_DEVELOPMENT、W005总路线、B STATE/阶段3计划/统一地图、主题一前两轮报告；逐项读取B单篇DGCL-PU、GDCL、SAGCL-Zhao、MDGCL、PMGCL、LocWGCL、CGDS、PNS、UGCL，以及E/F共享DPCAC、DCMSL；并读取跨域基础DCL/HBNM。复用已有原文/代码核查，不重新运行实现。

### 主要发现
1. **PU/伪簇关系不是新负处置类型，而是不同关系证据来源。**
   - DGCL-PU：原图K-means伪簇/逐簇PU倾向与在线增强相似度融合成逐候选负权，属于软权；20% labeled samples、真实K独立性及官方代码缺失使严格项目合规未认证。
   - GDCL：当前表示Student-t聚类反馈到伪簇负采样，只从异簇真实节点采负，属于候选级硬排除；官方代码使用真实类别数及标签指标选择/停止，不可作为项目合规底座。
   - SAGCL-Zhao：继承GDCL式伪簇筛负，并把伪簇关系用于额外结构学习目标；不是新的负处置方式，整体增益不能归于负筛选单项，也不重开结构/传播冲突方向。
2. **模型间差异带来一个需单独记录的目标子类型。**
   - MDGCL匿名稿用两套独立编码器的相似度一致性选候选F，再按去偏式抵消其估计负质量；在同分数/同候选的简化条件下，选中logit直接负梯度为0，剩余负质量乘n/(n−M)。这不是直接吸引，也不同于未缩放普通mask。
   - DCL/HBNM提供跨领域整体负分布去偏基础；DCL不逐节点识别，HBNM的重要性权参与反传。MDGCL未确认正式发表/作者代码，不能升格为成熟直接节点级方法。
3. **BMM潜在正关系（PMGCL）没有新增负处置类型。** 正式期刊可见摘要/算法图确认BMM和top-k正选择；联合正目标详细公式来自匿名稿，需保留版本边界。其组织与GRAPE-pos同属联合正质量扩展，不同于IFL的基础实例目标+额外逐正匹配。
4. **局部结构/邻居主要改变关系证据空间。**
   - LocWGCL用一阶邻居、二阶共同路径/RWR及表示相似度调节假困难负软权；2024原文/代码未得，只能用作者2026后续论文重述，不将后续公式当作原文确证。
   - PNS先用局部子图/关系拟合把部分候选移出S-，再对剩余集合做DPP和加权InfoNCE；Eq4仍为身份正，不能把S+伪关系当成已确认多正目标。它是主题一关系排除与主题二集合选择的交叉方法。
5. **CGDS提示模糊关系暂缓参与与渐进纳入。** 出版社预览确认结构/属性预排序、正负/模糊区域及课程扩边；但完整分母、模糊区是否从所有目标排除和课程函数未核。记录为部分证据的active集合渐进参与行为，转主题二继续分析。
6. **群体/社区关系主要体现跨目标耦合，而不是新负权家族。**
   - UGCL同一U以1−U参与观察/结构关系，以U参与真实负项；
   - DPCAC双聚类共同成员关系软调节跨视图真实负，并有早期衰减的群体目标；K与真实类别数相同且测试指标参与best/patience；
   - DCMSL固定Leiden社区用delta调节跨社区真实负，并联合节点/社区任务；公开评价路径把test指标上报NNI，存在测试选择风险。
   它们应在主题四/贯穿维度中继续比较，不另立负处置类别。
7. **主题一处置机制图需要两个边界补充：** 分布级负质量去偏/抵消；模糊关系暂缓参与与渐进纳入。正目标修改需区分联合正质量扩展（GRAPE-pos/PMGCL）、基础实例目标外加逐正匹配（IFL）及证据未完全核实的硬角色重分配意图（FD4GCL/CaliGCL）。

### 主题一覆盖判断
**主题一达到阶段性收束条件，建议转入主题二。** 当前代表性关系来源已覆盖原始属性/结构、当前表示/不确定性、伪簇/PU、模型间差异、局部结构/邻居、群体/社区和预排序模糊边界。主要作用路径已映射到软权、候选排除、分布级负质量去偏、正目标修改/额外匹配、角色重分配及采样/参与日程。未核方法继续保留边界，不以其全文缺失阻塞研究，也不声称文献穷尽。

### 新增产物与仓库更新
新增[主题一关系证据覆盖检查报告](W005_B_S3_2_THEME1_RELATION_SOURCE_COVERAGE_CHECK_2026-11-28.md)。更新主题一第二轮报告，补入分布级负质量去偏和CGDS渐进参与；更新统一学习过程地图、阶段3整合计划、STATE、主题一前两轮报告的下一步入口、方法资产README及本LOG。仅B分支更新，未修改main/W005总分支/E/F/Suitable。

### 下一项
转入B-S3.2主题二“负样本集合如何形成、选择和组织”。优先比较PNS、NegAmplify、AdNGCL v2、PHASES、GraphTP、E2Neg、GRAIL、B²-Sampling、ConCur、CGDS；重点区分候选池容量、active负集合、anchor/key集合、预算/区域/难度、多样性、刷新和课程参与，以及这些变化对分母、共享编码器和最终读出的影响。主题一与主题二交叉调用，但不重复关系估计本身。无训练授权、无正式选题。


---

## 2026-11-28 — W005-B 阶段3.2主题二第一轮：候选集合、active集合与Anchor/Key角色比较

### 本轮目标
按B STATE进入主题二第一轮，比较候选集合如何转化为实际参与的负样本集合，并明确anchor、key和message source之间的角色边界。优先研究PNS、NegAmplify、AdNGCL v2，以E2Neg作为改变anchor集合的边界对照。未启动训练、未提出正式方法候选。

### 实际恢复材料
恢复main AGENTS/RESEARCH_TOPIC/SHARED_METHOD_DEVELOPMENT、W005整体路线、B STATE、阶段3整合计划、统一学习过程地图、主题一三份报告及R2固定报告。直接重读B单篇PNS、NegAmplify、E2Neg；恢复历史整合分支固定提交7943c98e6b2883c64dff2f4187be8ca58832d9aa中的AdNGCL v2完整机制报告；复用历史E2Neg/AdNGCL/NegAmplify参与机制比较。没有把历史摘要当作单篇文档替代；AdNGCL主文档继续保留在其历史归属，不复制或修改其他分支。

### 主要比较结果
1. **PNS：** 所有真实节点均形成局部随机游走query/key并承担anchor；先用关系拟合过滤负候选，再对剩余负集合做DPP联合选择和相似度加权。DPP是集合级选择意图，不等同逐key独立top-k。实际核、距离索引、预算、权重stop-gradient及推理读出仍有缺口；Eq4正分子仍是身份正，拟合S+不等于真实多正参与。
2. **NegAmplify：** 所有节点保留anchor与正对；论文从每个anchor的同/跨视图其他节点候选按E/M/H难度分层，CSS各池使用共同采样比例，数量由全局loss窗口日程控制。作者固定代码只计算跨视图，middle切片、比例增长步长、正分母mask和test-guided选择均有已记录的实现/协议风险，不能把代码当论文忠实实现或复现。
3. **AdNGCL v2：** 所有节点保留anchor；每个anchor固定K=256候选池，same/cross位置各半，按当前相似度分E/I/H；每组active数量由全图共享利用率eta决定。每20 epoch重评，RCR替换positive-like候选，组内周期刷新active身份；HANS门控不是逐节点预算。v2仍为预印本，未取得作者代码/S1，不能混入v1动态步长或旧结果。
4. **E2Neg：** 谱中心集合同时成为anchor与key集合，非中心邻居可只作为消息来源；训练图被重构，非中心节点不一定进入任何训练子图，最终再用完整原图读取所有节点H。它改变anchor集合和消息路径，不是单纯改变某个anchor的负key池。固定源码有谱分解方向和原地增强alias疑点，静态检查未运行。
5. **统一角色认识：** 一个节点未进入anchor i的active负集合，不代表它退出训练；它可能仍作为自己的anchor、其他anchor的key或message source。反之，仅作message source不等于自身输出行直接受到anchor loss。必须分别跟踪候选容量、active负集合、anchor集合、key集合、message source和累计key曝光。

### 重要的跨方法区别
- PNS：一次比较中的集合内部多样性（DPP意图）；
- NegAmplify：每个anchor的难度覆盖；
- AdNGCL：候选池与active预算分离、跨epoch身份刷新；
- E2Neg：全局代表节点选择并缩小anchor/key集合。
这些不能统称为负样本多样性。负样本数量也不等于梯度贡献；active key的直接梯度取决于当前分母softmax份额，key在多个anchor行中的累计作用需逐行统计。NegAmplify数量增长会机械改变loss与归一化；AdNGCL的组均值响应弱化计数影响，但仍受候选身份、正对相似度和重分组变化影响。

### 作者证据与项目边界
复用PNS Table3、NegAmplify v1 Table4、AdNGCL v2 TableIII/IV、E2Neg Table1/4的单篇文档记录；这些均为作者协议下结果，不跨论文排名，不是本项目复现。Suitable W001 R25同预算结果显示简单去重复在该项目设置下不弱于复杂facility/条件quality-DPP，但不是PNS复现，只用于约束“复杂集合算子必然有益”的假设。未运行作者代码或新增实验。

### 新增产物与仓库更新
新增主题二第一轮比较报告：W005_B_S3_2_THEME2_CANDIDATE_ACTIVE_ANCHOR_KEY_COMPARISON_2026-11-28.md。同步更新：
- research/W005_B_STAGE3_LEARNING_PROCESS_MAP_2026-11-28.md：增加主题二第一轮比较地图；
- research/W005_B_STAGE3_INTEGRATION_PLAN_2026-11-28.md：更新主题二进度与下一轮；
- research/STATE.md：当前接续任务改为主题二第二轮；
- research/w005_methods/README.md：增加报告导航；
- 本LOG记录本轮。
仅修改B分支，没有修改main、W005总分支、E/F或Suitable。

### 完成度与质量判断
**本轮完成：** 完成PNS、NegAmplify、AdNGCL v2和E2Neg四种完整学习方式的第一轮比较，明确候选集合、active集合、anchor/key和message-source的差别，并把集合内部多样性、难度覆盖、跨epoch身份刷新、全局代表节点选择分开。
**尚未完成：** 主题二还未比较PHASES渐进mask、CGDS模糊区课程纳入、ConCur动态参与、GraphTP/GRAIL/B²区域或代表性组织；AdNGCL v2代码/S1、PNS DPP核、NegAmplify正式版/源码对应和E2Neg源码疑点仍有边界。
**质量判断：** 本轮已从“采样算法分类”推进到“完整GCL中不同节点角色和集合层次的实际组织”。但不能由此判断哪种方式对冻结节点分类最好；也不能把anchor缩减、key采样和message source缩减混成同一个参与比例。

### 下一项
执行B-S3.2主题二第二轮：优先PHASES、CGDS、ConCur，比较动态参与日程、候选重排、渐进mask/模糊关系纳入；再按原文/实现证据评估GraphTP、GRAIL、B²-Sampling的区域配额、代表节点或集合组织。继续追踪候选身份、active预算、累计key曝光、anchor/key/message-source与实际梯度。完成后再判断主题二是否达到阶段性收束条件。无训练授权、无正式选题。


---

## 2026-11-28 — W005-B 阶段3.2主题二第二轮：动态参与日程、候选刷新与区域/代表性组织

### 本轮目标
按B STATE执行主题二第二轮，比较动态参与日程、候选刷新、渐进mask、区域/代表性组织如何改变每个anchor的active候选、正负集合及实际竞争。未启动训练、未提出正式方法候选。

### 恢复与核查材料
恢复main AGENTS/RESEARCH_TOPIC/SHARED_METHOD_DEVELOPMENT、W005路线、B STATE/阶段3计划/统一地图、主题二第一轮报告。重读B单篇PHASES、CGDS、ConCur、GraphTP、GRAIL、B²-Sampling文档；复用AdNGCL v2、NegAmplify的完整参与比较及历史报告。
外部定向核查：
- PHASES作者预印本可读全文，复核hard-negative排序、K_t/p mask、五种日程、梯度分析和K_max参数讨论；正式期刊全文及作者代码仍未取得。
- CGDS出版社可见全文预览补充了正/负/fuzzy zone、结构/特征关系、预处理排序及课程扩边描述；完整公式/代码/损失未取得。
- ConCur出版社摘要/引言预览确认triplet network接收原图和不同增强视图、easy-to-hard negative memory bank；难度函数/预算/刷新/损失未取得。
- GraphTP出版社预览与单篇文档共同支持原型条件负筛选；GRAIL出版社正式文章预览补充多头anchor-candidate/centroid相似度、伪簇等量hard-negative、WL+feature正采样及balanced loss；B²以KDD官方论文集摘要和作者项目主页核查拓扑距离覆盖与balanced/biased迭代，GCA代码仍未取得。

### 主要比较结果
1. **PHASES——动态退出困难负：** 所有节点继续作为anchor；每轮依据当前表示重排每个anchor的高相似真实负，取前K_t候选并以概率p mask，K_t按预设日程逐渐扩大。它不是逐渐增加active负样本，而是逐步扩大hard-negative屏蔽范围。固定mask/logit时，被mask负直接梯度为0；保留负单项梯度因分母变小可能增大，但负项总梯度质量和正logit吸引梯度幅度均下降。作者对K_max的经验解释把范围与平均每类节点数联系；这不证明实际调参一定使用真实类别数，但项目不能照搬按真实类均值设K_max的启发。
2. **CGDS——正负集合共同纳入：** 出版社预览明确每个anchor的候选按结构/特征关系预排序，划分positive、negative、fuzzy zone；先选少量最有希望的正负候选，再逐步扩展两侧，fuzzy zone缩小，并按easy-to-difficult课程平滑。它与PHASES不同：CGDS同时扩展正负参与，PHASES只在其已核目标中屏蔽部分负项。模糊区是否从所有分母/辅助目标排除、扩边公式、真实标签边界、最终读出仍未核。
3. **ConCur——有序提供负候选：** 出版社预览确认Graph Augmentations与Curriculum Contrastive Training两阶段；triplet network接收原始图和不同增强视图；负样本按easy-to-hard排序存入negative memory bank并顺序提供给统一对比目标。它与NegAmplify同时覆盖E/M/H不同，与AdNGCL固定候选容量/全局组预算/周期刷新也不同。难度函数、bank身份/表示、刷新、pacing、每阶段预算和三路参数共享未核，不能补写为在线每epoch重排。
4. **GraphTP——原型条件候选过滤：** 所有节点仍作anchor；warm-up后聚类当前表示，按候选与anchor原型的相对关系概率决定是否保留为真实负。没有证据表明它按原型区域等量配额或使用原型作为负key；作者指出拓扑增强对整体结果贡献更大，不能把方法收益归给负筛选。
5. **GRAIL——伪簇区域配额与balanced loss：** 出版社预览明确增强视图聚类得伪标签，多头相似度结合anchor-candidate与candidate-centroid关系，从每个非anchor伪簇等量选择hard negatives；另以WL子图结构相似度与特征相似度选多正，并提出balanced contrastive loss以平衡不同负类别梯度。等量抽样不自动保证梯度相等，loss公式和核心选择代码仍缺；Computers公开默认K=10与真实类别数相同，不能认证标签独立调参。
6. **B²-Sampling——代表性覆盖与关系纠正迭代：** KDD官方摘要确认balanced sampling基于拓扑和embedding diversity选择代表负对，biased sampling学习并纠正高风险负pair关系，二者迭代应用。作者主页说明最短路距离用于覆盖局部至全局拓扑多样性，并展示GCA同质图敏感性/收敛分析；可见代码入口是HeCo+B²异构实现，不能据此补写GCA节点级实现或认证其标签/类别数边界。

### 形成的关键区分
- **动态退出**（PHASES）、**动态纳入**（CGDS）、**有序提供**（ConCur）、**原型条件过滤**（GraphTP）、**伪簇区域配额**（GRAIL）、**代表性覆盖+关系纠正迭代**（B²）不是同一种动态负采样。
- PHASES与AdNGCL/NegAmplify的参与数量变化方向相反：前者扩大hard-mask范围，后两者逐步增加active负样本。
- CGDS同时扩展正负集合；PHASES只移除部分负项。
- GRAIL等量区域采样与balanced loss是两个不同环节；B²的拓扑/embedding覆盖也不同于PNS单次DPP集合选择。
- 参与变化会改变正负目标归一化、梯度总量和候选曝光，不能只用负样本数量解释。

### 作者证据与项目边界
PHASES的K_max平均类规模启发存在类别数独立性边界；CGDS/ConCur预览不能认证完整损失和冻结线性协议；GraphTP整体效果主要受拓扑增强影响；GRAIL关键balanced loss代码缺失且K独立性未确认；B²仅有GCA同质图结果展示、缺完整GCA实现。所有作者结果均不是本项目复现，不跨论文排名。

### 新增产物与单篇资产修订
新增[主题二第二轮报告](W005_B_S3_2_THEME2_DYNAMIC_SCHEDULE_REGION_ORGANIZATION_2026-11-28.md)。修订：
- PHASES.md：增加K_max与平均类规模启发的项目适配边界；
- CGDS.md：补充出版社预览中的正负/fuzzy zone与动态扩边；
- ConCur.md：补充原图+增强视图triplet network及有序negative memory bank；
- GRAIL.md：补充多头相似度、伪簇等量hard-negative、WL+feature正采样与balanced loss；
- B2_Sampling.md：补充作者主页关于最短路径局部至全局覆盖、GCA同质图分析及HeCo代码边界。
同步更新统一学习过程地图、阶段3计划、STATE、方法目录README和本LOG。仅修改B分支，没有修改main、W005总分支、E/F或Suitable。

### 完成度与质量判断
**本轮完成：** 主题二第二轮六种动态/区域组织方式比较完成；补充了CGDS、ConCur、GRAIL、B²的可见原文/作者项目证据，修订PHASES参数合规边界。
**尚未完成：** CGDS/ConCur核心损失、GRAIL balanced loss和核心选择实现、B² GCA代码与biased更新规则仍缺；主题二还未比较多个负样本如何共同形成不同竞争要求。
**质量判断：** 本轮从候选池/active集合继续推进到参与日程、正负边界、区域配额与代表性纠正，取得实质差异；但若干论文仍是部分证据，不能用摘要/预览补写精确梯度或项目合规，也不能据此判断冻结分类收益。

### 下一项
执行主题二第三轮：研究多个负样本如何共同形成不同竞争要求。优先回到GRAIL balanced loss、B² balanced/biased迭代、PNS集合内部关系、AdNGCL/NegAmplify多难度组共同分母；区分单一InfoNCE中的多负竞争、区域独立/平衡目标、集合内部相互作用和跨任务比较。关键证据不足则明确保留，不补公式；不启动训练、不正式选题。


---

## 2026-11-28 — W005-B 阶段3.2主题二第三轮：多个负样本在对比损失中的组织与梯度作用

### 用户要求与术语要求
用户要求继续研究，并明确要求GCL术语准确，不把其他领域的描述带入。按B STATE执行主题二第三轮，研究多个负样本如何进入节点级对比损失、是否存在分组独立目标，以及负样本集合选择与损失本身的边界。全程使用anchor、正样本、负样本、负样本集合、相似度、对比损失、分母、梯度和节点表示等GCL术语。

### 恢复与核查材料
恢复main AGENTS/RESEARCH_TOPIC/SHARED_METHOD_DEVELOPMENT、W005总路线、B STATE/阶段3计划/统一地图、主题二前两轮报告。直接恢复PNS、GRAIL、B²-Sampling、NegAmplify单篇方法文档和AdNGCL v2历史完整机制报告；定向核查：
- PNS公开会议稿§3.1–4.4/Algorithm1，重点看DPP定义、§4.3距离式和Eq4；
- NegAmplify arXiv v1 §3.3–3.4/Eq7–15，重点核对E/M/H分池及Eq14对比损失；
- GRAIL出版社正式文章预览与当前可见作者代码文件，核实伪簇等量hard-negative、balanced contrastive loss作者主张和代码缺口；
- B²-Sampling KDD官方论文集摘要、作者主页及ACM作者报告描述，核实balanced/biased sampling与pair关系修订。
未取得GRAIL完整公式、B²完整GCA同质图实现；不以其他领域同名损失或代码替代原论文。

### 本轮最重要的GCL术语澄清
对于常见节点级InfoNCE：
- 每个负样本分别与anchor计算相似度，并作为独立负项进入同一个分母；
- 不同负样本的梯度通过共同分母归一化发生耦合；
- 这不等于损失中存在负样本—负样本相似度项，也不等于负样本之间直接进行对比学习。
因此本轮严格区分负样本集合选择与对比损失本身，不再将“多个负样本共同进入一个分母”描述为“负样本之间相互对比”。

### 主要方法比较结果
1. **PNS：** 作者用DPP从关系过滤后的负集合选择子集，随后各个被选负样本仍分别作为anchor–negative项进入加权InfoNCE。DPP发生在集合选择阶段，不是损失中的负样本—负样本对比项。公开稿文字称用负样本间欧氏距离，但§4.3实际表达式为anchor query与负key距离，合法DPP核/采样实现未核；故不能确认实际核按作者意图编码负样本之间的相似性。
2. **NegAmplify：** 论文Eq14明确把同视图与跨视图负样本都放入同一个对比损失分母。Easy/Medium/Hard是候选池分组，CSS按同一kappa比例从三池选样；没有证据表明三个池对应独立InfoNCE损失、组别权重或组别独立分母。分组影响进入分母的负样本身份和数量。
3. **AdNGCL v2：** Eq16–18中所有当前active负样本以相同形式进入同一anchor的InfoNCE分母；E/I/H分组只用于候选与active数量管理，HANS是调度机制而非额外损失；没有组别独立对比目标或组权。
4. **GRAIL：** 出版社预览明确每个非anchor伪簇等量选hard negatives，并另提出balanced contrastive loss，作者称其平衡不同负类别的梯度贡献。伪簇是聚类伪标签，不是真实类别。等量采样本身不保证梯度贡献相等；出版社预览没有给出完整balanced loss公式，当前作者代码sel_pos.py/sel_neg.py为空，loss.py中cont_loss调用未定义bal_loss。因此只能确认作者提出了损失层梯度平衡主张，不能补写具体分母、组权或独立损失形式，也不能借用其他领域同名损失。
5. **B²-Sampling：** KDD摘要和作者报告描述balanced sampling按拓扑/embedding多样性选代表性负样本对，biased sampling学习并纠正高风险pair的正/负关系标记，二者迭代应用。pair labels应理解为GCL中正/负样本对的关系标记，不应混同节点类别标签。未取得完整GCA同质图代码及损失衔接，不把它描述成负样本之间直接对比。
6. **ConCur/CGDS：** ConCur可见作者预览称按easy-to-hard顺序提供negative memory bank并使用统一对比损失，未见分组独立损失证据；CGDS完整损失与模糊区分母规则未取得，不推断组别目标或梯度。

### 关键机制判断
- 负样本数量相同不代表不同组的梯度贡献相同。共同分母中各负样本的归一化概率取决于其anchor–negative相似度与整个分母；组的logit梯度系数总量不能直接等同共享GNN参数梯度范数。
- 负样本集合选择可以在损失外部考虑多个候选的共同入选概率（PNS DPP意图），但这与在损失内部增加负样本—负样本比较项不同。
- 当前核查的代表方法中，NegAmplify/AdNGCL按难度分组后仍是共同InfoNCE分母；GRAIL是唯一明确提出负伪簇梯度平衡loss的重点案例，但精确公式/实现未核；B²是pair选择和pair关系修订，不是负样本间直接比较。
- 不能仅因某方法按簇/难度分组，就声称其构造了分组独立的对比任务。

### 新增产物与单篇文档修订
新增[主题二第三轮报告](W005_B_S3_2_THEME2_NEGATIVE_SET_OBJECTIVE_INTERACTION_2026-11-28.md)。
修订：
- PNS.md：明确DPP选择与InfoNCE损失的边界、公开稿核索引疑点；
- GRAIL.md：明确伪簇与真实类别区别、balanced loss公式/代码缺口；
- B2_Sampling.md：明确pair labels为正负pair关系标记，不等同节点类别标签；
- NegAmplify.md：明确E/M/H三池共同进入一个InfoNCE分母。
同步更新统一学习过程地图、阶段3整合计划、STATE、方法目录README和本LOG。仅修改B分支，没有修改main、W005总分支、E/F或Suitable。

### 完成度与质量判断
**本轮完成：** 完成主题二第三轮比较，澄清负集合选择、共同InfoNCE分母、分组梯度贡献和pair关系修订的区别；明确没有证据支持把多数分组采样方法描述成负样本之间直接对比。
**尚未完成：** GRAIL balanced loss完整公式/核心代码、B² GCA同质图损失衔接、PNS合法DPP核等仍有证据缺口；这些缺口不阻塞主题二阶段性收束。
**质量判断：** 本轮纠正了“多个负样本共同竞争”可能导致的术语偏差，避免把共享分母归一化耦合误说成负样本—负样本对比。对证据不足的方法明确保留未知，没有用其他领域同名目标补写原论文。主题二前三轮已覆盖候选池/active集合/anchor-key角色、动态参与/区域组织、多个负样本在损失中的使用方式，达到阶段性收束条件。

### 下一项
转入B-S3.2主题三“负样本对象如何构造与组合”。恢复R3及ProGCL-mix、M-Mix、ID-MixGCL、HNGCL、WLGCL、DCGCL单篇方法文档，比较负样本对象是否仍是单个真实节点表示、多个节点是否混合/生成新负对象、原始节点身份及正负关系是否保留、新对象与真实节点负样本如何进入对比损失、对象构造如何影响正样本目标/分母/编码器梯度和最终冻结读出。无训练授权、无正式选题。


---

## 2026-11-28 — W005-B 阶段3.2主题三第一轮：负样本表示的构造方式及其在GCL中的实际角色

### 本轮目标与术语边界
按B STATE进入主题三第一轮，研究混合/生成的节点表示在完整GCL中承担什么角色。用户此前明确要求GCL术语准确，不将其他领域描述直接带入。本轮严格区分：
- 额外负样本表示作为key进入原有对比损失；
- 混合表示本身作为anchor；
- 混合anchor同时改变身份正样本目标；
- 扰动图/特征输入经GNN重新编码形成额外表示；
- 节点—图摘要判别与节点—节点InfoNCE不是同一种对比目标。
不将“使用mixup/生成器”直接等同于“生成额外负样本”。

### 恢复与核查材料
恢复main AGENTS/RESEARCH_TOPIC/SHARED_METHOD_DEVELOPMENT、W005路线、B STATE/阶段3计划/统一地图、R3固定报告、R3后覆盖复核和方法目录。直接读取ProGCL、M-Mix、ID-MixGCL、HNGCL、WLGCL、DCGCL、HiTCo-GCL单篇文档；复用DropMix历史完整机制与作者代码核查。外部定向核对：
- ProGCL：PMLR正式论文及算法2；
- M-Mix：KDD 2022作者可读全文，重点Eq.(2)、Eq.(5)–(10)、Table 7；
- ID-MixGCL：arXiv可读正文、Algorithm 1及Eq.(19)；
- HNGCL：SIAM SDM 2023正式摘要/题录与既有固定作者代码静态核查；
- WLGCL：OpenReview可读匿名稿Eq.(6)–(10)、Algorithm 1；作者主页列TMLR 2026，但未逐项核对最终正式版本；
- HiTCo-GCL：出版社预览摘要/引言与固定ZIP关键代码静态核查；
- DropMix：arXiv摘要与历史完整论文/代码核查报告；
- DCGCL：Neural Networks 2026在线摘要/章节预览，完整公式与作者代码未得。
没有运行作者代码或新增实验。

### 主要方法比较结果
1. **ProGCL-mix：** 依据BMM估计的负样本可靠性与困难度选择跨视图真实负样本，两两混合形成额外负样本表示；原始真实节点负样本、同ID跨视图正样本和anchor均保留，混合表示作为额外负样本key进入同一InfoNCE分母。论文公式与固定作者非分块代码的mix操作不同，不能混为同一实现。
2. **M-Mix：** 论文中多个节点表示按相似度权重混合，每个混合表示作为anchor；同视图其他混合表示和跨视图其他真实节点表示作为负样本，对应中心节点另一视图表示为正样本。它改变anchor表示及同视图负样本表示，不是单纯追加额外负key。固定node代码实际将邻接注意力混合融入局部GCN表示，使用跨视图身份交叉熵，并以混合后的局部表示与扩散表示之和作最终读出；与论文Eq.(9)两类负分区不完全一致。
3. **ID-MixGCL：** 一侧节点表示与对应one-hot身份向量按同一系数混合，形成混合anchor和软身份目标。来源节点i、j成为加权正样本，其他真实节点仍是负样本。身份向量表示无监督节点身份，不是真实类别标签。该方法不生成额外负样本表示，而是改变anchor及正样本目标。
4. **HNGCL：** ADNet系数矩阵与在线节点表示组合为共享生成负样本集合。代码路径中原跨视图同ID正样本和真实节点负样本保留，生成表示额外加入多个anchor的负项；系数没有softmax归一/凸组合约束。主编码器更新时生成表示依赖在线Z1，生成负项梯度可回到编码器表示；ADNet/判别器交替更新。正式全文/独立消融未得，固定代码hard路径和作者实验是否对应未确认。
5. **WLGCL：** 特征相似与WL结构相似都满足的节点扩展为正样本；只满足一侧相似关系的节点形成困难负样本集合。随后以anchor—困难负和困难负—困难负两种方式插值构造额外负样本表示。可读匿名稿Eq.(9)–(10)将扩展正样本、原困难负和插值构造的负样本纳入WL-Contrast目标。固定代码默认topN_pos=None，正样本扩展不启用；原始负掩码保留并追加生成负样本，生成过程no_grad，生成负项对anchor回传但不沿生成路径回传来源key。最终正式稿未逐项核对，且真实类别数参数边界需保留。
6. **HiTCo-GCL：** main代码入口用原图的两次普通增强，并构造随机打乱特征行和随机二值化特征两路额外输入；四路输入均经共享GCN编码。身份正与拓扑筛选邻居正进入正项，其他真实节点负仍在；额外两路表示在选定邻居索引处形成额外负项。它不是向量插值，而是扰动输入后重新编码。随机扰动不自动构成语义反事实；实际损失分母存在非标准归一化风险，论文完整方法/消融和多入口对应关系未核。
7. **DropMix：** 论文方法描述为局部/全局视图难度筛选后部分维度混合；但固定作者代码实际是MVGRL/DGI风格节点表示—图级摘要BCE，摘要作为判别参照，混合后的选中负表示替换原负表示，没有额外保留同批未混合负样本。它是负表示构造邻近先例，不是已核的节点—节点InfoNCE实现。
8. **DCGCL：** 摘要确认双通道生成器扰动邻接矩阵和特征矩阵，并在训练后期动态注入困难负样本；但生成对象具体粒度、进入何种节点级对比损失、是否与原真实节点负共同进入分母、梯度更新路径均未核。只保留部分证据。

### 本轮形成的实质认识
- **额外负样本key**：ProGCL-mix、HNGCL、WLGCL；它们改变负样本表示集合，但保留原anchor和正样本目标，具体生成与梯度路径不同。
- **混合anchor**：M-Mix；混合表示承担anchor角色，并影响同视图负样本表示和最终节点表示读出。
- **混合anchor与身份目标同时变化**：ID-MixGCL；两个来源节点成为加权正样本，不是新增负样本。
- **扰动输入后重新编码**：HiTCo-GCL；额外表示来自扰动特征输入和共享GNN，不等于对已有节点表示做线性混合。
- **节点—图摘要判别**：DropMix代码，不能按节点—节点InfoNCE解释。
- **对象粒度未核**：DCGCL，不能仅凭“dual-channel generator”称其生成节点负样本表示。
“混合负样本”不是一个单一机制；必须检查新表示在GCL中是anchor、正样本还是负样本，原真实节点负样本是否保留、是否共同进入分母、编码器/生成器梯度如何回传及最终冻结读出。

### 新增产物与仓库更新
新增[主题三第一轮比较报告](W005_B_S3_2_THEME3_NEGATIVE_REPRESENTATION_CONSTRUCTION_AND_ROLE_2026-11-28.md)。同步更新统一学习过程地图、阶段3计划、STATE、方法目录README和本LOG。单篇方法文档沿用已有版本，本轮未重复复制或重写；main共享文档尚待同步本轮跨W可复用机制认识。仅B分支更新，没有修改E/F或Suitable。

### 完成度与质量判断
**本轮完成：** 完成主题三第一轮对八个方法/证据入口的角色比较，区分额外负样本key、混合anchor、身份目标调整、扰动输入再编码及节点—图摘要判别。
**尚未完成：** 主题三仍偏向向量混合和已有固定代码；非混合式负样本表示构造、图/特征扰动生成与反事实负样本还需补充。DCGCL全文/代码、HiTCo完整论文与各入口对应、WLGCL最终正式版本、HNGCL完整论文仍有边界。
**质量判断：** 本轮避免了把所有mix/generation方法统称为额外负样本生成，尤其明确M-Mix改变anchor、ID-MixGCL改变正样本目标、DropMix代码使用节点—图摘要BCE。论文/代码差异和未知对象粒度已保留，没有用摘要补写公式。尚不足以收束主题三。

### 下一项
执行B-S3.2主题三第二轮：补充非混合式负样本表示构造、图/特征扰动生成及反事实负样本。优先HiTCo-GCL、DCGCL及CGC/CCGC等尚未充分核实的工作；先确认负样本对象单位（节点表示、节点对、图视图或图级样本），再追踪正负样本集合、对比损失分母、真实节点负样本保留、梯度路径和冻结读出。对只适用于图级任务的工作保留为邻近参考，不计入项目直接方法覆盖。无训练授权、无正式选题。


---

## 2026-11-28 — W005-B 阶段3.2主题三第二轮：非混合式图/特征扰动与生成视图

### 本轮目标
按STATE研究非混合式负样本表示构造与图/特征扰动生成。优先核查HiTCo-GCL、DCGCL、CGC/CCGC，并扩展真正相关的节点级图扰动方法。重点不是“是否用了生成器/反事实名称”，而是确认扰动后对象的单位、节点身份、anchor/正/负角色、真实节点负样本是否保留、对比损失分母、梯度路径及最终冻结读出。

### 本轮恢复与外部证据
恢复main AGENTS/RESEARCH_TOPIC/SHARED_METHOD_DEVELOPMENT、W005路线、B STATE/阶段3计划/统一地图、R3后覆盖复核和HiTCo-GCL、DCGCL、LAD等单篇文档。
新增核查：
- **ArieL**：ACM TKDD 2024论文全文、官方仓库固定commit `e761cb824199967bc66d860928a590df50e5a267` 的node_cls/train.py、model.py、attack.py、eval.py及README。官方代码静态核查，未运行。
- **ACGA**：AAAI-25论文全文；官方仓库固定commit `e9c8ab3046a7be880c706a68de0b1ec7f6a68535` 的ACGA.py、models_ACGA.py、lib.py。代码静态核查，未运行。
- **DNGCL**：Fundamental Research 2025正式全文/DOI；核对三种增强、node discriminator、cosine difference、cross-scale MI、行打乱特征负样本及冻结LR评价。未取得可核实作者代码。
- **CGC**：WWW2023全文及公式；
- **CCGC**：2026 Wiley全文及压缩、图级InfoNCE；
- **BalanceGCL**：AAAI-26全文，核对按伪类别生成K-1图级负图。
未运行代码、未启动训练。

### 主要方法机制与角色
1. **ArieL**：原图两个普通增强视图之外，通过PGD对邻接和特征进行受约束扰动，形成第三个对抗图视图。该视图不是一张整体负图。对anchor i，同节点i的对抗表示是正样本，其他节点j≠i的对抗表示是负key；普通视图其他真实节点仍为负。官方node代码的semi_loss分母明确含同视图非对角和跨视图非对角项；训练中先冻结模型参数优化PGD扰动，再恢复模型参数最小化普通视图及对抗视图的InfoNCE。代码最终用原图编码器表示，detach后进行逻辑回归评价，预训练不读真实标签。限制：每轮随机500节点子图；当前代码移除论文epsilon课程更新；多数默认数据集lamb=0未启用信息正则；评价使用10%训练标签+GridSearchCV，和项目最终统一协议不同。
2. **ACGA论文**：度作为辅助变量，先构造典型正/负关系图，再用C-VGAE生成正/负图。跨图triplet比较原图节点h_i、正图同节点h_i+、负图同节点h_i−；另一个intra-GCL把同度节点作正、不同度节点作负。它有节点级真实负比较，但不是传统同ID正/全其他节点负的标准身份InfoNCE。
3. **ACGA代码差异**：get_ep_data按度中位数产生二值辅助分组；generate_graph_smi_new按特征欧氏距离构造同度最近正关系图和不同度远端负关系图；train_present编码原图/正关系图/负关系图；loss_co用embedding内积矩阵BCE重建正/负关系图；train_rep使用triplet margin、度组内std和关系图重建，未直接实现论文Eq14。最关键的是train_cls使用batch.y真实标签CE并与rep_loss联合更新，因此公开节点分类代码路径不符合本项目纯无监督预训练边界。
4. **DNGCL**：共享GCN编码原图与扰动/重建/生成三种增强视图；L_ND区分原始与增强节点，L_diff约束对应节点embedding距离与特征/结构cosine dissimilarity幅度关系，L_cl是节点—图级cross-scale MI。MI负样本通过特征矩阵逐行shuffle产生。它不是传统节点—节点身份负样本学习。生成式增强使用AutoGCL训练模型，AutoGCL训练包含下游任务分类器，标签来源需核；故作为视图差异/多任务邻近参考，不计直接负样本覆盖。
5. **CGC/CCGC/BalanceGCL**：三者均为图级GCL，生成的负样本是整图embedding。CGC以结构扰动图和特征mask图作为图级负key；CCGC先用特征重建和层间teacher-free蒸馏压缩特征，再生成图级负图；BalanceGCL按预训练分类器伪标签及类别数K为每图生成K−1个目标类别负图。它们不属于单图节点级负样本，不能按论文数计入B方向直接覆盖。CGC/CCGC类别预测器的真实标签/类别数边界未认证；BalanceGCL显式依赖K。
6. **HiTCo-GCL**：既有固定代码显示打乱/二值化特征输入经共享GNN形成额外节点表示，在选定邻居索引处作为额外负项；原真实节点负样本保留，但损失分母处理存在非标准风险。随机扰动不自动等于语义反事实。
7. **DCGCL**：仍只有正式摘要/章节预览。双通道生成器扰动邻接和特征，训练后期动态注入困难负样本；对象粒度、是否节点级、是否与原真实节点负共同进入分母、梯度路径仍未知。
8. **LAD/AD-RGCL/DAENS**：复用已有部分证据作为下一轮补核入口，不在本轮将摘要线索升级为完整方法。

### 关键研究结论
- **对抗视图不等于负图**：ArieL的对抗视图中，同节点对应表示仍是正样本，其他节点表示是负key。它同时改变正/负节点表示，保留真实节点负样本。
- **负生成图中的同一节点不等于真实节点负池**：ACGA的跨图triplet负对象是负生成图中同一节点的表示；它的intra-GCL才用不同度真实节点作为负。
- **原始/增强节点判别不等于身份InfoNCE**：DNGCL的node discriminator与difference loss是视图差异学习；其MI负来自行打乱特征。
- **图级负图不等于节点级负样本**：CGC/CCGC/BalanceGCL都在图级embedding上对比；不计入项目节点级方法覆盖。
- **“生成负样本”必须说明对象单位**：是整图、同一节点在另一图视图中的对应表示、其他节点在扰动视图中的key，还是由扰动输入形成的额外节点表示；名称不能替代损失分析。

### 新增方法文档与仓库更新
新增：
- `w005_methods/ArieL.md`
- `w005_methods/ACGA.md`
- `w005_methods/DNGCL.md`
- `w005_methods/CGC.md`
- `w005_methods/CCGC.md`
- `w005_methods/BalanceGCL.md`

新增[主题三第二轮比较报告](W005_B_S3_2_THEME3_NONMIXED_GRAPH_PERTURBATION_AND_GENERATED_VIEW_COMPARISON_2026-11-28.md)。
同步更新：统一学习过程地图、阶段3整合计划、STATE、方法目录README、main SHARED_METHOD_DEVELOPMENT.md和本LOG。B分支新增6份方法文档；README资产入口计数由67更新为73（本分支63份、共享10份）。main共享文档新增ArieL/ACGA等跨W可复用机制与术语边界。没有修改E/F、W005总分支或Suitable。

### 完成度与质量判断
**本轮完成：** 对ArieL、ACGA、DNGCL及CGC/CCGC/BalanceGCL完成定向机制研究；与HiTCo/DCGCL/LAD已有证据统一比较。
**质量增量：** 发现ArieL是项目适配较好的直接节点级对抗视图方法；纠正了将对抗视图直接称作负图的潜在误读；确认ACGA论文与公开代码存在目标和标签使用差异；确认CGC/CCGC/BalanceGCL是图级负图方法，不计节点级覆盖。
**未完成：** DCGCL完整公式/代码未得；HiTCo损失分母仍有问题；ACGA公开代码不合规；LAD/AD-RGCL/DAENS仍有待核证据；非混合式节点负样本构造尚未穷尽。主题三不收束。
**质量判断：** 本轮避免把所有扰动生成都归为“负样本生成”，并明确正样本视图、负向图视图、节点级负key、跨尺度MI和图级负图之间的差别。没有用摘要补写DCGCL，也没有把图级方法计入节点级覆盖。

### 下一项
进入主题三第三轮：围绕“非混合式节点级负对象如何形成并进入传统节点级负样本学习”做定向覆盖补充。优先复用ArieL、HiTCo、ACGA、LAD、AD-RGCL、DAENS、DCGCL现有证据；不再广泛搜索图级counterfactual负图。检查生成对象身份、正负角色、真实节点负样本是否保留、是否共同进入节点级InfoNCE分母、梯度路径和最终冻结读出。无训练授权、无正式选题。


---

## 2026-11-28 — W005-B 阶段3.2主题三第三轮：节点级负对象的身份与实际参与

### 本轮目标
按B STATE执行主题三第三轮，重点确认节点级负对象是否对应真实节点身份、来自哪个视图、对anchor承担何种正负角色、是否保留原真实节点负池、是否进入同一InfoNCE分母，以及最终冻结读出。重点复用ArieL、HiTCo-GCL、ACGA已有核查，定向补充LAD、AD-RGCL、DAENS、DCGCL。

### 恢复与核查材料
恢复main AGENTS/RESEARCH_TOPIC/SHARED_METHOD_DEVELOPMENT、W005路线、B STATE/阶段3计划/统一地图、主题三前两轮报告、R1–R16关联报告及方法目录。
外部核查正式论文/页面：
- DAENS：Computers & Electrical Engineering 2024出版社全文可见页及作者[官方代码](https://github.com/mhadnanali/DAENS)。固定main代码树SHA `4db4d71efe3485818bf2e88c31ccec3f1645b35b`，静态读取DAENS.py、HyperParameters.py、README。未运行。
- LAD：Neurocomputing 2026正式摘要、引言和方法章节入口；出版社全文页面受限，未取得公式和作者代码。
- AD-RGCL：Expert Systems with Applications 2025正式摘要、引言和方法章节入口；作者仓库只有README占位，未取得可核训练源码。
- DCGCL：Neural Networks 2026 online正式摘要、引言和章节预览；未取得完整公式和作者代码。
- 复用ArieL、HiTCo-GCL、ACGA固定单篇文档与第二轮比较报告，不重复从头核查。未运行任何作者代码或训练。

### 主要发现

1. **DAENS：跨视图真实节点负样本，不生成额外负key。**
   - 官方代码`Encoder.forward`输出原图z和两增强视图z1,z2；训练函数只将z1,z2投影为h1,h2，计算两个方向的InfoNCE。
   - `getMasks`将同节点跨视图对角线设为正，其他节点非对角线设为负；`InfoNCE.compute`只计算anchor与另一视图sample的相似度，因此实际分母只含跨视图项。
   - 原图z不进入预训练对比损失；它用于最终节点表示读出。没有额外生成负样本key。
   - 代码虽实例化DualBranchContrast，实际train函数直接调用getMasks/InfoNCE；intraview_negs配置未进入该训练路径。
   - `ImportanceFeatures`先以固定随机种子打乱特征维度、随机选择部分维度，再对选中节点—特征位置逐元素mask；不是学习到的feature importance。
   - 最终使用原图GNN输出z，detach后训练逻辑回归。但每次test评估重新随机生成10%训练/10%验证/80%测试划分，主训练循环按跨预训练epoch的test micro-F1更新最高结果。因此测试指标参与最佳预训练epoch结果选择，且评估划分不固定，不符合项目测试隔离协议。
   - 作者论文报告只使用inter-view negatives在八个基准上有最高5.84%分类准确率提升；这是作者结果，不是本项目复现。

2. **LAD：局部样本用于视图生成和潜在假负处理。**
   - 正式摘要/引言确认每个anchor的local samples来自特征kNN与一阶结构邻居；
   - 使用MLE拟合每个节点对应的局部分布，并从分布采样生成新视图；
   - 将用于生成局部样本的真实节点视为对应anchor的潜在false negatives，在对比目标中施加weighted penalties。
   - 不能据此推断局部节点一定从InfoNCE分母删除或转为正样本；权重具体乘在哪个负项、是否改变归一化、真实节点负池是否完整保留、生成对象单位及梯度路径未核。没有作者代码。

3. **AD-RGCL：对抗视图非对称处理与负分布去偏联合。**
   - 正式摘要/引言确认作者认为对抗增强可能改变节点身份；
   - 通过asymmetric contrastive function降低对抗视图的学习影响；
   - 估计负样本节点分布、减轻潜在假负负向作用，并提高真正负样本的对比权重；
   - 作者还描述靠近负样本集合的对抗节点作为困难负对象，并给予更大权重。
   - 公式、权重归一化、对抗节点正负角色、真实负池、分母、梯度和冻结读出未核。作者代码仓库仅README占位。不能简单称为ArieL非对称版或ProGCL去偏版。

4. **DCGCL：后期动态注入生成困难负对象，但节点粒度未确认。**
   - 正式摘要/引言说明双通道生成器对邻接矩阵与节点特征矩阵进行可控扰动，作者进一步描述对节点特征或图结构施加扰动；
   - 通过分布差异最大化与节点概率分布一致性约束区分原始/扰动对象；
   - 两阶段训练在后期动态注入生成困难负样本；
   - 仍不能确认生成的是整图视图、逐节点扰动表示、节点对还是扰动图编码后的节点表示；同一节点身份在生成对象中的正负角色、原真实节点负池是否保留、是否共同进入同一InfoNCE分母及生成器梯度路径均未知。

5. **与既有方法的角色边界：**
   - ArieL：对抗视图同节点为正、其他节点为负key，保留普通视图和对抗视图真实节点负样本。
   - HiTCo-GCL：原真实节点负池保留，并追加在选定邻居索引处抽取的扰动视图节点表示；行置换使特征来源身份与原图索引不对应；分母存在非标准归一化风险。
   - ACGA论文：负生成图中同一节点表示承担跨图triplet负角色；另有按度辅助关系的真实节点负比较。公开节点分类代码使用真实标签且未直接实现论文intra-GCL目标。

### 本轮最重要的GCL区分
- **负key来源改变**：DAENS只用跨视图其他真实节点负项，省略同视图负项；不是额外生成负对象。
- **负向作用改变**：LAD/AD-RGCL目前支持局部假负或负分布加权的作者主张，不能在公式缺失时推断删项/转正/分母重构。
- **对抗视图正负角色并存**：ArieL对anchor i而言，对抗视图i为正、对抗视图j≠i为负；不是整张对抗图都作为负样本。
- **额外扰动节点key**：HiTCo-GCL固定代码把扰动输入经GNN编码后，在指定邻居索引处取出表示作为额外负项。
- **生成负对象后期注入**：DCGCL的动态机制已知，但节点级对象身份及与真实负池的分母关系未知。
- **跨图同节点triplet负**：ACGA的负生成图中同一节点表示不是传统其他真实节点负池。

### 新增/修订文档与仓库更新
新增：
- `research/w005_methods/DAENS.md`（完整机制和作者代码审查）；
- [主题三第三轮比较报告](W005_B_S3_2_THEME3_NODE_NEGATIVE_OBJECT_IDENTITY_AND_PARTICIPATION_2026-11-28.md)。

修订：
- `LAD.md`：补充局部样本与假负权重的耦合，并明确损失/分母未知；
- `AD_RGCL.md`：补充非对称视图和负分布去偏的相互作用，明确对象角色未知；
- `DCGCL.md`：补充节点特征/图结构扰动的出版社引言证据，明确生成对象粒度未知；
- 原`w005_gcl_method_leads/DAENS.md`改为指向专篇，避免同论文重复主文档；
- 更新方法目录README、统一学习过程地图、阶段3整合计划、STATE和本LOG。
- main `SHARED_METHOD_DEVELOPMENT.md`新增DAENS/LAD/AD-RGCL/DCGCL可跨W复用的机制边界。
DAENS原来已在lead目录计入研究资产，本轮只是建立符合单篇方法规范的专篇并将旧入口改为指针，不重复计作新论文。仅修改B分支和main共享研究基础，没有修改E/F或Suitable。

### 完成度与质量判断
**本轮完成：** 完成DAENS作者训练代码静态核查，并定向补充LAD、AD-RGCL、DCGCL的正式可见证据；统一比较七种方法的负对象身份、视图来源、正负角色、分母及读出边界。
**质量增量：** 明确DAENS是跨视图真实节点负样本而非新负key生成；识别其官方评价协议的test选择问题；将LAD/AD-RGCL的负样本权重机制与对象生成严格区分；保留DCGCL对象粒度未知。
**尚未完成：** LAD/AD-RGCL/DCGCL完整公式/实现仍缺；HiTCo分母风险未修；DAENS作者评价协议不合项目要求。主题三已形成三轮知识，但不能仅凭已研究的指定方法认定覆盖充分。

### 下一项
先执行主题三**定向覆盖检查**：检查B分支方法目录、R1–R16及相关历史报告，找出是否还有真正改变节点级负对象身份、来源视图、表示形成或损失参与的高价值成熟方法尚未进入比较。区分完整直接机制、部分证据直接相关、图级/跨任务邻近及不适配方法。只补机制真正不同且证据可得的入口；不重复阅读已核方法或泛搜图级负图。若没有新的高价值完整直接机制，则主题三在保留LAD/AD-RGCL/DCGCL等证据缺口的前提下阶段性收束，转入主题四“多个比较目标如何共同影响节点表示”。不定稿方法、不启动训练。


---

## 2026-11-28 — W005-B 阶段3.2主题三定向覆盖检查：补入GROC与SP-AGCL并阶段性收束

### 检查目标与材料
按STATE对B分支方法目录、R1–R16关联报告、主题三前三轮报告进行针对性覆盖检查。重点检查是否仍有未纳入、且确实改变节点级负对象身份/来源视图/表示形成/损失参与的成熟GCL方法。没有以研究资产数量作为充分性依据。

### 本轮新增核查
1. **GROC — Towards Robust Graph Contrastive Learning**，arXiv:2102.13085v1。核对论文全文、Algorithm 1、Eq.(1)和节点分类评价段。GROC先随机mask特征，再根据对比损失梯度删除/添加边。对anchor节点，同一节点在两个视图中的表示为正，其他节点在同视图与跨视图中的表示为负。插入边不是负样本对象；GROC改变图视图与节点表示，但不改变节点身份正负规则。论文为早期preliminary工作，无作者代码已核。
2. **SP-AGCL — Similarity-Preserving Adversarial Graph Contrastive Learning**，KDD2023。核对arXiv全文Eq.(1)–(6)、固定官方代码树SHA `e829366bfaec5306ab7b436d5c2d6feba194e47b` 的README、main.py、models/SPAGCL_node.py、embedder.py、utils/transforms.py。
   - 普通两个增强视图之外，增加原始特征kNN相似性保持视图和对抗视图；
   - 总目标包含普通视图对比、普通视图—对抗视图对比、普通视图—kNN视图对比；
   - 每个视图对比目标均按节点身份定义正负：同节点为正，同视图/跨视图其他节点为负；
   - kNN邻居没有被直接转成正样本；kNN图改变消息传递与节点表示；
   - 对抗视图通过梯度选择边添加/删除和特征mask；
   - 代码最终使用原图online encoder表示；验证准确率选择检查点，测试用于评价。
未运行代码或训练。

### 本轮覆盖判断
主题三此前已覆盖ProGCL-mix、M-Mix、ID-MixGCL、HNGCL、WLGCL、HiTCo-GCL、DropMix、ArieL、ACGA、DNGCL、LAD、AD-RGCL、DCGCL、DAENS及图级CGC/CCGC/BalanceGCL。本轮补入GROC与SP-AGCL后，节点级负对象的身份/来源/角色类别已覆盖：
- 跨视图真实节点负样本（DAENS）；
- 对抗/生成视图中同节点为正、其他节点为负（GROC、ArieL、SP-AGCL；ACGA跨图triplet角色不同）；
- 额外扰动视图节点表示作为负项（HiTCo-GCL）；
- 混合/生成额外负key（ProGCL-mix、HNGCL、WLGCL）；
- 局部潜在假负/真实负权重（LAD、AD-RGCL，部分证据）；
- 训练后期生成负对象注入（DCGCL，粒度未知）。
图级方法不计入节点级覆盖。LAD/AD-RGCL/DCGCL/HiTCo/ACGA/DAENS证据缺口保留，不补写未知公式。

### 跨主题发现
NeurIPS2023 **GraphACL: Simple and Asymmetric Graph Contrastive Learning without Augmentations**（Teng Xiao et al.）是节点级方法，非增强式邻居预测目标与uniformity负样本约束共同训练；它与TKDD2024图级GraphACL（对抗生成图级负样本库）不同。前者更适合主题四研究多种比较目标共同影响节点表示，不计作主题三负对象生成方法。AFANS同为图级负样本生成，排除节点级覆盖。

### 新增方法文档与仓库更新
新增：
- `research/w005_methods/GROC.md`
- `research/w005_methods/SP_AGCL.md`
- [主题三定向覆盖检查报告](W005_B_S3_2_THEME3_TARGETED_COVERAGE_CHECK_2026-11-28.md)

同步更新方法目录README、统一学习过程地图、阶段3整合计划、STATE和本LOG。新增两个独立研究资产，资产入口从73更新为75（本分支65、共享10）。main `SHARED_METHOD_DEVELOPMENT.md`将补入GROC/SP-AGCL和GraphACL主题四边界。仅B分支和main共享研究基础更新，没有修改E/F或Suitable。

### 阶段判断
**主题三达到阶段性收束条件。** 目前已覆盖主要节点级负对象身份、来源视图、正负角色、额外负项、负样本权重及动态注入方式。LAD/AD-RGCL/DCGCL/HiTCo/ACGA/DAENS的具体公式或实现缺口继续标记为部分证据，不伪装成已解决，但也不再以缺少完整代码为由阻塞后续主题。图级负样本方法保留为邻近参考，不计节点级覆盖。

### 下一项
转入主题四第一轮：不同比较目标如何共同影响节点表示。重点恢复NeurIPS2023 GraphACL、DNGCL、gCooL、GraphECL、RELGCL、HCHSM、LCN，以及SP-AGCL/ArieL完整训练方式，分析各目标的anchor/正/负对象、共享节点表示/投影头/编码器、梯度如何共同作用及最终冻结读出。不将多项loss并列称作“协同”，必须说明实际共享对象与梯度路径。无训练授权、无正式选题。


---

## 2026-11-28 — W005-B 阶段3.2主题四第一轮：多个比较目标如何共同影响节点表示

### 本轮目标
主题三阶段性收束后，转入主题四。研究重点从“负对象如何构造/参与”转为“不同比较目标如何共享节点表示、编码器、投影头与梯度”，避免把多个loss机械称为多任务协同。

### 恢复与核查材料
恢复main共同指导、W005路线、B STATE/阶段3计划/统一地图、B R16不同负样本比较任务协同报告、W005 R4 gCooL/GraphECL完整方法与代码核查、DNGCL/HCHSM/LCN/RELGCL/ArieL/SP-AGCL单篇文档。
新增核查：
- **GraphACL (NeurIPS 2023)**：正式论文Eq.(3)–(5)、Appendix A.1及作者官方同配图代码homo/main.py、model.py、utils.py。固定代码树SHA `c3aa4b2ba8b901c630140c7ab689a8cb4a693457`，未运行。
- **gCooL (WWW 2022)**：沿用W005 R4已核论文§2、§3.1–3.3、§4、Appendix及固定作者代码@85c2151d，整理为单篇方法文档，不重复运行或重核。
未运行作者代码或训练。

### 主要方法机制与梯度路径

1. **GraphACL（NeurIPS 2023）**：
   - 无图增强；online encoder得到中心节点表示，predictor生成预测表示，EMA target encoder给一跳邻居提供正目标；
   - online encoder的全体节点表示作为uniformity负样本；
   - 作者最终Eq.(5)把邻居预测正项与online节点均匀性负项整合在同一个分母中，并非两个独立InfoNCE简单相加；
   - target encoder不接收梯度、由EMA更新；online encoder和predictor更新；
   - 官方代码负相似度矩阵对全体节点求和，包含对角线自相似项；
   - 最终读online encoder原图节点表示，标签只用于下游LogReg。
   - 核心任务是邻居表示预测，因此不符合用户“不以预测任务为主方向”的偏好，只作为多比较目标邻近参照，不作直接候选。

2. **gCooL（WWW 2022）**：
   - 论文三目标：节点实例InfoNCE、DeCA社区分配、节点—社区对比；
   - 论文使用时间权重逐步从社区分配转向节点—社区比较，节点身份对比始终保留；
   - 固定代码DeCA使用detach的节点表示，主要更新社区中心/分配结构，不直接更新GCN；节点对比和节点—社区对比更新GCN/投影头；
   - 实际community contrast使用argmax成员均值并detach，而不是直接使用可学习中心；
   - 最终读原图GCN输出；
   - 真实类别数附近设K的论文/配置边界不符合项目预训练约束，代码的实际任务日程和论文Eq.(17)也不同。
   - 作者Table7支持node/community完整配方优于部分消融，但不是项目复现或普适互补证明。

3. **GraphECL（ICML 2024）**：
   - GNN结构表示与MLP属性表示共同参与一个广义对比目标；
   - GNN内部与跨模型真实节点负比较分区在一个目标内共同归一，不是两个独立loss；
   - GNN与MLP两路共同更新，最终冻结读出仅MLP；
   - 论文与固定代码的分母索引/方向存在差异，不能混写。

4. **LCN（2026）**：
   - 基础层间节点InfoNCE之外，固定作者代码还有输入属性—浅层表示辅助InfoNCE；
   - 两项共享浅层表示和decoder，深层主要接收层间目标，输入变换分支只接收辅助目标；
   - 最终读原图深层GCN表示；
   - 基础LCN与Wide LCN分开，不能把增强分支算作基础方法必要组成。

5. **DNGCL**：
   - 原始/增强节点判别、同节点差异幅度约束、节点—图级MI三个目标共享GCN；
   - MI负来自特征行打乱，非传统真实节点负池；生成式增强的AutoGCL训练来源有标签边界。
   - 作为多目标协同参考，不是直接满足传统负样本约束的方法。

6. **HCHSM**：
   - 节点—图、节点—子图、节点—节点三个BCE判别任务共享两路独立GCN输出；
   - 后两级使用嵌套困难节点子集，比例按训练进度下降；
   - 负样本是corrupted views，不是传统真实节点InfoNCE。

7. **ArieL / SP-AGCL**：
   - 多个视图配对分别调用同一种节点级InfoNCE，多个损失项共享编码器/投影头，梯度在共享参数上累积；
   - ArieL另有信息正则，PGD攻击阶段冻结模型参数，正常训练阶段再更新编码器；
   - 它们是同一对比目标在多个视图配对中的重复使用，不是多种不同类型的比较目标。

8. **RELGCL / SUGRL / C2F / NCLA**：
   - RELGCL的Pair/List是替代目标，不是两个loss同时优化；
   - SUGRL同一真实负集合承担结构正triplet、邻居正triplet和负距离上界等多种要求；
   - C2F让同一负集合参与粗/细关系目标，但公式Eq.12方向与代码边界仍需谨慎；
   - NCLA多头正关系改变邻居的正负角色，不能等同保留原身份负分母后简单加任务。
   这些机制沿用B R16，不重复建立同论文文档。

### 本轮形成的实质认识
- 多目标协同至少分为：独立目标共享节点表示、多个负比较分区整合进同一目标、同一对比目标在多视图配对中重复使用、同一负集合接受不同参照要求、以及不同目标通过stop-gradient/EMA/离散分配更新不同参数。
- 共享编码器不意味着每个任务都直接更新同一节点表示。gCooL的DeCA主要更新中心；GraphACL的target encoder只做EMA；LCN两项对比对浅/深层的梯度覆盖不对称。
- GraphECL的不同负分区共同进入一个目标，和gCooL多个独立目标相加，是不同的梯度归一化机制。
- ArieL/SP-AGCL多个view-pair losses使用相同InfoNCE目标，不能仅凭loss数量称为多种学习任务。
- GraphACL核心是邻居预测，按用户偏好仅作为邻近参考，不作为项目主方向。

### 新增产物与仓库更新
新增：
- `research/w005_methods/GraphACL_NeurIPS2023.md`
- `research/w005_methods/gCooL.md`
- [主题四第一轮比较报告](W005_B_S3_2_THEME4_MULTI_OBJECTIVES_AND_SHARED_NODE_REPRESENTATIONS_2026-11-28.md)

同步更新方法目录README、统一学习过程地图、阶段3计划、STATE和本LOG；main `SHARED_METHOD_DEVELOPMENT.md`新增跨W可复用的目标/梯度边界。新增两个独立研究资产，入口数由75更新为77（本分支67、共享10）。仅B分支和main共享研究基础更新，没有修改E/F或Suitable。

### 完成度与质量判断
**本轮完成：** 建立主题四第一版多比较目标地图，重点核查GraphACL/gCooL，并恢复GraphECL、LCN、DNGCL、HCHSM、RELGCL、ArieL、SP-AGCL及R16既有比较。
**质量增量：** 把多loss数量与真实梯度协同区分；明确不同目标的共享表示、分母结构、停止梯度和最终读出；识别GraphACL预测目标的项目适配边界。
**尚未完成：** 主题四仍需深入比较梯度相互作用、同一节点跨任务角色变化、共同/独立分母和最终冻结读出；不作最终综合。

### 下一项
主题四第二轮：优先对第一轮方法做横向机制核查，不扩展大量论文。重点比较GraphECL/GraphACL共同目标分母，gCooL/LCN/DNGCL/HCHSM多个目标的梯度更新范围，ArieL/SP-AGCL视图损失梯度累积，以及RELGCL/NCLA/SUGRL/C2F的节点角色变化。输出目标—表示—梯度作用矩阵，区分论文事实、代码事实、作者实验支持和本轮分析。无训练授权、无正式选题。


---

## 2026-11-28 — W005-B 阶段3.2主题四第二轮：比较目标之间的梯度相互作用与节点角色变化

### 本轮目标
按主题四第一轮计划，继续核查不同目标如何共享节点表示、编码器、投影头和梯度。重点区分共同分母中的比较项与独立loss相加，追踪stop-gradient/EMA/离散分配，以及最终冻结读出是否包含目标实际更新的表示。

### 恢复材料
恢复主题四第一轮报告、GraphACL/gCooL/GraphECL/LCN/DNGCL/HCHSM/RELGCL/ArieL/SP-AGCL单篇文档及B-R16中的SUGRL/C2F/NCLA研究。定向重新读取SUGRL、C2F、NCLA单篇文档，核对负样本在多种比较要求中的角色。未运行代码或训练。

### 主要梯度机制结论

1. **GraphECL：共同分母中的多负比较分区。** GNN内部负比较和跨模型负比较共同进入一个广义对比目标，两个分区的归一化概率彼此耦合。GNN与MLP两路都更新，但最终读出只使用MLP。
2. **GraphACL：邻居预测正项与online uniformity负项共同归一。** 邻居正目标来自EMA target encoder，不接收梯度；online encoder的全体节点表示进入均匀性负项，online encoder与predictor更新。它是邻居预测任务，不作为项目主方向。
3. **gCooL：三项loss的梯度路径不对称。** L_node与L_com更新GCN/投影头；DeCA输入为detach节点表示，主要更新社区中心/分配结构，不直接更新GCN。community contrast使用detach社区均值，但节点anchor仍可微。
4. **LCN：两项独立InfoNCE共享浅层表示。** 层间对比更新浅层与深层；输入—浅层辅助对比更新输入变换分支和浅层。两项分母独立，梯度在共享浅层与decoder处累加；最终读深层GCN。
5. **DNGCL：节点判别、差异约束、节点—图级MI为独立加权目标。** 三类目标共享GCN，但实际代码未得；MI负来自特征行打乱，不是传统真实节点负池。
6. **HCHSM：三个独立BCE层次目标。** 节点—图、节点—子图、节点—节点任务共同更新两路独立GCN；后两级使用嵌套困难节点子集；负对象是corrupted views。
7. **ArieL/SP-AGCL：同一InfoNCE在多个视图配对中重复。** 每个视图配对各自有独立分母，多个损失共享编码器/投影头，梯度在共享参数处累加；不是多个不同类型的比较目标。
8. **SUGRL：同一随机真实负集合承担多个triplet距离要求。** 两个下界分别相对结构正和邻居正；上界限制负距不要过大，且代码上界对结构正距离stop-gradient。负样本并非来自不同互补池。
9. **C2F：同一批真实负节点参与粗/细目标分布。** coarse目标给负列0质量，fine目标由原图相似度形成关系分布，负候选可能获得非零目标质量；两者组合为同一相似度矩阵上的联合目标。Eq.(12)方向和作者实现仍有歧义。
10. **RELGCL/NCLA：节点角色变化。** RELGCL Pair/List是替代目标，不同时优化；NCLA将邻居节点转为正关系、非邻居作为负，改变了原身份负分母中的角色。

### 关键机制判断
- **共同分母 vs 独立loss**：共同分母中的比较项相互改变softmax归一化概率；独立loss各自归一化，最后在共享参数处相加梯度。两者不是同一机制。
- **参数共享 vs 梯度共享**：即使多个目标共享一个模型，也可能因detach/EMA/不同分支而不更新同一参数。gCooL DeCA与GraphACL target encoder是明确例子。
- **最终读出边界**：GraphECL读MLP、LCN读深层GCN、gCooL读原图GCN、ArieL/SP-AGCL读原图online encoder；辅助分支或投影头的训练效果不能直接当作最终冻结表示收益。
- **同一负样本多要求**：SUGRL/C2F说明一个真实负样本集合可被多个不同参照要求约束，不等于构造多个负池或增加负样本数量。
- **目标冲突尚不能仅凭公式断言**：只有在实际共享节点表示/参数、目标方向和作者消融都可核时，才讨论互补/冲突；本轮未做梯度实测。

### 新增产物与仓库更新
新增[主题四第二轮报告](W005_B_S3_2_THEME4_GRADIENT_INTERACTIONS_AND_NODE_ROLE_CHANGES_2026-11-28.md)。
同步更新：统一学习过程地图、阶段3计划、STATE、方法目录README和本LOG；main `SHARED_METHOD_DEVELOPMENT.md`补充共同分母/独立loss、stop-gradient/EMA和读出边界。未新增研究资产，未修改E/F或Suitable。

### 完成度与质量判断
**本轮完成：** 形成目标—表示—梯度作用矩阵，明确共同分母耦合、独立loss梯度累加、EMA/stop-gradient、共享参数、节点角色变化及最终冻结读出。
**质量增量：** 纠正“多loss就是多任务协同”的粗略理解；说明gCooL、GraphACL、LCN中部分目标不直接更新最终节点编码器；区分GraphECL/GraphACL共同分母与ArieL/SP-AGCL多个独立InfoNCE分母；明确SUGRL/C2F是同一负集合多参照而非多个负池。
**尚未完成：** 目标之间是否互补/冲突、训练日程的作者消融支持、最终冻结分类的稳定收益仍需进一步检查。不能由loss下降或单个数据集消融推出普遍互补。

### 下一项
主题四第三轮：检查作者消融、目标互补/冲突、训练日程与最终冻结读出之间的联系。优先使用已核论文的消融表、附录、固定代码及R1–R16历史结果；只对影响判断的缺口定向补核，不泛搜新论文。形成“目标—作者消融—代码梯度路径—最终读出—项目适配”证据矩阵。不提出新方法、不启动实验。


---

## 2026-11-28 — W005-B 阶段3.2主题四第三轮：作者消融、训练日程与最终冻结读出

### 本轮目标
按主题四第二轮结论，进一步核查作者消融是否支持目标互补、训练日程如何改变目标实际作用、哪些目标真正更新最终冻结读出。区分作者实验、代码事实和本轮分析；不把loss下降或单个数据集消融提升当作普遍协同证据。

### 主要作者消融证据
1. **gCooL Table 7（WikiCS）**：指数余弦设置仅node 75.09、仅community 65.78、node+community 77.29、完整模型78.74；RBF设置仅node 75.71、仅community 63.48、node+community 77.47、完整模型78.74。作者结果支持节点实例与社区比较共同使用优于单项；但固定代码DeCA用detach节点表示，主要更新社区中心，node/community contrast才直接更新编码器。
2. **GraphECL Table 4（Flickr）**：完整目标48.49，移除cross-model负分区42.34，移除GNN内部负分区42.34，两类分区都移除40.25。作者结果支持两个负比较分区都提供增量；机制上它们进入一个广义分母，不是独立loss相加。最终读出MLP。
3. **LCN**：作者消融/结果显示完整LCN在四个数据集中的三个优于单项版本，PubMed是例外；输入—浅层辅助目标并非普遍收益。固定代码辅助项系数0.01，更新输入变换、浅层编码和共享decoder，不直接使用深层表示；最终读深层GCN。
4. **SUGRL**：作者消融支持结构正、邻居正和负距离上界的组合。固定代码上界项对结构正距离stop-gradient；多个hinge约束共享同一随机真实负集合。由距离区间可推导潜在不相容情况，但这不是作者测得的梯度冲突。
5. **C2F**：作者表格支持coarse/fine目标组合在多个数据集上优于单项设置，但不同数据集增益不同；Eq.(12)目标/预测分布方向和代码未核，不能断言具体梯度方向。
6. **NCLA**：作者消融支持多头邻居正关系组合；但邻居由潜在负转正，改变了原始身份负关系，不是保留全部传统负分母后增加任务。

### 其他方法的作者证据与边界
- **DNGCL**：作者消融报告node discriminator、difference loss、cross-scale contrastive均有贡献；无可核作者代码，生成式增强AutoGCL标签来源需注意。
- **HCHSM**：作者实验支持多层次判别组合，但负对象主要是corrupted views，不是传统真实节点InfoNCE。
- **ArieL**：作者报告对抗视图提高鲁棒性；信息正则作用依赖数据集，主要在Coauthor-CS等设置更有价值。固定代码移除课程更新，多数默认数据集`lamb=0`。
- **SP-AGCL**：作者消融比较对抗视图与相似性保持视图；各损失仍是同一节点级InfoNCE的不同view-pair，不能说成不同类型负样本生成任务。
- **GraphACL NeurIPS2023**：邻居预测与uniformity共同组成联合目标，属于邻居预测式学习，不作为项目主方向。

### 训练日程与最终读出关键事实
- gCooL论文指数日程与代码的线性alpha/额外coef日程不同；Computers配置200epoch后社区项退出。
- HCHSM后两层困难节点集合逐步缩小，后期任务只作用于嵌套子集。
- ArieL论文(epsilon_1)课程更新在当前公开node代码中被移除；信息正则默认多数据集关闭。
- SP-AGCL warm-up后才加入对抗视图损失；三个view-pair损失共享编码器。
- LCN输入辅助项系数固定0.01。
- 最终冻结读出分别为：gCooL原图GCN、GraphECL MLP、LCN深层GCN、DNGCL原图节点编码器、HCHSM两路表示融合、ArieL原图GCN、SP-AGCL原图online encoder、GraphACL online encoder、SUGRL结构正输出、C2F原图GAT、RELGCL GCN、NCLA多头拼接。

### 本轮分析判断
- 作者消融支持的是特定方法/数据集/协议下的组合配方，不足以推出多目标普遍互补。
- LCN PubMed例外、ArieL信息正则数据集依赖说明辅助目标收益不稳定。
- 目标冲突必须有共享节点表示/参数上的梯度证据；仅从损失公式推断出的可能冲突应标为待验证。
- 若某目标只更新社区中心、EMA教师或不被最终读出的辅助分支，不能声称它直接改善最终节点表示。
- 训练日程与代码实现差异会改变目标实际参与时长，必须按固定代码配置解释作者结果。

### 新增产物与仓库更新
新增[主题四第三轮报告](W005_B_S3_2_THEME4_ABLATION_SCHEDULE_AND_FROZEN_READOUT_EVIDENCE_2026-11-28.md)。同步更新统一学习过程地图、阶段3计划、STATE、方法目录README和本LOG。未新增研究资产，未修改E/F或Suitable。

### 完成度与下一项
**本轮完成：** 核查作者消融、训练日程、代码执行和最终冻结读出，明确组合收益与梯度互补/冲突之间的证据边界。
**下一项：** 主题四第四轮只补机制上真正不同的成熟多目标GCL组织方式，再做主题四覆盖检查。优先复用B分支R1–R16和E/F已有完整研究，不重复已核单篇机制，不泛搜无关多任务。无训练授权、无正式选题。


---

## 2026-11-28 — W005-B 阶段3.2主题四第四轮：不同组织方式的成熟多目标GCL框架

### 本轮目标
接主题四第三轮作者消融、训练日程和最终冻结读出证据，本轮只补充机制上真正不同的成熟多目标GCL组织，不以多分支或loss数量作为新机制。复用E/F分支已有完整单篇文档，不重复建档、不修改E/F主文档。

### 恢复与核查材料
恢复B STATE、阶段3整合计划、统一学习过程地图、主题四前三轮报告；定向复用E/F：
- E：MUSE（CIKM2023预印本v1机制）、ASP 2023（AAAI2023固定同配代码）、FOSSIL（TMLR2025论文/固定代码）、S3-CL（AAAI2023正式论文与固定main代码差异）、AMPGCL、SMDGCL、CDLG、MGDRL、DPCAC、IGCL-CS等方法文档。
- F：PARETOGNN（ICLR2023论文/固定代码）、GraphTCM（ICML2024论文/固定代码）、Contrast-Reg、h-GCL、RCLG、MHGC等方法文档。
未运行代码或训练。

### 新增的机制类别与主要事实

1. **MUSE：自身属性、结构、最终融合表示三个节点身份对比目标。**
   - 属性视图和结构视图使用共享GNN参数；分别计算 (L_s,L_c)；
   - 融合表示 (H_f=H_s+lambda_iH_c) 本身再承担 (L_f)，因此最终读出直接接受第三项节点级对比；
   - 节点级融合控制器根据两路表示和节点度生成(lambda_i)，其目标单独优化；训练交替进行：固定控制器更新编码器/投影，固定编码器/投影更新控制器；
   - 三项InfoNCE保留其他真实节点负样本；论文预训练不使用真实标签/类别数。作者重点是异配图，Cora/CiteSeer/PubMed上相对GRACE并非每图都好于DSSL；正式ACM版差异和源码未核。

2. **ASP 2023：属性保持、结构保持、跨模块协调三项节点身份对比。**
   - 固定同配代码实际目标为 (L(h_0,h_1)+lambda_1L(z_0,z_1)+lambda_2L(h_0,z_0))；
   - 三项均按节点身份形成正样本、其他真实节点作为负样本；不同分支参数在对应loss处共同更新；
   - 最终读出为 (h_0+h_1+z_1)，而 (z_0) 不直接进入最终求和；跨模块任务只直接比较 (h_0,z_0)，最终求和embedding本身未直接接受一个整体对比目标；
   - 同配训练路径未将真实标签/类别数作为预训练目标输入；代码推理dropout和评价协议有边界。作者Table2 Cora84.7、CiteSeer73.0、PubMed80.7；相对GRACE Cora略低，其他两图有提升。异配消融不能直接外推同配收益。

3. **FOSSIL：节点级真实负InfoNCE与子图级FGWD结构—特征匹配共同训练。**
   - (L_{node})保留传统真实节点负样本；(L_{ot})在原始/生成子图之间进行融合Gromov-Wasserstein匹配，比较对象是子图成员集合；另有融合门控目标 (L_	heta)。
   - 固定代码采用双步更新：第一步detach门控，使用 (L_{ot}+L_{node})更新encoder/generator；第二步detach表示，单独更新融合门控。最终读原图融合节点表示。
   - 子图大小是采样粒度超参，不是类别数；预训练不依赖真实标签/类别数，作者有冻结线性分类。
   - 作者Table2中FOSSIL相对GRACE在Cora/CiteSeer/PubMed/Coauthor-CS两优两劣；Table3 FGWD+node在CS略低于FGWD-only，且缺同架构node-only对照；公开代码每20epoch按test accuracy保留最大值，评价需修订。不能据此声称FGWD普遍增益。

4. **S3-CL：DPMM伪原型关系同时筛选真实节点负候选，并形成节点—原型语义目标。**
   - 论文结构目标保留真实节点负，但从被分配到不同DPMM伪原型的真实节点中采样；
   - 语义目标以节点所属原型为正、其他原型为负；结构目标与语义目标共享encoder，联合优化；
   - 论文不使用真实标签/真实类别数，DPMM动态决定K，最终报告linear evaluation；
   - 正式论文Table3完整模型在Cora/CiteSeer/PubMed为84.5/74.6/80.8，去结构目标83.3/73.1/80.0，去语义目标82.2/71.9/79.3；
   - 固定作者main代码没有实现论文完整机制：结构loss将两视图变量指向同一embedding，DPMM路径实际为固定KMeans且默认K=3，没有论文所述动量/多尺度机制。论文方法可作为直接机制参照，但当前代码不能作为论文复现。

5. **PARETOGNN：共享encoder上的MGDA多任务梯度协调。**
   - 五项任务为特征重建、边预测、表示去相关、节点—图MI、节点—子图MI；只有MI-NSG是标准节点身份InfoNCE并保留真实节点负样本。
   - MGDA只协调共享encoder梯度；task-specific heads在加权总loss更新时随任务梯度更新。最优任务权重可以为零，不保证每个任务每一步都贡献。
   - 作者节点分类平均rank1.9 vs普通加权和2.1；WikiCS/Computers有PARETOGNN略低于普通加权和的反例；link prediction/partition prediction改善更明显。
   - 由于任务池含预测/重建，不能作为本项目直接方法底座，只作为梯度协调邻近参考。

6. **GraphTCM：独立任务训练后测量迁移性并融合表示。**
   - 八种任务分别训练固定表示，再用跨任务线性探针损失比估计任务可迁移性，训练关系预测器并组合任务表示；
   - 没有共享encoder的联合梯度，也不处理训练中的梯度冲突；任务池包含属性/结构重建和预测任务；
   - 作为“任务独立训练—迁移性评估—表示融合”的对照，不是直接节点级真实负GCL方法。

### 相关方法的边界
- AMPGCL与ASP多视图结构相近，额外Jaccard预测头不形成新的合规核心机制；
- SMDGCL/CDLG多子空间/通道主要共享关系矩阵或复用同类节点对比，不因通道数多而计为新任务组织；
- Contrast-Reg的腐化节点判别与DNGCL节点判别属于相近辅助任务；
- G-Zoom/HCHSM/MVGRL/HDMI/DGI等节点—图/子图或corrupted negative方式已在前轮覆盖；
- RGC/DKGCCL/MHGC/RCLG/SCGAT/FCGL等群体/聚类方法存在类别数K、聚类评价、负池或全文代码边界，保留邻近资产，不计直接合规底座。

### 本轮形成的实质认识
主题四现在已覆盖五类多目标组织：
1. 不同表示来源上的多个节点身份对比任务（MUSE/ASP）；
2. 节点身份竞争与子图结构匹配并存（FOSSIL）；
3. 伪原型同时影响真实节点负候选并形成节点—原型语义目标（S3-CL）；
4. 共享encoder上的多任务梯度协调（PARETOGNN，邻近参考）；
5. 独立任务训练后的迁移性估计与表示融合（GraphTCM，邻近参考）。
这些不能与ArieL/SP-AGCL同类InfoNCE的多视图pair重复、gCooL节点—社区对比或HCHSM腐化节点—图BCE任务混为一类。

### 新增产物与仓库更新
新增：
- [主题四第四轮比较报告](W005_B_S3_2_THEME4_FOURTH_ROUND_DISTINCT_MULTI_OBJECTIVE_GCL_FRAMEWORKS_2026-11-28.md)。

同步更新B STATE、阶段3计划、统一学习过程地图、方法README和本LOG。E/F方法文档均复用，不复制、不修改；没有增加重复论文资产。未修改Suitable、未运行代码或训练。

### 完成度与质量判断
**本轮完成：** 复用并比较MUSE、ASP、FOSSIL、PARETOGNN、GraphTCM，并补入此前主题四地图遗漏的S3-CL；对AMPGCL、SMDGCL/CDLG、Contrast-Reg及聚类/多粒度邻近方法做定向排除。
**质量增量：** 明确MUSE的融合表示直接接受第三项对比、ASP最终求和表示未直接作为整体对比对象、FOSSIL节点负与子图FGWD目标分步共享encoder、S3-CL的伪原型既筛选真实节点负又形成节点—原型语义目标、PARETOGNN协调的是共享encoder梯度、GraphTCM没有联合训练。
**尚未完成：** 主题四还需定向覆盖检查，确认B/E/F现有资产是否仍存在未纳入的高价值任务组织方式。S3-CL论文与代码不一致、FOSSIL测试选择、MUSE源码/正式版缺口、ASP推理dropout、PARETOGNN任务池不适配等边界均保留。

### 下一项
主题四定向覆盖检查：对照B/E/F方法目录和R1–R16，重点检查是否仍有改变任务对象单位、共享参数更新、节点跨任务角色或最终读出职责的成熟多目标GCL方法未纳入。若无新类别，主题四阶段性收束，转入B-S3.3作者证据与项目历史实验整合；若有则只补关键方法。无新方法候选、无训练授权。


---

## 2026-11-28 — W005-B 阶段3.2主题四定向覆盖检查：主题四阶段性收束

### 本轮目标
按STATE完成主题四定向覆盖检查。对照B分支方法目录、R1–R16关联报告以及E/F分支已完整核查的多目标相关资产，确认是否仍有未纳入、且确实改变任务对象单位、共享参数更新或最终冻结读出职责的成熟GCL组织方式。不是继续无边界增加论文数量。

### 本轮恢复与检查材料
恢复main最新AGENTS/RESEARCH_TOPIC/SHARED_METHOD_DEVELOPMENT、W005整体路线、B STATE、阶段3整合计划、统一学习过程地图、主题四四轮报告。
核对：
- B方法目录与R1–R16主题覆盖；
- E/F方法目录中的MUSE、ASP、FOSSIL、S3-CL、MERIT、Str-GCL、POT、HALO、PARETOGNN、GraphTCM、ControlG、AutoSSL、E²GCL、GradGCL、GTCA等已建立单篇资产；
- 对有可能形成新组织类别的文档定向复查，不重复重读已核完整论文。
未运行代码或训练，未修改E/F单篇文档、Suitable或其他实验。

### 覆盖检查结果

**已覆盖的主要多目标组织类别：**
1. 同一种节点身份InfoNCE在多个视图配对中重复使用：GROC、ArieL、SP-AGCL、DAENS；
2. 多个真实负比较分区进入同一广义分母：GraphECL、LCN；
3. 同一真实负集合承担多种正参照/距离要求：SUGRL、C2F；
4. 节点实例与社区/原型目标共同训练：gCooL、S3-CL、HALO；
5. 不同表示来源上的节点身份比较与融合：MUSE、ASP、MERIT等；
6. 节点身份InfoNCE与节点—子图结构匹配并存：FOSSIL及邻近G-Zoom/MGDRL/HCHSM；
7. 主节点对比与辅助表示/稳定性目标共同训练：Str-GCL、POT、DNGCL；
8. online/EMA跨网络比较：MERIT，GraphACL作为邻近参照；
9. 共享encoder上的多任务梯度协调：PARETOGNN、GradGCL邻近；
10. 任务级时间/权重调度：ControlG、AutoSSL邻近，以及gCooL/HCHSM的日程；
11. 独立任务训练后迁移性估计与表示融合：GraphTCM；
12. 训练节点集合/代表节点选择：E²GCL，属于候选参与而非多目标协同。

### 对额外候选的定向判断
- **GTCA**：两编码器关系判断与拓扑关系交集决定多正样本，仍属于多来源关系形成的节点级对比，不构成新的不同类型目标联合。
- **COIN**：论文提出增强器与编码器的不同职责，但固定公开代码存在detach、梯度清零、缺文件、类别数输入和测试选择等问题，实际目标执行无法认证；作为增强器—编码器职责分工邻近参考，不计新的项目合规多目标类别。
- **GradGCL**：把当前表示对比目标的梯度向量作为另一类比较对象，机制不同但节点代码/高阶梯度路径未核、作者节点结果改善有限；作为梯度向量比较邻近参考，不据此开启梯度方向新路线。
- **E²GCL**：改变训练节点覆盖和代表节点参与，属于候选集合/实际参与组织，不是多目标协同。
- **ControlG**：任务级时间分配及共享encoder梯度协调值得参考，但任务池包含链接预测、属性重建等不符合项目核心任务的目标。
- **AutoSSL**：根据伪同配性代理搜索任务权重，任务池含伪标签预测/腐化DGI/节点对关系预测，不是传统节点身份负样本GCL配方。
- **PARETOGNN**：MGDA协调共享encoder梯度，但任务池含重建/预测，且只有MI-NSG保留传统节点身份负，邻近参考。
- **GraphTCM**：各任务独立训练后估计迁移性并融合，不是共享encoder联合训练。

### 本轮结论
**没有发现仍缺失的一整类高价值、符合项目约束的多目标GCL组织方式。主题四达到阶段性收束条件。**

这不表示所有论文公式、代码和评价协议都已完全核实，也不证明多目标普遍互补或冲突。S3-CL论文与公开main代码不一致；FOSSIL/MERIT/ASP/MUSE等保留源码和评价边界；C2F/LCN/LAD/AD-RGCL/DCGCL等继续保留各自公式/实现缺口。主题四的组织方式覆盖已经足以转入整体证据与实验整合，不再以无边界搜集论文作为主要任务。

### 新增产物与仓库更新
新增：
- [主题四定向覆盖检查报告](W005_B_S3_2_THEME4_TARGETED_COVERAGE_CHECK_2026-11-28.md)。

同步更新：
- B分支STATE；
- 阶段3整合计划；
- 统一学习过程地图；
- 方法目录README；
- 本LOG。
没有新增单篇论文资产，研究资产入口仍为77（本分支67、共享10）。未修改main共同知识、E/F分支单篇文档或Suitable；本轮无新的跨W机制结论需要写入main。

### 完成度与质量判断
**本轮完成：** 对照B R1–R16及E/F资产，完成主题四多目标组织方式覆盖检查。
**质量增量：** 将多目标组织从loss数量拓展为对象单位、负样本角色、分母结构、共享/独立参数更新、训练调度和最终读出等可比较维度；明确GTCA、COIN、GradGCL、E²GCL、ControlG、AutoSSL与已有类别的关系，避免把邻近或不合规任务计作新项目方向。
**尚未完成：** B方向阶段3整体综合尚未完成；需要将作者证据与Suitable历史实验联系起来，区分作者结果、项目结果、正确实现、实现偏差和未验证假设。

### 下一项：B-S3.3 作者证据与项目历史实验整合
1. 建立作者证据总表，按关系证据/负样本角色、候选集合/实际参与、负表示构造、多目标组织四主题记录作者消融、代码事实、评价协议、证据等级和项目适配边界。
2. 恢复Suitable中B方向相关实验分支、配置、代码与结果，判断哪些机制已实际检验、哪些只实现未正确检验、哪些训练完成但分析不足、哪些完全未实验。
3. 建立论文机制—项目实验映射，识别已有项目支持、被削弱、未验证和仅协议不匹配的机制。
4. 从完整GCL过程整合关系依据、负样本候选与实际参与、负表示构造、多个比较目标、共享编码器梯度和最终冻结读出。
5. 保留失败尝试与反例，不把具体实现失败升级为宽泛机制被证伪。
无新方法定稿、无训练授权、无正式选题。


---

## 2026-11-29 — W005-B S3.3：作者证据与Suitable历史实验交叉整合

### 本轮目标

将B四主题/R1–R16及单篇方法资产中的作者证据，与Suitable历史负样本、关系使用、负向梯度、群体/成员和多目标实验交叉映射。判断哪些机制已被实际检验、哪些只得到作者协议支持、哪些被项目简单替代削弱、哪些仍未验证。

### 恢复材料

- main最新AGENTS、RESEARCH_TOPIC、SHARED_METHOD_DEVELOPMENT；
- W005整体研究路线/STATE；
- B STATE、S3.1统一学习过程地图、S3.2四主题报告及定向覆盖检查；
- B单篇方法目录和重要论文主文档；
- Suitable的codex/cora-relations-training experiment_phenomena及索引、negative-effects、negative-routing、W001负集合、W001群体竞争、W003、W004及node-utility-diagnostic固定报告。

### 主要工作与新增认识

1. 建立四主题作者证据地图：关系证据/节点角色、候选集合/实际参与、负对象表示构造、多目标组织。分别标注作者消融、整体结果、代码事实、评价协议和项目适配边界。
2. 核对作者结果与实现差异：PNS DPP消融、NegAmplify难度分组、AdNGCL门控/交换、ProGCL-mix与M-Mix/ID-MixGCL、gCooL、GraphECL、LCN、SUGRL、C2F、NCLA、MUSE/ASP/FOSSIL/S3-CL等。
3. 恢复Suitable旧负项权重、负向梯度更新、encoder/projector负池路由、关系负权、样本选择、W001 R24/R25、W001群体竞争、W003正负角色及W004共同特征负权实验。
4. 识别实现正确但无增益的实验：negative_effects的逐负项权重没有优于baseline；negative_updates的图平滑负向梯度没有转化为分类增益，mean-scale控制更好；negative-routing没有证明encoder/projector分池有独立价值。
5. 保留项目正面与反例：W001 R24原H128小幅增益、W003上下文正目标10/10正向；同时保留W001强配方收益缩小、R25复杂集合不及简单替代、W003负库用途不对称、W004负权降低事后同类负压力但分类下降等证据。
6. 把POT节点效用诊断放在邻近证据，而非传统负样本候选/角色方法；避免把所有节点损失权重都计为B直接方法。

固定报告：[W005_B_S3_3_AUTHOR_AND_SUITABLE_EVIDENCE_MAP_2026-11-29.md](W005_B_S3_3_AUTHOR_AND_SUITABLE_EVIDENCE_MAP_2026-11-29.md)。

### 质量与证据边界

**S3.3目标完成。** 主要机制已有作者/项目证据映射；没有将作者结果当作Suitable复现，也没有把单个实验变体失败扩大成整个研究方向被证伪。历史单encoder seed、十个分类划分、test-guided development、不同readout和训练预算等边界均被保留。没有新训练、没有重新拟合分类器、没有修改Suitable。

### 下一步

进入B-S3.4纯文献整体知识综合：从完整GCL过程整合关系依据、候选与实际参与、负表示构造、多目标比较、梯度反馈和最终冻结读出；不使用项目实验，不形成发展入口或方法候选。S3.4现已完成，见本LOG后续记录。


---

## 2026-11-29 — W005-B S3.4：B方向整体知识综合（仅文献）

### 本轮范围修正

此前已存在的S3.4综合稿将任务扩展成了“发展入口”，并混入Suitable历史实验。这不符合用户本轮要求。已删除该旧稿并重新撰写本报告，明确S3.4只进行已有GCL研究的整体知识综合。

### 使用材料

- B-S3.1统一学习过程地图；
- B-S3.2四主题比较报告及覆盖检查；
- B R1–R16关联研究；
- B单篇方法文档及其中已核实的原论文/作者实现。

本轮不使用项目历史实验、项目训练结果或事后标签诊断；不引用S3.3报告中的项目实验内容。论文作者实验只作为对应论文自身的证据，不与项目实验混合。

### 主要综合结果

固定报告：[W005_B_STAGE3_SYNTHESIS_2026-11-29.md](W005_B_STAGE3_SYNTHESIS_2026-11-29.md)。

1. 将关系依据、候选集合、实际参与、负对象表示、比较目标、参数更新和最终读出放回完整节点级GCL学习过程。
2. 说明四主题之间的依赖：关系证据影响候选和角色；候选/active集合决定当前分母；负对象表示改变query/key身份与梯度路径；比较目标决定多个作用如何归一化和共同更新。
3. 区分软降权、mask、额外正匹配、角色重分配和采样分布；区分候选池、active集合、anchor、key和message source。
4. 区分额外负key、混合anchor、扰动视图、生成对象及非传统节点负对象。
5. 区分共同分母、独立loss、同一负集合多参照、多视图重复身份目标和多粒度任务；贯穿detach、EMA、交替更新、共享参数梯度和最终readout。
6. 保留公式、代码和作者实现的未核边界，不将未确认机制补写为确定事实。

### 完成度与边界

**B-S3.4完成。** 本轮是纯文献知识综合，不包含Suitable或其他项目实验，不形成发展入口、方法候选、优先级、实验安排或正式选题。B方向阶段3至此完成；不自动启动W005总体R3或方法发展，后续由用户决定。


---

## 2026-11-29 — W005-B 分支内部质量、术语与研究连续性终审

### 本轮范围

按用户要求，暂不进入方法发展；对B分支开展内部终审，并与E、F已完成的基础研究成果对照。恢复main最新AGENTS、RESEARCH_TOPIC、SHARED_METHOD_DEVELOPMENT，W005共同方法资产规范，以及B最新STATE、LOG、阶段3计划、单篇方法目录、S3.1地图、S3.2四主题报告、S3.3作者/Suitable证据地图和S3.4纯文献综合；同时参考E的GCL术语与内容全面复审、F的内部质量与发展入口成熟度审查。

### 主要审查结果

1. **基础工作对齐：** B已完成16轮关联研究及S3.1–S3.4；E已完成30轮关联研究及S3.1–S3.4；F已完成R1–R29、S3.1 R1–R3、S3.2 R1–R3及S3.3分支内部质量审查。三者阶段编号和最终报告形式不同，但都已完成关联成熟方法研究、单篇方法资产、统一过程/任务地图、方向内部比较及证据边界整理，达到可暂停并供W005总协调调用的基础质量。不能机械要求三个分支的S3.4产物完全相同：B的S3.4按用户要求只做纯文献综合，不含Suitable实验或发展入口；E的S3.4整理内部发展观察入口；F以S3.2 R3完成学习组织综合，并另做S3.3内部质量审查。
2. **资产映射核查：** 当前B本地有64份单篇方法/项目主文档、3份有效摘要/线索级研究记录（AGCL、ECLA、PUGCL），以及10项跨分支共享方法资产，共77项唯一研究资产。DAENS线索文件已迁为完整方法文档的导航指针，不重复计数。README的64份本地主文档和10项共享主文档均有对应入口；发现GraphACL和gCooL各重复登记一次，已删除重复行，并将3份线索单独说明。资产数量不代表完整复现数或合规方法数。
3. **GCL术语：** 将核心综合与地图中的“节点身份对比/身份任务”统一为“节点实例对比/节点实例对比任务”，并明确同一节点跨视图构成正样本对；“其他真实节点表示作为负样本”只描述对象来源，不代表已知语义异类，潜在假负仍可能存在。将“负分母/负样本分母”改为“对比损失分母中的负样本项”，避免把InfoNCE分母误写成只含负样本。对节点、局部、全局等对象单位使用“多粒度任务/目标”；保留论文确实使用的多尺度/层次化术语，不互换概念。
4. **内容与结构问题：** 修正S3.1学习过程地图中主题四第四轮及其后续小节的重复编号；修订S3.2相关报告中的分母和节点实例对比表述；修订阶段3计划的历史“下一项”标题；将STATE中早期关联组和“未整合”条目明确标为历史研究地图/历史同步记录，不再误读为当前未完成工作。
5. **证据边界：** S3.3继续独立承担作者实验与Suitable历史结果交叉整理；S3.4继续独立承担纯文献整体综合。作者论文、作者代码、Suitable训练/事后诊断和本轮机制分析未混合。未把摘要级、邻近、跨域、半监督或使用真实类别数/标签选择的方法升级为直接合规证据。

### 质量判断与保留限制

**B分支基础研究与文档组织已达到可暂停、可供后续总体研究调用的质量，并与E/F基础工作对齐。** 主要学习过程、四主题之间的联系、负样本角色、候选与实际参与、对象构造、比较目标、梯度路径和冻结读出均有可追溯材料。仍不宣称文献穷尽或所有单篇论文证据闭合；GRAIL、B²-Sampling、ConCur、CGDS、FD4GCL、CaliGCL、LAD、AD-RGCL、DCGCL等仍保留不同程度的原文、公式、实现、负池或读出缺口。后续只在具体研究判断确实依赖这些证据时定向补核。

本轮没有新增论文、没有重新运行作者代码、没有修改Suitable、没有进行B/E/F交叉综合、没有方法构思或训练。B分支当前状态：**基础研究完成，内部质量终审完成，等待用户决定后续工作。**

## 2026-11-30 — B分支状态文件整理

将STATE从累计过程记录改为当前研究状态、主要认识、资产入口、证据边界和接续说明。R1–R16、S3.1–S3.4的详细轮次与历史安排继续保留在LOG和固定报告中；本分支方向内部研究已完成，暂无自动待办。


## 2026-11-30 — W005阶段1关闭后的分支入口整理

- 将分支README调整为B方向知识资产导航，明确方向内部研究已完成、当前暂停和主要资料入口；
- 将分支AGENTS调整为知识资产分支规则，项目级目标与正式约束统一指向main；
- 将本地RESEARCH_TOPIC、DECISIONS和SHARED_METHOD_DEVELOPMENT改为main权威文件入口，避免维护重复副本；
- 在RESEARCH_GUIDE顶部标明历史指南属性，并修正STATE入口；
- 本轮仅整理导航和连续性规则，未新增论文研究、方法候选或Suitable实验。


## 2026-11-30 — B方向专题报告术语与历史状态校准

### 本轮修订
- 复核S3.2四个主题的15份比较报告，重点修订将anchor/key当作通用GCL分析角色的表述；
- 将候选范围、实际参与负样本、计算自身损失的节点、消息来源节点等角色改为直接的节点级GCL描述；
- PNS等论文中确实使用的query/key仅在特定方法机制中保留，并明确它们是该方法的原始术语；
- 将混合表示作为损失计算对象、额外负样本表示、真实节点负样本等不同角色分别说明，避免把“混合anchor/负key”当成通用术语；
- 将S3.2第一轮到第四轮报告补充历史状态说明，明确后续轮次和S3.2整体综合、S3.3、S3.4均已完成；
- 更新单篇方法资产目录中的主题摘要，去除通用anchor/key角色表述，并标明B10专项审查的历史交接性质；
- 保留原始文件名和固定报告链接，避免破坏历史引用。

### 当前判断
本轮只优化术语和资料入口，不改变论文机制事实、作者结果或B分支研究结论。未核实的论文公式、代码和负样本分母仍保留原有证据边界；B分支方向内部研究已完成，当前没有自动待办。


## 2026-11-30 — B方向目录最后校正

进一步修正主题三中混合节点表示的表述：明确混合表示是节点级损失的计算对象，不将其描述为真实节点身份；同步校准B方法目录中的主题摘要和历史交接措辞。

本次仅修订表达与历史状态说明，不改变单篇论文事实、作者实验或方向研究结论。


---

## 2026-11-30 — NML-GCL作者代码补核（W005总体研究调用）

- 在W005总体第一组关系—节点学习角色比较中，发现NML-GCL此前虽已登记但未进入核心比较，且官方代码状态仍为待核。
- 通过GitHub检索找到作者仓库mitsuha0258/NML-GCL，固定提交32b601339fee5749aedc203f06e58f00c3d467a7。
- 静态检查NML-GCL.py、layers.py、eval.py、utils.py，核实实际负度量参数化、交替更新、输入梯度路径、预训练与冻结读出。
- 更新NML_GCL.md和w005_methods/README.md。代码未运行，未将静态检查称为复现。
- 主要修订：作者代码用共享MLP映射后的余弦相似度形成负度量，与论文pairwise MLP写法不同；编码器更新时负权矩阵对输入保留梯度；固定脚本一个预训练seed、10次repeat用于下游评价。
- 本次补核不重启B分支，不增加论文资产数量，不修改Suitable。
