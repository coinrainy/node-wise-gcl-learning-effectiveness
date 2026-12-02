# 三个独立的GCL方法研究入口

本目录为W005的三个独立研究对话提供工作空间。三个入口采用不同的构思出发点，共同服务于同一个目标：探索无监督节点级GCL的不同学习方式，并逐步发展完整方法。

三个入口是研究视角，不是互斥领域，也不是必须完成的三个任务。可以独立发展；研究中发现自然联系时，也可以交叉。

## 三个入口

| 入口 | 出发点 | 目录 |
|---|---|---|
| 01 | 已有GCL方法与研究问题 | [01-gcl-methods-and-problems](01-gcl-methods-and-problems/README.md) |
| 02 | 不同论文的设计差异与联系 | [02-cross-paper-differences-and-connections](02-cross-paper-differences-and-connections/README.md) |
| 03 | 其他领域的成熟方法 | [03-cross-domain-mature-methods](03-cross-domain-mature-methods/README.md) |

## 共同知识基础

- [项目目标](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/RESEARCH_TOPIC.md)
- [正式决策](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/DECISIONS.md)
- [B论文资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/phase2/w005-b-negative-learning/research/w005_methods/README.md)
- [E论文资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/phase2/w005-e-group-learning/research/w005_methods/README.md)
- [F论文资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/phase2/w005-f-task-organization/research/w005_methods/README.md)
- [阶段1总体GCL研究认识](../stage1/final-overall-gcl-understanding-2026-11-29.md)
- [P001–P202论文记录](../paperwise_problem_collection/README.md)

B、E及其交叉是当前初始研究重点，不是最终边界。F和其他GCL知识按需调用；第三个入口不要求所有跨领域思想都必须对应B/E。

## 对话使用方式

每个对话选择一个入口，独立维护自己的STATE、LOG和研究报告。新对话读取main项目文件、W005当前STATE/RESEARCH_GUIDE，以及本文件和所选入口的README/STATE即可开始。

不需要默认读取另外两个入口的研究记录；若研究中出现直接联系，可以按需查看。此前临时方法探索记录不作为三个新入口的默认起点，不自动继承其中的候选和结论。

## 记录方式

- 有实质研究进展时更新对应入口的STATE和LOG。
- 研究报告保存在对应入口目录。
- 不要求每轮生成报告、候选或固定数量的思路。
- 需要关联其他入口时使用链接，不重复复制报告。
- 未经用户明确授权，不修改Suitable、不启动训练。
