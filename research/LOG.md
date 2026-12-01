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

## 2026-11-28 — W005-F 独立工作准备（0轮）

依据[W005整体研究路线](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/W005_RESEARCH_ROADMAP.md)，从W005共同快照 50fb6de6d738c8fcf6787e6767039d5c2f78202c 建立学习任务组织子工作。STATE已记录首轮关联研究任务、质量判断和汇合入口。继承R1–R4历史成果供调用；本次只建立分工和接续入口，无新文献研究、候选、实验或正式选题。

---

## 2026-11-28 — W005-F R1：表示与学习职责（F1）

[完整报告](W005_F_R1_REPRESENTATION_TASK_ORGANIZATION_2026-11-28.md)；[固定报告提交 e66c64ce](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/e66c64ce2d2e17b5a9e1665c64bf24c7fe2ce448/research/W005_F_R1_REPRESENTATION_TASK_ORGANIZATION_2026-11-28.md)。恢复main共同指导、总路线和F STATE，建立F1表示职责、F2关系比较、F3共同与个体、F4训练组织轻量地图。首轮完成GraphECL、Sp2GCL、FB-GCL、H/Z的实质关联研究；复用R4与W002完整代码记录，复核Sp2GCL原文/消融，新增FB-GCL原文图/式/表及固定作者代码2c172a7b、直接重读Suitable v3结果和H/Z损失。区分跨模型邻域学习、跨来源实例对比、分支与融合联合目标、共享编码链多层任务。FB-GCL有非邻居真实负但非传统身份负、结构重建联系；作者实际归一化余弦、温度未用于该全库路径、属性中心未detach、验证并列使用test；不能直接宣布合规。历史单seed/test-guided结果不排名。形成三个有依据的发展入口，不重开W002候选、不定方法、不训练。F1首轮目标完成，F方向A仍在进行，未穷尽近邻或运行代码。下一项F2从RGRL/RELGCL相关完整比较任务开展，保留F3/F4，RGRL当前仅核入口摘要。待总协调吸收原始证据；只更新F分支。


---

## 2026-11-28 — W005-F 单篇方法资产组织调整（不新增轮次）
用户要求B/E/F均同步积累重要相关论文的完整方法文档。按[W005共同规范](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/W005_METHOD_ASSET_GUIDE.md)，整理首轮GraphECL、Sp2GCL、FB-GCL（3篇），另H/Z项目内部资产（非论文），见[固定资产目录](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/4bc67c2667d598f36366ad904b1e421793baf484/research/w005_methods/README.md)。复用既有报告/原文/代码证据，明确各文档完整机制与未核边界，不冒称新精读、复现、分类增益。关联报告加资产链接，STATE新增接续规则，既有研究轮次和下一项研究任务保持，未新训练、正式选题或修改全局任务。后续读取三个目录去重，主文档归属与共享证据由总协调按实际情况管理。

---

## 2026-11-28 — W005-F R2：关系与比较任务（F2）

[关联报告](W005_F_R2_RELATION_COMPARISON_TASKS_2026-11-28.md)、[固定提交 3f73a17b](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/3f73a17b255100eedc519abb90c5f1110e583d06/research/W005_F_R2_RELATION_COMPARISON_TASKS_2026-11-28.md)。[RGRL](w005_methods/RGRL.md)、[RELGCL](w005_methods/RELGCL.md)按W005资产规范新增独立主文档，核B/E/F索引去重。RGRL原文§4–6与fdff4262核心代码已核：全局/局部参照分布、EMA、online读出、实际KL方向及静态评价模式问题；复核Suitable clean教师反例，稳定及KL改善不等于分类增益。RELGCL原文Eq8–14、Fig4/6、Table1/5已核，真实节点集合不同任务中角色变化，Pair/List为独立实现，阈值及集合数量边界；未取得可核实作者代码。结合F1 GraphECL/HZ比较不同范围/角色/学习位置，形成可发展入口，不重新提W005 R3，不构造新候选。F2首轮完成，F整体尚未综合；未运行代码或新训练。下一项F3共同与个体任务协同，优先复用E资产，保留F4及补核入口。待总协调整合，未写其他分支/main/Suitable。

---

## 2026-11-28 — W005-F R3：共同与个体学习任务（F3）及三轮检查

[关联报告](W005_F_R3_COMMON_INDIVIDUAL_TASK_COORDINATION_2026-11-28.md)、[固定31fa5675](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/31fa56757467a32fc1e6f3a69fa81cbd252c623d/research/W005_F_R3_COMMON_INDIVIDUAL_TASK_COORDINATION_2026-11-28.md)。核B/E/F最新索引，新增[STAR](w005_methods/STAR.md)原文与核心代码/少样本边界、[DCMSL](w005_methods/DCMSL.md)固定a8d7a1e6核心训练代码及作者预览（全文403，消融未核）；不重复E五篇资产。STAR个体/集合任务、最终H||S、代码验证H与测试OT读出不同；DCMSL同一固定社区组织异组节点权和可微社区NCE，保留真实传统负、最终H，实际索引及NNI评价边界。重读W004固定报告，成员vs自身原属性辅助仅+0.0864pp、新关系−0.0864，不能证明成员特异性。F3首轮完成，三轮具备局部汇合质量但F4尚未研究；下一项F4训练过程组织，之后方向内综合，可提前按用户选择汇合/发展。未训练、未选题、不关闭宽泛方向，只更新F分支，待总协调吸收。

---

## 2026-11-28 — W005-F R4：训练任务组织（F4首轮），暂缓整体综合

[关联报告](W005_F_R4_DYNAMIC_TASK_ORGANIZATION_2026-11-28.md)、[固定c2ca2847](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/c2ca28478547c6b834c366b0b9ed75f3087620b6/research/W005_F_R4_DYNAMIC_TASK_ORGANIZATION_2026-11-28.md)。用户明确继续但不急综合。新增[CaliGCL](w005_methods/CaliGCL.md)、[CurGL](w005_methods/CurGL.md)正式原文核心机制；作者代码ZIP无法读取/未定位官方代码，不伪称实核。与既有CoCLR、gCooL、FOSSIL、RGRL比较真实角色反馈、节点任务转换、参数交替及固定日程；CaliGCL线性F1与交替独立收益边界、CurGL聚类而非线性且后期退出真实身份负、公式实现歧义已记。恢复E最新DCMSL资产并直接检查四个作者param，delta均小于1，修正上一轮异社区负增强示例（已补正原主文档），F/E重复待总协调归并。F4首组完成、整体综合暂缓，无训练、无正式选题、未改其他分支。下一项F4第二轮训练状态与困难比较/任务变化，保持开放研究空间。

---

## 2026-11-28 — W005-F R5：相对困难判断与任务侧重（F4第二组）

[关联报告](W005_F_R5_DIFFICULTY_AND_TASK_EMPHASIS_2026-11-28.md)、[固定28b16d08](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/28b16d08fe5004e490a6a8182b4064fb6eda55ca/research/W005_F_R5_DIFFICULTY_AND_TASK_EMPHASIS_2026-11-28.md)。恢复B/E/F最新目录及历史direction-3实际路径，复用ProGCL/AdNGCL及DIHCL/DoCL边界。新增跨域[WCL](w005_methods/WCL.md)原文两编码器不同职责和负权（源码/伪码边界待核）、[TS](w005_methods/Temperature_Schedules.md)原文/SimCLR主代码，保留普通真实实例竞争但预定全局温度改变有效竞争；作者图像结果不当GCL证据。区分判断依据、候选参与/竞争强度、实际任务转换，结合RGRL/W004及AdNGCL简单对照。F4第二组完成，5轮轻量检查，不急于整体综合；下一项拓宽不同任务的互补学习能力，保持其他入口。未训练、选题、修改其他分支；待总协调吸收。

---

## 2026-11-28 — W005-F R6：不同任务的互补判别能力

[关联报告](W005_F_R6_COMPLEMENTARY_LEARNING_TASKS_2026-11-28.md)、[固定99bf5efe](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/99bf5efe0a18fd100e6bc2f26fa9f3114d01bbda/research/W005_F_R6_COMPLEMENTARY_LEARNING_TASKS_2026-11-28.md)。新增[ASPECT](w005_methods/ASPECT.md)（v2原文/消融，普通融合NCE和detach通道成本门控辅助；v1/可选ASPECT-S分开，源码/PDF未取得）及[MHGCL-HA](w005_methods/MHGCL_HA.md)（正式预览、固定bb86fc6c主代码；默认2V首尾、真实负与星形身份NCE、冻结拼接；全文/作者消融待核）。复用CoMM、GraphECL、FB-GCL、H/Z、W004反例；区分不同表示共享任务、表现指导融合及直接训练最终表示，不将多头/低loss当互补语义证据。首组完成、整体综合暂缓；下一项拓宽同一表示中特征选择与比较要求。未训练、选题、修改其他分支，待总协调吸收。

---

## 2026-11-28 — W005-F R7：同一表示的特征学习与实际比较要求

[关联报告](W005_F_R7_FEATURE_LEARNING_AND_COMPARISON_REQUIREMENTS_2026-11-28.md)、[固定72f57185](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/72f57185d2f1cefd2aba0c9ed42ddcbd753b28a3/research/W005_F_R7_FEATURE_LEARNING_AND_COMPARISON_REQUIREMENTS_2026-11-28.md)。恢复W005 R3特征抑制、旧A路线MUL、B SGCL/NeRS及H/Z证据；新增[IFM](w005_methods/IFM.md)（跨域原文/核心MoCo实现，统一margin精确等价为行梯度缩放，非逐特征移除；发布脚本边界）及[MUL](w005_methods/MUL.md)（原文属性图/图内跨图比较和消融；公式提取、实际读出/冻结和代码待核）。Xue等ICML2023仅理论/受控实验依据，不外推图效果。明确行权、真实比较要求、输入表示三种变化，结合历史简单辅助反例；MUL主题联系间接，无图特征抑制新验证。第七轮关联研究完成，整体综合暂缓；下一项同一表示的不同比较要求与实际学习目标，按价值研究，不新增训练/选题、不修改其他分支。

---

## 2026-11-28 — W005-F R8：有限相对判别与真实节点关系比较

[关联报告](W005_F_R8_RELATIVE_AND_RELATIONAL_COMPARISON_TASKS_2026-11-28.md)、[固定354d0112](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/354d0112e6a1e3dca4e60a21c2d1d2e5f7b81bc5/research/W005_F_R8_RELATIVE_AND_RELATIONAL_COMPARISON_TASKS_2026-11-28.md)。恢复B/E/F索引和相关RELGCL/RGRL/IFM、SGCL/NeRS、H/Z历史证据；新增[SimGRL](w005_methods/SimGRL.md)正式原文完整核心及triplet/真实负边界、[C2F](w005_methods/C2F.md)正式题录/作者稿完整核心、同一候选矩阵粗细目标、Eq12交叉熵方向与代码缺口。两篇均未取得可核源码，C2F正式全文失败；作者消融不等同匹配预算因果证据。区分有限比较完成条件、集合比例、行权与真实节点关系参照；结合历史RGRL及W004反例，不声称分类新收益。第八轮关联研究完成，整体综合暂缓；下一项回到同一编码链不同学习位置的职责和协作，复用LCN/Str-GCL等证据，避免局部margin变体。无训练、选题、其他分支改动，待总协调吸收。

---

## 2026-11-28 — 用户明确当前仍处于F方向论文拓展阶段（非新研究轮次）

根据用户反馈校正STATE的当前任务：保持W005 A部分的开放式关联论文拓展，已有八轮研究组不是固定边界，不急于收敛、方法构思或整体综合。LCN/Str-GCL/ASP仅为下一轮可能入口，同时允许拓宽其他相关成熟GCL学习方式、沿既有研究脉络继续扩展。单篇完整机制核查与关联研究照常开展；不以提出候选或固定论文数量为目标。无新增论文核查、实验、选题或其他分支改动。

---

## 2026-11-28 — W005-F R9：开放式关联论文拓展

[关联报告](W005_F_R9_OPEN_LITERATURE_EXPANSION_2026-11-28.md)、[固定a0ad7dd0](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/a0ad7dd09abd61ab7c6a0dc407d2f53958fec3e3/research/W005_F_R9_OPEN_LITERATURE_EXPANSION_2026-11-28.md)。遵循用户阶段校正，九项重点相关论文入口中三篇历史论文补深并建独立资产：[LCN@d66c81ce](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/d66c81ce5278557b4722c3df793d337a9985b40b/research/w005_methods/LCN.md)、[Str-GCL@ab4c55e0](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/ab4c55e045d041cb80f77e05b8fec66b73da86d2/research/w005_methods/Str_GCL.md)、[COIN@1a4d80d9](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/1a4d80d995080515e7416c18f8399e29861e58fb/research/w005_methods/COIN.md)；LCN Wide实际恒真条件走单向half_CL，Str-GCL归一化规则权重相消而分布匹配仍有路径，COIN原文不同模块职责与固定公开代码detach、缺失生成类、真实类数输入/最大test选参边界分开记录。其余六项按题录/历史/局部机制证据保留，不算完整深读。当前17篇GCL、3篇跨域方法文档、1份内部H/Z资产；论文拓展继续，不固定下一轮范围，不进行整体综合、方法构思、选题、训练或其他分支写入。待总协调吸收。

---

## 2026-11-28 — W005-F R10：开放式关联论文拓展

[关联报告](W005_F_R10_OPEN_LITERATURE_EXPANSION_2026-11-28.md)、[固定196c5c82](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/196c5c82ca1f11d336cfa5b359b2b79b6353447f/research/W005_F_R10_OPEN_LITERATURE_EXPANSION_2026-11-28.md)。E²GCL旧C1-070原文机制/作者代表选择消融补深，理论忽略负项、实际负池/权重实现待核，区分B E2Neg；GCL-LRR旧C1-042补F资产，核UAI题录/arXiv v2和固定公开代码3d92b5c5，整体低秩约束与分类前读出分开，正式全文及一致训练实现未取得；SMHCL原文随机中心比较与全对期望等价条件、联合真实标签半监督边界。新增三份独立方法文档，其他七项入口按证据层次保留（含旧GradGCL/PiGCL），不计全新论文或深读数量。当前20篇图对比相关（含半监督邻近、不等同全部合规）及3篇跨域论文、1份H/Z资产。保持论文拓展，不限定下一轮范围，不做整体综合、具体方法构思、选题或实验，只更新F分支，待总协调按需吸收。


---

## 2026-11-28 — W005-F R11 开放式关联论文拓展

[固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/495d0a415cebc653d9113ee7c7507dac04436458/research/W005_F_R11_OPEN_LITERATURE_EXPANSION_2026-11-28.md)。恢复共同规范及B/E/F最新目录、历史C1；补深GradGCL C1-027、DNGCL C1-117、HAGCL C1-098，新增MASS多标签关联研究。四份单篇主文档及固定证据见报告和STATE；GradGCL全文/无代码、DNGCL可检索正文/全文入口受限、HAGCL预览与主代码/全文403、MASS全文+主代码/真类数与非线性probe。实际学习职责、目标梯度和最终读出区分；不计四篇全新发现或全部合规。新增其他五项题录/摘要入口但非深读；不限制下轮范围。当前24篇图学习/图对比相关论文（含邻近）及3篇跨域和1份内部资产，数量非收敛判据。E的LCN/Str-GCL与F独立记录及此前DCMSL待总协调归并。未训练、未具体构思、未选题、未整体综合。继续开放式论文拓展，由用户决定阶段转换。

---

## 2026-11-28 — W005-F R12 开放式关联论文拓展

[关联报告](W005_F_R12_OPEN_LITERATURE_EXPANSION_2026-11-28.md)、[F-R12固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/9bd66acaa9720f36390077a39cbba6bbefc9697b/research/W005_F_R12_OPEN_LITERATURE_EXPANSION_2026-11-28.md)。恢复共同规范、B/E/F最新目录及相关历史证据；新增CDLG（预印本+固定32b1c1f7主代码，真实节点/通道两负任务、实际BCE、置换自身与冻结评价边界）、GTCA（AAAI2025正式全文+固定635898be主代码，两编码器共同构造关系/训练、分块索引及空集合差异）、Local-GCL（arXiv v1全文，局部邻居正与全体真实节点核近似竞争，源码/正式发表/核参数待核）。[CDLG@0aba0703](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/0aba07036e37fe3821cde9d3980a29bad891ae4c/research/w005_methods/CDLG.md)、[GTCA@31d9e474](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/31d9e474b7052ebc620aba87837f87a60e85dbed/research/w005_methods/GTCA.md)、[Local-GCL@9fa912bd](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/9fa912bd4342a3c945e1d2c47d42ef6688fede8d/research/w005_methods/Local_GCL.md)。作者结果非项目结果，三份主文档非三篇全新发现或全部合规基线。C-AFGCL/GLPACO/SLGGCL/SSD按预览/摘要保留；MTGCL/MDGCL复用E/B已有资产。当前27篇图相关论文（含邻近）、3篇跨域及H/Z内部资产，非全局去重计数。仅更新F，不训练、不构思、不选题、不做整体综合；下一轮保持开放式拓展，由用户决定阶段转换。

---

## 2026-11-28 — W005-F R13：开放式关联论文拓展

[关联报告](W005_F_R13_OPEN_LITERATURE_EXPANSION_2026-11-28.md)、[固定57d0d50c](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/57d0d50c184624e6c099a79b7620dc0e1a752e92/research/W005_F_R13_OPEN_LITERATURE_EXPANSION_2026-11-28.md)。恢复共同规范、B/E/F目录及历史关联证据；补深MERIT（正式全文、迁移后固定f36e9a99主代码；跨网络真实节点竞争与在线对比、论文两log/代码合并分母、test-max选择）、SSD（TKDE2026摘要与公开56e1da63主路径；原图/仅自环共享teacher/student、真实负及在线MSE，正式全文与消融未取得）、IDEAL（旧C1-151，题录摘要、99c4b284转导主代码；共同边正、其他真实节点负的计数归一BCE，实际结构重构主目标，邻近参考）。[MERIT@696ec827](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/696ec82779e3f449533fd14c8ad253ba81435cc8/research/w005_methods/MERIT.md)、[SSD@b04c58cd](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/b04c58cdfd06efbe7c5211d764831514eb2155a4/research/w005_methods/SSD.md)、[IDEAL@21027da8](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/21027da8e114988152d92f8e436521cf878cc88c/research/w005_methods/IDEAL.md)。额外DAMR/TAG2M/cMLPs/GCFormer按证据等级保留，复用旧D&C。R9–R13轻量检查，16份新增图相关资产非16篇全新论文或合规底座，后续提高直接节点级完整原文/作者实证研究比重，仍开放不固定机制。当前30篇图相关论文（含邻近）、3篇跨域、1份H/Z资产；E/F新增CDLG重复与LCN/Str-GCL/DCMSL待总协调归并。未训练、未选题、未构思、未整体综合，只更新F，待总协调按需吸收。

---

## 2026-11-28 — W005-F R14：开放式关联论文拓展

[关联报告](W005_F_R14_OPEN_LITERATURE_EXPANSION_2026-11-28.md)、[F-R14固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/b76d31c6329c8076cb43ec026ccb7e9e08f00a43/research/W005_F_R14_OPEN_LITERATURE_EXPANSION_2026-11-28.md)。恢复共同规范及B/E/F最新目录、复用历史C1及POT完整机制记录。补深Contrast-Reg（TMLR正式全文、原NCE+随机参照方向辅助原始/腐化判别、简单正则对照，官方实现未核）、POT（NeurIPS正式全文与固定ad4910b9 GRACE代码，Z真实身份对比/H平均负差辅助稳定BCE；历史理论索引疑点保留，新增实际边界传播及公开引文图val/test解包次序证据，未复现）、ControlG（ICML2026正式题录及作者稿完整核心、消融；任务状态—计划份额—实际block反馈，原任务池含预测重建、无传统真实身份负，邻近方式）。[Contrast-Reg@9d8cecdd](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/9d8cecddf2526ea821c412171e1981be3aec6cdc/research/w005_methods/Contrast_Reg.md)、[POT@023edae6](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/023edae6e89c5ee96ca84b1fe1c67f9376b8229d/research/w005_methods/POT.md)、[ControlG@8b5f6ca5](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/8b5f6ca563c77aa40e5e0a3d4977bf95983d5afc/research/w005_methods/ControlG.md)。额外GraphSculptor/CAMEL/SNGCL/HAUL/Architecture Matters按证据等级保留，不计深读。三份主文档均有历史关联入口；当前33篇图相关论文（含邻近）、3篇跨域、1份H/Z内部资产。只更新F，不训练、不构思、不选题、不整体综合；下一轮保持开放拓展，提高直接节点GCL与作者实证比重，阶段转换仍由用户决定。

---

## 2026-11-28 — W005-F R14后专项覆盖初步复核（非新精读轮次）

根据用户询问是否仿照困难负/假负专项复核，恢复B专项报告、F/B/E最新目录及历史索引，进行定向外部检索。[覆盖审查](W005_F_COVERAGE_AUDIT_2026-11-28.md)（[固定ea4a7ec2](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/ea4a7ec211294640288edc4b4b1d4593a3cdae1b/research/W005_F_COVERAGE_AUDIT_2026-11-28.md)）。独立判断33份图相关资产不能证明核心主题充分覆盖，建立C1–C6可交叉专项地图，发现任务关系、节点任务分配及训练组织的真实证据缺口；记录GraphTCM/AutoSSL/PARETOGNN/WAS等相关脉络及其任务边界，WAS为fine-tuning邻近；补接Architecture Matters/InfoGCL/UGCL2022等历史入口及B统一基准、E ASP2023/2025共享证据，纠正GraphSculptor粒度。未新增单篇文档或精读轮次，不宣布穷尽。将下一项从泛化开放拓展改为按核心主题专项覆盖补强（先C1/C2，其他专题保留可调整），仍在论文研究阶段。不进入综合、构思、正式选题或训练；仅F更新，待总协调按需吸收。

---

## 2026-11-28 — W005-F R15：C1/C2专项补强第一组

恢复共同规范、专项覆盖审查及B/E/F目录；补核PyGCL统一基准Table4a、目标与对象的比较（B资产复用，F报告记录补充），新增Architecture Matters（正式原文/固定612131e6核心代码）、UGCL ICDM2022（作者稿/406840a1训练读出）、GraphTCM（作者稿/e742bda7任务关系与融合代码）三个主文档。[关联报告](W005_F_R15_C1_C2_TASK_COVERAGE_2026-11-28.md)（[固定4b4c5f7b](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/4b4c5f7b075a563789a8a96360b7db19b6ea45e6/research/W005_F_R15_C1_C2_TASK_COVERAGE_2026-11-28.md)）。实际增量为架构隐式职责、真实范围参照及定向任务迁移能力/表示组合的区别；保留作者对照预算、代码实现与论文评价差异、真实类数初始化及最终IEEE全文缺口，未运行。均有历史/上轮入口，不称三篇首次发现。专项覆盖报告追加R15，C1/C2仍未充分；下一轮重点C2第二组，追GraphTCM/ControlG脉络补AutoSSL/ParetoGNN及直接GCL协作证据，C1待核及C3–C6保留。现36篇图相关论文（含邻近）、3篇跨域、1份H/Z。未训练、构思、选题、整体综合；仅F更新。

---

## 2026-11-28 — W005-F R16：C2任务协作第二组专项补强

恢复R15与C1–C6覆盖审查、B/E/F最新目录；沿GraphTCM作者对照补深AutoSSL（ICLR2022正式全文+固定a136cfdd代码；五任务、伪同配代理、CMA-ES/元梯度）和PARETOGNN（ICLR2023正式全文+固定e6092b0a代码；五任务、共享encoder梯度MGDA、MI-NSG真实节点负）。[AutoSSL@97d009e6](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/97d009e66bd0cd0b3cb6b5feb58a4ef007eca3ae/research/w005_methods/AutoSSL.md)、[PARETOGNN@5ea1aa45](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/5ea1aa45dfba809f797fe17109f7594597c972fe/research/w005_methods/PARETOGNN.md)；[关联报告](W005_F_R16_C2_TASK_COLLABORATION_2026-11-28.md)（[固定23762907](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/2376290723f63bf6ccceadfc0b0d77c68f001fcb/research/W005_F_R16_C2_TASK_COLLABORATION_2026-11-28.md)）。区分GraphTCM跨任务探头与后融合、AutoSSL全局结构代理任务权重、PARETOGNN每步共享encoder梯度协调、CurGL逐节点任务切换、ControlG时间block分配；这些不等价。AutoSSL/PARETOGNN均为一般图SSL邻近方法，且任务池非纯传统节点负GCL；PARETO代码小图split与论文文字不一致，均未运行。复用直接GCL资产MERIT/Contrast-Reg/POT/Str-GCL/HAGCL/CurGL及E ASP/AMPGCL，C-AFGCL/EA-MGCL仍待完整证据。C2未判充分，下一轮回到直接GCL任务协作，核任务负池/标签类数/共享梯度/读出和作者匹配消融。当前38篇图相关文档（含邻近）、3篇跨域、1份H/Z。未训练、未选题、未构思、未整体综合；仅更新F。

---

## 2026-11-28 — W005-F R17：C2直接节点级GCL多任务协作第三组

恢复R16、C1–C6覆盖地图及B/E/F最新方法目录；补核C-AFGCL正式出版方摘要/引言/框架片段（局部邻居正与其他节点真实负、全局传播补全、属性重建）及MS-CIA作者摘要/正式题录（subgraph/graph/node三粒度目标、injective node augmentation），新增两份部分证据单篇文档：[C-AFGCL@34f119cc](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/34f119cc6054aef442a7a03f0904bddf60f6bf82/research/w005_methods/C_AFGCL.md)、[MS-CIA@a7ffcbcd](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/a7ffcbcd9714c5a128bb06561b79e31d5c7d6b91/research/w005_methods/MS_CIA.md)。复用E的EA-MGCL审查，补充ScienceDirect正式出版页对attribute masking/edge dropping、multi-layer information weighting encoder augmentation及node/node-community/community三任务的增量证据，不重复建档或修改E。对照MUSE、ASP/AMPGCL、MERIT、Str-GCL、Contrast-Reg、POT、HAGCL、CurGL、MHGCL-HA等现有直接GCL资产，区分同ID多视图、不同粒度任务、主对比+辅助目标、逐节点任务切换；尤其MHGCL-HA多头默认仍是同一身份InfoNCE，不能视为独立多任务。C-AFGCL/MS-CIA全文、公式、代码、负池及冻结读出未核；EA-MGCL社区数/正负池/类数/联合梯度/冻结评价仍未知。C2未判充分。未运行实验、未选题、未提出方法候选、未整体综合；仅更新F。当前40篇图相关文档（含邻近/部分核查）、3篇跨域、1项H/Z。下一项R18：局部/全局/多尺度直接GCL任务的引用脉络与完整负池补强。


---

## 2026-11-28 — W005-F R18：局部/全局/多尺度任务组织关联拓展

[关联报告](W005_F_R18_LOCAL_GLOBAL_MULTISCALE_TASKS_2026-11-28.md)。新增 HyperGCL（IJCNN2025 完整 arXiv：属性/局部/全局三视图、三项跨视图节点级对比任务、共享 NetCL 多正样本与真实节点负样本；但总目标含真实标签 CE，非严格无监督）；新增 MDGCL-Multiple Diffusion（Neural Processing Letters2024 完整原文：PPR/Markov 扩散进入视图、单一 local-local 节点 InfoNCE、真实节点负样本、冻结 L2 Logistic Regression），并纠正其与 B 分支 MDGCL-Model Discrepancy 的缩写冲突；新增 MHVGCL（多跳视图同身份对比，全文/代码及精确负分母待核）；新增拓扑保持图/超图 GCL（附录 A 显示单一节点级跨视图目标+结构敏感项，主文/完整训练协议待核）。补充同组 UniGCL/SDCL/MHGCL-HA 研究线，不将作者重合误判为直接引用链；确认 SMHCL 明确引用 MHVGCL，但其方法总目标含真实标签分类损失，与实验节“无监督表示后接LR”存在矛盾，已更新单篇文档。复用E的SLGGCL/M3SGCL/MTGCL与EA-MGCL审查，不重复建档。C2仍未判充分，核心缺口转为SLGGCL、M3SGCL、MS-CIA、EA-MGCL的完整任务对象、负池、标签使用和冻结读出。新增4份图相关方法文档，当前44份图相关文档（含邻近/部分证据）、3份跨域及1项H/Z资产；未训练、未构思、未选题、未整体综合。下一轮R19继续逐篇补证，仅F更新。


---

## 2026-11-28 — W005-F R19：直接多粒度 GCL 任务对象与负池补证（部分完成）

[关联报告](W005_F_R19_MULTIGRANULAR_TASK_OBJECTS_2026-11-28.md)。补查SLGGCL（E主文档复用）：出版页明确local-local与local-global两项MI关系，但精确对象/估计器/真实节点负池未核；M3SGCL（E主文档复用）：确认multiple structure views、sampled subgraph sets、high-order/global views、online/target、multi-path subgraph-level loss，作者既称减少negative pairs依赖又称构造positive/negative pairs，不能视为negative-free，具体负池和EMA/读出未知；MS-CIA（F文档更新）：作者摘要三粒度任务，二级survey同时列InfoNCE node-instance和JS node-graph判别，提示混合目标可能性但不作为原文公式证据；EA-MGCL（E旧审查复用）：出版社页面增量确认community center matrix、density-based与pooling community contrastive tasks，社区数/算法/真实节点负池/梯度仍未知；SDCL补正式IJCNN2025题录/DOI，全文代码未得。更新MS-CIA文档、F方法目录和C2覆盖地图。R19部分完成，未把任何摘要或二级分类当作完整机制，不训练、不构思、不选题、不整体综合。下一轮R20继续拓展节点—图/子图判别及多粒度任务脉络，保持其他任务入口开放。


---

## 2026-11-28 — W005-F R20：节点—全局、节点—邻域与节点—子图任务拓展

[关联报告](W005_F_R20_NODE_GLOBAL_SUBGRAPH_TASKS_2026-11-28.md)。新增DGI、MVGRL、DIMP、DGSI、SPAN、MVMI-FT、GMI/GMI++、SubG-Con八份F主文档；HCHSM复用B分支既有主文档，不重复建档。核查DGI单图corruption负patch、MVGRL双视图对称node-global MI、DIMP沿用DGI目标但改message passing、DGSI的global/local-neighborhood/structural三组目标、SPAN的谱增强node-global目标、MVMI-FT多视图/common local-global与结构重构、GMI/GMI++的node-support-graph细粒度MI及PPMI扩展、SubG-Con中心节点—context-subgraph错配比较。明确区分corruption/product-of-marginals负样本、错配node-subgraph负对、非边重构负对与传统真实节点InfoNCE负样本。本批大多数方法不保留传统节点级干净负样本；DGSI/MVMI-FT/GMI含重要结构重构项；GMI和MVMI-FT公开代码存在test-selection边界。R20完成本轮选定文献簇的补强，但F整体覆盖和C2仍未完成。更新方法索引、C2覆盖地图、STATE及main共享研究基础。未训练、未构思、未选题、未整体综合。下一轮R21继续扩展子图、全局与层次关系学习，并寻找保留真实节点负样本的跨尺度GCL。


---

## 2026-11-28 — W005-F R21：节点—邻域/子图、多图 local-global 与层次任务拓展

[关联报告](W005_F_R21_NODE_SUBGRAPH_GRAPHLEVEL_TASKS_2026-11-28.md)。新增G-Zoom、HDMI、DCLN、HeGCL、InfoGraph、SUGAR六份F单篇文档；InfoMotif复用E分支主文档。G-Zoom三尺度任务中仅micro保留真实节点负样本，meso/macro使用corruption；DCLN代码含DGI node-global、rank-selected真实节点负样本和feature-dimension对比，完整论文正文待补，发现平方cosine排序与高阶正关系未屏蔽的实现边界；HDMI三种MI目标均使用corruption；HeGCL实际预训练是outline-node与meta-path-node跨视图匹配，负样本为其他真实节点错配，graph-level是下游readout；InfoGraph为多图graph-level local-global MI，负对象是其他图summary；SUGAR和InfoMotif包含监督训练/标签依赖，不计严格无监督方法。更新F单篇目录、literature索引、C1–C6覆盖审查、STATE及main共享研究基础。R21完成指定文献簇，不宣称C1/C2覆盖充分；未训练、未构思、未选题、未整体综合。下一轮R22继续扩展跨尺度节点任务与多图层次对比脉络。


---

## 2026-11-28 — W005-F R22：跨层节点任务、节点—子图多目标与多图层次任务拓展

[R22固定报告](W005_F_R22_CROSS_SCALE_NODE_AND_MULTIGRAPH_TASKS_2026-11-28.md)。新增GraphLoG单篇方法主文档；补强LCN正式论文全文与作者固定代码；复用E分支LS-GCL、MSSGCL及InfoMotif，不重复建档。

本轮主要证据：
- LCN（Neurocomputing2026）：同节点浅层/深层为正，其他节点两层表示均为负；基础LCN不依赖外部图增强，冻结Logistic Regression评价。正式论文是单一跨层身份任务；作者代码额外有原始属性到浅层的辅助对比项，且论文10/10/80与固定代码10/90评估划分不同。
- LS-GCL（Neural Networks2024，复用E资产）：PPR语义子图节点表示、子图池化表示和全图节点表示之间有三组margin-triplet关系；三组负样本均为其他真实节点的对应表示。作者使用少量标签微调；Eq8–10为positive-minus-negative形式，正文称最大化共同信息，但无代码确认实际优化方向。
- G-Zoom（R21资产复用）：micro真实节点负、meso/macro corruption负；三尺度任务联合训练。
- DCLN（R21资产复用）：DGI node-global、rank-selected真实节点node-level DCCM和feature-dimension DCCM；完整正文仍待补。
- GraphLoG（新F主文档）：多图graph-level graph-instance、同图中心subgraph-instance及层次prototype global-semantic；代码确认intra/inter/prototype目标，未调用定义的gl_NCE helper；下游微调GNN，不是冻结节点分类。
- MSSGCL（E资产复用）：多图graph-level global-global、global-local和local-local对抗目标；同图不同local views不一律作为正样本。
- HeGCL完整正文和G-Zoom作者代码仍未取得；MS-CIA仍只有部分证据。AdaGCL+只作为摘要级新线索，未判其负样本与标签协议。

更新F单篇方法目录、C1–C6覆盖审查、STATE及main共享研究基础。R22显著补充跨层节点身份比较与三组跨尺度真实负关系证据，但C1/C2仍不能判覆盖充分；C3–C6仍开放。未训练、未构思、未选题、未整体综合。下一轮R23继续单图节点级跨尺度任务及真实负关系组织研究。


---

## 2026-11-28 — W005-F R23：逐节点样本/任务分配与训练动态组织拓展（部分完成）

[R23固定报告](W005_F_R23_NODEWISE_TASK_ROUTING_AND_TRAINING_DYNAMICS_2026-11-28.md)。新增NHGMI、DiGCL、AdaGCL+三份单篇主文档；复用CurGL、AutoSSL、GraphTCM已有文档。

- **NHGMI（KBS2024）**：异构图meta-path/schema多视图；每个节点按相似度矩阵选择top-num_pos正样本与sim<=0真实节点负候选，损失同时包含inter-view和intra-view项。它是逐节点样本集合选择，不是任务类型分配。get_hybrid_sim依赖缺失，rank_ratio/num_real_neg等代码参数未在当前主路径使用；最终只读meta-path聚合表示，schema分支只参与训练；validate使用test指标选择checkpoint，存在test leakage。
- **CurGL（IJCAI2025，F-R4复用）**：按节点熵在身份判别和簇中心判别间分配任务；真实节点负样本只用于身份判别子集，后期可能全部切换到簇中心任务；k来源、代码和冻结线性读出仍未知。
- **DiGCL（NeurIPS2021）**：有向图上按Laplacian perturbation强度在训练时间轴逐步切换同一节点InfoNCE任务；同一encoder顺序复用，不是逐节点任务分配。论文Eq12使用跨视图其他真实节点负样本；默认代码semi_loss实际使用同视图其他节点负样本，需区分论文与实现。
- **AutoSSL（F-R16复用）**：共享encoder多任务，ES/元梯度依据伪同配性代理调整全局任务权重；不是逐节点任务分配或时间课程。
- **GraphTCM（F-R15复用）**：独立任务表示之间估计迁移相关性，再训练后融合；不是共享encoder的联合多任务训练。
- **AdaGCL+（TPAMI2025）**：正式摘要及作者SAINT/Cluster-GCN代码已核；代码使用真实标签构造正负mask并优化分类CE，loss变化调节edge-drop rate。属于监督动态增强，不是无监督任务调度。

更新F方法索引、C1–C6覆盖审查、STATE和main共享研究基础。C5/C6得到实质补强，但普通同配属性图上同时满足无标签预训练、真实节点负样本和冻结线性评价的逐节点任务分配/动态组织方法仍不足；C3/C4也未完成。MS-CIA、DCLN、HeGCL全文仍未取得，AdaGCL+全文仍未取得。R23部分完成，未训练、未构思、未选题、未整体综合。下一轮R24继续逐节点任务组织并扩展C3/C4。


## 2026-11-28 — F-R24：跨尺度表示职责与多层次任务开放拓展（部分完成）

- 新增单篇文档：MUX-GCL、h-GCL、UGT-GCL、USAF-GCL；证据等级分别为正式全文+作者代码静态核查、摘要/算法预览、摘要级、摘要级。
- MUX-GCL完整核查跨层比较、PAE真实节点负样本软加权、最终读出及作者代码缺失依赖/配置、默认权重与test-selection问题。
- 复用E分支Community-CL、MLGCL、DPCAC、MTGCL、M3SGCL、Injective Multi-Scale GCL；复用B分支CGDS；复用F-R13 DAMR，不重复建档。
- C3实质补强；C4补充跨层effective patch和node/local/global候选；C5没有新增已完整核实的逐节点任务分配；C6增加target更新、样本课程、全局结构动态调整等不同证据。
- R24部分完成；不进入方法构思、整体综合、实验或Suitable修改。下一项R25继续C3/C4开放拓展并保持C5/C6查漏。


## 2026-11-28 — F-R25：表示空间分工、群体原型任务与逐节点邻居正样本组织（部分完成）

- 新增[MLG-CPC](w005_methods/MLG_CPC.md)：IJCAI2023完整论文/公式/算法/消融核查。区分feature-level MSE/orthogonality、prototype-level ProDisc及cluster-level assignment/statistics consistency；作者以真实类别数K设置cluster predictor输出，最终返回cluster assignment，不是冻结节点分类，也没有标准节点embedding负池，作为C3/C4邻近参考。
- 新增[GCL-GATH](w005_methods/GCL_GATH.md)：IJMLC2025正式摘要、Figure1/2和Algorithm1预览。使用拓扑/属性联合选择邻居正样本，并为边分配不同增强权重；作者仓库当前只见ZIP，未检查源码，精确负池、类数及冻结读出待核。
- 复用E分支MCGRL完整文档，不重复建档。对照其global/local节点表示、SIoU群体匹配与MP1/MP2真实节点负样本；同时保留K-means真实类别数和半监督评价边界。
- 与LCN、MUX-GCL、h-GCL、C-AFGCL等F资产比较，区分跨层身份任务、node/local/global对象、prototype/cluster空间和邻居正样本选择。
- C3增加分空间表示职责证据；C4区分prototype/cluster assignment与global/local node对象；C5补充邻居正样本选择候选；C6补充边级自适应增强候选。R25部分完成；未进入方法构思、整体综合、选题、实验或Suitable修改。下一项R26继续寻找项目约束下的多对象节点级GCL。


## 2026-11-28 — F-R26：真实节点负样本下的逐节点关系组织、跨阶段表示与替代比较对象（部分完成）

- 新增ML²-GCL（ICML2025）完整论文/公式/作者代码静态核查：单视图，k-hop邻居正样本由LLE闭式解赋权，其他真实节点作均匀负样本，冻结Logistic Regression评价。节点分类实验k=1。代码有负样本对角线未显式排除、零权重正候选落入负补集、best_loss未更新等实现边界。
- 新增UGCL（IJCAI2025）完整论文/公式核查：同一pair uncertainty矩阵同时控制多尺度增强图的边保留和真实节点负样本权重；K-means簇数选择未说明，U_ij公式与解释文字的sigma索引不一致，增强邻接对称化待核；未找到作者代码。
- 新增M3P-GCL（AAAI2025）完整论文与公开代码静态核查：priority/supporting两种节点表示通过同一节点身份InfoNCE对齐，保留同视图/跨视图真实节点负；但代码用真实标签计算edge homophily并选择view role，违反无标签预训练。
- 新增SAGCL（AAAI2026）完整论文与不完整作者代码静态核查：TAG中NodeMoE逐节点专家融合、FT/FP/LLM阶段对齐、shuffle真实节点负，最终读出GNN FP表示；不是通用属性图方法，代码缺文件/硬编码路径，project_embeddings在forward内新建未注册Linear层。
- 新增GRASS（IJCAI2025）完整论文、理论、实验与作者代码静态核查：node-attribute inclusion/non-inclusion自对比，理论上通过二部图两跳关系隐式关联节点，但没有传统node-node负；公开代码冻结拓扑/PPMI投影、decoder更新不影响get_emb读出，且随机负采样未排除已存在包含边，存在严重论文—代码差异。
- 复用B分支SGCL和E分支NCLA主文档，不重复建档；复用C-AFGCL、h-GCL、GCL-GATH、MUX-GCL、LCN等F资产。
- C3增加训练参照/最终读出不对称和节点/属性表示来源；C4区分priority/supporting、FT/FP/LLM及node-attribute对象；C5补充LLE正样本权重、pair uncertainty和NodeMoE节点级专家来源；C6补充同一不确定性跨视图构造与负样本损失的协同。
- R26部分完成；未进行方法构思、整体综合、选题、实验或Suitable修改。下一项R27继续寻找真实节点负样本下的多对象节点级GCL，并查补项目约束。


## 2026-11-28 — F-R27：节点身份任务与群体级判别任务的共同组织（部分完成）

- 新增SCGAT（Chaos, Solitons & Fractals 2026）部分证据主文档：ICP/ICD同节点InfoNCE、ICD节点到ICP社区中心CE、hub正则；K-means簇数、真实节点负池、完整公式/作者代码与冻结线性读出待核。
- 复用E分支IGCL-CS主文档并进行跨方向作者代码补核：METIS分区比例不依赖真实类数，但用群体centroid负样本替代传统节点负样本；新发现target EMA更新方向与论文相反，target encoder被冻结未更新，EMA实际更新online encoder；同时确认群体邻接对角、loss广播和test-selection边界。补充已写回E分支IGCL_CS.md、索引和LOG。
- 复用E分支gCooL、DPCAC、GraphAD-CMCL、CCCL，不重复建档；重新核查cMLPs（F-R13筛查）完整论文，确认edge/feature/node-shuffle三粒度目标共享MLP，但总loss含真实标签CE，node shuffle使用类内/类间概念，不是无监督GCL。
- 形成群体级学习角色区分：node-to-community成员对齐、community-community负竞争/邻接、node/community graph跨层视图、node-to-global对象判别不能混称。gCooL/DPCAC保留节点真实负但原配置依赖真实类别数；IGCL-CS不依赖真实类数但替代节点负；SCGAT可能保留node InfoNCE并加node-community CE，但负池/K待核。
- C3/C4/C5获得实质补充，C6区分每epoch观察重采样、固定分区和训练课程。R27部分完成，C1–C6仍不宣布覆盖充分；下一项R28继续寻找未知真实类别数下保留节点负样本的群体任务GCL。
- 未进行方法构思、整体综合、选题、Suitable实验或训练。


## 2026-11-28 — F-R28：未知K、真实节点负样本与多层次对象任务（部分完成）

- **跨分支关键复用：S3-CL（E分支）**。重新核对AAAI正式PDF §3.2–3.3、§4.1–4.2，确认DPMM推断未知原型数量；结构对比的负样本从分配到不同伪原型的真实节点中选择；语义项以所属原型为正、所有原型进入softmax分母，直接更新共享encoder；论文报告独立Logistic Regression linear evaluation。E分支已有作者代码审计表明公开main脚本不执行论文完整DPMM/跨尺度路径。本轮补充已写回E分支S3_CL.md及E索引。
- **新增RGC（ACM MM2023）**：正式论文及作者代码静态核查。节点InfoNCE保留其他真实节点负；RL在2–10候选范围选择K，cluster KL更新encoder，node/cluster state与reward训练K策略。代码每轮用NMI选择best K，最终仅聚类评价。
- **新增MHGC（IPM2025）**：出版社摘要及作者代码静态核查。node-node、node-subgraph、subgraph-subgraph三种对象级对比任务共享模型，BMM调节pair权重；cluster_num从真实标签唯一值取得，聚类评价每epoch按ACC选优。
- **新增RCLG（IJCAI2026）**：正式全文与作者链接代码静态核查。多尺度local attention与global cluster prototype attention共同塑造节点表示；InfoNCE保留真实节点负，但代码K取真实类别数且含邻接BCE，原型是注意力上下文而非独立prototype contrastive loss。
- **补充MSCH/HALO/CGEN**：仅有2025–2026出版页摘要/章节片段，负池、K规则、冻结读出待核，保留检索线索，不计完整资产。
- **修正R27判断：** R27未将E分支S3-CL重新放入“未知K+真实节点负”交叉问题，导致“尚无已核方法”的表述过宽。S3-CL论文已经提供DPMM未知K、伪原型筛选真实节点负、node-to-prototype语义目标及linear evaluation；RGC提供RL动态K与node InfoNCE并存的另一种机制。后续不再把这一宽泛组合称为研究空白。
- R28新增3份单篇方法文档，更新F索引、覆盖审查、STATE；更新E分支S3-CL主文档/索引。未进行方法构思、整体综合、选题、Suitable实验或训练。R28部分完成；下一项R29沿不同群体作用路径继续拓展。


## 2026-11-28 — F-R29：定向覆盖补强与阶段重新评估（部分完成）

- 新增**HALO（IJAR2026）**单篇方法文档：作者代码静态核查确认cluster assignment关系与instance similarity共同调节node-level pair logits；同一节点跨视图为正，其他真实节点仍在负样本分母；另有Sinkhorn swapped-assignment consistency。K按数据集类别数预设，最终聚类评价。
- 新增**CGWD（KBS2026）**单篇方法文档：node-level以同节点跨视图为正、其他pseudo-cluster centroids为负；cluster-level比较跨视图同中心与不同中心。没有传统其他真实节点embedding负。代码K按数据集类别数预设；high-confidence索引静态疑似只取首个节点，导致后续多群体更新可能跳过。
- 新增**MSCH（ASOC2026）**部分证据单篇文档：graph-to-node与node-to-node任务；高置信伪簇指导正负样本及难度权重；先graph-to-node，后加入node-to-node与self-supervised clustering。精确分母、K、冻结读出和作者代码未核。
- 重新审视F阶段：R1–R29已形成C1–C6覆盖地图和多种学习方式，F仍属于W005整体路线A部分，尚未完成F方向内部整合；但已不适合继续无边界开放搜索。C1–C6均有足够证据启动方向内整合，同时保留C5/C6直接合规实例不足、若干论文实现/评价不完整等缺口。
- **阶段调整：** F下一项不再是R30泛化论文拓展，而是F-S3.1统一学习任务地图。按anchor、positive、negative、denominator、共享encoder、梯度路径、最终readout组织不同学习方式；将C1–C6映射到地图并标注证据等级。整合中发现真实关键缺口再定向补核。
- R29固定报告：[W005_F_R29_TARGETED_COVERAGE_AND_STAGE_REASSESSMENT_2026-11-28.md](W005_F_R29_TARGETED_COVERAGE_AND_STAGE_REASSESSMENT_2026-11-28.md)。更新F索引、覆盖审查、STATE。未进行方法构思、选题、Suitable实验或训练。


## 2026-11-28 — F-S3.1 R1：统一学习任务地图骨架与代表方法压力测试

本轮依照F-R29阶段复核启动方向内部知识整合，不再开展R30式宽泛论文拓展。新增两项正式成果：
- [统一学习任务地图骨架与代表方法压力测试](W005_F_S3_1_R1_MAP_SKELETON_AND_PRESSURE_TEST_2026-11-28.md)：七个过程环节——图信息/观察、表示生成、学习要求与比较对象、候选与实际参与、目标函数与任务组合、训练组织与参数更新、最终表示与读出；关系/分配、节点参与和时间调度作为跨环节控制机制。
- [任务—机制对应矩阵](W005_F_S3_1_R1_TASK_MECHANISM_MATRIX_2026-11-28.md)：记录FB-GCL、RELGCL、S3-CL、MHGC、HALO、CurGL、DiGCL、GraphTCM八种主要压力测试方法，并调用E分支gCooL作跨W补充。

本轮形成的关键区分：
- 学习任务、任务条件、控制机制和表示来源是不同记录单位。
- 比较对象单位、候选集合、实际分母、pair权重和独立目标不能合并。
- 多视图不自动等于多任务；DiGCL不同扰动强度是同一身份目标的不同任务条件。
- S3-CL的伪原型过滤真实节点负、HALO的assignment-aware pair-logit weighting、节点—原型独立目标是不同作用位置。
- CurGL逐节点任务路由不同于DiGCL全局时间课程。
- GraphTCM独立任务预训练后融合不同于共享encoder联合多任务反传。
- P/N模板不适用于RELGCL集合相对比较、assignment consistency或GraphTCM任务关系估计等所有目标。

地图骨架通过初步压力测试，但全量F资产映射尚未完成；R1只测试8种主要方法和1个跨W补充，不宣称C1–C6覆盖充分。本轮未进行F-S3.2实质比较、方法构思、选题或实验。下一项F-S3.1 R2：按F索引映射全部已有资产，按任务/控制/表示拆分记录，只有具体证据缺口才定向补核。


## 2026-11-28 — W005-F F-S3.1 R2：全量已有资产映射

完成F本地84份方法/项目资产的首轮任务—机制映射，并将F研究中实际调用的B/E跨W共享资产纳入对照。正式成果：
- [F-S3.1 R2全量学习任务—机制对应矩阵](W005_F_S3_1_R2_FULL_TASK_MECHANISM_MAP_2026-11-28.md)
- [F-S3.1 R2映射复核报告](W005_F_S3_1_R2_MAPPING_REVIEW_2026-11-28.md)

本轮恢复main共同指导、W005整体研究路线、F STATE/LOG、C1–C6专项审查、R1地图与矩阵、F方法目录及实际调用的B/E主文档。没有重新精读全部84份论文；以已存在单篇主文档、关联报告、原文/代码证据状态为依据进行映射，未知内容仍保留未知。

统一矩阵将学习任务分为节点身份、节点间关系、node-context、node-group/prototype、node-attribute、分配/分布约束、结构/属性辅助目标、任务关系与后融合；控制机制分为候选选择、pair贡献、逐节点任务路由、时间/阶段组织、任务权重/梯度协调、关系估计/反馈。逐资产另记表示共享、online/target职责和最终readout。

本轮形成的重要判断：
- 多视图、多头、多hop不自动构成多个独立任务；MDGCL、DiGCL、MHGCL-HA、MUX-GCL等必须按实际目标区分。
- 群体关系可筛选节点负候选（S3-CL）、改变节点pair logits（HALO）、增加node-to-community目标（gCooL/DPCAC）、改变节点任务（CurGL），或替代节点负对象（CGWD/IGCL-CS）；这些作用位置不同。
- corruption negatives、真实节点embedding negatives、prototype/centroid negatives、错配subgraph negatives及其他graph-summary negatives不能混称。
- 样本选择、pair权重、节点任务分配、全局课程、任务权重/梯度协调及分时block调度是不同控制层级。
- C1–C4已有较广的学习方式证据；C5/C6有实质机制覆盖，但满足项目全部约束的直接证据偏弱。
- 发现F/E间DCMSL、LCN、Str-GCL、SubG-Con等文档存在重复或共享归属，待W005总协调确认唯一主文档；本轮未改动E/B分支。

R2目标完成。没有新增论文、实验、方法候选或正式选题。下一项F-S3.1 R3：选取不同机制的代表资产反向压力审查统一地图，检查任务/条件/控制/表示来源、负对象、梯度路径及读出是否误分类；仅对影响判断的具体缺口定向补核。


## 2026-11-28 — F-S3.1 R3：统一学习任务地图反向压力审查

固定报告：[R3反向压力审查](W005_F_S3_1_R3_REVERSE_PRESSURE_AUDIT_2026-11-28.md)。本轮不新增论文、不重映射84份资产，而以不同机制的已有方法反向检查R1七环节地图和R2任务/控制索引。
- 压力样本覆盖MUL/COIN、DGI/MVGRL/G-Zoom、NHGMI/ML²-GCL/HALO、S3-CL/DCMSL/CGWD、AutoSSL/PARETOGNN/ControlG、GraphTCM/MHGCL-HA/MUX-GCL。
- 确认任务/任务条件/控制机制/表示来源四种记录单位有效；多视图、head、hop不自动等于多任务。
- 确认候选筛选、pair贡献、逐节点任务路由、全局时间条件、任务权重/梯度协调和独立预训练后融合不同。
- 负对象索引补充N-edge和N-feature，并要求N-context继续细分node-subgraph、node-global、graph-summary。
- R1七环节骨架通过反向审查，应理解为带反馈边的多维过程图，不增加新的顺序阶段。
- R3完成后进入F-S3.2，不开展方法构思、选题或实验。

## 2026-11-29 — F-S3.2 R1：学习对象与关系信息作用位置比较

固定报告：[R1任务对象与关系控制比较](W005_F_S3_2_R1_TASK_OBJECTS_AND_RELATION_CONTROL_COMPARISON_2026-11-29.md)。

本轮先比较同一身份任务在不同表示来源上的组织，与真正改变比较对象的多粒度任务；再比较群体关系分别进入负候选、pair贡献、独立群体目标、逐节点任务路由和负对象替代的差别。
- LCN、MHGCL-HA、MUX-GCL、MDGCL、Sp2GCL说明多层/多视图/多编码器仍可能只是同一身份比较任务，但实际负分母、共享梯度和最终readout不同。
- G-Zoom有micro/node identity、meso/node-neighborhood、macro/node-subgraph三项任务，但只有micro明确使用真实节点负；DGI/MVGRL的node-global使用corruption negatives，不能与采样子图任务混称。
- S3-CL过滤真实节点负候选并增加node-to-prototype任务；gCooL保留身份负并增加群体任务；DCMSL同时改变pair贡献并增加社区均值任务；HALO改变pair贡献并训练assignment consistency；CurGL逐节点切换任务；CGWD用centroid替代真实节点负。
- 使用A/B属于G1、C/D属于G2的具体节点例子，区分不同机制对候选、分母、梯度和实际比较对象的改变；作者实验和项目适配边界按各自证据单独记录。
- 本轮没有形成正式方法候选、选题或实验结论。

目标达成：F-S3.2 R1完成。下一项R2比较多任务联合反传、交替更新、EMA/target、MGDA梯度协调、block级时间调度、独立任务训练后融合及最终readout。继续只调用已有主文档，关键梯度/optimizer/readout缺口才定向补核。


## 2026-11-29 — F-S3.2 R2：训练协调、梯度路径与最终读出比较

固定报告：[R2训练协调、梯度路径与最终读出比较](W005_F_S3_2_R2_TRAINING_COORDINATION_GRADIENT_PATH_AND_READOUT_2026-11-29.md)。

本轮复用F/B/E既有单篇方法资产及Suitable历史结果，不新增论文池。重点比较gCooL、DCMSL、S3-CL、MERIT、LCN、MUX-GCL、CaliGCL、FOSSIL、MUSE、ASP、AutoSSL、PARETOGNN、ControlG、GraphTCM等不同完整训练组织。
- 区分独立loss共同反传与多个比较项进入同一InfoNCE分母；前者各自归一化后在共享参数处累加梯度，后者通过共同分母相互影响。
- gCooL的DeCA输入detach、community key detach，DeCA主要更新社区中心；DCMSL的社区均值可微，节点/社区目标共同更新表示；S3-CL在M-step联合更新结构与语义目标，E-step/EMA负责原型参照。三者虽都涉及群体，但梯度职责不同。
- MERIT的online承担cross-network和cross-view两类真实节点比较，target不接收梯度、由EMA更新；最终读出为online原图/扩散图GCN表示，不读target。
- LCN/MUX-GCL主要在同一节点身份目标下组织跨层比较；中间层是否进入最终readout与其是否接收训练梯度分开记录。
- CaliGCL、FOSSIL、MUSE交替更新的对象不同；不能把所有双阶段训练都称为两个GCL任务轮流执行。
- AutoSSL的全局loss权重搜索、PARETOGNN的共享encoder梯度合成、ControlG的block时间分配控制位置不同。它们的任务池/评价有预测重建或其他非项目GCL边界，仅作为邻近机制参考。
- GraphTCM先独立训练任务，再估计冻结表示间的线性迁移关系并融合，不存在共享encoder联合梯度。
- MUSE/FOSSIL/ASP/GraphTCM说明最终融合表示是否直接参与对比目标、门控是否单独训练、任务表示是否独立预训练，是不同读出组织。
- 交叉Suitable历史：W004成员辅助与自身属性辅助Cora只差0.0864pp且CiteSeer低于GRACE H；W003关系条件目标改变了梯度但与统一鲁棒方向高度相似、未建立独立分类收益；H/Z/上下文正目标保留正面结果，但不能把整套配置提升归因于单一目标。
- 作者消融支持具体配方，不证明多目标普遍互补或冲突；本轮没有测量新的梯度冲突，也没有运行代码/训练。

目标达成：F-S3.2 R2完成。下一项F-S3.2 R3：将R1任务对象/关系作用位置与R2训练协调/梯度/readout结合，进行完整学习组织综合及作者/项目证据交叉判断，形成有证据的可发展入口；不新增论文池、不构思方法、不选题、不实验。


## 2026-11-29 — F-S3.2 R3：完整学习组织综合与作者/项目证据交叉判断

固定报告：[F-S3.2 R3综合报告](W005_F_S3_2_R3_INTEGRATED_LEARNING_ORGANIZATION_AND_EVIDENCE_2026-11-29.md)。

本轮将R1任务对象/关系控制与R2训练协调/梯度/readout合并，形成五种完整学习组织及四个有依据的发展入口。交叉gCooL、S3-CL、DCMSL、G-Zoom、LCN、MUX-GCL、MERIT、CaliGCL、AutoSSL、PARETOGNN、ControlG、GraphTCM等作者机制/消融，与W001/W003/W004 Suitable历史正反证据。明确作者消融只支持具体配方，梯度改变不自动带来独立分类收益；多视图、多loss、共享encoder和最终融合均需逐项检查。

F-S3.1及F-S3.2 R1–R3完成，达到方向内知识整合可汇合质量。没有新增论文池、具体方法构思、正式选题、Suitable实验或训练。下一步交W005总协调进行B/E/F交叉综合，F分支等待用户决定是否继续深入某个发展入口。


---

## 2026-11-29 — F-S3.3：分支内部质量收尾与发展入口成熟度审查

### 本轮目标

按用户要求暂停W005 B/E/F交叉综合，先把F分支自身做好。检查F方向内部研究是否还有必须补充的内容、四个发展入口是否有明确研究依据、资产映射和仓库文档是否一致，以及当前是否需要继续论文拓展。

### 主要工作

- 恢复F当前STATE、LOG、84份本地方法/项目资产、方法目录README、F-S3.1 R2全量映射/R3反向审查、F-S3.2 R1–R3和F专项覆盖审查。
- 通过GitHub目录实际核对：方法目录有84份本地Markdown资产（不含README），R2全量映射表84项；README覆盖全部84份本地资产。
- 发现STATE仍保留F方向内综合未完成的旧状态、README仍把跨方向综合写作默认下一步、R17和gCooL存在相对路径/跨分支链接问题；已修订当前状态与导航，并修正关键链接。
- 识别DCMSL、LCN、Str-GCL、CDLG等跨E/F重复或共享资产；保留现有记录和归属标记，不在F分支单方面删除或改写E文件。
- 重新审视四个发展入口的层级：A/B主要涉及学习要求与比较对象；C涉及表示职责与最终readout；D是横向训练组织，不是与A/B/C完全并列的研究题目。
- 分别评估四个入口的成熟机制、项目适配、作者证据、Suitable历史约束和进入具体发展前必须回答的问题。

### 主要判断

1. F-R1–R29、F-S3.1和F-S3.2已经达到方向内研究基础要求；不需要再开展宽泛论文扩展。
2. 84份本地资产完成映射不代表84篇均已完整核验或符合项目约束；C5/C6直接项目合规证据仍较少。
3. 四个入口有成熟机制和历史证据，但不是四个互斥或同层级候选；任何入口都没有被证明能稳定改善项目冻结线性分类。
4. 入口C目前最直接对应F“学习任务组织与最终表示职责”的核心问题，且有较丰富的GCL机制证据；但LCN/MUX-GCL/MERIT等仍有跨图、实现或评价边界，不能据此替用户确定方向。
5. 入口D的任务权重、梯度协调和时间调度有成熟邻近机制，但不应先于具体学习任务的价值单独发展；部分参考方法的任务池含预测/重建，不可直接照搬。
6. 当前最合理状态是完成F分支内部质量收尾，保持独立并等待用户选择具体入口；用户已明确暂停跨方向综合。

### 固定报告与仓库更新

- [F-S3.3内部质量与发展入口成熟度审查](W005_F_S3_3_INTERNAL_QUALITY_AND_ENTRYPOINT_READINESS_AUDIT_2026-11-29.md)
- 更新 research/STATE.md：修订当前阶段、历史状态边界及下一步。
- 更新 research/w005_methods/README.md：修订总览、修复R17链接并增加S3.3导航。
- 修正F-S3.2 R2中gCooL到E分支主文档的链接。
- 更新F-S3.2 R3报告：增加用户暂停跨方向综合的后续说明。
- 本轮未修改main、W005总协调或E/B源文件；未新增论文、未提出具体方法、未修改Suitable、未启动训练。

### 下一步

F分支保持独立、暂停宽泛论文扩展，等待用户选择具体发展入口。若用户选择某个入口，再围绕完整GCL方法和必要证据开展具体方法发展；若暂时不选择，当前分支可以保持暂停，不为维持活跃而继续搜索。**不自动开展B/E/F交叉综合。**


## 2026-11-30 — W005总协调R10来源核查：DCLN机制表述修订

W005总协调R3-6 R10对P140 DCLN与DGI/MVGRL、GGD的关系进行代码级复核。修订 `w005_methods/DCLN.md`：
- 明确Readout/Discriminator代码注释借自DGI，但实际配对为原图/PPR两视图之间对称的local-global判别，组织方式更接近MVGRL；
- 区分该分支的特征行打乱corruption negatives与DCCM节点级rank-selected真实节点负样本；
- 补充GGD对DGI/MVGRL的sigmoid(mean(H))摘要近常量分析，以及该机制对DCLN local-global分支的潜在风险；
- 明确DCLN没有进行对应摘要统计，且保留双线性判别器和两个DCCM目标，不能把其完整训练等同GGD。

核查依据为作者公开代码固定提交 `556f57315d0fe11a40aafe014b78102a8792c9dc`；DCLN完整论文正文仍未取得，未运行代码或训练。详细比较及证据边界保留在W005总协调R10报告。该修订不改变F分支已完成/暂停的状态，不开展F方向新研究。

## 2026-11-30 — F分支状态文件整理

将STATE收敛为当前研究定位、已完成工作、主要学习组织认识、资产与证据边界、W005阶段1关系和当前接续。F-R1–R29、S3.1–S3.3详细记录继续保留在LOG和固定报告中；本分支方向内部研究已完成，暂无自动待办。DCLN任务配对方式的R10修订仍以单篇文档和方法目录为准。


## 2026-11-30 — W005阶段1关闭后的分支入口整理

- 将分支README调整为F方向知识资产导航，明确方向内部研究已完成、当前暂停和主要资料入口；
- 将分支AGENTS调整为知识资产分支规则，项目级目标与正式约束统一指向main；
- 将本地RESEARCH_TOPIC、DECISIONS和SHARED_METHOD_DEVELOPMENT改为main权威文件入口，避免维护重复副本；
- 在RESEARCH_GUIDE顶部标明历史指南属性，并修正STATE入口；
- 本轮仅整理导航和连续性规则，未新增论文研究、方法候选或Suitable实验。


## 2026-11-30 — F方向目录最后校正

补充校准F方法目录中的历史R19交接说明和任务角色术语，将通用anchor/key/context表述改为损失计算节点、候选比较对象和上下文表示的参与方式。

本次仅修订表达与历史状态说明，不改变单篇论文事实、作者实验或方向研究结论。


## 2026-12-01 — ASPECT v3 / AlignGate最新版本补核

- 发现arXiv:2604.01878在2026-11-26更新至v3，题名改为*Why Node-wise Gates Fail Without Labels: A Bias–Variance Analysis of Spectral Graph Contrastive Learning*，提出AlignGate。此前ASPECT.md仅记录v2，不能继续作为该arXiv编号的最新版本描述。
- 已核v3完整方法、关键公式、梯度路径、Cora/CiteSeer/PubMed/Amazon-Photo/Coauthor-CS等作者结果及组件消融。v3把门控偏差归因于InfoNCE uniformity对高频通道的偏好，把方差归因于门控权重缩放通道梯度形成的正反馈。
- AlignGate保留两路通道各自的节点InfoNCE（真实其他节点仍作负样本），门控只接受跨观察alignment目标，且门控输入通道表示stop-gradient、同一门控用于两个观察。总目标为通道对比与门控对齐两项，各自更新不同参数组。
- v3把detach通道InfoNCE代价形成门控软目标的heuristic作为对照，报告它降低方差但仍保留偏差；这与v2的policy-target路线相关，不能把两版公式和实验混为一谈。
- 新增[AlignGate_v3.md](w005_methods/AlignGate_v3.md)完整方法资产；将原ASPECT.md明确标记为v2并链接v3；更新方法目录。v3为预印本，作者代码未核、未运行；没有新增Suitable实验或选题。
