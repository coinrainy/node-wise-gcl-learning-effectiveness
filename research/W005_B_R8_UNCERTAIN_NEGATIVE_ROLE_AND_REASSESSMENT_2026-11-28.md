# W005-B R8 — 不确定负关系的保留、暂缓与重新组织
2026-11-28。恢复main共同指导/主题/共同知识、W005总路线/STATE/方法资产规范、B STATE/R7/历史覆盖复核与B/E/F最新目录；恢复历史C1-040/110/156/157等记录及B/F方法证据。任务目标不是新建关系三分算法，而是核已有成熟学习方式的实际对象、关系证据、比较职责、训练反馈及最终表示。仅B分支，无训练、新候选定稿、正式选题。

## 一、实际核查与资产
| 方法 | 本轮证据和边界 | 主文档 |
|---|---|---|
| CGDS | KBS2024正式题录及可见作者预览；新明确预排序与动态边界，完整损失/日程/读出仍未得 | [CGDS](w005_methods/CGDS.md) |
| MDGCL | 匿名TMLR审稿公开稿Eq6–10/Alg1/Table2/Fig6–7，截图遇验证，正式发表/作者/代码未确认 | [MDGCL](w005_methods/MDGCL.md) |
| AGE | KDD2020原文、固定thunlp/AGE@f5ee4195 train/model/optimizer/layers主路径，邻近图表示学习、非传统身份GCL | [AGE](w005_methods/AGE.md) |
| FNC | WACV2022原文/消融、google-research/fnc@adf5da5d objective/run/README，视觉SSL | [FNC](w005_methods/FNC.md) |
| IFND | ICLR2022正式原文/arXiv v6、Eq1–5及Table6；官方repo入口404，视觉SSL | [IFND](w005_methods/IFND.md) |
五份新增独立主文档，明确分层；累计38个方法入口（32本分支、6共享，包含部分核实、审稿稿、邻近及跨域，不是38个完整适配GCL或新精读论文）。FNC/IFND是有实证的相近学习思想，不替代尚缺完整图方法。PDF可读稿/截图限制见主文档。未运行作者代码。

## 二、同一“不确定关系”实际可能承担不同职责
| 方法 | 关系信息与刷新 | 不确定/选中对象实际怎样学习 |
|---|---|---|
| CGDS | 预处理结构属性排序、课程改变边界 | 模糊区延迟参与，逐步扩正负；精确分母/其他任务未得 |
| AGE | 初始滤波属性，随后全局当前表示pair排序、周期重选 | 两端做独立pair BCE，中央不直接比较；逐渐收缩高低端池，无普通身份负分母 |
| MDGCL | 独立f/g、三增强，两模型相似一致性，每轮阈值+Bernoulli | 原身份正，去偏负项；按Eq9/10同score和同候选子集条件化简为消除选中负+缩放剩余，非直接吸引 |
| FNC | 同实例support视图、当前表示max/mean及筛选 | elimination从负分母去除；attraction平均额外正log概率，完整分母保留；公开主代码为attraction+multi-crop |
| IFND | 逐epoch聚类及个体置信度、接受比例0→100% | 未接受仍是独特实例，原负职责保留；已接受同簇真实实例负消除或额外正；最终elimination |
| IFL | warmup后周期性当前关系选取 | 额外加权匹配，原真实全池不移除；未选节点仍负 |
| DGCL-PU/NML/AdaS | 原图估计+在线相似、学习负度量反馈、非单调负权及极化等各异 | 重分配真实负作用，非自然等同于关系暂缓 |
| GraphTP/WLGCL | 当前原型相对概率筛选、结构及表示证据异或 | Bernoulli选择真实负参与；WLGCL公开代码异或供合成源，真实池保留 |

核心分析（不写成作者结论）：
1. 固定候选/关系时，普通InfoNCE负logit导数为p_j；移除选中负给该logit直接0梯度，并改变剩余负的相对竞争。FNC/IFND吸引在全候选分母内改为p_j−1/|P|；并不保证所有选中项当前都获净吸引。IFL为T_i p_j−w_ij，原池竞争与额外要求共存。暂停直接pair、延迟使用伪标签、降负作用、重新分配正目标的区别不可省略。不能推出节点整体嵌入相似度必保持或单调变化。
2. MDGCL中令n=N−1，M=|F|，Eq10的τ+=M/n；Eq9在同分数且F是真实负子集、0<M<n时，修正质量n/τ−[(Σ_all exp)/n−τ+Σ_F exp/M]恰等于n/(n−M)Σ_{not F}exp。没有额外直接吸引项；边界M=0/n、双视图负池及实际实现未核。双模型关系估计可有价值，但不同增强和额外容量可能是替代解释。不能凭草稿或表格认证贡献。
3. AGE与CGDS日程不同：一个动态表示重排序并收缩两端，另一个固定关系序扩大参与。IFND暂缓采纳伪关系时仍学习普通实例竞争，接受比例增大不等于具体个体状态只改变一次。FNC即时过滤不等于有持久未确定关系状态。已有直接三段/课程先例，不把分区或日程本身认作创新。

## 三、实证及既有研究联系
FNC Table1视觉100epoch基线66.41，最佳elimination67.43（top8）、attraction68.16（top4），非同筛选条件；Fig4/5吸引更依赖可靠识别。IFND Table6视觉CIFAR100固定k100：原71.5，从头全采纳消除71.3，100/1000轮一次性启用73.1，线性0→100%消除74.0，同线性吸引70.2；不能外推图。其多粒度K包含等于真实类数设置，原文精确实现与K独立性不可认证。MDGCL匿名稿报告Cora81.5→84.6等，非匹配容量独立证据。AGE公开代码聚类下游用预设真实簇数及DBI选择，不是冻结分类；实际非负归一化内积作BCE logits与原文概率BCE记法不同。FNC/AGE均未执行。
F分支已核C2F（[共享主文档](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/C2F.md)）：粗/细目标共用真实负候选矩阵，原图分布作额外关系参照，Eq12方向/目标梯度待核。CurGL（[共享主文档](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/CurGL.md)）按聚类熵分配不同任务，后期可全进入中心竞争而退出传统真实负；节点聚类协议/真实K边界。RGRL（[共享主文档](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/RGRL.md)）原生为关系分布学习非身份负；既有[Suitable固定记录](https://github.com/coinrainy/Suitable/blob/2c519a1f04bc9b41e054fa1d569b95c4fd30f2c8/runs/rgrl_teacher_input/comparison.json) native→clean teacher Cora83.5655→81.0839、CiteSeer70.3680→69.3729，JS下降而分类下降（1encoder seed、历史test-guided）。复用已核资产及历史对照，不新建F文档或宣称新复现实验。W003匹配统一q85.3429与条件85.3167锁定测试表明简单鲁棒目标可能已经覆盖部分需要；不能由代理关系更可靠直接推出分类价值。
研究入口仍开放：关系判断什么时候应进入真实对比任务、同一关系的实际学习职责、不同负对象能否形成互补判别要求。避免默认正样本扩充、复杂估计、双编码器或迁移视觉课程；既有方法的作用和反例是后续发展依据而非固定选题。

## 四、尚未核清的直接图方法与本轮质量
- LocWGCL [TCSVT2024 DOI](https://doi.org/10.1109/TCSVT.2024.3370149)：作者摘要和此前GA-GCC复述支持局部一/二阶假困难负权调节，原完整目标/源码未得，不认作暂缓/再分配。
- PMGCL [IJMLC2026 DOI](https://doi.org/10.1007/s13042-025-02924-2)：前次Alg1可见warm-up/BMM多正，未选节点真实负职责/重新拟合/读出未知，本轮仅复核可见题录摘要。
- LAD [Neurocomputing2026 DOI](https://doi.org/10.1016/j.neucom.2025.131954)：局部生成观察及局部样本假负去偏，原完整方法未得，不恢复增强主线。
- PUGCL [TCSS2026 DOI](https://doi.org/10.1109/TCSS.2026.3713233)：逐anchor成对不确定性摘要，未得实际负目标/梯度及源码。
- AGCL [Neurocomputing2024 DOI](https://doi.org/10.1016/j.neucom.2023.127019)：局部/全局扩散、迭代选正负、AGCL-light预选候选的摘要，作者主页/OpenReview下载受限、未确认源码。不能据摘要认作已核完整机制。
CGDS核心目标与课程公式仍受限；MDGCL不是已确认成熟发表方法。**B8部分达成**：实质扩展了比较职责、动态关系采纳、重新排序及公式核查，但原定直接GCL缺口未全部解决。保留未获全文/实现，不将重复尝试受限链接当进度，允许在后续实际方法发展时按需补核。不是方向充分覆盖、定题或新效果。

## 五、下一轮安排 B9
转回B2/B6中尚未展开充分的真实负对象之间的互补判别学习。优先研究有完整公开原文和实现的SUGRL（[AAAI2022](https://cdn.aaai.org/ojs/20748/20748-13-24761-1-2-20220628.pdf)，[源码](https://github.com/YujieMo/SUGRL)）实际multiplet及不同负要求；按关联度核NCLA（[AAAI2023](https://ojs.aaai.org/index.php/AAAI/article/download/26168/25940)，[源码](https://github.com/shenxiaocam/NCLA)）以及其它有真实负区别职责的直接方法。SUGRL/NCLA本轮仅定向确认原文/源码入口，未精读，非预定底座。复用RELGCL、C2F、SimGRL、DCMSL/DPCAC及W001同预算反例；明确各负集合/比较目标在完整框架中是否真的改变不同节点的学习要求、是否只是数目/权重/一般正辅助、最终冻结读出。不要把多负对象自动变成群体、增强或仅分组采样。保留B4/B5/B8原文缺口；继续成熟方法关联研究或用户明确选择的发展，不预先自动收束/训练。记录实际关联报告、单篇主文档及进度质量。