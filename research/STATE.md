# Current Research State — W005

- 更新日期：2026-11-30
- 分支：`phase2/w005-open-gcl`
- 当前状态：**阶段0、阶段1已完成；W005-RQ1第一轮问题识别已完成，形成三条问题线索；当前继续深化问题档案，尚未确定正式选题或方法。**

## 1. 项目目标

面向真实同配属性图上的无监督节点级图对比学习，发展具有独立研究贡献、能够改善冻结节点表示分类效果的完整GCL方法。项目目标和正式约束以main的[RESEARCH_TOPIC.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/RESEARCH_TOPIC.md)为准。

当前尚未确定正式研究问题、方法框架、默认底座或实验协议。阶段1关闭不自动推出选题、方法或实验；当前处于W005-RQ1持续研究，R01已完成，下一项工作为R02问题深化。

## 2. 当前研究组织与工作状态

阶段0（研究边界与资料约定）已完成；阶段1（总体GCL研究认识）已于2026-11-30通过验收并正式关闭。

原阶段2—5分别涉及研究问题发现、完整方法发展、实验验证和研究方向判断。这些工作职责继续保留，但**不再作为必须依次完成的严格阶段**。后续以具体研究问题或一组紧密相关的问题为工作单位，在问题识别、已有方法比较、完整方法发展、机制/实验取证和研究判断之间往返推进。

| 工作环节 | 主要任务 | 推进方式 |
|---|---|---|
| 问题识别 | 确认真实存在的GCL学习问题及其对节点表示的潜在影响 | 从已有研究和证据出发，不从缺失模块制造问题 |
| 解决方式比较 | 比较相关完整方法、前序关系、保留机制和实质改动 | 按问题定向核查，不重新逐篇精读全部论文 |
| 方法发展 | 在成熟有效的学习方式上发展完整GCL方法 | 不预设框架、底座或创新位置 |
| 机制与实验取证 | 核查核心学习行为、实现、梯度路径、简单替代和最终读出 | 根据不确定性决定；新训练仍需用户授权 |
| 研究判断 | 继续、修订、返回问题分析或暂停具体方案 | 不把具体实现失败扩大为方向失败 |

**当前工作：W005-RQ1——研究机会识别。** R01已形成三条问题线索：节点身份区分与关系学习、负样本集合整体竞争、上下文/多粒度任务对最终节点表示的作用。另将多任务协调保留为交叉问题。它们均不是最终选题或方法候选。

## 3. 阶段1完成了什么

### 3.1 总体研究认识

当前权威成果为[阶段1总体GCL研究认识（修订整合版）](stage1/final-overall-gcl-understanding-2026-11-29.md)。

它明确区分三套互相关联但职责不同的结构：

- **六项专题**：组织已有论文知识——N负样本学习、R正向关系、G比较对象与学习粒度、V多视图与表示来源、T多任务与训练组织、O对比及替代自监督目标。
- **七类研究问题入口**：帮助理解作者实际在解决什么问题。
- **六层学习过程**：从图观察、关系依据、学习对象、目标表达、参数更新到最终读出，比较完整方法改变了什么。

三套结构不是互斥分类，也不是一一对应关系；六层学习过程是分析视角，不是固定模型框架。

### 3.2 主要研究成果

- 六项专题均已完成第一轮跨论文机制综合。
- 已建立GCL实际研究问题地图及问题之间的联系、区别和贡献形成逻辑。
- 已完成跨专题交叉整合，并核对77项没有五项专题报告直接链接的台账入口。
- R3-1至R3-5完成主要发展关系和贡献边界的第一轮审计；R3-6 R1至R10完成定向前序关系核查。
- N专题R7-6先独立形成初稿，再与R7-2至R7-5比较并完成差异校正。
- 总体独立反向审查已在独立分支完成；其发现已与总协调自查比较，并纳入总体认识和导航修订。
- 最终验收意见已获用户确认，阶段1正式关闭。

### 3.3 主要成果入口

| 用途 | 当前权威文件 |
|---|---|
| 总体认识 | [总体GCL研究认识](stage1/final-overall-gcl-understanding-2026-11-29.md) |
| 最终验收 | [阶段1最终验收意见](stage1/final-acceptance-review-2026-11-30.md) |
| 论文身份与专题进度 | [202篇论文台账](stage1/all-papers-review-register-2026-11-29.md) |
| 总体覆盖导航 | [B/E/F资产覆盖导航](stage1/final-coverage-map-2026-11-29.md) |
| 研究问题 | [GCL问题地图](stage1/gcl-research-problem-map-2026-11-29.md) · [问题关系](stage1/gcl-research-problem-relationships-2026-11-29.md) |
| 跨专题整合 | [交叉关系图](stage1/cross-topic-interaction-map-r1-2026-11-30.md) |
| N专题最终审查 | [R7-6差异校正版](stage1/topic-n-negative-learning-r7-6-blind-review-revised-2026-11-30.md) |
| 总体独立审查 | [独立反向审查报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-stage1-independent-review/research/W005_STAGE1_OVERALL_INDEPENDENT_REVERSE_REVIEW_R1_2026-11-30.md) |
| RQ1第一轮问题档案 | [R01：研究机会识别](rq1-r01-problem-opportunity-map-2026-11-30.md) |
| 过程记录 | [LOG](LOG.md) |

六项专题报告、R3-6 R1至R10报告及B/E/F单篇资产索引，统一见[research/README.md](README.md)。

## 4. 论文资产与证据边界

- B/E/F分支去重后共有213项本地资产入口；合并跨分支重复后形成203个身份组，其中202个论文身份和1项H/Z内部资产。
- 202篇论文均已登记，并有N/R/G/V/A/T/O/X八个暂定检索主入口。
- 这不代表202篇论文均已完成同等深度的正式全文、补充材料、作者代码和前序关系审计。
- R3-6是重点关系的定向核查，不是202篇论文的完整引用谱系。
- 作者代码静态检查不等于运行或复现；作者实验不自动证明某个组件的独立因果作用。
- 当前总体认识是现有B/E/F资产范围内的系统化第一轮研究认识，不是GCL领域穷尽性综述。

具体论文事实、作者实现、作者实验和未知事项，以对应单篇方法文档、专题报告及原始来源为准。

## 5. B/E/F三个研究分支

三个分支已完成当前阶段的方向内部研究，作为W005的原始知识资产入口保留；不因阶段1关闭而自动重启。

| 分支 | 研究范围 | 入口 |
|---|---|---|
| B | 负样本学习 | [B STATE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/STATE.md) · [B方法索引](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/README.md) |
| E | 群体、成员与多粒度对象 | [E STATE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/STATE.md) · [E方法索引](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/README.md) |
| F | 学习任务与训练组织 | [F STATE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/STATE.md) · [F方法索引](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/README.md) |

## 6. 当前项目约束与尚未作出的决定

项目目标和正式约束继续以main的[RESEARCH_TOPIC.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/RESEARCH_TOPIC.md)为准。本次研究组织调整不修改项目目标或正式决策。

当前继续保持：
- 面向真实同配属性图的无监督节点级GCL；
- 预训练不使用真实标签、真实类别数或标签派生监督；
- **暂时保留传统节点级负样本机制这一正式项目约束**，但不把它作为理解领域文献的筛选条件；是否调整，待具体研究问题和证据明确后再讨论，由用户决定；
- 主要评价冻结编码器后的节点表示及线性分类；
- 预测、遮蔽重建不作为核心学习任务，图增强不作为默认创新入口；
- 不指定GRACE或其他方法为默认开发底座。

目前仍未确定具体研究问题、最终方法、方法底座、数据集组合、编码器、训练预算、随机种子和完整实验协议。本次调整**不授权新的Suitable训练**。

## 7. 资料使用与研究连续性

阶段0关于W001—W004/Suitable资料隔离的约定，是阶段1的阶段性来源边界，阶段1结束后不再构成永久禁令。

- **当前W005-RQ1**先以阶段1总体认识、专题报告、问题地图、论文台账及B/E/F源资产为主要起点，避免被过去项目候选或实验结果预先牵引。
- 当具体研究问题形成后，按需调用W001—W004的历史方法、正式决定和原始证据，检查重复构思、有效机制及重要反例；不要求先恢复全部历史研究。
- Suitable只在具体问题与历史实验有明确联系时定向调用，核实代码版本、配置、数据划分、种子、读出和测试集使用历史；历史项目结果不自动证明新方法有效。
- 需要外部补充时，围绕明确的证据缺口检索，不重新建立大而全的论文库。
- 始终区分论文事实、作者实现、作者实验、项目实验、研究者分析和待验证假设。

### 当前工作：W005-RQ1 研究机会识别

R01已完成第一轮问题识别，详见[RQ1 R01研究机会档案](rq1-r01-problem-opportunity-map-2026-11-30.md)。当前形成三条问题线索，并将多任务协调保留为交叉问题：

1. 节点身份区分与节点关系学习如何共同发挥作用；
2. 负样本集合如何形成有效的整体竞争；
3. 上下文和不同粒度的学习如何真正改善最终节点表示。

当前判断仅说明问题有研究依据，不代表潜在创新空间已经确认。负样本集合问题已有大量直接研究；关系学习和上下文任务也有多种先例，必须进一步明确未解决的具体矛盾。没有确定正式选题、方法、默认底座或实验协议。

**下一项工作：W005-RQ1 R02——先深化问题线索一。** 围绕Node Similarity、NCLA、HomoGCL、gCooL、IFL-GCL、CaliGCL和GTCA，比较关系依据、正负角色、目标组织、关系反馈及最终节点读出；核对最接近的前序关系和证据边界。这个顺序只是为了检验问题边界及其交叉关系，不代表对三个问题的正式优先级判断或最终选题倾向。问题边界更清楚后，再选择性调用W001—W004历史研究检查重复工作和反例。Suitable仍不作为问题发现的先验来源。

问题线索二、三继续保留，不因先深化问题一而关闭。多任务训练协调暂不单独立题。当前不构造完整新方法，不确定最终方向，不启动实验。

新对话恢复顺序：
1. main最新AGENTS.md、RESEARCH_TOPIC.md和STATE.md；
2. 本分支STATE.md、ROADMAP和[research/README.md](README.md)；
3. 按W005-RQ1的具体问题进入总体报告、专题报告、单篇资产及必要的历史研究记录。

用户只说“继续”时，若STATE中已有用户确认的当前工作，就沿该工作推进；若没有已授权任务或存在需要用户决定的关键分岔，再询问最重要的问题。每轮实质工作后更新本STATE和LOG。


## 8. W005-RQ1 R01阶段性成果

- 报告：[RQ1 R01：从已有GCL研究中识别研究机会](rq1-r01-problem-opportunity-map-2026-11-30.md)。
- 主要工作：利用阶段1总体认识和B/E/F单篇资产，比较节点关系角色、负样本集合组织、上下文/多粒度任务三类问题；补充审视多任务协调的项目适配边界，并记录NaP→IFL-GCL、ProGCL→PMGCL、GSC→FOSSIL及AutoSSL/PARETOGNN/GraphTCM/ControlG等已核实的发展关系与贡献边界。
- 资料边界：未用W001—W004历史方法或Suitable实验产生问题或排序；未开展大规模外部检索；未启动实验。
- 质量判断：问题存在的依据较强，但“问题存在”不等于“新研究空间已确认”。当前三条线索仍需进一步收窄，尤其要核对最接近前序方法、简单替代解释及最终冻结节点表示证据。
