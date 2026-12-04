# Repository Branch Map

本文件说明当前仓库各分支的职责。分支名称和状态以 GitHub 当前实际分支为准。

## 当前工作分支

| 分支 | 类型 | 职责 | 状态 |
|---|---|---|---|
| `main` | 项目管理 | 项目目标、正式决策、全局规则、分支导航 | 当前权威入口 |
| [`phase2/w005-open-gcl`](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/phase2/w005-open-gcl) | 方法研究 | 开放式无监督节点级 GCL 方法研究 | 当前唯一活跃研究分支 |

## 论文知识资产分支

| 分支 | 资料范围 | 使用方式 |
|---|---|---|
| [`phase2/w005-b-negative-learning`](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/phase2/w005-b-negative-learning) | 节点比较关系、正负样本和负样本学习 | W005 按研究问题定向调用 |
| [`phase2/w005-e-group-learning`](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/phase2/w005-e-group-learning) | 群体、成员、集合关系和多粒度学习 | W005 按研究问题定向调用 |
| [`phase2/w005-f-task-organization`](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/phase2/w005-f-task-organization) | 学习任务、表示来源、共享参数和训练组织 | W005 按研究问题定向调用 |

B/E/F 是知识资产组织方式，不是三个当前方法研究方向，也不要求每个方法都跨分支组合。

## 历史研究分支

以下分支保留用于 Git 历史追溯，不作为当前研究入口：

- `phase2/direction-2`、`phase2/direction-3`：早期方向探索。
- `phase2/integrated-review`：早期综合研究工作。
- `phase2/w005-stage1-independent-review`：W005 阶段1独立审查工作。
- `codex/group-weak-relations-cora`：早期 Cora 诊断实验记录。

这些分支没有在本次整理中删除或重命名。若未来需要恢复其中的资料，应先比较其与当前 main/W005 的内容，避免直接把旧状态或旧指导带回当前工作区。

## 当前默认使用方式

新研究从 main 和 W005 开始；B/E/F 仅按需调用。不要从历史分支启动新对话，也不要将历史分支中的旧方法候选或默认底座当作当前决定。
