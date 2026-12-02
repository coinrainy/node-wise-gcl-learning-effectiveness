# Current Research State — W005

- 更新日期：2026-12-02
- 分支：`phase2/w005-open-gcl`
- 当前任务：理解GCL中已有的不同学习方式，主动探索其他做法，并逐步发展完整的无监督节点级GCL方法。
- 当前没有正式确定的研究问题、方法框架、默认底座或唯一候选。

## 项目目标

面向真实同配属性图开展无监督节点级图对比学习，探索不同的节点表示学习方式，发展具有独立研究贡献、能够改善冻结节点表示分类效果的完整方法。具体任务边界和正式决策以main为准。

## 已有知识基础

1. **B/E/F单篇论文资产**：已整理的不同GCL方法，按当前研究需要选择性查阅。
2. **阶段1总体GCL研究认识**：用于理解GCL研究问题、完整学习过程及不同方法之间的联系。
3. **P001–P202逐篇论文记录**：用于定位论文研究问题和原始证据入口。

以上工作已经完成，不需要重新开展总体综述、专题分类、全量问题整理或覆盖审查。B/E/F是知识资料的组织方式，不是固定研究方向，也不要求每次都组合。

## 当前研究方式

从GCL中已有的不同做法出发，主动探索其他可能的学习方式。可以研究成熟方法的不同设计，也可以联系不同论文中的做法，或从其他领域的成熟思想获得启发。

不预设原方法存在不足，不要求新方法一定优于某篇已有方法，也不预先确定研究入口、候选数量、方法底座或创新位置。

研究过程中根据实际需要理解完整学习方式，逐步发展学习对象、关系、比较目标、训练组织及节点表示形成方式。文献阅读与方法构思自然交替；已有知识足够时直接推进，遇到具体缺口再定向查阅。

## 新对话恢复

读取main的`AGENTS.md`、`research/RESEARCH_TOPIC.md`、`research/DECISIONS.md`，以及本分支的`STATE.md`和`RESEARCH_GUIDE.md`。

不默认恢复旧对话、旧分支、已删除的历史候选或过去的研究路线。不重复已完成的论文综述、问题整理和覆盖审查。

## 研究入口

- [B单篇论文资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/phase2/w005-b-negative-learning/research/w005_methods/README.md)
- [E单篇论文资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/phase2/w005-e-group-learning/research/w005_methods/README.md)
- [F单篇论文资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/phase2/w005-f-task-organization/research/w005_methods/README.md)
- [阶段1总体认识](stage1/final-overall-gcl-understanding-2026-11-29.md)
- [P001–P202论文记录](paperwise_problem_collection/README.md)

## 实验边界

项目监督要求和评价方式以main的RESEARCH_TOPIC为准。未经用户明确授权，不修改Suitable、不启动训练。

## 当前研究进展

### 重叠群体的共同外部负向关系

2026-12-02，本轮从B方向的节点级负样本学习与E方向的重叠群体成员关系出发，形成新的工作性方法方向：**同一局部群体中的成员是否共享相似的外部负向关系分布？**

初步训练方式如下：

1. 对原图每个节点 \(g\)，构造闭一阶邻域群体 \(G_g=\{g\}\cup\mathcal N(g)\)。群体自然重叠，不使用全局聚类、真实类别数或标签。
2. 保留标准节点级InfoNCE：同一节点跨视图为正，所有其他真实节点在同视图和跨视图中仍然是负样本。
3. 对群体 \(G\) 中每个成员 \(i\)，在群体外部节点 \(V\setminus G\) 上计算其条件负向概率分布 \(q_{i\mid G}\)。
4. 对群体成员的外部负向分布求平均，形成群体共同外部负向分布 \(\bar q_G\)。
5. 通过成员分布与群体共同分布之间的广义Jensen–Shannon一致性目标，学习成员共同面对外部候选时的负向关系。

该辅助目标不构造群体向量，不将成员改成正样本，也不删除它们在身份InfoNCE中的负样本角色。它改变的是群体成员各自对外部真实节点的相对比较分布，而不是直接拉近成员表示。

当前仍是工作性假设。关键风险是局部群体成员未必具有共同外部边界；成员分布一致可能过度平滑边界节点，辅助分布也可能退化为任意共同分布。重叠群体会使同一节点在不同群体中承担不同的外部关系角色，这既是该方法的潜在价值，也是需要研究的复杂性。

详细记录：[重叠群体的共同外部负向关系](open_method_exploration/OVERLAPPING_GROUP_EXTERNAL_NEGATIVE_BOUNDARY_2026-12-02.md)。

### 已调整或暂缓的历史探索

- **节点负样本条件分布中的结构关系学习**：保留推导记录，但已确认其按跳数集合相除时InfoNCE负样本公共归一化分母完全约去，实质上是将RELGCL-LIST限制在负样本集合中；暂缓作为默认方法方向。详见[研究报告](open_method_exploration/CONDITIONAL_NEGATIVE_DISTRIBUTION_STRUCTURE_2026-12-02.md)。
- **实例身份与结构关系分工的双表征GCL**：保留为历史探索；MTGCL已经联合全局身份InfoNCE与局部结构对比，单纯增加两个表示头的贡献边界不足。详见[研究报告](open_method_exploration/IDENTITY_RELATION_ROLE_SEPARATION_2026-12-02.md)。
- 更早的逐候选成员相对权重和成员关系模式分组仍保留原始研究记录，不作为当前默认方案。

### 当前判断

当前更值得继续发展的，是群体成员之间的共同外部负向关系，而不是继续在单个负样本权重或跳数集合相对比值上修补公式。该方向尚未证明具有独立创新，也未确定为唯一主线；需要继续核实其与已有群体对比、负样本分组及关系一致性方法的差异。

其他GCL学习方式继续开放。没有修改Suitable，没有启动训练，没有使用真实标签或真实类别数。
