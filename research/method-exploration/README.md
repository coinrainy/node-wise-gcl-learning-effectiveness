# 三个研究入口：共同探索GCL方法

本目录为W005的三个研究对话提供独立工作空间。三个入口采用不同的初始思考视角，但共同服务于同一个目标：探索无监督节点级GCL中的不同完整学习方式，并逐步发展有价值的方法。

**三个入口不是三个互斥研究方向，也不是要求每个对话各自发明一种方法。** 它们可以研究相同内容、得出相近结论，也可以在研究过程中转向其他入口所代表的视角。入口只决定从哪里开始思考，不决定后续只能研究什么。

## 三个入口

| 入口 | 初始思考视角 | 目录 |
|---|---|---|
| 01 | 从已有GCL方法与研究问题出发 | [01-gcl-methods-and-problems](01-gcl-methods-and-problems/README.md) |
| 02 | 从不同论文的设计差异与联系出发 | [02-cross-paper-differences-and-connections](02-cross-paper-differences-and-connections/README.md) |
| 03 | 从其他领域的成熟方法出发 | [03-cross-domain-mature-methods](03-cross-domain-mature-methods/README.md) |

## 共同研究方式

三个对话共同遵循W005的[研究指南](../RESEARCH_GUIDE.md)。最重要的是：

- 从完整GCL方法出发理解和构思，不以公式、单个模块或局部机制代替整体方法；
- 使用自然、准确的GCL语言说明节点、关系、比较对象和训练过程；外领域术语仅在必要时保留并解释其在GCL中的具体对应；
- 不默认所有方法都要使用InfoNCE、双视图、传统节点级负样本或群体机制；
- 同时保持探索广度与方法发展深度，不围绕一个局部想法无限修补；
- 不因出现近邻机制就排除整个研究方向，也不因形式不同就过早宣称创新；
- 不要求三个对话分别产出方法，不强制组合或刻意制造差异。

## 新对话启动材料

每个对话分两步启动：

1. 发送[共用项目背景恢复提示词](00-CONTEXT-RECOVERY-PROMPT.md)，填写本对话对应的入口目录。
2. 背景恢复完成后，发送该入口的`START_PROMPT.md`。

## 共同知识基础

- [项目目标](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/RESEARCH_TOPIC.md)
- [正式决策](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/DECISIONS.md)
- [B论文资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/phase2/w005-b-negative-learning/research/w005_methods/README.md)
- [E论文资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/phase2/w005-e-group-learning/research/w005_methods/README.md)
- [F论文资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/phase2/w005-f-task-organization/research/w005_methods/README.md)
- [阶段1总体GCL研究认识](../stage1/final-overall-gcl-understanding-2026-11-29.md)
- [P001–P202论文记录](../paperwise_problem_collection/README.md)

这些资料是共同知识基础，不是固定研究范围。B/E是重要的既有积累，但不要求所有研究都围绕B/E或B×E；F和其他GCL知识按需调用。

## 对话与记录

每个对话维护自己的入口STATE、LOG和IDEATION_ISSUES，避免互相覆盖。默认不需要读取另外两个入口的全部过程记录；出现直接联系时，可以按需查看对方的当前STATE或相关历史。

STATE保持当前有效认识，LOG保存历史过程，IDEATION_ISSUES记录GPT自身构思问题。问题记录不是方法禁令或研究清单。没有重要进展时不必修改仓库。

未经用户明确授权，不修改Suitable、不启动训练。
