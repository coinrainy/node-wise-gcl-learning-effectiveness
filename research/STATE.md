# Current Research State — W005

> 2026-11-29；分支：phase2/w005-open-gcl。**阶段0已完成；阶段1“总体研究认识”尚未启动。** 当前优先遵循[阶段0研究边界、资料来源与反路径依赖约定](W005_STAGE0_SCOPE_SOURCE_AND_ANTI_PATH_DEPENDENCY_PROTOCOL_2026-11-29.md)。本阶段不提出具体研究问题、方法候选或实验方案。

## 1. 项目目标与当前阶段任务

项目长期目标依据[main RESEARCH_TOPIC](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/RESEARCH_TOPIC.md)：面向真实同配属性图的无监督节点级GCL，发展有独立贡献、能够改善冻结节点表示分类的完整方法。

当前任务不是选题或方法发展，而是先形成对已有GCL研究的总体认识：理解不同完整学习方式、方法之间的真实联系和差异、作者证据及其边界，并主动检查既有研究分类之外的内容。

**项目约束与当前知识研究任务分开处理：**
- 预训练不使用真实标签、真实类别数及标签派生监督的项目约束继续保留；研究文献时仍需理解不满足该约束的方法，并准确标注。
- main RESEARCH_TOPIC当前写有保留传统节点级负样本机制。阶段1不将其作为理解文献或筛选GCL研究的前提；该项目约束暂不正式取消，留待总体认识形成后再讨论。
- 冻结节点表示分类仍是项目主要评价目标，但具体实验协议尚未商定。
- 不预设GRACE、H/Z或其他方法为默认底座；不把B/E/F或过去的研究兴趣当作完整研究边界。

## 2. 阶段0完成情况与权威约定


阶段0已形成并提交正式约定：

- [W005阶段0：总体研究认识阶段的研究边界、资料来源与反路径依赖约定](W005_STAGE0_SCOPE_SOURCE_AND_ANTI_PATH_DEPENDENCY_PROTOCOL_2026-11-29.md)
- [W005整体研究路线](W005_RESEARCH_ROADMAP.md)
- [W005当前研究指南](RESEARCH_GUIDE.md)
- main [AGENTS.md中的W005资料隔离例外](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/AGENTS.md)

以上文件共同规定阶段1的资料边界、来源追溯、反路径依赖审查、成果范围和接续方式。发生冲突时，以用户最新要求和阶段0约定为准。

## 3. B/E/F分支状态：方向内部基础研究已完成

三个分支是已完成的知识资产入口，不是GCL领域的完整分类，也不是阶段1必须遵循的三个研究方向。

| 分支 | 已完成工作 | 当前使用方式 |
|---|---|---|
| B：负样本学习 | R1–R16；S3.1–S3.4；方向内部终审 | 调用单篇方法、纯文献综合和原论文；跳过其中引用的W001–W004/Suitable内容 |
| E：群体、成员与多粒度对象 | 30轮；S3.1–S3.4；语言、术语与内容终审 | 调用单篇方法及可明确分离的论文/作者证据；不使用项目实验部分 |
| F：学习任务组织 | R1–R29；S3.1、S3.2；内部质量与入口成熟度审查 | 调用完整方法文档、任务地图和作者证据；不使用项目实验部分 |

源分支与索引：
- [B STATE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/STATE.md) · [B方法目录](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/README.md)
- [E STATE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/STATE.md) · [E方法目录](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/README.md)
- [F STATE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/STATE.md) · [F方法目录](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/README.md)

**使用边界：** 不把三个分支的内部主题、入口、索引或任务地图直接拼成总体框架。以完整论文方法为理解单位；先理解实际学习过程，再决定不同认识之间是否存在联系。若分支报告混有Suitable或W001–W004历史内容，只使用可明确识别的论文事实、作者实现和作者实验；不能分离时回到原始来源。

## 4. 当前总体阶段进度

| 阶段 | 状态 | 工作边界 |
|---|---|---|
| 阶段0：研究边界、资料来源与反路径依赖约定 | **完成** | 已建立正式协议，尚未开展阶段1实质研究 |
| 阶段1：总体研究认识 | **待开始** | 从B/E/F资产和原论文理解完整GCL研究；有限开放补充；跨方法理解；独立反向审查。不提出具体研究问题或方法 |
| 阶段2：具体研究问题发现 | 未开始 | 待阶段1完成后再讨论 |
| 阶段3：完整方法发展 | 未开始 | 不预设技术路线或候选 |
| 阶段4：实验方案共同商议与验证 | 未开始 | 实验设置单独商议；当前没有实验协议或训练授权 |
| 阶段5：研究方向确定与持续发展 | 未开始 | 根据后续研究和证据决定 |

阶段1的详细完成标准见阶段0约定第9节。知识缺口可以记录，但不能自动转化成项目研究问题。

## 5. 阶段1的资料边界

**允许使用：**
- main AGENTS.md与RESEARCH_TOPIC.md，用于恢复研究目标和术语/证据规范；
- B/E/F分支中的单篇方法文档、纯文献研究报告、学习过程地图、质量审查和资产索引；
- 对应论文原文、作者代码、补充材料及作者报告的实验；
- 现有资产暴露出明确覆盖盲区后，定向补充公开GCL文献。

**当前隔离，不得作为阶段1研究依据：**
- W001–W004的历史研究、候选、报告、实验解释和相关摘要；
- Suitable中的全部项目历史实验、事后诊断和校准材料；
- 混合上述内容的main SHARED_METHOD_DEVELOPMENT.md整体；
- W005 R1–R4旧方法候选、已撤回的R2四个跨方向入口及旧的自动续接案例；
- B/E/F报告中无法与上述历史资料可靠分离的混合段落。

阶段1允许使用论文作者自己的实验结果；这与禁止使用Suitable项目实验是不同的证据来源，必须分别标注。完整规则见[阶段0约定](W005_STAGE0_SCOPE_SOURCE_AND_ANTI_PATH_DEPENDENCY_PROTOCOL_2026-11-29.md)。

## 6. 实验设置：暂不决定

冻结节点表示分类仍是项目主要评价目标，但以下内容均未由阶段0决定：基础方法、数据集组合、编码器种子、分类划分、训练预算、检查点选择、readout、对照、验证/测试安排及实验阶段划分。

不得从历史Suitable实验、旧实验配置或过去的基线选择中自动继承设置。用户已明确要求实验部分后续单独商议；阶段1不分析历史实验，也不设计新实验。

## 7. 当前下一步

阶段0已经完成，下一项工作是**正式启动阶段1：总体研究认识**。启动时应：

1. 先读取main AGENTS.md、RESEARCH_TOPIC.md、本STATE、W005整体路线、RESEARCH_GUIDE和阶段0约定；
2. 按阶段0的资料边界读取B/E/F最新状态、方法目录和适用的纯文献资产；
3. 先独立恢复每个分支真正建立的研究认识，再以完整方法为单位理解它们之间的联系；不急于统一分类；
4. 在已有资产理解到一定程度后，检查B/E/F以外的重要研究盲区，按实际需要定向补充；
5. 总体认识形成后进行独立反向审查；
6. 记录来源、替代解释、未知和阶段质量，不提出具体研究问题、方法候选或实验安排。

### 新对话起始指令

继续GitHub仓库 coinrainy/node-wise-gcl-learning-effectiveness 的W005总体研究，使用phase2/w005-open-gcl分支。阶段0已完成，请先恢复main AGENTS.md中的W005资料隔离例外、main RESEARCH_TOPIC、本分支STATE、W005整体研究路线、RESEARCH_GUIDE及《W005阶段0：总体研究认识阶段的研究边界、资料来源与反路径依赖约定》。

现在正式启动阶段1：总体研究认识。只使用B/E/F已有GCL研究资产及对应原论文、作者代码和作者实验；不得使用W001–W004历史研究、Suitable项目实验、main SHARED_METHOD_DEVELOPMENT整体或W005旧方法候选。传统节点级负样本要求不作为文献理解的筛选条件，是否调整项目约束留待总体认识形成后讨论。不要提出具体研究问题、方法候选、优先级或实验方案。以完整GCL学习方式为理解单位，保持研究视野开放，不强行统一分类，并持续区分论文事实、作者实现、作者实验、研究者分析和未知内容。

## 8. 历史文件归档

阶段0之前的W005 STATE、研究路线和RESEARCH_GUIDE已保留快照，供历史追溯，不作为阶段1的当前指令或资料来源：
- [阶段0前STATE快照](archive/W005_STATE_PRE_STAGE0_2026-11-29.md)
- [阶段0前研究路线快照](archive/W005_RESEARCH_ROADMAP_PRE_STAGE0_2026-11-29.md)
- [阶段0前研究指南快照](archive/W005_RESEARCH_GUIDE_PRE_STAGE0_2026-11-29.md)

历史详细研究报告不删除；是否重新使用须符合阶段0资料边界及用户后续要求。
