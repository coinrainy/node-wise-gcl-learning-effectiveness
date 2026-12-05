# Repository Branch Map

本文件是当前仓库唯一分支导航。日常工作入口只有 main、W005 和 B/E/F论文资产分支。其他分支均为历史归档，不应在新对话中自动读取，也不应从其旧STATE、AGENTS、提示词或方法候选恢复当前任务。

## 当前工作分支

| 分支 | 职责 | 状态 |
|---|---|---|
| `main` | 项目目标、正式决策、用户GCL研究兴趣和全局规则 | 权威入口 |
| [`phase2/w005-open-gcl`](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/phase2/w005-open-gcl) | 开放式GCL方法研究 | 当前唯一活跃研究分支 |

## 论文知识资产分支

| 分支 | 资料范围 | 使用方式 |
|---|---|---|
| [B](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/phase2/w005-b-negative-learning) | 节点正负关系、负样本和候选比较 | 按当前问题查阅 |
| [E](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/phase2/w005-e-group-learning) | 群体、成员、集合关系和多粒度学习 | 按当前问题查阅 |
| [F](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/phase2/w005-f-task-organization) | 不同学习对象、表示来源和训练组织 | 按当前问题查阅 |

B/E/F是资料存放视角，不是当前研究路线，也不要求组合。当前发现有7篇论文在多个分支出现同名记录：DNGCL、LCN、gCooL、CDLG、DCMSL、SUBG-CON、Str-GCL；其中LCN有三份记录。这些是同一论文的不同角度/深度笔记，不是额外独立论文。查阅时先选证据最完整的主记录，只有存在明确补充内容时才查其他副记录；不得把重复记录当作多份独立证据或多篇文献。

## 跨分支重复论文记录

以下文件名对应同一篇论文的不同角度或不同深度笔记，不是独立论文。为避免重复阅读，先查主记录；只有确实需要补充视角时再打开副记录。

| 论文 | 首选主记录 | 其他记录的用途 |
|---|---|---|
| DNGCL | F | B仅在核查腐化负样本/负对象边界时补充 |
| LCN | F | B/E为较早或较短的角度性记录 |
| gCooL | B | E为群体学习视角的简要补充 |
| CDLG | E | F为训练组织视角的补充 |
| DCMSL | F | E为群体/成员视角的补充 |
| SUBG-CON | E | F为简要任务组织摘要 |
| Str-GCL | E | F为较简洁的任务组织摘要 |

这些主次关系是资料检索规则，不代表论文质量排名或研究方向优先级。引用时仍应回到原文、代码和对应单篇资产核实。
 
## 历史归档分支

| 分支 | 归档内容 | 使用边界 |
|---|---|---|
| `phase2/direction-2` | 早期方向二探索 | 旧阶段已结束，不恢复其候选和下一步 |
| `phase2/direction-3` | 早期方向三探索 | 旧阶段已结束，不恢复其候选和下一步 |
| `phase2/integrated-review` | 早期跨方向整合、方法构思及实验过程 | 历史材料，不作为当前方法入口 |
| `phase2/w005-stage1-independent-review` | W005阶段1独立反向审查 | 已完成的审查档案，仅在核查审查依据时查阅 |
| `codex/group-weak-relations-cora` | 群体弱关系方法的Cora实验代码、协议和结果 | 已结束的具体实验档案；不代表当前研究方向或实验授权 |

历史归档分支仅在用户明确要求追溯历史、复核实验或查找原始记录时打开。当前研究以main和W005最新状态为准。
