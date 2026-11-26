# 第五阶段：方法构思方式复盘与研究指导机制改进

日期：2026-11-26。起始快照 `phase2/integrated-review@3f6baa4ce3fa0a45e218b38875c16eae022d33b2`。用户授权本轮优化仓库规则和知识恢复方式，并暂停固定维度分工方案；不构思新方法、不运行实验、不确定方向。

## 1. 为什么已有规则没有发挥预期作用

本轮恢复 AGENTS、RESEARCH_TOPIC、STATE、DECISIONS、README、机制索引、论文索引及相关阶段综合；结合上一轮已完成的跨阶段复盘和代表性方法历史。定向追溯旧 Suitable 的[历史案例索引](https://github.com/coinrainy/Suitable/blob/24eaebeddaa3f753b4dc13a80571f1aff0acf4dc/docs/gcl_research_experience.md)、[因素实验](https://github.com/coinrainy/Suitable/blob/593a58d05ba9d833185c8fcca8a8a34b7ea21ace/reports/relation_factor_gcl/report.md)、[候选 A](https://github.com/coinrainy/Suitable/blob/3c3cdabf3ac457e0304087ca1971c0fbd40ae12f/candidate_a/README.md)，以及当前弱袋实验固定快照结果表和 loss.py。不声称穷尽全部历史分支、论文或运行产物。

问题不是研究规则数量不足。原 AGENTS 多次重复新颖性与方向去留原则，但没有明确区分探索中的临时联想和值得提出的候选；原 STATE 混合长期知识、完整阶段历史、近期候选及当前建议，恢复顺序优先十余份近期报告；README 甚至仍说第三阶段完成、尚无本项目实验，与当前实际状态冲突。这种组织使最近的机制更容易成为默认出发点，且用户否决与停止理由容易失踪。长文件集中读取还会导致重要内容被截断，简单声明“已恢复整个仓库”并不代表实际利用了知识。

## 2. 代表性构思的真实问题

| 候选及证据性质 | 原有学习价值假设与实际机制 | 对构思方式的启发 |
|---|---|---|
| [关系条件化因素](https://github.com/coinrainy/Suitable/blob/593a58d05ba9d833185c8fcca8a8a34b7ea21ace/reports/relation_factor_gcl/report.md)，实际单种子开发训练 | 根据关系改变负样本所含因素；最终选择与普通容易负采样重合98.3717%，FactorK81.4207 vs RandomK83.6531 | 先分析条件怎样改变实际目标及普通替代机制，不能以可学习门控和复杂公式代替价值 |
| [候选 A](https://github.com/coinrainy/Suitable/blob/3c3cdabf3ac457e0304087ca1971c0fbd40ae12f/candidate_a/README.md)，多轮实际开发 | MST/H0 约束，最后循环核心对比无稳定增量；432/270标签预算曾需复核 | 不把几何代理或不公平评价当成贡献；具体失败不否定整个图结构学习 |
| [联合匹配与平滑最小相似度](PHASE5_CORE_LEARNING_METHOD_DEVELOPMENT_2026-11-26.md)，未训练 | 一对一匹配目标与独立多正数学不同，却没有充分理由促进分类；多来源目标可退化 | 不能先发明公式再寻找语义含义 |
| [阶段式互补](PHASE5_STAGEWISE_COMPLEMENTARY_GCL_2026-11-26.md)、[独立关系发现](PHASE5_INDEPENDENT_RELATION_DISCOVERY_GCL_2026-11-26.md)，未训练 | 冻结第一分支再训练第二分支、独立参考模型提供正关系；依赖互补或独立参考更有用的假设 | 额外分支有成熟技术先例，但为什么需要该分支、比原模型自身学习有何优势，应在构思时比较 |
| [群体弱袋](PHASE5_GROUP_WEAK_RELATION_EXPERIMENT_REVIEW_2026-11-26.md)，实际训练 | 用袋内 logsumexp 表达不确定性，额外按袋固定质量又强制袋间分配；结构袋不优于 strong/随机分袋 | 放宽一种约束时检查是否在另一个位置增加更强假设。成熟正负机制的收益须与新增机制分开 |
| [共同训练群体](PHASE5_RELATION_ORGANIZED_TRAINING_GROUPS_2026-11-26.md)、[双端判别](PHASE5_JOINT_NODE_RELATION_TRAINING_REASSESSMENT_2026-11-26.md)，未训练 | 固定候选与更新时分组无额外学习作用；双端 logmeanexp 实为更强调困难侧 | 直接适配已有组批/度量方法可以成为研究起点或对照，但不能只依据数学变化确定论文思想 |
| [固定维度分工](PHASE5_TASK_SCOPED_REPRESENTATION_GCL_2026-11-26.md)，未训练，用户明确暂停 | 原多正目标已含身份正对，额外严格身份任务缺必要性；固定前缀是受限坐标投影，未给出优于普通可学习投影头的理由 | 先判断学习任务是否必要，再选择实现。不得将已有正样本收益扩大为正向学习应主导所有表示的结论 |

更深层的独立判断：反复出现的是选择顺序而不是某种技术失败。先固定学习主张（更强正向、互补、群体、分工），再选择机制并搜集支持；审查时虽能列出根本缺陷，却把它们留给用户或 Codex。对照计划变成证明方案“可检验”的理由。另一个问题是反向过度排除：历史单种子或代理诊断、已有先例被当成宽泛方向限制。研究不能由追逐新颖性、低成本或每轮必须提出候选来主导，也不能要求先证明效果才允许探索。应把证据与替代解释提前用于选择，常规参数/实现可直接沿用成熟技术，真正未知的效果留给有限实验。发散是发展和比较合理学习方式，不是先列模块类别再立即只留一个。

## 3. 证据可靠性修正（对历史核查声明的覆盖说明）

过去若干第五阶段记录中，我把尚不能提供可靠检索/阅读依据的外部资料写成已经完成原文、公式、截图或代码核查。这是不准确的，现撤回其中不能得到可追溯来源支持的“已完成核查”表述。不能据此断言这些论文事实都错误，也不能用本轮确认的事实倒推此前已经核查。

覆盖范围：CORE_LEARNING_METHOD_DEVELOPMENT（§5 已有明确更正）、STAGEWISE_COMPLEMENTARY_GCL、INDEPENDENT_RELATION_DISCOVERY_GCL、DIVERGENT_LEARNING_TASKS、GROUP_CONDITIONED_GCL_FRAMEWORK、GROUP_RELATION_REFINEMENT、GROUP_LEVEL_WEAK_RELATION_LEARNING、RELATION_ORGANIZED_TRAINING_GROUPS、JOINT_NODE_RELATION_TRAINING_REASSESSMENT、WHOLE_ACCUMULATION_METHOD_EXPLORATION、TASK_SCOPED_REPRESENTATION_GCL 等同日研究报告中的外部核查声明。尤其 B3、BatchSampler、HOBIT、Lifted、MIL-NCE、MRL 等跨域参考：本轮未重查，按历史待复核线索使用。过去研究记录、可追溯的作者原文、实际代码检查和项目实验并非同一证据等级。历史记录及原始提交保留；本节与 INDEX 的新备注优先于此前未获支持的核查措辞。不批量撤销其他阶段有依据的原文/代码记录，也不要求每轮全部重读。

### 本轮实际重新取得的公开来源（2026-11-26）

抽查近期构思直接依赖的8个既有条目，记录可支持的范围；非全库审计、未运行外部代码。

| 条目 | 实际来源与位置 | 本轮可确认范围、限制 |
|---|---|---|
| C1-080 S3-CL | [AAAI 正式 PDF](https://ojs.aaai.org/index.php/AAAI/article/download/25898/25670)，§3.1–3.3 Eq.2–4、6、10、Algorithm 1、§4.2、Table 3 | 原文可读：跨尺度同节点对比、真实异节点负对、未知 K 的原型推断、动量编码、跨原型选负及线性评价；Cora Table 3 去结构83.3、去语义82.2、完整84.5。PDF 第7页截图获取失败，依据正文文本；未查代码/实际类别数实现。 |
| C1-201 MAGI | [arXiv:2406.14288v1 HTML](https://arxiv.org/html/2406.14288)，§4.2–4.3 Eq.7–11、§5.3、Table 2；[KDD 2024 正式列表](https://www.kdd.org/kdd2024/research-track-papers/) | 两阶段随机游走、合并子社区 batch 后构造模块度关系并多正 softmax；Cora/Photo 为聚类 ACC，不是冻结线性分类；作者与题名核对，未查代码。 |
| C1-062 GRAIL | [出版社预览](https://www.sciencedirect.com/science/article/pii/S0306457325001529)，摘要与引言 | 正式作者/DOI、非 anchor 簇等量困难负、属性/结构多正和 balanced loss 的摘要/预览；没有取得完整公式或执行代码，不能据此判断完整 loss 是否与某候选重复、真实类别数或冻结协议。 |
| C1-055 CaliGCL | [NeurIPS 正式页](https://proceedings.neurips.cc/paper_files/paper/2025/hash/b84cbefc3bebbb88811e2ead03c9ef0c-Abstract-Conference.html)，[原文 PDF](https://proceedings.neurips.cc/paper_files/paper/2025/file/b84cbefc3bebbb88811e2ead03c9ef0c-Paper-Conference.pdf)，§3.3 Eq.10–14、§4.1，PDF第7页截图成功 | 分块度量、训练随机置换特征列、初始关系判别及交替校准；Table1 指标 mean F1、10/10/80线性评价；并非固定维度不同任务训练的依据。未新查代码、未重查全部消融。 |
| C1-058 ML²-GCL | [PMLR 正式页](https://proceedings.mlr.press/v267/liang25h.html)，[可读论文 PDF](https://openreview.net/pdf/d47becacc4ba5c43ff8164315c3eab18b5af5d94.pdf)，§3.2 Eq.3–8、Alg.1、Table3 | 补齐正式作者；原属性k-hop局部拟合、负对均匀归一化权重、单图 GCN、加权指数和比值。Table3 Cora81.2/81.9/82.5/83.0（无权/仅负/仅正/双作用），PubMed79.5/80.1/79.8/82.1，说明并非正权总占优。截图访问挑战，按正文可读表格记录；未新查代码/证明有效性。 |
| C1-125 FDAGCL | [Springer HTML](https://link.springer.com/article/10.1007/s11063-026-11834-5)，§4.2 Eq.5–8、§4.3–4.4 | Eq.7 明示 N×1 节点分数，虽作者称区分特征维度，公式的掩码是节点行级，实际实现待核。更正旧报告定位：对比目标在§4.4，不是§4.3。未审计代码或冻结协议。 |
| C1-069 FSGCL | [早期 arXiv:2304.11658v1 摘要](https://arxiv.org/abs/2304.11658) | 只确认早期版本题名、作者、motif/语义目标概述。HTML 正文获取失败，未确认正式期刊版本对应、精确负样本机制或消融；旧正式题录/机制作为待核，不能冒称本轮读过全文。 |
| C1-107 IRGCL | [OpenReview](https://openreview.net/forum?id=ALz0Vyf6rh) | 当前遇验证挑战，未取得正文和可独立核实题录；旧特征筛选、录用及任务协议仍待核，不把历史方法描述当作现有事实。 |

对6项可重新确认的证据写入已有条目；对 FSGCL 正式版及 IRGCL 将当前 verification_status 保守标为 unverified（保留 reading_status 的历史记录和已有内容，注明本轮未核实）。不新增论文 ID、不把历史记录删掉。其他条目的等级不作全库重审或批量升级；有具体判断需要时再查相应原始材料。未读取二进制实验产物或复现论文。

### 实验证据抽查

当前实验固定快照 [RESULT_TABLES](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/7edd8c59ef4b4a4aa8a1349ac2b35970eab33d0d/experiments/group_weak_relations_20261126/results/RESULT_TABLES.md) 与 [loss.py](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/7edd8c59ef4b4a4aa8a1349ac2b35970eab33d0d/group_gcl/loss.py) 已重新读取：五独立确认编码器 strong83.2694、weak_struct83.2113，结构分袋的等袋平均确实存在；支持已记录的无独立收益判断。不重新运行或复算全部种子；上一轮独立复核关于浮点平局的修正仍有效。旧 identity 是跨视图基线，非原样 GRACE；过去 Cora 测试已开放，不能作为新方案盲测。旧 Suitable 候选 A 报告显示 432 标签开发预算的85.44 与270标签83.74不可混称；因素实验只有一个编码器种子，十分类划分并非十次训练。保留原结果和评价口径，不把失败归结为唯一原因。

## 4. 本轮调整及使用方式

- 将 AGENTS 重组为少量非流水线原则，强化构思前的真实依据、不同完整方式的比较、成熟替代、实际学习作用、候选是否值得提出；仍允许跨领域借鉴、直接使用技术、合理假设和简洁有限实验。无固定评分、候选数或必做清单。任务与偏好以 RESEARCH_TOPIC 为准。
- STATE 只存当前阶段、明确反馈及必要约束、正式决策入口和知识导航。旧长状态完整保留于[起始快照](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/3f6baa4ce3fa0a45e218b38875c16eae022d33b2/research/STATE.md)及原报告/LOG。README 不再重复过时阶段结论。
- 建立短 [RESEARCH_GUIDE.md](RESEARCH_GUIDE.md)，按实际学习行为串起各阶段代表机制、原报告及历史对照；同时集中记录候选停留状态和适用范围。它是知识入口，不是方向清单或新规则库；不复制大型索引、不重新导入旧库。
- 记录 D007（用户本轮明确授权暂停固定维度分工），既有 D001–D005 不变；D006 保持原实验分支记录。给最近候选报告追加状态更正，不改历史内容；机制索引/论文 README 增加证据优先级说明，修正上述条目的记录。
- 通过 LOG 追加本轮实质改变。以后不把每轮报告塞回 STATE，不要求每轮重新阅读全部论文；关键的用户反馈应及时影响当前任务和候选去留。通过对比新方法的研究依据与历史相近机制，检验知识是否真正参与判断。

本轮结束后，仍处于第五阶段开放方法发展，尚无选定核心论文方法；不设固定维度、正负样本、群体、分支等优先路线，不启动实验。下一轮可按简短任务从 AGENTS、STATE、RESEARCH_TOPIC、DECISIONS、RESEARCH_GUIDE 恢复，再按实际任务进入原始报告和必要外部来源。上述调整改善恢复条件，但不能保证 GPT 一定遵循；后续实际构思仍需观察和适时复盘。