# AMPGCL — Learning from Feature and Global Topology: Adaptive Multi-View Parallel Graph Contrastive Learning

Yumeng Song, Xiaohua Li, Fangfang Li, Ge Yu. Mathematics 2024, 12(14), 2277 (2024-07-21). [DOI](https://doi.org/10.3390/math12142277)、[正式HTML](https://www.mdpi.com/2227-7390/12/14/2277)、[固定作者代码f90ca32](https://github.com/yumengs-exp/AMPGCL/tree/f90ca3210f27120c1f99f5946b106080f655fbfd)。W005-E R13。**正式原文§4–5、Eq14–23、Tables2/5和公开主训练/模型/工具代码已核；未运行。** 与[ASP2023](ASP_2023.md)组织相近，公开代码README也提及ASP；不声称已证实代码历史继承。预测辅助不是本项目默认核心路线。

## 完整原文机制
原图与固定cosine属性KNN图。以局部拓扑、原图多hop全局特征序列的H-Transformer表示以及属性图表示作为不同来源。局部拓扑Z2与全局拓扑项组合成Z1；原图属性模块Z3与属性KNN传播项组合成Z4。Eq14–19分别对(Z1,Z2)、(Z3,Z4)、(Z2,Z3)做节点级实例对比；文字明确其他真实节点为负，实际代码亦保留真实异节点。原文部分对比分母字面将候选写成j,j配对而非anchor i与j，不能把印刷式当正确实现。
进一步定义节点i的原图/属性图邻居Jaccard重叠 q_i=|N_A(i)∩N_f(i)|/|N_A(i)∪N_f(i)|（Eq20）。由两来源向量拼接及预测器得到qhat_i（Eq21），加MSE约束到三项对比目标（Eq22–23）。它学习两来源关系重叠的辅助预测，不是直接约束表示距离；作者所谓排斥作用不能由MSE本身严格推出。各分支都可经辅助头和对比更新，关系重叠由输入图计算，无真类别监督。原文下游有fine-tuning表述，实际冻结及读出以公开代码为准。

## 实际实现的关键路径
[model_comp.py](https://github.com/yumengs-exp/AMPGCL/blob/f90ca3210f27120c1f99f5946b106080f655fbfd/model_comp.py)、[train.py](https://github.com/yumengs-exp/AMPGCL/blob/f90ca3210f27120c1f99f5946b106080f655fbfd/train.py)、[utils.py](https://github.com/yumengs-exp/AMPGCL/blob/f90ca3210f27120c1f99f5946b106080f655fbfd/utils.py)。
- h0=原图GCN_s1 K2；h1=H-Transformer原图0..9 hop属性序列（默认10，实际每次forward重新计算，edge_index_to_adj为稠密未归一化邻接，非默认预计算归一化传播），learned位置、注意力/残差/LN后均值融合；代码声明的FFN/投影器未使用。z0=f2(X,A,2)，z1=f2(X,Af,1)，属性映射共享；gcn_f1未用。实际返回(h0,h0+h1,z0,z0+z1,Linear([h1||z1]))，区别原文辅助头使用组合后表示Z1/Z4的描述。loss三项分别Lstruct+l1 Lattr+l2 Lcross，分母沿用ASP代码（双方同空间负与一向跨表示，tau1，非显式双向平均）；所有实际其他节点进入候选。
- **辅助目标维度广播**：预测y形状N×1，而Jaccard label按行求和后为N；MSELoss(label,y)广播到N×N，实际每个预测值与全部节点重叠目标比较。对有限q，等价mean_i (y_i−mean_j q_j)^2+Var(q)，不是逐节点监督。Jaccard来自本epoch删边后的两图（默认删边0）；若union为空无epsilon保护。真实类别数不进入预训练目标。该静态机制分析不能认定论文所有作者运行均如此，也不能把修复视作新方法贡献。
- 最终embed为h0+另一次GCN_s1原图调用+Transformer.emb+原图/属性GCN组合；加载权重后未eval，dropout仍启用，读出detach。pretrain最小loss+patience10。下游按标签产生平衡train索引、但保留原val/test（存在划分重叠风险）；100个线性头每个按test最大值记录，跨头再取max；lambda扫0..1并累积报告，明确不合规test隔离。未运行，论文表不当作此固定实现的复现。

## 作者结果
Table2 ASP→AMPGCL Cora82.48→84.54、CiteSeer70.76→74.72、PubMed79.29→83.37、Computers87.89→88.30、Photo93.62→93.82。作者表是完整框架比较，H-Transformer、属性/结构组合和辅助目标同时变化。Table5 lambda=0/.2/.4/1：Cora83.78/83.68/83.53/84.54，CiteSeer73.83/74.37/74.20/74.19，PubMed83.04/83.28/83.52/83.22；Cornell64.59/75.68/71.62/66.80。Table2与Table5配置/表值分别保留，不拼接成同次试验，不以测试表选项目超参。Fig8文字比较多视图loss及去feature-topology辅助目标，作者指出异配收益更明显。不能从作者配方推断预测头的节点特异性贡献、或实际分类增益必由关系差异造成。

## 可发展资产
ASP以共同原图表示连接模块，AMPGCL保留这种组织并利用两类成员关系的差异提供额外学习信号，ASP-adaptive则取消直接跨模块目标并改变组合。与F的GTCA共同判断关系证据、ASPECT的节点条件融合、FB-GCL直接训练融合表示不同。值得研究来源不一致是互补信息还是需要协调的关系，并考虑作用于不同实际任务；不预设采用Jaccard、预测器、Transformer、额外传播、谱/重理论或多个模块。真实传统节点负、未知真类数及严格冻结测试边界保持。无实验。

## R3-6 R7：与ASP、HomoGCL的前序关系及贡献边界（2026-11-30）

MDPI正式全文的Related Work明确将ASP与HomoGCL列为针对图同配/异配问题的GCL方法，并在§2.2、§2.3讨论二者；作者在§2.2指出，feature与structural topology独立学习会忽略两类分布差异，并提出AMPGCL通过多视图自适应组合特征分布和拓扑分布。

### 与ASP的关系

这是**明确的问题回应和方法比较**，但不是ASP的期刊版/代码版本扩展：
- ASP 2023已经包含属性保持、结构保持及跨模块原图节点表示比较，不能把ASP描述成两个模块完全不交互；
- AMPGCL进一步构造feature KNN view和h-hop topology view，使用两套GCN与两套H-Transformer并行编码；
- AMPGCL的四个目标分别涉及全局/局部拓扑、feature view/原图、原图不同编码器节点表示，以及feature-topology差异关系；
- 因此它不是首次建立跨模块节点比较，也不只是把ASP的融合权重改成自适应，而是扩展了图观察来源、拓扑编码方式及feature-topology差异目标。

作者对ASP“independent learning”的批评需要谨慎理解：ASP已经有跨模块同节点比较，AMPGCL针对的是其认为仍未充分处理的两类来源分布差异，而不是从完全没有模块交互的模型开始。

### 与HomoGCL的关系

作者将HomoGCL作为利用同配关系扩展节点正样本的相关工作，但AMPGCL并未直接沿用其在线聚类/邻居正样本规则。AMPGCL主要改变feature/topology观察、编码和跨来源损失。因此这是同一宽泛问题下的相关先例，不是直接算法继承。

### 贡献与证据边界

- 正式全文明确给出ASP/HomoGCL的相关工作定位及四项训练损失；
- 作者表格比较的是完整方法配方，不能将增益单独归因于H-Transformer或feature-topology loss；
- 已有作者代码静态核查发现feature-topology辅助MSE存在N×1与N维标签广播，实际成为跨节点目标的广播误差；并且下游按test表现选择多个线性头/融合权重，不能作为严格测试隔离的冻结线性结果；
- 代码问题是当前公开实现的静态事实，不等于作者所有实验运行均使用该错误路径，也不能据此改写论文公式。

**关系判断：** ASP→AMPGCL属于明确的前序问题回应和并行方法发展；不标为直接算法继承。ASP→ASP-adaptive则是另一条明确的方法扩展链，不能把AMPGCL插入ASP→ASP-adaptive作为线性版本。
