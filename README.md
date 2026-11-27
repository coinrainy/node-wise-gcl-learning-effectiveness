# GCL Research Workspace

本仓库持续开展面向真实同配属性图的无监督节点级图对比学习研究，目标是发展具有独立贡献、改善冻结节点表示分类的完整 GCL 方法。研究主题、任务要求和协作方式见 [RESEARCH_TOPIC](research/RESEARCH_TOPIC.md) 与 [AGENTS](AGENTS.md)。

## 当前研究分支

| 工作 | 分支 | 当前状态入口 |
|---|---|---|
| W001：群体关系组织节点共同学习 | [phase2/integrated-review](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/phase2/integrated-review) | [STATE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/STATE.md) |
| W002：开放式 GCL 方法研究 | [phase2/w002-open-gcl](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/phase2/w002-open-gcl) | [STATE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w002-open-gcl/research/STATE.md) |
| W003：基于已有 GCL 研究的方法发展 | [phase2/w003-open-gcl](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/phase2/w003-open-gcl) | [STATE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w003-open-gcl/research/STATE.md) |

main 保留较早的研究状态，主要作为历史入口。phase2/direction-2 和 phase2/direction-3 保留已暂停专题的历史资料；恢复具体工作时，以对应分支的 STATE 和用户最新要求为准。

## 新对话恢复方式

1. 阅读本分支 AGENTS.md 和 research/RESEARCH_TOPIC.md。
2. 切换到所要继续的研究分支，阅读该分支的 research/STATE.md。
3. 根据当前问题查阅 DECISIONS.md、RESEARCH_GUIDE.md、相关报告、论文和实验记录。

## 主要文件

- AGENTS.md：研究目标、推荐工作方式与协作分工。
- research/RESEARCH_TOPIC.md：长期研究目标和任务定义。
- research/STATE.md：当前分支的工作状态。
- research/DECISIONS.md：正式研究决策。
- research/RESEARCH_GUIDE.md：已有研究、机制和历史实验的入口。
- research/LOG.md：重要研究过程与调整记录。
- literature/：论文索引、证据状态和阅读记录。
- methods/：完整方法方案。
- experiments/：实验配置、结果和分析。

## 研究方式

从已有 GCL 方法、重要研究问题、成熟学习思想和可信实验出发，理解完整学习过程，继承有效机制并发展有价值的学习方式。默认以 GRACE 作为方法开发起点，再根据具体研究问题选择匹配的成熟方法进行比较。研究范围保持开放，实验和方法判断以可追溯证据为依据。
