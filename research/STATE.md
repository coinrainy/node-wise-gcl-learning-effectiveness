# Current Research State

## 当前主题

研究主题描述和基本任务边界已确认，见 `research/RESEARCH_TOPIC.md`。

## 当前阶段

仓库建设已完成。候选一正式研究采用“整体认识 → 方向发现 → 具体阅读 → 综合比较 → 方法形成”的开放式推进方式。

当前准备进入第一阶段：建立候选一相关 GCL 研究的整体认识。

## 已完成工作

- [x] 完成仓库目录、导航和基础模板
- [x] 确认研究主题描述、研究目标与任务硬约束
- [x] 完善从 GCL 整体学习过程理解方法的原则
- [x] 明确跨领域技术借鉴和相关工作判断原则
- [x] 修正冻结线性评价中的标签使用说明
- [x] 完善论文、方法、实验和决策记录模板
- [x] 确定候选一的研究推进方式
- [ ] 建立候选一相关 GCL 研究的整体认识
- [ ] 从已有研究中归纳值得探索的不同研究方向
- [ ] 针对方向深入阅读并比较相关工作
- [ ] 综合判断研究机会并形成方法

## 当前有效判断

- 研究主题保持开放，不预设具体技术路线、方法框架或创新位置。
- 节点间学习效果差异是研究视角，不预先认定为缺陷、公平性问题或必须消除的差异。
- 分析 GCL 论文和研究机会时，从完整方法及其各环节相互作用出发。
- 不因单篇论文覆盖某个具体机制就直接否定整个研究方向；同时不为保留方案制造表面差异。
- 跨领域成熟思想和具体实现均可借鉴，前提是结合节点级 GCL 任务进行合理适配。
- 预训练不使用真实节点标签、类别数或标签派生信息；冻结线性评价阶段使用下游训练集标签训练线性分类器，不更新预训练编码器。
- 历史资料按当前研究价值筛选，不批量迁移旧论文库、旧方法或已结束项目。
- 研究方向应从已有 GCL 方法和学习机制中自然归纳，不预先设置固定分类，也不要求每个方向都必须保留。

## 研究推进方式

1. **整体认识：** 利用已有研究积累并针对性补充文献，理解候选一相关 GCL 方法的完整学习过程及其变化。
2. **方向发现：** 根据实际论文和机制，自然归纳少量具有不同学习思想的研究方向，不预设方向类别。
3. **具体阅读：** 对值得研究的方向选择代表性论文深入阅读，必要时核查官方实现和跨领域工作。
4. **综合比较：** 比较不同方向的研究价值、已有覆盖、学习机制和潜在方法空间。
5. **方法形成：** 选择值得尝试的核心思想，形成完整方法并进入实现和实验。

各阶段按实际研究进展灵活推进，不机械规定论文数量或轮次。已有论文优先恢复历史阅读记录，只补充缺失和未核实内容，避免重复劳动。

## 下一步

开展第一阶段：利用已有研究积累，针对性补充候选一相关 GCL 工作，建立整体方法认识。先展示初步认识和自然归纳的研究方向，再决定哪些方向值得深入阅读。


## Current status — 2026-11-25

Phase 1 has begun with a broad 2023–2026 GCL literature sweep. The initial survey is recorded in `research/PHASE1_INITIAL_SURVEY.md`. The pool now spans direct node-wise learning difficulty/imbalance, node-specific positive sampling and neighborhood relations, pairwise negative-sample quality, message-passing/contrastive-gradient interactions, representation geometry, and training dynamics. These are temporary retrieval categories, not selected research directions.

Highest-priority close precedents identified so far: POT, HCHSM, G2CL, MIRAGE, and ASPECT. Important adjacent mechanisms include NeCo, HomoGCL, NCLA, ROSEN, HEATS, GPS, RELGCL, GRAPE, ReGCL, PiGCL, SPGCL, AdaS, AUGCL, PUGCL, and NeRS.

Phase 1 is **not complete**. Several 2026 papers are currently abstract-level or have only partial method verification. Continue broad retrieval and primary-source checks before choosing papers for deep reading or designing a method. Do not treat any candidate as the selected direction.
