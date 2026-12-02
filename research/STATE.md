# Current Research State — W005

> **当前研究方式（2026-12-02更新）：** W005开展开放式GCL方法研究。目标是尽快形成有依据、完整、可实现且有价值的方法。研究入口和具体思考方式保持开放；不因最近候选自动收敛，也不因历史方案或其他领域近邻而预先限制研究机会。历史候选仅代表当时探索，不自动构成当前主线。

- 更新日期：2026-12-02
- 分支：phase2/w005-open-gcl
- 当前状态：**B、E、F基础研究及阶段1总体认识已完成；当前开展开放式方法构思与发展。** 当前研究方式以main的AGENTS及本分支RESEARCH_GUIDE为准。

## 1. 项目目标

面向真实同配属性图上的无监督节点级图对比学习，发展具有独立研究贡献、能够改善冻结节点表示分类效果的完整GCL方法。项目目标和正式约束以main的[RESEARCH_TOPIC.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/RESEARCH_TOPIC.md)为准。

当前尚未确定正式研究问题、方法框架、默认底座或实验协议。可以从B负样本学习、E群体/成员学习、F任务组织及其他GCL设计环节出发，也可以跨方向或从其他研究领域获得启发；这些入口不构成必须遵循的分类或边界。

## 2. 当前研究组织与工作状态

**当前任务：开放式GCL方法构思与发展。** 利用已有研究成果理解成熟方法、发现研究机会并发展完整学习方式。研究构思、论文理解、定向核查和方案修订可以根据实际需要交替推进。

### 当前研究基础

- W005-B、W005-E、W005-F的论文资产、单篇方法文档和方向综合。
- 阶段1总体GCL研究认识、六项专题、研究问题地图及完整学习过程分析。
- B×E R01–R11的论文比较、方法发展关系和项目适配研究。
- W005此前形成的方法构思和纠偏记录，可用于回顾已有认识、判断哪些思路曾遇到困难，以及是否存在值得重新思考的部分。

### 资料使用方式

- 上述W005成果是当前主要知识基础，但不是封闭的资料范围。
- W001–W004历史研究、Suitable历史实验、main的SHARED_METHOD_DEVELOPMENT及其他历史资料，可以根据当前问题选择性参考；不要求默认调用，也不应一概排除。
- 此前`open-method-development`下R01–R08及其他方法候选属于历史探索，不自动延续为当前方向；如其中的分析、证据或失败原因对当前问题有帮助，可以选择性回顾。
- 历史项目结果、论文作者实验、作者代码和研究者分析必须区分来源与证据性质。
- 不因恢复研究而重复完成过的综述；发现关键知识缺口时再定向补充原论文、补充材料或作者代码。

### 研究判断方式

- 自主选择研究入口、阅读范围和分析深度，不预设固定流程、候选数量或方法底座。
- 可以从成熟方法及其发展关系出发，也可以从研究问题、可信现象、不同论文的设计差异或跨领域成熟思想出发。
- 允许独立思考、比较不同解决方式、自然交叉及有依据的增量改进。
- 重要方法逐步澄清其学习对象、关系、比较目标、训练组织、参数更新和最终节点表示；这些是按需使用的分析角度，不是每轮必须完成的清单。
- 区分论文事实、作者实现、作者实验、项目历史结果、研究者分析和待验证假设。
- 不预先认定某个候选成立或不成立；根据实际研究进展调整判断。

### 实验边界

不修改Suitable、不启动训练；任何新实验仍需用户明确授权。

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

目前仍未确定具体研究问题、最终方法、方法底座、数据集组合、编码器、训练预算、随机种子和完整实验协议。本次状态更新不授权新的Suitable训练。

## 7. 研究连续性

阶段1总体GCL研究认识、202篇论文台账、B/E/F专题研究及单篇论文资产继续保留。B×E R01–R11及其他历史研究记录也保留为可按需调用的知识资产。

当前研究应根据具体问题选择所需资料；既不要求重新遍历所有材料，也不预先排除某类历史资料。历史报告中的方向建议和候选仅反映当时判断，是否继续采用由当前证据和用户最新要求决定。

