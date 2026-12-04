# W005：开放式 GCL 方法研究

**当前分支：** `phase2/w005-open-gcl`

**当前任务：** 利用已有 GCL 研究积累，主动探索不同的无监督节点级 GCL 学习方式，逐步发展出完整、有依据且有研究价值的方法。

## 新对话入口

1. 阅读 main 的 `AGENTS.md`、`research/RESEARCH_TOPIC.md`、`research/DECISIONS.md`。
2. 阅读本分支的 `AGENTS.md`、`research/STATE.md`、`research/method-research/ROUTES.md`。
3. 需要了解历史构思时，查阅 [方法研究报告索引](research/method-research/README.md)；需要恢复已有论文知识时，查阅 [知识资产导航](research/knowledge/README.md)。

当前只有一个统一的方法研究入口。此前的三个独立研究入口已经归档，不再作为新对话启动方式。

## 主要文件

| 位置 | 用途 |
|---|---|
| [AGENTS.md](AGENTS.md) | 当前研究规则与协作要求 |
| [research/STATE.md](research/STATE.md) | 当前研究状态 |
| [research/LOG.md](research/LOG.md) | 研究过程记录 |
| [research/README.md](research/README.md) | 研究资料导航 |
| [method-research/ROUTES.md](research/method-research/ROUTES.md) | 六条开放研究路线 |
| [method-research/README.md](research/method-research/README.md) | 历史方法报告索引 |
| [knowledge/README.md](research/knowledge/README.md) | 论文与阶段1知识资产 |
| [archive/README.md](research/archive/README.md) | 历史资料说明 |

## 研究路线

六条路线并列开放：关系证据与节点比较、真实负样本集合、群体成员参与、多粒度任务、多来源表示、训练过程动态变化。它们是思考视角，不是固定方法模块或优先级。具体说明见 [ROUTES.md](research/method-research/ROUTES.md)。

## 已有知识资产

B/E/F 分支保存单篇论文研究资产；本分支的 `knowledge/` 保存阶段1总体 GCL 认识、P001–P202 记录及 B/E 综合梳理。它们是可按需调用的知识基础，不规定当前必须研究的方向。

## 当前状态

- 没有正式确定的方法候选或默认延续的具体方法主线。
- 历史方法报告全部保留并建立索引；工作性构思不自动成为当前主线。
- 保留传统节点级真实负样本学习是项目约束，但不是每轮构思的默认创新位置；详见 main 的 D002。
- 未经用户明确授权，不修改 Suitable、不启动训练。
