# Current Research State — W005

- 更新日期：2026-12-03
- 分支：`phase2/w005-open-gcl`
- 当前任务：开放式探索不同的无监督节点级GCL学习方式，并逐步发展完整方法。
- 当前组织：三个独立研究入口，分别从已有GCL方法与研究问题、不同论文的设计差异与联系、其他领域的成熟方法出发。
- 当前没有确定唯一研究主线，也不要求三个入口分别形成一个方法。

## 项目目标

面向真实同配属性图开展无监督节点级图对比学习，探索不同的节点表示学习方式，发展具有独立研究贡献、能够改善冻结节点表示分类效果的完整方法。具体任务边界和正式决策以main为准。

## 已有知识基础

B/E/F单篇论文资产、阶段1总体GCL研究认识和P001–P202逐篇论文记录已经完成，后续按需调用，不重新开展全量综述、问题分类或覆盖审查。

B、E及其交叉是当前初始研究重点，不是最终研究边界。F和其他GCL知识根据需要调用。

## 当前研究入口

- [三个入口总览](method-exploration/README.md)
- [01：已有GCL方法与研究问题](method-exploration/01-gcl-methods-and-problems/STATE.md)
- [02：不同论文的设计差异与联系](method-exploration/02-cross-paper-differences-and-connections/STATE.md)
- [03：其他领域的成熟方法](method-exploration/03-cross-domain-mature-methods/STATE.md)

每个入口独立维护自己的STATE、LOG和研究报告。默认不读取另外两个入口的过程记录；研究自然产生联系时，可以按需交叉参考。

## 实验边界

项目监督要求和评价方式以main的RESEARCH_TOPIC为准。未经用户明确授权，不修改Suitable、不启动训练。
