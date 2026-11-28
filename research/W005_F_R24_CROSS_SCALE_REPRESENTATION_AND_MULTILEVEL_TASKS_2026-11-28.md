# W005-F R24 — 跨尺度表示职责与节点/局部/全局任务的开放式论文拓展

日期：2026-11-28  
状态：**部分完成**。本轮新增1篇完整方法研究文档、3篇证据受限的候选论文文档；没有进入方法构思、方向内整体综合或实验。

## 1. 本轮任务与研究边界

R24承接R23，继续以论文覆盖为主要目标。重点向C3、C4扩展，同时检查C5、C6；不把搜索范围缩成node-subgraph论文，也不把多视图、多头或多损失自动等同于多任务。

本轮维持三个并行视角：

1. 节点自身及不同层次表示之间如何学习；
2. 节点与邻域、子图、群体及全局表示之间如何学习；
3. 不同任务如何共享学习对象、相互影响和共同优化。

证据分为完整原文、作者代码静态核查、正式摘要/算法预览和待核线索。摘要级论文不因题名或摘要出现“multi-level”“global-local”就被计为完整机制证据。

## 2. 本轮新增单篇方法资产

| 论文 | 本轮证据 | 主要关联 |
|---|---|---|
| [MUX-GCL](w005_methods/MUX_GCL.md)（Electronics 2025） | 正式全文方法、实验、消融及作者代码静态检查；代码未运行且公开快照不完整 | C3、C4 |
| [h-GCL](w005_methods/h_GCL.md)（IJMLC 2026） | 正式出版页摘要/引言与可见算法、架构预览；代码仓库仅有待发布说明 | C3、C4、C6 |
| [UGT-GCL](w005_methods/UGT_GCL.md)（TKDE 2024） | 作者出版页/摘要级证据；未取得全文及作者实现 | C3、C5候选 |
| [USAF-GCL](w005_methods/USAF_GCL.md)（Pattern Recognition 2024） | 出版社摘要及题录；未取得全文及作者实现 | C3、C4候选 |

### 2.1 MUX-GCL：跨层表示作为隐式多尺度patch

论文全文明确把GNN第k层的节点表示解释为以该节点为中心的k-hop ego-network的“effective patch”。它不是显式抽取子图后做pooling，而是直接使用编码器内部的不同层表示。

其Multiplex Patch Contrast将最终层表示与另一视图的第0至第L层表示逐层比较，并对两个视图作对称处理。不同层经过前馈投影以匹配维度，尺度权重lambda_k之和为1。由此，最终节点表示既受到同层身份对比，也受到输入属性层和中间消息传递层表示的训练约束。

PAE使用Node2Vec或VGAE产生仅包含拓扑信息的节点嵌入，再对k-hop ego-network内的节点嵌入pooling，估计跨patch的位置相似度。其他真实节点仍是负样本候选；权重omega=1-eta调节负样本在分母中的贡献，高位置相似度对应较小的负贡献。因此这是**真实节点负样本的软化**，不是corruption negative，也不是删掉负样本。

一个术语问题需要保留：论文文字把omega称作false-negative likelihood，但公式定义及其在分母中的作用更接近“负样本贡献权重”，两种表述不能直接等同。

论文在Cora、CiteSeer、PubMed、Amazon-Photo、Amazon-Computers上开展实验，描述全图无监督预训练，并用L2 Logistic Regression进行节点分类。作者消融报告MPC与PAE均有贡献。以上是作者实验，不是本项目复现。

作者公开代码静态检查确认最终读出为GCN最终层，而中间层表示参与训练。实现仍有明显缺口：
- train.py导入当前仓库不存在的pre_train.vgae.incomplete_negative；
- 训练入口默认配置路径config/config40.yaml在当前可见目录中不存在；
- parser默认lambda0=1、lambda2=0，按代码定义lambda1=0，默认运行只启用0层—最终层比较；
- eval.py使用20/80随机划分并在后期按test accuracy选择embedding，与论文10/10/80协议描述不同，存在代码级test-selection问题；
- 缺失的incomplete_negative使DS权重矩阵的完整生成过程无法复核。

**本轮判断：** MUX-GCL是C3/C4中一篇较强的直接节点级GCL证据。它说明训练中的参照表示不必拼入最终读出；但它仍是同一节点身份目标的跨层扩展，不是独立的社区或全局判别任务。它也保留GRACE式图增强，不能将其描述成augmentation-free方法。

### 2.2 h-GCL：在线/目标表示与节点—局部—全局层次

公开算法预览显示，h-GCL先利用结构扩散和特征KNN形成homophily-enhanced adjacency A_h，再初始化online encoder和target encoder。训练中分别计算H^theta和H^xi，利用target分支及predictor形成参照；算法最终返回H^theta。

算法明确列出node-level、local-level、global-level positive sample构造，并优化L_MCL、L_GC以及L_OC、L_MI两个附加正则项。出版社附录公开了L_OC=||Z^T Z-I||_F^2的正交约束，以及L_MI=-I(Hbar^theta,X_s)-I(Hbar^xi,X_s)的互信息最大化形式；它们是防止维度退化/约束表示的正则项，不应另算成node/local/global语义任务。其结构可补充C3的训练/读出职责差异，以及C4的多层次学习组织；target参数更新则提供C6的训练状态线索。

但当前公开算法只列出正样本构造，没有暴露各层目标的完整分母、负样本单位和负样本来源；X_s的完整构造及核心L_MCL/L_GC方程也未在预览中公开。一般GCL介绍中提到正负样本，不足以证明本方法保留传统真实节点负样本。作者代码仓库当前只有README待发布说明。

**本轮判断：** h-GCL是有价值的C3/C4/C6候选，但尚不能计入满足项目约束的直接方法。需要取得完整损失和可执行代码后再判断真实负样本、标签/类数使用及冻结线性评价。

### 2.3 UGT-GCL：augmentation-free、多尺度与正负相似度区分

TKDE 2024的摘要称，该方法使用Graph Transformer，并以nearest neighbors构造正样本；正样本和负样本分别采用互信息相似度与cosine相似度，同时加入entropy maximization，并学习不同尺度的表示。

这为C3提供了一个不同于MUX-GCL的入口：它不仅使用多尺度表示，也改变了正负候选的构造方式，且不依赖常规图增强。nearest-neighbor构造可能属于C5的样本参与组织，但不能据此称为逐节点任务分配。

目前没有取得完整方法、作者代码或评价细节，因此其他节点是否全部作为真实负样本、尺度目标如何定义、是否使用类别数、最终节点读出及冻结线性协议均待核。它与F已有的UGCL(ICDM2022)不是同一论文，必须保持题名区分。

### 2.4 USAF-GCL：全局/局部语义视图与pseudo-homology

Pattern Recognition 2024的摘要及可检索方法片段称，该方法通过graph learner和后处理改进原图结构，并从global/local semantics构造structural positive embedding与neighbor positive embedding；同时引入pseudo-homology，使表示相似性与原始特征相似性保持联系。

这里需要特别保留一个标签证据问题：作者明确声称表示只由数据学习、不依赖外部标签，却又把pseudo-homology描述为最大化predicted and actual/target labels之间的互信息。当前可检索片段不足以确定目标侧的构造，不能直接把它解释成真实数据标签，也不能在没有公式时断言其完全不使用标签。负样本来源、类数使用、最终读出和冻结线性协议也没有得到核查。

**本轮判断：** 保留为C3/C4候选，不计入严格无监督直接证据，不能按摘要自行消除标签歧义。

## 3. 复用已有资产，不重复建档

### E分支已有方法

- [Community-CL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/Community_CL.md)：节点身份与社区任务并行；节点负样本是其他真实节点，但社区数使用真实类别数，最终目标是社区分配，不是冻结节点表示分类。
- [MLGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MLGCL.md)：节点级真实节点负样本与图级corruption任务共同训练；最终仍读出节点表示并使用Logistic Regression。可作为node-global任务的直接参照。
- [DPCAC](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/DPCAC.md)：节点与群体/聚类层面的负样本组织；其聚类数与真实类别数关联，需保留这一合规边界。
- [MTGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MTGCL.md)、[M3SGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/M3SGCL.md)、[Injective Multi-Scale GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/Injective_MultiScale_GCL.md)：复用其多尺度、子图和局部/全局任务证据，不在F重复建档。

### B分支已有方法

- [CGDS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/CGDS.md)：每个节点的正、负、模糊样本集合随课程边界扩展。它改变的是节点参与比较的样本集合，而不是为节点分配不同语义任务；其训练时间轴变化属于C6候选。F只复用B文档，不另建副本。

### F分支已有方法

- [LCN](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/LCN.md)已在F-R9研究，本轮不重复建档。LCN在原图上对浅层与深层表示进行比较，并在实现中保留输入特征辅助项；MUX-GCL则在两种增强视图之间让最终层与所有尺度表示比较，并通过patch affinity软加权真实节点负样本。二者共同支持“中间表示可承担训练参照、最终深层表示负责读出”，但不是相同的学习组织。
- [DAMR](https://doi.org/10.1016/j.knosys.2025.114482)已在F-R13登记为部分证据。本轮重新确认其“global”主要指通过图重构动态调整全局结构，local部分通过mutual rectification估计邻居对anchor的贡献；不能将其直接称为node-to-global-representation任务。全文、精确负池、读出及代码仍待核，不重复建档。
- LCN、DGI、MVGRL、DIMP、DGSI、G-Zoom、DCLN、HDMI、GraphLoG、LS-GCL、MSSGCL及其他F既有资产按原文档复用。

## 4. C3–C6覆盖变化

| 主题 | R24增量 | 当前判断 |
|---|---|---|
| C3 表示职责、共享与互补 | MUX-GCL给出中间层只承担训练比较、最终层负责读出的完整实例；h-GCL给出target参考/online读出但负池未核 | 有实质补强，仍需更多不同的完整学习组织 |
| C4 节点与多层次对象 | MUX-GCL的隐式k-hop effective patch；h-GCL的node/local/global；复用MLGCL、Community-CL、DPCAC等不同对象单位 | 比R23前更丰富，但不能把层表示、图级summary、社区表示和全局结构重构混为一类 |
| C5 逐节点任务/样本组织 | R24未找到新的、已完整核实的逐节点任务分配方法；CGDS是逐节点样本集合和课程边界变化，不是任务类型路由 | 继续开放；NHGMI、CurGL、CGDS应保持不同分类 |
| C6 训练动态组织 | h-GCL的target更新、CGDS的样本集合课程、DAMR的全局结构动态调整，分别改变训练参照、样本参与和图结构 | 有新增候选，但证据等级不同；不能统称动态多任务 |

## 5. 本轮质量判断与遗留证据

R24最扎实的新增证据是MUX-GCL：完整论文和代码静态核查支持其跨层比较、真实节点负样本软加权及最终读出职责。它补充了C3/C4，但仍是单一节点身份任务的多尺度扩展。

h-GCL、UGT-GCL和USAF-GCL拓宽了候选范围，但均未取得足够证据核实负样本、标签/类数使用和冻结线性读出。它们不能与MUX-GCL放在同一证据等级。DAMR与CGDS则是旧资产复用，不算R24新发现。

本轮没有发现足以宣布C3/C4覆盖充分的证据，也没有找到已确认同时满足普通同配属性图、无标签预训练、真实节点负样本和冻结线性分类全部约束的逐节点任务分配新方法。这个结论只表示当前证据不足，不代表相关研究方向不存在。

## 6. 下一轮建议入口（非固定名单）

R25仍以开放论文拓展为主。优先补齐h-GCL、UGT-GCL、USAF-GCL中影响项目适配判断的关键原文/代码证据；继续寻找真正把节点表示、群体/社区表示或全局表示作为不同学习对象共同优化的单图节点级GCL，并保持C5/C6开放。可从论文引用、作者后续工作及不同GCL研究脉络扩展，不把本轮的跨层比较固定成唯一方向。

本轮未开展方法构思、整体综合、选题、实验或Suitable修改。
