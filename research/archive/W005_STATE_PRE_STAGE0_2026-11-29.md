# Archived snapshot — research/STATE.md

Archived on 2026-11-29 before applying W005 Stage 0. This file preserves the previous planning/state text for historical traceability. It is not an active instruction or a Stage 1 source. Follow the current W005 STATE, Stage 0 protocol, roadmap and research guide instead.

---

# Current Research State — W005

> 2026-11-29；分支 `phase2/w005-open-gcl`。W005 ACTIVE。B/E/F方向内部基础研究已完成并可暂停；W005总体R3-R1来源恢复已完成。本轮完成研究方式调整与Suitable重点历史实验的选择性证据校准，不新增实质研究轮次、论文、方法候选、正式选题或训练。下一项具体研究内容待用户后续决定。用户最新要求优先。

## 当前目标
依据[main任务](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/RESEARCH_TOPIC.md)、[共同指导](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/AGENTS.md)及[共同证据](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/SHARED_METHOD_DEVELOPMENT.md)，发展真实同配属性图上完整无监督节点级GCL，保留真实节点负样本，预训练不使用真实标签或真实类别数，冻结线性分类；测试不参与选择。负学习、群体成员、多层次表示、不同学习任务等兴趣可独立或交叉发展，不预设底座，不默认续接W001—W004原候选。

## 当前总体研究安排与多对话接续（2026-11-29，当前生效）

**总协调入口：** 本分支 `phase2/w005-open-gcl`。完整项目级研究过程、各部分的研究任务、并行分工、汇合条件及用户参与节点见 [W005 整体研究路线](W005_RESEARCH_ROADMAP.md)。本节替代此前仅安排一个R5任务的接续方式。共同单轮执行及质量要求仍遵循 [main AGENTS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/AGENTS.md)。W005不再由一个对话依次完成B/E/F的全部工作。

### 当前整体过程与进度

| 研究部分 | 当前状态 |
|---|---|
| 第一部分：各方向关联成熟方法研究 | B已完成16轮；S3.1地图、S3.2主题一至四、S3.3作者/项目证据整理及S3.4纯文献整体知识综合均已完成。S3.4不使用项目实验，不输出发展入口或方法候选。E已完成30轮，S3.1–S3.4全部完成并形成四个方向内部观察角度；F已完成R1–R29关联研究及S3.1、S3.2全部轮次，形成完整学习组织综合及若干层级不同的内部观察角度。它们属于方向内部知识整理，不是W005总体方法候选。C1–C6仍不宣称覆盖充分；三个入口独立维护资产和状态。 |
| 第二部分：方向内综合后的总体知识整合、共同判断 | 已完成W005总体整合R1、R2及R3-R1来源恢复。R2保留为历史阶段性整合，四个跨方向入口已撤回为当前框架。R3-R1恢复B/E/F完整成果后，本轮进一步完成研究方式调整与Suitable重点历史实验的选择性证据校准。具体下一项跨方向研究内容尚未安排，等待用户后续决定；不自动续接此前提出的R3-R2案例。 |
| 第三部分：基于研究积累的具体方法发展 | 保留历史候选，不默认续接；待有足够可靠认识且用户选择有价值的思想后，可开独立方法研究对话并深入发展。 |
| 第四部分：共同评价及GPT/Codex实验协同 | 无新增训练授权、实验或正式选题。由实际研究价值决定何时进行有限实验，不强制阶段顺序。 |

### 可独立启动的研究子工作

| 工作 | 分支与独立状态入口 | 当前任务与质量 |
|---|---|---|
| W005-B：负样本学习 | [STATE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/STATE.md) | 已完成16轮及S3.1–S3.4；S3.4为纯文献整体知识综合，不含项目实验或发展入口。B方向阶段3完成，等待用户决定后续安排。 |
| W005-E：群体与成员关系、多层次表示 | [STATE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/STATE.md) | 已完成30轮；S3.1–S3.4全部完成，形成E内部四个观察角度（保留为方向内分析，不是W005总体候选）。 |
| W005-F：学习任务组织 | [STATE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/STATE.md) | 已完成R1–R29关联研究；F-S3.1与F-S3.2全部完成，形成若干层级不同的内部观察角度及作者/项目证据综合；不将其直接转化为W005总体候选。 |

各方向持续独立维护本分支；每轮记录目标、实际成果、质量、遗留问题、下一步及待总体整合的证据。不固定阅读名单、轮次或论文数量。上述摘要是最近一次协调快照；实时进展必须读取各子分支最新STATE，不能从本表推断。子分支不是新的W或固定论文题目。

### 当前共同资产组织（2026-11-28，用户确认）
[单篇方法研究资产规范与导航](W005_METHOD_ASSET_GUIDE.md) 为W005三个并行入口的共同要求。首轮整理已完成11篇论文主文档及1份项目内部H/Z资产（复用既有证据，不代表全部机制均已核全），各方向下一项任务保持。固定资产目录：[B@fd372e59](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/README.md)、[E@3c49f4a9](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/README.md)、[F@dd64fdfc](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/dd64fdfc75ab1657d6e0166ad0a23d58daacae45/research/w005_methods/README.md)。上述B@2299cb4f、E@7130af8f、F@3f182655是W005整体整合第一轮报告形成时的历史状态快照，不代表当前分支HEAD；当前B/E/F进度以各自最新STATE及本节上方的状态摘要为准。以后按源索引与固定证据去重，关联研究同步完善单篇文档，方法发展充分利用完整资产，不以建档数计研究进展。此为W005组织调整而非总体实质整合、全局规则变化、选题或训练授权。

### 最近研究质量及当前未解决工作

**2026-11-29最新三分支检查：** B、E、F均已完成当前阶段的方向内部研究与综合，可暂停并供总协调调用。B完成16轮、S3.1–S3.4及终审；E完成30轮、S3.1–S3.4及术语/内容终审；F完成R1–R29、S3.1/S3.2及内部质量/入口成熟度审查。B覆盖较广但不穷尽，E的E5高阶成员/结构模式仍部分覆盖，F的C5/C6直接项目合规证据偏少；各分支均保留具体原文、代码、负池和读出缺口。三个方向均未证明某个入口稳定改善本项目冻结线性分类，也未选择唯一方法。

**当前总体阶段：** 第一部分A（B/E/F方向内部关联研究与综合）已完成当前阶段；第二部分B已有R1/R2阶段性整合、R3-R1来源恢复，并已完成本轮研究方式调整与Suitable历史实验重点资产证据校准。R2的四个跨方向入口不再作为当前框架。第三部分C（具体方法发展）和第四部分D（实验协同）尚未启动。当前没有预设的下一项论文核对、方法构思或实验任务；具体研究内容由用户后续决定。

**W005总体R3状态：** R3-R1来源材料恢复已完成，固定报告为[W005 R3第一轮来源恢复](W005_R3_R1_SOURCE_RESTORATION_2026-11-29.md)。本轮随后完成研究方式调整与Suitable重点历史实验的选择性证据校准，固定报告为[W005研究方式与证据校准](W005_RESEARCH_WORKFLOW_AND_EVIDENCE_CALIBRATION_2026-11-29.md)。这两项工作没有形成新的研究方向、方法候选或实验安排。

此前提出的R3-R2跨分支共享方法核对案例（gCooL、S3-CL、LCN、DCMSL）仅保留为当时的研究建议，不再是自动执行的下一项任务，也不构成优先级或方法候选。用户已明确表示具体怎么研究后续再决定；当前不预设下一项论文案例、研究问题、方法方向或实验安排。

W005历史R1–R4候选仍未建立独立贡献或分类收益，不默认续接。跨分支重复主文档及未核机制/负池/读出需保留并由总协调按实际研究需要处理。

### 总协调的当前接续与用户选择

1. B/E/F三个子分支已完成当前阶段的基础研究与内部综合，保持可调用和待机；只有后续具体问题依赖某项未核论文、代码或读出细节时，才返回对应源分支定向补核。
2. W005总体R3-R1来源恢复已完成；本轮已完成研究方式调整和Suitable重点历史实验的选择性证据校准，固定报告见 [W005研究方式与证据校准](W005_RESEARCH_WORKFLOW_AND_EVIDENCE_CALIBRATION_2026-11-29.md)。Suitable详细实验台账见[独立校准报告](https://github.com/coinrainy/Suitable/blob/codex/w005-evidence-calibration-20261129/reports/experiment_phenomena/evidence_calibration_2026-11-29.md)。
3. 用户明确表示具体怎么研究后续再决定。因此当前不安排自动执行的R3-R2案例、不预设论文名单、方法候选、优先级、数据集或实验矩阵。后续由用户指定具体研究任务后，总协调恢复相关文献和实验资产，独立判断并按证据推进。
4. 未获得新的实验投入授权；不启动训练、测试评价、正式选题或方向排除。

### 已汇合成果

#### W005-E阶段3完成成果（2026-11-28）

[E方向阶段3整体综合报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/W005_E_STAGE3_SYNTHESIS_2026-11-28.md)。E完成S3.1统一学习过程地图、S3.2四主题各两轮、S3.3作者实验与Suitable历史证据两轮及S3.4整体综合，形成E内部四个观察角度：群体关系参与节点真实负样本竞争、节点与群体共同信息学习、多成员关系与节点表示共同学习、多粒度任务参与节点表示形成。它们保留为E方向内部综合结果，不是W005总体方法候选，也不预设后续优先级。

#### W005-B S3.3完成：作者证据与Suitable历史实验交叉整合（2026-11-29）

[B-S3.3固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/W005_B_S3_3_AUTHOR_AND_SUITABLE_EVIDENCE_MAP_2026-11-29.md)。本轮将B四主题/R1–R16作者证据与Suitable历史负样本、关系使用、负向梯度、W001群体/负集合、W003正负角色、W004成员辅助及节点效用邻近诊断交叉映射。

- 作者证据按关系/角色、候选/参与、负表示构造、多目标组织四主题整理，区分作者消融、整体结果、代码事实、评价协议和部分/邻近证据。
- Suitable实验区分negative_effects、negative_updates、negative-routing、cora-relations-training旧负关系实验、W001 R24/R25、W001群体竞争、W003、W004和POT邻近诊断。
- 关键认识：关系依据不是语义真值；候选、active、anchor/key、分母与负表示不同；复杂集合组织必须超过简单替代；正目标与负库用途不对称；负权/梯度变化不自动改善冻结分类。
- 重要协议边界：单encoder seed与分类划分不等价；历史test-guided development不称盲测；不同readout、训练预算和基线不跨协议排名。

B-S3.3目标完成；下一项B-S3.4为纯文献整体知识综合，不使用项目实验、不输出发展入口。该项现已完成。

#### W005-B S3.4完成：B方向纯文献整体知识综合（2026-11-29）

[B-S3.4固定报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/W005_B_STAGE3_SYNTHESIS_2026-11-29.md)。此前已有一份S3.4报告把综合写成发展入口并混入项目实验，现已删除并重做。

新报告只使用B-S3.1统一学习过程地图、S3.2四主题比较、B R1–R16和单篇方法文档。它将关系证据、候选与实际参与、负对象表示、多目标组织放回完整节点级GCL过程，解释四主题之间的依赖、梯度路径、动态变化和最终读出。

**范围边界：** 不使用项目历史实验或事后标签诊断；不输出发展入口、候选方法、优先级或实验安排。该报告形成时B方向阶段3完成后不自动启动W005总体R3；用户已于2026-11-29随后认可开展多轮开放式R3，具体接续以当前STATE顶部为准。


#### W005总体整合第二轮：B/E/F交叉学习组织与发展入口（2026-11-29）

[固定报告](W005_INTEGRATION_R2_CROSS_DIRECTION_LEARNING_ORGANIZATION_2026-11-29.md)。本轮读取B当前STATE及S3.1地图、S3.2主题一至四报告，E阶段3综合和F-S3.2 R3综合；并复用Suitable固定历史结果。

- 将B、E、F定位为完整GCL过程中的三个互补观察轴：B追踪负对象、候选与实际参与；E研究群体/成员/子图/上下文对象及关系来源；F研究学习任务、梯度协调、训练过程和最终readout。
- 建立统一交叉过程图：输入/关系来源、节点与对象角色、比较任务、候选与负对象构造、目标组合、训练更新/反馈、最终冻结读出。
- R2当时曾提出四个跨方向发展入口；根据2026-11-29用户最新反馈，这四个入口仅保留为历史分析记录，已撤回为当前研究框架，不作为R3任务或方法候选。
- 交叉Suitable正反证据：上下文正目标有Cora十种子+0.4746pp；负库同样改动没有对称收益；群体成员收益依配置变化；复杂负集合未稳定超过简单替代；关系条件目标改变梯度但未超过统一目标；成员辅助与自身属性辅助差距很小。
- **状态边界：** R2完成阶段性跨方向综合，但B-S3.3作者/项目证据整合尚未完成，故W005总体综合仍未最终完成。下一项B-S3.3；随后总协调开展R3并判断是否进入具体方法发展。

#### W005总体整合第一轮：B/E/F完整GCL学习过程交叉地图（部分）
[固定报告](W005_INTEGRATION_R1_B_E_F_CROSS_PROCESS_MAP_2026-11-28.md)。本轮读取B@2299cb4f、E@7130af8f、F@3f182655三个子分支最新STATE，并复用B-S3.1、E内部整合R1/R2及F-R25当前方法地图。

- B提供负关系证据、候选池/active集合、anchor/key角色、负表示构造及多负比较组织；
- E提供群体/成员对象、多层次表示及其在节点任务中的作用；
- F提供任务组织、表示职责、共享梯度、权重/调度和最终读出。
- 建立了完整GCL过程中的交叉位置：输入/关系来源、节点表示、群体/成员对象、候选与实际参与、对比任务、梯度反馈和最终读出。
- 当前为部分整合：E已达到方向内部整合质量；B主题三第二轮进行中；F完成R29覆盖复核，准备进行方向内部整合。B/E/F阶段可以不同步，不能把F方向内部整合等同W005跨方向最终综合。

B/E/F持续积累了单篇方法资产和专题报告；main的SHARED_METHOD_DEVELOPMENT已同步吸收至W005-F R28。尚未进行新的W005整体实质综合或正式方向选择。总协调后续记录读取的子分支版本、吸收的关键认识、遗漏与补充任务；原始证据保留在源分支。W001–W004和历史Suitable结果仍为共同知识，不重置其工作状态。

## 历史研究成果（保留原判断及时间边界）

> **R4 后用户反馈（2026-11-28）**：原研究兴趣较广，但近期实际构思陷入局部。R1–R4虽分别研究混合负对象、共同任务、跨成员判别和成熟框架发展，实际均较集中于群体成员/竞争；R4选择完整方法的进步应保留，但不将gCooL或任何已有原型当后续默认路线。下一轮应在构思入口上主动横向拓展，兼顾假负识别与利用、有效困难负、多个负对象的竞争组织、多层次表示及学习任务等不同研究兴趣，不要求将它们都解释为群体关系。少量成熟方法精读是单个入口的研究深度，而非整个W005的研究边界。可先从实质不同的完整学习方式中自主选择有价值的少数进行发展，允许各思想独立或自然交叉；不要求每轮覆盖全部兴趣、不重新开展大规模文献综述、不强行固定分工或新阶段。此前gCooL/GraphECL等完整方法研究成果保留，可按价值调用或以后深化。本次为局部研究反馈及接续调整，不新增研究轮次、正式排除、实验或全局规则。

[第4轮：从gCooL与GraphECL完整框架发展方法](W005_R4_MATURE_FRAMEWORK_DEVELOPMENT_2026-11-28.md)。按用户要求先读两篇完整原文的机制/消融/读出及作者公开代码，再构思。gCooL原论文节点/DeCA/社区三项及WikiCS消融支持联合学习；代码存在detach分配、实际成员均值、单方向重复、社区项早期退场、真实类数附近设K和test最大值评价边界。GraphECL原跨模型邻域正与两类负及MLP读出，代码实际负分区索引/方向不同，两个编码器共同训练；Suitable固定结果每图一encoder seed，不可排名。具体发展A：保留gCooL节点对比与DeCA，替换社区对比为软群体参照组织实际节点的两级竞争；由群体间概率与组内真实节点条件概率共同识别实际节点，最终仍读GCN。无标签粒度定K、保留普通真实节点负，说明普通softmax退化及历史条件任务近邻。B：GraphECL从其实际负职责出发，将原GNN内负作用发展为完整GNN实例对比、保留跨模型邻居学习，联合读出但与历史多来源接近；不强行组合。A优先深化，未确认独立论文贡献或分类收益。未训练/运行作者代码/穷尽近邻。当前4轮，不另开方式复盘。

### 历史 R3

[第3轮：负样本关系的可复用判别学习](W005_R3_REUSABLE_NEGATIVE_DISCRIMINATION_2026-11-28.md)。暂离混合学习，围绕多个实际负关系共享判别依据开展方法发展。选定可具体判断的完整原型：真实负参考对(i,j)提供同一比较依据h_i-h_j，利用原图属性/结构相关成员U/V（排除端点/重叠/明显歧义）对多个其他实际成员对作相对判别；原完整节点对比和真实负库保留，训练后只冻结同一H。不是新的负权、几何方向对齐或固定伪类学习；公式等价于正确/交换对应总分的二项对比，核心在负关系组织与共享判别任务。历史W001 support/query是直接思想前身，原型/同关系普通多正等是必要强替代；不能主张首创可复用判别、语义保证或已证分类增量。定向核ProGCL、RELGCL、gCooL、对比特征抑制、WCL、PC-CLIP及DNGCL可见原文/摘要等（详细边界见报告），部分PDF截图失败，未重审作者代码/穷尽查重。未训练或正式选题。当前研究价值：比R1/R2更直接围绕共享线性判别能力，仍需判断用户兴趣及实际独立增量。

### 历史 R2 及用户反馈

> **R2 后用户反馈与独立复核（2026-11-28）**：用户指出具体构思与正常论文思想仍有差距。重新判断：R1/R2具有可实现机制，但仍从机制组合出发，核心学习价值与可归因贡献偏弱。补核[ID-MixGCL](https://arxiv.org/abs/2304.10045)预印本§III-D–F，已有表征混合后投影、混合实例身份目标（Eq8–10/14–19）、近邻LocalMixup及原始跨视图真实候选；作者报告LocalMixup在Cora、RandomMixup在CiteSeer更好（§IV-D3）。这是R2的直接成熟GCL近邻，W004 R7已有核查，R2遗漏，应纠正。R2的Z附加任务实质为该成熟身份混合机制的发展，不宜以此作为新贡献；H关系目标及原完整训练保留有具体差异，但没有建立独立分类价值。R1相关成员混合亦未解决为什么比普通困难负/组均值更有判别价值。本次撤回R1/R2作为优先实验候选的助手建议，不否定宽泛负样本或群体学习，不作正式排除，不自动重启混合变体。后续应直接发展具完整论文思想的学习方式：可从成熟完整方法、重要既有问题或实际学习成果自然产生核心推进，再选择合理实现；无需强求新问题、全新框架或人为复杂化，不将本反馈变成新的固定阶段或穷尽式审查。当前仍为2轮研究，未训练，用户尚未正式选题。

[第2轮：竞争节点共同参与的对比任务](W005_R2_SHARED_COMPETITOR_TASKS_2026-11-28.md)。不默认续接R1构造额外困难负key，直接核Suitable历史10种子匹配角色结果与predictive_gcl.py，明确H关系正目标是可微组合向量替换对角分数（非多正/软标签）；继承原完整Cora H/Z positive-only，参考i-Mix软身份与M-Mix混合anchor，构思相关且存在实例竞争的两节点共同构成query：H对混合关系目标、Z对份额化身份目标，原真实节点任务和最终H不变。该机制仍属混合对比正则化的发展，单次混合query梯度按系数共同作用，不能保证提取共同/独有特征。无新增训练、未证分类增量与独立贡献、未正式选题。优先有限判断实际价值或横向拓展，不围绕原型长期调参。

### 历史 R1
[第1轮：群体构造困难负对象](W005_R1_NEGATIVE_GROUP_MIXING_2026-11-28.md)。恢复main共同证据及定向历史记录，补核ProGCL-mix与M-Mix作者论文方法/实验，后者已多成员混合与邻接先验，不把混合或利用图结构本身当首创。优先研究先以相关负节点构造额外合成对手、后根据当前anchor判断竞争价值，与原ProGCL-mix先按个体可靠困难度筛选后混合、M-Mix混合anchor目标区分。完整原型保留原GCA/ProGCL-mix真实节点任务与H读出，以同预算比较原mix、无结构混合及简单组均值。重点风险是成员同质退化、假负放大和额外负质量解释；未训练、未验证分类效果或发表级独立贡献。用户尚未选择该具体方向。未更改Suitable。

## 接续
以本文件顶部“当前总体研究安排与多对话接续”及[整体研究路线](W005_RESEARCH_ROADMAP.md)为准。子工作独立状态见对应分支；历史候选的建议不作为当前默认待办。总协调维护整体进展与共同判断，按实际成果汇合；详见[LOG](LOG.md)与[RESEARCH_GUIDE](RESEARCH_GUIDE.md)。


### W005-F R24最新进展（2026-11-28）

F分支R24部分完成，固定报告：[R24跨尺度表示职责与多层次任务拓展](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/W005_F_R24_CROSS_SCALE_REPRESENTATION_AND_MULTILEVEL_TASKS_2026-11-28.md)。新增MUX-GCL完整方法文档及h-GCL、UGT-GCL、USAF-GCL证据受限文档；复用E分支Community-CL、MLGCL、DPCAC、MTGCL等和B分支CGDS，DAMR沿用F-R13记录。C3获得实质补强，C4扩展节点/局部/全局与跨层表示证据；C5/C6保持开放。未进入方法构思、整体综合或实验。F下一项为R25。


### W005-F R25最新进展（2026-11-28）

F分支R25部分完成，固定报告：[R25表示空间分工与逐节点邻居正样本拓展](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/W005_F_R25_REPRESENTATION_SPACE_SEPARATION_AND_NODEWISE_POSITIVE_SELECTION_2026-11-28.md)。新增MLG-CPC完整原文研究及GCL-GATH部分证据文档；复用E分支MCGRL及F已有LCN/MUX-GCL/h-GCL等。C3补充分空间表示职责，C4区分prototype/cluster与global/local node对象，C5/C6补充邻居正样本选择与边级增强候选。新增方法均存在明确项目适配边界，未进入方法构思、整体综合或实验。F下一项R26。


### W005-F R26最新进展（2026-11-28）

F分支R26部分完成，固定报告：[R26真实节点负样本下的逐节点关系组织与阶段表示](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/W005_F_R26_NODEWISE_RELATION_ORGANIZATION_AND_STAGE_AWARE_LEARNING_2026-11-28.md)。新增ML²-GCL（ICML2025）、UGCL（IJCAI2025）、M3P-GCL（AAAI2025）、SAGCL（AAAI2026）、GRASS（IJCAI2025）五份单篇资产；复用B分支SGCL和E分支NCLA。ML²-GCL是本轮最接近项目约束的直接节点级方法；UGCL是pair uncertainty跨增强与负样本损失协同的直接候选，K-means簇数待核；M3P-GCL有标签派生view-role，SAGCL为TAG/LLM邻近方法，GRASS使用node-attribute而非传统node-node负。C3/C4/C5/C6均有增量但未覆盖充分。F下一项R27；未进入方法构思、整体综合或实验。


### W005-F R27最新进展（2026-11-28）

F分支R27部分完成，固定报告：[R27节点身份与群体级判别任务的共同组织](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/W005_F_R27_NODE_AND_COMMUNITY_TASK_ORGANIZATION_2026-11-28.md)。新增SCGAT（2026）部分证据资产；复用E分支IGCL-CS、gCooL、DPCAC、GraphAD-CMCL、CCCL等主文档；复核cMLPs（F-R13筛查）。R27发现群体任务与节点负样本之间存在不同取舍：gCooL/DPCAC保留真实节点负但原配置依赖真实类别数；IGCL-CS用METIS分区比例避免真实类数，但以群体centroid竞争替代节点负；SCGAT可能有node InfoNCE与node-community CE并存，但负池/K规则待核。IGCL-CS新代码审计已补回E分支主文档，发现target EMA更新方向与论文相反。C3/C4/C5有增量，C1–C6仍不宣布覆盖充分。F下一项R28；未进入方法构思、整体综合或实验。


### W005-F R28最新进展（2026-11-28）

F分支R28部分完成，固定报告：[R28未知K、真实节点负样本与多层次对象任务](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/W005_F_R28_UNKNOWN_K_AND_MULTILEVEL_NODE_CONTRAST_2026-11-28.md)。新增RGC（ACM MM2023）、MHGC（IPM2025）、RCLG（IJCAI2026）三份单篇方法文档；复用E分支S3-CL，补核其真实节点负样本从不同DPMM伪原型节点中采样、node-to-prototype语义目标和linear evaluation。修正R27“未知K+真实节点负样本没有已核先例”的过宽结论：S3-CL论文已提供该组合，RGC提供RL动态K与node InfoNCE的另一机制。RCLG区分prototype attention上下文与独立prototype contrast，MHGC补充node/node-subgraph/subgraph-subgraph对象级任务。F下一项R29；未进入方法构思、整体综合或实验。


### W005-F R29最新进展（2026-11-28）

F分支R29部分完成，固定报告：[R29定向覆盖补强与阶段重新评估](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/W005_F_R29_TARGETED_COVERAGE_AND_STAGE_REASSESSMENT_2026-11-28.md)。新增HALO（IJAR2026）、CGWD（KBS2026）、MSCH（ASOC2026）三份单篇方法文档。HALO展示cluster assignment关系调节node-level pair logits并保留真实节点负；CGWD展示node/cluster双层对比但以centroid替代传统节点负；MSCH展示graph-to-node与node-to-node任务分阶段加入，但负池/K/冻结读出仍待核。R29重新判断F已具备进入方向内部整合的知识基础，但C1–C6并不宣称覆盖充分。F下一项F-S3.1：建立统一学习任务地图；不再默认宽泛论文搜索，不进入方法构思、选题或实验。


### W005-F F-S3.1 R1最新进展（2026-11-28）

F方向内部知识整合第一轮已完成。固定报告：[统一学习任务地图骨架与代表方法压力测试](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/W005_F_S3_1_R1_MAP_SKELETON_AND_PRESSURE_TEST_2026-11-28.md)；配套矩阵：[任务—机制对应矩阵](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/W005_F_S3_1_R1_TASK_MECHANISM_MATRIX_2026-11-28.md)。R1测试8种主要方法并调用E分支gCooL补充，确认比较对象、候选/实际分母、pair权重、独立任务、节点参与、时间课程、参数更新和最终readout必须分别记录。地图骨架初步通过压力测试，但尚未映射F全部资产。下一项F-S3.1 R2全量映射，不进入F-S3.2、方法构思、选题或实验。


### W005-F F-S3.1 R3最新进展（2026-11-28）

F已完成统一学习任务地图反向压力审查。固定报告：[R3反向压力审查](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/W005_F_S3_1_R3_REVERSE_PRESSURE_AUDIT_2026-11-28.md)。审查使用R2唯一全量矩阵及多种差异明显的方法，确认R1七环节骨架无需新增顺序阶段；补强anchor/key/context角色、目标来源与梯度路径、任务间耦合形式，并补充N-edge/N-feature负对象子类。R1–R3完成，下一项F-S3.2不同学习组织方式实质比较。未新增论文、选题或训练。


### W005-F S3.2 R1/R2最新进展（2026-11-29）

- [F-S3.2 R1：学习对象与关系信息作用位置比较](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/W005_F_S3_2_R1_TASK_OBJECTS_AND_RELATION_CONTROL_COMPARISON_2026-11-29.md)：区分同一身份任务跨表示执行与真正改变比较对象的多粒度任务；并区分群体关系过滤负候选、改变pair贡献、增加独立群体目标、逐节点任务路由和替代真实节点负。
- [F-S3.2 R2：训练协调、梯度路径与最终读出比较](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/W005_F_S3_2_R2_TRAINING_COORDINATION_GRADIENT_PATH_AND_READOUT_2026-11-29.md)：比较独立loss联合反传、共同分母、E/M交替、EMA/target、全局任务权重、共享encoder梯度协调、block级时间分配、独立任务训练后融合，以及训练辅助分支如何影响最终冻结表示。
- R2复用B分支主题四的梯度/消融研究和E分支gCooL、FOSSIL、MUSE、ASP等完整资产，交叉Suitable历史W003/W004结果。主要判断：共享encoder不意味着所有loss都直接更新encoder；target/teacher不等于第二个独立任务；任务权重、梯度协调与时间分配是不同控制；最终readout必须独立核对。没有证据支持多目标普遍互补或普遍冲突。
- 下一项F-S3.2 R3：将R1/R2放在完整GCL学习组织中综合比较，交叉作者消融与Suitable历史证据，形成有依据的可发展入口；不扩展论文池、不自动选题、不启动训练。


### W005-F F-S3.2 R3最新进展（2026-11-29）

F方向内部实质比较R1–R3全部完成。固定报告：[F-S3.2 R3完整学习组织综合与作者/项目证据交叉判断](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/W005_F_S3_2_R3_INTEGRATED_LEARNING_ORGANIZATION_AND_EVIDENCE_2026-11-29.md)。

R3将R1的学习对象/关系信息作用位置与R2的训练协调/梯度/readout放回完整GCL过程，形成五种实质不同的学习组织：同一身份任务跨表示执行；身份与群体/上下文任务共同训练；关系反馈改变节点比较；任务权重/梯度/时间协调；独立任务预训练后迁移估计与融合。

形成四个有依据的发展入口：节点身份竞争与关系信息协同；节点身份与群体/上下文任务的梯度协作；多表示来源、任务职责与最终冻结表示；多任务协调与训练过程组织。作者消融支持具体配方而非普遍多任务互补；Suitable历史同时保留H/Z及上下文正目标正面结果和W001/W003/W004反例。未提出具体方法、未正式选题、未修改Suitable或训练。

**W005下一步：** 将F方向综合与E阶段3完整综合、B当前S3.2成果共同汇合，更新W005整体知识地图和跨方向发展入口；B仍在进行主题三研究，不等待其完全结束才整合成熟的E/F成果。用户决定是否进入具体方法发展或实验。
