# 三个独立的GCL方法研究入口

本目录为W005的三个独立研究对话提供工作空间。三个入口采用不同的构思出发点，共同服务于同一个目标：探索无监督节点级GCL的不同学习方式，并逐步发展完整方法。

三个入口是研究视角，不是互斥领域，也不是必须完成的三个任务。可以独立发展；研究中发现自然联系时，也可以交叉。

## 新对话启动材料

每个新对话分两步：

1. 先使用[共用项目背景恢复提示词](00-CONTEXT-RECOVERY-PROMPT.md)，将其中的“本轮研究入口目录”替换为本轮目录。背景恢复只做一次，不开始方法构思。
2. 背景恢复完成后，发送对应入口的`START_PROMPT.md`，正式开始该入口的研究。

三个对话使用同一份背景恢复提示词，但分别使用不同的研究启动提示词。

## 三个入口

| 入口 | 主要出发点 | 目录 |
|---|---|---|
| 01 | 从已有GCL方法与研究问题出发 | [01-gcl-methods-and-problems](01-gcl-methods-and-problems/README.md) |
| 02 | 从不同论文的设计差异与联系出发 | [02-cross-paper-differences-and-connections](02-cross-paper-differences-and-connections/README.md) |
| 03 | 从其他领域的成熟方法出发 | [03-cross-domain-mature-methods](03-cross-domain-mature-methods/README.md) |

## 共同知识基础

- [项目目标](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/RESEARCH_TOPIC.md)
- [正式决策](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/DECISIONS.md)
- [B论文资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/phase2/w005-b-negative-learning/research/w005_methods/README.md)
- [E论文资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/phase2/w005-e-group-learning/research/w005_methods/README.md)
- [F论文资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/phase2/w005-f-task-organization/research/w005_methods/README.md)
- [阶段1总体GCL研究认识](../stage1/final-overall-gcl-understanding-2026-11-29.md)
- [P001–P202论文记录](../paperwise_problem_collection/README.md)

B、E及其交叉是当前初始研究重点，不是最终边界。F和其他GCL知识按需调用；第三个入口不要求所有跨领域思想都必须对应B/E。

## 对话与记录

每个对话选择一个入口，独立维护自己的STATE、LOG、研究报告和`IDEATION_ISSUES.md`（记录GPT方法构思过程中遇到的实质性问题）。不需要默认读取另外两个入口的研究记录；若研究中出现直接联系，可以按需查看。

三个对话共用W005分支，因此各自只修改自己的入口目录，不覆盖W005共享STATE、LOG、README和研究指南。提交时先同步分支最新内容，保留其他入口已经提交的改动。

此前临时方法探索记录已从当前工作区清理，不作为三个新入口的起点。

未经用户明确授权，不修改Suitable、不启动训练。
