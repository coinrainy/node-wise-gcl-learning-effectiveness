# E14-M9 第三轮：节点—子图关系如何改变成员组织与节点表示

> **当前GCL术语说明（2026-11-29）：** 本报告保留当轮研究记录。涉及节点级跨视图同一实例匹配时，当前统一称“节点实例对比”；“其他真实节点负样本”不表示已知语义异类。多视图、多尺度、多粒度和层次化按具体对象与结构分别理解，统一规则见[GCL术语与研究内容全面复审](W005_E_GCL_TERMINOLOGY_AND_CONTENT_AUDIT_2026-11-29.md)。

日期：2026-11-28  
分支：phase2/w005-e-group-learning  
轮次：第25轮（E14-M9第三轮，部分完成）  
状态：完整研究DCL-GFD原文，补充node-subgraph相似度直接参与邻居分组与节点表示形成的成熟机制；复用SAMCL/GCLPS/LS-GCL/GL-GCL等资产。继续处于第二阶段，不进入正式方向综合、不构思新方法、不启动训练或选题。

## 1. 本轮研究入口

前两轮已区分：
- GL-GCL/LS-GCL：node-node、node-subgraph、subgraph-subgraph多层对比；
- SAMCL：node-subgraph判别及非对齐subgraph-subgraph EMD；
- GCLPS：子图核只用于筛选node-node正样本；
- CGKS：coarse graph views之间的跨尺度pairwise contrast。

本轮继续寻找一种不同的学习组织：**node-subgraph关系不只形成对比目标，而是进一步决定邻居成员怎样参与节点表示更新。**

## 2. DCL-GFD：node-subgraph关系驱动动态邻居分组

新增[DCL-GFD主文档](w005_methods/DCL_GFD.md)。

论文：Zhizhi Yu et al., *Dynamic Neighborhood Modeling via Node-Subgraph Contrastive Learning for Graph-Based Fraud Detection*, AAAI2025, pp.13115–13123, DOI 10.1609/aaai.v39i12.33431。

### 2.1 完整学习过程

1. 对每个target node用RWR采样局部子图；将target node自身特征置零，避免子图表示直接复制自身特征。
2. GCN编码子图成员，平均池化得到subgraph embedding；target node原始特征另经FFN得到target embedding。
3. 计算二者cosine similarity \(\alpha_i\)，作者将其作为节点偏向benign/fraud的异常倾向分数。
4. 使用部分已标注benign/fraud节点构造label-aware node-subgraph contrastive objective，使benign节点的target-subgraph相似度高于fraud节点。
5. 将每个邻居的相似度映射为benign tendency \(\hat\alpha_j=(1+\alpha_j)/2\)，分别形成benign-like和fraud-like两路邻居消息，各自使用不同的线性变换。
6. 将两路邻居信息与target ego representation结合，形成最终节点表示。
7. 与监督fraud detection weighted BCE端到端联合优化。

### 2.2 关键机制

这里node-subgraph关系承担两种连续作用：
- 作为训练目标，学习target node与其局部子图的一致性；
- 作为邻居角色评分，改变不同邻居进入target representation的方式。

因此它不只是“node与subgraph多加一个loss”，而是让局部群体关系影响后续成员组织和消息传递。

### 2.3 作者证据与任务边界

作者在Weibo、Amazon、YelpChi、T-Finance四个fraud datasets评估，4:2:4训练/验证/测试划分，五次运行，报告AUC和Macro-F1。作者报告在三个数据集上优于最强基线，在T-Finance排名第二。

但其node-subgraph loss直接使用部分benign/fraud标签集合，最终目标还包含监督分类CE；不是无监督GCL，也没有传统真实节点InfoNCE负样本池或冻结线性读出。没有找到可确认作者代码。

## 3. 与SAMCL、GCLPS、LS-GCL/GL-GCL的区别

| 方法 | node-subgraph/子图关系的作用 | 是否进一步改变成员组织 |
|---|---|---|
| LS-GCL/GL-GCL | node-subgraph及subgraph-subgraph多粒度对比 | 主要通过多层目标共同训练表示；GL-GCL完整公式仍待核 |
| SAMCL | node-subgraph判别 + 两个非对齐子图的EMD匹配 + 重构 | 主要用于GAD评分，没有benign/fraud两路成员聚合 |
| GCLPS | k-hop子图核评估node-node关系，筛选正样本 | 只改变node-node正样本集合，不生成独立subgraph task |
| DCL-GFD | node-subgraph similarity估计每个节点异常倾向，再按邻居倾向分两路聚合 | 是，直接改变邻居成员对target representation的贡献 |

DCL-GFD的独特性在于关系分数进入了实际邻居更新过程，而不是只影响对比目标。

## 4. 独立判断

1. **node-subgraph关系至少有三种不同作用位置**：成为独立比较对象（LS/GL-GCL、SAMCL）；成为节点对关系评分器（GCLPS）；成为邻居角色与信息贡献的控制依据（DCL-GFD）。
2. DCL-GFD表明，局部群体关系可以反馈到成员的实际聚合职责。但它依赖已标注fraud/benign节点，不能将其label-aware对比目标直接迁移到无监督GCL。
3. SAMCL和DCL-GFD都研究node-subgraph关系，但一个用它辅助异常检测并对齐子图分布，另一个用它估计邻居异常倾向并动态分组；两者的完整训练目标和最终读出明显不同。
4. 当前没有证据表明这种node-subgraph驱动的成员分组在普通同配属性图无监督节点分类中会带来增益。不能把欺诈图中的作者结果外推到本项目。

## 5. E14-M9三轮局部进展与仍未解决的覆盖

三轮研究已经形成以下不同学习对象组织：
- 成员集合相对排序：GSCL/RELGCL（E14-M1历史已核）；
- 节点—子图及多层对比：LS-GCL/GL-GCL（历史报告+现有主文档）；
- 粗图视图跨尺度协同：CGKS（摘要级）；
- 子图成员分布对齐：SAMCL（GAD邻近）；
- 子图核引导节点正样本：GCLPS（摘要/方法片段级）；
- node-subgraph评分驱动动态邻居分组：DCL-GFD（完整原文，部分监督fraud detection）。

**局部认识已更清楚，但M9不等于E2/E4覆盖完成。** 直接满足普通同配属性图、无标签/未知类数、真实节点负、冻结线性评价的node-subgraph/subgraph-subgraph方法仍缺少充分证据。现有方法任务不同，不能简单合并为一种多粒度GCL。

## 6. 下一步安排

M9已经开展三轮，建议暂时保留未解决证据缺口，下一项不再只围绕node-subgraph继续做局部变体。E14-M10应返回E3/E1较薄弱的另一研究入口：**群体形成与节点表示之间的反馈，以及群体关系如何进入节点判别**。优先恢复AUAR、EA-MGCL、DPCAC、MCGRL、gCooL已有资产和历史核查；区分固定/在线/软群体、群体语义是否可微、群体形成是否被节点表示反向更新、群体目标如何影响最终节点表示。EA-MGCL的全文/代码缺口沿用历史记录，不重复访问同一受限入口。保持E1—E5开放，不进入正式方向综合。

本轮新增1份方法主文档（DCL-GFD），未运行代码、未复现、未训练、未正式综合或选题。