# GCL Research Workspace

面向真实同配属性图的无监督节点级图对比学习，发展具有独立研究贡献、能够改善冻结节点表示分类效果的完整 GCL 方法。

项目目标见 [RESEARCH_TOPIC](research/RESEARCH_TOPIC.md)，正式决策见 [DECISIONS](research/DECISIONS.md)，全局协作规则见 [AGENTS](AGENTS.md)。

## 项目入口

- [项目目标与任务边界](research/RESEARCH_TOPIC.md)
- [正式研究决策](research/DECISIONS.md)
- [当前项目状态](research/STATE.md)
- [分支与工作区说明](research/BRANCHES.md)
- [W005 当前研究工作区](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/phase2/w005-open-gcl)
- [W005 当前状态](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/STATE.md)
- [W005 方法研究报告索引](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/method-research/README.md)
- [W005 知识资产导航](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/knowledge/README.md)

## 当前工作

| 工作区 | 分支 | 职责 |
|---|---|---|
| 项目管理 | `main` | 项目目标、正式决策、全局规则和分支导航 |
| 当前研究 | [W005](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/phase2/w005-open-gcl) | 开放式 GCL 方法研究 |
| 论文资产 | B / E / F | 单篇论文研究资产，供 W005 按需调用 |

## 主要知识资产

- **B：** 节点比较关系、正负样本组织和负样本学习。
- **E：** 群体形成、成员参与、集合匹配和多粒度学习。
- **F：** 学习任务、表示来源、共享参数与训练组织。
- **W005 knowledge：** 阶段1总体 GCL 认识、P001–P202 论文记录及 B/E 综合梳理。

B/E/F 是知识组织视角，不预设当前方法方向。相关入口和历史分支说明见 [BRANCHES](research/BRANCHES.md)。

## 实验

实验代码、配置和原始训练结果保留在 [Suitable 实验仓库](https://github.com/coinrainy/Suitable)。未经用户明确授权，不修改 Suitable、不启动训练。论文作者结果与本项目实测结果必须分别记录。
