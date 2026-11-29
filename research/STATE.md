# Current Research State — W005

> 2026-11-29；分支：phase2/w005-open-gcl。**阶段0已完成；阶段1R1–R4已完成；B分支去重资产索引已完成；总体认识最终验收尚未完成。下一步建立E分支去重资产索引，再进行F。** 当前优先遵循[阶段0研究边界、资料来源与反路径依赖约定](W005_STAGE0_SCOPE_SOURCE_AND_ANTI_PATH_DEPENDENCY_PROTOCOL_2026-11-29.md)。本阶段不提出具体研究问题、方法候选或实验方案。

## 1. 项目目标与当前阶段任务

项目长期目标依据[main RESEARCH_TOPIC](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/RESEARCH_TOPIC.md)：面向真实同配属性图的无监督节点级GCL，发展有独立贡献、能够改善冻结节点表示分类的完整方法。

当前任务不是选题或方法发展，而是先基于已有研究资产形成对GCL的总体认识：理解不同完整学习方式、方法之间的真实联系和差异、作者证据及其边界。用户已判断当前B/E/F积累及R1/R2核验足以进入总体认识整理，暂不开展大范围文献拓展；若整理或独立审查发现具体重要盲区，再定向补充原始资料。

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
| 阶段0：研究边界、资料来源与反路径依赖约定 | **完成** | 已建立正式协议，持续作为阶段1资料来源、隔离和反路径依赖的执行依据 |
| 阶段1：总体研究认识 | **R1–R4完成；B去重资产索引完成；E/F去重资产索引待建** | 已恢复B/E/F并完成R1–R4及B去重索引；当前继续整理E/F主入口、补充记录、简要研究内容和证据状态。尚未进行阶段1最终验收，不提出具体研究问题或方法 |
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

**资产身份核对R1–R4已完成；B分支去重资产索引已完成；阶段1总体认识尚未完成。**

本地214份Markdown资产已完成目录盘点和身份核对，确认10组重复关系、21份文件实例对应10篇不同论文，形成203个已确认身份组。该数字不是唯一论文数，也不是合规节点级GCL方法数量。

新增固定成果：
- [R1资产盘点](W005_STAGE1_ASSET_INVENTORY_R1_2026-11-29.md)
- [R2七组同名论文身份核对](W005_STAGE1_ASSET_IDENTITY_R2_SAME_NAME_RECONCILIATION_2026-11-29.md)
- [R3十二项跨分支共享引用核对](W005_STAGE1_ASSET_IDENTITY_R3_SHARED_REFERENCE_RECONCILIATION_2026-11-29.md)
- [R4不同文件名下的同论文记录与近似名称排查](W005_STAGE1_ASSET_IDENTITY_R4_DIFFERENT_FILENAME_DUPLICATE_RECONCILIATION_2026-11-29.md)
- [B分支去重研究资产索引](W005_B_DEDUPLICATED_ASSET_INDEX_2026-11-29.md)

**B索引计数：** B README登记64份本地文档、10项共享/外部引用和3项线索。合并PNS/Probing重复后，B本地为63个不同论文/资产入口；10项共享/外部引用中，8项指向E/F当前主文档，2项指向旧integrated-review报告并按阶段0隔离；另有3项线索级资产。DAENS线索文件只是DAENS单篇文档的导航指针，不另计。故当前阶段可调用的B资产索引为74项（63+8+3），不含2项隔离历史引用。

**下一步只做资产索引的第二部分：E分支。** 沿用B索引的简洁口径：正式题名、唯一主入口、重复/补充文档、简要研究内容、证据状态和必要备注。不要把机制拆成固定字段，不建立统一分类，不复制单篇文档，不在本轮综合总体GCL认识。完成E后再进行F。


## 7.1 用户最新明确要求：研究目的、成果形态与术语

本项工作的目的不是撰写GCL综述或建立统一分类体系，而是形成能够服务后续研究问题判断、相关工作比较和完整方法发展的可靠知识基础。总体认识应让后续研究能够：找到真正相关的已有方法；理解其完整学习方式及其对节点表示的作用；判断方法间真实联系与区别；继承有依据的成熟机制；避免重复已有工作；清楚知道哪些结论有证据、哪些仍未知。

阶段1成果采用三层关系：
1. **单篇方法文档**：详细事实来源，保留原文术语、完整方法、作者实现、作者实验及未知内容；
2. **研究资产索引**：去重盘点B/E/F资产，简要说明每项研究的内容、证据状态、研究任务性质和详细文档位置，负责查找，不负责强制分类；
3. **总体研究认识**：综合和比较不同完整学习方式及其关系，不重复抄写单篇文档，不以固定数量的代表论文代替覆盖盘点。

完整学习过程是分析论文的视角，不是固定模型框架。B/E/F主题以及F的T1–T8、C1–C6只作为来源分支的内部组织和检索工具，不作为GCL领域统一分类。

术语跟随论文实际表述。anchor在部分对比学习/GCL论文中使用，但不是所有GCL方法的通用必需术语；query/key通常属于特定query-key、记忆库或目标网络机制，不作为通用分析字段。只有原文/代码使用或解释具体公式确有必要时才使用。优先按实际对象写节点/节点表示、正负样本、参与比较的表示、群体/邻域/子图/全局摘要、损失项、参数更新和最终读出。图消息传递中的邻居与损失中的比较对象只在有必要时区分，不罗列无关角色。

阶段1最终质量不按论文数量、表格数量或报告长度衡量，而看知识是否准确、可查找、能比较完整方法、能解释节点表示形成，并能清楚呈现证据边界。

## 8. 历史文件归档

阶段0之前的W005 STATE、研究路线和RESEARCH_GUIDE已保留快照，供历史追溯，不作为阶段1的当前指令或资料来源：
- [阶段0前STATE快照](archive/W005_STATE_PRE_STAGE0_2026-11-29.md)
- [阶段0前研究路线快照](archive/W005_RESEARCH_ROADMAP_PRE_STAGE0_2026-11-29.md)
- [阶段0前研究指南快照](archive/W005_RESEARCH_GUIDE_PRE_STAGE0_2026-11-29.md)

历史详细研究报告不删除；是否重新使用须符合阶段0资料边界及用户后续要求。
