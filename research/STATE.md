# Current Research State — W005

- 更新日期：2026-11-30
- 分支：`phase2/w005-open-gcl`
- 当前状态：**阶段0完成；阶段1已通过验收并正式关闭；阶段2尚未启动。**

## 1. 项目目标

面向真实同配属性图上的无监督节点级图对比学习，发展具有独立研究贡献、能够改善冻结节点表示分类效果的完整GCL方法。项目目标和正式约束以main的[RESEARCH_TOPIC.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/RESEARCH_TOPIC.md)为准。

当前没有确定新的项目研究问题、方法框架、默认底座或实验协议。关闭阶段1不自动启动阶段2。

## 2. 阶段状态

| 阶段 | 状态 | 说明 |
|---|---|---|
| 阶段0：研究边界与资料约定 | **完成** | 已明确阶段1资料来源、证据标准和反路径依赖要求 |
| 阶段1：总体GCL研究认识 | **已通过验收并关闭** | 六项专题、问题地图、跨专题整合、定向前序关系审计、N专题独立审查和总体独立审查均已完成 |
| 阶段2：具体研究问题发现 | 未开始 | 等待用户确定是否启动及具体任务范围 |
| 阶段3：完整方法发展 | 未开始 | 不预设技术路线或候选方法 |
| 阶段4：实验方案商议与验证 | 未开始 | 实验设置需单独商议；当前没有新实验授权 |
| 阶段5：研究方向确定与持续发展 | 未开始 | 根据后续研究和证据决定 |

**阶段1关闭依据：** [最终验收意见](W005_STAGE1_FINAL_ACCEPTANCE_REVIEW_2026-11-30.md)。用户于2026-11-30确认通过，接受其范围与证据限制。

## 3. 阶段1完成了什么

### 3.1 总体研究认识

当前权威成果为[阶段1总体GCL研究认识（修订整合版）](W005_STAGE1_FINAL_OVERALL_GCL_UNDERSTANDING_2026-11-29.md)。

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
| 总体认识 | [总体GCL研究认识](W005_STAGE1_FINAL_OVERALL_GCL_UNDERSTANDING_2026-11-29.md) |
| 最终验收 | [阶段1最终验收意见](W005_STAGE1_FINAL_ACCEPTANCE_REVIEW_2026-11-30.md) |
| 论文身份与专题进度 | [202篇论文台账](W005_STAGE1_ALL_PAPERS_REVIEW_REGISTER_2026-11-29.md) |
| 总体覆盖导航 | [B/E/F资产覆盖导航](W005_STAGE1_FINAL_COVERAGE_MAP_2026-11-29.md) |
| 研究问题 | [GCL问题地图](W005_STAGE1_GCL_RESEARCH_PROBLEM_MAP_2026-11-29.md) · [问题关系](W005_STAGE1_GCL_RESEARCH_PROBLEM_RELATIONSHIPS_2026-11-29.md) |
| 跨专题整合 | [交叉关系图](W005_STAGE1_CROSS_TOPIC_INTERACTION_MAP_R1_2026-11-30.md) |
| N专题最终审查 | [R7-6差异校正版](W005_STAGE1_TOPIC_N_NEGATIVE_LEARNING_R7_6_BLIND_REVIEW_REVISED_2026-11-30.md) |
| 总体独立审查 | [独立反向审查报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-stage1-independent-review/research/W005_STAGE1_OVERALL_INDEPENDENT_REVERSE_REVIEW_R1_2026-11-30.md) |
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

## 6. 尚未作出的项目决定

阶段1建立的是领域研究认识，不是项目选题或实验决定。以下事项仍未确定：

1. 是否启动阶段2，以及具体研究问题是什么；
2. main的RESEARCH_TOPIC中“保留传统节点级负样本机制”这一正式项目约束是否调整；
3. 是否以某个现有GCL方法为底座，或采用其他完整框架；
4. 数据集组合、编码器、训练预算、随机种子、readout、检查点选择和对照协议；
5. 是否启动任何新的Suitable实验。

这些事项由用户后续决定，不从阶段1专题数量、历史兴趣或旧候选自动推导。

## 7. 资料使用与研究连续性

阶段0关于W001–W004/Suitable资料隔离的约定，是阶段1的阶段性来源边界；它不自动成为阶段2的永久禁令。阶段2开始前，应根据具体研究问题重新确定哪些历史研究、实验和外部文献值得使用，并清楚区分论文事实、作者结果、项目实验和研究假设。

新对话恢复顺序：
1. main最新AGENTS.md、RESEARCH_TOPIC.md和STATE.md；
2. 本分支STATE.md及[research/README.md](README.md)；
3. 根据用户指定任务进入总体认识、专题报告、单篇资产或实验记录。

只说“继续”时，不自行开启阶段2；先依据用户最新要求确认当前任务。每轮实质工作后更新本STATE和LOG，保留可追溯证据和明确的完成边界。
