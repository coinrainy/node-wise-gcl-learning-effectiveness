# W005分支工作规则

**本文件只说明W005分支的局部管理方式。项目级研究目标、正式约束和通用协作规则以main为准。**

## 1. 权威文件

- [main AGENTS.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/AGENTS.md)：项目级研究与协作规则。
- [main RESEARCH_TOPIC.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/RESEARCH_TOPIC.md)：研究目标、任务定义和正式项目约束。
- [main DECISIONS.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/DECISIONS.md)：项目级正式决策。
- [main SHARED_METHOD_DEVELOPMENT.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/SHARED_METHOD_DEVELOPMENT.md)：跨W可复用的成熟方法、研究证据和历史实验认识。
- [W005 STATE](research/STATE.md)：本分支唯一当前状态入口。
- [W005研究导航](research/README.md)：阶段成果和资料目录。
- [W005研究指南](research/RESEARCH_GUIDE.md)：本分支资料使用和连续性说明。
- [W005 LOG](research/LOG.md)：历史工作记录，不代替当前状态。

本分支中的项目级文件副本只用于历史追溯或路径兼容；若与main不一致，以main为准。

## 2. 当前状态

截至2026-11-30：
- 阶段0已完成；
- 阶段1总体GCL研究认识已通过验收并正式关闭；
- 原阶段2—5不再作为必须依次完成的严格阶段，相关职责整合为以具体研究问题为单位的持续研究循环；
- 当前工作为**B/E/F研究问题与解决方式梳理**，按成果节点推进，不设固定时间期限；原RQ1问题列表已退出当前研究框架。

阶段1的最终成果见[总体GCL研究认识](research/stage1/final-overall-gcl-understanding-2026-11-29.md)和[最终验收意见](research/stage1/final-acceptance-review-2026-11-30.md)。后续研究组织见[W005研究路线](research/W005_RESEARCH_ROADMAP.md)，当前任务和进度以STATE为准。

## 3. 阶段0资料隔离约定的适用范围

[阶段0约定](research/W005_STAGE0_SCOPE_SOURCE_AND_ANTI_PATH_DEPENDENCY_PROTOCOL_2026-11-29.md)规定的W001–W004/Suitable资料隔离，是阶段1总体研究认识的阶段性来源边界。

**阶段1已经关闭，该隔离不自动成为阶段2或后续研究的永久禁令。** 后续任务应根据用户明确的研究问题，重新判断是否使用：
- W001–W004历史研究及其原始论文、作者实现和实验记录；
- Suitable项目实验、配置和结果；
- main共享研究基础及其他成熟GCL方法。

使用时必须区分论文事实、作者结果、项目实验、研究者分析和待验证假设；不得把历史实验直接当作当前方法有效性的证明。

## 4. 后续任务接续

当前以B、E、F三个已选研究兴趣为入口，梳理多篇论文共同处理的GCL研究问题及不同解决方式。问题可以来自已有论文，不要求从零创造；方法贡献需要体现解决方式的实质差异。B/E/F可分别研究，也可在实际学习过程中自然交叉。结合W005论文资产和W001—W004历史研究，避免浪费既有工作。原RQ1问题列表不再作为当前研究框架。

- 用户要求“继续”时，若STATE中仍有已确认的当前任务，就沿该任务推进，不重新询问或另起方向。
- 可并行完成互不依赖的论文、代码和前序关系核查；但不同时发展多个完整方法。
- 研究沟通和报告以陈述性分析、完整方法比较为主，少用问答式标题、反问句和问题清单。
- 以成果标准判断是否收敛，不以日历、论文数量或报告长度判断进度；达到停止条件后及时进入候选比较。
- 每项研究按需要在问题识别、论文/方法比较、完整方法发展、机制与实验取证、研究判断之间往返；不为完成阶段而重复工作。
- 不因阶段1六项专题、七类问题入口或原RQ1问题列表自动确定项目研究方向。
- 具体问题形成后，可按需调用W001—W004及Suitable历史资产；不永久隔离，也不把历史结果未经核查直接当作新证据。
- 不重新逐篇精读全部202篇论文；针对具体问题补核关键原文、代码和前序关系。
- 不指定GRACE或其他方法为默认底座；不因本路线调整而自动启动新实验。
- 项目级目标或正式约束发生变化时，先更新main对应文件，再检查本分支是否需要同步入口；不要只在本分支建立新的全局规则。

## 5. 资料维护

- 单篇论文机制、公式、代码和作者实验细节，以B/E/F源分支的单篇方法文档和原始来源为准。
- W005保存总体研究认识、B/E/F论文资产，以及共同研究问题、不同解决方式、完整方法比较、证据核查和当前状态记录。原RQ1问题列表仅作历史记录。
- 已被替代的草稿、早期候选和已完成交接文件放入[archive](research/archive/README.md)，不与当前权威成果并列。
- 不删除有独立证据价值的原始审查、论文机制或实验记录；归档用于降低当前入口噪声，不抹除研究历史。


## 文件命名与目录维护

- 固定入口文件使用稳定名称，如 `README.md`、`STATE.md`、`LOG.md`、`DECISIONS.md`、`RESEARCH_TOPIC.md` 和 `RESEARCH_GUIDE.md`，不附加轮次或日期。
- 单篇论文/方法资产以论文官方简称命名；不重复添加项目、分支和日期前缀。同名冲突时再补充年份或会议。
- 研究报告使用小写 kebab-case；保留必要的研究编号（如 `r01-`、`s3-2-theme1-`），日期统一放在末尾。阶段信息已由目录表达时，不在文件名中重复堆叠。
- W005总体阶段材料按阶段收纳；方向分支保留既有B/E/F及S3.x编号，不为表面统一而更改已被日志、索引和交接引用的历史编号。
- 归档文件保留原始名称以便追溯。移动或重命名文件时，必须在同一提交中更新所有相对链接、跨分支链接、索引和交接文档，并检查链接有效性。
