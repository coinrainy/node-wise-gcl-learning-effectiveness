# Current Research State — 共同研究入口

> 2026-11-28：W001—W004 整体研究整合与研究方式调整完成。main 从旧候选一方向发现状态转为共同知识与研究导航，不承担具体 W 的工作状态。

> 2026-11-30：W005阶段1总体GCL研究认识已通过最终验收并正式关闭；原RQ1问题列表已退出当前研究框架。W005已完成B/E/F首轮地图质量修订、三组深入比较及整体评估，并补核NML-GCL、Node Similarity；A的宽泛关系—负向角色线索暂不作为优先研究机会。R04进一步补核ECML-PKDD 2023的Input-aware and Cluster-aware Regularization，发现按节点Silhouette置信度调整群体成员正向贡献已有直接先例；因此宽泛的节点级群体贡献加权不再作为研究空白。当前转向定向比较节点群体置信度在正向成员、群体负向候选和节点身份负向作用中的分工，尚未确定新研究问题或方法。各W当前任务仍以对应分支STATE和用户最新要求为准。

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
| W005 | [研究资料导航](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/README.md) · [W005 STATE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/STATE.md) · [总体认识](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/stage1/final-overall-gcl-understanding-2026-11-29.md) · [R04群体任务比较](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/w005-group-task-participation-and-node-identity-contrast-2026-11-30.md) · [Input-aware and Cluster-aware Regularization（2023）方法核查](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/W005_METHOD_INPUT_AWARE_CLUSTER_AWARE_REGULARIZATION_2023.md)：按节点群体置信度调整成员正向贡献已有直接先例；下一步比较群体置信度在正负角色中的分工，尚未确定研究机会。 |

当前W005状态：阶段1总体认识、首轮地图质量修订、三组深入比较及整体评估已完成。补核Node Similarity与NML-GCL后，A的宽泛关系—负向角色协调暂不优先。R04补核Input-aware and Cluster-aware Regularization（ECML-PKDD 2023），确认节点级Silhouette权重调整群体成员正向贡献已有直接先例，因此宽泛的节点级群体贡献加权不再作为研究空白。下一步定向比较节点群体置信度在正向成员、其他群体负向候选和节点身份负向作用中的分工，尚未确定新研究问题或方法。未修改项目正式约束，未启动新实验。详情见[W005研究导航](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/README.md)。

## 历史连续性
旧 main STATE 保留在[调整前快照 abef63d4](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/abef63d4ce199420ef46039612fb35fe77ad8133/research/STATE.md)，其中阶段、候选优先级与待办仅作历史。各 W 的完整报告、索引、日志、正式决定、实验及旧专题分支保留不删。本轮未改 Suitable、未审计所有原始产物或重新训练。
