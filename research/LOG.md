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

## 2026-11-28 — W005-E 独立工作准备（0轮）

依据[W005整体研究路线](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/W005_RESEARCH_ROADMAP.md)，从W005共同快照 50fb6de6d738c8fcf6787e6767039d5c2f78202c 建立群体与成员关系、多层次表示子工作。STATE已记录首轮关联研究任务、质量判断和汇合入口。继承R1–R4历史成果供调用；本次只建立分工和接续入口，无新文献研究、候选、实验或正式选题。


---

## 2026-11-28 — W005-E R1：节点与群体学习协同

恢复main共同指导、W005总体路线及E状态；建立E1–E4轻量关联研究地图。复用gCooL R4原文/代码，补核HomoGCL原文/固定代码a253ee1a及CSGCL训练/评估代码23a0236c（原文沿用已核历史），形成三种群体实际学习职责与反馈、真实负池、最终读出的关联比较。HomoGCL软分配/显著性可微、k-means中心detach；实际neg含跨视图身份项，与论文Eq9不同。结合W001/W004反例与作者消融，区分实际有效证据和待验证发展空间。详见[报告](W005_E_R1_NODE_GROUP_COLEARNING_2026-11-28.md)（固定提交490b7a23）。首轮任务基本完成，E1非穷尽、E2–E4未完成、无全方向综合或新方法；CSGCL PDF直开受阻，代码只静态核查，未训练。下一项E2从FOSSIL与一项实质相关节点/子图学习方式切入，保留其他入口。更新本分支STATE及待总体整合成果，未改main/W005总分支/Suitable，未正式选题。累计1轮。


---

## 2026-11-28 — W005-E 单篇方法资产组织调整（不新增轮次）
用户要求B/E/F均同步积累重要相关论文的完整方法文档。按[W005共同规范](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/W005_METHOD_ASSET_GUIDE.md)，整理首轮gCooL、HomoGCL、CSGCL（3篇），见[固定资产目录](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/69b501d77eae20fed3d8e2ba87a76f19a6a47a8d/research/w005_methods/README.md)。复用既有报告/原文/代码证据，明确各文档完整机制与未核边界，不冒称新精读、复现、分类增益。关联报告加资产链接，STATE新增接续规则，既有研究轮次和下一项研究任务保持，未新训练、正式选题或修改全局任务。后续读取三个目录去重，主文档归属与共享证据由总协调按实际情况管理。


---

## 2026-11-28 — W005-E R2：成员集合共同学习（GSC→FOSSIL）

恢复main指导、W005路线/资产规范、三分支目录及旧direction-2有关记录；未找到旧FOSSIL专篇。选择FOSSIL原文明确前身GSC开展关联研究，补核两篇原文、固定作者代码与实验表格。新增[GSC](w005_methods/GSC.md)、[FOSSIL](w005_methods/FOSSIL.md)主文档及目录，形成[关联报告](W005_E_R2_SUBGRAPH_MEMBER_COLEARNING_2026-11-28.md)（固定ee5f5ec）。核实GSC共享T及实际GWD用WD计划、缺传统节点负/测试选encoder；FOSSIL保留子图比较并加入真实节点对比、融合gate两步独立更新、代码cost/邻接差异、LRE取最高test；Table3缺同架构node-only、pooling在部分图不弱。关联E1与历史反例，保留重叠群体成员任务及多层读出发展空间，不定新方法。E2首组基本完成，未覆盖其他全部成员组织；部分PDF截图验证受限，用arXiv补核，未运行代码或训练。下一项横向进入E4多层表示形成与读出，E3保留；R3后轻量检查方向覆盖。仅改本分支，待总体整合写STATE，不改main/W005总分支/Suitable。累计2轮。


---

## 2026-11-28 — W005-E R3：多层表示与最终读出，三轮阶段检查

恢复main/W005/三分支资产索引及历史EA-MGCL、MGRD、GL-GCL/LS-GCL记录；EA-MGCL关键全文仍未得。研究S3-CL正式原文和公开主脚本9064e03f、DCMSL出版社预览及端到端代码a8d7a1e；新增[S3-CL](w005_methods/S3_CL.md)、[DCMSL](w005_methods/DCMSL.md)主文档（证据不对称），目录累计7篇；复用F的FB-GCL/H/Z。核实S3-CL原文多尺度投影和H原型任务/动态推断，公开main仅平均输入、自对比、固定KMeans、无EMA实际路径及线性评估；DCMSL可微社区mean+真实节点负、实际delta<1削弱跨组竞争、静态预处理索引疑点及NNI test边界。关联学习对象粒度、表示计算、任务位置与最终读出，结合历史实际证据。详见[R3报告](W005_E_R3_MULTILEVEL_REPRESENTATION_2026-11-28.md)（固定1b29333）。E4首组基本完成，PDF截图/全文部分受限、未运行代码或训练；三轮检查E1/E2/E4首组有实质进展、E3尚待独立研究。下轮E3从DPCAC/IGCL-CS等实际群体形成及任务用途切入，随后按质量进行E内综合。仅本分支，待总协调共享写STATE，未改main/W005总分支/Suitable、未定题。累计3轮。


---

## 2026-11-28 — W005-E R4：群体形成与实际学习用途

恢复main/W005/三分支方法目录及旧EA-MGCL相关核查；研究DPCAC正式预览和固定代码1073eddb、IGCL-CS原文可读版与中型同配代码829891c；新增[DPCAC](w005_methods/DPCAC.md)、[IGCL-CS](w005_methods/IGCL_CS.md)主文档，目录累计9份，复用F的STAR。核实DPCAC双聚类均来自在线表示、交集真实负权、群体目标100/200轮退场后仍用关系、真实类数配置和测试选择边界；IGCL-CS群体替代训练/真实原图读出、成员及邻组目标作者消融、公开(m,1)+(m,)广播分母与粗图项差异、测试选择及真实负缺失。关联前三组与历史实际反例，未定方法。详见[R4报告](W005_E_R4_GROUP_FORMATION_AND_LEARNING_2026-11-28.md)（固定cd25727）。DPCAC全文/消融缺、IGCL-CS截图验证受阻，静态代码未运行，未新训练。四组首轮均有成果，下一项为E方向内综合；发现E/F并行DCMSL重复主文档，记待总协调去重及互补证据，不修改他分支。仅更新本分支STATE、LOG和方法资产，未改main/W005总分支/Suitable、未正式选题。累计4轮。


---

## 2026-11-28 — R4后用户反馈：延后正式E方向综合（不新增实质轮次）

用户指出不应过早进入综合，E方向还有很多论文。独立复核：四组各完成首轮、9份主文档不等于充分覆盖；社区/子图较集中，跨粒度、层次群体、多层表示及成员多对象学习仍有重要缺口。恢复历史机制索引、第三阶段扩展记录并定向核对部分公开论文题录/摘要（2024–2026，另含必要经典）；扩展STATE研究入口及实际R5任务，保留全部既有成果和未核边界，不声称已精读新增论文。R5优先拓展节点—局部群体—更大范围结构关联成熟方法，随后按价值横向深化，用户决定正式综合时机；不以固定组数/轮次/文档数触发综合。同步本分支方法目录和STATE；未改main、W005总分支、其他子分支或Suitable。无正式选题、实验或训练；累计仍4轮。


---

## 2026-11-28 — W005-E R5：节点、局部群体与全图、多拓扑联合学习

按R4后用户反馈继续扩展，未进入正式综合。恢复共同指导及三分支资产、历史LS/GL-GCL；定向检索近期及经典关联论文，核SUBG-CON原文/固定代码8b66f25、LS-GCL v1原文与正式预览（代码404）、MCGRL 2026正式原文及消融（代码/附录未得）。新增[SUBG-CON](w005_methods/SUBG_CON.md)、[LS-GCL](w005_methods/LS_GCL.md)、[MCGRL](w005_methods/MCGRL.md)主文档，LS复用历史核查，累计12份。核SUBG-CON中心/摘要负及实际margin/读出差异；LS三种对象、真实异节点及公式疑点；MCGRL不同拓扑群体SIoU匹配、局部/全局融合、保留真实节点负但预训练真实类数依赖及作者消融。比较完整学习组织，扩展相关论文线索并区分证据层级，详见[R5报告](W005_E_R5_LOCAL_GLOBAL_MULTIGRANULAR_LEARNING_2026-11-28.md)（固定10f676b）。未运行代码、未训练或选题，未覆盖N2N完整期刊版/其他多层学习。下一项R6继续多尺度/层次结构与成员关系，保留其他入口，不将组/轮次/篇数作为正式综合条件。仅更新本分支STATE/LOG/目录及报告，待总协调共享，未改main/总分支/Suitable。累计5轮。


---

## 2026-11-28 — W005-E R6：层次结构与多尺度学习任务

恢复当前STATE、main/W005指导及三分支目录、历史MTGCL/结构熵线索。实核HPoolGCL正式HTML与公开ab39573训练/损失/评价代码、HCL ISWC2022正式稿与关键截图/消融、MTGCL2026正式HTML与历史机制补核；结构熵节点GCL全文仍受限，不推测机制。新增[HPoolGCL](w005_methods/HPoolGCL.md)、[HCL](w005_methods/HCL.md)、[MTGCL](w005_methods/MTGCL.md)，累计15份（证据不同）。核实HPoolGCL实际pool输出/fitness不进loss，仅离散索引、缺自定义池化实现，HiCR/训练态及test选择差异；HCL层内摘要BCE非传统节点负；MTGCL全局真实负与逐结构边任务、原文歧义/消融图差异，代码/最终读出待核。关联三者的实际层次职责，扩展CGCL及结构熵等线索；详见[R6报告](W005_E_R6_HIERARCHICAL_MULTISCALE_LEARNING_2026-11-28.md)（固定eb0fbe0）。无运行、新训练或选题。按用户要求不启动正式综合；下一项R7编码不同层与表示任务，复用F的ASPECT/MHGCL-HA并继续拓展，不关闭其他入口。仅更新本分支、共享成果待总协调；累计6轮。


---

## 2026-11-28 — W005-E R7：编码层与实际表示学习职责

按STATE继续拓展，恢复历史A路线/属性结构研究及B/E/F资产。LCN正式原文与5639096普通/Wide、Str-GCL原文截图及ff89406规则/训练/评价、ASP-adaptive历史原文机制与a6db067现有代码/摘要；新增[LCN](w005_methods/LCN.md)、[Str-GCL](w005_methods/Str_GCL.md)、[ASP-adaptive](w005_methods/ASP_adaptive.md)三份主文档，累计18（非3篇新发现）。LCN Wide恒真条件导致所有图走单向真实节点loss，残差/作者对照边界；Str-GCL标量相消及实际匹配不保证逐成员对应、最终主GNN读出；ASP独立模块内任务/读出及代码权重/评价边界。复用F的MUL/ASPECT/MHGCL-HA/FB-GCL/HZ；定向扩展CGKS等题录，非精读。详见[R7报告](W005_E_R7_REPRESENTATION_LAYER_LEARNING_2026-11-28.md)（固定dd9750a）。2025 ASP全文/消融本轮未重获，代码均静态核查，未新训练或选题。E2/E5仍有明显覆盖缺口，下一项R8高阶成员与跨粒度交互，不提前正式综合。仅更新E分支，跨方向认识待总协调吸收。累计7轮。


---

## 2026-11-28 — W005-E R8：高阶成员关系与跨粒度学习

恢复共同指导、三分支目录及历史TriCL/H²CL记录。补核TriCL AAAI2023原文/截图及22ecbc2主代码、H²CL正式摘要/809bc0b关键实现（原文仍受限），新核普通图PASCAL正式HTML及实验（代码未得）；新增[TriCL](w005_methods/TriCL.md)、[H²CL](w005_methods/H2CL.md)、[PASCAL](w005_methods/PASCAL.md)三份主文档，累计21份（证据不同）。核实三类任务的实际成员负置换及原H正、群体存活；TriCL与H²CL投影/loss尾段完全相同，成员选择/贡献才是实际改动；PASCAL按motif类型聚合但仍仅真实节点身份对比，区分高阶表示来源与独立成员任务。扩展GCHL、DualCL、HyperDepth、HyperCFN（有标签CE）及HAGCL等线索；[R8报告](W005_E_R8_HIGH_ORDER_MEMBER_RELATIONS_2026-11-28.md)固定6292279。未运行代码、新训练或选题，普通图显式成员与集合比较仍有覆盖缺口；R9回普通图N2N含负版本及实质关联多对象，CGKS等保留。正式综合按用户反馈暂缓。仅本分支更新，待总协调吸收。累计8轮。


---

## 2026-11-28 — W005-E R9：普通图节点邻域与集合关系学习

恢复共同指导、三分支目录与历史direction-2记录。核N2N会议/期刊含负及NF/JL/URL、正式正文与预印本表/固定d3df730旧URL代码；核NCLA AAAI2023原文、预印本关键表及f60de4b代码；核跨域QARe ECCV2022正式原文及8a679cd SimCLR/集合正则/冻结评估。新增[N2N](w005_methods/N2N.md)、[NCLA](w005_methods/NCLA.md)、[QARe](w005_methods/QARe.md)，累计24份（23图方法＋1跨域，非全合规）。核实N2N真实类数预训练依赖/聚合路径，NCLA逐成员exp组合与邻居原负关系改变，QARe集合项非逐成员对应、相似度符号有原文依据且公开baseline余弦处理不同。比较先聚合、先比较、集合内部关系与FOSSIL/STAR；扩展待核CGKS、LOCAL-GCL、CL-GCL等，非精读。详见[R9报告](W005_E_R9_NEIGHBOR_SET_RELATION_LEARNING_2026-11-28.md)固定9bcfb64。发现F的LCN/Str-GCL重复主文档，连同DCMSL待总协调处理。无新训练/选题；R10拓展群体层次/跨尺度学习，正式综合暂缓；仅更新E分支。累计9轮。


---

## 2026-11-28 — W005-E R10：群体与个体双粒度共同学习

恢复main指导、共享经验、总体路线及B/E/F目录。CGKS、结构熵编码树GCL、TKDE多尺度注入只核题录/摘要，全文访问受限，按实际证据选择StructComp、DKGCCL及CL-GCL。新增[StructComp](w005_methods/StructComp.md)（ICLR2024全文/fa5d0954 GRACE主代码）、[DKGCCL](w005_methods/DKGCCL.md)（AAAI2026原文/附录/992ba40a同配主代码）、[CL-GCL](w005_methods/CL_GCL.md)（ICML2026正式摘要/4d5ccef5同名公开实现，全文与官方最终对应待核）。区分社区替代实例、真实成员核与群体核共同作用、社区锚点对多个成员；更正DKGCCL简单社区负概括，真实成员贡献并非传统实例任务；实际类数选参、蒸馏与test-max边界。CL-GCL成员标量自归一化恒1、社区正和/负均值，非全部作者实验证明。详见[R10关联报告](W005_E_R10_NODE_GROUP_GRANULARITY_LEARNING_2026-11-28.md)固定26324d1。累计27份（26图相关＋1视觉），未运行、无训练/选题。嵌套跨尺度入口保留，R11拓宽潜在语义因素与多表示分工；不提前正式综合，不恢复D001。仅更新E分支，跨方向认识待总协调。累计10轮。


---

## 2026-11-28 — W005-E R11：潜在语义因素与多表示分工

恢复STATE、main共同基础、三分支最新目录及历史A路线机制索引。新增[CDLG](w005_methods/CDLG.md)（IEEE CYBER2023预印本及32b1c1f主代码补核）、[SMDGCL](w005_methods/SMDGCL.md)（软件学报2026-09-18在线正式全文/关键截图新核）、[DGCL图级](w005_methods/DGCL_graph.md)（NeurIPS2021原文/作者消融，邻近图任务）。CDLG实际CI循环仅最后跨通道项并混入最后节点负，仍有CI梯度而非完整设计；SMDGCL各通道共用匹配关系、部分传统负变正，作者分类与低相关代理非一致，GCLPS错引/源码及冻结边界；DGCL实例条件因素学习与F的ASPECT融合指导不同。复用COIN/E²GCL及旧MGRD（原文仍未得），不重复建档。详见[R11关联报告](W005_E_R11_LATENT_FACTORS_AND_REPRESENTATION_ROLES_2026-11-28.md)固定4ad4dc3。累计30份主文档（非全合规），无运行、实验或选题。下一项R12结构模式的成员群体及实际学习任务，核CTAug节点路径/GCHL等，MHGCL先核任务；保留其他开放入口，不提前正式综合。仅E分支更新，共享证据待总协调。累计11轮。


---

## 2026-11-28 — W005-E R12：结构模式与成员共同学习

恢复STATE/main及三分支目录，复用PASCAL/FOSSIL/Local-GCL/GTCA等。新增[CTAug](w005_methods/CTAug.md)（WWW2024原文HTML、00c5fe1节点路径）、[InfoMotif](w005_methods/InfoMotif.md)（ICDM2020/KAIS2022期刊正文及cca1ffa会议版公开代码，半监督邻近）、[ROSEN](w005_methods/ROSEN.md)（WWW2024原文及关键页截图，无可确认源码）。CTAug群体先验不直接参与群体对比，实际GRACE uniform绕过权重、外层test选择；InfoMotif成员类型辅助任务，代码批次摘要与期刊中心内部实例区别、权重detach及监督阶段；ROSEN ego成员整体关系推断、两环节作者消融、真类数搜索及实际负池/冻结缺口。GCHL/MHGCL全文受限，调整后者研究对象并保留线索。F新增CDLG重复主文档及CI实际证据待总协调处理。详见[R12关联报告](W005_E_R12_STRUCTURAL_PATTERNS_AND_MEMBER_TASKS_2026-11-28.md)固定2987026。累计33份（非全合规），未运行代码或训练，无新题。下一项R13跨来源表示和关系学习协调，不提前正式综合；仅E分支更新。累计12轮。


---

## 2026-11-28 — W005-E R13：跨来源表示与关系学习协调

恢复共同指导、三分支目录及E ASP-adaptive、F FB-GCL/MUL/GTCA/ASPECT。新增[ASP2023](w005_methods/ASP_2023.md)（正式PDF/63ef805代码补核）、[AMPGCL](w005_methods/AMPGCL.md)（2024正式HTML/f90ca32主代码）、[CAMEL](w005_methods/CAMEL.md)（IJCAI2025正式主文，原生多视图邻近，附录/代码待核）；更新[ASP-adaptive2025](w005_methods/ASP_adaptive.md)（正式正文文字镜像、原PDF图表缺口）。修正两代ASP演变：已有属性先组合，2025改自适应/多尺度并去跨模块；AMPGCL辅助关系重叠MSE广播成全局拟合、实际test-max；CAMEL各来源关系分别进入任务，传统身份负及最终读出边界。GCLPS/LineGCL只得预览，保留。详见[R13关联报告](W005_E_R13_CROSS_SOURCE_REPRESENTATION_COORDINATION_2026-11-28.md)固定af13837。累计36份（非全合规），R9–R13轻量进展检查但不进入正式综合。下一项R14群体语义形成与个体区别协同，优先真实普通图完整方法，聚类等仅邻近对照。无运行/新训练/选题，仅E分支更新。累计13轮。


## 2026-11-28 — R13 后专项覆盖审查（非实质研究轮次）

用户要求参照负样本分支进行专题覆盖检查。核对E的36份主文档、R1–R13报告、历史文献索引（210行含200条C1编号记录）、机制索引、B/F共享目录与专项覆盖复核，定向外部检索并核核心引用链。建立[六专题覆盖审查报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/9f2ba70fb86d3b8d0a21a65e950d251c6f9be10d/research/W005_E_TOPIC_COVERAGE_AUDIT_2026-11-28.md)，区分学习问题、证据深度与任务适配。MUSE为已审查目录中未登记的实际遗漏，已核部分原文及FOSSIL比较关系；M3SGCL为新增待核线索；GSCL、EA-MGCL、CGKS、AUAR、GLPACO等有不同程度的旧缺口，GGD等邻近任务不充当真实群体语义竞争证据。判定多成员共同学习、群体间关系最需补强；其余专题仍开放。原R14暂缓但保留为后续A/E语义协同专项；下一项E14-M1，按原文、实际机制和消融补强，不机械扩论文数量。此次不新增实质轮次及方法主文档，仍为13轮/36份，仅修改E分支报告、STATE、LOG和目录导航，不做正式综合、选题或实验。


## 2026-11-28 — E14-M1 多成员共同学习与群体关系专项（第14轮）

按R13后覆盖审查恢复B/E/F资产及RELGCL/STAR/FOSSIL/DCMSL。GSCL v3与RELGCL主要机制、作者和结果高度重合，避免独立计数，早期成员采样实验补核待F归属方吸收。新增[Community-CL](w005_methods/Community_CL.md)（正式全文/成员归属列对比+节点头，社区检测/真类数边界）与[MUSE](w005_methods/MUSE.md)（CIKM2023题录及预印本全文，FOSSIL明确引用的自身/邻域/融合三节点任务对照）。详见[固定报告fdde416](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/fdde416c8744c91e8451ad6d29b0fbbce21a8f57/research/W005_E14_M1_MEMBER_GROUP_RELATION_LEARNING_2026-11-28.md)。M3SGCL/EA-MGCL等关键全文或源码仍未得；新增GCL-CCSE线索，CEGCL作者稿入口待核。累计14轮/38份本地方法主文档，非全合规；B/C专项部分完成，E14-M2继续直接节点任务证据，不提前正式综合，不新增实验/选题，不修改其他分支。


## 2026-11-28 — E14-M2：group discrimination与真实成员集合学习边界（第15轮，部分完成）

沿E14-M1继续补强B/C。新增[GGD](w005_methods/GGD.md)：NeurIPS2022正式全文与官方7cf72db citation代码，核明positive/negative group是原图/特征行置换腐化样本来源组、逐节点标量BCE，不是语义社区或真实成员集合比较，也不保留真实异节点负；推理H+A^5H。新增[DGD](w005_methods/DGD.md)：Neurocomputing2024摘要/引言部分核，单层MLP、多hop views、partial corruption、learnable aggregation及BCE，完整公式/代码未得。GA-GGD摘要/引言显示semantic attack generator仍在来源组判别框架。M3SGCL出版社摘要/引言及章节片段核实multi-view/subgraph sets、online-target Siamese和多路径loss，但实际负池/各路径对象/冻结读出未核；GCL-CCSE核作者主页及官方会议目录的题名、作者和页码900–907，全文/代码未得，不沿用未经验证的三层任务说法。详见[E14-M2固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/0b25b78f4eed7a35c22ed47cc8644d797a281479/research/W005_E14_M2_GROUP_DISCRIMINATION_AND_MEMBER_SET_LEARNING_2026-11-28.md)。累计15轮/40份本地资产（含邻近/部分核查，非40个合规基线）；E14-M2部分完成，下一项E14-M3优先多尺度子图成员及GCL-CCSE完整机制。无新训练/选题/正式综合，仅E分支更新。


## 2026-11-28 — E14-M3：多尺度子图与社区成员方法补强（第16轮，部分完成）

恢复E14-M2、B/E/F方法目录及历史主文档。新增六份方法主文档：[MLGCL](w005_methods/MLGCL.md)（Neurocomputing2024正式题录+2021预印本全文，节点真实负与图级腐化负联合；Eq4公式疑点、代码未得）、[MSSGCL](w005_methods/MSSGCL.md)（IJCAI2023正式全文，图级global/local子图三种不同关系目标，非节点任务）、[M3SGCL](w005_methods/M3SGCL.md)（2025出版社摘要/引言/部分章节，multi-scale subgraph sets、online/target及多路径loss，关键负池/公式未核）、[GCL-CCSE](w005_methods/GCL_CCSE.md)（IJCNN2025作者主页/官方目录/摘要，community+subgraph信息，全文未得）、[MEDC](w005_methods/MEDC.md)（KSEM2023正式摘要/参考文献，community-guided node positive/negative selection，正文未得）、[SLGGCL](w005_methods/SLGGCL.md)（EAAI2025摘要/引言，local subgraph与global diffusion的节点分类邻近，公式/负池待核）。复用F分支已有[MERIT](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MERIT.md)，不重复建档。澄清MSSGCL是独立图级方法，不是M3SGCL直接前身；M3SGCL引言“MEIRT (Jin et al. 2021)”很可能指MERIT但待参考表确认。SOLA-GCL筛查为图级whole-graph contrast/view generation边界，不算节点成员任务。详见[E14-M3固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/3e712637e809d674dce83a005034248ca0cd0796/research/W005_E14_M3_MULTISCALE_SUBGRAPH_AND_COMMUNITY_METHODS_2026-11-28.md)。覆盖审查报告已追加补充。累计16轮/46份本地方法文档（邻近及部分核查亦计入），B/C专项仍未充分；无代码运行、训练、正式综合或选题，仅E分支更新。


## 2026-11-28 — E14-M4：社区引导节点选择与社区—子图联合方法（第17轮，部分完成）

新增[E14-M4固定报告](W005_E14_M4_COMMUNITY_GUIDED_NODE_SELECTION_AND_SUBGRAPH_CONTRAST_2026-11-28.md)，补充MEDC、GCL-CCSE、M3SGCL的正式摘要/题录/二手来源证据与完整机制缺口。MEDC的Springer参考文献确认其引用MERIT和GDCL；复用F分支MERIT、B分支GDCL，不重复建档。交叉核查MERIT，确认Siamese并不等于negative-free；复核MPGCL正式摘要及可见代码，发现PPR/GDC+feature-KNN高阶图、online/target Top-k正样本与节点对比路径，但训练脚本导入的bgrl源文件缺失，代码不可视为完整可复现实现。复用E2已有GSC全文/代码，作为子图整体比较参照，不新增重复主文档；补记其只配置Cora、测试集选checkpoint等代码评价边界。更新MEDC/GCL-CCSE/M3SGCL/GSC主文档、方法目录及六专题覆盖审查。仍有46份本地方法文档，无新增训练、复现、正式综合或选题。下一项E14-M5沿Graph-CoRe、SaaN 2L-GRL、SOLA-GCL等子图引用链继续拓展，先核任务层级与完整学习对象。


## 2026-11-28 — E14-M5：子图角色与社区引导节点对比（第18轮）

沿E14-M4安排核查Graph-CoRe、SaaN 2L-GRL、SOLA-GCL，区分子图作为监督替换对象、两层GRL计算/结构抽象单元、图级增强策略单元；均不作为严格无监督节点级GCL底座。新增[CAP](w005_methods/CAP.md)：Pattern Recognition 2026作者预印本核心方法/算法/实验已核，Louvain/LPA社区划分、MCTS代表性子图筛选、同社区真实节点正样本、异社区真实节点负样本、单编码器InfoNCE。CAP满足无标签节点级预训练并保留真实节点负，但下游监督微调而非冻结线性；Eq8全局求和形式/anchor记号未解决，官方代码未找到。比较CAP与GDCL/gCooL/DPCAC/CSGCL/Community-CL/MEDC，明确CAP没有独立群体表示或群体级损失，社区通过节点正负采样影响表示。发现同作者团队CAG、社区价值预测CCCL、异常检测GraphAD-CMCL等后续入口。新增1份方法主文档，累计47份；无代码运行、复现、训练、正式综合或选题。详见[E14-M5报告](W005_E14_M5_SUBGRAPH_ROLES_AND_COMMUNITY_GUIDED_NODE_CONTRAST_2026-11-28.md)。下一项E14-M6优先核CAG完整机制与CAP关系，再核CCCL/GraphAD-CMCL跨层级对象，同时保持开放。


## 2026-11-28 — E14-M6：跨层级社区对比与多粒度节点学习（第19轮）

新增[CAG](w005_methods/CAG.md)、[CCCL](w005_methods/CCCL.md)、[GraphAD-CMCL](w005_methods/GraphAD_CMCL.md)、[CAGCL](w005_methods/CAGCL.md)四份主文档及[E14-M6固定报告](W005_E14_M6_CROSS_LEVEL_COMMUNITY_CONTRAST_AND_COMMUNITY_AWARE_GCL_2026-11-28.md)。CAG摘要/引言确认MCTS Community Subgraph Explorer选择稠密代表子图以增强全局特征，和CAP有四位共同作者但完整机制未核；不算独立验证。CCCL正式预览确认edge-dropped node graph与coarsened community graph跨视图对比，目标为社区价值回归；具体配对/负池/代码未核。GraphAD-CMCL摘要确认node-community、node-graph双层目标及synthetic anomalies负样本，任务为异常检测。CAGCL新增作者代码静态核查：DANMF结构表示+KMeans(2)，同社区真实节点正、异社区真实节点负，社区one-hot进入输入且同社区边额外增强；总目标是监督CE+对比，K=2依赖二分类类别数，公开脚本按test挑5个seed中最佳，不符合项目约束。当前新增4份方法文档，累计51份；无代码运行、复现、训练、正式综合或选题。下一项E14-M7转向群体成员可靠性、重叠/层次群体和多群体共同学习，保持普通图节点级方法开放。


## 2026-11-28 — E14-M7：重叠成员、层次群体与非对齐多成员学习（第20轮）

新增[FCGL](w005_methods/FCGL.md)、[Mazi](w005_methods/Mazi.md)、[CL-OND](w005_methods/CL_OND.md)三份方法主文档及[E14-M7固定报告](W005_E14_M7_OVERLAPPING_HIERARCHICAL_AND_NONALIGNED_GROUP_LEARNING_2026-11-28.md)。FCGL正式摘要/引言/框架片段确认模糊成员矩阵、fuzzy Jaccard加权对比、成员感知双视图和聚类/拓扑重构多任务；全文公式、负池、K、代码、冻结读出未核。Mazi全文确认层次硬社区与节点表示通过Skip-gram邻居正负、节点-parent相似和模块度交替更新；每层不重叠，非GCL、无属性输入。CL-OND全文确认相邻快照作为视图，身份/邻居为多正样本、非邻居真实节点为负，并联合社区结构目标；动态非重叠社区检测，K使用真实类别数。比较NCLA逐成员比较、N2N邻域聚合、CL-OND动态非对齐邻居正样本；明确模糊归属度不等于成员可靠性。当前54份方法主文档（53图相关＋1跨域视觉）；无代码运行、复现、训练、正式综合或选题。下一项E14-M8聚焦显式成员质量/可靠性进入多成员学习的成熟方法。


## 2026-11-28 — E14-M8第一轮：成员可靠性与正样本关系质量（第21轮，部分完成）

新增[SPGCL](w005_methods/SPGCL.md)及[E14-M8第一轮固定报告](W005_E14_M8_MEMBER_RELIABILITY_AND_POSITIVE_SAMPLE_QUALITY_2026-11-28.md)。ICML2026全文确认pre-alignment effect、Dirichlet energy特征分工、低能量特征引导原图边Bernoulli正样本，其他真实节点为负，论文使用冻结线性评价；作者同配代码静态核查发现能量计算、逐epoch重采样/warm-up、额外feature mask、Cora numhop和probe协议差异，未运行。复用HEATS（W001）、GPS/ASFS（main摘要级）及B分支HiTCo-GCL/HSAN/UGCL/ProGCL/B²-Sampling，区分pair质量、成员归属、结构代表性、pair困难度和负关系不确定性。判断：正样本pair质量已有多种直接先例，但群体成员贡献/实例质量仍未被本轮已核方法完整解决。累计55份主文档；无代码运行、复现、训练、正式综合或选题。下一轮继续E14-M8第二轮，重点寻找显式成员贡献/实例质量用于集合表示或多成员对比的成熟方法，并争取获取ASFS/GPS全文或作者实现。


## 2026-11-28 — E14-M8第二轮：跨领域实例贡献与可靠性校准（第22轮）

新增跨域[Bayes-MIL](w005_methods/Bayes_MIL.md)主文档，并将其与第一轮SPGCL、HEATS/GPS/ASFS及B分支方法整合进[E14-M8固定报告](W005_E14_M8_MEMBER_RELIABILITY_AND_POSITIVE_SAMPLE_QUALITY_2026-11-28.md)。Bayes-MIL（ICLR2023）全文确认概率化attention参数后验、实例级model/data uncertainty、bag标签条件SDPR和局部CRF；其贡献是将实例重要性与贡献不确定性分开，但依赖bag级弱监督，不是GCL。UAMIPL（Neurocomputing2026）摘要确认global Bayesian与local evidential uncertainty校准attention；E2-MIL摘要确认uncertainty用于过滤伪标签。当前正样本pair质量已有多个GCL先例，实例级可靠性有跨域成熟机制，但本轮已核图GCL仍未满足静态同配图、无标签/类别数、真实节点负和冻结线性全部约束。E14-M8两轮完成但方向覆盖部分完成；两轮新增SPGCL/Bayes-MIL两份资产，累计56份；无训练、无正式综合、无选题。下一项E14-M9研究多个真实成员如何共同形成群体表示与判别任务。


## 2026-11-28 — E14-M9第一轮：跨粒度节点—子图—图对象学习（第23轮，部分完成）

新增[GL-GCL历史机制报告](W005_E14_M9_CROSS_GRANULARITY_NODE_SUBGRAPH_GRAPH_LEARNING_2026-11-28.md)、[CGKS](w005_methods/CGKS.md)、[Injective Multi-Scale GCL](w005_methods/Injective_MultiScale_GCL.md)三份部分核查主文档及[E14-M9第一轮固定报告](W005_E14_M9_CROSS_GRANULARITY_NODE_SUBGRAPH_GRAPH_LEARNING_2026-11-28.md)。GL-GCL（Physica A2025）摘要/预览确认原图与KNN增强图两层、PPR局部子图、共享GNN、平均池化子图表示和四种global/local node-node、node-subgraph、subgraph-subgraph目标；全文/负池/冻结读出未核。CGKS（KDD2023）官方会议/作者摘要确认graph pyramid、扩展Laplacian Eigenmaps的topology-aware coarsening与粗图视图pairwise synergy；ACM全文/代码、任务单位和节点负池未核。TKDE Injective Multi-Scale GCL（2024）IEEE摘要确认injective node augmentation及subgraph/node/graph三粒度目标；全文、负池、读出未核。复用GSC/FOSSIL/STAR/N2N/NCLA/M3SGCL/HPoolGCL等，区分运输匹配、集合函数、node-subgraph任务和coarse-view-to-coarse-view对比。纠正重复安排：GSCL/RELGCL已在E14-M1研究，本轮不重复。当前59份方法主文档（57图相关＋2跨域）；无代码运行、复现、训练、正式综合或选题。下一项E14-M9第二轮补全文/代码和更直接普通图节点级证据。


## 2026-11-28 — E14-M9第一轮记录更正：复用历史GL-GCL报告，不重复建档

恢复历史main分支的[PHASE3_A_GLGCL_MECHANISM_REVIEW_2026-11-26.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/PHASE3_A_GLGCL_MECHANISM_REVIEW_2026-11-26.md)后，确认GL-GCL已在2026-11-26依据出版社预览进行过机制研究，并补读LS-GCL v1原文、比较三种表示/三项目标与GL-GCL公开可见的两图层级/四视角变化。E分支也已有LS-GCL主文档。本轮应复用历史报告，不另建GL-GCL副本。已删除新建的GL_GCL.md，将E方法索引改为指向历史报告；M9报告补充LS-GCL与GL-GCL的机制联系及证据边界。当前M9本轮实际新增CGKS、TKDE Injective Multi-Scale GCL两份主文档，累计58份（56图相关＋2跨域）。两篇论文仍为摘要级，GL-GCL全文/负池/读出缺口不因重复阅读而升级。


## 2026-11-28 — E14-M9第二轮：子图对齐与子图核引导的节点关系学习（第24轮，部分完成）

新增[SAMCL](w005_methods/SAMCL.md)、[GCLPS](w005_methods/GCLPS.md)两份主文档及[E14-M9第二轮固定报告](W005_E14_M9_SECOND_ROUND_SUBGRAPH_ALIGNMENT_AND_KERNEL_GUIDED_POSITIVES_2026-11-28.md)。SAMCL（IEEE TNNLS2025）摘要与论文链接代码静态核查：两种局部子图视图，节点—子图CoLa判别，使用target-conditioned marginals及拓扑距离重标定的Sinkhorn/EMD对齐非对齐子图，另有masked target reconstruction；任务为GAD，负对象为batch子图，代码存在transport plan detach、负分数detach和排序选低相似负等疑点，未运行。GCLPS（Applied Soft Computing2026）出版社摘要/方法片段确认原图一跳邻居与k-hop子图核语义正样本取交集，剩余node pairs为负；它仍是node-node对比，子图核只是正关系评分器，全文/代码/冻结读出未核。补充ArieL的graph-level定义：多个独立图实例作为super-node，不等同单图内子图任务。当前60份方法文档（58图相关＋2跨域），无代码运行、无复现、无训练、无正式综合或选题。下一项E14-M9第三轮优先补核GCLPS新全文/代码来源及更直接的普通属性图node-subgraph/subgraph-subgraph方法。


## 2026-11-28 — E14-M9第三轮：node-subgraph关系驱动邻居成员分组（第25轮，部分完成）

新增[DCL-GFD](w005_methods/DCL_GFD.md)及[E14-M9第三轮固定报告](W005_E14_M9_THIRD_ROUND_NODE_SUBGRAPH_GUIDED_NEIGHBOR_GROUPING_2026-11-28.md)。AAAI2025完整原文Eq2–13及作者实验已核：RWR子图mask目标特征、GCN+mean pooling形成subgraph embedding，目标node经FFN，cosine node-subgraph similarity估计benign/fraud倾向；部分标签进入label-aware node-subgraph contrastive loss，倾向分数再将邻居分成benign-like/fraud-like两路分别聚合，联合监督weighted BCE。该方法不是无监督GCL，标签直接进入损失，作为成员角色估计影响邻居消息的邻近参照。独立认识：node-subgraph关系可以是独立对比目标（LS/GL-GCL、SAMCL）、node-node正关系评分器（GCLPS）或成员角色/消息控制信号（DCL-GFD）。当前61份方法主文档（59图相关＋2跨域）；无代码运行、无训练、无正式综合或选题。M9三轮后暂时转向E14-M10群体形成与节点表示反馈，保持M9缺口开放。


## 2026-11-28 — E14-M10第一轮：群体分配与节点表示的反馈路径比较（第26轮，部分完成）

新增[AUAR](w005_methods/AUAR.md)独立主文档及[E14-M10第一轮固定报告](W005_E14_M10_R1_CLUSTER_ASSIGNMENT_NODE_REPRESENTATION_FEEDBACK_2026-11-28.md)。AUAR（WSDM2024）复用main历史C1-068，补充完整正文机制：K-means初始化centroids，centroids被描述为反向传播更新；距离生成软P，argmax形成硬Q；Q控制AGSF低/高频信号混合；节点和centroid参与alignment/uniformity。重要纠正：论文称without negative sampling，但Eq17 inter-alignment分母对所有真实节点表示求和，其他节点是隐式负候选，不能称完全negative-free。C是否依赖真实类数、KL聚类loss是否纳入Eq20总目标、Eq16负号与文字解释、冻结读出仍待核；未找到确认作者代码。复用gCooL/HomoGCL/DPCAC/MCGRL主文档，比较硬重聚类、可微soft assignment、learnable centroid、hard pseudo-label gating、消息过滤、群体目标及节点负权重路径。当前62份方法主文档（60图相关＋2跨域），无代码运行、无训练、无正式综合或选题。下一项E14-M10第二轮优先研究CEGCL完整方法，继续核实群体形成与节点表示协同；EA-MGCL不重复访问旧受限入口。


## 2026-11-28 — E14-M10第二轮：CEGCL / CueGCL群体伪监督与节点表示反馈（第27轮，部分完成）

新增[CueGCL主文档](w005_methods/CueGCL.md)及[E14-M10第二轮固定报告](W005_E14_M10_R2_CEGCL_CUEGCL_MECHANISM_2026-11-28.md)。纠正arXiv:2311.11073版本关系：v1为CEGCL，v2改题CueGCL，同一论文版本链。恢复v2架构图与可访问机制说明：基础节点对比保留，PeST周期性选择真实medoid并增量引入群体伪监督，AGC通过聚类与对齐目标协调群体伪监督空间和聚类空间。与gCooL/HomoGCL/DPCAC/MCGRL/AUAR的群体作用位置作了比较，新增“群体身份作为伪监督来源”的学习组织认识。由于v2正文PDF和作者代码未取得，精确公式、K选择、负池、冻结线性协议仍待核；本轮部分完成，不把二手转述当作论文事实，不宣称满足项目硬约束。当前63份方法主文档；无代码运行、复现、训练、正式选题。下一项E14-M11重新检查E1–E5专题覆盖与证据质量，决定定向补充或方向内整合。


## 2026-11-28 — E14-M11：E1–E5专题覆盖复查（非新增论文研究轮次）

完成[E14-M11固定复查报告](W005_E14_M11_COVERAGE_REASSESSMENT_2026-11-28.md)，结合截至第27轮的STATE、专题审查、方法目录及跨分支资产重新判断五个E入口。结论：E1机制覆盖较广、E3形成方式较广，可开始局部知识整合；E2多成员共同判别仍是最高优先缺口；E4多粒度方法虽多但直接节点级完整证据不均，需要定向补强；E5保持开放但暂不单独扩展。跨来源表示与结构角色作为横向问题，复用F/B资产。项目适配必须另行核对K、真实节点负、冻结线性与测试隔离；63份方法文档不是63个合规方法。本轮不新增论文资产、不增加27轮实质论文研究计数、无训练/选题。下一项E14-M12定向补强E2与E4，之后再进入E方向内部知识整合。


## 2026-11-28 — E14-M12第一轮：MGDRL重叠成员集合与跨粒度对比（第28轮，部分完成）

新增[MGDRL主文档](w005_methods/MGDRL.md)及[固定研究报告](W005_E14_M12_R1_MGDRL_OVERLAPPING_SUBGRAPH_LEARNING_2026-11-28.md)。读取OpenReview ICLR2026匿名审稿稿主要方法/损失/实验：三视图解耦、fuzzy self-attention成员权重、重叠ego-subgraph表示、node-subgraph与subgraph-subgraph联合对比；预训练不使用标签，K=3是视图数，作者用无监督embedding+L2逻辑回归、20个随机划分评价。与NCLA逐成员、N2N聚合、GSC/FOSSIL运输匹配有实质区别。node-subgraph中子图外真实节点为负，但无独立node-node InfoNCE；另发现子图交集图与原图邻接等价的说法及Eq6正样本定义存在不一致。未找到作者官方代码，未运行。E2/E4机制覆盖得到补充，但E2仍需寻找保留传统node-node真实负的完整共同学习方法。当前64份方法文档；无训练或选题。下一项E14-M12第二轮继续E2定向补强。


## 2026-11-28 — E14-M12第二轮：E2多成员共同学习方式比较（第29轮）

新增[固定比较报告](W005_E14_M12_R2_E2_MEMBER_OBJECT_COMPARISON_2026-11-28.md)，复用Community-CL、FOSSIL/GSC、MGDRL、CueGCL、NCLA/N2N、STAR及高阶结构资产，比较成员分配列向量、子图成员运输、重叠ego-subgraph模糊聚合、medoid伪监督、逐成员/邻域任务和集合表示。结论：E2机制覆盖已足以形成方向内地图并停止无边界搜索；但没有已核实方法同时满足未知类别数、传统node-node真实负、群体共同判别及冻结线性评价。筛查generic hierarchical GCL审稿稿、GADREMC、CL-GCL、HAUL和M3SGCL现有摘要，未新增资产。下一项转E4多层次表示与读出定向补强。无训练或选题。


## 2026-11-28 — E14-M12第三轮：E4多层次表示与读出研究（第30轮，部分完成）

新增[GLPACO主文档](w005_methods/GLPACO.md)，补充[MTGCL主文档](w005_methods/MTGCL.md)，并形成[E4固定研究报告](W005_E14_M12_R3_E4_MULTIGRANULAR_TASKS_2026-11-28.md)。比较MTGCL全局node-node＋局部结构判别、G-Zoom micro/meso/macro、MGDRL node-subgraph/subgraph-subgraph、LS/GL-GCL多视角目标及GLPACO local/global adaptive calibration。MTGCL保留真实node-node负，但局部非邻居负可能在同配图上形成假负；G-Zoom只有micro使用真实节点负；MGDRL没有独立node-node InfoNCE；GLPACO仅摘要级。判断E4机制覆盖已足以整合，不再无边界搜索多尺度论文；保留负池/读出缺口。当前65份方法文档；无训练/选题。下一项进入E方向内部知识整合，之后返回W005总协调。


## 2026-11-28 — E14-M12第三轮补充：E4多层次任务单位与负样本比较（非新增轮次）

新增[第三轮补充报告](W005_E14_M12_R3_MULTILEVEL_TASKS_AND_READOUT_2026-11-28.md)，并回填原[E14-M12第三轮报告](W005_E14_M12_R3_E4_MULTIGRANULAR_TASKS_2026-11-28.md)；复用F分支G-Zoom，并对照E分支MLGCL、LS-GCL、S3-CL、tree-guided MTGCL、MGDRL、GSC/FOSSIL、HCL/HPoolGCL、CGKS、M3SGCL、Injective、SLGGCL等资产。明确区分node-node、node-neighborhood、node-subgraph、node-graph summary、subgraph-subgraph、多跳node views、node-prototype和层次池化任务。G-Zoom只有micro保留真实节点负；S3-CL保留其他节点负并按伪簇过滤；MLGCL节点InfoNCE+腐化图摘要；tree-guided MTGCL全局/局部两条节点真实负路径，但局部树边定义与正负范围存在原文歧义。E4第一版任务对象地图形成；层次表示形成、跨层梯度和最终读出作为整合时的证据缺口保留，不再另开第四轮。此为原第三轮补充，不新增研究轮次、方法主文档或训练。当前按STATE进入E方向内部知识整合。


## 2026-11-28 — E方向内部整合第一轮：E1–E5统一学习过程地图

新增[固定整合报告](W005_E_INTEGRATION_R1_UNIFIED_LEARNING_PROCESS_MAP_2026-11-28.md)。综合E1–E5及R1–R13、E14-M1–M12的成熟方法资产，形成“输入观察/关系来源—节点与多层次表示—群体/成员对象—关系与比较任务—联合训练/反馈—最终节点读出”的统一过程地图。明确群体形成与群体作用、逐成员多正与集合整体判别、多尺度表示与多粒度对象、不同负样本单位、离散/可微/EMA/交替反馈及训练任务/最终读出的区别。建立E与B负样本学习、F任务组织的交叉入口。判断E已具备第一版统一地图，但尚需第二轮少量完整框架端到端对照，随后返回W005总协调。无方法构思、训练或正式选题。


## 2026-11-28 — E方向内部整合第二轮：代表性完整框架端到端比较

新增[固定比较报告](W005_E_INTEGRATION_R2_END_TO_END_FRAMEWORK_COMPARISON_2026-11-28.md)。对照gCooL、HomoGCL、CSGCL、DPCAC、FOSSIL、S3-CL、G-Zoom、MGDRL、CueGCL、tree-guided MTGCL等完整框架，按群体/成员形成、关系进入节点任务的位置、负样本单位、梯度反馈和最终节点读出进行端到端比较。确认群体目标、关系权重、候选竞争、伪监督、成员集合任务和多粒度任务并不等价；真实节点负、非成员负、非重叠子图负、腐化负及原型负也不能混同。E方向内部整合达到可汇合质量，待W005总协调与B/F地图交叉整合。未形成新方法候选、无训练或选题。


## 2026-11-28 — E阶段3正式启动：S3.2主题一第一轮

新增[阶段3工作安排](W005_E_STAGE3_INTEGRATION_PLAN_2026-11-28.md)和[主题一第一轮固定报告](W005_E_S3_2_THEME1_GROUP_FORMATION_AND_MEMBERSHIP_R1_2026-11-28.md)。用户要求E方向也按B方向阶段3标准进行系统知识整合。此前E内部整合R1/R2保留为S3.1地图及初步端到端材料，不再视为完整阶段3已完成。

本轮复用gCooL、HomoGCL、CSGCL、DPCAC、MCGRL、AUAR、CueGCL、CAP、Community-CL、FCGL、Mazi、IGCL-CS、CAGCL、CL-OND等既有主文档，比较群体关系来源、成员表达、更新方式、梯度反馈和K/粒度边界。主要认识：固定群体可以改变观察、正样本集合或形成粗粒度对象；在线聚类可通过detach重分配、可微软成员、双分配交集等不同路径反馈；medoid、成员分配向量、模糊重叠和层次parent是不同成员表达。明确真实类别数依赖边界。第一轮部分完成；下一轮围绕成员关系质量/不确定性、稳定性和群体粒度继续比较。无新论文主文档、无方法构思、无训练、无选题。


## 2026-11-28 — E阶段3 S3.2主题一第二轮：成员质量、稳定性与群体粒度

新增[主题一第二轮固定报告](W005_E_S3_2_THEME1_GROUP_QUALITY_STABILITY_GRANULARITY_R2_2026-11-28.md)及部分核查方法资产[SR-SPG](w005_methods/SR_SPG.md)。本轮将成员归属程度、pair关系质量、群体结构强度、成员代表性、不确定性/置信度、跨视图一致性和时间稳定性分开；比较固定分区、在线重分配、跨视图/拓扑一致、周期medoid、交替优化和EMA时间平滑。补充SR-SPG（Neural Networks 2026）作为EMA原型与时间平滑自训练参照，证据仍为摘要/预览级；定向核查NS4GC原文及作者代码，确认其是pairwise node-similarity matrix学习而非group membership assignment，且其损失不包含传统node-node InfoNCE、最终K-means评估从Y读取簇数，仅作邻近参照。确认软成员不等于置信度、代表性不等于可靠性、跨视图一致不等于时间稳定、稳定不等于正确；群体粒度不只由K决定。主题一两轮达到进入主题二的知识整合质量，原文/代码缺口保留。无训练、无方法构思、无选题。


## 2026-11-28 — IGCL-CS跨方向代码补充核查（由F-R27触发）

F方向在比较节点身份与群体级判别对象时，重新检查E分支既有IGCL-CS主文档及作者代码快照。未重复建档，补充确认：
- 作者公开代码的EMA更新方向与论文Algorithm 1相反：target encoder被冻结且未更新，EMA实际作用于online encoder，使online参数向固定target初始化参数移动。
- 中型图分区数由partition ratio×节点数确定，METIS分区只使用图结构，不读取真实类别数；预训练forward不接收标签。
- 社区负比较对象是群体centroid，而非其他真实节点embedding；它通过未知类数的分区比例换取群体级竞争，但不满足保留传统节点负样本的项目约束。
- coarse_g来自带自环图，代码未显式清除群体邻接对角项；最终测试选择也存在validation合格轮次之间按test accuracy取最大值的问题。

完整补充已写入IGCL_CS.md的R27跨方向补充核查小节。此项不改变E阶段3当前S3.2主题二任务，不新增E轮次、不进入E方向综合或方法构思。


## 2026-11-28 — E阶段3 S3.2主题二第一轮：多个成员如何共同参与学习

新增[主题二第一轮固定报告](W005_E_S3_2_THEME2_MEMBER_COLEARNING_R1_2026-11-28.md)。复用E分支GSC、FOSSIL、MGDRL、N2N、NCLA、Community-CL、CueGCL、PASCAL、ROSEN、MUSE等主文档，以及F分支STAR主文档；没有新增单篇论文资产或重复建档。

本轮将多成员共同学习区分为：逐成员独立比较（NCLA）、先聚合邻域再比较（N2N）、加权形成局部集合并做集合—集合/集合—成员比较（MGDRL）、集合函数形成集合表示并保留节点任务（STAR）、保留成员逐个匹配及内部结构（GSC/FOSSIL）、比较全图成员分配模式（Community-CL）、medoid群体伪监督（CueGCL），以及只把结构成员用于节点表示/节点关系的PASCAL/ROSEN/MUSE边界。明确真实节点负池和最终读出差异：GSC无传统节点负；FOSSIL有节点InfoNCE但v2池限采样成员并集；MGDRL有非成员真实节点负但无独立node-node InfoNCE；STAR保留节点和集合负但少样本下游不符合普通冻结线性；Community-CL依赖真实类别数。作者实验不支持复杂集合匹配普遍优于简单聚合。当前形成第一版机制地图，下一项主题二第二轮比较成员差异、成员贡献分配及集合内部关系。无训练、无方法构思、无选题。


## 2026-11-28 — E阶段3 S3.2主题二第二轮：成员差异、贡献分配与集合内部关系

新增[主题二第二轮固定报告](W005_E_S3_2_THEME2_MEMBER_DIFFERENCES_CONTRIBUTION_AND_INTERNAL_RELATIONS_R2_2026-11-28.md)。本轮复用GSC、FOSSIL、MGDRL、N2N、NCLA、STAR、Community-CL、CAP、PASCAL、ROSEN、CueGCL等既有主文档，并结合main共同研究基础中的W001/W004历史实验约束。

形成的主要认识：
- 区分成员特征被保留、成员组成被保留、成员间连接被保留；GSC/FOSSIL显式比较成员及内部结构，MGDRL/STAR主要比较合成后的整体，NCLA/N2N主要比较中心与成员，Community-CL比较全图成员组成。
- 区分均值聚合、逐成员相似度贡献、模糊成员权重、运输匹配、集合求和、代表成员筛选、motif出现次数和局部关系权重；这些量不等于成员可靠性或分类贡献。
- 重叠集合让同一节点参与多个训练任务；高连接度节点可能有更多梯度来源，是机制推论而非作者已证结论。
- 群体任务必须通过共享编码器影响最终节点表示；群体表示自身变好不能代替冻结节点分类收益。
- W004成员辅助相对自身属性辅助差距很小、CiteSeer低于当时基准；W001局部竞争集中有损害全局节点区别的反例，不能默认增加群体辅助目标有效。

主题二两轮达到进入主题三的知识整合质量。下一项S3.2主题三第一轮，研究群体关系怎样改变节点正负样本、真实负候选和实际分母，并与B分支负样本研究交叉对照。无新论文主文档、无训练、无正式方法构思或选题。


## 2026-11-28 — S3-CL跨方向补充：真实节点负样本按DPMM伪原型筛选（由F-R28触发）

F方向R28重新对照AAAI2023正式PDF §3.2–3.3、§4.1–4.2，补充S3-CL的负样本候选细节：论文明确使用语义目标得到的伪标签Z筛选结构对比负样本；每个anchor的负样本从被分配到不同原型的真实节点中选择。S3-CL因此保留真实节点embedding负样本，但不是全体其他节点的均匀负池。node-to-prototype语义softmax同时以所属原型为正、其他推断原型为竞争对象，直接更新共享encoder；作者节点分类评价采用独立Logistic Regression linear evaluation。相关补充已写入S3_CL.md，README索引同步更新。该项复用既有E资产，不新增E研究轮次、不改变E当前阶段3主题二任务。


## 2026-11-28 — E阶段3 S3.2主题三第一轮：群体关系如何改变节点正负样本学习

新增[主题三第一轮固定报告](W005_E_S3_2_THEME3_GROUP_RELATIONS_IN_NODE_CONTRAST_R1_2026-11-28.md)。复用E分支CAP、HomoGCL、DPCAC、CSGCL、gCooL、CueGCL、ROSEN、AUAR、Community-CL主文档，并与B分支GDCL、GRAPE、ProGCL、PNS、NegAmplify及AdNGCL v2交叉比较；未新增单篇论文主文档。

本轮将群体关系进入节点级学习区分为：CAP改变正负样本来源；HomoGCL按软群体关系加权邻居正项并将邻居整体排除出负池；DPCAC保留跨视图真实节点负样本、对双分组共同归属的负对象降权并增加节点—群体目标；CSGCL用社区强度偏置所有候选logit而不改变正负身份；gCooL保留节点身份InfoNCE并增加节点—群体比较；CueGCL增加medoid伪监督但是否过滤同群负样本未核；ROSEN以局部关系矩阵改变邻居正项；AUAR通过硬群体分配改变邻居消息混合，而节点对齐分母仍含所有真实节点。

跨B比较区分GDCL伪簇过滤、GRAPE关系矩阵的正/负两种用法、ProGCL负可靠性加权、PNS负候选/集合选择、NegAmplify/AdNGCL按难度分池（仍共同进入同一InfoNCE分母）。明确难度分组不等于语义群体；真实节点负样本不等于语义上已确认的异类节点；群体成员关系不是真实标签。候选、实际参与和分母分别判断。

主题三第一轮完成但主题尚未收束。下一项第二轮聚焦群体内外关系与节点真实负样本竞争的共同作用，特别比较降权、过滤、额外群体任务及关系矩阵正/负两种用法。无新论文主文档、无训练、无正式方法构思或选题。


## 2026-11-28 — E阶段3 S3.2主题三第二轮：群体关系与节点真实负样本共同作用

新增[主题三第二轮固定报告](W005_E_S3_2_THEME3_GROUP_NEGATIVE_INTERACTION_R2_2026-11-28.md)。本轮复用DPCAC、HomoGCL、gCooL、GDCL、GRAPE、CAP等既有主文档，结合B分支负样本机制及main中的W001/W004历史实验，没有新增单篇论文主文档或训练。

形成的主要认识：
- DPCAC：两个当前分组都认为A、B同群时，B仍在真实节点负样本分母中但权重降低；直接群体目标早期退场，群体关系对节点负权的影响继续。
- GDCL：按当前伪群体排除同群负候选，但B不会因此自动成为正样本；聚类目标与节点身份对比共同训练。公开代码的K和检查点选择依赖真实标签，且正样本列表有实现问题。
- gCooL：节点身份InfoNCE仍将其他真实节点作为负样本，同时增加节点—群体中心比较；同群节点仍可能作为节点负样本。作者WikiCS消融支持联合目标，但K/评价和代码梯度路径有边界。
- HomoGCL：排除的是图邻居，不是所有同群节点；同群非邻居仍可作为负样本。邻居正项权重由软群体分配相似度决定。公开代码还有跨视图身份负项排除问题。
- GRAPE：关系矩阵的负项屏蔽与正项增加是不同方案；作者公开代码与论文实现不完全一致。
- 纠正前轮计划中的含混说法：不再把HomoGCL描述成按同群身份过滤负样本；必须明确图邻居与群体成员的区别。
- 历史约束：W004成员辅助相对自身属性辅助仅有0.0864pp差距，CiteSeer还低于当时基准；W001局部困难负集中也有损害全局节点区别的反例。

主题三两轮达到进入主题四的知识整合质量。下一项主题四第一轮，比较节点、邻域、子图、群体、全局及不同传播层次的表示和任务，检查负对象、共享编码器梯度和最终冻结节点读出。无方法构思、无训练、无选题。


## 2026-11-28 — E阶段3 S3.2主题四第一轮：不同层次的表示和学习任务怎样共同塑造节点表示

新增[主题四第一轮固定报告](W005_E_S3_2_THEME4_MULTIGRANULAR_TASKS_AND_NODE_READOUT_R1_2026-11-28.md)。复用G-Zoom（F分支）、MLGCL、MTGCL、LS-GCL、GL-GCL历史机制报告、S3-CL、LCN、Str-GCL、HCL、HPoolGCL、Mazi、MGDRL、GSC、FOSSIL、STAR、CGKS、Injective Multi-Scale GCL、M3SGCL等已有资产；未新增单篇论文主文档。

本轮将不同层次的表示和任务区分为：node-node、node-neighborhood、node-subgraph、subgraph-subgraph、node-graph summary、node-prototype、跨GNN层同节点、跨传播范围节点、池化后保留/舍弃节点比较。关键方法机制：
- G-Zoom：node/node-neighborhood/node-sampled-subgraph三任务联合；仅micro用真实节点负，meso/macro用腐化表示；最终两图节点表示相加。
- MLGCL：原图与feature-kNN图的节点身份对比保留真实节点负，另有整图摘要对比，负为腐化图；最终读节点编码器表示。
- MTGCL：全局身份任务和局部树结构节点任务都使用真实节点负；局部树边定义、读出有疑点。
- LS-GCL：全图节点、局部中心、局部子图摘要形成三种配对；真实节点负只明确出现在局部节点—全图节点任务，公式方向/读出待核。
- GL-GCL：预览级四任务描述，负池/读出未知，不能继承LS-GCL公式。
- S3-CL：多传播范围节点关系＋节点—原型语义任务，真实节点负按不同伪原型筛选；公开主脚本与论文机制不对应。
- LCN：同一节点浅层/深层表示对比，其他真实节点为负，最终读取最深层节点表示。
- HCL：逐层节点—图摘要，负为腐化表示；HPoolGCL：跨池化层节点对比，粗层负为累计舍弃节点，缺完整传统实例负且池化评分梯度/评价有边界。
- Str-GCL：主节点身份对比保留真实节点负，辅助规则表示训练后舍弃，主表示仍通过共享训练受影响。
- Mazi为层次社区与节点表示交替更新的非GCL邻近参照；MGDRL/GSC/FOSSIL/STAR复用主题二已有结论。

形成的关键认识：不同GNN层、不同传播范围、池化图层次、局部子图、全图摘要和群体中心不是同一种“多尺度”；全图节点向量仍是单节点表示，整图摘要才是全图池化向量，G-Zoom macro是采样子图摘要。不同任务的负对象也不相同，不能因为某一分支保留真实节点负就说整套方法所有粒度都保留传统负。辅助表示即使不进入最终读出，也可能通过共享编码器影响冻结节点表示，但需核对真实梯度路径。

主题四第一轮完成，第二轮将聚焦代表方法的梯度路径、最终读出、作者消融与同配图负对象风险；不重新扩展普通多尺度论文。无新论文主文档、无训练、无方法构思或选题。


## 2026-11-28 — E阶段3 S3.2主题四第二轮：梯度路径、最终读出与作者消融

新增[主题四第二轮固定报告](W005_E_S3_2_THEME4_GRADIENT_READOUT_ABLATION_R2_2026-11-28.md)。定向核对G-Zoom、MLGCL、LCN、S3-CL、MTGCL、HCL、HPoolGCL、Str-GCL的论文机制、作者代码/实现边界、最终读出和消融；复用F分支G-Zoom主文档及E分支既有方法文档，没有新增单篇论文主文档或训练。

主要发现：
- G-Zoom的邻域/子图摘要损失可通过成员聚合回传共享GNN，但只有micro使用真实节点负，meso/macro使用腐化负。
- MLGCL图级摘要损失可经mean pooling回传所有参与池化的节点；最终只读取原图节点表示。作者联合消融正面，但feature-kNN视图也是完整配方组成。
- LCN的浅层—深层、输入—浅层两项双向节点对比共同更新编码链，最终读最深层；PubMed cross-only优于完整，说明任务增益有数据依赖。
- S3-CL的原型推断停止梯度，但节点—原型语义目标直接更新节点表示；论文与公开main脚本存在重大差异。
- MTGCL两项节点任务按论文描述共同更新共享编码器，但最终读出和树边细节未核；去tree-view在PubMed反而更好。
- HCL的多尺度任务使用腐化表示负，最终读出/池化评分梯度未核；HPoolGCL最细层没有传统负分母，粗层负为累计舍弃真实节点，评分梯度和test选epoch有边界。
- Str-GCL辅助规则分支不进入最终读出，但主/辅助匹配损失两端可微，能影响主编码器；作者消融显示整体匹配较重要，规则自身损失增量较小。

形成的关键认识：辅助表示不进入最终读出，不等于没有影响；必须看实际梯度路径。多任务联合不等于天然互补；作者消融要核对是否同时改变视图、增强、编码器、池化、负池、读出和训练日程。结合W001成员软关系及局部困难负集中反例、W004成员辅助与自身属性辅助收益接近等历史证据，不能把增加辅助任务自动解释为独立贡献。

主题四两轮完成，达到进入S3.3的知识整合质量。下一项建立作者消融—Suitable历史结果对照地图，整理正面证据、反例、协议边界和待验证问题。无方法构思、无训练、无正式选题。


## 2026-11-28 — E阶段3 S3.3第一轮：作者实验与Suitable历史证据对照

新增[S3.3第一轮固定报告](W005_E_S3_3_AUTHOR_AND_SUITABLE_EVIDENCE_MAP_R1_2026-11-28.md)。综合主题一至主题四的作者消融/评价协议，并恢复Suitable experiment_phenomena、W001群体竞争、W001负集合、W003可信关系学习、W004成员辅助/自身属性辅助等固定历史记录；未新增单篇论文文档、未启动训练。

形成的主要判断：
- 作者研究已证明群体粒度、成员筛选、节点—群体任务、群体关系负权、多粒度任务和辅助表示匹配均有成熟机制先例，但作者结果对应的协议和机制不同，不能直接排名。
- gCooL、HomoGCL、CAP等作者结果存在真实类别数、监督微调、增强主导收益或消融不足等边界；FOSSIL/STAR/MGDRL/GSC/NCLA的成员任务各自改变负对象或下游协议；G-Zoom/MLGCL/LCN/S3-CL/MTGCL/HCL/HPoolGCL/Str-GCL的多任务消融也不能脱离视图、读出、负池、梯度路径和数据集差异解释。
- Suitable正面证据包括H/Z/上下文正目标、W001原配方小幅成员关系收益、W001 R24简单负权小收益等；反例包括W001强GRACE上成员条件关系不如普通身份/简单P保护、W001复杂负集合不如简单质量/多样性、W003条件q不优于匹配统一鲁棒、W004成员辅助相对自身属性辅助仅+0.0864且CiteSeer迁移低于GRACE H。
- 多粒度/辅助任务必须追踪真实梯度路径和最终冻结读出；任务联合不等于天然互补，群体关系更复杂不等于分类收益更大。
- 证据口径：Suitable旧Cora测试参与过开发，不能包装成新盲测；训练/续训条件数不等于独立编码器种子数；作者监督微调、少样本、聚类和冻结线性协议不可混排。

S3.3第一轮建立了作者实验—Suitable历史结果对照地图，但仍需第二轮逐项复核作者消融的归因，并把项目历史结果与四主题机制逐项对应。下一项S3.3第二轮，不新增普通论文、不训练、不选题。


## 2026-11-28 — E阶段3 S3.3第二轮：作者消融归因复核与Suitable历史结果逐项映射（补记）

补齐此前STATE和README已有、但LOG未独立记录的[S3.3第二轮固定报告](W005_E_S3_3_AUTHOR_ABLATION_ATTRIBUTION_AND_PROJECT_MAPPING_R2_2026-11-28.md)。本轮没有新增论文主文档或训练，重点是复核作者消融实际比较了什么，以及Suitable历史结果分别约束E四主题中的哪些判断。

主要记录：
- 对gCooL、HomoGCL、CAP、CSGCL、DPCAC、FOSSIL、STAR、GSC、G-Zoom、MLGCL、LCN、S3-CL、MTGCL、HCL、HPoolGCL、Str-GCL等方法，区分任务开关较直接、完整配方同时变化和证据不足三种情况；不把完整模型收益直接归因于单个任务。
- 将W004 V19成员来源变化、W001 R21成员关系配方依赖、W004 V12成员辅助与自身属性辅助仅0.0864pp差距、W001局部负集中反例、R24/R25负集合结果、W003条件鲁棒结果及W001读出诊断，逐项映射到E四主题。
- 再次核对独立编码器种子、训练/续训条件、分类划分、最终读出和旧Cora测试参与开发的边界；不同作者评价协议不横向混排。
- 结论：群体、成员和多粒度机制有成熟先例，但成员特异性收益、群体关系对真实节点负竞争的独立价值和多粒度任务的跨图稳定性尚未建立。历史反例约束具体主张，不否定整个E方向。

S3.3第二轮完成，达到进入S3.4的质量要求。此前LOG遗漏本轮独立条目，本次按原研究报告补记，不增加实质研究轮次。

## 2026-11-28 — E阶段3 S3.4：方向整体综合与发展入口完成

新增[E方向阶段3整体综合报告](W005_E_STAGE3_SYNTHESIS_2026-11-28.md)。综合S3.1统一学习过程地图、S3.2四主题八轮比较、S3.3作者实验与Suitable历史证据两轮整合。

最终将E方向定位为：群体、多个成员和不同层次的图信息怎样进入节点级GCL完整学习过程，并最终改变冻结节点表示。四主题分别观察群体形成、成员共同学习、群体关系进入节点对比、多粒度任务；不是必须堆叠的四个模块。

形成四个有证据的发展入口：
1. 群体关系参与节点真实负样本竞争；
2. 节点身份区别与群体共同信息共同学习；
3. 成员集合内部关系与节点表示共同学习；
4. 多粒度任务共同塑造冻结节点表示。

群体形成/更新作为贯穿各入口的关系来源与反馈机制。E×B交叉是群体/成员关系如何改变真实节点负样本学习；E×F交叉是群体、成员、子图、原型等对象承担什么任务以及梯度/读出如何协调。

综合作者实验与Suitable历史后，确认成熟机制先例丰富，但不存在已在本项目全部硬约束下证明独立冻结线性收益的现成方法。保留成员特异性、群体关系负竞争、多粒度跨图稳定性及若干论文代码/读出缺口。没有提出完整新方法、没有正式选题、没有启动训练。

E方向阶段3全部完成。下一项归属W005总协调，与B/F最新状态和证据汇合，由用户决定后续方法发展、补证据或实验投入。

## 2026-11-29 — E分支质量复审与仓库整理

新增[质量复审与整理记录](W005_E_BRANCH_REVIEW_AND_CLEANUP_2026-11-29.md)，并同步修订STATE、README、阶段3计划及S3.4综合报告。

- 统一方法资产统计：本分支66份本地方法主文档（64份图相关、2份跨领域），README表格另有3项跨分支复用入口，不重复计数；明确该数量不代表全部符合项目约束。
- 修复STATE顶部过期的62份统计和过长的历史资产概述；补齐S3.3第二轮的详细接续记录。
- 将四个发展入口明确为不同层级的研究观察角度：原节点任务的关系调整、节点—群体/原型比较、成员集合及内部关系比较、多粒度任务组织。说明A可与B/C结合、B/C有交叉、D属于更高层次任务组织视角；不将四者写成互斥候选或优先级排名。
- 记录DCMSL、LCN、Str-GCL、CDLG的E/F跨分支重复主文档待总协调确定唯一归属。本次未修改F、B、main分支文件，也未删除任何方法文档。
- 本次属于文档与研究成果整理，不新增论文研究轮次、不运行代码、不训练、不正式选题。E方向阶段3已完成，下一项归属W005总协调与B/F最新成果汇合。

## 2026-11-29 — E方向语言表达与后续研究范围复审

新增[语言与后续研究范围复审报告](W005_E_LANGUAGE_AND_SCOPE_REVIEW_2026-11-29.md)，对E分支的当前研究描述、GCL术语和后续研究边界进行第二轮质量检查。本轮不是新增论文研究轮次，不启动训练或正式选题。

本轮发现并修正的主要问题：

- **E/F边界：** 原E4“多粒度任务如何协调并共同更新节点表示”容易与F的任务组织研究重叠。现将E4明确为“不同粒度的表示与比较对象如何参与节点学习”；E研究对象、关系、比较方式及其对节点表示的影响，F主要研究多任务职责分配、权重、训练日程和梯度协调。
- **E2描述：** 多成员并不总是先形成一个共同集合对象。现明确覆盖逐成员比较、成员聚合、成员分配向量比较、集合整体比较和成员内部匹配。
- **四个入口：** A为群体/成员关系改变节点级比较及节点信息形成；B为节点与群体中心/原型或成员分配整体比较；C为多个成员分别/聚合/集合/匹配参与；D为不同粒度表示及比较对象。四者不是互斥方法候选或穷尽分类。E分支内部A–D与W005总协调R2中的四个跨方向入口是两套不同编号，不能互换。
- **GCL术语：** 高层文档统一使用“其他真实节点”描述节点级负样本，明确它只表示节点身份不同，不表示已知语义异类；非邻居本身不自动成为可靠负样本。
- **分析概念：** 主题一第二轮中的成员归属、成员贡献、节点对关系质量、不确定性和稳定性明确为比较论文的分析维度，不是统一GCL标准术语，也不是每种方法都显式计算的量。
- **开放范围：** 消息传递、邻居信息聚合和图观察构造等仍保留开放，不强行塞入A–D；E5继续保持开放。

已同步修订STATE、统一学习过程地图、阶段3计划、主题一第二轮、主题四两轮报告、S3.4综合报告、前次质量复审报告及README导航。没有修改B、F、main分支，不改Suitable，不运行代码或训练。E方向阶段3仍已完成，下一项仍归属W005总协调。

## 2026-11-29 — E分支接续状态与W005总体R2同步

复核main与W005总协调最新状态后，确认W005总体R2已完成，且已吸收E阶段3成果；E分支原先“下一步再与B/F做总体交叉整合”的表述已经过时。当前总协调STATE显示B-S3.4方向整体综合尚待完成，之后开展W005总体R3。

本次已同步修订E分支STATE、S3.4综合报告、阶段3计划、质量复审报告、语言与范围复审报告及README导航：
- 明确E阶段3成果已纳入W005总体R2；
- E分支不重复开展总体R2，不自行启动新的论文扩展、方法构思或训练；
- 下一次总体汇合以B-S3.4完成后的W005总体R3为准；
- 用户仍决定是否将跨方向入口发展为具体方法及是否投入实验。

本次是接续状态修正，不新增论文研究轮次，不改变B/F/main分支或Suitable实验。

**补充修订：** 进一步核对主题二原始比较报告后，明确B/C的一个重要边界：B是单个节点与群体中心/原型的直接比较；Community-CL使用全图各节点对某个群体的归属程度组成群体成员分配向量，再进行群体—群体比较，归入C的成员组成对象，而不是节点—群体代表比较。已同步更新统一学习过程地图、S3.4综合报告、阶段3计划、质量复审、语言复审及STATE。另核查DCMSL主文档后确认：它比较的是成员节点表示池化后的群体特征向量与其他群体向量，不是节点—群体中心比较；现已与Community-CL的全图成员分配向量比较分开记录，分别作为两种不同的群体—群体比较对象。

## 2026-11-29 — E分支收尾质量复核

在阶段3及11月29日两轮质量整理后，对E分支关键方法资产、阶段报告、研究范围描述和索引关系进行一次有限收尾复核；本轮不是重新逐篇审查全部66份方法文档，也不新增论文研究轮次。

- 定向抽查gCooL、HomoGCL、CSGCL、DPCAC、CAP、FOSSIL、GSC、MGDRL、N2N、NCLA、Community-CL、S3-CL、MLGCL、MTGCL、HCL、HPoolGCL、CueGCL、AUAR、ROSEN、PASCAL等代表资产，重点检查群体/成员关系、正负对象、真实节点负样本边界、梯度路径、最终读出和作者证据是否与高层综合描述一致。未发现需要推翻S3.4核心判断的事实冲突；各文档原有部分核查、代码差异和读出缺口继续保留，不升级证据等级。
- 核对E的S3.2四主题八份报告、S3.3两份证据整合报告、S3.1地图及S3.4综合报告的本地引用；检查到的相对链接均可在本分支文件结构中解析。README索引表69项与66份本地方法文档及3项跨分支复用入口相符，没有发现本地文档漏登或多登。
- 再次确认STATE、阶段3计划、S3.4综合报告和README的当前接续一致：E阶段3已完成并纳入W005总体R2；当前等待B-S3.4，之后由总协调开展W005总体R3。E5保持部分覆盖、开放状态；DCMSL、LCN、Str-GCL、CDLG的E/F重复资产仍交总协调处理。
- 修正本语言复审报告第6节的重复文件条目和省略式文件名，改为完整、唯一的文件清单。

本轮没有重读或重新核验全部66份文档，没有新增论文、没有运行作者代码、没有训练模型、没有修改Suitable、B/F/main分支，也没有改变正式研究方向或选题。E分支保持待机，后续工作按W005总协调安排进行。

## 2026-11-29 — E分支GCL术语与研究内容全面复审

固定报告：[W005-E GCL术语与研究内容全面复审](W005_E_GCL_TERMINOLOGY_AND_CONTENT_AUDIT_2026-11-29.md)。

### 审查范围

- 恢复main共同指导、W005方法资产规范、E当前STATE/LOG/README、E1–E5地图、阶段3计划、S3.1地图、S3.2四主题八份报告、S3.3作者/项目证据报告、S3.4综合及此前两轮质量复审。
- 逐项检查66份本地方法/项目主文档的核心学习组织、正负对象、群体/成员/多粒度用语、梯度/读出和证据状态；重点方法进一步对照完整机制文档。
- 检查作者原文术语、E分析归纳用语、代码实际行为和项目适配判断是否混写；保留摘要级、部分代码、公式歧义和读出未核边界。

### 主要术语问题及修订

1. 将高层“节点身份对比/节点身份任务”统一为“节点级实例对比/节点级实例对比任务”，并明确同一节点跨视图为正样本对、其他节点表示作为负样本项。
2. 将“真实负样本”改用“其他真实节点负样本”或“其他真实节点表示作为负样本”，避免被理解为已知语义异类；潜在false negative用“潜在假负样本”。
3. 将“负样本分母”改为“对比损失分母中的负样本项”，因为InfoNCE分母同时含正项和负项。
4. E4及高层统一使用“多粒度表示与比较对象”；“多尺度”保留给传播/结构范围变化，“层次化”保留给明确嵌套/池化层级，“多视图”指不同图观察/表示来源。
5. 区分社区、簇、群体中心/质心、原型、medoid、成员集合、子图、成员分配向量；不再用泛化的“群体对比”替代具体比较对象。
6. 将“成员归属、成员贡献、成员可靠性、关系质量、稳定性”明确为分析维度，不当作统一GCL标准量；只有论文实际计算时才称模型显式估计。
7. 明确多成员参与学习是分析总称，不表示所有成员都被设为正样本；只有使用对比损失的目标才称对比任务。
8. 将corruption negatives描述为“腐化节点/图表示”，不再称“假节点”；将node-graph summary统一为node-global summary/节点—全图摘要。

### 已修改文件

- 新增 W005_E_GCL_TERMINOLOGY_AND_CONTENT_AUDIT_2026-11-29.md；
- 更新 STATE.md：当前E4描述、恢复入口及GCL术语约定；
- 更新 w005_methods/README.md：术语导航和主题报告标题；
- 修订S3.4综合报告、阶段3计划、S3.1地图、R2端到端比较；
- 修订S3.2主题一至四报告及S3.3两份证据报告中的高层用词；
- 修订 W005_E_LANGUAGE_AND_SCOPE_REVIEW_2026-11-29.md、W005_E_BRANCH_REVIEW_AND_CLEANUP_2026-11-29.md；
- 修订AMPGCL、ASP-adaptive、DKGCCL、Str-GCL中的“节点身份对比”表述，以及CueGCL中的“负样本分母”表述。

### 复审结论

E方向核心研究内容与GCL研究语境总体相符，没有发现需要推翻S3.4核心结论的系统性事实错误。主要修订是提升任务名称、比较对象、负样本来源及多粒度术语的精度。E5仍保持部分覆盖；66份资产不等于66篇全部完整核验或满足项目约束的论文。部分方法的公式、负池、K来源、代码和冻结读出缺口继续保留。

本轮未新增论文、未开展B/E/F交叉综合、未提出方法、未修改Suitable、未运行代码或训练；未修改B、F、main和W005总协调分支。

**后续历史报告接续修订：** 进一步为R1–R13、E14-M1–M12历史报告及S3.2/S3.3主题报告增加当前术语说明；对明确描述节点实例级InfoNCE的旧“节点身份对比/任务”分析用语作安全修订，保留“群体身份/伪身份”等真实指代聚类分配的术语。S3.1地图、R2端到端比较、S3.4综合、阶段3计划、STATE和README均链接当前术语审查。历史标题和作者原词保留，不机械改写成新术语；后续解释以全面复审第3节为准。

**导航复核补充：** 检查README全部E14历史报告入口时，发现E14-M4至E14-M10若干链接缺少上级目录相对路径，已统一修复并逐一确认目标文件存在；LOG中指向已删除GL_GCL.md的历史链接已改为E14-M9保留的GL-GCL历史机制报告。66份本地方法/项目资产数量与索引范围未改变。

**E4范围精确化：** 复审中进一步发现，“多粒度对象”和“跨层表示”也需要分开：节点/邻域/子图/全图摘要改变比较对象单位；同一节点在不同GNN层或传播深度的embedding改变表示来源，但仍可能执行同一个节点实例对比目标。已同步修订E4标题/描述、S3.4综合、阶段3计划、统一学习过程地图及Theme4两轮报告，并将“跨层表示”加入术语审计。避免将浅层/深层节点embedding直接称为多粒度任务。

### 2026-11-29补充：66份单篇方法资产的第二轮术语校对

在高层报告与STATE完成统一后，继续逐篇检查66份本地方法文档中涉及“身份、真实负样本、负样本池、负样本分母、腐化对象”的具体语境。不是全局替换：只修订明确指向节点实例对应或其他真实节点负样本的表述；群体伪身份、社区列对应、图实例/视觉实例身份等概念按原意保留。

修订涉及AMPGCL、ASP_2023、ASP_adaptive、Bayes_MIL、CAG、CAGCL、CAMEL、CAP、CCCL、CDLG、CL_GCL、CL_OND、CSGCL、CTAug、Community-CL、CueGCL、DCMSL、DKGCCL、FCGL、FOSSIL、GCL_CCSE、GGD、GLPACO、GSC、HCL、HPoolGCL、HomoGCL、IGCL_CS、InfoMotif、LCN、LS_GCL、Mazi、MCGRL、MEDC、MGDRL、MLGCL、MUSE、MSSGCL、MTGCL、N2N、NCLA、PASCAL、QARe、ROSEN、S3-CL、SMDGCL、SPGCL、Str-GCL、SUBG-CON、StructComp、TriCL、gCooL等单篇主文档。

主要校正：
- 同一节点跨视图/跨层的正样本对应，改用节点实例对应/节点实例对比表述；
- 其他真实节点作为负向对象时，明确其不是已确认的语义异类；
- 逐任务区分其他真实节点负样本、腐化节点/图表示、群体中心/原型负对象、子图/图级摘要负对象；
- 区分节点实例对比与群体伪身份监督、社区成员分配向量跨视图对应、图/图像实例身份等其他概念；
- 修复自动术语整理过程中发现的重复措辞，复核CueGCL、S3-CL等文档上下文。

更新了GCL术语审查报告第4.9节，作为第二轮修订记录。没有改动作者公式、代码结论、实验数值、论文证据等级或项目硬约束；没有新增论文、训练或跨分支综合。

## 2026-11-30 — E分支状态文件整理

将STATE收敛为当前研究定位、已完成工作、主要认识、资产与证据边界、W005阶段1关系和当前接续。原30轮、S3.1–S3.4及质量/术语审查的详细记录继续保留在LOG和固定报告中；本分支方向内部研究已完成，暂无自动待办。


## 2026-11-30 — W005阶段1关闭后的分支入口整理

- 将分支README调整为E方向知识资产导航，明确方向内部研究已完成、当前暂停和主要资料入口；
- 将分支AGENTS调整为知识资产分支规则，项目级目标与正式约束统一指向main；
- 将本地RESEARCH_TOPIC、DECISIONS和SHARED_METHOD_DEVELOPMENT改为main权威文件入口，避免维护重复副本；
- 在RESEARCH_GUIDE顶部标明历史指南属性，并修正STATE入口；
- 本轮仅整理导航和连续性规则，未新增论文研究、方法候选或Suitable实验。


## 2026-12-01 — ASP 2023与TNNLS 2025同名方法的谱系描述修正

- 根据W005方法谱系研究对AAAI 2023 ASP正式论文和TNNLS 2025 ASP/ASP-adaptive全文进行并列核查，修正此前可能造成的直接继承关系误读。
- AAAl 2023 ASP与TNNLS 2025论文是两篇独立论文，简称相同且作者有重合；当前未发现2025论文引用AAAI 2023 ASP，故不认定为直接前后继承。
- TNNLS 2025论文内部ASP→ASP-adaptive是明确版本发展：固定视图组合改为节点自适应组合及多尺度结构聚合。
- AAAI 2023 ASP保留属性保持、结构保持和跨模块对比三个目标；不能把2025基础ASP没有跨模块对比写成“删除2023跨模块目标”。
- AMPGCL对ASP的作者描述也需与原方法区分：ASP 2023已有跨模块对比，不能称其为两个完全独立模块。
- 已修订ASP_2023.md与ASP_adaptive.md；未新增论文、未改动作者公式或实验数值，未启动训练。


## 2026-12-02 — W005-E补充AFECL单篇方法资产

- 新增AFECL（AAAI 2025）方法文档，核对正式论文Eq.(1)–(8)、Algorithm 1及作者公开GAT、边损失、训练和数据工具代码。
- 核实AFECL的真实学习对象为端点节点表示拼接形成的边表示；line graph中共享端点的其他边为正向比较，不共享端点的边为负向比较。该方法是单图观察下的边—边对比，不存在常规双视图节点InfoNCE。
- 边级损失经边的两个端点回传至共享GAT，最终仍读取节点表示。边采样仅选择参与对比的真实边，不等于构造两个图视图。
- 公开训练脚本每个epoch用下游测试准确率选择预训练checkpoint，存在测试集参与模型选择问题；不将该公开评价代码视为严格冻结线性协议。
- 更新E方法目录、STATE及LOG；本地方法主文档计数更新为67份。未运行作者代码或训练。


### AFECL论文公式与作者代码分母范围补核（2026-12-02）

进一步逐式核对正式论文Eq.(6)和作者loss.py：论文分母按当前边两端枚举候选边；公开实现的line graph相似度矩阵分母覆盖全部采样边，分子则取自身及line graph邻接边。论文公式与代码负样本候选范围并非完全相同，已在AFECL方法文档和README中明确区分。未运行代码。
