# 跨W共同研究基础与方法发展

本文件是跨W可复用的共同知识入口，由main维护；不是新阶段、强制候选清单、固定框架或新的文献库。内容包括成熟GCL方法、论文机制、作者结果、Suitable历史实验、重要反例及研究方式复盘。使用任何历史证据时，必须结合来源分支的STATE、原始记录和用户当前任务判断其适用范围。

**状态说明（2026-11-30）：** W005阶段1总体GCL研究认识已通过验收并正式关闭；B/E/F首轮地图、三组深入比较、R04—R10定向核查及整体研究问题重组已完成。当前整体问题地图将B/E/F资产组织为四类：节点关系信息如何改变比较角色；负样本候选与实际参与如何组织；节点以外对象能否提供独立学习要求；多种比较要求与表示来源如何共同形成最终节点表示。当前保留两个待深化观察：逐节点比较参与方式与任务分配的共同组织；成员关系信息相对简单聚合/自身属性辅助的独立价值。两者均未达到已确认研究空白或正式方法候选层级，R10集合级相对关系不再是默认主线。完整分析见[W005 B/E/F整体问题重组报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/w005-bef-research-problem-reorganization-and-method-opportunity-map-2026-11-30.md)。原RQ1问题列表仍仅作历史记录；W005早期方法候选和跨方向入口不构成当前待执行任务或已选方法。后续按具体问题调用W001—W004和Suitable历史材料。

当前各W状态仍以对应分支STATE为准；正式项目目标和任务边界见main的RESEARCH_TOPIC，用户最新决定优先。

**首轮整合范围（2026-11-28）：** 当时根据五个研究分支的入口、状态、既有原文核查报告及Suitable固定提交记录进行定向交叉核查，并承接此前整体复盘形成的认识。该轮没有逐文件重审全部历史材料、原文和代码，也没有重跑实验；当时的授权仅涉及共同知识整合与组织调整，不包含新训练或正式选题。此说明记录的是首轮整合范围，不代表当前所有分支或实验状态已经重新审计。

## 1. 共同研究目的与工作方式
面向真实同配属性图的无监督节点级 GCL，最终冻结节点表示做线性分类；预训练不使用真实标签、类别数和标签派生监督，保留真实节点级负样本。原有正式排除（D001）、预测/遮蔽重建主任务及具体暂停边界保持；普通 GNN、成熟增强与不同表示学习方式可以合理使用。持续关注负样本识别与困难负学习、多负对象共同竞争、群体关系与成员共同学习、多层次表示和多种比较任务/个体与共同语义。正样本学习可以自然参与但不代表全部兴趣。学位论文总体方向随一个有价值的核心研究点自然形成；四 W 不是四个论文题目。

**不再全局指定 GRACE 或 H/Z 为方法构思底座；也不以另一个强基线取代。** D010 的历史决定保留，W001 D011 已局部调整；本次全局共同指导按用户授权同步取消默认优先。可直接选择成熟完整方法作为研究起点，亦可从明确有价值的学习现象、跨领域成熟机制出发。选择合适的完整参照、匹配控制及最终比较对象是实验设计问题，不是方法构思限制。保留已有实验配置，不追溯重构。

## 2. 可继承的正面证据（不是待修补的失败目录）
源：[Suitable 历史实验现象与逐项来源](https://github.com/coinrainy/Suitable/blob/2c519a1f04bc9b41e054fa1d569b95c4fd30f2c8/reports/experiment_phenomena/README.md)。该报告盘点463个目录副本和4696份含Accuracy记录（有重复，非独立训练）；以下为其原协议的百分数/百分点，历史测试开发不可称为独立盲测。

| 实际证据 | 可继承的机制认识 | 后续如何使用 / 反例 |
|---|---|---|
| 三种子作者配方→调整纯GRACE→身份组合：Cora 82.8490→83.8991→85.1937，CiteSeer 71.9890→72.1918→73.8816 | 最终读出与学习任务所在表示、网络和训练配置共同决定效果。H直接学习和层表示组合有已运行依据 | 在合适的完整方法里保留合理的表示形成与读取机制；比较相同读出/容量。不可把全部提升归给H或任一组件；CiteSeer还改变图权重和Z负先验。 |
| 同配置10种子 Cora身份85.0844、仅改正目标85.5590（+0.4746,10/10）、仅改负库85.1112、两者85.4530；CiteSeer相应增益+0.0661、+0.0346、+0.1446 | 非身份的关系组合目标在特定学习位置确有收益；同一节点关系对正目标、负对象及消息的用途不对称 | 继承实际有效目标与归一化，再讨论与群体/负任务配合，不把任意局部均值、聚类、更多多正当等价替代。纯GCN五种子+0.2417（3/5）；20种子Cora+0.3893是增强、H权重、图权重也改变的完整配方对比，不是纯正目标增益。 |
| CiteSeer三种子 H身份/关系组合目标×独立/互补属性视图：74.1094/73.9542、73.9004/74.1682，交互0.4231；最终组合比身份独立仅+0.0588 | 有证据说明视图提供的学习内容和目标职责存在交互 | 设计方法时考虑输入、目标与表示如何共同发挥作用；不必以增强为研究主线，不把随机配对增益归于复杂图配对（后者只+0.0676）。 |
| W001 R21 原作者H128成员软关系83.7160 vs身份83.1975；调整纯GRACE H256 83.8765 vs身份84.1111，单P保护84.2469（各三seed开发验证） | 成员关系可在某种底座有益；局部困难负集中也可能伤害全局区别 | 继承全球节点任务，若群体学习要改变真实竞争，先看成员任务是否互补，别把近邻局部负池默认有效。局部负随机全图替换恢复是反例，不关闭群体研究。 |
| W001 R24原配方+0.3210，适配配方+0.0617；静态输入密度强配方五seed+0.0889；新增两种子低于对应置换；R25 facility不及同池质量/简单多样性 | 简单负权与多样性是有效强替代，实际负关系需要与当前目标相匹配 | 候选退化为全局key密度（扣anchor实际均差0.000225–0.000594），代表集合后期高度重叠，可靠权转硬选择存在反例。保留轻量控制；不继续局部扣除/覆盖公式变体。 |
| W003 强H/Z：身份测试85.1983，统一q=.5 85.3044、条件q85.3167、匹配均值q85.3429；三seed，锁定后测试；固定条件未超匹配统一目标 | 鲁棒成员学习可小幅有效，但统一鲁棒和r加权本身已使用支持度、难度；条件q不是额外能力证明 | 初始高支持困难组同类率81–87%，身份训练后初始同类难对仅约3–7%仍难（增强快照）；末期困难组变化不能倒推初始筛错。别盲目强化已学会对象。词袋逐对认证未交付新监督；最新合成校准最低剂量集合检出96/100、零世界29/600，不证明逐对认证或语义真假，不重启训练。 |
| W004 V12 Cora R384开发验证：无成员/不门控83.9877、无成员/逐对84.1728、成员/不门控84.5309、成员/逐对85.0000；自身属性逐对84.9136；CiteSeer V12 R70.9639 < GRACE H71.2851 | 多表示的负关系判断和逐对调整共同分支是有具体线索的学习方式；辅助目标本身也可能有效 | 成员相对自身辅助仅+0.0864，不能宣称共同学习已证实。V4改H256+c128，V8屏蔽宽U，V12逐对梯度，V16改负分数；不当作原R8成功。V20仅计划（远端未提交不可见）；不自动继续局部迭代。 |

直接实验来源（固定提交）：
- [W001 群体竞争 ec862dd4](https://github.com/coinrainy/Suitable/blob/ec862dd43e48c83c28a44675c6e1a1db9b529c0a/reports/w001/report.md)；[负集合 90178214](https://github.com/coinrainy/Suitable/blob/90178214d6fd5531de994a5447bd0c04b26d1128/reports/w001_negative_set/report.md)。285+111个训练/续训分支不是396独立种子，后者8个初始化/前缀。
- [W003 43412707](https://github.com/coinrainy/Suitable/blob/43412707d857c4328324db61f33876c07b9ea095/reports/w003/REPORT.md)：48个从头训练条件，三编码器种子/十划分分别解释，停止决定锁定后测试。后续词袋检查及校准无新训练，非语义否定。
- [W004 e1b7b897](https://github.com/coinrainy/Suitable/blob/e1b7b897eb7bd853796f253a6d930eb7edebb620/reports/w004/README.md)：V1–V19及Diag20 179组训练/续训条件，开发验证；[GPT实验阶段独立复盘](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w004-open-gcl/research/W004_EXPERIMENT_PHASE_REVIEW_2026-11-28.md)。

## 3. 成熟完整方法是可直接发展的研究资产
以下是不同学习组织示例而非排名或必选框架。基于 W001 [完整方法资产与作者证据§4](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/W001_METHOD_DEVELOPMENT_RESET_2026-11-28.md)、W002 [成熟方法证据](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w002-open-gcl/research/W002_MATURE_METHOD_EVIDENCE_2026-11-27.md)、W003 [来源与完整比较](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w003-open-gcl/research/W003_R8_EVIDENCE_AND_COMPARISON_2026-11-27.md) 的已有原文/代码核查，本轮未重新审所有论文。
- GraphECL：GNN与MLP承担不同观察/学习职责，跨模型邻域正及实际负共同训练，最终MLP读出。作者固定架构普通InfoNCE→广义邻域对比Cora74.55→84.25、CiteSeer67.15→73.15、Photo91.44→94.22；不是相对GRACE或某项负机制的独立增量。结合历史H/读出和W004实际结果研究任务与表示共同发展，比移植孤立邻居正更值得。项目适配Cora84.9216/CiteSeer71.4983（1seed, MLP），辅助GCN84.0360/72.8577，不能互换；[结果](https://github.com/coinrainy/Suitable/blob/47050415e0d4b970416d46db27d668fba56a7a5f/runs/graphecl_reference/results.json)。
- FB-GCL：拓扑/属性编码有不同关系任务，融合表示本身也训练，最终读融合；保留真实有效的表示职责和融合思想，注意结构目标涉及GAE重构、属性类型等适配边界，不直接照搬完整目标。项目v3 Cora85.1199/CiteSeer72.7225（1seed、历史内部协议）[结果](https://github.com/coinrainy/Suitable/blob/47050415e0d4b970416d46db27d668fba56a7a5f/runs/fb_gcl_reference_v3/results.json)。Sp2GCL的空间/谱跨来源组织亦可参考，但W002具体CoCLR交替教学/CoMM完整部分方案已因反馈暂缓，不重做双分支旧稿。
- DCMSL、S3-CL、STAR、GroupCL、HomoGCL等：从真正的节点/群体任务、表示及读出关系出发考察协同，而非在普通节点目标外默认添加社区均值；按所选方法核类别数、真实负池、具体作者实现、评价。W001局部竞争反例和W004自身辅助控制直接约束对共同学习的解释。DCMSL部分全文获取受限；S3-CL论文/代码有差别，不能声称完整任务适配。
- ProGCL、PNS、NegAmplify、Node Similarity、RINCE等：成熟负可靠性、多样性和鲁棒学习本身有依据；W001实际BMM组件身份/数值与硬选择反例、W003统一鲁棒强控制决定怎样合理继承。作者机制不等于当前节点分类效果；不要将可靠性分数当真类概率或将已有简单机制重复包装。NF-N2N项目2seed Cora85.5558/CiteSeer69.4386可帮助理解关系学习，但无传统负样本、不能直接作为本项目最终方法；N2N与NF-N2N严格分开，类别数/标签依赖需核实。
- 完整参照运行已存在（SP-GCL、NF-N2N、FB-GCL、SGCL、RGRL、GraphACL、GraphECL、AFGRL等）；各有读出、训练长度、任务边界和预算差异，不做横向强基线排名。来源[历史现象§9](https://github.com/coinrainy/Suitable/blob/2c519a1f04bc9b41e054fa1d569b95c4fd30f2c8/reports/experiment_phenomena/README.md)。

共同认识：以“完整学习方式—证据—如何发展”连接资产。真正值得发展的机制可以直接保留，不需要所有部分创新；新的方法可以集中改进、继承或重组完整训练过程。正向证据不等于最终贡献；反例约束实际实现、解释及资源投入，不关闭宽泛问题。历史全部论文索引与报告留在各 W；编号在分叉后可能不同，以论文题名/DOI/arXiv/作者与证据版本定位，不批量合并ID或复制所有报告。

### 2026-11-28 W005 补充：困难负对象的构造是另一成熟学习入口

[ProGCL-mix ICML2022](https://proceedings.mlr.press/v162/xia22b/xia22b.pdf) §3.5保留原同/跨视图真实负项，按估计可靠度×困难度选个体后以可靠度比例混合两个跨视图负节点，再加入真实负分母；作者Table5在GCA协议内Photo/Computers/CS为+1.09/+1.73/+1.27pp，MoCHi则-0.19/-0.14/+0.18pp。不同于ProGCL-weight；不可把软后验当语义真值，W001硬选样反例仍适用其实际作用边界。[M-Mix KDD2022](https://sherrylone.github.io/assets/KDD22_M-Mix.pdf) §3.2–3.3已有多节点混合、图邻接先验与混合anchor匹配原节点任务；Table7 MVGRL Cora84.3→binary84.9→mo-mix-wp85.9，不能当本项目复现；作者代码及完整协议未新核。合成负对象、多个负成员、邻接先验与多样性机制本身并非首创。两种完整学习方式为独立发展资产，并不是共同指定的下一底座。详细证据、候选及边界见[W005 R1](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/W005_R1_NEGATIVE_GROUP_MIXING_2026-11-28.md)。本次仅定向核文献，未新增训练或跨图收益。

### W005 R2 补充：混合对象承担学习任务与历史 H 正目标的真实机制

[i-Mix ICLR2021](https://arxiv.org/pdf/2010.08887) §3.2/4.3 将输入混合与实例虚拟身份软目标按同份额配合，保留真实候选竞争；不同于M-Mix的单原节点身份目标和ProGCL-mix的额外负key。**R2后证据补正：** [ID-MixGCL](https://arxiv.org/abs/2304.10045) §III-D–F/Eq14–19已在GCL中混合节点H后投影并按比例混合身份目标，且LocalMixup直接选择近邻，作者§IV-D3报告LocalMixup在Cora较好、RandomMixup在CiteSeer较好。W004 R7已有该直接近邻记录，W005 R2遗漏；后续混合任务比较应直接调用ID-MixGCL，不仅以跨域i-Mix为参照，不把局部混合/软身份当新增贡献。此次核原文可读正文，未重审作者代码或训练。作者MoCo v2 ImageNet100 84.1→87.0，Higgs1M 74.9→74.5，不能外推节点分类。[DACL ICML2021](https://proceedings.mlr.press/v139/verma21a.html) 图实验为图级分类；[ICML2026图mixup评估](https://proceedings.mlr.press/v306/forbat26a.html) 图级统一协议未获显著增益，非本项目任务反证。混合既可改变负对象也可改变学习query与其目标，不能仅凭混合/困难度认定分类价值。另直接复核[Suitable@ca613f1d损失](https://github.com/coinrainy/Suitable/blob/ca613f1dac5f64cc6b2bb1960faa6a73cc517ac5/scripts/predictive_gcl.py#L117-L154)：历史H positive-only以固定无标签关系算子组合在线归一化H形成c（c可微，算子固定），只替换跨视图对角正分数，非对角真实负不变，target仍是身份i；不是多正样本/软目标分布。历史匹配正面证据见§2；不同图配方不可直接归因。可复用实际代码机制发展不同层次任务，混合的共同query梯度本身不证明群体特异性。详见[W005 R2](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/W005_R2_SHARED_COMPETITOR_TASKS_2026-11-28.md)，未新增训练、候选不升级为全局决定。

### W005-B S3.2主题三第一轮：混合/生成表示在GCL中的不同角色

来源：[B方向主题三第一轮报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/W005_B_S3_2_THEME3_NEGATIVE_REPRESENTATION_CONSTRUCTION_AND_ROLE_2026-11-28.md)。跨W比较时需区分：
- **额外负样本key**：ProGCL-mix按可靠性/困难度混合真实负样本表示，HNGCL由ADNet系数与在线节点表示构造共享生成负样本集合，WLGCL由关系不一致的困难负样本插值构造额外负样本表示；这些方法的目标是把新负样本表示加入对比损失，需分别核对原真实节点负样本是否保留及梯度回传路径。
- **混合anchor**：M-Mix论文将多节点混合表示作为anchor；其固定node代码将混合融入局部节点表示，实际跨视图身份目标与论文Eq.9的负项分区不同。不能只称作“额外负样本生成”。
- **混合anchor与身份目标同时变化**：ID-MixGCL将节点表示与无监督节点身份向量按相同系数混合，两个来源节点成为加权正样本，其他节点仍为负；身份向量不是节点类别标签。
- **扰动输入后重新编码**：HiTCo-GCL通过打乱/二值化特征输入及共享GNN得到额外负样本表示；代码保留真实节点负，但随机扰动不自动构成语义反事实。
- **任务边界**：DropMix固定公开代码实际为节点—图摘要BCE，而非论文方法段描述的标准节点—节点InfoNCE；它不能作为同一负样本分母机制的直接证据。DCGCL摘要确认双通道图/特征扰动和后期注入，但生成对象粒度与损失接入未核，不补写为节点负样本key。

**可复用的GCL检查原则：** 混合/生成后必须确认新表示在对比任务中是anchor、正样本还是负样本；原真实节点负样本是否仍在分母；正样本目标是否改变；生成系数/扰动是否可训练；梯度回到哪些来源节点表示；最终冻结读出是否包含混合后的表示。不能将“用了mixup/生成器”直接等同于“新增困难负样本”。

### W005-B S3.2主题三第二轮：非混合式图扰动视图与节点级负样本角色

来源：[B方向主题三第二轮比较报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/W005_B_S3_2_THEME3_NONMIXED_GRAPH_PERTURBATION_AND_GENERATED_VIEW_COMPARISON_2026-11-28.md)。本轮补充的关键GCL区分：

- **ArieL（ACM TKDD2024）**：通过PGD改变图结构和节点特征，形成第三个对抗图视图。它不是把整张图作为负样本；对anchor节点 (i)，对抗视图中同节点表示是正样本，其他节点表示是负key。官方node代码保留普通节点级InfoNCE分母中的真实节点负样本，最终原图编码器表示冻结后用逻辑回归评价。它是非混合式扰动视图改变正/负节点表示的直接GCL先例。代码固定版本与论文的差别包括移除 ε 课程更新、部分数据集默认不启用信息正则、每轮子图训练。
- **ACGA（AAAI2025）**：论文使用度辅助变量构造典型正/负图，并通过C-VGAE生成图视图；跨图triplet比较原图节点与生成正/负图中同一节点表示，另有按度关系确定真实节点正负的intra-GCL。作者公开节点代码则用度分组和特征距离构造关系图、BCE重建及triplet/组内紧致目标，并在节点分类路径额外使用真实标签交叉熵；代码不能作为项目纯无监督预训练实现。
- **DNGCL（Fundamental Research2025）**：原始/增强节点判别与差异幅度约束配合节点—图级互信息目标，负样本通过特征矩阵行打乱构造。它是视图差异学习和跨尺度判别参考，不等于保留传统真实节点负样本池。
- **CGC/CCGC/BalanceGCL**：均通过结构/特征扰动生成图级负图，再以图级embedding进行InfoNCE。BalanceGCL还按伪类别数 (K) 为每张图生成 (K-1) 个负图。这些工作属于图级邻近参考，不应计入节点级负样本覆盖。

**可复用判断原则：** “生成负图”不等于“生成节点级负样本”。需要确认扰动后的图是否仍保留同一节点集合、同一节点在不同视图中是正还是负、其他节点如何进入分母，以及最终对比对象是节点embedding还是图embedding。ArieL的对抗视图对同节点为正、对其他anchor的节点为负；ACGA的负图对同一节点形成triplet负对应；CGC/CCGC/BalanceGCL则将整图embedding作为负key。这三种机制不能混称。

### W005-B S3.2主题三第三轮：节点级负对象身份与实际参与

来源：[B方向主题三第三轮报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/W005_B_S3_2_THEME3_NODE_NEGATIVE_OBJECT_IDENTITY_AND_PARTICIPATION_2026-11-28.md)。跨W可复用的GCL机制区分：

- **DAENS（Computers & Electrical Engineering 2024）**：官方代码对两增强视图 (h_1,h_2) 做双向节点级InfoNCE；同节点跨视图为正，另一视图其他真实节点为负。只使用跨视图负样本，不使用同视图负项；原图表示 (z) 只用于冻结读出，不进入预训练损失；没有额外生成负key。作者将其称为heterogeneous augmentation/only inter-view negatives。代码的测试F1用于跨预训练epoch选择最佳结果，且每次评估重新随机划分，不能直接作为严格测试隔离的协议证据。
- **LAD（Neurocomputing 2026）**：每个anchor的local samples来自特征kNN和一阶结构邻居；以MLE拟合局部分布并采样生成新视图；同一批局部真实节点被视为潜在假负并受到weighted penalties。完整公式未得，不能推断它们被删除、转正或以何种形式进入InfoNCE分母。
- **AD-RGCL（ESWA 2025）**：同时降低对抗视图的学习信号，并估计负样本分布、提高真实负样本权重；作者还描述靠近负样本集合的对抗节点作为困难负。完整公式/代码缺失，不补写对抗节点的精确正负角色或分母结构。
- **DCGCL（Neural Networks 2026 online）**：双通道生成器对邻接与节点特征作可控扰动，并在训练后期动态注入困难负对象；生成对象的具体粒度、节点身份、原真实负池保留及分母衔接仍未知。

**可复用的比较原则：** 区分负样本的身份（真实节点还是生成/扰动对象）、来源视图（同视图/跨视图/对抗/生成）、在每个anchor损失中的角色（正/负/其他目标）、负项权重和是否共同进入分母。DAENS改变负key来源但不生成新对象；LAD/AD-RGCL目前支持负项作用加权但精确分母未知；ArieL对抗视图同节点为正、其他节点为负；HiTCo额外加入扰动视图节点表示；DCGCL的生成对象单位仍未知。不要把它们统称为“生成困难负样本”。

### W005-B S3.2主题三覆盖补充：GROC、SP-AGCL与GraphACL的任务边界

来源：[B方向主题三定向覆盖检查](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/W005_B_S3_2_THEME3_TARGETED_COVERAGE_CHECK_2026-11-28.md)。

- **GROC（arXiv 2021）**：先随机mask特征，再按节点级对比损失梯度添加/删除边；同一节点在两个视图中的表示为正，其他节点在同视图和跨视图中的表示为负。它改变视图中的节点表示，不生成独立负样本向量。
- **SP-AGCL（KDD 2023）**：两个普通增强视图之外增加特征kNN相似性保持视图和对抗视图。普通视图、kNN视图、对抗视图之间的每项对比仍按节点身份确定正负：同节点为正，其他节点为负。kNN邻居不会自动变成正样本；kNN图只改变GNN消息传递和对应节点表示。官方node代码使用原图online encoder输出作冻结读出。
- **NeurIPS 2023 GraphACL（Teng Xiao et al., Simple and Asymmetric Graph Contrastive Learning without Augmentations）**：节点级非增强式方法，以邻居表示预测为目标，并使用uniformity项约束来自同一online encoder的节点负样本。其“邻居预测+负样本均匀性”共同训练更适合主题四多比较目标研究，不应与TKDD 2024图级GraphACL（对抗生成图级负样本库）混淆。
- **TKDD 2024 GraphACL与AFANS**：均是图级负样本生成/对抗学习方法，负对象为整图表示，不计单图节点级负样本覆盖。

**可复用原则：** 对抗视图、特征相似性视图、kNN视图均不等于新增负样本池；必须按每个anchor确认同节点跨视图正样本和其他节点负样本，并确认同视图/跨视图负项是否都进入分母。节点级GraphACL的邻居预测和uniformity约束则是不同的比较目标，应在完整目标与梯度层面研究。

### W005-B S3.2主题四第一轮：比较目标、负样本分区与共享节点表示

来源：[B方向主题四第一轮报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/W005_B_S3_2_THEME4_MULTI_OBJECTIVES_AND_SHARED_NODE_REPRESENTATIONS_2026-11-28.md)。可跨W复用的GCL机制区分：

- **gCooL**：节点身份InfoNCE、DeCA社区分配、节点—社区对比三个目标。固定代码中DeCA输入节点表示detach，主要更新社区中心；节点对比与节点—社区对比更新GCN/投影头。最终读原图GCN表示。作者社区数K与真实类别数接近的设置不能照搬为无标签项目配置。
- **GraphECL**：GNN结构表示和MLP属性表示共同参与一个广义对比目标；GNN内部与跨模型真实节点负比较分区进入同一目标，不是两个独立InfoNCE。两路共同更新，最终只读MLP。
- **LCN**：层间节点InfoNCE之外，固定作者代码还有输入属性—浅层表示辅助InfoNCE；两项共享浅层表示和decoder，但对深层、输入变换分支的梯度覆盖不同。
- **GraphACL（NeurIPS 2023）**：邻居表示预测正项与online节点表示的uniformity负项整合为一个联合目标；target encoder不接收梯度、通过EMA更新。它以邻居预测为核心，不作为本项目直接方法方向；与TKDD 2024图级GraphACL不是同一论文。
- **DNGCL**：原始/增强节点判别、同节点差异幅度约束、节点—图级MI三目标共享GNN；MI负来自特征行打乱，不等于传统真实节点负池。
- **HCHSM**：节点—图、节点—子图、节点—节点三个BCE判别层次，使用两个独立GCN分支和嵌套困难节点子集；负对象是corrupted views，不是传统真实节点InfoNCE。
- **ArieL/SP-AGCL**：多个视图配对分别调用同一种节点级InfoNCE，损失项共享编码器/投影头；它们不是多个不同类型的对比目标。
- **RELGCL**：Pair/List是不同hop集合的替代目标选项，不是同时相加的两个任务。
- **SUGRL/C2F**：同一真实负集合可承担多个正参照/粗细关系要求；这不等于形成多个互补负池。

**可复用原则：** 比较多个目标时必须区分“同一分母内的多个负比较分区”与“多个独立损失相加”；追踪每项损失是否通过stop-gradient/EMA/离散分配直接更新节点编码器；明确最终冻结读出是否包含各任务直接更新的表示。共享编码器不等于每个任务都对同一节点表示产生直接梯度。

### W005-B S3.2主题四第二轮：共同分母、独立目标与节点梯度路径

来源：[B方向主题四第二轮报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/W005_B_S3_2_THEME4_GRADIENT_INTERACTIONS_AND_NODE_ROLE_CHANGES_2026-11-28.md)。

- **共同分母中的多个比较项**：GraphECL将GNN内部与跨模型负比较分区放进一个广义对比目标；GraphACL将邻居预测正项与online节点uniformity负项放入一个联合分母。各比较项的归一化概率彼此耦合，不是多个独立loss梯度简单相加。
- **多个独立目标共享编码器**：gCooL的node/community contrast更新编码器，但DeCA使用detach节点表示，主要更新社区中心；DNGCL多个目标共享GCN；HCHSM三个BCE判别目标共同更新两路GCN；LCN两个InfoNCE有独立分母，但共享浅层表示和decoder。
- **EMA/stop-gradient边界**：GraphACL的target encoder不接收梯度、由EMA更新；gCooL DeCA不通过detach节点表示更新GCN；LCN辅助输入—浅层目标不直接使用深层输出。
- **多视图配对重复同一目标**：ArieL/SP-AGCL分别对不同视图配对调用同一种节点级InfoNCE，各项有独立分母，梯度在共享编码器/投影头累积；这不是多个不同类型的比较目标。
- **同一负样本集合承担多种要求**：SUGRL同一随机真实负集合同时参与多个triplet距离约束；C2F让同一真实负候选集参与coarse/fine目标分布，后者可给负候选非零目标质量。RELGCL Pair/List则是替代目标，不是同时相加。

**可复用原则：** 必须区分共同分母中的logit竞争与独立loss在共享参数处的梯度累加；检查每项目标是否经stop-gradient/EMA/离散分配直接更新最终节点编码器；确认最终冻结读出是否就是各目标实际影响的分支。不能仅因论文写了多个loss，就断言这些目标共同改善同一节点表示。

### W005-B S3.2主题四第三轮：作者消融、训练日程与冻结读出证据

来源：[B方向主题四第三轮报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/W005_B_S3_2_THEME4_ABLATION_SCHEDULE_AND_FROZEN_READOUT_EVIDENCE_2026-11-28.md)。

- **gCooL**：作者WikiCS Table7 node+community优于node-only/community-only；固定代码DeCA对节点表示detach，主要更新社区中心，node/community contrast才直接更新GCN。K接近真实类别数的建议不适用于本项目。
- **GraphECL**：Flickr Table4移除GNN内部或跨模型负分区均下降，完整目标最好；两个负分区共同进入一个广义分母，不是两个独立loss。最终读MLP。
- **LCN**：完整目标在四个数据集中的三个优于单项版本，PubMed例外；辅助输入—浅层目标固定系数0.01，最终读深层GCN。
- **SUGRL/C2F/NCLA**：作者消融分别支持多距离约束、粗细关系目标、多头邻居正关系在其协议下有贡献；C2F目标方向/代码仍有歧义，NCLA改变邻居正负角色。
- **ArieL**：信息正则作用依赖数据集，当前代码移除论文课程更新且多数默认数据集不启用信息正则。
- **DNGCL/HCHSM**：作者消融支持多组件/多层次判别，但DNGCL代码未得、HCHSM负对象为corrupted views，不能直接推断为传统节点负样本机制。

**可复用原则：** 作者消融支持的是具体配方和评价协议，不自动证明所有目标普遍互补；训练日程必须按固定代码判断；只有直接更新最终冻结读出分支的目标，才可称为直接塑造最终节点表示。潜在梯度冲突需要共享表示/参数上的梯度证据，不从loss形式单独推断。

### W005 R3 补充：对比任务与判别特征的可复用性

[Which Features are Learnt by Contrastive Learning? ICML2023](https://proceedings.mlr.press/v202/xue23d.html) 与[IFM NeurIPS2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC9089441/) 的作者理论/受控任务显示简单解与比较难度可能影响类相关特征保留，非真实同配图普适结论。[gCooL WWW2022](https://par.nsf.gov/servlets/purl/10332505) §3.1–3.2/Eq6–17联合社区密度、真实节点实例对比、节点-社区对比；社区数量/代码任务边界未新核。[RELGCL IJCAI2025](https://ijcai.org/proceedings/2025/358) §3.1–3.3采用同一anchor相对不同hop集合的学习，不能等同多个节点共同承担判别。[PC-CLIP](https://arxiv.org/abs/2409.09721)对图像表示差与外部差异文本进行对比，作者报告属性排序/零样本分类收益，不可直接外推无标签图。前期[W001 support/query](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/PHASE5_DEEP_OPEN_EXPLORATION_SUPPORT_QUERY_CONTRAST_2026-11-26.md)已研究从部分节点形成可用于其他节点的判别方向，不应重新宣称发现该思想。[W005 R3](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/W005_R3_REUSABLE_NEGATIVE_DISCRIMINATION_2026-11-28.md)发展实际负参考对与其他成员相对判别的具体任务组织，保留原节点真实负；未证独立贡献或分类增益。此次PDF部分截图403/502，以可读文本及历史报告为准，未运行作者代码或新训练。共同知识只保留成熟事实与前身入口，不将R3设为全局方向。

### W005 R4 补充：gCooL 与 GraphECL 完整训练及代码边界

[W005 R4 完整报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/W005_R4_MATURE_FRAMEWORK_DEVELOPMENT_2026-11-28.md) 实际复核两篇论文/表格及作者代码，分别保存原文与实际实现。gCooL [论文](https://arxiv.org/pdf/2110.14863) Eq17联合真实节点对比、DeCA、社区对比，WikiCS Table7指数余弦仅节点75.09、仅社区65.78、两者77.29、完整78.74；附录B建议按真实类别数附近设K，须无标签粒度适配。[代码@85c2151d](https://github.com/lblaoke/gCooL/tree/85c2151d2130413cb8a5154c241d56f476fae12e) community_assign对H detach；社区对比使用实际成员均值且detach，cos分支无RBF重权，fit额外共同衰减使Computers社区项200epoch后退出；s21=s12重复方向，eval取测试最大值，不能称与论文完全一致。GraphECL [论文](https://faculty.ist.psu.edu/vhonavar/Papers/ICML2024-CGL.pdf) Eq4逐邻居广义对比，两类负作用在Flickr Table4有明确作者消融；[代码@952f3868](https://github.com/tengxiao1/GraphECL/tree/952f38686caaca352bccb4f5bb56eafe8ea45cd5) GNN和MLP共同更新，最终投影前MLP，实际full分母为GNN中心行+邻居GNN到MLP字典，和论文Eq4参照方向不同；采样分支不能直接声称等价。Suitable GraphECL单种子已存结果仍限原协议。上述事实支持从完整学习职责发展方法，不是强制底座；R4具体软群体条件竞争/跨模型完整任务方案留W005，未训练，不确立论文贡献。未穷尽其他作者实现。

## 3.1 从历史复盘到实际方法构思（可直接调用的研究经验）

用户尤其关心实际冻结分类提升，而不是更多候选、文献报告或可解释的代理变化。下列是对 §2–3 证据的研究转用示例，不是新增硬约束、固定研究方向或重新打开旧实验的指令。W005 等后续工作可根据本轮兴趣选少数有关的完整学习方式深入发展；其余知识按需调用，不重新大范围检索。已有记录不足时再有针对性地核原文、代码或比较结果。

| 经验与实际反例 | 对下一次构思的具体启发 |
|---|---|
| 不少改进在原作者GRACE上略有收益，却在合理调整后的纯GRACE上失去优势。历史基础配置与完整身份组合的收益大于多种精细局部改动。 | 选择能实际继承的完整学习方式及已知有效组成；先理解它的表示、对比对象与最终读出如何配合。不要先把成熟方法拆回普通GRACE再附加新模块，也不为新颖性移除有效机制。可直接发展原生完整方法、历史有效配方或自然重组；选择理由不是全局分数排名。 |
| W001 R24名义上依anchor组织负关系，实际几乎只是全局键密度；R25复杂覆盖不如同池简单质量/多样性。 | 研究多个负对象的共同学习时，先思考整体竞争任务如何真正不同于成熟全局加权、困难度排序等，而不是只把已有负权计算变复杂。对已经明显退化的构思可提前比较或调整；不能由局部反例否定整个负学习方向。 |
| W003条件q有真实响应变化，但匹配平均q统一鲁棒目标已解释主要分类收益；普通身份训练也处理了多数初始同类困难对。 | 发展已有有效学习方式时，理解成熟目标已经具备什么学习能力，再思考新增行为如何作用于其尚未充分处理的部分。不能把“存在困难对象”“有梯度变化”直接当成新增分类价值。初始诊断与最终状态需要区分；不默认继续困难正、关系核验或阈值改动。 |
| W001局部困难负集中有害；W004成员辅助+逐对调整有Cora正面线索，但自身属性辅助接近、CiteSeer不超GRACE，且实际读出变化。 | 从成熟群体学习、多任务或多表示方法考虑如何让成员和不同任务真正协同、共同形成最终表示；保留普通真实节点级竞争及原方法合理的学习职责。若从共同/个体表示出发，需说明哪种表示实际接受何种任务及最终如何使用。不能将更大读出、通用辅助或成员均值本身视为共同学习增益。 |
| 同配方Cora关系组合正目标有10种子收益；CiteSeer视图与目标交互有重复证据，但任意分组、关系加权和复杂调度不能继承它。 | 从已经有效的真实学习过程出发，保留必要的目标构造及归一化，考虑不同正负角色、群体学习和任务之间怎样自然配合；不把正目标的成功变成后续只做正样本，也不假定相同关系到处使用都有效。 |

实际推进时，GPT优先发展有依据、可能实质改善节点表示的完整学习方式，而不是对每个候选进行穷尽式风险审查。对有潜力的思想可以先比较若干不同的发展方式；交接前只处理足以影响核心主张的可预见定义、等价、数值或读出问题。根据已有证据提出最有区分力的实际比较：原完整方法、合理的简单替代及真正改变学习行为的版本；具体选择随研究问题变化。若源方法在本项目尚缺有意义的可比结果，可在用户授权后较早由Codex做成熟方法研究或有限pilot，再由GPT利用结果继续发展。验证分类表现、机制证据和独立编码器种子相结合；跨图结果及测试隔离按共同任务要求解释。没有依据的反复微调不应自动获得新的实验投入，但真实的工程错误、可解释的负面结果和有潜力的修订仍应认真研究。

这不是以历史最高分限制新方法，也不意味着只有已观察到增益的机制才能研究。历史经验用于提高构思质量、减少可避免失败并增加产生有效新机制的机会；不能预先保证分类提升。后续每轮应具体利用相关证据，而不是再次重复这些复盘结论或把它们转成固定审查清单。

## 4. 四个 W 的作用：保留独立探索，避免四个副本
| W / 当前状态 | 后续可发挥的作用（建议，不是固定分工或新选题） |
|---|---|
| [W001](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/STATE.md)，25轮，两次实验结束，R21及R24/R25具体链暂停 | 利用最丰富的实验与完整方法资产，从已有有效学习组织发展新的完整方法；优先利用群体/负对象/任务组织积累，不默认接回负集合或GRACE；GraphECL仅是可进入例子。 |
| [W002](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w002-open-gcl/research/STATE.md)，3轮，具体参照/交替/完整部分方案暂缓，无实验 | 保持独立发散能力，从不同原生完整 GCL 学习方式与成熟思想出发，实质不同于W001已投入的候选，避免把多来源协作当固定范围。 |
| [W003](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w003-open-gcl/research/STATE.md)，8轮，R8实际48条件训练已完成并停止该实现 | 利用成熟正负/群体方法的发展脉络及统一鲁棒反例，主动寻找已有完整方法的自然推进；不要默认延续困难正、词袋认证或正样本筛选，持续关注负样本及群体和多任务。 |
| [W004](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w004-open-gcl/research/STATE.md)，8轮，V1–V19+Diag20已提交 | 利用完整表示/学习职责与逐对负作用的实际正线索，开放发展负学习、群体和任务组织；不默认继续V20/V21或把V12定稿，其他完整方法也可独立探索。 |

四个W不必同时运行，不强制各自给出一个方法；也不是四条互斥技术路线。建议下一步先选择一至两个真正不同的完整学习方式开展具体研究，让其他 W 提供比较、独立联想或待机；出现重叠可共用同一证据/实验，或在有实质差异时平行比较，不必复制任务。由用户选择实际投入与正式方向。main承担共用入口、跨W知识和状态导航，不承接固定候选实验。

## 5. 让 GPT 与 Codex 共同发展方法
研究问题从成熟完整GCL、已获得的正面结果和反例自然产生。GPT先理解源方法怎样学、有效依据、保留机制、最终表示及可具体推进之处；根据价值在多个学习方式中展开联想、修改与比较。不要求先完成综述、不要求全新公式或全面理论论证。一个具体节点例子与完整学习流程通常比一串新术语更有用。

在交接前做轻量机制核对：实际学习对象、分母/梯度、简单退化/等价、最终读出及关系依据，优先排除可以预见的错误。不是要求证明分类一定提高。重要对照按问题选择（例如同关系简单权重、统一鲁棒、同容量同读出、完整成熟方法）；已有原始结果和配置优先复用，不能用代理变化代替分类。GPT也可经用户授权请Codex早期比较成熟方法或做有区分力的小实验，而非等大量构思后一次性交接大任务。

Codex收到研究目的、可继承机制、最小可判断比较及评价边界，允许自主选择成熟实现、合理修正和发展方法。实际出现正面线索、简单替代解释主要收益、核心学习机制变化、重复反例或新资源投入时，是返回GPT/用户共同判断的自然节点；不以固定训练次数约束所有问题，也不让Goal长期绕薄弱原型调参。能立即解决的代码/数值/读出错误可直接纠正；核心未知应有限实际验证，若主张不成立就暂停具体实现，回到更有依据的完整学习方式，不把方向一并否定。若新版本实际改变目标或读出，如W004，记录版本而非冒称原方案验证成功。

每轮根据更新内容的影响范围选择目的地，具体归属、跨W同步及双仓库衔接见 [main AGENTS：研究连续性与更新位置](../AGENTS.md#研究连续性与更新位置)。本分支保存具体工作，main维护可复用的研究认识及项目级决定；重大状态变化同时更新main导航。当前表格是2026-11-28整合时的状态快照，各W最新状态以对应STATE为准。详细实验原始记录保留在Suitable相应实验分支。

## 6. 目前结论
现有证据不足以确立已完成的任何 W 原型为最终论文方法；也没有证明已确认研究兴趣失效。下一阶段重点是从真实有效的完整学习方式继续发展有实际意义的方法，而非另立阶段、选全局强基线、重开候选筛选或启动新实验。各W历史记录与独立空间保留，Suitable本轮只读。


## W005-F R18：局部/全局任务组织的跨分支可复用证据（2026-11-28）

### 1. MDGCL（Multiple Graph Diffusion Methods）与缩写冲突

*Graph Contrastive Learning Framework with Multiple Graph Diffusion Methods*（Neural Processing Letters, 2024, DOI: 10.1007/s11063-024-11672-3）与 B 分支记录的 *Debiased Graph Contrastive Learning with Knowledge of Model Discrepancy* 是两篇不同论文，恰好使用相同缩写 MDGCL。跨分支讨论必须用完整标题区分。

Multiple-Diffusion 论文使用 PPR/Markov diffusion 构造视图，随后保留同一节点跨视图为正、其他真实节点为负的 local-local InfoNCE；全局结构进入扩散视图，并没有新增独立 global loss。它采用无监督预训练及冻结表示后的 L2 Logistic Regression。该方法可作为 B/E/F 共同的成熟参照，但其 FeatureDrop/EdgeDrop 仍属于视图增强方案。

### 2. HyperGCL：三项跨视图节点任务，但训练使用标签

*HyperGCL: Multi-Modal Graph Contrastive Learning via Learnable Hypergraph Views*（IJCNN 2025, arXiv:2502.13277）构造属性、局部结构、全局结构三种超图视图，并设置 attribute-local、global-local、attribute-global 三项节点级对比损失。三项任务共用 NetCL 的拓扑多正样本/真实节点负样本规则，损失直接相加；每个视图参与两项任务，形成多任务梯度共同更新。

但总训练目标还包含真实标签交叉熵，实验采用 10% 训练标签，因此不能计为严格无监督节点级 GCL 的合规方法。它的价值在于展示“多视图—多项节点级任务”的具体组织方式，而不是作为当前目标下的直接性能证据。

### 3. 跨分支可复用的区分

后续比较方法时，应分别记录：
- 全局/多跳信息是否只是进入视图和编码器；
- 是否真的新增了独立对比任务；
- 各任务比较的是同身份节点、关系正样本，还是节点—社区/子图等不同对象；
- 真实节点负样本是否保留；
- 任务是否使用标签、重建或预测辅助项；
- 是否采用冻结表示线性评价。

不要因“local/global/multi-scale”词语相似而把不同训练目标合并，也不要因同一缩写而合并不同论文。


## W005-F R19：多粒度节点任务的证据边界（2026-11-28）

- **SLGGCL（E分支单篇资产）**：出版社页面确认 local-local 与 local-global 两种 MI 学习关系；局部视图来自子图扰动，global view 来自图扩散。但具体 anchor/positive/negative、MI estimator、逐节点真实负池和冻结读出未核实。不能仅凭 local/global 断言其使用 InfoNCE 或保留标准节点负样本。
- **M3SGCL（E分支单篇资产）**：确认 online/target Siamese、多结构视图、采样子图集合及 multi-path subgraph-level loss。作者同时称减少 negative pairs 依赖并构造 positive/negative pairs，不能称为 negative-free；真实负池和目标更新仍未知。作者强调非同质数据上的表现，不直接作为同配属性图的性能证据。
- **MS-CIA（F分支单篇资产）**：作者摘要确认 subgraph/graph/node 三粒度目标；二级survey将其列为 node-instance InfoNCE 和 node-graph JS 两种判别类型。该分类提示混合目标，但不能替代原文公式，也不能把两种估计器映射到具体损失项。
- **EA-MGCL**：出版页面进一步确认 community-center matrix、density-based community contrastive 与 pooling community contrastive 设计；社区数、具体正负池、真实节点负样本、联合梯度及冻结读出仍未知。原有 E 方向审查为权威缺口记录，不将本轮出版页片段升级为完整机制核验。

可复用的比较原则：区分 local/local-global 视图层级、节点实例/节点—图判别、子图集合对比及节点—社区/社区—社区任务。作者摘要确认的“多任务”不自动证明不同任务具有不同负样本单位，也不证明传统节点负样本在联合目标中保留。


## W005-F R20：node-global、node-neighborhood 与 node-subgraph 任务证据（2026-11-28）

### 1. Node-global 任务不自动保留传统节点负样本

- **DGI（ICLR2019）**：节点patch与全图summary为正；单图transductive负patch通过保留邻接、逐行打乱节点属性生成。它是node-global InfoMax，不是传统其他真实节点embedding作为负样本的node-node InfoNCE。
- **MVGRL（ICML2020）**：原图邻接视图与PPR/heat diffusion视图分别编码，跨视图node-global MI双向计算；单图node task负样本仍由feature corruption产生。最终节点表示相加，冻结LR评价。local-global是一个任务家族的对称方向，不应计为两个独立粒度任务。
- **DIMP（AAAI2022）**：改造message passing，使消息由边两端节点逐元素交互产生，并有重叠社区EM解释；训练目标仍沿用DGI式node-global MI，不另设社区级目标。群体结构进入encoder，不等于显式community contrastive task。
- **SPAN（ICLR2023）**：谱增强改变两个视图，但对比目标仍是对称跨视图node-global MI；作者代码以corrupted feature生成负patch，默认G2L+JSD路径。

### 2. Local-neighborhood 与 node-subgraph 是不同学习对象

- **GMI/GMI++（TPAMI2023）**：直接定义节点表示与其support graph之间的graphical MI，将其分解为中心节点与邻域特征之间的加权局部MI，再用结构MI约束权重；GMI++通过PPMI把更远距离的全局共现写入局部权重，不是新增全图summary任务。作者代码还包含邻接重构，MI负样本是特征边缘分布样本，不能当作传统节点embedding负池。
- **DGSI（AAAI2023）**：联合node-global MI、node-neighborhood MI与structural MI；后者包含边预测/重构和局部结构分布约束。RMI负样本来自corrupted graph，不是干净其他节点表示。
- **SubG-Con（ICDM2020）**：中心节点与自身PPR采样context-subgraph summary为正；与其他中心节点的子图摘要错配构造负node-subgraph pairs，使用margin ranking loss。下游取中心节点表示，不取子图summary。错配子图负对不是node-node InfoNCE。
- **HCHSM（B分支主文档）**：node-graph、node-subgraph、node-node层次任务与hard sample mining已在B有完整资产；负样本仍来自corrupted views，F侧复用，不重复建档。

### 3. 多任务共同更新及评价边界

- **MVMI-FT（arXiv2021）**：feature/topology两个视图各有跨视图local-global MI，再增加common representation的local-global MI、邻接重构和disagreement regularization，最终平均三种节点表示。MI负样本来自corruption；非边节点对只服务于邻接重构。作者代码每epoch用test accuracy选择checkpoint，不能作为严格test-isolated线性评价证据。
- **GMI公开代码**：含边重构，且分类器epoch由test指标选择；需区分论文自监督表示主张与公开代码评价实现。
- **DGSI**：作者称先自监督表示学习再训练FC分类器；未取得作者实现，冻结与严格线性读出细节保留未知。

### 4. 可复用的负关系边界

后续论文比较必须分别记录：corruption/product-of-marginals负patch、错配node-subgraph负对、特征边缘分布负样本、非边重构负对、传统真实节点embedding负样本。它们的对象和梯度作用不同，不能只凭“negative samples”或“contrastive”字样判定满足传统节点级负样本要求。

上述证据扩展了F对node-global、node-neighborhood、node-subgraph的研究覆盖，但本批方法大多未保留传统节点级干净负样本，且部分含结构重构目标；这只说明该文献簇的任务边界，不构成对整个跨尺度GCL方向的否定。


## 2026-11-28 W005-E14-M8：正样本关系质量与群体成员可靠性必须分开

[E14-M8第一轮报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/W005_E14_M8_MEMBER_RELIABILITY_AND_POSITIVE_SAMPLE_QUALITY_2026-11-28.md)新增ICML2026 **SPGCL**完整论文/作者同配代码静态核查。其EAP将高Dirichlet-energy特征送入GCN、低能量特征送入MLP；EPS用低能量特征相似度在原图边上进行Bernoulli正样本采样，剩余真实节点仍作负样本。它保留真实节点负并报告冻结线性评价，但公开代码与论文在能量计算、逐epoch采样/warm-up、特征mask、Cora额外传播及probe协议上存在差异，未运行。它估计的是**pair-level正关系质量**，不是群体成员贡献或节点全局可靠度。

本轮同时复用HEATS（W001）与GPS/ASFS（main既有摘要级记录），以及B分支HiTCo-GCL、HSAN、UGCL、ProGCL等。共同区分：
- 成员归属程度不等于成员可靠性；
- pair相似度/正关系质量不等于成员对某群体的贡献；
- 结构代表性不等于语义正确性；
- pair hardness不等于关系可信度；
- 负关系不确定性不等于正成员可靠性。

SPGCL补充了一个可复用完整GCL方法，但不自动重启图信号传播—对比协同路线；当前只复用其关系选择与表示学习职责分离的机制事实。E14-M8仍部分完成，下一轮继续寻找显式群体成员贡献/实例质量进入集合表示或多成员对比的成熟方法。

## 2026-11-28 W005-E14-M8第二轮：实例重要性与实例可靠性（跨领域可复用机制）

[E14-M8固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/W005_E14_M8_MEMBER_RELIABILITY_AND_POSITIVE_SAMPLE_QUALITY_2026-11-28.md)补充ICLR2023 **Bayes-MIL**全文机制及2026年UAMIPL摘要：
- Bayes-MIL将attention实例权重概率化，学习attention参数后验，并分解每个实例的model uncertainty与data uncertainty；通过bag标签条件的SDPR约束负bag所有实例低attention、正bag允许高/低attention的高置信选择，再以局部CRF利用实例空间关系。它明确区分“实例重要性”与“模型对重要性判断的可信程度”，但依赖bag级弱监督标签，不是无监督GCL。
- UAMIPL（Neurocomputing 2026）摘要称global Bayesian scoring uncertainty与local evidential instance uncertainty共同校准base attention，形成uncertainty-aware aggregation coefficients；全文/代码未核，任务为multi-instance partial-label learning。
- E2-MIL（Medical Image Analysis 2024）摘要/Highlights称instance-level uncertainty用于过滤attention产生的噪声伪标签，完整机制本轮未核。

可复用的概念边界：成员/实例重要性、成员归属、pair相似度、pair可靠性和模型不确定性不是同一量。Bayes-MIL的bag标签规则不能直接迁移到无标签节点GCL；可借鉴的是将贡献大小与贡献可信度分开建模，而不是照搬其监督损失或空间CRF。



## W005-F R21：跨尺度节点任务与多图图级任务的证据边界（2026-11-28）

- **G-Zoom（F主文档）**：单图节点级 micro/meso/macro 三任务联合训练。Micro 的分母使用两个视图中的其他真实目标节点表示；meso 的节点—top-k邻域、macro 的节点—采样子图任务均使用corruption negatives。三任务同时优化，progressive 指对象粒度，不是阶段课程。作者Cora消融显示完整目标优于单项，但不能外推为所有数据集均互补；未找到作者官方代码。
- **DCLN（F主文档）**：作者代码包含DGI node-global、node-level rank-selected real-node negatives、feature-dimension contrastive三项。Node-level正关系由A²构造，负节点按当前相似度rank和训练进度采样。代码实际排序使用exp(cosine²/τ)，负候选未显式屏蔽A²正节点；完整正文未取得，不能把该代码行为直接写成论文公式。该方法同时对B负样本动态研究和F多任务组织有复用价值。
- **HDMI（F主文档）**：Extrinsic node-global、Intrinsic node-feature、Joint node-summary-feature三项MI；负样本分别来自腐化节点表示或腐化属性。论文高阶MI公式与实际正权重最大化joint MI的训练目标有差异。Multiplex版本还对每层和attention-fused representation共同优化；不能当作保留传统真实节点负样本的直接方法。
- **HeGCL（F主文档）**：异构图outline-node与meta-path-node匹配，负样本是其他真实节点的meta-path表示。作者代码中的outline是全局非局部节点交互视图，不是单个图级summary；Molecule任务在节点级预训练后sum-pool成graph embedding，没有独立graph-level contrastive objective。
- **InfoGraph（F主文档）**：多图graph-level local-global MI，节点patch与所属图summary为正，其他图summary为负。负样本单位是图，不是同图真实节点。
- **SUGAR（F主文档）**：graph-level subgraph-global MI为监督graph classification辅助项；分类CE和accuracy-driven RL pooling使用标签，作者代码还用标签选择不同类别的负图，不能计严格无监督。
- **InfoMotif（E主文档复用）**：motif-specific MI/DGI与监督节点分类结合，属于motif任务组织邻近参考，不重复建档。

可复用判断：必须分别说明预训练任务的对象单位、正负样本单位、损失是否独立/联合、最终读出单位及标签边界。Graph-level下游readout不自动意味着graph-level pretext；self-supervised MI辅助项不自动意味着整个训练无监督。


## 2026-11-28 W005-F R22：跨层节点身份任务、节点—子图多目标与多图层次任务

[F-R22固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/W005_F_R22_CROSS_SCALE_NODE_AND_MULTIGRAPH_TASKS_2026-11-28.md)。

### 1. 单图节点级方法的不同组织方式

- **LCN（Neurocomputing 2026）**：同一节点浅层/深层表示构成正样本；其他节点的浅层和深层表示共同构成负样本。基础方法只输入原图一次，保留真实节点负样本，冻结Logistic Regression评价。正式论文是单一双向跨层身份任务，不是多粒度多任务。作者固定代码另加原始属性投影到浅层的辅助对比项；论文10/10/80划分与代码10%训练/90%测试存在差异。
- **LS-GCL（Neural Networks 2024，E分支主文档）**：以PPR语义子图、全图和子图池化表示构成三组margin-triplet关系：子图节点—子图摘要、子图节点—全图节点、全图节点—子图摘要。每组都使用其他真实节点的相应表示作为负样本。作者下游使用少量标签微调，不是冻结线性协议；Eq8–10写positive-minus-negative+margin，正文称最大化共同信息，但作者代码不可用，实际优化方向未完全核实。
- **G-Zoom（F-R21）**：micro节点跨视图任务使用其他真实目标节点负样本；meso节点—邻域和macro节点—采样子图使用corruption negatives。三项联合优化，但负样本机制并不统一。
- **DCLN（F-R21）**：DGI node-global corruption、rank-selected真实节点node-level DCCM、feature-dimension DCCM共同训练。代码负样本排序使用平方cosine，且未显式屏蔽高阶正关系节点；完整正文仍待补。
- **HeGCL（F-R21）**：异构图outline-node与meta-path-node跨视图匹配，其他真实节点错配表示为负；outline是全局非局部节点交互，不是单个graph summary。图级实验的graph readout不等于独立graph-level pretext。

### 2. 多图 graph-level 的局部/全局任务组织

- **GraphLoG（F-R22）**：多图数据集上同时有graph-instance对比、同图不同中心节点的subgraph-instance对比、层次global-semantic prototype目标。三类负对象分别是其他图、同图其他中心子图、同层其他prototype。global-semantic指跨图数据集的层次语义结构，不是单图node-global MI。作者下游微调GNN，不是冻结节点分类。
- **MSSGCL（E分支主文档）**：global-global与global-local使用图级InfoNCE；local-local使用判别器/编码器交替的对抗目标，同图两个local views不直接拉近。负样本是其他图的图级子图表示。
- **InfoGraph、SUGAR（F-R21）**：分别代表多图local patch—所属graph summary，以及监督图分类中的subgraph—graph summary；不得将其跨图负对象当作单图真实节点负样本。SUGAR整体训练还依赖标签和accuracy-driven RL pooling。

### 3. 共同比较时必须保持的边界

1. **任务对象单位**：单图节点embedding、节点中心子图embedding、池化子图embedding、图embedding、原型embedding不能混称。
2. **负样本单位**：真实其他节点、corrupted node、错配node-subgraph、其他图summary、其他中心子图、prototype替换是不同关系。
3. **任务数量与任务差异**：LCN是一个跨层身份目标；LS-GCL有三组对象不同的triplet关系；G-Zoom有三尺度但负机制分化；GraphLoG有图/子图局部实例和全局prototype目标。
4. **评价协议**：无标签预训练不自动意味着冻结线性评价；LS-GCL和GraphLoG下游使用微调，LCN代码冻结probe，G-Zoom报告linear node classification。
5. **论文—代码边界**：LCN代码多一个原始属性辅助目标；DCLN代码排序与正关系屏蔽需谨慎；GraphLoG代码有定义但未调用的gl_NCE helper；没有作者实现时不推断优化方向或实现细节。

R22进一步扩展了F对跨层节点身份比较、跨尺度节点任务及多图graph-level局部/全局任务的覆盖，但不能据此宣布C1/C2充分，也不能把图级方法转成项目直接基线。C3–C6仍需独立补充。


## W005-F R23：逐节点样本/任务分配与训练动态的不同控制层次（2026-11-28）

[R23固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/W005_F_R23_NODEWISE_TASK_ROUTING_AND_TRAINING_DYNAMICS_2026-11-28.md)补充了几种不能混为一谈的成熟组织方式：

- **NHGMI（2024，异构图）**：逐节点按相似度选择正/负候选集合，仍在同一多视图对比目标内；这是node-wise sample selection，不是task routing。作者代码schema分支只参与训练，最终只读meta-path聚合表示；外部相似度函数缺失且验证使用test指标选checkpoint。
- **CurGL（IJCAI2025，F已有资产）**：按节点聚类熵把节点分配给实例判别或簇中心判别；这是node-wise task assignment。聚类任务的负对象是簇中心，真实节点负只在实例判别子集出现，后期可能退出。
- **DiGCL（NeurIPS2021）**：按Laplacian perturbation强度在epoch时间轴顺序切换同一节点InfoNCE任务；这是global temporal curriculum，不是不同语义目标同时联合训练。论文与默认作者代码的负样本视图不一致。
- **AutoSSL（ICLR2022，F已有资产）**：全局任务权重由伪同配性代理/元梯度优化；不是逐节点任务分配或时间课程。
- **GraphTCM（ICML2024，F已有资产）**：先独立训练任务，再估计任务迁移关系并后融合；不是共享encoder的联合多任务训练。
- **AdaGCL+（TPAMI2025）**：根据监督训练loss调整edge-drop rate，是动态增强参数，不是任务调度；作者公开代码用真实标签构造正负mask并优化分类CE，不是无监督预训练。

比较任务动态机制时，至少要区分：样本候选集合、节点任务类型、训练阶段任务、全局任务权重、任务表示关系、图增强参数。不能仅因都“随训练变化”就合并成动态多任务学习。

本轮还进一步明确：
- C5中“逐节点样本选择”与“逐节点任务分配”是两个不同研究问题；
- C6中“epoch级课程”与“增强率反馈”改变的对象不同；
- C3中训练参照分支不一定进入最终节点读出，NHGMI是一个实现案例；
- 上述方法多数为异构图、有向图、聚类目标或监督任务邻近，不能计为满足真实同配属性图、无标签预训练、传统真实节点负样本和冻结线性分类全部约束的直接方法。


## W005-F R24：跨层表示职责与节点/局部/全局任务（2026-11-28）

R24新增MUX-GCL完整方法核查及h-GCL、UGT-GCL、USAF-GCL的证据受限记录，并复用E/B分支已有资产，不重复建档。

- **MUX-GCL（Electronics 2025）**：最终层节点表示与另一视图的第0至L层表示逐尺度对比；中间层是训练参照而非最终读出。负样本仍是其他真实节点，但按拓扑effective-patch affinity降低可能结构重叠节点的负贡献。它是跨层节点身份目标，不是独立node-to-graph或community任务。作者代码当前快照存在缺失依赖/配置、默认权重只启用部分尺度、test-selection问题，不能视为已复现。
- **h-GCL（2026，部分证据）**：node/local/global正样本层次、online/target编码器和target更新可见；算法最终返回online表示。出版社附录公开L_OC正交约束和L_MI互信息正则公式，但核心多层损失分母、真实节点负池和冻结读出尚未确认，不能计为项目合规方法。
- **Unsupervised Graph Transformer（TKDE 2024，摘要级；索引简称UGT）**：augmentation-free Graph Transformer、nearest-neighbor正样本、多尺度表示及不同正负相似度；精确负样本单位、类数与读出待核。
- **USAF-GCL（Pattern Recognition 2024，摘要级）**：使用global/local语义视图和pseudo-homology；作者称无外部标签，但摘要中“predicted and true labels”目标的确切含义仍需原文核查。

跨分支边界：
- Community-CL是节点身份任务与社区任务共同训练，但使用真实类别数作为社区数，最终输出社区分配；
- MLGCL是节点级真实节点负任务与图级corruption任务共同训练，最终仍读节点表示；
- DPCAC含节点与聚类/群体层次的负样本组织，但聚类数与真实类别数关联；
- MTGCL等多尺度局部结构方法不自动等于node-global表示任务；
- B分支CGDS改变逐节点正/负/模糊候选集合及课程边界，不等于CurGL式逐节点任务类型分配；
- DAMR中的global指全局图结构动态重构，不应直接称为node-global embedding任务。

这些证据进一步区分：层间表示作为训练参照（LCN在原图上对浅层/深层表示比较；MUX-GCL在两种增强视图间将最终层与各尺度比较并软加权真实节点负样本）、target encoder作为训练参照、图级summary作为辅助任务、社区分配任务，以及全局图结构重构。它们作用于不同学习对象，不能仅因都含有“multi-scale/global/local”而合并。C3有实质补强，C4继续扩展；C5/C6仍需查漏。R24没有进行方法构思、方向综合、选题或实验。


## W005-B S3.2：负样本集合选择与节点级InfoNCE损失的边界（2026-11-28）

来源：[B方向主题二第三轮比较报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/W005_B_S3_2_THEME2_NEGATIVE_SET_OBJECTIVE_INTERACTION_2026-11-28.md)。这是可跨W复用的GCL术语与机制区分，不是新方法候选。

### 1. 标准节点级InfoNCE中的多个负样本

对anchor (i)，正样本项与各个负样本项共同进入一个分母。每个负样本分别与anchor计算相似度；其logit梯度由该项在共同分母中的归一化概率决定。不同负项通过共同分母的归一化发生耦合，但这**不等于**损失中存在负样本—负样本相似度项，也不等于负样本之间直接进行对比学习。

比较方法时应分别确认：
- 负样本是否只是共同进入同一个InfoNCE分母；
- 是否对不同组/伪簇的负项另设权重或独立归一化；
- 是否显式出现负样本之间的相似度项；
- 负样本之间的关系只影响采样集合，还是实际进入损失函数。

### 2. 已核方法的实例与边界

- **NegAmplify、AdNGCL v2**：E/M/H或E/I/H难度分组改变候选与active负样本的组成/数量；论文目标中各active负样本仍共同进入一个InfoNCE分母。分组数量相同不代表梯度贡献相同；HANS/CSS是采样调度，不是额外的组别对比损失。
- **PNS**：DPP作用于负集合选择，Eq.4仍把被选负样本作为anchor–negative项进入加权InfoNCE；DPP不是损失中的负样本—负样本对比项。公开稿声称考虑负样本多样性，但§4.3距离式的索引为anchor query与negative key，合法核和实际负样本间关系未完全核实。
- **GRAIL**：作者明确提出balanced contrastive loss以平衡不同负伪簇的梯度贡献，超出单纯等量采样的作者主张；但完整公式和核心代码缺失，不能补写其分母、组权或独立损失。伪簇是聚类伪标签，不是真实节点类别。
- **B²-Sampling**：balanced sampling选择代表性负样本对，biased sampling学习并纠正高风险pair的正/负关系标记；这属于pair选择与关系修订，不能称为负样本之间直接对比。pair labels不是节点类别标签。
- **ConCur/CGDS**：已有材料分别支持有序提供负样本和正负集合课程扩展；损失细节不足时不推断分组独立目标。

### 3. 跨W比较时的术语要求

不要把“多个负样本共同进入同一个分母”写成“负样本之间相互学习/相互对比”；不要把候选池分组写成多个独立对比任务；不要把伪簇称作真实类别；不要把正/负pair关系标记称为节点类别标签。若论文声称梯度平衡，需核对实际损失和梯度归一化，不以等量采样替代梯度证据。



## W005-F R25：表示空间分工、群体原型任务与逐节点邻居正样本（2026-11-28）

R25新增MLG-CPC完整论文研究和GCL-GATH部分证据，并复用E分支MCGRL，不重复建档。

- **MLG-CPC（IJCAI2023）**：把feature-level node representation、prototype-level cluster prototype、cluster-level assignment/statistics放在不同表示空间，各自定义MSE/正交、prototype discrimination和assignment/statistics consistency目标，再由共享encoder/heads联合优化。它说明多粒度目标可以在不同表示空间承担职责；但共享encoder仍接受全部梯度，不能仅凭空间分离断言梯度冲突消失。论文使用真实类别数K设置cluster predictor维度，最终输出cluster assignments，不是项目要求的冻结节点表示；也没有标准真实节点embedding负池，作为C3/C4邻近参考。
- **MCGRL（E分支复用）**：global/local node representations与SIoU cluster matching共同训练，MP1/MP2保留真实节点负样本；但K-means使用真实类别数，作者下游采用半监督评价。它与MLG-CPC的分空间prototype/assignment目标不同。
- **GCL-GATH（IJMLC2025）**：出版社摘要和图示表明它以拓扑与属性共同从邻居中选择正样本，并用边权进行自适应图增强。它是C5/C6候选，但目前未核实负样本池、真实标签/类别数和冻结线性读出；作者仓库仅见ZIP，源码未静态检查。
- 与已有F资产保持区分：LCN/MUX-GCL改变同一节点参与比较的表示来源；MCGRL建立global/local node和cluster群体对象；MLG-CPC将feature/prototype/assignment放在不同表示空间；GCL-GATH改变邻居正样本参与和边增强。

R25没有发现已确认满足全部项目约束的新直接方法。C3/C4得到邻近机制补充；C5/C6得到新的候选入口，证据仍不完整。未进行方法构思、整体综合、选题或实验。


## W005-F R26：逐节点关系组织、阶段表示与替代比较对象（2026-11-28）

[R26固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/W005_F_R26_NODEWISE_RELATION_ORGANIZATION_AND_STAGE_AWARE_LEARNING_2026-11-28.md)。本轮新增五篇方法资产，部分是跨W可复用的负样本/关系组织证据。

### 1. 可直接复用的节点级关系组织

- **ML²-GCL（ICML2025）**：单视图GCN；每个anchor以k-hop邻居为正候选，通过LLE局部线性重构闭式解为不同邻居分配正权重，其他真实节点作为均匀负样本。节点分类实验k=1，预训练目标不使用真实标签/类别数，冻结Logistic Regression读出。它是单一节点对比任务中的逐anchor正样本组织，不是多任务。代码静态核查发现负权重补集未显式排除对角线、零权重邻居会落入负补集、best_loss未更新等边界。
- **UGCL（IJCAI2025）**：同一pair uncertainty U_ij同时控制增强视图边保留和真实节点负样本权重。高不确定节点对不容易成为增强图中的潜在正边，同时在负样本分母中得到更高权重。它是view construction与negative utilization的跨组件协同，不是独立语义多任务。K-means簇数k如何选择未说明；U_ij公式使用sigma_j而文字使用sigma_i，且矩阵按公式不对称。该资产与B负样本学习有直接联系，后续B可复用，不重复建档。
- **与既有B/E资产比较**：ML²-GCL的LLE闭式正权重不同于E的NCLA学习式多头邻居注意力，也不同于B的SGCL平滑正/负连续约束；UGCL的U矩阵跨增强和负损失共享，不能简化为只给负样本加权。

### 2. 训练参照与阶段表示

- **SAGCL（AAAI2026）**：TAG中NodeMoE为每个节点组合多个LLM专家，GNN的feature transformation、feature propagation与LLM/NodeMoE表示形成三个同节点阶段对齐目标；负样本来自随机shuffle的真实节点表示。最终读出是GNN FP表示，LLM分支是训练参照。NodeMoE属于逐节点表示来源路由，不是逐节点任务类型分配。方法依赖文本/LLM特征，非一般属性矩阵方法；作者代码不完整，project_embeddings在forward中新建未注册Linear层。
- **M3P-GCL（AAAI2025）**：priority/supporting两种节点表示通过同一节点身份InfoNCE对齐，分母包含视图内/视图间真实节点负；global-hop传播是supporting节点表示的一部分，不是独立graph-summary任务。作者代码根据真实标签计算edge homophily并选择view role，因此不符合项目无标签预训练约束。macro/micro是消息传递层面的组织，不是两个独立对比任务。

### 3. 替代比较对象

- **GRASS（IJCAI2025）**：node-attribute二部图上，以节点—包含属性为正、节点—未包含属性为负；理论上通过二部图两跳关系隐式促进共享属性节点对齐。但它没有传统其他真实节点embedding负样本，不能以“隐式node-node co-inclusion”替代明确node-node negative pool。作者代码把拓扑/PPMI投影设为冻结，decoder训练不影响get_emb读出，且随机负采样未排除已有包含边；代码快照与论文目标存在严重差异。
- **C-AFGCL（F-R17）**仍是更直接的node-node多对象近邻：局部邻居正/其他真实节点负，加global propagation和attribute reconstruction；重建分支与项目偏好存在冲突，公式/代码仍不完整。
- **h-GCL（R24）**有node/local/global正样本与online/target参照，但核心负池未核；不能计为保留真实节点负的直接方法。

### 4. 跨W可复用的分类边界

| 机制 | 实际改变的对象 | 不应混称 |
|---|---|---|
| ML²-GCL | 每个anchor的正邻居贡献权重 | 不等于多任务或多尺度表示 |
| UGCL IJCAI2025 | pair uncertainty同时改变增强边和负项权重 | 不等于epoch级课程或逐节点任务类型 |
| SAGCL NodeMoE | 每个节点的表示来源专家权重 | 不等于逐节点任务分配 |
| M3P-GCL | 图级priority/supporting视图角色与传播路径 | macro/micro不等于宏观/微观对比任务 |
| GRASS | node-attribute inclusion/non-inclusion | 不等于真实节点embedding负样本 |

R26新增的直接候选以ML²-GCL最接近项目约束，UGCL还需核实K-means簇数；M3P-GCL因标签派生view-role不合规，SAGCL为TAG邻近参考，GRASS为替代比较对象。F仍需继续寻找真正独立的node/local/group/global判别任务在共享编码器上协同优化的直接方法。未进行方法构思、整体综合或实验。


## W005-F R27：节点身份任务与群体级判别任务的共同组织（2026-11-28）

[R27固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/W005_F_R27_NODE_AND_COMMUNITY_TASK_ORGANIZATION_2026-11-28.md)。

### 1. 群体对象参与GCL的不同方式

- **gCooL（E资产）**：节点身份InfoNCE保留其他真实节点负样本，同时增加node-to-community目标；社区中心数K在原始配方中依赖真实类别数附近的设置。
- **DPCAC（E资产）**：节点级跨视图真实节点竞争与双分区node-to-community中心目标共同训练；公开配置K与真实类别数一致，群体直接损失随训练进程衰减。
- **IGCL-CS（E资产）**：METIS图分区形成community centroids，成员节点与所属中心对齐，群体中心之间承担竞争/邻接关系；没有传统其他真实节点embedding负样本。群体数由partition ratio×N决定，不依赖真实类别数。
- **SCGAT（F-R27新部分证据）**：ICP/ICD同节点InfoNCE、节点到ICP社区中心cross-entropy、hub-aware regularizer；K-means簇数与InfoNCE负池未核，最终社区聚类而非冻结线性节点分类。
- **GraphAD-CMCL（E资产）**：node-community与node-graph双层目标，但负样本明确包括synthetic anomalies，任务是图异常检测。
- **CCCL（E资产）**：node-level graph view与community-level coarsened graph view跨层对比，最终社区价值回归，属于预测任务。
- **cMLPs（F-R13筛查）**：edge-level、feature-level、node-shuffle三类目标共享MLP，但总loss包含真实标签CE，node shuffle还区分类内/类间，不是无监督GCL。

### 2. IGCL-CS公开代码新增问题

F-R27重新核查E分支既有IGCL-CS主文档及作者代码快照chenx-hi/IGCL-CS@829891cade83063650770bdb9b0b369beb790e39，新增确认：
- 论文Algorithm 1要求target encoder由online PCN encoder通过EMA更新。
- 公开代码的update_moving_average()实际把online encoder参数向target初始参数做EMA；target encoder设置requires_grad=False且没有被更新。代码中的目标分支因此不是论文描述的动态EMA target。
- coarse_g来自带自环的图，代码没有显式清除群体邻接对角项；partition_score会包含本群体自身项。
- 公开分类代码在多个validation合格轮次之间按test accuracy取最大值，存在测试参与轮次选择的问题。
完整补充写入E分支唯一主文档IGCL_CS.md，不重复建档。

### 3. 跨方法比较的关键取舍

| 方法 | 节点身份真实负样本 | 群体目标 | 群体数量边界 |
|---|---|---|---|
| gCooL | 保留 | node-community目标 | 原配方K依赖真实类别数附近设置 |
| DPCAC | 保留 | 双分区node-community中心目标 | 公开配置K与真实类别数一致 |
| IGCL-CS | 不保留，改用群体centroid竞争 | node-community成员对齐及community-community关系 | METIS partition ratio×N，不依赖真实类数 |
| SCGAT | InfoNCE存在但具体负池未核 | node-community中心CE、hub正则 | K-means K未说明 |
| GraphAD-CMCL | 真实节点负未证实，明确synthetic anomalies | node-community、node-graph | 异常检测任务 |
| CCCL | 跨层负池未核 | node-graph/community-graph跨层视图 | 社区价值预测 |

**当前经验性观察：** 已核查的方法中，保留真实节点负样本并增加群体目标的gCooL/DPCAC存在真实类别数依赖；不依赖真实类别数的IGCL-CS则以群体负样本替代节点负样本；SCGAT可能同时具有节点InfoNCE和节点—社区中心CE，但负池和K规则未核。这不是领域不存在其他方案的结论，后续仍需扩大论文覆盖。

### 4. 对项目方向的影响

- 群体中心可作为成员的正向共同目标；
- 群体之间可以承担负向竞争或相邻关系保持；
- 社区粗化图可以作为高层表示视图；
- 节点—全图和节点—社区是不同判别对象，不能统称多尺度融合；
- “节点身份+群体目标共同训练”与“用群体目标替换节点负样本”是不同设计，后续必须明确区分。

F-R27部分完成，新增SCGAT部分证据，复用IGCL-CS及E分支群体方法；未进入方法构思、整体综合或实验。


## W005-F R28：未知K、真实节点负样本与多层次对象任务（2026-11-28）

[R28固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/W005_F_R28_UNKNOWN_K_AND_MULTILEVEL_NODE_CONTRAST_2026-11-28.md)。

### 1. S3-CL（E分支既有资产）的关键交叉认识

S3-CL（AAAI2023，E分支主文档）使用DPMM从节点表示推断未知原型数量；结构对比保留真实节点embedding负样本，但正式论文§4.1明确每个anchor的负候选从**被分配到不同伪原型**的节点中选择，而非均匀使用所有其他节点。语义项以节点所属原型为正、所有推断原型进入softmax分母，直接更新共享encoder：

\[
L=\gamma L_{\mathrm{str}}+(1-\gamma)L_{\mathrm{sem}}.
\]

作者报告独立Logistic Regression linear evaluation。论文层面因此同时具有未知K、伪原型筛选的真实节点负、node-to-prototype语义目标和linear evaluation，是目前与项目交叉约束最接近的完整方法之一。**但E分支已有作者代码审计显示公开main脚本未执行论文完整DPMM/跨尺度结构对比路径**，不能把该脚本当作忠实复现。

### 2. RGC（ACM MM2023）：未知K与node InfoNCE的另一种组织

[RGC主文档](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/RGC_MM2023.md)。

- InfoNCE使用同节点跨视图正样本，其他真实节点embedding为负。
- K由强化学习质量网络在有界候选范围内选择（作者代码为2–10）。
- encoder另有cluster assignment sharpening/KL目标；node/cluster state及群体紧凑—分离reward训练Q网络。
- 因而群体反馈主要用于K决策，和S3-CL直接对节点—原型做语义对比不同。
- 作者代码用NMI跨轮选择best K，且只做聚类评价，没有冻结线性节点分类。

### 3. 不同层次对象的其他近邻

- **MHGC（IPM2025）**：node-node、node-subgraph、subgraph-subgraph三种对象级InfoNCE共同更新模型；BMM按聚类置信度调节pair权重。作者代码cluster_num取真实标签唯一值数量，评价每epoch按ACC选择，不是未知K/冻结线性方法。
- **RCLG（IJCAI2026）**：节点InfoNCE保留真实节点负；不同传播深度的局部表示attention融合，cluster centers作为global attention上下文。原型是表示来源而非独立prototype contrastive loss。作者代码K取真实类别数并包含邻接BCE，评价为聚类。
- **MSCH（Applied Soft Computing2026）**：摘要确认高置信伪簇指导正负样本、graph-to-node与node-to-node多尺度对比，异簇中心作为负样本；真实节点负池、K规则及冻结读出待核。
- **HALO（IJAR2026）**：摘要确认两种cluster-level结构信号与instance similarity形成bilevel hardness，并用OT对齐assignment；真实节点负池、K规则和冻结读出待核。

### 4. 研究边界修正

此前W005-F R27认为尚未找到未知K与真实节点负样本共存的已核方法，原因是没有把E分支S3-CL重新调用到该交叉问题。该结论过宽，R28已修正。后续不再把“未知K+真实节点负样本”这一宽泛组合当作空白；应进一步比较**群体关系如何筛选真实负候选、群体原型是否直接承担独立判别目标、不同对象任务是否共享encoder并影响最终节点表示**。

R28为F方向论文拓展，新增RGC/MHGC/RCLG主文档，S3-CL补充留在E唯一主文档；未进入方法构思、整体综合或实验。


## W005-E S3.2主题三第一轮：群体关系进入节点级正负样本学习的不同位置（2026-11-28）

来源：[E方向主题三第一轮报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/W005_E_S3_2_THEME3_GROUP_RELATIONS_IN_NODE_CONTRAST_R1_2026-11-28.md)。这是E/B跨方向可复用的机制区分，不是新方法候选或项目级选题。

### 1. E方向群体关系的五种实际作用

- **改变正负样本身份：** CAP按固定社区选择代表性同群真实节点为正、异社区真实节点为负；HomoGCL把邻居按软群体关系加权为正，并将邻居整体排除出负池；ROSEN以局部成员关系权重组织邻居正项，其他节点作为负向比较对象，但其独立身份正项边界仍需谨慎。
- **降低负样本作用但不删除：** DPCAC对两个分组都判定为同群的跨视图真实节点负样本降低权重，其他真实节点仍按普通权重进入分母；同时有节点—群体中心目标，直接群体损失早期退场而负权继续更新。
- **给所有候选增加群体相关偏置：** CSGCL将候选节点的社区强度加入logit，anchor自身强度在共同归一化中抵消；身份正和所有真实节点负都受候选key强度影响，不等于同群互吸或正负身份重标。
- **保留节点身份竞争并增加群体目标：** gCooL保留节点身份InfoNCE及真实节点负样本，再增加节点—群体比较；Community-CL另比较群体成员分配向量但群体头维度依赖真实类别数。CueGCL有medoid伪监督与聚类对齐，但是否显式过滤同群负样本未核。
- **先改变消息传递再做节点比较：** AUAR用硬群体分配控制邻居信息混合，随后节点跨通道对齐的分母仍包含所有真实节点；群体关系改变表示形成，不直接改变节点正负名单。

### 2. 与B方向负样本研究的边界

- **GDCL**用伪簇过滤部分真实节点负样本，是与DPCAC相近的群体负处理；但其公开实现使用真实类别数、标签驱动检查点选择且存在正样本代码问题，不能直接作为项目合规方案。
- **GRAPE**学习节点对关系矩阵，论文将关系用于负样本屏蔽或正样本增加两种不同方案；这是pair关系估计，不是先形成语义社区。论文与公开代码存在差异。
- **ProGCL**按负样本可靠性/困难程度加权，未形成节点群体划分。
- **PNS**先筛选负候选，再做集合选择和加权InfoNCE；DPP作用于负集合选择，不是损失中的负样本—负样本直接比较。
- **NegAmplify、AdNGCL v2**按Easy/Medium/Hard难度分池，改变实际负样本身份和数量，但active负样本仍共同进入同一个InfoNCE分母，没有为每个难度组建立独立对比损失。

### 3. 跨W通用的检查要求

1. “真实节点负样本”表示对象是图中真实节点的表示，不表示已经通过标签确认其语义类别不同。
2. 群体成员关系、伪簇、结构社区和难度分组不是同一种关系；不得把难度池称作语义群体。
3. 对每个方法分别说明候选负样本、实际进入分母的负样本、被降权/移除的节点，以及是否另加群体目标。
4. 若节点身份目标仍把同群节点作为负样本，而额外群体任务又让节点共享群体信息，必须检查二者如何共同更新同一编码器；不能仅凭loss相加称为互补。
5. 群体关系的来源、更新方式、真实类别数依赖和最终冻结节点读出均要单独审查。

主题三第一轮达到进入第二轮的比较基础；下一轮聚焦群体内外关系与节点真实负样本竞争的共同作用，不将这份机制地图直接升级为正式方法或方向决定。


## W005-E S3.2主题三第二轮：群体关系如何改变节点负样本作用（2026-11-28）

来源：[E方向主题三第二轮报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/W005_E_S3_2_THEME3_GROUP_NEGATIVE_INTERACTION_R2_2026-11-28.md)。这是E/B跨方向可复用的机制比较，不是新方法候选。

### 1. 负样本权重降低与负样本移除不同

- **DPCAC：** 两种当前分组都认为节点A、B同群时，B仍进入真实节点负样本分母，但负项乘以较小权重。只要权重非零，B仍然产生负向作用；由于所有负项共用分母，权重变化也会改变其他项的相对贡献。
- **GDCL：** 当前伪群体中的节点不再进入anchor的负样本候选。被排除的节点不会自动变成正样本；聚类目标另外塑造节点表示。
- **HomoGCL：** 被排除的是图邻居，不是所有同群节点。邻居以软群体分配相似度获得正项权重；同群但非邻居仍可能是负样本。
- **CAP：** 固定社区和代表性子图决定正样本来源，负样本从其他社区采样；未进入代表性正样本子图的同社区节点不能被自动说成负样本。
- **GRAPE：** 关系矩阵的负项屏蔽与正项增加是论文中两种不同使用方案，不应默认合并。

### 2. 节点身份任务与群体任务的共同作用

- **gCooL：** 节点身份InfoNCE保留其他真实节点负样本，同时增加节点—群体中心比较。同群节点仍可能是节点任务中的负样本；群体任务不直接取消这些逐节点负项。
- **DPCAC：** 节点身份任务、节点—群体中心目标和群体关系负权共同存在；直接群体损失早期退场，负权影响继续。
- **GDCL：** 节点身份任务与聚类目标共同训练；伪群体筛选改变后续负样本候选，不是额外的节点—群体中心正项。
- **HomoGCL：** 群体关系通过邻居正项权重和边两端分配一致性目标进入训练，同时图邻居整体不再作为负样本。
- **GRAPE：** 关系矩阵停止梯度、周期性更新，再改变节点级正/负项；没有独立群体中心目标。

### 3. 关系依据不是同一种“群体关系”

- 固定拓扑社区（CAP）；
- 当前节点表示形成的软群体分配（HomoGCL）；
- 两种当前分组的共同归属（DPCAC）；
- 学习得到的伪群体（GDCL）；
- 可学习群体中心和结构分配（gCooL）；
- 由其他节点共同解释当前节点的成对关系（GRAPE）。

这些关系依据的错误方式、更新频率和对节点负样本的影响都不同。群体一致不等于语义同类，pair关系强也不等于成员可靠性。

### 4. 跨W通用的准确表达

1. 降低负样本权重不等于删除负样本；删除负样本也不等于增加正样本。
2. 群体中心作为正对象不等于群体内每个成员都成为正样本。
3. 图邻居不等于同群成员；HomoGCL和GDCL不能描述成相同的同群过滤。
4. 若节点身份任务仍把同群节点当负样本，而群体任务又让节点共享群体信息，需检查两种信号怎样共同更新节点表示；不能仅凭loss相加称为互补。
5. 每种机制都要区分论文公式、作者代码、作者消融和本项目适配，不把静态代码核查称为复现。

主题三第二轮达到进入主题四的知识整合质量。下一项主题四第一轮，比较不同粒度表示、比较对象、真实负样本及最终节点读出；本轮没有提出正式方法或启动训练。


## W005-F R29：群体关系调节节点比较、双层对比与阶段任务加入（2026-11-28）

[R29固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/W005_F_R29_TARGETED_COVERAGE_AND_STAGE_REASSESSMENT_2026-11-28.md)。

### 1. HALO（IJAR2026）：群体关系调节节点pair contribution

[HALO主文档](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/HALO_IJAR2026.md)。

作者代码静态检查确认：跨视图同节点为正，其他真实节点仍在node-level contrastive denominator中；cluster assignment向量差异与node similarity共同形成pair weight，作用于节点相似度logits；另有Sinkhorn swapped-assignment consistency objective。因此群体关系可以改变节点负样本pair contribution，而不需要替换负对象或构造独立centroid contrastive loss。K按数据集类别数预设，评价为聚类，不是项目合规方法。

### 2. CGWD（KBS2026）：node/cluster双层对比，但centroid替代节点负

[CGWD主文档](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/CGWD_KBS2026.md)。

- node-level：同节点跨视图为正，其他伪簇centroids为负；
- cluster-level：同一centroid跨视图为正，不同centroids为负；
- 两任务共享编码器，并增加weight decorrelation。
公开代码按数据集类别数预设K，最终聚类指标按ACC选择；静态检查发现high-confidence索引疑似只取第一个节点，后续多群体更新可能跳过。它是明确的双对象任务实例，但不保留传统其他真实节点embedding负样本，且代码快照早于期刊发表。

### 3. MSCH（ASOC2026）：graph-to-node/node-to-node阶段任务组织

[MSCH主文档](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MSCH_ASOC2026.md)。

出版社摘要/引言确认：graph-to-node与node-to-node两个对比目标；高置信伪簇指导样本选择与hard-pair weighting；先只训练graph-to-node，随后加入node-to-node与self-supervised clustering。它补充了不同粒度任务按训练阶段逐步加入的例子，但精确负池、K和冻结线性读出尚未核，保持部分证据。

### 4. 与既有方法的机制区别

| 机制 | 代表 | 真实节点负样本 | 群体的实际作用 |
|---|---|---|---|
| 群体关系调节节点pair权重 | HALO | 保留 | 改变每个node pair的logit贡献 |
| 群体中心成为node/cluster双层对比对象 | CGWD | 不保留，centroids替代 | 节点与群体中心各自形成对比任务 |
| 群体伪标签指导正负样本并分阶段加入多粒度任务 | MSCH | 负池待核 | 样本选择、hardness与任务阶段共同变化 |
| 伪原型过滤节点负并增加node-to-prototype语义目标 | S3-CL（E） | 保留，按不同伪原型筛选 | 节点身份与群体原型独立判别 |
| 多对象节点/子图任务 | MHGC | node-node任务保留 | node/node-subgraph/subgraph-subgraph三目标 |

这些机制分别改变pair贡献、负对象单位、样本选择和训练任务时间组织，不能统一称为“加入群体信息”。

### 5. F阶段判断（用于跨W恢复）

F已完成R1–R29关联研究和C1–C6多轮覆盖补强，但尚未完成F方向内部整合。R29判断现有证据足以启动F-S3.1统一学习任务地图；C5/C6直接合规实例较少、部分论文公式/代码/读出不完整，应在整合地图中保留证据缺口，不再无限期宽泛搜索。F仍属于W005整体路线A部分，尚未进入W005跨方向整合、方法选题或实验。


## W005-E S3.2主题四第一轮：不同粒度任务的比较对象、负对象与最终读出（2026-11-28）

来源：[E方向主题四第一轮报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/W005_E_S3_2_THEME4_MULTIGRANULAR_TASKS_AND_NODE_READOUT_R1_2026-11-28.md)。这是跨W可复用的GCL任务组织地图，不是新方法候选。

### 1. 不同粒度任务的实际比较对象

- **G-Zoom：** node-node、node-neighborhood、node-sampled-subgraph三项共同训练；只有micro使用其他真实节点负，meso/macro使用特征打乱的腐化表示。
- **MLGCL：** 原图与feature-kNN图上的node-node身份对比保留真实节点负；另有graph-graph整图摘要比较，负对象为腐化图；最终读节点编码器表示。
- **MTGCL：** 全局node-node身份任务和局部树结构node-node任务都使用真实节点负；不是池化层次或群体摘要任务。
- **LS-GCL：** 全图节点、局部中心节点、局部子图均值形成三种配对；其中一项使用其他真实节点，另两项使用其他子图摘要；公式方向和最终读出未核。
- **GL-GCL：** 公开预览描述全局node-node、局部node-node、node-subgraph、subgraph-subgraph四类任务，但负对象、损失和读出未知，不能从LS-GCL推断。
- **S3-CL：** 不同传播范围的节点表示开展结构比较，另有node-prototype语义任务；真实节点负按不同伪原型筛选，最终读取混合传播后的投影前节点表示。
- **LCN：** 同一节点的浅层和深层表示比较，其他真实节点为负；最终读取最深层节点表示。
- **HCL：** 每个池化尺度的节点与当前图摘要比较，负对象为腐化表示。
- **HPoolGCL：** 不同池化层比较保留节点与原图目标，累计舍弃的真实节点作为粗层负；没有完整传统节点实例负任务，且池化评分梯度/测试选优有边界。
- **Str-GCL：** 保留主节点身份InfoNCE和真实节点负，另有规则表示自身对比及与主表示的整体匹配；规则分支不进入最终读出，但可经共享编码器影响主表示。
- **Mazi：** 嵌套社区层次与节点表示交替更新，但使用Skip-gram negative sampling而非传统GCL node-node负，作为非GCL邻近参考。

### 2. 跨W通用的准确区分

1. **全图节点表示 ≠ 整图摘要。** 前者仍是单个节点在全图编码后的向量；后者是池化整张图得到的一个向量。
2. **采样子图摘要 ≠ 整图摘要。** G-Zoom macro是当前采样子图的摘要，不是整张原图。
3. **不同GNN层 ≠ 不同传播范围 ≠ 池化图层次 ≠ 群体层次。** 它们的表示来源、节点保留方式和比较对象不同。
4. **一个分支保留真实节点负 ≠ 整套多粒度任务都保留传统节点负。** 必须逐项列出各任务的负对象。
5. **辅助表示被丢弃 ≠ 辅助任务没有影响。** 若辅助损失通过共享编码器更新节点表示，即使测试时不读取该分支，也可能改变最终冻结节点向量；需要核对实际梯度路径。
6. **多任务联合训练 ≠ 任务天然互补。** 作者消融要检查是否同时改变编码器、图视图、增强、池化、投影头、读出和训练日程。

主题四第一轮完成，第二轮继续核对代表方法的梯度、读出和作者消融；不将多粒度任务名称直接升级为方法贡献。


## W005-E S3.2主题四第二轮：多粒度辅助任务怎样影响最终节点表示（2026-11-28）

来源：[E方向主题四第二轮报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/W005_E_S3_2_THEME4_GRADIENT_READOUT_ABLATION_R2_2026-11-28.md)。这是跨W可复用的GCL机制认识，不是新方法候选。

### 1. 辅助任务影响最终节点表示的不同路径

- **通过成员聚合回传：** G-Zoom的node-neighborhood/node-sampled-subgraph任务，以及MLGCL的graph-level mean pooling任务，都可将摘要损失传回组成摘要的节点表示，再经共享GNN更新节点编码器。G-Zoom只有micro保留真实节点负，meso/macro使用腐化表示；MLGCL的node-node任务保留真实节点负，graph-graph任务使用腐化图摘要。
- **直接比较不同层/传播范围节点：** LCN在同一编码链上比较浅层和深层节点表示，并增加输入属性—浅层节点任务；S3-CL以不同传播范围节点表示做结构对比，并以节点—原型目标直接更新混合传播节点表示；MTGCL按论文描述联合全局节点和局部树结构节点任务。
- **辅助分支不读出但仍影响主表示：** Str-GCL的规则表示最终被丢弃，但主/规则整体匹配损失两端可微，仍会更新主GNN。规则自身对比前的L2归一化会抵消正标量q_i，因此不能把它解释为q_i直接调节负样本权重。
- **池化层次改变参与对象：** HPoolGCL用原图节点目标监督粗层保留节点，并将累计舍弃节点作为粗层负；最细层损失没有传统真实节点负分母。可见代码的fitness没有进入损失，完整池化评分梯度因自定义层缺失而未核。
- **逐层摘要任务：** HCL各池化尺度的节点与当前图摘要比较，负对象为腐化表示；作者称端到端，但top-k评分梯度和最终多层读出未核。

### 2. 作者消融应怎样解释

- G-Zoom Cora联合三任务优于单项，但ogbn-arxiv去掉meso略高，不能认为每项粒度任务普遍有益。
- MLGCL节点任务＋图任务的联合消融为正，但feature-kNN视图构造也参与完整配方。
- LCN完整模型在Cora/CiteSeer/DBLP优于单项，PubMed cross-only更好，说明不同层任务增益依赖图。
- S3-CL结构与语义目标均有作者消融支持，但论文与公开main脚本不一致，不能称为代码复现。
- MTGCL去tree-view在Cora/CiteSeer下降、PubMed上升，局部树任务并非普遍增益。
- HCL多尺度/多通道在作者配方中有正面消融，但其负对象为腐化表示。
- Str-GCL整体匹配损失的作者增量较明显，规则自身损失增量较小；尚未证明手工规则比普通辅助分支更有独立价值。
- HPoolGCL作者消融与代码梯度、测试选epoch之间有边界，不能把所有作者结果直接解释为可迁移的训练机制。

### 3. 跨W通用的判断要求

1. 辅助表示不进入最终读出，不等于辅助任务没有影响；要确认损失是否经过共享编码器更新最终节点向量。
2. 多个损失共用编码器，不等于所有分支都获得有效梯度；检查detach、stop-gradient、离散选择和目标网络。
3. 任务联合消融不自动证明各任务独立贡献；核对视图、增强、编码器、池化、负池、读出和训练日程是否同时变化。
4. 作者协议中的线性评价、项目的冻结线性评价和测试隔离是不同证据层级；不可只凭“linear evaluation”认定完全符合项目要求。
5. 保留不利数据集和反例，不把多粒度任务数量、辅助loss数量或总目标下降当作研究进展。

主题四第二轮完成，下一项S3.3作者实验与Suitable历史证据整合；本轮没有提出正式方法或启动训练。


## W005-E S3.3第一轮：作者消融与Suitable历史结果的共同证据（2026-11-28）

来源：[E方向S3.3第一轮报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/W005_E_S3_3_AUTHOR_AND_SUITABLE_EVIDENCE_MAP_R1_2026-11-28.md)。本条只保留跨W可复用的项目判断，不替代E分支的详细证据报告。

### 1. 项目历史对成员/群体学习的约束

- **W001群体竞争：** 原作者GRACE H128配置下成员软关系有小幅三种子开发收益；更强纯GRACE H256配方中，成员机制低于普通GRACE和简单P保护。不能把原配方正面结果推广到强底座。
- **W001负集合：** R24简单负权在原配方三种子有+0.3210个百分点，在更强配方只有+0.0617；R25 facility覆盖不如同池质量排序/简单多样性。复杂集合组织必须超过成熟简单替代。
- **W003可信关系：** 关系条件鲁棒目标锁定测试85.3167±0.1640，匹配平均q统一鲁棒85.3429±0.1932；条件响应未建立独立收益。更改关系权重、形成梯度差异不等于改善分类。
- **W004成员辅助：** Cora成员辅助/逐对门控85.0000，相同门控的自身属性辅助84.9136，差距仅0.0864且配对方向不一致；CiteSeer成员方案70.9639低于GRACE H71.2851。成员特异性价值尚未建立。
- **experiment_phenomena：** Cora十种子上下文正目标+0.4746、10/10种子为正，但同时修改负样本库没有同等收益；CiteSeer差距较小。关系信息使用位置重要，正/负作用不对称。

### 2. 跨W通用的证据要求

1. 作者完整配方高于删减版本，不等于删减机制具有独立因果贡献；要检查是否同时改变视图、增强、编码器、负池、读出和训练日程。
2. 成员任务高于身份基线，不等于高于普通自身属性辅助或简单负样本保护。
3. 关系更准确、梯度更大、成员输入更多、群体表示更稳定，都不等于冻结节点分类更好。
4. 不同数据集出现反向消融时保留差异，不只报告有利数据集。
5. Suitable开发结果、作者论文结果、锁定测试和独立盲测要分开；续训条件数不是独立随机初始化种子数。
6. 不把作者监督微调、少样本、聚类指标或腐化负目标的结果写成符合本项目冻结节点线性分类和传统真实节点负的证据。

S3.3第一轮形成四主题证据地图；第二轮继续逐项复核消融归因与历史结果映射，不据此提前选题。


## W005-E阶段3整体综合完成：四个发展入口与跨W交叉位置（2026-11-28）

来源：[E方向阶段3整体综合报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/W005_E_STAGE3_SYNTHESIS_2026-11-28.md)。E方向S3.1–S3.4全部完成。此处只记录可供W005总协调调用的共同认识，不是正式选题。

### E方向的四个发展入口

1. **群体关系参与节点真实负样本竞争：** CAP、HomoGCL、DPCAC、GRAPE、GDCL、S3-CL等展示群体/成对关系用于正样本来源、负权、负候选或伪原型筛选。Suitable的W001局部负集中反例、R24简单负权小收益、W003条件鲁棒不优于统一鲁棒，要求其超过简单替代并保留真实节点负。
2. **节点身份区别与群体共同信息共同学习：** gCooL、S3-CL、Community-CL、Str-GCL提供节点任务与群体/辅助任务共同训练先例。W004成员辅助相对自身属性辅助仅+0.0864且CiteSeer迁移低于GRACE H，要求证明群体任务的特异性内容。
3. **成员集合内部关系与节点表示共同学习：** FOSSIL、MGDRL、GSC、STAR、NCLA、N2N等提供逐成员、成员聚合、集合匹配和成员分配向量任务。复杂匹配不普遍优于简单池化，成员任务相对节点身份的项目独立收益尚未建立。
4. **多粒度任务共同塑造冻结节点表示：** G-Zoom、MLGCL、LCN、S3-CL、MTGCL、HCL、HPoolGCL、Str-GCL提供node-neighborhood/subgraph/graph/layer/prototype等不同任务组织。需检查每项负对象、梯度路径、最终读出和跨图消融；辅助表示不读出仍可能通过共享编码器影响节点向量。

群体形成和更新是上述入口的共同关系来源/反馈机制，不强制作为独立模块。

### E与B/F的交叉位置

- **E×B：** E提供群体/成员/子图/原型等关系来源；B提供负样本适合性、困难度、候选、实际参与和集合组织。关键是群体关系如何改变真实节点负样本学习，不把群体身份直接当成语义类别或负样本可靠性。
- **E×F：** E提供节点、成员集合、群体中心、子图和多层次表示等学习对象；F提供任务职责、梯度协调、权重/日程和最终读出组织。关键是这些对象应承担什么学习要求，以及任务是否真正互补。

### 共同证据边界

1. 作者机制先例丰富，但尚无方法已在项目全部硬约束下证明独立冻结线性收益。
2. 作者完整模型优于删减版本不等于某一模块有独立因果贡献；要检查视图、增强、编码器、负池、读出和训练日程。
3. Suitable历史正面/反例必须共同保留：H/Z及上下文正目标有正面结果；W001成员关系有配置依赖；W001简单负权小收益但复杂集合未胜简单质量；W003条件鲁棒未优于统一鲁棒；W004成员辅助与自身属性辅助接近。
4. E阶段3完成后，四个入口应交W005总协调与B/F最新成果共同比较；不由E分支单独决定正式选题或训练。


## W005-F S3.1 R3：可跨方向复用的任务组织分析维度（2026-11-28）

来源：[R2全量任务—机制映射](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/W005_F_S3_1_R2_FULL_TASK_MECHANISM_MAP_2026-11-28.md)；[R3统一地图反向压力审查](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/W005_F_S3_1_R3_REVERSE_PRESSURE_AUDIT_2026-11-28.md)。

F完成84份本地方法/项目资产映射并对统一地图进行反向审查后，补充三项可供B/E及后续方法比较复用的检查维度：

1. **节点参与角色：** 分开记录当前任务的anchor、其他anchor的positive/negative key、子图/群体上下文成员、仅经消息传播影响表示的节点，以及代表anchor子集。候选集合变化、key采样、anchor子集和逐节点任务路由不是同一机制。
2. **目标来源与梯度路径：** 记录目标来自固定图关系、online表示、EMA/teacher、伪原型、assignment、corruption或其他任务输出；同时记录stop-gradient、实际接收梯度的参数及交替更新顺序。共享encoder本身不足以说明任务如何耦合。
3. **任务耦合形式：** 区分共享InfoNCE分母、独立loss共同反传、共享候选但不同目标分布、pair-logit/权重控制、逐节点任务路由、时间分配/交替，以及独立预训练后的迁移估计与后融合。

另需区分真实节点embedding负、corruption patch、错配node-subgraph、其他图summary、centroid/prototype、非边edge pair和feature-dimension对象。P/N字段不适用于所有MI、assignment、矩匹配和任务迁移目标。以上是分析维度，不是新的方法路线，也不表示所有方向均已完成覆盖。


## W005-F S3.2 R1：任务对象与关系信息作用位置的比较认识（2026-11-29）

来源：[F-S3.2 R1详细比较报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/W005_F_S3_2_R1_TASK_OBJECTS_AND_RELATION_CONTROL_COMPARISON_2026-11-29.md)。本节只吸收可跨B/E复用的分析认识，不替代F分支详细论文证据。

1. **表示来源多，不自动等于学习任务多。** 同一节点身份目标可以跨网络层、不同hop/扩散视图、不同编码器或不同模态表示执行。应检查正样本关系、真实负候选、分母和参数梯度，而不是按view/head数量数任务。LCN、MHGCL-HA、MUX-GCL、MDGCL、Sp2GCL是不同组织方式，但都可能仍以节点身份比较为核心。
2. **比较对象改变，才是不同任务的重要证据。** G-Zoom的node-node、node-neighborhood、node-subgraph是不同对象任务；DGI/MVGRL的node-global使用corruption negatives；不能仅因更大感受野就把同一节点身份任务改称global任务。
3. **群体关系作用位置至少有五类：** 过滤真实节点负候选（S3-CL）、改变已入选pair贡献（HALO/DCMSL/MUX-GCL）、增加独立node-group/prototype目标（gCooL/S3-CL/DCMSL）、逐节点切换任务（CurGL）、以centroid替代真实节点负（CGWD/IGCL-CS）。这些机制改变的候选、分母、梯度或负对象单位不同，不应统一称为community contrastive。
4. **保留真实节点负需要逐任务判断。** G-Zoom的micro保留真实节点负，而meso/macro使用corruption negatives；一个多粒度方法可以同时包含不同负对象。记录时须标明哪一项任务保留真实节点embedding负，不能把整篇论文笼统写成“所有任务使用真实节点负”。
5. **R3补充的负对象边界继续生效：** N-real、N-group、N-context（注明node-subgraph/node-global/graph-summary）、N-corrupt、N-mismatch，并保留N-edge与N-feature子类。边重建中的非边负、特征维度竞争与真实节点embedding负不可互换。

这些是任务地图和跨方向比较的共同检查点，不构成新的方法路线、正式选题或实验授权。


## W005-F S3.2 R2：训练协调、梯度路径与最终冻结读出的共同检查点（2026-11-29）

来源：[F-S3.2 R2详细比较报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/W005_F_S3_2_R2_TRAINING_COORDINATION_GRADIENT_PATH_AND_READOUT_2026-11-29.md)。本节吸收可跨B/E复用的机制认识；B分支主题四已有独立loss、共同分母、梯度路径和消融报告，具体原始证据仍留在各分支主文档。

### 1. 训练协调机制不能合并为“多任务动态调整”

1. **同一步独立loss联合反传：** 每项loss各自归一化，梯度在共享参数处相加。与多个比较项共用同一InfoNCE分母不同，后者通过softmax归一化发生耦合，不是独立loss梯度简单相加。
2. **交替参数更新：** CaliGCL交替更新节点编码器和关系判断器；FOSSIL交替更新编码器/生成器与融合门控；MUSE交替更新表示模块与融合控制器。交替的参数组、每一步实际计算的目标及stop-gradient不同，不能只按“两个阶段”归类。
3. **EMA/target参照：** MERIT的online分支接收cross-network与cross-view损失，target停止梯度并由EMA更新；S3-CL在E/M过程中使用动量表示推断原型，M-step仍联合优化结构和语义目标。target提供后续训练参照，但不自动成为最终节点读出。
4. **全局任务权重：** AutoSSL根据伪同配性代理搜索/更新loss权重；权重不是逐节点任务路由，也不是任务执行次数。其任务池不是标准节点身份负样本GCL。
5. **共享encoder梯度协调：** PARETOGNN按每个任务在共享encoder上的梯度求最小范数组合；最优权重可能为零，且其任务池含预测/重建，作为邻近机制参考。
6. **block级时间分配：** ControlG每个block只执行一个任务，按计划份额和累计执行次数选择任务；它改变任务获得的更新次数，不等于loss权重，也不能保证消除跨block干扰。
7. **独立任务训练后融合：** GraphTCM先分别训练任务表示，再测量冻结表示间的线性迁移关系并融合；它不测共享encoder梯度兼容性。

### 2. 共享encoder与最终readout之间必须追踪实际路径

- gCooL的DeCA输入detach，主要更新社区中心；community key也detach，节点编码器主要从anchor侧community contrast接收梯度。DCMSL的社区均值可微，群体损失通过均值路径回传到成员。二者的“节点+群体任务”不是同一种梯度职责。
- S3-CL的结构/语义目标共同更新online encoder，动量原型是训练参照；MERIT的target是正负key参照，最终读出仍来自online encoder。
- LCN/MUX-GCL的中间层可参与训练而不进入最终readout；是否进入readout和是否通过共享/相连参数影响最终节点表示是两个问题。
- MUSE/FOSSIL的融合表示进入节点对比目标，但融合控制器在独立阶段更新；ASP最终求和读出由各分支目标塑造，却没有直接对最终求和张量再做一次对比。
- GraphECL最终只读MLP属性分支，GNN分支提供训练参照；GraphTCM融合的是独立训练的任务表示。不能仅凭某分支出现在训练图中，就说它直接成为最终节点表示。

### 3. 作者消融与Suitable历史的解释边界

- gCooL、S3-CL等作者消融支持各自完整配方中的组合收益，但不能证明每个目标全程都直接更新同一节点表示。
- LCN作者消融在PubMed出现反向结果；MERIT作者消融差异有限；PARETOGNN节点分类相较普通加权和仅有较小平均rank变化且存在单图反例。多任务收益依赖具体任务、图和读出。
- Suitable W004成员辅助Cora 85.0000%相对自身属性辅助84.9136%仅+0.0864pp，配对方向不一致；CiteSeer成员方案70.9639%低于GRACE H 71.2851%。W003条件关系目标虽改变梯度，但与统一鲁棒方向高度相似，未建立独立分类收益。H/Z及上下文正目标仍保留其正面结果，但完整配方增益不能归因于单一任务。

这些共同检查点不意味着偏好某一种更新策略，也不构成新方法方向或实验授权。判断任务是否互补，仍需同时检查比较对象、实际负池、共享参数梯度、更新顺序、最终读出和匹配作者/项目对照。


## W005-F S3.2 R3：完整学习组织与作者/项目证据综合（2026-11-29）

来源：[F-S3.2 R3综合报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/W005_F_S3_2_R3_INTEGRATED_LEARNING_ORGANIZATION_AND_EVIDENCE_2026-11-29.md)。本节记录可跨B/E复用的共同判断；具体论文机制、代码和作者表格仍以F/B/E各自主文档为准。

### 1. 五种不同的完整学习组织

1. **同一身份任务跨表示执行：** LCN、MUX-GCL、Sp2GCL、MHGCL-HA等改变表示来源/层级，但主要比较要求仍可能是同节点身份。多view/head/layer数量不等于独立任务数量；中间表示参与训练也不代表进入最终readout。
2. **身份与群体/上下文任务联合训练：** gCooL、DCMSL、S3-CL、G-Zoom、FOSSIL、MUSE、ASP等对象不同、负对象不同、梯度路径也不同。必须分别核查群体中心是否可微、key是否detach、EMA是否停止梯度、哪些多粒度任务保留真实节点负。
3. **关系反馈改变节点比较：** S3-CL过滤负候选，HALO/DCMSL/MUX-GCL改变pair贡献，NHGMI/GTCA/NCLA/ML²-GCL增加或重权邻居正关系，CaliGCL交替估计关系，CurGL按节点切换任务。这些不是同一“关系加权”机制。
4. **多任务权重/梯度/时间协调：** AutoSSL控制全局loss权重；PARETOGNN协调共享encoder梯度；ControlG分配block执行时间；CurGL逐节点路由；DiGCL改变全局任务条件。控制单位不同，不能统称动态多任务。
5. **独立任务预训练后迁移估计与融合：** GraphTCM测量不同任务冻结表示的线性可访问性，再融合任务表示；这不是共享encoder联合梯度，也不证明梯度兼容。

### 2. 作者证据与项目历史必须共同解释

- 作者消融支持具体配方，不支持“多目标普遍互补”。gCooL的WikiCS节点/社区联合任务有作者正面消融；G-Zoom的三粒度目标在Cora有增量但负对象不同；LCN在PubMed上完整模型略低于跨层单项；PARETOGNN节点分类相对普通加权和的平均rank差距较小且存在数据集反例。
- Suitable历史保留正面与反例：W001上下文正目标在Cora十种子有+0.4746pp，单改负样本库没有相同收益；W003条件关系目标改变了梯度但未超过统一鲁棒目标；W004成员辅助与自身属性辅助Cora仅差0.0864pp，CiteSeer成员方案低于GRACE H。
- 这些结果不是否定群体、多粒度或多任务方向，而是要求每项任务证明其相对于简单替代的独立贡献，并核查该贡献是否通过实际梯度进入最终冻结节点表示。

### 3. 四个有依据的发展入口（非正式选题）

- **A：** 节点身份竞争与关系信息的协同组织；
- **B：** 节点身份任务与群体/上下文任务的梯度协作；
- **C：** 多表示来源、任务职责与最终冻结表示之间的联系；
- **D：** 多任务协调与训练过程组织。

四个入口并非互斥或同层级候选：A可与B组合，B/C均涉及训练目标如何影响最终表示，D可以组织A/B/C中的多个任务。直接满足项目全部约束的多任务证据仍不均衡，正式方向和技术路线由用户决定。

### 4. 跨B/E/F综合时继续保留的约束

1. 任务对象、任务条件、控制机制、表示来源四类单位分开记录。
2. T任务标签与N负对象标签正交；真实节点embedding、corruption、subgraph mismatch、centroid、non-edge和feature/channel negatives不能互换。
3. 候选选择、pair贡献、anchor子集、节点任务路由、时间调度、任务权重/梯度协调和关系反馈分别判断。
4. 共享encoder不等于每个loss都直接更新encoder；必须追踪detach、EMA、交替更新和optimizer实际路径。
5. 训练参照/中间表示与最终冻结readout分开；作者消融和Suitable历史结果不能跨协议直接排名。

F方向内部知识整合S3.1与S3.2已完成，下一步进入W005总协调的B/E/F交叉综合；不自动转入具体方法构思、选题或训练。


---

## W005总体整合R2：B/E/F交叉学习组织与发展入口（2026-11-29）

来源：[W005总体整合R2报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/W005_INTEGRATION_R2_CROSS_DIRECTION_LEARNING_ORGANIZATION_2026-11-29.md)。本节记录跨方向可复用认识，不替代B/E/F各自的论文主文档、完整报告及证据等级。

### 1. B/E/F是完整GCL过程中的互补观察轴

- **B负样本学习：** 追踪负对象、候选池、active参与、anchor/key角色、负表示构造、负样本刷新和多个比较要求。
- **E群体/成员与多粒度对象：** 追踪群体/成员/子图/邻域/原型的来源、形成方式及其作为关系依据或比较对象的作用。
- **F学习任务组织：** 追踪实际比较对象和优化要求、共享/独立表示、梯度/参数更新、训练日程及最终冻结readout。

它们不是三个模型模块或单向流水线。一个方法可以同时涉及三者；同一群体关系既可能筛选负候选，也可能改变pair贡献、增加群体任务或形成上下文对象，必须按实际作用位置判断。

### 2. 跨方向统一检查的七个环节

1. 输入观察与关系/对象来源；
2. 节点、anchor、key、成员和上下文角色；
3. 实际比较对象与学习要求；
4. 候选集合、active参与及负对象构造；
5. 共同分母、独立loss或多粒度任务的组合；
6. 群体/关系反馈、梯度、EMA/target、交替与时间调度；
7. 最终冻结节点表示及readout。

候选key选择、anchor子集、负表示构造、pair权重和逐节点任务路由不是同一种控制；共同分母的归一化耦合也不等于负样本之间有直接对比。

### 3. R2历史分析：四个跨方向发展入口（已撤回为当前框架）

**状态说明（2026-11-29用户最新决定）：** 以下四项仅保留为W005总体R2当时的分析记录。用户认为当时跨方向判断形成过快，已暂时撤回这四个入口作为当前研究框架、候选集合和R3任务；不得用它们限定后续研究或要求逐项排序/补强。R3应重新恢复B/E/F完整研究积累，按多轮开放研究逐步理解实际联系，允许出现其他联系或研究空间。下列内容可按需追溯，但不具当前优先级。


- **关系信息与真实节点负样本竞争：** B×E，F负责检查梯度与readout；重点判断群体/结构关系是否比简单负质量排序提供额外依据。
- **节点身份与群体/上下文任务共同学习：** E×F，B检查不同任务的负对象和真实节点负保留；重点判断新对象任务是否提供身份任务本身没有的学习要求。
- **负对象表示与多种比较要求共同组织：** B×F，E提供群体/子图对象；重点区分额外负key、混合anchor、扰动视图、corruption、子图摘要和共同分母。
- **关系反馈、任务协调与最终节点表示动态组织：** B×E×F；重点区分负样本刷新、群体更新、EMA、逐节点路由、任务权重、梯度协调和block时间调度。

四个入口不是互斥候选或模型模块清单；可自然交叉，不要求全部放入一个方法。

### 4. 项目历史证据对跨方向判断的共同约束

- W001上下文正目标在Cora十种子有+0.4746pp，单改负样本库没有同等收益：正关系和负关系的用途不对称。
- W001群体成员结果依赖完整配方；强H256配方中成员方案低于GRACE H及简单P保护：成员任务不能凭早期正面结果外推。
- W001 R24简单负权在强配方增量很小，R25复杂覆盖不及简单质量排序/多样性：复杂集合组织必须超过强简单替代。
- W003条件关系目标改变梯度但未超过匹配统一鲁棒目标：梯度变化不等于独立学习能力。
- W004成员辅助与自身属性辅助仅差0.0864pp，且CiteSeer成员方案低于GRACE H：成员特异性收益尚未建立。

这些证据不是对宽泛方向的否定，而是要求每项机制说明实际改变的对象/角色、梯度路径和最终读出，并与匹配替代比较。

**当时状态边界（W005总体R2完成时，2026-11-29早期快照）：** E与F方向内部整合已达到可汇合质量；B-S3.3作者证据与Suitable历史整合尚待完成。该段只描述R2当时使用的B证据范围，不代表当前状态。

**当前状态更新（2026-11-29）：** B已完成S3.3作者/Suitable证据整合、S3.4纯文献综合及分支质量终审；E已完成S3.1–S3.4及术语/内容终审；F已完成S3.1、S3.2及内部质量/入口成熟度审查。W005总体R2仍是阶段性跨方向整合快照，其B输入主要为S3.1/S3.2，尚未吸收B-S3.3/S3.4的完整结果。**用户最新决定：R2提出的四个跨方向发展入口暂时全部撤回为当前研究框架，保留报告作为历史分析，不据此限定R3。用户已认可开展多轮开放式总体R3，先恢复并理解B/E/F完整研究积累，逐步核查联系与证据，不急于形成分类、优先级或方法候选。** 不自动进入方法构思或实验。实时分支状态见[W005总协调STATE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/STATE.md)。


---

## W005-B S3.3：作者证据与Suitable历史实验交叉整合（2026-11-29）

来源：[B-S3.3固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/W005_B_S3_3_AUTHOR_AND_SUITABLE_EVIDENCE_MAP_2026-11-29.md)。本节记录跨方向可复用的项目证据与判断边界；具体论文公式、作者代码和表格仍以B/E/F单篇主文档为准。

### 1. 作者证据的共同判断

- **关系证据与节点角色：** Node Similarity、ProGCL、AUGCL、AdaS、GRAPE、IFL、CaliGCL、NML-GCL、UGCL、PNS等使用的关系依据及其作用位置不同。可靠性、困难程度、不确定性、相似度和负度量不是同一分数，也不是真实类别概率。
- **候选与实际参与：** PNS、NegAmplify、AdNGCL、E2Neg等作者结果支持各自配方，但候选池容量、active负集合、anchor集合、key集合、累计曝光和共同分母需要分别分析。PNS Table3支持其特定DPP/加权配方；NegAmplify在Cora全池随机87.53高于CSS87.43，说明难度课程并非跨图普遍优于随机。
- **负表示构造：** ProGCL-mix、M-Mix、ID-MixGCL的作者机制分别是额外负key、混合anchor、混合anchor并改变身份正关系；它们不能统一称为负样本生成。扰动视图、corruption、图摘要和centroid也不能替代真实节点embedding负。
- **多目标组织：** gCooL、GraphECL、LCN、SUGRL、C2F、NCLA、FOSSIL、S3-CL等有不同程度作者消融，但作者删项只支持对应论文配方；不能推出多目标普遍互补、所有loss都更新同一encoder或全部目标进入最终readout。

### 2. Suitable历史证据的共同约束

- **negative_effects：** 逐负项方向权重未优于baseline；原图H直接参照的正向结果伴随全局均值能量变化，不能归因于负关系。
- **negative_updates：** 图平滑负向梯度没有带来分类增益；均值/范数控制更好，且没有稳定的同类负选择性。
- **negative-routing：** 对原H top-16候选同时mask在单seed设置下最好，但encoder/projector分池没有显示独立优势，候选也未被证明是真实假负。
- **W001 R24/R25：** R24原H128三seed有+0.3210pp，强H256只有+0.0617pp；R25复杂facility/DPP未稳定超过质量排序/简单去重复。
- **W001群体竞争：** 强H256成员方案低于GRACE H和简单P保护，群体关系收益依赖完整配方。
- **W003：** Cora十seed上下文正目标+0.4746pp且10/10为正；只改负样本库没有同等收益，正负用途不对称。
- **W004：** 共同特征负权可降低事后已知同类负压力，但V11冻结分类下降；在线先验刷新没有稳定超过固定方案，成员特异性收益尚未建立。
- **POT邻近诊断：** 整体冻结分类有正面结果，但其作用不是改变负候选/负对象；compactness代码分数也不能作为节点负样本效用真值。

### 3. 跨B/E/F继续保留的解释边界

1. 关系来源不等于语义真值；群体/结构关系不自动决定正负角色。
2. 负候选、active集合、anchor/key、pair权重、负表示和损失分母是不同环节。
3. 多个负项通过共同分母归一化耦合，不等于负样本之间存在直接对比损失。
4. 多loss和共享encoder不等于任务互补；必须追踪detach、EMA、交替更新、optimizer和最终readout。
5. 十个分类划分不是十个独立预训练seed；历史test-guided开发不称为盲测；不同训练预算/readout不跨协议排名。
6. 项目某个变体失败只削弱该具体实现/归因，不等于宽泛负样本学习、群体关系或多任务研究被证伪。

**状态边界：** B-S3.3完成。B-S3.4已在B分支另行完成纯文献整体知识综合，固定报告为[W005_B_STAGE3_SYNTHESIS_2026-11-29.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/W005_B_STAGE3_SYNTHESIS_2026-11-29.md)。该综合不使用项目实验，不输出发展入口或方法候选；本节仍只记录S3.3项目证据，不将其项目实验内容带入S3.4。该B-S3.4报告形成时，用户尚未决定是否开展W005总体R3；用户已于2026-11-29随后认可多轮开放式R3，当前接续见[W005总协调STATE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/STATE.md)。


---

## W005 R03首轮地图质量修订：B/E/F跨方向可复用机制区分（2026-11-30）

来源：[W005 R03首轮地图（质量修订版）](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/w005-bef-cross-direction-problem-solution-map-2026-11-30.md)。本节取代此前首轮五类问题观察的概括；不构成固定问题分类、研究方向或方法模块。

### 1. 关系依据与节点比较角色

- 困难程度、相似度、负样本可靠性、不确定性和群体/结构关系不是同一量。
- 关系可以改变负项权重、active候选、正负角色，或增加节点—群体比较任务；这些作用不能统一称为假负识别或负样本加权。
- ProGCL、AUGCL、PHASES、GRAPE在相近负样本困难中采用不同解决方式，但不构成已确认的直接算法继承链。
- HomoGCL、DPCAC、S3-CL分别使用在线聚类、双视图聚类和动态原型；它们对正负角色、候选过滤及群体任务的作用不同。
- CSGCL使用固定社区强度影响图观察和节点竞争，不是节点—社区比较；DCMSL进一步区分社区强度与成员重要性，并增加群体池化比较。两者是作者提出的问题递进，不应写成代码直接继承。

### 2. 候选、active参与、anchor范围和消息来源

- 负候选集合、当前active负集合、直接计算损失的anchor集合、消息来源节点和跨轮次累计曝光是不同对象。
- PNS的DPP发生在负集合选择阶段；NegAmplify的难度组仍共同进入同一InfoNCE分母；AdNGCL v2还改变候选身份与active刷新；E2Neg改变直接承担损失的节点范围及训练图。
- 标准InfoNCE中的多个负项通过共同分母归一化相互影响，但不因此包含负样本—负样本直接比较项。
- 集合内部多样性、难度覆盖、跨轮次身份刷新、渐进屏蔽和anchor子集选择不能统一称为负样本多样性。

### 3. 比较对象和学习要求

- 同一节点跨层/跨来源身份比较（LCN、MUX-GCL）不自动形成独立语义任务。
- 节点—群体中心/原型（gCooL、S3-CL）、群体池化特征比较（DCMSL）、成员分配向量比较（Community-CL）、节点—邻域/子图（G-Zoom、FOSSIL）和跨模型邻域比较（GraphECL）是不同比较对象。
- G-Zoom只有micro任务明确保留传统真实节点负样本；meso/macro使用corruption negatives。GSC主要是子图级比较；FOSSIL在子图任务之外加入节点InfoNCE，但其节点负池受采样成员范围限制。
- Community-CL主要是社区检测邻近方法，使用真实类别数确定社区头维度；不能当作本项目直接合规节点GCL方法。

### 4. 多种比较要求与训练协调

- 同一分母中的多种比较项、同一负集合承担多个参照要求、独立loss共同训练和独立任务训练后融合，是不同组织方式。
- SUGRL的多参照距离要求不等于多个独立语义任务；C2F的粗/细目标共享候选矩阵，但作者稿公式方向存在歧义。
- gCooL、DCMSL、S3-CL、G-Zoom、FOSSIL均有不同任务对象和梯度路径；不能仅凭loss数量或共享encoder判断任务互补。
- AutoSSL、PARETOGNN、ControlG、CurGL、GraphTCM的控制单位分别涉及全局权重、共享梯度、训练时间、逐节点路由和训练后融合，不能统一称为动态多任务。

### 5. 方法发展关系与历史证据

- GSC→FOSSIL为明确方法发展关系；CSGCL→DCMSL为作者提出的问题递进；SUGRL→SIGNA为围绕固定邻居角色的作者问题递进，但不是multiplet loss直接继承。
- 仅有引用关系（如PHASES与SIGNA）不能证明直接算法扩展；主题相近的方法应保留并行发展或关系未确认标签。
- W001群体竞争和W004成员辅助要求群体/成员任务相对于自身属性和简单替代证明独立价值。
- W001 R24/R25约束已测试的负权和集合选择方式；不否定所有负样本学习。
- W003条件关系目标改变梯度但未超过匹配统一鲁棒目标；梯度变化不等于独立分类能力。
- W001上下文正目标的正向结果提醒正向关系与负向集合的作用可能不对称。
- W002参照式编码是用户不感兴趣而暂停的具体路线，不是学术方向被实验否定。

梯度路径、参数更新、训练日程和最终冻结读出是以上问题族共同的核查标准，不应另列为一个固定研究问题。所有历史实验必须按代码版本、配置、种子、评价划分、读出和测试集使用边界解释；代码静态检查不等于复现，具体实现失败不自动否定宽泛问题。

本节不确定新方法、正式选题或实验计划。后续如有跨W复用认识，应修订对应条目而不是重复追加同义结论。


---

## W005 R03第一组深入比较：关系证据与节点学习角色（2026-11-30）

来源：[W005 R03第一组深入比较报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/w005-bef-comparison-01-relation-evidence-and-node-learning-roles-2026-11-30.md)。本节同步可跨W复用的机制认识；单篇公式、代码和作者实验细节以B/E方法文档及原始来源为准。

### 1. 关系依据不等于实际学习角色

- ProGCL使用相似度分布后验估计候选符合潜在真实负分布的程度，并结合相似度调整负项；AUGCL使用当前节点条件下的亲和边界不确定性；PHASES直接按当前困难程度排序并逐步屏蔽；GRAPE用自表达关系决定mask或增加正向质量。
- HomoGCL使用图邻接和在线聚类关系组织邻居正项及负候选；DPCAC使用两个增强视图的聚类成员一致性调整负权并增加节点—社区任务；S3-CL使用动态原型筛选真实节点负候选并增加节点—原型任务。
- 困难程度、相似度分布后验、边界不确定性、自表达系数、图邻接、聚类成员和原型归属表达不同含义，不是可互换分数，也不是真实类别概率。

### 2. 关系信息的用途至少有五种不同方式

- **软降权：** ProGCL、AUGCL、DPCAC。候选仍在负向比较中，但分母中的贡献改变。
- **移除负项/筛选候选：** PHASES、GRAPE-mask、HomoGCL图邻居排除、S3-CL跨原型负候选筛选。被移除不等于自动转正。
- **增加正向关系：** GRAPE-pos、HomoGCL邻居正项。它与减弱负项不是同一操作。
- **增加群体/原型比较任务：** DPCAC、S3-CL；gCooL作为边界案例保留原节点负样本并另加节点—社区任务。
- **同一关系用于多个位置：** 某些方法同时改变负候选和群体任务，必须分别核查各目标的对象和梯度路径。

### 3. 关系更新时间和梯度路径会改变完整方法

- 指定轮次拟合后沿用（ProGCL）、估计器训练一次后复用（AUGCL）、每轮按当前表示重排/聚类（PHASES/HomoGCL/DPCAC）、周期性关系更新（GRAPE）、E/M交替原型推断（S3-CL）不是同一种动态关系学习。
- 关系分配可以停止梯度、通过软分配回传、由独立估计器产生，或通过EMA/交替更新；不能只看关系是否动态就判断反馈强弱。
- PHASES屏蔽负项会改变剩余负项与正项的相对梯度，不等于单纯减少负向压力。
- 群体中心/原型作为比较对象，不等于群体成员全部成为节点正样本；节点—群体任务也不必改变原有节点负池。

### 4. 作者证据与项目历史边界

- ProGCL完整mix增益不能全部归因于weight；AUGCL节点GCA作者结果为正，但官方仓库未提供对应节点实现；PHASES当前机制和数值依据预印本，正式版未完整核；GRAPE论文与公开代码有实质差异。
- HomoGCL作者完整配方有正面结果，但不能单独归因saliency；DPCAC全文和完整消融未取得，且公开配置K与真实类别数相同、评价存在测试驱动选择；S3-CL论文消融支持结构/语义任务，但公开main代码不是论文完整实现。
- W001局部群体竞争在强配方中损害冻结分类，局部负节点事后同类比例明显高于全局负池；只约束该局部竞争实现，不否定群体学习。
- W003关系条件目标改变梯度，但未超过匹配统一鲁棒目标；W004负权和成员辅助未建立稳定独立分类价值。
- 关系分数、群体纯度、梯度变化和冻结分类收益必须分别评价；具体实现失败不自动否定宽泛研究问题。

本节不确定新方法或研究方向。后续跨W工作应直接复用这些机制边界，不重复把“关系估计”“负样本处理”“群体任务”混为同一模块。


---

## W005 R03第二组深入比较：群体、成员与局部上下文对象（2026-11-30）

来源：[W005 R03第二组深入比较报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/w005-bef-comparison-02-group-member-objects-and-node-representation-2026-11-30.md)。本节同步可跨W复用的对象区分和历史证据；单篇机制与作者数值以各方法文档和原始来源为准。

### 1. 群体/成员/上下文对象不是同一种比较对象

- **节点—群体代表/原型：** gCooL、S3-CL、DPCAC。节点除身份比较外，与所属社区中心或原型比较。S3-CL的原型还筛选真实节点负候选；gCooL保留原节点负池并另加节点—社区任务；DPCAC同时调整负项和增加节点—社区任务。
- **群体—群体特征：** DCMSL。先将同一固定社区的成员节点表示池化，再比较两个视图中的群体均值。均值可微，梯度回传成员；其公开配置delta<1，降低异社区负项而非同社区负项。
- **群体成员分配模式：** Community-CL。比较群体分配向量，不是成员特征均值；其社区检测任务使用真实类别数，不是项目直接底座。
- **节点—邻域/子图摘要：** N2N、G-Zoom。N2N先聚合邻居再与节点比较；G-Zoom将节点—邻域和节点—采样子图作为不同任务。G-Zoom只有Micro保留真实节点负，Meso/Macro使用腐化负样本。
- **逐成员比较：** NCLA。多个邻居分别参与正向质量，再共同形成目标；它改变了原有节点正负关系，不等于额外加一个群体中心。
- **子图成员/内部结构匹配：** GSC、FOSSIL。GSC直接比较子图对象，不含传统节点级负样本；FOSSIL恢复节点InfoNCE并加入子图匹配，但公开v2节点负池受采样子图成员范围限制。

### 2. 成员信息的组织方式决定保留什么差异

- **先聚合再比较：** N2N、G-Zoom、DCMSL。成员先形成邻域/群体表示，计算简洁，但均值或池化可能隐藏成员差异。
- **逐个比较再组合：** NCLA。保留每个成员的相似度贡献，但邻居正向角色改变节点原有负向比较。
- **通过中心/原型比较：** gCooL、S3-CL、DPCAC。将成员压缩为群体参照；原型/社区质量和成员分配会影响节点目标。
- **保留内部结构进行集合匹配：** GSC、FOSSIL。保留成员关系，不等于简单池化；复杂匹配不自动优于简单池化。

### 3. 共享参数、梯度和读出是区分方法的必要依据

- gCooL的社区分配和社区key存在detach路径；不能写成完全可微的成员反馈。
- S3-CL通过E/M原型推断和共享encoder的结构/语义目标共同更新；论文与公开main代码不等价。
- DPCAC公开实现的社区中心/分配有停止梯度路径，社区损失早期衰减，但群体关系继续影响节点负项。
- DCMSL群体均值可向成员回传，节点和群体目标共享投影表示；固定社区关系组织两个任务。
- FOSSIL分步更新编码器/生成器与融合门控，门控不直接接收节点对比梯度；最终读出是原图融合节点表示。
- G-Zoom三任务共同更新共享GNN，但负样本来源不同；最终表示融合两个图观察的节点表示。
- 最终群体中心、原型、社区分配、子图匹配通常不直接进入冻结分类读出，而是通过共享节点编码器影响最终表示。

### 4. 逐节点样本选择、逐节点任务分配与全局协调

- **NHGMI**为每个节点按相似度分别选择正负候选，改变的是当前节点的样本集合；它不是逐节点任务分配。公开实现缺少完整相似度外部模块，且面向异构图。
- **CurGL**按节点当前伪簇分配熵，将不同节点分配到实例判别或聚类任务；进入聚类任务的节点不再使用原节点身份目标中的其他真实节点负样本。它改变的是任务类型，不只是负样本数量，且其聚类任务不符合项目保留传统节点负样本的直接要求。
- **AutoSSL**依据全图代理指标调整任务全局权重，不是逐节点选择任务；其任务池不是完整节点身份负GCL。
- **GraphTCM**先独立训练任务，再估计任务间迁移并融合固定表示，不是共享编码器的联合多任务训练。
- 因此，逐节点候选集合、逐节点任务类型、全图任务权重和独立训练后表示组合是不同控制单位。不能将它们统一称为动态多任务或逐节点自适应。

### 5. 作者证据与Suitable历史边界

- gCooL、S3-CL、G-Zoom有特定作者配方的联合任务消融；不能推广为群体任务普遍有效。
- FOSSIL同配图结果两优两劣，复杂FGWD匹配未显示普遍优于简单池化，且缺少同架构node-only关键对照。
- DPCAC完整论文/消融未取得，公开K与真实类别数相同并有测试驱动评价；DCMSL未取得完整论文数值消融，公开增强代码有索引疑点和评价风险。
- W004成员辅助相对自身属性辅助Cora仅差0.0864pp，CiteSeer有反例；不能把一般辅助任务收益归因于成员特异性。
- W001局部群体竞争强配方退化，局部负节点事后同类比例高于全局负池；只约束该局部竞争实现，不否定节点—群体或群体—群体任务。
- W003关系条件目标改变梯度但未超过统一鲁棒目标；梯度变化不等于冻结分类价值。

### 5. 跨W可复用的判断

额外比较对象的价值不在于“模型多看了一个群体/子图”，而在于它是否提出了节点身份任务之外、且能通过共享参数影响最终节点表示的有用学习要求。当前文献研究应先理解已有作者消融和Suitable中已经完成的相关对照，不把另行设计“最强替代”作为研究机会筛选门槛；若进入具体方法和实验，再按方法实际机制确定必要对照。不要把群体纯度、原型稳定性、成员相似度或中间loss变化直接等同于冻结分类收益。

本节不提出新方法或正式选题。后续应整体判断两组比较是否已足够支撑少量研究机会评估，避免机械增加第三个专题。


---

## W005 R03第三组深入比较：负集合组织与多种比较要求（2026-11-30）

来源：[W005 R03第三组深入比较报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/w005-bef-comparison-03-negative-set-and-multiple-comparison-organization-2026-11-30.md)。本节同步可跨W复用的机制区分和历史证据；单篇方法公式、代码及作者数值以B/E/F方法文档和原始来源为准。

### 1. 负候选、active参与和直接训练节点范围不同

- **PNS：** 先关系过滤，再对一个节点的剩余负候选集合做DPP选择，最后加权进入节点损失。DPP位于集合选择阶段，标准损失没有显式负样本—负样本比较项；作者稿距离式和合法核构造仍有疑点。
- **NegAmplify：** 按当前节点条件下的相似度将负候选分成Easy/Medium/Hard，再抽取不同难度组共同进入同一个InfoNCE分母。难度组不是独立任务。
- **AdNGCL v2：** 固定每节点候选容量，将候选难度分组，再由全图共享组利用率控制active数量；另有候选重评、RCR替换和组内身份刷新。HANS响应是全图平均调度信号，不是逐节点动态预算，也不等于真实语义可靠性。
- **E2Neg：** 改变直接产生损失的节点集合，并构造中心节点周围的训练子图；非中心节点主要提供消息传递，不只是每个节点减少负key数量。

候选池、当前active负集合、anchor/损失节点集合、消息来源节点和跨轮次累计身份必须分别记录。

### 2. 多个负项共同分母不等于负样本之间直接比较

- 普通InfoNCE中多个负项通过共同归一化相互影响，但没有显式负样本—负样本相似度项。
- NegAmplify的多个难度组仍进入一个分母；AdNGCL v2的难度组控制active数量；PNS的DPP作用在进入损失之前。
- 负样本数量增加不意味着所有旧负项梯度同步增强；分母变化会重新分配正负项的相对梯度。
- 复杂集合多样性、难度覆盖和跨轮次身份刷新是不同学习行为，不能统一称为负样本多样性。

### 3. 多种比较要求有不同组织方式

- **GraphECL：** 不同表示来源的邻域比较进入一个广义目标，两个编码器共同更新，最终只读取MLP属性分支；不是两个独立loss简单相加。
- **SUGRL：** 同一负集合在多个距离参照/上下界要求下共同训练；不是多个独立负样本池，也不是标准双视图InfoNCE。
- **C2F：** 同一候选矩阵承担粗粒度和细粒度关系目标；作者稿Eq.12方向存在歧义，不能补写未经核实的梯度。
- **LCN/MUX-GCL：** 多层表示参与比较，但核心仍是同一节点身份关系跨层组织，不自动形成多个独立语义任务。

多个loss、多个表示来源、多个负样本组和多个关系目标不是同一概念。

### 4. 作者证据与Suitable历史边界

- PNS、NegAmplify、AdNGCL v2分别有作者结果，但选择目标、active参与和跨轮次更新机制不同；不能跨论文数值排名。
- E2Neg改变训练节点范围，论文与公开代码存在谱选择/增强实现差异；不能把代码当作忠实复现。
- GraphECL、SUGRL、C2F的多比较组织有作者实验支持，但各自任务和候选对象不同；C2F目标公式方向仍有疑点。
- W001 R25复杂集合选择在五个编码器种子下没有稳定超过随机、质量排序或简单去重复；不否定所有负集合研究，只约束已测算子和归因。
- W001 R24的小幅增量没有稳定证明关系组织超过严格置换控制；W003条件关系目标改变梯度但未超过匹配统一鲁棒目标。
- 关系分数、集合多样性、active数量、梯度变化和冻结分类收益必须分别评价。

本节不确定新方法或正式研究方向。后续应整体评估三组深入比较，判断是否存在少量值得发展的研究问题，避免机械追加专题。


---

## W005 R03三组深入比较整体评估：研究问题核验的共同框架（2026-11-30）

来源：[W005 R03三组比较整体评估与研究机会初筛](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/w005-bef-three-comparisons-integrated-assessment-and-opportunity-screening-2026-11-30.md)。本节同步跨W可复用的研究组织认识，不把暂定问题观察登记为正式选题或创新结论。

### 1. 完整GCL方法的共同分析过程

理解不同方法时，应沿着以下相互关联的环节检查：
1. **关系依据：** 根据什么信息判断节点之间的关系；
2. **学习角色：** 关系如何改变负向作用、正向作用或群体/上下文比较职责；
3. **实际参与：** 哪些候选、哪些节点、在什么训练阶段参与；
4. **比较目标：** 多个对象进入同一分母、承担多个关系要求，还是形成独立任务；
5. **参数更新：** 共享参数、停止梯度、EMA、交替更新和训练日程如何组织；
6. **最终节点表示：** 哪些训练信号真正进入冻结读出。

这是比较完整GCL方法的分析过程，不是要求未来方法包含的六个模块，也不是一个新的研究问题。

### 2. 三组比较揭示的不同问题领域

- **关系证据与节点学习角色：** 关系依据、负项权重/屏蔽、正向关系、负候选筛选和群体任务不是同一操作。
- **群体/成员/上下文对象：** 群体代表、群体特征均值、成员分配向量、邻域摘要和子图内部结构是不同比较对象；成员聚合、逐成员比较、原型参照和集合匹配保留的信息不同。
- **负集合与多比较要求：** 候选过滤、active参与、难度覆盖、跨轮次身份刷新、训练节点范围、共同分母、多参照目标和独立任务是不同训练组织。

三者存在真实交叉，但不能把它们强行合并为一个“关系感知多任务对比学习”模块。

### 3. 三个待核验研究领域（非正式选题）

- **A：关系证据与节点负向学习角色协调。** 需确认是否存在现有关系依据和处理方式未解决的具体困难；历史W001/W003显示关系/条件权重不能自动带来分类收益。
- **B：群体/成员对象的独立学习要求。** 需证明相对于自身属性辅助、普通邻域聚合和简单池化的独立价值；W004成员辅助与自身属性辅助接近，W001局部群体竞争有害。
- **C：多负对象与多比较要求的组织。** 需确认候选/active/任务之间是否存在具体未解决困难；W001 R25复杂集合选择没有稳定超过随机和简单替代。

### 4. 研究机会核验的基本要求

- 不以论文数量或机制形式差异作为创新依据；
- 对每个具体困难找到最接近已有方法，明确它已经解决了什么；
- 将W001—W004历史正面线索、失败实现和简单替代同时纳入判断；
- 检查真实同配属性图、无标签/无真实类别数、传统节点级真实负样本及冻结线性评价的项目适配；
- 只有当具体困难真实存在、已有解决方式仍有可验证不足、且新增学习行为有机会改善最终节点表示时，才保留为研究问题候选；
- 允许A/B/C全部撤回，不为形成学位论文选题而制造空白。

当前不确定正式选题、方法或实验。后续研究应从问题核验进入，而不是机械增加论文专题。


---

## W005 A方向补充核查：NML-GCL与可学习负度量（2026-11-30）

来源：[A方向补充核查报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/w005-a-negative-role-followup-nml-gcl-and-learned-metric-2026-11-30.md)、[NML-GCL单篇文档](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/NML_GCL.md)。

- **Node Similarity（KDD2024）**使用原始属性余弦和PPR结构关系构造节点对关系，再分别形成正向与负向权重；两类权重独立归一，并非互补概率。关系在训练前形成并固定。正式版与预印本差异仍待核，机制及作者代码边界见B单篇资产。
- NML-GCL（IJCAI2025）使用可学习负度量网络，为每个节点形成行归一化负权，并与GCN编码器交替更新。它保留其他真实节点负候选，并把同一节点跨视图正对也纳入潜在负候选。
- 因此，“外部关系依据同时改变正负角色”已有Node Similarity直接先例；“关系估计与编码器共同更新”以及“根据当前节点状态学习负样本作用”已有NML-GCL等直接先例，不能再作为宽泛研究空白。
- 论文Theorem 2以互信息最优编码器为前提；负度量权重是自监督学习的相对分配，不是校准的假负概率。
- 固定作者代码（mitsuha0258/NML-GCL，提交32b6013）实际使用共享MLP映射后的余弦度量，而非论文pairwise MLP写法；编码器更新时负权矩阵仍可通过输入回传梯度；固定脚本一个预训练seed，10次repeat属于下游评价。静态检查未运行。
- A的宽泛关系—负向角色线索当前不作为优先研究机会；这不等于负样本学习方向整体饱和。若未来从具体论文中出现更窄且有依据的问题，再重新评估。
- 研究机会筛选不要求先设计或寻找“最强替代”。当前先理解已有完整方法和证据；新对照属于具体方法/实验阶段的工作。



---

## W005 R04：群体比较任务的节点参与方式与节点身份对比（2026-11-30）

来源：[W005 R04比较报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/w005-group-task-participation-and-node-identity-contrast-2026-11-30.md)。本节同步跨W可复用的任务组织区分，不将暂定问题提升为创新结论。

### 1. 五种不同的训练组织机制

- **逐节点样本选择（NHGMI）：** 每个节点使用不同的正负候选集合，但仍执行同一种对比任务；它不是任务路由。
- **节点对关系调整（HomoGCL、DPCAC、HSAN、HALO）：** 根据邻接、群体成员、伪簇或跨视图分配关系，改变具体节点对的正负作用或权重；这不等于决定某个节点是否执行独立群体任务。
- **额外群体/原型任务（gCooL、S3-CL、DPCAC）：** 保留节点身份比较，同时增加节点—社区或节点—原型比较；这些代表方法通常让所有节点参与该任务。**Input-aware and Cluster-aware Regularization（ECML-PKDD 2023）**进一步使用节点级Normalized Silhouette Coefficient调整群体成员的正向贡献，说明群体任务内的节点级贡献加权已有直接先例。
- **逐节点任务分配（CurGL）：** 根据节点当前聚类熵，将节点分配到身份判别或聚类判别任务；进入聚类任务的节点不再使用原节点身份目标中的其他真实节点负样本。
- **全局任务组织（AutoSSL、PARETOGNN、ControlG、GraphTCM）：** 分别改变任务权重、共享梯度、训练时间或训练后表示组合，不是逐节点群体任务路由。

### 2. 代表方法之间的实质差异

- **gCooL：** 节点身份对比和节点—社区比较共同训练；群体形成/利用的权重按全局训练过程变化，所有节点都参与两类任务。
- **S3-CL：** 真实节点负样本按不同伪原型关系筛选，同时增加节点—原型语义比较；论文通过DPMM推断原型数，公开main代码则固定KMeans，不能混为同一实现。
- **DPCAC：** 双视图群体关系改变节点对负权，并增加节点—社区任务；社区任务全体参与且按全局训练阶段衰减，负权关系持续更新。
- **CurGL：** 按节点聚类熵改变任务类型，但进入聚类任务的节点不再使用原节点身份目标中的其他真实节点负样本。
- **HALO（IJAR2026）：** 群体分配差异改变节点对在节点级对比中的贡献，同时保留真实节点负样本，并使用交换式群体分配一致性目标；它不是逐节点任务路由，且公开代码的聚类数按数据集类别设置、评价为聚类。
- **MSCH（ASOC2026，部分证据）：** 可访问材料显示先启用graph-to-node、再加入node-to-node和聚类任务，属于全局训练阶段的任务启用变化；完整负样本池、K来源和冻结线性读出尚未核实。
- **RGC、DCGL：** 提供聚类指导、簇中心比较或K选择等相邻任务组织，但不等同于本项目保留传统节点负样本的节点级GCL。RGC保留真实节点InfoNCE并增加聚类指导；DCGL以簇中心为比较对象并含自编码器重建。

### 3. 群体关系不同不等于群体任务参与不同

- gCooL的软成员分配影响群体形成；公开代码在社区比较时按硬成员归属选择社区表示，节点身份任务与节点—社区任务仍对全部节点执行。
- S3-CL的DPMM原型归属影响真实节点负候选和节点—原型参照，但论文语义任务没有按节点熵筛除部分节点。
- DPCAC的双视图群体分配改变节点对负权，节点—社区任务仍对全体节点执行并按全局日程衰减。
- HALO的群体分配差异改变节点对贡献，但节点级对比和群体分配一致性目标仍对全体节点执行。
- CurGL才直接按节点聚类熵改变任务类型，但它改变任务类型的同时，也改变了节点是否使用其他真实节点作为负样本。

因此必须区分：**节点的群体关系值不同、节点对比较贡献不同、节点是否参与独立群体任务不同。** 前两种机制不自动解决第三个问题。

### 4. 群体任务怎样影响最终节点表示

| 方法 | 群体相关目标的梯度路径 | 群体中心/分配的作用 | 最终节点表示 |
|---|---|---|---|
| gCooL | 节点—社区比较通过节点侧表示更新共享GCN；社区形成目标更新群体中心 | 公开代码的成员分配输入detach；社区比较使用detach后的社区表示 | 原图GCN投影前表示 |
| S3-CL | 节点—原型语义目标与结构节点对比共同更新共享编码器 | DPMM原型是训练参照，不是最终分类输出 | 多传播尺度混合输入经共享编码器得到的节点表示 |
| DPCAC | 节点—社区目标通过节点侧表示更新共享GCN，但按全局日程早期衰减；节点负权关系持续影响节点对比 | 公开实现社区中心停止梯度 | 原图GCN投影前表示 |
| CurGL | 当前被分配的身份任务或聚类任务更新同一GCN；不同节点当前梯度来源不同 | 聚类中心作为比较参照；聚类任务节点不再使用其他真实节点负样本 | 聚类评价，没有本项目冻结线性读出 |
| HALO | 群体分配关系改变节点对比权重；交换式分配一致性目标通过共享编码器更新 | 群体分配由共享编码器和聚类头产生 | 聚类表示/分配结果，没有本项目冻结线性读出 |

群体中心或原型没有进入最终读出，并不意味着群体任务没有影响节点表示；只要节点侧梯度经过共享编码器，群体任务就可能改变最终节点表示。反过来，训练中出现独立群体损失，也不代表它会以同样方式作用于每个节点。需要区分节点侧梯度、中心侧梯度、分配更新、全局日程和最终读出。

### 5. 与Suitable历史结果的联系

- W001 R21的局部群体竞争实现损害冻结分类，替换为全图随机竞争对象后结果恢复接近多正学习；这约束局部群体负竞争，不否定群体辅助任务。
- W004成员辅助相对自身属性辅助Cora仅有0.0864个百分点平均差异，CiteSeer存在反例；不能假定群体/成员任务提供独立信息。
- W003条件关系目标改变梯度但未超过统一鲁棒目标；梯度/权重变化不等于节点表示收益。

### 6. 当前待理解问题

群体/原型比较是否需要按节点的关系状态采用不同参与方式，同时持续保留所有节点的身份对比和真实节点负样本？

该问题尚未确认为研究空白。当前证据表明，现有代表方法要么让全部节点参与群体任务，要么像CurGL那样按节点路由但使部分节点退出真实节点负样本；HALO等则改变节点对贡献而非独立群体任务参与。下一步应检查现有软成员分配是否已隐式实现节点级参与差异，以及群体任务的梯度如何影响最终冻结节点表示。不直接构造置信度门控或完整方法。


---

## W005补充：Input-aware and Cluster-aware Regularization中的节点级群体贡献加权（2026-11-30）

来源：[W005方法核查](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/W005_METHOD_INPUT_AWARE_CLUSTER_AWARE_REGULARIZATION_2023.md)。

- ECML-PKDD 2023论文的Cluster-GLMIMax以群体中心为比较中心，群体成员为正向对象、其他真实节点为负向对象；每个成员的正向对比项乘以自身Normalized Silhouette Coefficient。
- 该方法同时使用Graph-IOMIMax（节点表示与输入属性/谱结构表示对比）和Graph-Cut局部节点比较，三个目标共同训练共享SGC编码器；最终冻结节点表示后训练Logistic Regression。
- 它直接覆盖“根据节点群体置信度调整群体成员贡献，同时保留真实节点负向比较”的宽泛思路。它不是任务路由：低置信节点仍在群体任务分母及其他群体的负向候选中。
- 论文公式只对正向成员项加权，其他节点仍保留在比较分母；节点自己的Silhouette系数没有统一重加权其作为其他群体负向候选的作用。该不对称是公式事实，不代表已证明的性能缺陷。
- Table 5中去掉Cluster-GLMIMax与完整方法差异较小，且未单独消融Silhouette权重；不能将作者整体节点分类结果归因于该权重机制。K-means的K来源、作者代码和独立附录尚未核，项目适配边界需保留。
- R04原先的宽泛节点级群体任务参与问题不再作为研究空白。下一步只定向比较节点群体置信度在正向成员、其他群体负向候选和节点身份负向作用中的分工，并检查S3-CL、DPCAC、HALO及ProGCL、NML-GCL、Node Similarity等已有方法是否覆盖。该问题尚未确认为研究机会，不提出新方法。


---

## W005 R05：群体置信度在正向成员与负向候选中的作用（2026-11-30）

来源：[W005 R05比较报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/w005-group-confidence-positive-negative-role-comparison-2026-11-30.md)。本节同步跨W可复用的角色区分，不提出新方法或正式研究方向。

### 1. 节点在群体相关学习中的三种角色

- **所属群体正向成员：** 节点作为群体成员，被拉向所属群体中心或群体表示；
- **其他群体负向候选：** 节点作为其他群体中心的负向比较对象；
- **节点身份任务负向对象：** 节点作为其他节点的真实负样本。

这三种角色可以由同一关系信息共同组织，也可以分别控制；不能把群体成员置信度直接等同于真实负样本可靠性。

### 2. 已有方法覆盖的角色组织

- **Input-aware and Cluster-aware Regularization（ECML-PKDD 2023）：** 节点级Silhouette系数调整群体成员正向项；其他真实节点仍在群体比较分母中，且继续作为其他群体负向候选。
- **HomoGCL：** 软成员saliency调整邻居正向贡献，但图邻居无论saliency高低都从节点负样本池排除。
- **S3-CL：** DPMM原型分配既提供节点—原型正向参照，也筛选节点级真实负候选；它使用硬成员分配，不是逐节点置信度加权。
- **DPCAC：** 双视图群体关系改变节点对负项，并增加节点—社区任务；两种作用都来自群体关系，但其K与作者代码评价存在项目适配边界。
- **HALO：** 群体分配差异与节点相似度共同改变节点对贡献，保留真实节点负样本；没有独立节点—原型对比任务。
- **Node Similarity、GRAPE：** 已有分别改变正向和负向角色的关系机制，但关系来源不是群体成员置信度。
- **ProGCL、NML-GCL：** 已有真实节点负样本可靠性加权和可学习负度量机制，但没有额外群体正向任务。
- **CurGL：** 通过逐节点任务路由改变节点当前执行的比较任务，但进入聚类任务的节点不再使用原节点身份任务中的真实节点负样本。
- **Prototype-based Contrastive Graph Clustering（Scientific Reports 2025）：** 高置信原型筛选和正向MSE对齐，边界节点被排除且没有传统真实节点负样本；不作为本项目直接方法先例。
- **SR-SPG（Neural Networks 2026）：** 摘要显示节点自适应特征门控和EMA原型目标平滑，但完整负池、训练损失和冻结读出尚未核实，只作部分证据。

### 3. 研究判断

节点群体置信度对正向成员、群体负向候选和节点身份负向作用的不同安排已有多种先例。不能仅把ICAR的Silhouette权重与ProGCL/NML-GCL负权重组合，就认定形成了新的研究问题。

W001局部群体竞争反例、W003条件关系目标结果及W004成员辅助与自身属性辅助接近的结果，进一步要求新增角色机制必须证明独立冻结分类价值。R04/R05的宽泛节点群体置信度角色协调线索不再作为研究机会。

下一步转向群体关系的产生、更新与反馈路径，比较固定外部关系、在线软/硬分配、DPMM、双视图分配、Sinkhorn和EMA原型的更新机制、梯度路径与稳定性；不预设新方法或研究空白。


---

## W005 R06：群体关系的产生、更新与反馈路径（2026-11-30）

来源：[W005 R06机制比较报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/w005-group-relation-generation-update-and-feedback-2026-11-30.md)。本节同步跨W可复用的关系更新与梯度路径区分，不提出新方法。

### 1. 不同关系更新方式

- **固定外部关系：** Node Similarity从原始属性与PPR结构关系构造正/负权重，预训练前计算并固定；关系不依赖当前编码器表示。
- **当前表示周期重估：** GRAPE用当前原图表示周期性拟合自表达关系，停止梯度后将关系用于节点对比；ProGCL按周期从当前相似度分布拟合负可靠性后验，权重不经梯度直接更新。
- **可学习关系模型交替更新：** NML-GCL交替更新负度量网络与编码器；CaliGCL交替训练编码器和关系判断器，再由判断器重新组织正负节点角色。
- **停止梯度的群体分配：** gCooL、DPCAC公开实现中存在detach、硬分配和中心停止梯度；关系会随编码器变化而在后续轮次重算，但不是完整可微反馈。
- **可微软分配反馈：** HomoGCL通过软成员分配saliency让节点损失梯度回到原图表示；HALO通过软群体分配、Sinkhorn一致性及节点对权重共同更新共享编码器。
- **动量/EMA目标：** S3-CL采用DPMM E/M交替和动量编码器；RGRL用动量目标网络形成参考节点关系分布；SR-SPG（2026）摘要显示用EMA原型形成时间平滑的自训练目标，但完整损失与负池未核。

### 2. 重要机制辨析

- **在线重估不等于可微反馈。** 每轮重新运行K-means或重新拟合关系矩阵，可以改变下一轮训练目标，但关系估计本身可能停止梯度。
- **停止梯度不等于没有反馈。** 当前编码器更新后，下一轮重新估计的关系会改变，仍形成跨轮次反馈。
- **可微反馈不保证关系正确。** HomoGCL/HALO的关系分配可以通过当前表示参与梯度，但错误关系也可能被当前目标强化。
- **EMA/动量只平滑目标变化。** 它可以减少短期波动，但不能保证历史原型或伪分配正确；过度平滑也可能延迟对真实表示变化的响应。
- **关系稳定、关系诊断改善、最终冻结分类收益是不同结果。** 不可用前两者替代第三者。

### 3. Suitable历史约束

- W001 R21局部群体竞争在原配方中退化，替换为全图随机对象后恢复接近多正学习；局部关系不天然适合成为负向比较依据。
- W003条件关系目标改变梯度，但未超过统一鲁棒目标。
- W004 V14刷新负后验提高部分关系诊断指标，却没有改善最终冻结分类。
- Suitable历史RGRL教师清理对照中，教师分布JS显著下降，但Cora/CiteSeer冻结分类均下降。

当前没有证据证明自我强化或关系滞后已经构成项目中的实际研究缺陷，也没有匹配作者实验能够单独比较不同反馈路径的冻结分类作用。下一步应定向检查代表方法的作者消融和Suitable历史证据，不将“动态关系”“可微关系”或“EMA稳定原型”本身视为创新空白。


---

## W005 R07：关系更新路径的作者证据与项目实验核查（2026-11-30）

来源：[W005 R07比较报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/w005-group-relation-feedback-evidence-review-2026-11-30.md)。本节同步跨W可复用的作者消融证据边界与Suitable历史反例，不提出新方法。

### 1. 作者消融能支持什么

- **gCooL：** 节点实例任务与社区任务组合的作者消融支持两类目标在完整配方下互补；没有比较detach与可微群体分配，不能归因停止梯度路径。
- **HomoGCL：** hard/soft邻居及同配辅助消融支持软关系和同配目标的配方价值；没有“同一软分配停止梯度”的匹配控制，不能单独归因可微反馈。
- **S3-CL：** 结构/语义消融支持两种任务互补；没有单独消融DPMM、动量编码器或E/M交替。
- **Input-aware and Cluster-aware Regularization：** 去掉整个Cluster-GLMIMax的Table 5差异较小，未单独消融Silhouette权重或关系更新路径。
- **GRAPE：** 作者比较关系利用方式、候选范围及mask/positive；没有固定关系与周期刷新关系的匹配对照。
- **NML-GCL：** 去掉负度量网络或用余弦替代的消融支持可学习度量的完整配方价值；没有比较交替更新与固定度量或停止权重梯度。
- **CaliGCL：** 分块相似度、关系判断器及联合目标的消融支持两个组件的组合；没有隔离一次性关系判断与多轮交替的差异。
- **RGRL：** 作者比较全局/局部任务、参考采样和温度，没有EMA on/off或固定目标对照。
- **DPCAC、HALO：** 当前取得的论文/代码材料不足以确认作者消融隔离了关系更新路径；不补写未取得的结果。
- **SR-SPG：** 只有摘要和出版社预览，不能据此声称EMA原型已获得独立消融支持。
- **ProGCL：** 作者在指定训练轮次拟合一次Beta混合模型并沿用后验，不是持续在线刷新关系的直接证据。

### 2. Suitable历史证据边界

- W001后续局部负对象对照中，原实际群体竞争B库低于同任务B并集随机、全图非P随机及全局多正；这是具体局部负向对象的反例，不是动态关系更新路径的直接消融。
- W004 V14在线后验刷新没有稳定超过固定后验，尽管部分负样本排序诊断改善；关系排序改善不等于冻结分类改善。
- W003条件关系目标确实改变梯度，但没有超过匹配平均关系权重的统一鲁棒目标。
- RGRL clean-teacher开发对照使教师分布JS接近零，但Cora/CiteSeer冻结分类下降。它改变教师输入，不是EMA与非EMA的直接比较，只能说明目标更容易匹配不保证节点表示更好。

### 3. 当前判断

现有作者消融主要验证完整关系/群体目标或估计器，而不是更新路径本身。当前没有证据证明关系自我强化或滞后已构成项目实际研究缺陷；“动态关系”“可微关系”或“EMA稳定原型”不作为独立研究机会。

R06/R07完成后，下一步返回B/E/F整体问题地图，比较额外群体/成员/邻域对象是否提供节点身份任务和自身属性辅助无法替代的学习要求，以及多种比较任务共同训练时是否存在具体、影响最终节点表示的组织困难。


---

## W005 R08：群体/成员任务的独立价值与最终表示组织（2026-11-30）

来源：[W005 R08比较报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/w005-group-member-task-value-and-final-representation-organization-2026-11-30.md)。本节同步群体/成员任务价值与最终读出组织的证据，不提出新方法。

### 1. 群体、邻域和子图比较的成熟组织

- **gCooL、S3-CL、DPCAC、DCMSL：** 分别使用社区中心、DPMM原型、双视图群体分配或Leiden社区，同时组织节点身份任务和群体任务；负样本候选、中心更新及最终读出各不相同。
- **N2N、NCLA：** 分别代表先聚合邻域后比较，以及逐成员比较后组合；不能把邻域均值和成员逐个比较当作同一种正向对象。
- **G-Zoom：** 同时使用micro节点身份、meso节点—邻域和macro节点—子图任务，但只有micro任务使用传统真实节点负样本；meso/macro使用腐化目标节点。
- **GSC、FOSSIL：** 使用子图成员和内部结构匹配；FOSSIL联合节点实例对比和子图匹配，最终读取融合节点表示。子图负样本不等于节点级真实负样本。

### 2. 多任务与最终表示的组织方式

- **共享节点表示上的多个目标：** gCooL、S3-CL、DPCAC、DCMSL等由不同任务共同更新共享编码器或投影表示。
- **同一候选集合承担多个比较要求：** GraphECL、SUGRL、C2F等在同一节点候选集合上组织不同关系或距离目标。
- **分支分别学习、融合表示直接训练：** MUSE、FB-GCL、FOSSIL、ASPECT等将融合后的表示本身作为节点对比或其他目标的学习对象。
- **分支目标分别训练后组合：** ASP-adaptive主要分别训练属性/结构分支，最终将多个表示组合；公开代码的实际读出和论文/代码差异需分开。
- **独立任务训练后融合：** GraphTCM先训练各任务表示，再估计迁移关系并融合，不是共享编码器的联合多任务训练。
- **全局任务权重/梯度协调：** AutoSSL按伪同配性代理调整全局任务权重；PARETOGNN协调共享编码器梯度。两者不是逐节点任务路由，也不是完整节点身份负样本GCL底座。

### 3. 作者证据与项目历史边界

作者消融支持若干完整配方中的群体、邻域、子图或融合任务组合，但通常删除的是整个任务或模块，没有普遍比较额外群体/成员任务与匹配的自身属性辅助。

W004 V12 Cora中，成员辅助相对同任务自身属性辅助平均仅高0.0864个百分点，三个seed差异为−0.2963/+0.5185/+0.0370；CiteSeer完整R低于GRACE H。W001局部群体竞争反例和W003条件关系目标未超过统一鲁棒目标，均约束将额外群体任务当作普遍收益的做法。

因此，“增加群体/成员任务即可改善节点表示”不作为当前研究机会。

### 4. 下一项待比较的具体差异

现有方法在最终融合表示是否直接接受节点级对比训练方面存在真实差异：
- MUSE、FB-GCL、FOSSIL、ASPECT直接训练融合表示；
- ASP-adaptive主要分别训练分支后组合；
- GraphTCM独立训练任务后融合；
- W004 R8直接对最终拼接表示R执行节点对比及共同任务。

该差异与冻结节点表示直接相关，但尚未确认为研究空白。下一步应比较不同方法的损失对象、梯度路径、融合过程、最终读出及作者消融，检查是否存在具体且影响冻结节点表示的学习困难；不因形式不同直接认定创新。


---

## W005 R09：融合表示直接训练与分支训练后组合（2026-11-30）

来源：[W005 R09比较报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/w005-fused-representation-direct-contrast-vs-branch-training-2026-11-30.md)。本节同步融合表示训练与最终读出的机制区别，不提出新方法。

### 1. 已有组织方式

- **MUSE：** 属性、邻域结构和融合表示分别执行节点实例对比；融合表示本身直接接受L_f。作者Fig.3对融合目标做了组件消融，去掉融合目标会下降，是当前核到的直接先例。
- **FB-GCL：** 原图/属性图分支各自执行关系目标，融合表示另接受节点关系和属性中心目标；其节点负样本为非邻居真实节点，不是标准同ID跨视图身份InfoNCE。
- **FOSSIL：** 属性/结构表示经门控形成融合H，融合H直接接受节点InfoNCE和子图匹配；作者比较FGWD-only与FGWD+节点任务，但缺少同架构node-only对照，简单池化+节点任务在部分数据上可竞争。
- **ASPECT：** 低/高频通道经节点级门控形成融合表示，标准节点InfoNCE直接作用于融合表示；2026预印本，源码未取得。
- **ASP-adaptive：** 属性与结构分支分别执行节点级对比，最终公开实现将多个分支表示相加，未见独立融合对比目标。
- **GraphTCM：** 多任务独立训练后融合，不是共享GNN中对最终融合表示直接执行节点级InfoNCE。
- **W004 R8：** 最终拼接表示R直接参与节点对比和共同任务；实际V1–V19实验多次偏离原R8，V12不能作为原R8完整验证。

### 2. 作者证据和项目边界

MUSE提供融合目标的直接组件消融；FOSSIL和FB-GCL也有配方内的节点/融合目标对照。它们证明融合表示直接训练是成熟的GCL组织方式，但方法的任务对象、负样本机制、数据、容量和读出协议不同，不能推出其在所有同配属性图上普遍优于分支训练后组合。

目前缺少跨同配属性图、相同节点级GCL任务、匹配模型容量和训练预算的统一比较。这个证据缺口本身不构成研究问题。R09不保留“直接训练融合表示是否必要”作为独立研究机会。

下一步返回阶段1总体GCL研究问题地图，检查正向关系、多视图/表示来源和对比目标组织等B/E/F之外尚未充分比较的具体学习困难；不重新逐篇精读，不预设研究空白或方法。


---

## W005 R10：负样本集合选择与集合级比较目标（2026-11-30）

来源：[W005 R10比较报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/w005-negative-set-selection-and-relative-comparison-objectives-2026-11-30.md)。本节同步负样本集合选择与目标形式的区别，不提出新方法。

### 1. 必须区分的机制

- **候选集合选择（PNS、R25 facility）：** 改变哪些真实负样本进入当前anchor的实际比较集合；DPP选择时可考虑负样本之间的相似/覆盖关系，但节点级对比损失仍是anchor与各负对象比较。
- **负样本软权重/实际参与（ProGCL、AdNGCL、NegAmplify、NML-GCL）：** 改变真实负样本在共同分母中的相对贡献、数量或参与概率，不必然增加负样本—负样本直接比较。
- **共同InfoNCE分母（LCN、GraphECL等）：** 多个负来源共同决定同一正样本的归一化概率；负项通过softmax归一化相互影响，但没有额外的负样本—负样本相似度损失。
- **间隔/Triplet/Pair/List相对比较（GraphRank、SUGRL、RELGCL）：** 显式要求正负对象、参照对象或不同集合之间满足相对排序/间隔；不等同于标准InfoNCE分母。
- **signed/多层关系目标（NeRS、C2F）：** 为同一候选集合规定带符号或粗细层次的目标关系，可与节点实例对比并行或形成多目标。

### 2. Suitable历史能支持什么

- W001 R24测试anchor条件负权：H128原配方三seed平均+0.3210pp，H256强配方仅+0.0617pp；没有稳定超过置换控制。
- W001 R25测试候选集合选择：facility未超过质量排序或简单质量×多样性。
- 这两项没有测试集合级相对比较目标，不能用来否定GraphRank、RELGCL、SUGRL或NeRS等不同目标形式。
- W003条件关系目标改变梯度但未超过匹配统一目标；W004关系权重/成员辅助结果也要求区分代理变化与最终冻结分类。

### 3. 当前待继续问题

在保留传统节点级真实负样本竞争的前提下，是否需要显式表达同一anchor负样本集合内部的相对学习要求？已有RELGCL、GraphRank、SUGRL、NeRS、C2F等先例，不能直接认定空白。下一步应核查这些方法是否在同一完整目标中结合集合级相对比较与传统节点级InfoNCE，以及其真实负池和最终冻结读出。


---

## W005 R10：负样本集合选择与集合级相对比较（2026-11-30）

来源：[W005 R10报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/w005-negative-set-selection-and-relative-comparison-objectives-2026-11-30.md)。

- **集合选择**（PNS、W001 R25）改变哪些真实负样本参与，不改变节点级对比目标。
- **逐负权重/参与**（ProGCL、NML-GCL、AdNGCL、NegAmplify、W001 R24）改变候选的相对贡献或参与数量，不直接建立负样本集合间的相对目标。
- **集合级相对比较**（RELGCL）直接比较不同结构距离的真实节点集合，但不保留传统节点身份InfoNCE。
- **GraphRank、SUGRL**使用真实节点负对象和相对距离/Triplet要求，但不保留标准InfoNCE。
- **NeRS**保留身份InfoNCE并增加signed relation目标；**POT**保留InfoNCE并增加正样本与平均负向表示的整体判别；**C2F**在真实负候选上联合粗细ListNet关系目标，但不保留标准InfoNCE为独立损失。

在重点核查的方法中，未发现完全相同的“标准节点身份InfoNCE+多个真实负样本子集之间显式相对比较”组织方式。但项目正式要求是保留传统节点级真实负样本，不要求固定使用InfoNCE。当前真正待判断的是：不同真实负样本集合之间的相对关系是否提供逐负权重、集合选择和已有关系目标没有表达的独立学习要求。若只是重新分组或加权，不构成独立研究问题。


### R10补充判断：集合级相对关系是否有独立学习价值

R10后续分析区分了三种情况：按当前相似度重新分组/加权、比较anchor对不同集合的总相似度质量、以及保留由拓扑/属性等关系依据提供的集合相对结构。标准InfoNCE共同分母已经包含多个真实负样本的共同竞争；逐负权重和集合选择也已有成熟方法。RELGCL比较不同结构距离集合的总相似度质量，不直接建立负样本之间的关系。

当前仅保留一个待判断问题：在保留真实节点负向比较时，不同负样本集合之间是否存在不能被逐负权重或集合选择替代的相对结构。若只是相似度分组或重新加权，则不构成独立研究问题。详见[W005 R10报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/w005-negative-set-selection-and-relative-comparison-objectives-2026-11-30.md)。

---

## W005 2026-11-30：B/E/F整体研究问题重组与方法发展机会判断

来源：[W005整体重组报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/w005-bef-research-problem-reorganization-and-method-opportunity-map-2026-11-30.md)。

### 1. B/E/F是观察完整GCL过程的三个兴趣入口，不是三个固定问题

跨方向比较后，当前可复用的研究问题组织为四类：

1. **节点关系信息如何改变比较角色。** 属性、拓扑、当前表示、聚类和原型等关系依据，可能改变正向贡献、负向贡献、候选资格或引入独立比较任务。关系依据与实际作用位置必须分开。
2. **负样本候选、实际参与和负对象构造如何组织。** 候选集合、active负样本集合、直接计算损失的anchor范围、负对象来源和跨轮次身份刷新是不同控制对象。PNS、NegAmplify、AdNGCL v2、E2Neg、NHGMI和CurGL分别改变不同层次。
3. **节点以外对象能否提供独立学习要求。** 节点—群体中心、节点—邻域、节点—子图、子图—子图、成员集合和成员分配向量不是同一种比较。应核对对象如何形成、实际进入什么目标，以及是否影响最终节点表示。
4. **多种比较要求与表示来源如何共同形成最终节点表示。** 同一身份任务跨视图/层执行、同一候选集承担多个关系目标、独立任务共享编码器、独立训练后融合、全局权重、共享梯度协调、任务时间分配和逐节点任务路由是不同学习组织。

关系更新时间、训练日程、参数更新和最终读出是贯穿上述问题的分析维度，不自动成为新的独立研究方向。

### 2. 必须保持的机制区别

- Node Similarity以外部属性/结构关系分别调整正负角色；ProGCL以当前相似度分布估计负样本可靠性；NML-GCL学习负度量并与编码器交替更新。这些不是同一种“负样本打分”。
- PNS改变候选集合并用DPP选择；NegAmplify让不同难度池共同进入同一个节点对比目标；AdNGCL v2控制anchor候选容量、active预算和跨轮次身份；E2Neg改变直接训练节点及训练子图。不能统一称为负样本采样。
- gCooL的节点—社区比较、S3-CL的节点—原型任务、FOSSIL的子图成员结构匹配、Community-CL的成员分配向量比较，使用的对象和学习要求不同。
- LCN/MUX-GCL的同节点跨层比较，不自动构成多个独立语义任务；GraphTCM的独立任务后融合，不等于共享encoder联合训练；PARETOGNN的共享encoder梯度协调、AutoSSL的全局任务权重、ControlG的block级时间分配、CurGL的逐节点任务路由，也不是同一种动态任务机制。
- 共同分母中的多个负项相互影响，不等于损失中存在负样本—负样本直接比较；分组采样不等于分组独立对比目标；群体中心不等于成员集合；训练参照不一定进入最终冻结读出。

### 3. 项目历史证据对方法发展的约束

W001上下文正目标、群体成员关系和负集合实验，W003条件关系目标，W004成员辅助与逐对负向作用提供了正面线索和反例。它们共同说明：关系分数变化、梯度变化、辅助任务加入或集合选择更复杂，不自动带来冻结节点分类收益。成员任务需与自身属性辅助等简单方式区分；复杂负集合选择需超过随机、质量排序或简单去重复；多任务需要追踪真实梯度路径和最终readout。

### 4. 当前只保留两个待深化观察

- **逐节点辅助比较任务的分配与节点身份比较如何共同组织（B×F，可与E交叉）。** NHGMI逐节点选择正负候选但不分配任务类型；AdNGCL v2组织anchor条件候选/active预算；E2Neg改变直接训练的中心节点范围；S3-CL/DPCAC将节点级负关系调整与群体/原型任务联合训练，但并非逐节点任务路由；CurGL按节点分配实例判别或聚类任务，但聚类任务节点不再执行原节点级真实负比较。值得判断的是，节点特定辅助比较任务是否有独立必要，以及如何与完整训练中的节点级真实负样本比较共存。不能简单组合已有模块。
- **成员关系信息相对简单聚合/自身属性辅助的独立价值（E×F，可与B交叉）。** gCooL、S3-CL、FOSSIL、GSC和Community-CL等提供了不同对象和成员组织方式，但项目历史尚未证明成员特异性信号有稳定、不可替代的分类价值。

上述两项都不是已确认研究空白或正式方法候选。宽泛的假负识别、负集合优化、群体置信度角色协调、关系反馈、增加群体损失、融合表示直接训练和集合级相对比较不再作为当前优先入口。下一步应从具体观察进入完整方法发展，而不是扩大局部问题清单。


---

## 2026-12-01 — AlignGate v3：多通道GCL中的目标职责与门控更新

来源：[W005-F AlignGate v3完整方法资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/AlignGate_v3.md)、[arXiv v3全文](https://arxiv.org/html/2604.01878v3)。arXiv:2604.01878v3于2026-11-26发布；同一预印本v2题为ASPECT，v3改题并提出AlignGate。两版目标和实验不得混用；v3仍为预印本，作者代码未核。

### 完整方法与前作发展

v2 ASPECT采用低频/高频通道、节点级门控和融合表示InfoNCE，并以每通道InfoNCE代价形成门控软目标。v3不是简单增加一个门控正则，而是重新诊断门控训练失败：
- 融合InfoNCE的uniformity压力偏向更分散的通道，可能使门控在同配图上偏离更有利于分类的通道；
- 融合损失通过门控权重缩放通道梯度，可能形成“权重大—训练多—表现更好—权重更大”的正反馈。

AlignGate据此改变损失与参数的对应关系：
1. 低频、高频通道分别执行节点身份InfoNCE，其他真实节点仍作为负样本；该损失更新滤波器和共享投影网络；
2. 门控只执行融合表示跨观察alignment损失，不包含负样本uniformity；
3. 门控输入的通道表示stop-gradient，门控损失只更新门控MLP；
4. 门控由原图计算，并在原图/增强图间共享；
5. 最终冻结读出为门控融合表示。

### 可复用的研究认识

- 多来源表示各自承担节点身份区分，与最终融合/选择参数承担什么目标，是两个不同设计问题。
- 防止表示坍塌和保持节点区分的损失，不一定适合直接训练选择通道的门控。
- 如果融合权重同时控制通道收到的训练量，可能产生由门控权重到通道表现、再回到门控权重的反馈；需要检查真实参数更新路径。
- detach通道损失形成软门控目标可以降低方差，但v3的heuristic对照仍保留uniformity偏差；不能将“有软目标”当作充分解决方案。
- AlignGate的通道是低频/高频谱滤波，不能直接推断属性/结构来源会有同样偏差；向多视图属性/结构GCL迁移仍是待验证的发展方向。

作者v3在Cora、CiteSeer、PubMed、Amazon-Photo、Coauthor-CS等同配图报告了AlignGate相对全局融合的结果；其机制消融分别支持通道独立训练和alignment-only门控。作者使用标签构造的oracle门控仅作训练后诊断，不进入无标签预训练或模型选择。实验为作者协议，非Suitable复现。

**使用边界：** 该方法作为“多表示来源与最终融合的训练职责分配”完整案例，不作为默认底座，也不意味着所有多分支GCL都需要门控、stop-gradient或alignment-only损失。后续方法发展必须先确认具体融合问题及其对应的梯度/参数路径。


---

## 2026-12-01 — MUSE与AlignGate v3的训练职责不可直接等同

来源：[W005第八轮完整机制审查](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/w005-muse-aligngate-transfer-audit-and-route-revision-round8-2026-12-01.md)、[MUSE方法资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MUSE.md)、[AlignGate v3方法资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/AlignGate_v3.md)。

### 1. 两种完整训练组织的实际区别

- **MUSE：** 属性/自身视图和邻域上下文视图分别执行节点身份InfoNCE，其他真实节点参与负向比较；融合表示再执行完整节点身份对比；控制器另有节点来源相似度与全图权重约束目标，并与编码器/投影网络交替更新。两视图共享GNN参数。
- **AlignGate v3：** 低频/高频通道分别执行节点身份InfoNCE；融合门控只执行跨观察alignment，门控输入表示stop-gradient，门控只更新自身参数；同一个门控在原图与增强图间共享。融合表示没有单独的负样本InfoNCE。

### 2. 不能把AlignGate的门控偏差直接套到MUSE

AlignGate诊断的uniformity偏差来自朴素门控直接由融合InfoNCE训练；MUSE控制器参数由独立的Lφ更新，目标是两路表示余弦相似度与全图权重约束，不是InfoNCE。因此这项偏差不是MUSE已确认的问题。

MUSE在编码器更新阶段固定控制器参数，但 λ_i仍由控制器以两路表示为输入计算。若没有输入detach，融合损失仍可能经λ_i的输入路径回传；论文没有明确说明这一点，作者匿名代码当前不可访问。不能把“固定控制器”当成“停止输入梯度”。

MUSE的融合表示 (H_f=H_s+λ H_c) 另执行完整身份InfoNCE，直接上下文梯度受λ影响；但MUSE已有分支身份损失L_s、L_c，所以它不等同于AlignGate朴素方案中通道主要依赖门控加权融合损失训练的情况。

### 3. MUSE作者证据对直接迁移的约束

MUSE Fig.3文字报告删除融合对比后，包括Cora在内的四个数据集表现下降；不能只凭AlignGate在谱通道上的结果，就将MUSE融合InfoNCE直接替换为无负样本的alignment-only门控。

MUSE的同配图Table2结果（Cora/CiteSeer/PubMed：82.24/71.14/82.90）未超过同表DSSL（83.06/73.51/82.98）。MUSE主要针对异配图，不作为本项目默认同配GCL底座。作者预印本机制已核，正式版差异及作者代码仍有边界。

### 4. 可复用的研究认识

- 分支身份对比与融合身份对比是两个不同的节点学习要求；一个分支各自有InfoNCE，不保证其加权融合后仍保留节点身份区分。
- 融合控制器的训练依据（来源相似度、全图权重约束、跨观察alignment或其他信号）与融合表示的节点对比目标是不同机制，必须分开分析。
- 固定控制器参数不自动切断对控制器输入的梯度；需要区分参数梯度和输入梯度。
- alignment稳定性不能直接等同分类价值；分支身份InfoNCE也不能数学上保证最终融合向量不发生抵消。
- MUSE的融合对比消融是保留最终融合身份目标的正面作者证据；AlignGate的谱通道结果是alignment-only门控的另一种配方证据。二者不能互相覆盖。

**使用边界：** MUSE→AlignGate直接迁移不是已确认方法路线。后续若研究多来源节点表示，应统一比较ASP 2023、ASP-adaptive、MUSE、NeRS、AlignGate、AMPGCL和FB-GCL的分支身份目标、跨来源/融合目标、真实负样本池、参数梯度路径及最终冻结读出；不以简单替换门控目标作为贡献。


---

## 2026-12-01 — 多来源GCL中节点身份监督位置的四种不同组织

来源：[W005第九轮比较报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/w005-identity-supervision-placement-and-fused-readout-comparison-round9-2026-12-01.md)。

多来源GCL中至少要区分四种不同的训练要求：

1. **来源分支身份对比：** 每个来源的节点表示分别与同一来源的另一观察做节点身份对比，其他真实节点作为负样本。它让每个来源保留节点区分，但不保证来源表示相加后仍然区分节点。
2. **跨来源身份对比：** 同一节点在两个不同来源表示之间形成正关系，其他节点参与负向比较。ASP 2023、NeRS及AMPGCL的部分目标体现这种组织。它让不同来源中同一节点形成对应，但不等于直接训练最终融合向量。
3. **最终融合身份对比：** 先形成实际融合节点表示，再以同一节点另一观察为正、其他真实节点为负直接训练融合表示。MUSE的融合InfoNCE是直接先例。
4. **alignment-only融合：** 只约束融合表示在不同观察之间保持一致，不在门控目标中使用其他节点负样本；节点区分由各来源分支的身份InfoNCE承担。AlignGate v3是谱通道上的完整先例。

这些目标不能互相替代。来源分支身份对比不保证融合可分；跨来源身份对比不等于最终融合身份对比；alignment-only门控不直接保证最终融合表示仍与其他节点区分。

### 方法发展关系及证据边界

- AAAI 2023 ASP：属性保持、结构保持及跨模块原图表示身份对比；固定代码最终多路组合，没有独立最终求和表示身份目标。
- TNNLS 2025 ASP-adaptive：属性/结构模块分别做身份对比，最终多路表示组合；没有独立跨模块身份或最终融合身份目标。
- MUSE：自身属性、上下文和最终融合表示分别做节点身份InfoNCE，控制器另有相似度/全图权重目标。其融合对比删除消融在Cora有作者报告的负面变化；直接替换为alignment-only需要重新证明。
- NeRS：一阶/二阶拓扑signed relation目标与跨视图身份InfoNCE共同训练，最终融合两路表示；signed relation不能等同普通身份InfoNCE。
- AlignGate v3：各谱通道身份InfoNCE，门控只做alignment-only且输入stop-gradient，最终读出门控融合表示；不能直接外推到属性/结构双来源。
- AMPGCL：多来源节点身份对比、跨来源比较和邻居重叠预测辅助目标；公开代码及下游评价有边界。
- FB-GCL：分支及融合表示承担邻居/非邻居和属性中心关系目标，负对象不是标准全体异节点身份负库。

**使用边界：** 以上是完整方法的训练组织区别，不构成已确认研究空白或统一排名。后续判断必须结合真实负样本池、参数共享、输入梯度路径、最终冻结读出和作者消融。历史Suitable结果只作线索，不一次性肯定或否定某个监督位置。


---

## 2026-12-01 — 多来源GCL的身份目标位置与参数梯度路径

来源：[W005第九轮身份监督位置比较](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/w005-identity-supervision-placement-and-fused-readout-comparison-round9-2026-12-01.md)、[W005第十轮梯度路径比较](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/w005-multisource-identity-objectives-gradient-paths-round10-2026-12-01.md)。

### 1. 四种不同训练要求

- **来源分支身份对比：** 每个来源分别保持节点身份区分；不保证不同来源相加后仍可区分节点。
- **跨来源身份对比：** 同一节点在不同来源表示之间形成正关系，其他真实节点参与负向比较；让来源表示形成对应，但不直接优化最终融合向量。
- **最终融合身份对比：** 对实际融合读出执行节点身份对比，直接训练最终组合的节点区分；梯度会回到来源分支，并受融合权重影响。
- **alignment-only融合：** 只约束融合表示跨观察一致，不在门控目标中使用其他节点负样本；节点区分由来源分支任务承担。

四者的正负样本对象、损失作用位置、参数更新和最终读出不同，不能互相替代。

### 2. 完整方法中的参数更新差异

- **AAAI 2023 ASP：** 属性模块和结构模块各自有身份对比；跨模块原图表示对比同时更新两个模块；最终多路读出未见独立融合身份目标。
- **TNNLS 2025 ASP-adaptive：** 属性和结构模块分别训练后组合，没有明确跨模块身份或最终融合身份目标。
- **MUSE：** Semantic与Contextual视图共享GNN参数；分支身份目标和融合身份目标都会更新同一编码器。控制器由独立Lφ更新。固定控制器参数不等于切断控制器输入梯度；融合损失是否经λ输入路径回传未由论文/代码确认。
- **NeRS：** 两个独立MLP分别承担一阶/二阶signed relation目标，跨视图身份InfoNCE同时更新两路。
- **AlignGate v3：** 低/高频滤波参数分开、投影网络共享；通道InfoNCE更新通道和共享投影，alignment-only门控因输入stop-gradient只更新门控。
- **AMPGCL：** 多个来源模块分别参与节点对比，跨来源比较连接相关模块，另有特征—拓扑邻居重叠预测；公开代码的辅助MSE广播问题和下游评价边界需保留。
- **FB-GCL：** 拓扑、属性分支独立学习邻居/非邻居关系，融合关系与属性中心目标经attention回传到两路；其真实负对象为非邻居，不等同标准全体异节点身份负库。

### 3. 可复用的研究认识

- 损失分开不等于编码器参数独立；共享GNN下，不同来源任务的梯度仍会汇入同一参数。
- 固定某模块参数不等于停止其输入梯度；需要分别核查参数梯度和输入梯度。
- 分支身份可分不保证最终融合表示仍可分；最终相加可能发生来源抵消。
- 跨来源身份对比可以建立来源间节点对应，但不直接等同于对最终融合向量进行身份负样本比较。
- 最终融合身份对比直接约束读出，但可能改变来源分支收到的梯度；alignment-only门控减少门控的负向比较职责，却不直接保证最终融合身份区分。

**当前研究问题：** 当各来源分支已通过真实节点负样本学会节点身份区分时，最终融合表示是否仍需要独立身份负样本比较？若需要，怎样组织梯度以改善最终融合读出，而不不合理地改变各来源分支训练程度？

**使用边界：** 这是已有GCL方法中真实存在的不同训练组织及待比较问题，不是已确认研究空白。后续必须结合真实负样本池、参数共享、输入梯度、作者消融和最终冻结读出判断，不按损失数量或模型复杂度推断价值。


---

## 2026-12-01 — 多来源身份目标的参数更新与梯度路径

来源：[W005第十轮完整比较](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/w005-multisource-identity-objectives-gradient-paths-round10-2026-12-01.md)。

多来源GCL中的损失位置必须结合参数共享和实际梯度路径理解：

- **ASP 2023：** 属性模块和结构模块分别有身份目标；跨模块原图表示身份对比同时更新两个模块。最终多路求和读出没有独立融合身份目标。
- **ASP-adaptive 2025：** 属性、结构模块分别训练后组合，没有明确跨模块目标；最终求和读出没有独立身份目标。
- **MUSE：** Semantic和Contextual视图共享GNN参数，分支身份损失和融合身份损失都会更新同一编码器。控制器由独立Lφ更新。固定控制器参数不等于切断控制器输入梯度；融合损失是否经λ输入路径回传未由论文/代码确认。
- **NeRS：** 两个独立MLP分别承担一阶/二阶signed relation目标，跨视图身份InfoNCE同时更新两路。
- **AlignGate v3：** 低/高频滤波参数分开、投影网络共享；通道InfoNCE更新滤波器及共享投影，alignment-only门控因输入stop-gradient只更新门控。
- **AMPGCL：** 多个来源模块分别参与节点对比，跨来源比较连接相关模块，另有特征—拓扑邻居重叠预测；公开代码辅助MSE有广播差异。
- **FB-GCL：** 拓扑、属性分支独立学习邻居/非邻居关系，融合关系与属性中心目标经attention回传到两路；真实负对象为非邻居，不等同标准全体异节点身份负库。

### 可复用判断

- 损失分开不等于编码器参数独立；共享GNN下，不同来源任务的梯度仍汇入同一参数。
- 固定门控参数不自动切断门控输入梯度；必须区分参数梯度与输入梯度。
- 分支身份可分不保证最终融合表示仍可分；跨来源身份对比能建立来源间节点对应，但不直接等于训练最终融合向量。
- 最终融合身份对比直接约束读出，但可能改变来源分支梯度；alignment-only门控减少门控的负向比较职责，却不直接保证融合节点区分。

**待研究问题：** 当各来源分支已通过真实节点负样本学会节点身份区分时，最终融合表示是否仍需要独立身份负样本比较？若需要，怎样组织梯度以改善最终融合读出，而不不合理地改变各来源分支训练程度？

这仍是已有GCL方法中存在多种解决方式的问题，不是已确认研究空白。历史Suitable结果只作线索；不按损失数量或参数复杂度推断方法价值。


---

## 2026-12-01 — GraphCBV：Anchor Contrast与Feature Fusion Contrast的直接近邻

来源：[W005第十一轮GraphCBV审查](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/w005-graphcbv-near-predecessor-audit-round11-2026-12-01.md)、[Pattern Recognition论文DOI](https://doi.org/10.1016/j.patcog.2026.113986)、[作者公开代码固定提交](https://github.com/StudentTYH/GraphCBV/tree/f40b36f32cd8f759279ad63dc6fd7788bea1eca8)。

GraphCBV直接提出两种节点对比策略：
- **Anchor Contrast：** 原始属性视图分别与多个拉普拉斯滤波视图比较；同一节点的自身项和跨视图项共同作为正向贡献，其他真实节点在视图内及跨视图分母中参与负向竞争。
- **Feature Fusion Contrast：** 将同一节点的多个滤波视图拼接，再对拼接表示执行节点间对比，其他真实节点参与分母。
- 两种对比目标通过一个可学习的全局标量alpha自适应融合。
- 另有高置信度聚类引导的多视图对齐：对融合表示KMeans，再用各视图伪标签训练分类头。

### 项目适配与证据边界

该方法是“分支/锚点对比与最终融合身份对比如何共同组织”的直接近邻，不能把两种对比目标自适应组合本身作为宽泛创新。

但其整体方法不符合本项目正式约束：
- 作者代码从真实标签计算cluster_num，并将其用于分类头维度和KMeans簇数，预训练依赖真实类别数；
- 方法目标是聚类，不是冻结编码器线性分类；
- 公开代码使用全体真实标签ACC选择训练轮次；
- 固定公开提交中train.py缺少optimizer.zero_grad()，导致梯度跨轮次累积；high_confidence通过argwhere(...)[0]只返回第一个索引；alpha未显式限制范围；训练入口只循环EAT/BAT，虽然setup.py提供其他数据集配置。

出版社全文访问受限，本轮未逐式核对正式论文；以上机制区分以作者摘要/方法概述和固定公开代码为依据。未运行作者代码，不推断代码问题对论文表格的具体影响。

**使用边界：** GraphCBV作为直接近邻和对比目标组织的机制参照，不作为本项目合规底座或实验基线。后续若研究节点级目标参与，需要进一步对照CurGL、ASPECT/AlignGate等节点级任务/表示门控，判断是否已有不依赖真实类别数且保留所有节点身份负样本的方案。


---

## 2026-12-01 — 节点级任务分配、表示门控与负样本加权的机制区别

来源：[W005第十二轮比较报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/w005-node-wise-task-allocation-and-adaptive-contrast-boundary-round12-2026-12-01.md)。

相关GCL方法中至少有四种不同的自适应机制：

1. **全局对比目标权重：** GraphCBV使用一个全局可学习alpha融合Anchor Contrast与Feature Fusion Contrast；不是逐节点目标权重。
2. **节点级表示来源门控：** MUSE、ASPECT v2和AlignGate v3改变每个节点最终表示中不同来源/通道的贡献；不等于改变每个节点的损失参与程度。
3. **节点/群体级负样本权重或候选选择：** DPCAC、NHGMI改变同一节点对比任务中不同真实节点的负向贡献或候选参与；不等于不同任务之间的权重。
4. **节点级任务分配：** CurGL根据节点状态分配实例判别或聚类任务；被分配到聚类任务的节点不再执行原节点级真实负样本比较，因此不符合本项目所有节点保留传统身份负样本的要求。

### 待核的具体交叉位置

当前仅保留一个待核观察：**在所有节点始终保留节点身份对比及真实节点负样本的前提下，是否有必要按节点调整额外融合身份对比或其他辅助比较任务的参与程度。**

它不同于GraphCBV的全局alpha、MUSE/ASPECT/AlignGate的表示门控、DPCAC/NHGMI的负样本重权/选择，以及CurGL的任务替换。

**证据边界：** 该观察不是已确认研究空白。逐节点损失权重可能只是样本重要性调整；若没有独立学习要求和对最终冻结表示的作用依据，不应包装成新任务。后续需在既有202篇论文资产中继续排查是否已有“全节点身份InfoNCE持续保留，同时按节点调整第二个对比/关系任务权重”的完整方法。
