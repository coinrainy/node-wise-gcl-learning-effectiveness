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
- 阶段2尚未启动。

阶段1的最终成果见[总体GCL研究认识](research/stage1/final-overall-gcl-understanding-2026-11-29.md)和[最终验收意见](research/stage1/final-acceptance-review-2026-11-30.md)。

## 3. 阶段0资料隔离约定的适用范围

[阶段0约定](research/W005_STAGE0_SCOPE_SOURCE_AND_ANTI_PATH_DEPENDENCY_PROTOCOL_2026-11-29.md)规定的W001–W004/Suitable资料隔离，是阶段1总体研究认识的阶段性来源边界。

**阶段1已经关闭，该隔离不自动成为阶段2或后续研究的永久禁令。** 后续任务应根据用户明确的研究问题，重新判断是否使用：
- W001–W004历史研究及其原始论文、作者实现和实验记录；
- Suitable项目实验、配置和结果；
- main共享研究基础及其他成熟GCL方法。

使用时必须区分论文事实、作者结果、项目实验、研究者分析和待验证假设；不得把历史实验直接当作当前方法有效性的证明。

## 4. 后续任务接续

阶段2尚未启动，当前没有自动待执行的论文搜索、方法候选或实验任务。

- 用户指定具体任务时，按其范围执行，并在完成后更新本分支STATE和LOG。
- 用户只说“继续”而当前STATE没有已授权的活动任务时，不自行选择研究方向或启动阶段2；应先询问最关键的任务范围。
- 不因阶段1的六项专题或历史候选，自动确定项目研究问题、方法底座或实验计划。
- 项目级目标或正式约束发生变化时，先更新main对应文件，再检查本分支是否需要同步入口；不要只在本分支建立新的全局规则。

## 5. 资料维护

- 单篇论文机制、公式、代码和作者实验细节，以B/E/F源分支的单篇方法文档和原始来源为准。
- W005保存阶段1总体认识、专题综合、问题地图、覆盖台账、审查和验收记录。
- 已被替代的草稿、早期候选和已完成交接文件放入[archive](research/archive/README.md)，不与当前权威成果并列。
- 不删除有独立证据价值的原始审查、论文机制或实验记录；归档用于降低当前入口噪声，不抹除研究历史。


## 文件命名与目录维护

- 固定入口文件使用稳定名称，如 `README.md`、`STATE.md`、`LOG.md`、`DECISIONS.md`、`RESEARCH_TOPIC.md` 和 `RESEARCH_GUIDE.md`，不附加轮次或日期。
- 单篇论文/方法资产以论文官方简称命名；不重复添加项目、分支和日期前缀。同名冲突时再补充年份或会议。
- 研究报告使用小写 kebab-case；保留必要的研究编号（如 `r01-`、`s3-2-theme1-`），日期统一放在末尾。阶段信息已由目录表达时，不在文件名中重复堆叠。
- W005总体阶段材料按阶段收纳；方向分支保留既有B/E/F及S3.x编号，不为表面统一而更改已被日志、索引和交接引用的历史编号。
- 归档文件保留原始名称以便追溯。移动或重命名文件时，必须在同一提交中更新所有相对链接、跨分支链接、索引和交接文档，并检查链接有效性。
