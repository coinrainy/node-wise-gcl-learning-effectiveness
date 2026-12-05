# Hafidi GraphCL — Negative Sampling Strategies for Contrastive Self-Supervised Learning of Graph Representations

## 证据
Hafidi, Ghogho, Ciblat, Swami；Signal Processing 190, 108310 (2022, online 2021)。[DOI](https://doi.org/10.1016/j.sigpro.2021.108310)、[作者稿](https://perso.telecom-paristech.fr/ciblat/docs_research/journals/sigpro2021.pdf)。与You等2020图级GraphCL不同。本次核查核§2.3、§3.1–3.4、§4.1.3、§4.2–4.3和Table2–4，PDF表3截图复核。作者代码未确认，不声称复现。

## 完整学习
在真实节点级任务中两次随机删边和feature dropout，共享GNN编码。原身份跨视图正；其他实际节点负，可采用随机采样、原始属性余弦百分位区间采样（排除过近/过远）、按结构l阶邻居选择。原始属性/结构依据固定，不是在线负反馈或合成负。Eq2为标准逐query字典检索指数余弦目标；稿件Eq3印刷的log对跨q总和而非逐q求log，和通常Eq2聚合有差别，实际实现需核，不能当精确同一公式。Cora两层GNN带ELU，CiteSeer/PubMed一层，另比较GCN；transductive全图节点H及LR，作者另有大图采样和inductive变体。文中预训练无标签；超参调整及GraphCL*最佳配置选择的严格验证边界未独立核。无真实类数输入的所读主机制符合任务，但代码未认证。另有负免费Siamese研究，不作为保留负的直接方案。

## 作者实验
Table2 GraphCL与GraphCL*：Cora 83.6/84.6，CiteSeer 72.5/73.1，PubMed 79.8/80.1（%）。后者不仅改变负采样，也选最佳encoder、embedding size等，不能把全部增量归为采样。Table3同一Cora研究作者报告采1/2/3阶邻居为负分别31.4±1.2、84.6±0.4、80.8±0.6；为50次训练及线性评价汇报。固定论文设置，不能推广为普遍二阶邻居最佳，也未证明两组的真实负数、类别、难度等完全匹配。本项目未重跑。
## 研究价值
为成熟非混合负关系利用提供直接先例，结构局部和属性ring不需要复杂生成器。与既有负样本对照局部困难负/覆盖及假负反例联系；过度集中邻域可能破坏类内关系，距离越远也未必有效。不同结构范围的对象承担什么比较任务值得进一步理解，不是再设计某个固定hop。与GALE结构等价、RELGCL多范围相对学习和WLGCL结构/表示不一致比较，可继续研究固定关系、在线角色调整和不同负目标之间的联系。无新增方法或项目效果结论。
