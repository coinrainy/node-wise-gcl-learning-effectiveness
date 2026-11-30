# E：群体、成员与多粒度对象分支工作规则

本文件只说明本分支作为W005研究知识资产入口的管理方式。项目级研究目标、正式约束和通用协作规则以main为准。

## 1. 本分支定位

本分支保存群体关系如何形成、成员如何参与、节点/邻域/群体/子图等对象如何比较，以及这些学习方式怎样影响节点表示。

**当前状态：方向内部研究及质量收尾已完成，作为W005知识资产分支保留；暂无待执行研究任务。**

## 2. 权威入口

- [main AGENTS.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/AGENTS.md)：项目级研究和协作规则。
- [main RESEARCH_TOPIC.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/RESEARCH_TOPIC.md)：项目目标、任务定义和正式约束。
- [main DECISIONS.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/DECISIONS.md)：项目级正式决策。
- [main SHARED_METHOD_DEVELOPMENT.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/SHARED_METHOD_DEVELOPMENT.md)：跨W可复用的成熟方法、研究证据、历史实验认识和反例。
- [本分支STATE](research/STATE.md)：本分支当前状态、完成情况和证据边界。
- [本分支单篇方法资产目录](research/w005_methods/README.md)：论文主文档、证据状态和跨分支复用入口。
- [本分支研究指南](research/RESEARCH_GUIDE.md)：历史研究组织方式与资料使用说明。
- [本分支LOG](research/LOG.md)：历史过程记录，不代替当前状态。

本分支的项目级文件副本仅保留路径兼容；与main不一致时以main为准。

## 3. 与W005总体研究的关系

本分支的单篇方法资产、专题报告及方向内部综合，已作为W005阶段1总体GCL研究认识的知识来源。W005阶段1已于2026-11-30通过验收并正式关闭。

当前总体认识见[W005阶段1总体GCL研究认识](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/stage1/final-overall-gcl-understanding-2026-11-29.md)，总体资料入口见[W005研究导航](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/README.md)。

阶段1曾执行的W001–W004/Suitable资料隔离已经结束，不自动成为后续研究的永久禁令。后续是否调用本分支的作者论文、作者代码或Suitable历史实验，取决于用户明确指定的研究问题，并须区分论文事实、作者结果、项目结果和研究者分析。

## 4. 后续接续

本分支目前没有自动待办：
- 不因历史报告中的“下一步/下一轮”自动恢复旧候选；
- 不自动扩大论文池或重做已完成的专题综合；
- 不自动进入具体方法构思、正式选题或训练；
- 用户重新启动本方向时，先明确本轮研究问题，再从完整方法和相关原始证据出发。

用户只说“继续”而没有指定新任务时，不把本分支已完成的历史任务队列当作当前授权；应先依据用户最新要求确认任务范围。

## 5. 资料维护

单篇论文机制、公式、代码和作者实验细节，以本分支方法文档及原始来源为准。W005总体认识负责跨方向比较，不取代单篇证据。静态代码检查不称为运行复现；进入专题表格不代表资料证据等级提升。

有跨W复用价值的认识，应保留本分支详细来源，并按main AGENTS的更新规则同步main共同研究基础；不在多个分支重复维护独立的项目级规则副本。


## 文件命名与目录维护

- 固定入口文件使用稳定名称，如 `README.md`、`STATE.md`、`LOG.md`、`DECISIONS.md`、`RESEARCH_TOPIC.md` 和 `RESEARCH_GUIDE.md`，不附加轮次或日期。
- 单篇论文/方法资产以论文官方简称命名；不重复添加项目、分支和日期前缀。同名冲突时再补充年份或会议。
- 新研究报告使用小写 kebab-case；保留必要的研究编号（如 `r01-`、`s3-2-theme1-`、`e14-m01-`），日期统一放在末尾。阶段信息已由目录表达时，不在文件名中重复堆叠。
- 既有B/E/F研究记录保留已建立的轮次编号和论文资产身份，不为表面统一而批量改名。
- 归档文件保留原始名称以便追溯。移动或重命名文件时，必须在同一提交中更新所有相对链接、跨分支链接、索引和交接文档，并检查链接有效性。
