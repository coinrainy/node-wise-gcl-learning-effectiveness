# W005研究指南

**当前状态（2026-12-02）：** 本轮在纠正传统节点负样本机制理解后，继续研究TriCL、H²CL、FOSSIL在普通图局部群体构造和成员学习上的可迁移设计。当前形成一项具体增量方向：在FOSSIL的FGWD局部子图匹配中，以局部上下文条件下的成员质量替代均匀OT边缘分布，同时保持原节点级InfoNCE不变。H²CL提供成员异质性参与群体表示形成和双向传播的依据，但没有把成员权重用于节点负样本。详见[本轮报告](method-conception/independent-conception-07-member-aware-subgraph-transport-2026-12-02.md)。

本指南用于恢复W005当前研究状态、查找阶段1成果并保持后续研究连续性。它不替代main的共同研究规则和项目任务定义，也不自动启动下一阶段。

## 1. 权威入口与恢复顺序

新对话先阅读：

1. main [AGENTS.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/AGENTS.md)：共同研究协作规则；
2. main [RESEARCH_TOPIC.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/RESEARCH_TOPIC.md)：项目目标和正式约束；
3. main [STATE.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/STATE.md)：项目级工作状态；
4. 本分支 [STATE.md](STATE.md)：W005当前状态；
5. [research/README.md](README.md)：W005成果导航；
6. 根据具体任务进入相应总体报告、专题报告或单篇方法文档。

**职责区分：**
- main AGENTS：共同研究规则；
- main RESEARCH_TOPIC：项目目标和正式任务约束；
- W005 STATE：W005当前状态；
- 本README：研究资料导航；
- LOG：按时间记录研究过程；
- archive：已退出当前工作入口的历史材料。

发生状态冲突时，以main最新共同指导、用户最新决定和W005 STATE为准。

## 当前方法研究方式与资料边界

本阶段的任务是利用已有知识主动构思和发展GCL方法，而不是继续扩展文献综述、研究问题清单或候选排查。

- 主要知识来源为W005-B、W005-E的论文资产、单篇方法文档、方向综合，以及W005已完成的B×E研究报告；阶段1总体GCL研究认识可按需作为一般知识参照。
- 论文资产是研究知识库，不是必须逐项完成的检查清单。根据当前构思需要调用相关论文，理解其设计动机、完整学习过程、前序关系、保留机制和实质改动；必要时回到原文、补充材料或作者代码。
- 方法构思与文献研究交替推进。允许从成熟方法出发发展、迁移、重新组织或改变学习环节；不要求先证明研究空白，也不要求先穷尽文献。
- B、E可以分别发展，也可以自然交叉；不把二者当作必须拼接的模块，不把此前六类交叉观察或已撤回候选作为构思边界。
- 不将具体节点例子、公式、候选数量、简单替代检查或完整近邻审查设为每轮固定要求；根据实际思考需要选择表达和核查深度。
- 当前W005不调用W001–W004历史研究、Suitable项目历史实验，也不通过main的SHARED_METHOD_DEVELOPMENT或其他汇总材料间接引入这些内容。
- 不修改Suitable、不启动训练；新实验须经用户明确授权。


## 当前开放式方法构思与研究判断（2026-12-02）

### 保留的开放思路

- **路线A：节点特定的比较粒度选择。** 不同节点采用不同粒度的上下文对象参与额外比较。报告：[路线A](method-conception/independent-conception-02-node-adaptive-comparison-granularity-2026-12-02.md)。
- **路线B：节点对的多尺度上下文关系轨迹。** 考察同一anchor与候选真实节点在不同上下文尺度下的关系如何出现、持续、减弱或冲突。报告：[路线B](method-conception/independent-conception-03-multiscale-context-relation-trajectory-2026-12-02.md)。

两条路线保留为开放思路，不设强制排名。

### C05的状态：暂停

此前提出“成员贡献同时影响群体表示和节点级负样本作用”。该联动是研究者自己的假设，成员贡献与anchor—候选节点负向作用之间没有天然映射；仅保持负样本非零权重也不等于保留传统节点实例对比机制。因此C05不作为当前方法路线，报告保留为历史构思：[C05报告](method-conception/independent-conception-06-negative-mechanism-correction-and-method-rationale-2026-12-02.md)。

### 当前具体发展方向：成员贡献条件下的子图运输匹配

本轮重新比较TriCL、H²CL和FOSSIL，并定向检查FOSSIL/H²CL作者实现后，形成一个更直接的增量改进假设：

**在FOSSIL的局部子图FGWD匹配中，将均匀OT成员质量改为局部上下文条件下的成员质量，同时保持原有节点级InfoNCE完全不变。**

设计依据：
- FOSSIL在普通图中以中心节点采样局部子图，使用FGWD联合比较成员特征和子图内部结构，并独立保留节点级InfoNCE；作者实现中的OT边缘分布对每个子图成员采用均匀质量。
- H²CL说明同一群体内部的成员贡献可以不同，并在节点→超边、超边→节点两个方向使用不同的归一化权重；但其成员权重没有直接修改节点负样本。
- TriCL说明节点、群体和成员关系可以承担不同学习任务，但其成员级目标依赖原生超边成员关系，不应直接照搬到任意ego-subgraph。

当前研究者提出的改动只发生在子图级FGWD的OT边缘分布：局部成员质量决定其在子图匹配中承担的质量。它不改变节点级正样本对应、负样本候选、分母或logit权重。成员质量仍是待定义、待验证的设计，不是FOSSIL/H²CL已有实现。

若以FOSSIL为实现基础，应保留原版FOSSIL的全图节点级InfoNCE；FOSSILv2将节点级负样本候选限制为采样子图节点的并集，会改变节点负样本池，不符合当前保留原始负样本竞争方式的要求。

报告：[成员贡献条件下的子图运输匹配](method-conception/independent-conception-07-member-aware-subgraph-transport-2026-12-02.md)。

### 实现时需要解决的问题

- 普通图局部子图的采样范围、大小和中心节点对应；
- 成员质量采用原始属性、学习表示还是属性—结构共同依据；
- 同一正向子图对是否使用共享成员质量；
- 质量分布如何归一化并避免集中到极少数成员；
- 成员质量是否与FGWD已有特征成本重复；
- 非均匀边缘分布对运输计划和成员梯度的实际影响；
- 子图负样本重叠及计算复杂度；
- 群体任务是否真正改善冻结节点表示。

### 传统节点级负样本机制要求

- 不把“其他真实节点仍在分母且权重非零”称为完整保留传统节点负样本机制。
- 默认保留所继承基线的节点级正样本对应、负样本候选来源及原始竞争方式。
- 当前子图成员质量只作用于FGWD，不作用于节点级InfoNCE。
- 若未来研究改变节点负样本候选、正负角色、logit权重或分母结构，应明确承认负样本机制已经改变。

### 研究判断原则

- 不要求机制完全首次出现，允许基于成熟方法作有动机的增量改进。
- 论文相似机制是设计依据，不是自动否定理由。
- 不把自己提出的机制联动当作论文已经证明有效。
- 重点理解论文为什么这样设计、作者消融支持什么、实际实现和最终读出如何作用。
- 不因“额外价值”或“创新空白”反复设门槛；先把学习机制和实现逻辑弄清楚。

### 资料与实验边界

- 以W005-B、W005-E、阶段1总体认识和B×E已完成研究为主要基础；根据问题回到原文和作者实现。
- 不调用W001–W004历史研究或Suitable历史实验。
- 不读取、不引用、不延续此前open-method-development下旧R01–R08具体报告及候选。
- 不修改Suitable，不启动训练。

## 2. 阶段1的最终成果

阶段1已完成并关闭。当前权威总体认识是：

[W005阶段1总体GCL研究认识（修订整合版）](stage1/final-overall-gcl-understanding-2026-11-29.md)

最终验收依据和用户确认记录：

[W005阶段1最终验收意见](stage1/final-acceptance-review-2026-11-30.md)

阶段1主要成果包括：
- 六项专题的第一轮跨论文综合；
- 七类GCL研究问题入口；
- 六层完整学习过程观察框架；
- 跨专题关系整合与剩余资产核查；
- 重点前序关系和贡献边界的定向审计；
- N专题R7-6独立审查与差异校正；
- 总体独立反向审查和最终验收。

六项专题的职责：
- N：负样本学习；
- R：正向关系与节点关系学习；
- G：比较对象与学习粒度；
- V：多视图与表示来源；
- T：多任务与训练组织；
- O：对比目标与替代自监督目标。

六项专题是论文知识的组织方式；七类问题入口用于理解研究问题；六层学习过程用于比较完整机制。三者不是互斥分类，也不是一一对应关系。

## 3. 主要资料入口

### 总体认识与问题地图

- [总体GCL研究认识](stage1/final-overall-gcl-understanding-2026-11-29.md)
- [GCL研究问题地图](stage1/gcl-research-problem-map-2026-11-29.md)
- [研究问题之间的联系与区别](stage1/gcl-research-problem-relationships-2026-11-29.md)
- [跨专题交叉关系](stage1/cross-topic-interaction-map-r1-2026-11-30.md)
- [总体认识覆盖导航](stage1/final-coverage-map-2026-11-29.md)

### 六项专题

- [N：负样本学习R7-6差异校正版](stage1/topic-n-negative-learning-r7-6-blind-review-revised-2026-11-30.md)
- [R：正向关系与节点关系](stage1/positive-relation-and-node-relation-lineages-2026-11-30.md)
- [G：比较对象与学习粒度](stage1/group-member-and-multigranular-development-lineages-2026-11-30.md)
- [V：多视图与表示来源](stage1/multi-view-and-representation-source-lineages-2026-11-30.md)
- [T：多任务与训练组织](stage1/multi-task-and-training-organization-lineages-2026-11-30.md)
- [O：对比目标与替代自监督目标](stage1/contrastive-and-alternative-objectives-lineages-2026-11-30.md)

### 论文与证据

- [202篇论文身份台账](stage1/all-papers-review-register-2026-11-29.md)
- [B资产索引](W005_B_DEDUPLICATED_ASSET_INDEX_2026-11-29.md)
- [E资产索引](W005_E_DEDUPLICATED_ASSET_INDEX_2026-11-29.md)
- [F资产索引](W005_F_DEDUPLICATED_ASSET_INDEX_2026-11-29.md)
- [R3-6 R10关系核查](stage1/r3-register-reconciliation-r10-dcln-ggd-dgi-mvgrl-2026-11-30.md)

### 独立审查

- [N专题R7-6差异校正版](stage1/topic-n-negative-learning-r7-6-blind-review-revised-2026-11-30.md)
- [总体独立反向审查报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-stage1-independent-review/research/W005_STAGE1_OVERALL_INDEPENDENT_REVERSE_REVIEW_R1_2026-11-30.md)
- [总协调反向自查（非盲审）](stage1/coordinator-reverse-review-2026-11-30.md)

## 3.1 论文价值与研究问题判定

后续识别研究机会时，必须区分研究主题、真实研究问题、研究机会和论文方向。不能因某类方法已存在就认定存在研究空白，也不能因某种机制尚未使用就制造问题。

项目级判定标准见main [AGENTS：论文价值与研究问题判定](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/AGENTS.md#论文价值与研究问题判定)。核心是说明具体学习困难、已有完整方法的实际覆盖、尚未充分处理的能力、自然完整的方法发展方式，以及通过冻结节点表示分类验证其价值的路径。

RQ1阶段的初步问题地图不等于研究机会清单。中性复核时应允许保留、改写、合并、拆分或撤回问题，不预设优先级；不得把问题存在直接升级为创新空白或可发表方法。

## 4. 证据与术语要求

后续使用阶段1成果时，继续区分：
- **论文事实**：论文正文、公式、算法和实验设置明确描述的内容；
- **作者实现**：公开代码实际执行的操作；
- **作者实验**：作者在其数据和评价协议下报告的结果；
- **研究者分析**：对机制、关系、梯度和贡献边界的独立解释；
- **未知/资料受限**：现有材料不能确认的内容。

代码静态阅读不称为运行复现；作者整体实验结果不自动证明某个组件的独立因果作用；202篇论文身份登记不代表同等深度的全文和代码审计。

术语应跟随论文和实际机制。不要把anchor、query、key等词当作所有GCL方法的通用字段；优先使用节点、正负样本、比较对象、邻域、群体、子图、损失、参数更新和最终读出等清楚表述。

## 4.1 W005当前资料使用边界

W005当前方法研究只使用W005-B、W005-E论文资产及W005自身已经形成的相关研究报告；阶段1总体GCL研究认识和论文台账可按需参考。

**当前不调用：**
- W001–W004历史研究、方法报告和实验复盘；
- Suitable项目历史实验、训练结果和诊断材料；
- main的SHARED_METHOD_DEVELOPMENT及其他间接汇总上述历史内容的文件。

这项边界只适用于W005当前方法研究，不改变其他W分支的资料规则，也不删除或修改相关历史资产。若用户以后明确调整资料范围，再按新要求更新。

## 5. 阶段1资料边界的适用范围

阶段0规定的W001–W004/Suitable资料隔离，是阶段1的阶段性来源边界。阶段1已经关闭，该隔离规则不再限制后续研究。

后续研究中，应根据当前共同研究问题和证据需要决定：
- 是否以及如何使用W001–W004的历史研究；
- 是否需要调用Suitable中的既有实验；
- 哪些论文、作者代码和外部方法需要补充；
- 哪些项目约束保持不变，哪些需要重新讨论。

不能未经判断就把历史研究全部当作证据，也不能因阶段1曾隔离它们而永久排除。

## 6. 当前工作与成果入口

**当前工作：开放式GCL方法构思与发展。** 目标是把已有论文积累转化为方法理解、研究直觉和完整学习方式，而不是再次建立问题地图或不断排除候选。

主要资产入口：

- [B方向STATE与方法索引](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/phase2/w005-b-negative-learning/research)
- [E方向STATE与方法索引](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/phase2/w005-e-group-learning/research)
- [阶段1总体GCL研究认识](stage1/final-overall-gcl-understanding-2026-11-29.md)
- [B×E交叉研究与方法比较R01–R11](README.md#当前工作开放式gcl方法构思与发展)

当前不预设具体研究问题、方法框架、默认底座或候选数量。可以从B或E单独发展，也可以在实际学习机制之间发现联系后自然交叉。方法构思可以先于完整文献审查；当某个思路需要进一步理解时，再定向调用论文资产并修订。

研究记录继续区分论文事实、作者实现、作者实验、研究者分析和待验证假设。未授权前不修改Suitable、不启动训练。


## 2026-12-02 独立重启 R01 最新状态

本轮已完成两种中间层成员学习任务的完整过程比较，详见 [独立重启 R01 报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/open-method-development/independent-restart-r01-intermediate-layer-member-learning-2026-12-02.md)。

当前暂定优先发展“成员对中心节点中间表示的实际影响分布”：对每个局部成员计算移除其消息前后的中间表示变化，将变化量归一化为成员影响分布，并在两个图观察间保持该分布稳定。最终层仍使用标准节点级 InfoNCE 和全部节点级负样本。中心—成员相似度分布路线保留为参照，不直接与影响分布路线拼接。

下一步应进一步论证成员影响分布是否提供独立于节点级 InfoNCE 和中心—成员相似度分布的训练信号，重点检查成员冗余、分布退化、共享编码器梯度冲突及不同消息聚合方式下的适用性。不启动训练，不调用 W001–W004 或 Suitable 历史材料。
