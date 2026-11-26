# GCL Research Workspace

本仓库用于持续开展一项面向真实同配属性图的无监督节点级图对比学习（GCL）研究。研究主题与任务硬约束以 [research/RESEARCH_TOPIC.md](research/RESEARCH_TOPIC.md) 为准；当前进度只以 [research/STATE.md](research/STATE.md) 为准。

## 当前研究状态

当前工作分支：`codex/group-weak-relations-cora`。已从 `phase2/integrated-review@5e7772a` 恢复并完成节点级强关系与群体级弱关系联合对比的首轮实现和 Cora 实验。

完成 106 次预训练、3 个开发与 5 个独立确认编码器种子、冻结 H 线性分类和本轮独立封存测试。结构集合未超过可靠多正＋屏蔽、单袋及匹配随机切袋；根据测试前验证结果，本轮不扩展 Photo，不继续调参。结论仅针对该具体实现，不关闭整个群体关系方向。

- [当前状态与下一步](research/STATE.md)
- [完整实现与方法](methods/GROUP_WEAK_RELATIONS.md)
- [完整实验、机制分析和复现入口](experiments/group_weak_relations_20261126/REPORT.md)
- [实验前协议](experiments/group_weak_relations_20261126/PROTOCOL.md) 与 [全部指标和冻结清单](experiments/group_weak_relations_20261126/results/)

## 新对话恢复入口

开始新对话时按以下顺序恢复，避免把历史建议误当成当前任务：

1. 阅读 [AGENTS.md](AGENTS.md)，遵循研究和仓库协作规则。
2. 阅读 [研究主题与任务约束](research/RESEARCH_TOPIC.md)。
3. 阅读 [当前状态](research/STATE.md) 和 [正式决策](research/DECISIONS.md)；如有冲突，以用户正式决策和最新可核实证据为准。
4. 按当前任务选择性阅读 [第一阶段整体认识](research/PHASE1_SYNTHESIS.md)、[第二阶段整体整合](research/PHASE2_INTEGRATED_REVIEW.md)、[第三阶段整体复盘](research/PHASE3_OVERALL_REVIEW_2026-11-26.md)。
5. 需要恢复具体机制时，先查 [学习机制索引](research/LEARNING_MECHANISM_INDEX.md)，再打开对应原始研究报告；不要因为索引提及某篇论文就认定其已全文或代码核查。
6. 新增或核查论文前查阅 [正式论文索引](literature/INDEX.csv) 和 [历史编号映射](literature/ID_ALIASES.md)。历史研究过程见 [research/LOG.md](research/LOG.md)，通常只需查阅相关记录，不必每轮从头阅读。

## 核心文件职责

| 位置 | 职责 |
|---|---|
| [AGENTS.md](AGENTS.md) | GPT、Codex 和协作者遵循的研究规则 |
| [research/RESEARCH_TOPIC.md](research/RESEARCH_TOPIC.md) | 原始研究主题、任务定义和硬约束 |
| [research/STATE.md](research/STATE.md) | 唯一当前状态入口：已完成事项、有效认识、未解决问题和下一步 |
| [research/DECISIONS.md](research/DECISIONS.md) | 用户确认的正式研究决策及适用范围 |
| [research/LOG.md](research/LOG.md) | 按时间追加的研究历史、证据修正和过程记录 |
| [research/PHASE1_SYNTHESIS.md](research/PHASE1_SYNTHESIS.md) | 第一阶段形成的 GCL 整体学习认识 |
| [research/PHASE2_INTEGRATED_REVIEW.md](research/PHASE2_INTEGRATED_REVIEW.md) | 第二阶段方向发现及前序专题研究整合 |
| [research/PHASE3_OVERALL_REVIEW_2026-11-26.md](research/PHASE3_OVERALL_REVIEW_2026-11-26.md) | 第三阶段 A/B 研究、候选压力测试及阶段复盘 |
| [research/LEARNING_MECHANISM_INDEX.md](research/LEARNING_MECHANISM_INDEX.md) | 按实际学习机制恢复既有知识的工作索引，不是固定方向或创新空白清单 |
| [literature/INDEX.csv](literature/INDEX.csv) | 唯一正式论文索引及阅读/核查状态 |
| [literature/ID_ALIASES.md](literature/ID_ALIASES.md) | 去重后历史论文编号到正式编号的映射 |
| [methods/](methods/README.md) | 仅保存已有充分依据、值得正式设计的方法 |
| [experiments/](experiments/README.md) | 保存可追溯的实际实验设置与结果 |

## 仓库结构

```text
.
├── README.md
├── AGENTS.md
├── research/
│   ├── RESEARCH_TOPIC.md
│   ├── STATE.md
│   ├── DECISIONS.md
│   ├── LOG.md
│   ├── PHASE1_SYNTHESIS.md
│   ├── PHASE2_INTEGRATED_REVIEW.md
│   ├── PHASE3_*_2026-11-*.md
│   └── LEARNING_MECHANISM_INDEX.md
├── literature/
│   ├── README.md
│   ├── INDEX.csv
│   ├── ID_ALIASES.md
│   └── papers/
├── group_gcl/                 # 本轮无标签训练、验证、封存、测试和分析
├── configs/group_weak_relations/
├── third_party/grace/         # 固定作者版本及许可证
├── scripts/
├── tests/
├── methods/
└── experiments/
```

## 基本维护原则

- `STATE.md` 只描述当前状态；详细过程追加到 `LOG.md`，不在状态文件中重复堆积历史。
- `DECISIONS.md` 只记录用户确认的正式决策；助手建议、临时候选和阶段性下一步不自动成为正式决策。
- `LEARNING_MECHANISM_INDEX.md` 用于定位具体机制及证据，不是固定研究方向分类，也不能仅凭已有先例关闭宽泛方向。
- `INDEX.csv` 中阅读状态、核实状态应如实记录；题录核实、摘要阅读、机制核查和代码静态检查不能互相替代。
- 历史编号合并时使用 `literature/ID_ALIASES.md` 保留映射，不破坏旧报告引用。
- 不批量迁移旧论文库，不为未读论文创建空笔记，不删除失败尝试和重要修正。
- 只有方法思想有充分依据时才建立正式方法文档；只有真实运行后才记录实验结果。
