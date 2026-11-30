# Current Research State — 共同研究入口

> 2026-11-28：W001—W004 整体研究整合与研究方式调整完成。main 从旧候选一方向发现状态转为共同知识与研究导航，不承担具体 W 的工作状态。

> 2026-11-30：W005阶段1总体GCL研究认识已通过最终验收并正式关闭；原RQ1问题列表已退出当前研究框架。W005已完成B/E/F首轮地图质量修订、三组深入比较及整体评估，并补核NML-GCL、Node Similarity；A的宽泛关系—负向角色线索暂不作为优先研究机会。R04补核ECML-PKDD 2023的Input-aware and Cluster-aware Regularization，R05进一步对照HomoGCL、S3-CL、DPCAC、HALO、Node Similarity、GRAPE、ProGCL、NML-GCL等，确认群体正向成员加权、负向候选筛选、节点对贡献调整和负样本可靠性已有多种先例；宽泛的节点群体置信度角色协调不再作为研究机会。已完成群体关系产生、更新与反馈路径的第一轮机制地图，区分固定外部关系、周期重估、可学习关系模型交替更新、停止梯度群体分配、可微软分配和EMA/动量目标。当前没有证据证明自我强化或关系滞后已构成项目实际研究缺陷；下一步定向比较代表方法的作者消融与Suitable历史证据，判断反馈路径是否具有独立冻结分类价值，尚未确定新研究问题或方法。各W当前任务仍以对应分支STATE和用户最新要求为准。

## 当前研究目标
面向真实同配属性图，发展有独立贡献、改善冻结节点表示分类的完整无监督节点级 GCL。任务定义见 [RESEARCH_TOPIC](RESEARCH_TOPIC.md)。原节点间学习效果差异保留为开放研究视角，原五阶段安排不恢复。具体研究问题与框架开放；正式方向由用户决定。原整合轮未提出新方法、未启动新实验；W005后续探索见其独立状态。

## 共同研究基础
[SHARED_METHOD_DEVELOPMENT](SHARED_METHOD_DEVELOPMENT.md) 整合成熟完整方法、历史正面结果、反例、四 W 最新实验和研究发展方式。共同指导见 [AGENTS](../AGENTS.md)：取消默认 GRACE 优先，不指定其他底座；根据完整学习目的选择方法与比较。共同知识在 main 集中维护，分支独立保留状态。2026-11-28已将按相互关联的完整学习方式推进、多轮共同判断及每轮任务/质量接续写入[共同指导](../AGENTS.md#持续研究按实际任务推进并保留共同判断)，同步W001–W005；各W当前实际任务与下一步以各自STATE为准，不改变历史研究结论及选题/实验授权边界。历史正式决策按适用范围解释，用户最新要求优先。

## 研究工作
| 工作 | 当前状态及入口 |
|---|---|
| W001 | [STATE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/STATE.md)：25轮，两次实验已结束，具体R21及R24/R25修订链暂缓；从成熟完整方法、有效群体/负学习组织发展。 |
| W002 | [STATE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w002-open-gcl/research/STATE.md)：3轮，具体参照、交替关系及完整/部分观察候选暂缓，无实验；独立开放构思。 |
| W003 | [STATE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w003-open-gcl/research/STATE.md)：8轮，R8已实际完成48条件训练并停止该实现，后续内容校准无新训练；不默认继续困难正。 |
| W004 | [STATE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w004-open-gcl/research/STATE.md)：8轮，179组训练/续训条件及Diag20已记录，逐对负作用有有限线索，成员独立价值与跨图收益未证；V20仅计划于已提交记录。 |
| W005 | [研究资料导航](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/README.md) · [W005 STATE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/STATE.md) · [总体认识](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/stage1/final-overall-gcl-understanding-2026-11-29.md) · [R09融合表示组织比较](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/w005-fused-representation-direct-contrast-vs-branch-training-2026-11-30.md)：融合表示直接训练与分支训练后组合均已有成熟先例，尚未形成独立研究机会；下一步返回阶段1总体GCL问题地图，检查B/E/F之外尚未充分比较的具体学习困难。 |

当前W005状态：阶段1总体认识、首轮地图质量修订、三组深入比较及整体评估已完成。A的宽泛关系—负向角色协调、R04/R05的节点群体置信度角色协调、R06/R07的关系更新反馈均未形成独立研究机会。R08确认群体/成员/邻域/子图任务和多任务组织已有丰富先例，项目历史没有证明额外群体/成员任务优于自身属性辅助。R09确认融合表示直接训练与分支训练后组合均已有成熟先例；MUSE提供融合目标直接消融，但跨同配属性图、相同节点级GCL任务和匹配预算的统一比较不足，不能据此形成新研究问题。下一步返回阶段1总体GCL研究问题地图，检查正向关系、多视图/表示来源和对比目标组织等B/E/F之外尚未充分比较的具体学习困难。复用现有台账和专题资产，不重新逐篇精读，不预设研究空白或方法。未修改项目正式约束，未启动新实验。详情见[W005研究导航](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/README.md)。

## 历史连续性
旧 main STATE 保留在[调整前快照 abef63d4](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/abef63d4ce199420ef46039612fb35fe77ad8133/research/STATE.md)，其中阶段、候选优先级与待办仅作历史。各 W 的完整报告、索引、日志、正式决定、实验及旧专题分支保留不删。本轮未改 Suitable、未审计所有原始产物或重新训练。
