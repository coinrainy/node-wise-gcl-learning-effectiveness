# W005当前研究状态

- 更新日期：2026-12-03
- 分支：`phase2/w005-open-gcl`
- 当前任务：持续开展开放式无监督节点级GCL方法研究。
- 当前组织：以多篇成熟方法的横向比较为主，不再按三个独立入口组织日常研究。
- 当前状态：已完成一轮跨论文比较，尚未确定正式方法候选或唯一研究主线。

## 当前研究组织

从B、E单篇论文资产及必要的其他GCL研究中，围绕相同或相近的学习内容选择多篇方法进行比较。重点理解完整学习过程中的设计差异、方法之间的联系，以及单篇方法内部可能存在的其他组织方式。

B/E是知识资产的组织视角，不是严格的方法分类，也不是必须分别推进或强制组合的两条路线。此前三个入口目录保留为历史研究资料，不再作为三个独立对话或方法流水线。

## 本轮形成的研究认识

本轮比较NCLA、N2N、CAP、SPGCL、GCLPS、HomoGCL、DPCAC、DCMSL、S3-CL、PNS、ProGCL、AUGCL、NegAmplify、E2Neg、ImGCL、HPoolGCL、HCHSM、AFECL、GSC、FOSSIL等方法，形成以下认识：

1. 关系依据、比较对象、学习角色和训练参与范围是彼此相关但不同的设计维度。
2. 群体关系可以改变正向比较、负向候选、负项强度、群体级目标或不同训练阶段的学习职责，不应统一解释为正负样本标签。
3. 邻域成员可以逐个参与比较、聚合成整体参照、经代表性选择后参与比较，或通过子图匹配共同形成训练信号；这些方式对应不同梯度路径。
4. 节点作为锚点、候选对象、群体成员、上下文提供者或关系对象的参与方式也可以不同。
5. 当前出现两个值得继续研究的空间：集体关系与个体节点区分如何共同学习；不同节点参与角色如何在完整GCL训练过程中组织。它们不是正式方法候选，也不构成唯一研究方向。

详细比较见：[跨论文比较：节点关系、学习角色与训练参与方式](OPEN_METHOD_RESEARCH_RELATION_ROLE_COMPARISON_2026-12-03.md)。

## 已有知识基础

B、E单篇论文资产、F方向相关资产、阶段1总体GCL研究认识及P001–P202逐篇论文记录已经完成，按需调用，不重复全量综述、问题分类和覆盖审查。

- [B：负样本学习论文资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/phase2/w005-b-negative-learning/research/w005_methods)
- [E：群体、成员与多粒度学习论文资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/phase2/w005-e-group-learning/research/w005_methods)
- [F：学习任务与训练组织论文资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/phase2/w005-f-task-organization/research/w005_methods)

## 方法发展要求

不以单篇论文作为新方法起点，不因少数熟悉论文反复局部联想。通过多篇完整方法的比较，理解不同实现为何产生不同训练行为，再判断是否存在其他合理学习方式。

不要过早形成候选。只有在学习对象、比较关系、训练目标、编码器更新和最终节点表示都能解释清楚，且与已有方法的实质区别有依据时，才形成正式候选。

区分论文事实、作者实现、作者实验、研究者分析和待验证假设。使用准确自然的GCL语言。重要研究认识和实质进展才记录，不记录每轮分析。

## 项目边界

以main的`research/RESEARCH_TOPIC.md`和`research/DECISIONS.md`为准，遵守无标签预训练、冻结节点表示评价及D001等正式约束。InfoNCE、双视图、传统节点负样本、群体机制等具体设计不应误当成所有方法必须采用的统一底座。

未经用户明确授权，不修改Suitable、不启动训练。
