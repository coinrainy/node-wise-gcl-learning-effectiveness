# E14-M6：跨层级社区对比、社区核心选择与多粒度节点学习

> **当前GCL术语说明（2026-11-29）：** 本报告保留当轮研究记录。涉及节点级跨视图同一实例匹配时，当前统一称“节点实例对比”；“其他真实节点负样本”不表示已知语义异类。多视图、多尺度、多粒度和层次化按具体对象与结构分别理解，统一规则见[GCL术语与研究内容全面复审](W005_E_GCL_TERMINOLOGY_AND_CONTENT_AUDIT_2026-11-29.md)。

日期：2026-11-28  
分支：phase2/w005-e-group-learning  
轮次：第19轮  
状态：完成本轮关联方法核查和代码静态研究；不进入正式方向综合，不启动训练或选题。

## 1. 本轮研究目标

接续E14-M5，重点核查CAG与CAP的同团队关系、CCCL的跨层社区表示对比、GraphAD-CMCL的节点—社区—全图目标；同时开放搜索其他普通图节点级社区GCL，避免只围绕MCTS或CAP变体继续收敛。

本轮新增发现CAGCL（CIKM2025）及作者代码，作为有真实节点正负样本、但任务约束不匹配的直接机制参照。所有论文事实、代码事实和项目适配判断分开记录。

## 2. CAG与CAP：同团队的两种社区核心利用方式

### 2.1 CAG已确认内容

*Community-Driven Contrastive Learning: Enhancing Global Representation in Graph Neural Networks*，Wenhao Zhou et al., IEEE TAI，2025-11-28在线，2026年卷期，DOI 10.1109/TAI.2025.3638338。

IEEE摘要/引言确认：CAG以社区结构增强GNN全局特征提取；为应对社区规模差异和噪声，提出MCTS引导的Community Subgraph Explorer，识别稠密子图作为代表性结构；作者报告CAG-GCN在CiteSeer相对GCN提高4.09%。

当前没有取得可读全文、公式或作者代码，因此以下均未知：MCTS搜索树和奖励、代表子图如何进入编码器/正负样本、contrastive loss的具体对象、是否有监督分类损失、最终读出及冻结线性评价。

### 2.2 与CAP的关系

CAP作者预印本于2025-06发布，正式刊期为2026-04；CAG在线发表为2025-11-28。两篇有四位共同作者，均使用MCTS和代表性社区子图，但强调的作用位置不同：
- CAP：社区代表子图用于筛选节点级正样本，其他社区真实节点作为负样本；
- CAG：摘要强调代表性稠密子图帮助增强全局特征提取，contrastive learning用于community-aware global modeling。

**独立判断：** 二者很可能属于同一研究团队围绕“社区核心/代表子图”展开的关联研究，但没有全文/代码证据证明搜索算法、奖励和损失完全相同；不能把它们当作两次独立验证，也不能把CAG简单写成CAP后续版本。详见新增[CAG主文档](w005_methods/CAG.md)及CAP主文档补充。

## 3. CCCL：节点图与社区图跨层对比

*Cross-level Graph Contrastive Learning for Community Value Prediction*，Wenjie Yang, Shengzhong Zhang, Zengfeng Huang，Neural Networks 194 (2026), 108103。

正式预览确认：
- 任务是社区价值预测，输出为给定社区集合中每个社区的未来价值；
- 给定社区集合是问题输入，Beidian数据集的社区归属预先提供；
- 两个视图分别是edge-dropped node-level graph和graph-coarsened community-level graph；
- 两个视图由edge-feature-aware GNN编码，再通过cross-view contrastive loss提取互信息；
- 预训练为自监督，社区价值标签用于下游回归。

与E方向资产比较：
- StructComp：粗化社区作为训练对象，替换原图传播计算；CCCL显式构造节点级图视图和社区级图视图，再做跨视图对比。
- DCMSL：节点实例目标和社区均值对比联合训练；CCCL强调不同层级图表示的跨视图一致性。
- Community-CL：比较节点对社区的成员归属列向量；CCCL对齐的是不同层次图视图表示。
- GSC/FOSSIL：以局部子图成员/内部关系作为整体比较对象；CCCL使用图粗化形成的社区级高层视图。

具体正样本映射、对比损失分母中的负样本项、社区图边属性聚合和是否保留传统节点实例负样本仍未核，作者代码未找到。CCCL是重要的跨层级表示参照，但下游任务是社区级回归，不是冻结节点分类。详见[CCCL主文档](w005_methods/CCCL.md)。

## 4. GraphAD-CMCL：节点—社区与节点—全图双层目标

*Community-aware Multi-granularity Contrastive Learning for Graph Anomaly Detection*，Panpan Meng et al., ESWA 305 (2026), 130872。

正式摘要/引言确认：
- 使用拓扑与节点特征共同发现社区，构造正常模式；
- 使用feature perturbation生成增强图视图，并构造synthetic anomalies作为负样本；
- 具有node-community contrast，节点与community prototype保持一致；
- 具有node-graph contrast，节点表示与global graph structure对齐；
- 对比损失作为异常指示信号，作者在五个基准数据集评估。

这与CCCL不同：CCCL在节点图和社区图两个视图间对齐表示，输出社区级价值；GraphAD-CMCL从节点出发，同时衡量节点是否符合局部社区和全图模式，输出异常判断。

其精确正负分母、原型/全图表示、梯度、异常分数和传统真实节点负池仍未核；当前摘要明确的负样本来源是synthetic anomalies。任务为异常检测，不能作为普通同配图冻结节点分类的直接方法。详见[GraphAD-CMCL主文档](w005_methods/GraphAD_CMCL.md)。

## 5. 新增直接机制参照：CAGCL

*CAGCL: A Community-Aware Graph Contrastive Learning Model for Social Bot Detection*，Kaihang Wei et al., CIKM 2025, pp.3282–3291，DOI 10.1145/3746252.3761411。作者公开代码：[cgao-comp/CAGCL](https://github.com/cgao-comp/CAGCL)，本轮静态核查固定main提交50ece328e47d0516bfdc9fc1b8d28500c9479a2f。

### 5.1 公开实现的端到端学习方式

1. DANMF社区生成：输入由归一化节点度和随机特征组成，结合图邻居聚合与逐层自编码器重构学习结构表示；随后KMeans得到社区。三个数据集生成脚本均设layers=[128,64,2]并调用get_communities(n_clusters=2)，与二分类bot/human类别数一致。预训练社区数量依赖任务类别数。
2. 主模型把description、tweet、numerical、categorical属性与社区one-hot表示拼接，经MLP和两层RGCN编码。
3. 社区增强：同社区边权1、跨社区边权0.2；实际额外增强仅筛选edge_community_weight>0.5的边，故只对同社区边额外聚合源节点输入表示。社区one-hot也作为编码器输入特征。
4. 社区对比：同社区其他真实节点为positive，不同社区真实节点为negative；最多取5000节点，超出时按固定步长索引抽样。损失代码为每anchor的同社区平均正logit与异社区负logsumexp，并加入额外同社区相似度项和L2正则。没有跨视图身份正、target encoder或独立community-level对比。
5. 完整训练：真实bot/human训练标签的CrossEntropyLoss与community contrastive loss相加，共同更新模型；最终直接输出分类logits，不是无监督预训练后冻结线性分类。

### 5.2 项目适配边界

CAGCL是“社区直接决定真实节点正负集合”的完整实现例子，但它不是本项目合规方法：
- 使用监督节点标签训练分类器；
- 社区数硬设为2，使用任务类别数；
- 数据为异构社交机器人检测图，不是一般同配属性图；
- 公开代码按test accuracy选择五个seed中的最佳结果；
- 没有冻结节点表示线性评价。

其价值在于：社区关系能同时作用于表示输入、消息传递和节点级正负关系，而不仅仅是负样本过滤。与CAP比较，CAP更接近无标签节点级预训练且社区数不依赖类别数，但CAP下游是微调而非冻结线性；CAGCL有额外社区增强和监督分类。详见[CAGCL主文档](w005_methods/CAGCL.md)。

## 6. 五种社区/跨粒度学习角色的横向对照

| 方法 | 群体形成/输入 | 群体承担的作用 | 对比对象/负样本 | 项目任务边界 |
|---|---|---|---|---|
| CAP | LPA/Louvain；MCTS代表子图 | 代表性成员决定节点正样本 | 同社区真实节点正，异社区真实节点负 | 无标签预训练、保留真实负；下游监督微调 |
| CAG | 社区＋MCTS稠密代表子图 | 摘要称增强全局特征 | 具体正负对象未核 | 节点分类；训练标签/类别数/冻结读出未知 |
| CAGCL | DANMF结构表示＋KMeans(2) | one-hot社区输入、同组边增强、节点正负组织 | 同社区真实节点正、异社区真实节点负 | 监督社交bot检测，类别数依赖，非冻结 |
| CCCL | 预定义社区；图粗化 | 构建community-level graph view | 节点视图与社区视图跨层对比；分母未核 | 社区价值回归，不是节点分类 |
| GraphAD-CMCL | 拓扑＋特征社区检测 | 局部社区原型和全局图共同判别 | 明确使用synthetic anomalies负样本；真实节点负未核 | 图异常检测 |

## 7. 本轮独立判断

1. **社区引导节点对比已有多种具体实现。** CAP以代表子图筛选正样本；CAGCL把硬社区成员关系直接转为正负节点集合，并额外改变输入与消息传递。不能把“同社区节点为正、异社区节点为负”这一宽泛主张本身当作未被研究。
2. **群体不一定只参与节点正负样本选择。** CCCL将社区粗化成高层图视图，与节点级图跨层对齐；GraphAD-CMCL同时衡量节点与局部社区、全局图的符合程度。它们提供不同学习单位和不同任务位置。
3. **CAG与CAP不是两次独立验证。** 同团队、MCTS代表子图线索重合，但CAG的具体损失/采样位置未核。应等全文再判断是否同方法族。
4. **CAGCL的机制事实有价值，但项目约束不匹配。** 它展示社区关系能共同作用于表示输入、消息传递和真实节点对比；监督标签与K=2使其不能作为无监督GCL直接迁移。
5. **目前没有任何本轮论文同时满足全部项目硬约束。** CAP最接近无标签节点级对比且保留真实负，但读出不符合冻结线性；CAG/CAGCL的完整适配边界未完全确认或不合规；CCCL与GraphAD-CMCL是不同下游任务。

## 8. 下一轮E14-M7

继续开放关联研究，不进入正式综合。避免再把E方向压缩为社区对比单一主题。下一轮可转向群体成员可靠性、重叠/层次群体及多个群体共同学习等不同机制，并复用本轮跨层级视图、局部—全局判别和节点真实正负关系的完整证据。优先寻找普通图节点级方法，同时允许把异常检测、社区价值预测等论文作为邻近学习思想，但要先说明任务边界。

本轮新增4份方法主文档（CAG、CCCL、GraphAD-CMCL、CAGCL），复用CAP、StructComp、DCMSL、Community-CL、DPCAC、GDCL等已有资产；无代码运行、复现、新训练、正式综合或选题。