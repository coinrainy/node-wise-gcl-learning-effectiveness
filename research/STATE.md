# Current Research State — W005

> **当前研究方式（2026-12-02更新）：** W005按main [AGENTS.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/AGENTS.md)中的“W005后续方法研究的固定执行约定”开展工作。目标是尽快形成有依据、完整、可实现且有价值的GCL方法；先保持必要探索宽度，再根据成熟论文及其发展关系深入方法。不得因最近候选自动收敛，不凭机制相似直接拼接，也不因其他领域近邻自动否定GCL机会。此前R02/R03/C05/C07等均为历史探索，不构成默认主线。

- 更新日期：2026-12-02
- 分支：phase2/w005-open-gcl
- 当前状态：**B、E、F基础研究及阶段1总体认识已完成；当前重新开展开放式方法构思。** 按main AGENTS中的W005固定执行约定推进；不设默认方法候选，不要求沿用此前任何历史探索。

- 当前资料边界：按研究需要调用W005-B、W005-E、W005-F论文资产、阶段1总体认识和B×E R01–R11；不重新遍历全部论文。当前不调用W001–W004历史研究、Suitable历史实验或main的SHARED_METHOD_DEVELOPMENT；此前open-method-development下旧R01–R08具体方法报告及候选不作为当前构思依据。

## 1. 项目目标

面向真实同配属性图上的无监督节点级图对比学习，发展具有独立研究贡献、能够改善冻结节点表示分类效果的完整GCL方法。项目目标和正式约束以main的[RESEARCH_TOPIC.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/RESEARCH_TOPIC.md)为准。

当前尚未确定正式研究问题、方法框架、默认底座或实验协议。当前方法研究可从B负样本学习、E群体/成员学习、F任务组织及其他GCL设计环节出发，允许独立发展或自然交叉，不预设必须组合。阶段1总体GCL认识和其他专题成果仍可作为一般知识背景按需参考。

## 2. 当前研究组织与工作状态

**当前任务：开放式GCL方法构思与发展。** 以已有B/E/F论文资产、阶段1总体认识及B×E比较成果为基础，重新主动寻找值得发展的完整GCL学习方式。此前各方法构思仅作为历史探索，不设默认延续方向。根据实际研究需要选择论文、核查实现并发展方法，不重复大规模综述，不为每轮制造候选。

### 当前工作方式

- 以 B、E、F 三个方向的论文资产、单篇方法文档、方向综合报告、阶段1总体GCL研究认识及W005 B×E R01–R11为主要研究基础。
- 通过已有论文理解方法动机、完整学习过程、前序发展、保留机制及改动的实际作用；根据当前构思需要调取相关文档，必要时回到论文、补充材料或作者代码核实，不重新遍历全部论文。
- 文献理解与方法构思交替推进：可以从已有方法出发联想、迁移、重新组织或改变学习环节；也可以在构思过程中回到论文继续理解和修订。
- B、E、F可以分别发展，也可以自然交叉；不把它们当作必须拼接的模块，不把既有专题或B×E交叉观察当作构思边界。
- 不要求先证明研究空白，不预设研究问题、方法底座、候选数量或创新位置；不把具体节点例子、公式、简单替代检查或完整近邻审查设为每轮固定任务。根据思考需要选择合适的表达和核查深度。
- 区分论文事实、作者实现、作者实验、研究者分析和待验证假设；证据不足时如实标明。

### 当前资料边界

- 使用 W005-B、W005-E、W005-F 论文资产及其原始论文、作者代码和作者实验；可按需参考 W005 阶段1总体GCL研究认识、论文台账和B×E已有报告。
- 当前 W005 方法研究不调用 W001–W004 历史研究、Suitable 项目历史实验，也不通过 main 的 SHARED_METHOD_DEVELOPMENT 或其他汇总材料间接引入这些内容。
- 不开展与当前构思无关的大规模文献搜索，不重复完成过的综述。
- 不修改 Suitable、不启动训练；任何新实验仍需用户明确授权。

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
| 当前跨方向整合 | [R03首轮B/E/F问题与解决方式地图](w005-bef-cross-direction-problem-solution-map-2026-11-30.md) |
| N专题最终审查 | [R7-6差异校正版](stage1/topic-n-negative-learning-r7-6-blind-review-revised-2026-11-30.md) |
| 总体独立审查 | [独立反向审查报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-stage1-independent-review/research/W005_STAGE1_OVERALL_INDEPENDENT_REVERSE_REVIEW_R1_2026-11-30.md) |
| 历史探索R01（非当前问题框架） | [R01：初步问题地图](rq1-r01-problem-opportunity-map-2026-11-30.md) |
| 历史探索R02（非当前问题框架） | [R02第一轮：问题地图反向检查](rq1-r02-neutral-problem-map-review-2026-11-30.md) |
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

项目目标和当前任务定义以main最新的[RESEARCH_TOPIC.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/RESEARCH_TOPIC.md)及用户最新决定为准。

当前继续保持：
- 面向真实同配属性图的无监督节点级GCL；
- 预训练不使用真实标签、真实类别数或标签派生监督；
- 主要评价冻结编码器后的节点表示及线性分类；
- 预测、遮蔽重建不作为核心学习任务，图增强不作为默认创新入口；
- 不指定GRACE或其他方法为默认开发底座。

目前仍未确定具体研究问题、最终方法、方法底座、数据集组合、编码器、训练预算、随机种子和完整实验协议。本次调整**不授权新的Suitable训练**。

## 7. 资料使用与研究连续性

阶段0和阶段1已完成。阶段1总体GCL研究认识、202篇论文台账、B/E/F专题研究及B/E/F单篇论文资产继续保留，供当前研究按需调用。

- **主要方法资产：** W005-B、W005-E和W005-F分支的单篇方法文档、论文索引及方向综合报告。
- **总体知识参照：** 阶段1总体GCL研究认识、六项专题、研究问题关系及完整学习过程分析；按当前思考需要调用，不把它们当作固定方法分类。
- **交叉研究资产：** B×E R01–R11报告保留了资产映射、完整方法比较、前序发展和项目适配判断。它们提供已知机制和研究线索，但不限定下一步必须沿用哪一类交叉方式。
- **论文调用方式：** 从当前构思需要出发检索相关资产；需要时阅读单篇文档、原论文、补充材料或作者代码。已理解的机制不重复精读，也不要求再次遍历全部论文。
- **当前排除的来源：** 不调用W001–W004历史研究、Suitable项目历史实验、main的SHARED_METHOD_DEVELOPMENT及其他间接汇总这些内容的材料。
- **研究推进：** 方法构思、已有方法理解、定向文献核查和方案修订可以反复交替。无需先完成研究空白审查，也不要求每轮形成固定数量的候选或完成固定审查清单。
- **实验边界：** 不修改Suitable、不启动训练；新实验须获得用户明确授权。

第8节起为按时间保存的历史探索记录。旧记录中的“当前”“下一步”仅反映当时状态，不构成现在的任务安排；当前任务以本节及用户最新要求为准。

## 历史记录

历史研究过程已移至 [STATE_HISTORY_2026-12-02.md](STATE_HISTORY_2026-12-02.md)。该文件仅供追溯，不构成当前研究任务；旧 `open-method-development` R01–R08 具体方法报告及候选不得作为当前研究依据。
