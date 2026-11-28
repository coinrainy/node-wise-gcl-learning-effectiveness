# W005-E14-M3 — 多尺度子图与社区成员方法的证据补强

> **当前GCL术语说明（2026-11-29）：** 本报告保留当轮研究记录。涉及节点级跨视图同一实例匹配时，当前统一称“节点实例对比”；“其他真实节点负样本”不表示已知语义异类。多视图、多尺度、多粒度和层次化按具体对象与结构分别理解，统一规则见[GCL术语与研究内容全面复审](W005_E_GCL_TERMINOLOGY_AND_CONTENT_AUDIT_2026-11-29.md)。

2026-11-28。继续E14-M2后的E14-M3，目标为补足真正的subgraph/member-set学习与community-subgraph联合节点方法。恢复E14-M2、覆盖审查、B/E/F最新方法目录。**本轮为第16轮实质关联研究；未进入正式综合/选题，未运行代码或Suitable实验。**

## 1. 重要修正：不是一条简单的论文继承链
上一轮初步将MERIT、MSSGCL、M3SGCL连成一条线。完整核对后更准确的关系是三种相邻而不同的研究：
- **MERIT（IJCAI2021，F分支已有完整文档）**：节点级local/global两视图、cross-network EMA teacher和cross-view对比，明确保留真实其他节点负；M3SGCL引言写作“MEIRT (Jin et al. 2021)”很可能指MERIT，但其完整引用表尚不可读，需保留“高度可能、未确认”。
- **MSSGCL（IJCAI2023）**：图级多尺度子图学习；不同尺度的local/global子图具有不同语义关系，设计global-global、global-local、local-local三项不同任务；没有节点级负。
- **M3SGCL（Applied Soft Computing2025）**：节点分类任务，多结构视图和subgraph sets，online/target Siamese、多路径multi-scale loss；完整loss和负池未核。
因此不能将MSSGCL写成M3SGCL的直接前身，也不能将两者视为同一作者线。MERIT在F分支已研究，本轮复用，不重复建档。

## 2. 新增完整方法研究

### MLGCL — 节点级实例区别与图级整体目标联合
新增[MLGCL方法文档](w005_methods/MLGCL.md)，[固定374e53f](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/374e53f8fcdbb49bb8215810ce427bb883a40309/research/w005_methods/MLGCL.md)。来源：2024 Neurocomputing正式题录/摘要、2021预印本全文§3–5、Eq4–15及Tables3–5。未找到可确认作者代码。
- 原图embedding建feature kNN graph（top-k cosine），共享两层GCN分别编码拓扑图和feature graph。所谓“community structure”实际是feature-space kNN关系，不是社区发现/成员分配。
- 节点任务：同一节点跨图正，其他真实节点的两视图表示负，明确保留传统节点实例竞争。
- 图级任务：两视图mean-pooling向量互为正；特征行随机置换形成的两种腐化图表示为负。图级负不是其他真实节点，也不是其他真实图实例。
- 两项联合更新共享encoder；最终只用GNN encoder输出节点表示，投影头/图级readout不用于下游。
- 作者Table3 Cora/CiteSeer/PubMed 84.4/73.5/81.3，Table4 WikiCS/CoauthorCS/Cornell/Actor 78.63/92.86/61.89/30.74。预训练表中只使用A,X；下游LogReg。Table5 node-only 80.9/70.7/77.5，graph-only80.4/71.8/78.2，full84.4/73.5/80.5（PubMed与Table3数值不同，不能混用）。作者结果支持本配置的节点+图级目标优于单项，不是所有图上的独立因果结论。
- Eq4节点loss分母第一组求和的公式印刷反复使用正对z_i^a·z_i^b，与紧随文字明确的2(K−1)个真实异节点负不一致；源码未得，记录为公式疑点，不能替作者改写。kNN刷新策略、最终评估严格test隔离也待核。
这是本轮新增的**普通节点GCL直接方法**，但不属于subgraph成员共同学习。

### MSSGCL — 图级子图关系按尺度区别
新增[MSSGCL方法文档](w005_methods/MSSGCL.md)，[固定6bc7f7d](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/6bc7f7d7cfb51cd0a4d4427fd3a161fda2051d73/research/w005_methods/MSSGCL.md)。IJCAI2023正式全文及Algorithm1/表格已核，未找到作者代码。
- random-walk从每个图采样2个global、2个local子图；分子图global80%/local20%，社交图global90%/local10%；GIN+sum pooling产生图级向量。
- global-global：同源global正、其他真实图global负。
- global-local：同源global与两个local分别正、其他图global负。
- local-local：同一图的local views可能内容不同，不直接当正样本。学习regressor先最大化同源local pair相对异源图local pair的分数差；再用已学regressor作为度量，encoder最小化同源local pair分数，鼓励局部视图保留差异。整体为双层迭代优化min Lgg+λ1Lgl+λ2Lll。
- 图分类10-fold SVM，五次重复。作者Table2平均77.52，8个图数据集，非节点级冻结分类；无传统真实节点负池。它提供不同尺度对象关系不必一致的具体例子，但不能直接作为本项目方法。
这篇论文比一般“多尺度表示拼接”更有研究价值，因为它让同源local-local在某些任务里保持差异，同时global-local又建立关联；但其证据只适用于图级对象。

## 3. 重点候选的证据补充与边界

### M3SGCL（2025）
新增[M3SGCL部分方法文档](w005_methods/M3SGCL.md)，[固定0316f8c](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/0316f8cfc7544f5adf8abc83bb18fdc172672143/research/w005_methods/M3SGCL.md)。出版社页面本轮补读Highlights、Abstract、Related work/Methodology/Experiment/Discussion片段及ResearchGate元数据；全文403，无代码。
确认三模块：多结构视图+subgraph sets生成high-order/global views；online/target Siamese产生多尺度表示；多条subgraph-level contrastive paths与multi-scale loss。节点分类五数据集，Wisconsin相对第二名提升19.76%，讨论称非同配增益明显、稀疏图收益有限。
仍未知：子图集合的对象与采样规则、各路径anchor/positive/negative、是否有完整真实节点负池、target更新、是否使用标签/真类数、最终冻结读出。作者一处称“减少对negative sample pairs的依赖”，另一处称利用高质量正/负对，不能解释为无负或保留传统负。M3SGCL引言的“MEIRT (Jin et al. 2021)”很可能指F分支已有MERIT，未获得完整参考文献表不能完全确认。
**这是当前M3SGCL覆盖的最大缺口，仍是本专项最高优先补全文对象。**

### GCL-CCSE（IJCNN2025）
新增[GCL-CCSE部分方法文档](w005_methods/GCL_CCSE.md)，[固定9f86e05](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/9f86e052ffa150f79c8095cd2a7fe6b14bb30f07/research/w005_methods/GCL_CCSE.md)。作者主页、官方会议目录、正式摘要及页码900–907确认：结合community detection与subgraph auxiliary models；除node-level信息外，也纳入community/subgraph-level信息，强调不只比较节点和整图、保持节点表示独特性。
仍无全文、公式、代码、消融、标签/真类数与冻结评价。不能据题名和摘要推断“三个独立InfoNCE目标”或正负对象。这是重要直接候选但尚未完成机制核查。

### MEDC（KSEM2023）
新增[MEDC部分方法文档](w005_methods/MEDC.md)，[固定3e597c5](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/3e597c5f84ab81eb7bca71aeb615b6df51572cdd/research/w005_methods/MEDC.md)。Springer正式摘要与参考文献可读，正文付费。Siamese两视图对比、deep clustering layer利用潜在community structure指导positive/negative node sample selection；三数据集。参考文献明确引用MERIT，建立社区引导样本选择与Siamese节点GCL的实际文献联系。具体分配、真类数、负池、community-level loss、冻结读出和消融均未知。它是重要直接候选，不是已经核实的群体成员集合对比方法。

### SLGGCL（EAAI2025）
新增[SLGGCL部分方法文档](w005_methods/SLGGCL.md)，[固定8325421](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/8325421341582d30c560d8565c057d4f3bc025f2/research/w005_methods/SLGGCL.md)。与M3SGCL共享Binsheng Hong、Zhaori Guo、Kaibiao Lin、Fan Yang等作者。摘要/引言称node classification，local subgraphs由edge perturbation/attribute masking生成，global views由graph diffusion生成，同时最大化local-local与local-global MI。全文公式/负池/最终读出未得。只能确认同一团队有两种不同的local/global节点学习尝试，不能将其作为M3SGCL实现替代。
  
## 4. 研究对象比较：不要把“多尺度/子图”当同一机制

| 方法 | 真实学习对象 | 节点真实负 | 任务适配 |
|---|---|---|---|
| MERIT（F已有） | 节点跨网络、跨视图 | 保留 | 节点级直接相关，代码评价有test选择边界 |
| MLGCL | 节点跨图身份＋全图pooling对比 | 节点任务保留；图级腐化负另加 | 节点级直接相关 |
| MSSGCL | 全图及同源局部/全局子图向量 | 没有节点负；其他图图级负 | 图级邻近 |
| M3SGCL | 未核实的多结构视图/子图集/online-target多路径 | 未知 | 节点分类直接候选，适配未核 |
| GCL-CCSE | 节点、community、subgraph信息 | 未知 | 直接候选，机制未核 |
| MEDC | community指导的节点正负样本选择 | 未知 | 节点级邻近，机制未核 |
| SLGGCL | local subgraph与global diffusion graph | 未知 | 节点分类邻近，偏增强/传播 |

本轮真正新增的直接节点证据是MLGCL；它说明保留节点真实负的同时可加图级目标，但没有成员集合独立任务。MSSGCL说明多尺度子图可以有不同甚至相反的关系目标，但任务单位是整图/子图。M3SGCL、GCL-CCSE、MEDC更接近目标问题，却缺完整证据，不能因为题目合适就判定覆盖完成。

SOLA-GCL（AAAI2025/图级子图感知增强）本轮筛查为graph-level whole-graph contrastive objective，subgraph主要用于learnable view generation，并非独立的节点成员集合任务；按用户不以增强为主的偏好，只作为边界参照，不另建主文档。

## 5. 对E14-M2覆盖审查的更新
- B“多成员共同学习/集合关系”仍不能判充分：FOSSIL、STAR是较直接已有资产，但作者匹配消融及读出各有限制；M3SGCL和GCL-CCSE是新近重要候选但全文/损失未核；MEDC可能是community-guided node sample selection的直接前例。
- C“群体间关系与共同竞争”仍缺少在普通同配图上同时保留真实节点负、又有独立群体—群体比较目标的完整证据。MSSGCL local-local是图级子图关系，不能当节点群体竞争。
- D“多尺度与层次”补入MSSGCL完整图级证据、MLGCL多层级节点+图目标；仍缺同一节点不同尺度真实成员关系的直接合规证据。
- F“多表示分工”可复用MERIT（F分支），MUSE（E分支）；不要重复建档或把跨来源表示当群体成员学习。
- 本轮方法资产6份，其中2份完整论文机制、4份部分核查；加上E14-M2后共46份本地方法主文档（含图级/社区/部分核查，非46个合规方法）。本轮16轮。没有新代码运行/实验。
  
## 6. 下一项 E14-M4
继续E14直接方法补强，不自动转入原R14或正式综合。优先：
1. 取得MEDC正文（KSEM2023 Springer，作者引用MERIT），核deep clustering assignment、正负选择是否保留真实节点负、真类数、最终freeze及node-only消融。
2. 取得GCL-CCSE正式8页全文/作者slides/代码，准确还原community/subgraph在学习中的对象身份、节点负池和损失协同；不从摘要猜三层独立对比。
3. 取得M3SGCL完整论文/作者材料，核multi-scale subgraph sets、各路径真实对象、online/target和负样本实际组成。沿M3SGCL参考[15]/[16]查MERIT/MPGCL版本，不误把MSSGCL作为直接引用链。
4. 视证据补SLGGCL完整公式和负池，但不把增强/扩散作为创新路线；优先选择普通同配节点级直接方法。
若来源仍不可得，选取有可靠全文的相近节点方法替代，不机械重复403或扩大摘要清单。完成质量以完整框架、真实负、标签/类数、梯度、最终冻结读出及作者消融为准。仅E分支更新；无训练/选题/正式综合授权。
