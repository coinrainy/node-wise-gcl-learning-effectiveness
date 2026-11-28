# W005-E R9 — 普通图节点—邻域与集合关系学习
2026-11-28。W005路线A，按用户反馈继续扩大相互关联的成熟方法研究，不进入正式综合、选题或训练。恢复main共同研究指导、本分支STATE/方法目录、总协调规范、B/F最新方法目录及[历史direction-2机制比较](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/direction-2/research/phase2/direction-2/MECHANISM_COMPARISON.md)、[群体关系记录](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/direction-2/research/phase2/direction-2/GROUP_RELATION_REVIEW.md)。按R8后任务选择N2N的含负版本、直接普通图对照NCLA及跨域集合学习QARe；不声称三者直接继承或全新发现。F的STAR/RELGCL为已有共享资产，不重复建档。

> **当前GCL术语说明（2026-11-29）：** 本报告保留当轮研究记录。涉及节点级跨视图同一实例匹配时，当前统一称“节点实例对比”；“其他真实节点负样本”不表示已知语义异类。多视图、多尺度、多粒度和层次化按具体对象与结构分别理解，统一规则见[GCL术语与研究内容全面复审](W005_E_GCL_TERMINOLOGY_AND_CONTENT_AUDIT_2026-11-29.md)。

## 1. 实际证据与单篇资产
- [N2N主文档](w005_methods/N2N.md)（[固定8f93d45](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/8f93d45199fead7fd4136abd377c434a902f8118/research/w005_methods/N2N.md)）：补核CVPR2022、[TPAMI2024正式公开PDF](https://openreview.net/pdf/05663bc21779a3b5f80fb53d0368c86a81bf0bfe.pdf)正文及[期刊预印本](https://arxiv.org/pdf/2302.04626)关键截图，正式PDF截图验证受阻，精确URL表值来自预印本；[实际代码d3df730](https://github.com/dongwei156/n2n/tree/d3df730eb060b569a71758baf17caf1d30eeec25) README/旧版URL、TAPS及loss。会议/期刊、含负/negative-free、JL/URL分别记证，不混用。
- [NCLA主文档](w005_methods/NCLA.md)（[固定2453226](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/2453226f44784dda2a4bfae42bc090ff9afd7eab/research/w005_methods/NCLA.md)）：[AAAI2023正式PDF](https://ojs.aaai.org/index.php/AAAI/article/download/26168/25940)及[预印本](https://arxiv.org/pdf/2301.01404)公式/关键实验截图；[实际代码f60de4b](https://github.com/shenxiaocam/NCLA/tree/f60de4b5bced9b05636a691285dee1514f573720) train/loss/gat/run。真实成员比较及真实非邻接负，但不保持原完整实例负池。
- [QARe主文档](w005_methods/QARe.md)（[固定f82c755](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/f82c7551492755be78ecf0c9c1c4429b419917a4/research/w005_methods/QARe.md)）：[ECCV2022正式原文](https://www.ecva.net/papers/eccv_2022/papers_ECCV/papers/136870087.pdf) §4.1 Eq5–7、Alg1、Table1/2和关键截图；[固定8a679cd](https://github.com/amoskalev/contrasting_quadratic/tree/8a679cdfec0dc2a90677c92bc74359ab4e3c0194) SimCLR/QARe及线性评价。明确跨域视觉资产，非GCL论文；SparseCLR及ReID路径未完整审计。
代码均静态核查，无项目新结果、无新训练。

## 2. 比较完整学习组织，而非仅比较公式
| 方法 | 成员怎样参与 | 实际对比任务及负关系 | 最终读出 |
|---|---|---|---|
| N2N | 单邻居、top-k邻居或全邻域形成组合表示 | 节点—邻域surrogate NCE，真实节点分母含自身；聚合正key未必在分母 | 隐藏节点MLP；旧代码预训练末层受真实类数限制 |
| NCLA | 同头和跨头邻居逐个比较后求总exp质量 | 多头之间同身份＋邻居正，对其他真实非邻接节点竞争；非完整传统实例负 | 各GAT头拼接 |
| QARe | 整个batch在两个观察中的内部相似结构 | 保留实例对比并附集合内部关系正则；实际谱项不依赖成员身份对应 | 冻结视觉backbone |
| FOSSIL（E R2） | 相关局部子图的成员及内部关系 | 子图FGWD匹配和真实节点对比 | 原图融合H |
| STAR（F共享） | 同源不同成员集合 | 个体与集合关系任务，少样本协议边界 | 原图节点/集合相关读出，见F主文档 |
N2N先组合向量再计算相似度指数；NCLA先计算每个成员的指数，再组合分子；QARe则对整个集合内部关系建额外目标，不要求每个成员对anchor相似。它们回答不同学习问题。多成员共同学习不等于邻居都正、学习多个视图、单纯改变pooling，也不必取代真实实例负。不能将三个模型直接拼接称新方案。

## 3. 本轮关键核实及作者证据
### N2N
TPAMI期刊新增NF-N2N；JL有真实标签CE，URL独立预训练，两者表值不得混用。TAPS在原图邻居中通过邻接行结构依赖排序，非在线类聚类。原文有先聚合输入再编码与隐藏邻域均值描述；实际旧URL gather/稀疏矩阵聚合已编码H及末层y。非线性下两者不等价。实际loss用未归一化点积而非原文cos，分母全节点含自身（可选partition）。labels.npy one-hot维度用于预训练末层，且该层实际进loss；明确不合规。冻结读出为隐藏H，末层舍弃不消除其训练影响。不能把旧公开代码当全部期刊实验的复现。预印本Table2 URL Cora/CiteSeer/Photo随机1=82.50/75.06/86.07，TAPS1=84.66/77.44/89.40，TAPS3=87.96/78.36/90.61，全邻域=88.20/79.54/91.08；PubMed TAPS5优于全邻域。支持作者配方的多成员学习，不证明成员越多越好或本项目同协议收益。
### NCLA
原文随机pivot，实际固定首头；每头用固定原边支持和可学习attention，保留多头共同优化及最终拼接。多个正质量的除数m=2d+1在固定图时只增加log m常数，不能解释为anchor梯度均衡。邻居从负对象变正对象，不可宣称保持所有真实实例负。作者Table4（与Table3每类1标签设置对应）Cora/CiteSeer/PubMed/CS/Photo，NCL63.1/52.2/60.2/83.0/75.6，InfoNCE60.9/48.5/59.7/80.4/75.3；去掉头内或跨头邻居均下降。作者20/class结果另记主文档，不能当10%协议或20独立encoder种子。实际冻结拼接、无标签loss选encoder/20-shot验证选LR；其余少标签默认C，外部超参开发未核。对N2N的实质关系是成员先组合或成员先比较，不是仅改变增强。
### QARe
理论从QAP得到集合内部相似结构正则，实际不求成员匹配。代码对余弦矩阵截断非正值后逐元素加1、同序特征值点积/B(B−1)、正值加loss并最小化；原文Alg1是距离符号，正文另明确相似度版本最大点积，不据此误判代码方向。实际gt不入loss，对各集合成员独立同步重排行列不变；不保证逐成员关系一致，更不等于学习GCL社区。基础SimCLR项取−log(mean probability)，与普通作者baseline相同，但QARe公开实现另截断余弦，不能归为单变量修改。作者Table2 Conv4 CIFAR10 59.64→61.54，CIFAR100 30.75→31.18，Tiny 21.15→21.33；ResNet32 76.45→76.85、40.18→41.20、23.44→25.05。非GCL证据，ReID任务身份监督不能当无监督图预训练。线性头独立优化、backbone.eval/detach，无推理集合输入。保留集合关系与个体任务协同思想，不预设谱/重理论或稀疏负路线。

## 4. 局部研究认识及证据边界
- N2N中群体成为一个学习对象，NCLA中成员共同提供比较要求，QARe中集合内部关系提供整体正则，FOSSIL中群体保持成员结构并跨视图匹配。这些学习职责并非同一种机制的命名差异。后续方法构思可以选择不同职责，而非强制全部组合。
- 真实节点负必须保留。不能因原论文有实际异节点分母就忽略其中邻居已变为正关系，或预训练维度依赖真实类数。也不因实现差异就否定原论文思想或把修复代码作为贡献。
- main共同基础的W001局部困难负反例、W004成员辅助逐对85.0000与自身辅助84.9136接近且CiteSeer未超GRACE、Cora同配置10seed关系组合正目标+0.4746pp，要求真正区分群体作用和额外辅助优化。不把本轮作者少标签/其他协议/视觉数值作为项目实验，不宣称已证明候选方法。
- 跨分支目录发现F-R9新增LCN、Str-GCL，和E-R7已有主文档重复（另有此前DCMSL）；建议总协调确认唯一主文档并吸收互补证据，不在并行工作中删除、覆盖或修改F文件。

## 5. 拓展的待研究线索（非完整精读）
| 入口 | 证据状态及后续用途 |
|---|---|
| [CGKS, KDD2023](https://www.kdd.org/kdd2023/research-track-papers/index.html) | 会议题录/既有摘要，图金字塔、跨尺度协同，仍未取得可核全部目标及源码；R10优先核证据 |
| [Multi-Scale Self-Supervised Graph Contrastive Learning With Injective Node Augmentation, TKDE](https://doi.org/10.1109/TKDE.2023.3278463) | 正式摘要线索，层次/多尺度关系可作对照；待核实际任务及负样本，不以增强作为主线 |
| [LOCAL-GCL](https://arxiv.org/abs/2212.04604) | 普通图局部对比的历史/检索入口，完整多对象及负关系待补；不因本轮已核多正直接排除 |
| [CL-GCL, ICML2026](https://proceedings.mlr.press/v306/liang26y.html) | 原文摘要社区表示近似，真实节点负/实际分母及训练读出需核，不以摘要认定符合项目 |
| [SMHCL, ECAI2025](https://doi.org/10.3233/FAIA251207) | 出版摘要多跳视图对比，实际谱增强/任务待核，不默认重开传播或几何路线 |
| [GraphNP, KBS2026](https://doi.org/10.1016/j.knosys.2025.115026) | 摘要显式邻域预测器，未核传统真实节点负；预测/恢复目标非项目默认核心 |
| [C-AFGCL](https://doi.org/10.1016/j.eswa.2024.126129)、[DNGCL](https://doi.org/10.1016/j.fmre.2024.06.013) | 摘要/预览级，分别有邻居关系及属性恢复、原/增强节点判别等线索，完整正负与冻结协议未确认，不算直接已核成果 |
未声称穷尽相关文献；只为已有足够机制证据的3项建主文档。前两项为普通图方法，QARe为跨域资产，累计24份E本地主文档（23份图方法资产＋1份跨域，非23个合规基线）。

## 6. 下一项 R10 — 群体层次与跨尺度共同学习
R9已完成对普通图N2N、NCLA和跨域QARe的关联比较；进一步覆盖多尺度群体之间的实际协同，而不是停在多正或只重复节点—邻域研究。优先CGKS及结构熵编码树GCL、TKDE多尺度注入或其他具有明确完整证据的2023–2026相关成熟方法，核对它们是否真正以节点/群体跨尺度关系为学习对象、保留哪些节点实例负、真实类数、损失之间配合、冻结读出和作者消融。若指定论文全文/实现不可得，明确留缺、寻找真实关联替代；不将三篇作为固定数量或假定题名等价。结合此前HPoolGCL/HCL/MTGCL、MCGRL、FOSSIL/STAR及N2N/NCLA实际差异，进一步拓宽而非重做同一局部机制；保留ASP2023、CDLG及近期其他E组入口。正式方向内综合/具体选题由用户判断，不自动开启；无新训练或总体路线变更授权。仅更新E分支，跨方向认识待总体协调。
