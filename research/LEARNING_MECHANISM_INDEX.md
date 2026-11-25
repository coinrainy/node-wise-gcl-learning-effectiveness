# 候选一：学习机制索引

- 所属工作分支：phase2/integrated-review
- 目的：按“实际学习机制”而非仅按论文名称或旧研究方向恢复已有知识，减少重复阅读和机制误判。
- 范围：当前已整合的第一阶段知识、phase2/direction-2 和 phase2/direction-3 专题研究。
- 性质：工作索引，不是穷尽性文献库、固定方向分类或创新空白清单。

## 使用说明

- 先按机制查找，再打开对应专题报告；不要因为索引中出现某篇论文就认定其已全文精读或完全符合任务约束。
- “已有先例”只指具体机制已有研究，不表示整个宽泛方向已解决。
- “任务不匹配”不等于思想无价值；跨领域或邻近任务工作仍可提供机制参考。
- 一篇论文可以对应多个机制；一个机制也可以跨越旧方向二、方向三。
- 只有发现实质不同的新机制、重要证据修正或新的覆盖边界时才更新本索引；不为每次论文提及重复新增条目。

状态说明：
- **ESTABLISHED**：已确认有直接 GCL 先例，普通形式不宜再称为首次提出。
- **PARTIAL**：已有相关机制，但目标、作用方式或任务条件并不完全相同。
- **NEEDS_REVIEW**：关键原文、官方代码、任务协议或实验仍未核实。
- **PAUSED**：当前具体研究路线暂停，不主动制作简单变体。
- **OPEN THEME**：主题尚未充分研究，保留开放探索；不代表创新空白已被证明。

## A. 节点关系及正负竞争

| 机制 | 代表工作 | 实际学习作用 | 当前覆盖判断 | 主要证据/边界 |
|---|---|---|---|---|
| 负样本真实性/困难程度估计 | ProGCL | 估计候选负样本的真实性或困难程度，改变负项作用 | ESTABLISHED | 不等于准确识别真实语义类别 |
| 非单调负样本权重与极化 | AdaS | 调整不同相似度负对的训练贡献，并通过极化项改变相似度分布 | ESTABLISHED | PU 风格先验参数的具体配置需区分 |
| 可学习负关系度量 | NML-GCL | 通过内外层优化学习负关系度量/权重 | ESTABLISHED | 不等同普通余弦相似度加权 |
| 节点对语义一致性校准 | CaliGCL | 利用结构/属性初始关系训练判别器，并根据当前表示迭代校准正负关系 | ESTABLISHED | 与状态反馈交叉 |
| anchor-negative / pairwise 不确定性 | AUGCL、PUGCL | 用不确定性估计改变节点对或负样本作用 | PARTIAL / NEEDS_REVIEW | PUGCL 完整目标仍需核查 |
| 噪声边关系平滑 | NeRS | 对不可靠连接关系进行平滑，并结合多跳视图 | PARTIAL / NEEDS_REVIEW | 出版商摘要/引言已查，完整公式待核 |
| 邻居多正样本 | LOCAL-GCL | 每个邻居作为独立正对象参与训练 | ESTABLISHED | 不等同先聚合邻域再对齐 |
| 邻居显著性与软正样本 | HomoGCL | 根据当前表示软聚类估计邻居显著性，扩展正样本并保留负样本 | ESTABLISHED | 聚类数是预训练超参数；需区分是否依赖真实类别数 |
| 中心—邻域聚合对齐 | N2N | 将邻域成员聚合为表示，与中心节点建立关系 | ESTABLISHED | 不等同多个邻居分别作为正样本；公开训练脚本的类别输出维度依赖需区分论文和代码 |
| 多跳群体相对排序 | RELGCL | 比较不同 hop 群体的整体相似度，构造相对关系目标 | ESTABLISHED（机制先例） | 不保留标准节点级 InfoNCE 负样本池；作为思想参考而非完整任务匹配 |
| 集合级关系矩阵/谱目标 | QARe | 通过集合关系矩阵及谱信息组织整体关系目标 | NEEDS_REVIEW | 特征值排序、目标符号和优化方向需要完成原文/代码核查 |
| 全局/局部关系分布 | RGRL | 根据节点相对局部和全局参考对象的关系分布学习 | PARTIAL / NEEDS_REVIEW | 负样本池和冻结评价协议需核查 |
| 节点 InfoNCE + 局部子图整体匹配 | FOSSIL | 联合节点级对比和局部子图 FGWD | PARTIAL / NEEDS_REVIEW | 需区分组合目标的实际作用和任务边界 |
| 跨视图最优传输关系 | GALOPA | 通过 OT 计划组织整体对象关系对齐 | PARTIAL / NEEDS_REVIEW | 不等同传统节点正负样本对比 |
| 二阶节点关系模式 | GCHCL | 将二阶关系模式作为学习对象 | PARTIAL | 传统节点负样本适配需核查 |
| 层间节点表示对比 | LCN | 同一节点浅层/深层表示为正，其他节点的层内和跨层表示为负 | ESTABLISHED | 原文方法与消融已读取；冻结实现细节仍可按需要核对 |

**专题证据：**
- [方向二机制比较](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/direction-2/research/phase2/direction-2/MECHANISM_COMPARISON.md)
- [方向二群体关系研究](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/direction-2/research/phase2/direction-2/GROUP_RELATION_REVIEW.md)
- [方向二重新审视](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/direction-2/research/phase2/direction-2/REASSESSMENT_2026-11-25.md)
- [EA-MGCL 核查](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/direction-2/research/phase2/direction-2/EA_MGCL_AUDIT_AND_DIRECTION_DECISION_2026-11-25.md)

## B. 节点与群体/社区关系

| 机制 | 代表工作 | 实际学习作用 | 当前覆盖判断 | 主要边界 |
|---|---|---|---|---|
| 节点—社区原型对比 | gCooL、DPCAC、EA-MGCL（论文主张） | 节点与所属社区中心建立正关系，其他中心作为负候选 | ESTABLISHED | gCooL/DPCAC 公开配置依赖真实类别数；EA-MGCL 关键实现未核 |
| 社区强度调节节点对比 | CSGCL | 社区强度参与增强和节点对 logit 竞争 | ESTABLISHED | 不是节点—社区原型对比，也不是社区—社区 InfoNCE |
| 节点级关系加权 + 社区池化对比 | DCMSL | 保留节点负样本，并用社区池化表示进行跨视图对比 | ESTABLISHED | 是自动社区、节点负样本保留、社区池化联合优化的重要任务适配先例 |
| 节点—社区—社区多任务主张 | EA-MGCL | 论文声称三层对比任务与 encoder augmentation | NEEDS_REVIEW | 社区数、各目标正负对象、节点级分母和冻结评价未核实 |
| 社区作为主要对比单位 | IGCL-CS、CL-GCL、Dual-Kernel GCCL 等 | 社区表示参与或替代节点级对比单位 | ESTABLISHED（邻近机制） | 不应等同保留全体节点级负样本 |
| 群体强度与节点重要性 | CSGCL、DCMSL | 群体差异或节点重要性改变节点关系/增强作用 | ESTABLISHED | 不意味着所有节点都要被赋予相同学习权重 |

注意：社区结构约束、节点—社区中心对比、社区—社区对比和群体条件化节点对比是不同目标，不能统一称为“社区级对比”。

## C. 状态反馈与学习任务调整

| 机制 | 代表工作 | 状态/反馈依据 | 实际改变 | 当前覆盖判断 |
|---|---|---|---|---|
| 节点状态相关正则化 | POT | 节点紧致度/最坏增强对比间隔代理 | 在 InfoNCE 上增加节点级正则 | ESTABLISHED |
| 困难节点承担额外任务 | HCHSM | 当前正负节点—图 MI 判别差 | 全节点基础任务，困难节点增加子图/节点任务 | ESTABLISHED |
| 当前表示驱动关系重估 | IFL-GCL | 当前节点表示相似度 | 周期性发现潜在正样本、调整负样本集合 | ESTABLISHED |
| 通道损失驱动表示路由 | ASPECT | 节点当前不同谱通道的对比代价 | 调整节点低/高频表示融合 | ESTABLISHED |
| 聚类状态驱动任务分配 | CurGL | 当前聚类熵 | 实例级与聚类级任务之间分配节点 | ESTABLISHED（机制先例） |
| 表示—判别器闭环校准 | CaliGCL | 当前表示及语义一致性判别器输出 | 更新判别器并校准关系 | ESTABLISHED |
| 表示不确定性驱动增强/负权 | UGCL | 当前表示到聚类中心的距离分布 | 调整增强及 InfoNCE 负样本权重 | ESTABLISHED（机制先例） |
| 固定先验 + 预定课程 | CGDS、CSGCL | 原始结构/属性或社区强度，预定训练日程 | 逐步改变正负角色或目标权重 | ESTABLISHED |
| 外部 proxy 参考反馈 | DySCoF | proxy 与 target 当前得分差 | 样本筛选和表示正则 | PARTIAL（跨领域参考） |
| 逐样本历史分数反馈 | DISSect | 样本历史 CLIPScore 与当前分数差 | 选择训练样本 | PARTIAL（跨领域参考） |

状态信号不可互换：loss、MI 差、相似度、聚类熵、通道代价和紧致度测量不同对象。不能把它们统一解释成节点分类困难程度。

## D. 历史表示、优化信息与非梯度历史

| 机制 | 代表工作 | 已有先例/研究结论 | 当前状态 |
|---|---|---|---|
| EMA teacher + 节点负样本 | MERIT 等 | 节点级 GCL 已有直接先例 | ESTABLISHED |
| 多阶段历史表示作为独立正目标 | TKC | 视觉领域有先例；静态节点级 GCL 的分类收益未证实 | PAUSED |
| 历史表示/记忆库作为负样本缓存 | MoCo、ConCur | 历史负样本缓存已有先例；不等同多阶段同一节点历史正目标 | ESTABLISHED |
| 多来源教师知识整合 | MARCH、AGSSL/MGSSL 等 | 多教师蒸馏已有邻近先例；不是同一模型时间快照 | PARTIAL / NEEDS_REVIEW |
| 当前梯度作为学习信号 | GradGCL | 当前梯度对比已有先例 | ESTABLISHED |
| 梯度引导结构/目标变化 | ReGCL | 使用输入特征梯度引导结构学习及 InfoNCE 调整 | 已有先例；核心路线属于用户排除的传播—对比协同方向，不重启 |
| 历史梯度重组/预条件 | learned optimizer 等相邻工作 | 在监督 GNN/其他领域有相邻研究；当前无自然的节点级无监督 GCL 迁移 | PAUSED |
| 参数轨迹平均 | SWA | 通用优化/模型平均技术，可作为训练对照 | PAUSED（不作为独立 GCL 贡献） |
| 历史表示分布统计 | BN/DINO 运行统计及 GCL whitening/去冗余 | 历史统计简单平滑不足以构成新的 GCL 学习思想 | PAUSED |
| 隐藏通道历史使用/可塑性维护 | ReDo、Continual Backprop、PFCP | 持续学习/强化学习有先例，静态 GCL 对应问题缺乏直接证据 | NEEDS_REVIEW / PAUSED |
| 快慢模型/持续任务整合 | POCON 等 | 依赖任务流，与静态图 GCL 不自然 | PAUSED |

**关键区别：** 模型参数历史、同一节点历史表示、负样本记忆、逐样本历史得分、历史梯度和历史统计量不是同一种“历史信息”。

## E. 节点参与角色与训练组织

| 机制 | 代表工作 | 具体区别 | 当前覆盖判断 |
|---|---|---|---|
| 困难节点承担额外学习任务 | HCHSM | 全部节点参与基础任务，困难节点额外承担局部/节点任务 | ESTABLISHED |
| 按状态在不同任务间分配 | CurGL | 当前聚类熵决定任务类型，名额受预定课程控制 | ESTABLISHED |
| 每个 anchor 的候选正负角色课程 | CGDS | 根据固定结构/属性先验与课程改变候选集合 | ESTABLISHED |
| 代表节点作为 anchor 和 negative | E2Neg | 代表节点直接对比，普通节点提供局部消息；负样本池也缩小 | ESTABLISHED |
| 选择 anchor 但保留全体负样本的机制 | 本轮理论分析 | 机制上可行，但编码器完整图前向成本不会同步减少 | OPEN / NEEDS_EVIDENCE |
| 节点作为 message source 与 anchor 分离 | E2Neg 等 | 消息来源不必与直接承担对比损失的节点集合相同 | PARTIAL |

Anchor、positive、negative 和 message source 必须分开分析。减少 anchor 不等于减少负样本；代表节点训练也不等于只筛选 anchor。

## F. 尚未充分展开的研究主题（开放线索）

以下主题来自第一阶段知识整合及历史文献映射，当前索引并未完成这些主题的专题核查：

| 开放主题 | 核心对象/问题 | 相关线索 | 当前状态 |
|---|---|---|---|
| 多尺度结构范围与结构单元 | 邻域、多跳、局部子图、社区、全局摘要如何参与学习 | N2N、GraphACL、DGSI、MVGRL、DGI、CSGCL | OPEN THEME |
| 结构模式、角色与位置 | 结构等价、角色、位置、Motif、高阶模式 | Equivalence is All、GCHL、GPSE、Motif-Driven、Transitivity-Preserving | OPEN THEME |
| 图结构条件下的属性信号处理 | 属性作为图信号的频率成分、局部响应和滤波 | SPGCL、S3GCL、LOHA、Graph Spectrum、Feature Splitting | OPEN THEME；注意不重启传播—对比协同路线 |
| 属性关系与结构条件属性规律 | 属性共现、节点—属性关系、属性组合及局部规律 | ASP、Str-GCL、MUSAE、MM-GNN、ASPECT、FAFGNN、GRASS、M3P-GCL | OPEN THEME |
| 自适应图结构与潜在拓扑 | 潜在边、结构去噪、边质量和可学习拓扑 | SUBLIME、ASTRA、ECL-GSR、NCLA、Locality-Aware Rewiring | OPEN THEME |
| 表示几何、维度和分类判别性 | 维度坍塌、特征使用、表示空间和冻结线性分类 | WGCL、nmrGCL、LGCLD、GradGCL、SGRL | OPEN THEME / 部分已有先例 |
| 对比目标与优化机制 | 相对目标、集合目标、目标协调及优化行为 | RELGCL、QARe、NML-GCL及跨领域优化机制 | OPEN THEME |

这些不是固定研究方向或待办清单。后续根据文献和研究价值选择，不需要逐项完成。预测式学习、遮蔽重建不作为候选方向；图增强不是默认的主要创新入口。

## G. 用户决策与助手建议的区分

| 事项 | 当前状态 | 决策来源 |
|---|---|---|
| 图传播与对比学习协同 | REJECTED | 用户明确决定 D001 |
| 方向二独立专题推进 | PAUSED | 用户要求暂停两个独立研究对话 |
| 方向二宽泛研究空间 | OPEN | 尚无用户关闭决定 |
| 方向三独立专题推进 | PAUSED | 用户要求暂停两个独立研究对话 |
| 方向三宽泛训练过程研究 | OPEN | 尚无用户关闭决定 |
| TKC/历史梯度/History Bank 等具体候选 | PAUSED | 专题报告建议；不是宽泛方向关闭 |
| 方向四节点参与与训练组织 | OPEN / 交叉观察视角 | 尚未形成独立方向决策 |

本索引不替代 DECISIONS.md。正式研究决策只按用户明确确认记录。
