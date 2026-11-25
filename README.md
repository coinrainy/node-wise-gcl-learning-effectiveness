# GCL Research Workspace

本仓库用于持续开展和记录一项无监督节点级图对比学习（GCL）研究。

研究主题和基本任务边界已经确认。仓库提供从文献研究、方法设计到实现与实验记录的基本位置；历史资料只在对当前研究确有帮助时按需迁移，不批量导入旧项目。

## 研究主题

研究主题描述、目标和任务边界见 [research/RESEARCH_TOPIC.md](research/RESEARCH_TOPIC.md)。

当前研究状态以 [research/STATE.md](research/STATE.md) 为唯一入口。第二阶段整体整合见 [research/PHASE2_INTEGRATED_REVIEW.md](research/PHASE2_INTEGRATED_REVIEW.md)，机制级恢复索引见 [research/LEARNING_MECHANISM_INDEX.md](research/LEARNING_MECHANISM_INDEX.md)。

## 仓库结构

```text
.
├── README.md
├── AGENTS.md
├── .gitignore
├── research/
│   ├── RESEARCH_TOPIC.md
│   ├── STATE.md
│   ├── LOG.md
│   ├── DECISIONS.md
│   ├── PHASE1_SYNTHESIS.md
│   ├── PHASE2_DIRECTION_DISCOVERY.md
│   ├── PHASE2_INTEGRATED_REVIEW.md
│   └── LEARNING_MECHANISM_INDEX.md
├── literature/
│   ├── README.md
│   ├── INDEX.csv
│   └── papers/
│       ├── README.md
│       └── PAPER_TEMPLATE.md
├── methods/
│   ├── README.md
│   └── METHOD_TEMPLATE.md
└── experiments/
    ├── README.md
    └── EXPERIMENT_TEMPLATE.md
```

## 各部分职责

- `research/`：研究主题、唯一当前状态、过程日志和重要决策。
- `literature/`：经过筛选的论文索引及单篇论文阅读记录。
- `methods/`：已有充分研究依据的方法设计与版本说明。
- `experiments/`：可追溯的实验设置、实际结果和分析。
- `AGENTS.md`：GPT、Codex 和其他协作者遵循的研究与维护规则，包括研究方向持续发展、已有论文判断和防止过早收敛的原则。

## 基本工作流程

1. 开始工作前，先阅读 `AGENTS.md`、`research/STATE.md` 和本轮相关记录；方向发现任务还应阅读 `research/PHASE2_INTEGRATED_REVIEW.md` 与 `research/LEARNING_MECHANISM_INDEX.md`。
2. 新增论文前检查 `literature/INDEX.csv`；需要形成阅读记录时复制论文模板。
3. 只有当一个想法已有足够依据、值得形成完整方案时，才建立方法文档。
4. 实际开展实验时，复制实验模板记录配置、代码版本、随机种子和结果。
5. 每轮有实质进展时追加 `research/LOG.md`；重要方向决策写入 `research/DECISIONS.md`。
6. `research/STATE.md` 始终作为当前进度的唯一权威入口。

## 记录原则

- 区分论文事实、作者报告的结果、本项目实验结果、分析判断和待验证假设。
- 不把论文被提及或列入旧文献库等同于已经阅读或核实。
- 不批量迁移与当前研究无关的历史资料。
- 不创建重复的状态文件、论文索引或历史总档案。
- 未运行的实验不得填写推测结果；失败和不利结果也应保留。
