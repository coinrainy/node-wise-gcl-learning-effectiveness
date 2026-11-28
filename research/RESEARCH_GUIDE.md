# 研究知识与历史经验入口

> **跨 W 共同知识入口（2026-11-28）：** [成熟完整方法、正面实验、反例及后续发展](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/SHARED_METHOD_DEVELOPMENT.md)。以下保留本分支既有知识及证据；当前工作与历史候选去留以 STATE 为准。优先按实际问题调用 main 的共同证据及原报告，不重建文献池或默认迁回 GRACE。

本文件帮助在具体方法研究中调用已有研究，不规定方向、候选数量或阅读流程。原五阶段安排已结束（D008），以下阶段名称仅用于定位历史资料，不是新的研究顺序。原节点间学习效果主题是开放视角。当前任务以 [STATE](STATE.md) 为准，用户正式决策以 [DECISIONS](DECISIONS.md) 为准。本文件不替代论文、代码和实验原始证据。

最近的[整体审查](REPOSITORY_AUDIT_2026-11-26.md)重点分析知识如何转成具体研究工作。目录和论文记录基本可用；优先补好证据更正与学习机制的连续调用，不再重建文献池或另一套阶段流程。

**W001当前入口（整体复盘与研究方式调整，2026-11-28）：** [整体复盘与方法发展方式调整](W001_METHOD_DEVELOPMENT_RESET_2026-11-28.md)、[D011](DECISIONS.md#d011--w001-从成熟完整学习方式发展方法)。用户同意暂停具体负集合修订链，取消W001默认GRACE底座。复盘两次实际实验及早期证据，区分可避免的设计问题与正常效果不确定性；重新核对完整GraphECL/FB-GCL/SP-GCL/NF-N2N实测资产和作者机制。后续直接从有实际依据的成熟完整GCL发展方法，不把这些例子当新的固定底座或列表。当前状态见STATE，无新训练。

**第二次实验完成后的历史复核：** [Suitable实际实验报告](https://github.com/coinrainy/Suitable/blob/90178214d6fd5531de994a5447bd0c04b26d1128/reports/w001_negative_set/report.md)（90178214）与[GPT独立实现及方法复核](W001_NEGATIVE_SET_EXPERIMENT_REVIEW_2026-11-28.md)。R24在原配方三种子+0.3210，适配配方不稳定；R25 facility不超同预算简单质量/多样性选择。静态输入密度五种子+0.0889，新种子对真实关系置换无优势。实际R25后期代表与普通质量top高度重叠，R24几乎为全局key密度，成熟可靠权不能无条件移作硬选样。暂缓具体修订链，保留宽泛兴趣；B²-Sampling/GRAIL完整机制待核。最新结果仅开发验证。后续以STATE和用户选择为准，无新训练。

**R25方法研究：** [可靠困难度与负样本集合覆盖](W001_REPRESENTATIVE_NEGATIVE_SET_LEARNING_2026-11-28.md)。新增直接GCL先例PNS（ECML PKDD 2021，C1-209），作者DPP单组件有正面结果，源子图框架及实际损失/协议边界保留。R25在成熟GRACE/ProGCL依据下，背景真实负与候选池中新增有效覆盖的可靠代表共同参与同一负分母；集合选择依赖已选成员，不再只独立赋权。成熟简单贪心/quality-DPP与同预算质量top均为重要参照；R24保留全库对照。初始构思已交实验；实际结果见上方复核，GRAIL全文未获。

**历史候选（R24）：** [负节点间软冗余与共同竞争](W001_NEGATIVE_REDUNDANCY_COMPETITION_2026-11-28.md)。用户质疑近期核心假设过多，撤回R22/R23默认实验建议，从ProGCL-weight的可靠困难度、E2Neg代表节点、GRAIL/BCL群体负质量等成熟证据发展：保留完整节点级GRACE，以负节点之间两视图高相似软关系修正重复竞争，全部真实负仍参与同一分母，最终H不变。与R17 anchor→negative可靠性、R21局部难负、历史组独立分母及DPP/HT近似全库区分。GRAIL全文仍未获，初始构思后续已完成实验，见上方复核。完成第九次阶段检查，当前状态见STATE。

**历史候选（R23）：** [跨成员协同的组合式GCL](W001_CROSS_MEMBER_COMPOSITIONAL_LEARNING_2026-11-28.md)。结合MiCE/Modular Meta-learning/TAG/SAGCL完整机制，R22的单步系数梯度不自动代表成员迁移；改由同组两半成员实际完整对比任务选出共享函数组合并交叉应用，全部实际r按原GRACE训练。优先候选非定稿，普通共享残差、节点/群体gate及随机组为强替代。C²GMoE全文未取得。R22及其它合理群体学习组织仍开放；无实验。

**R21实验结束后的历史承接：** [实际实验报告](https://github.com/coinrainy/Suitable/blob/ec862dd43e48c83c28a44675c6e1a1db9b529c0a/reports/w001/report.md)（ec862dd4）及[第二十二轮方法发展](W001_GROUP_SHARED_FEATURE_ADAPTATION_2026-11-28.md)为该次承接入口。R21原始直接/多空间版已经重建，实际负对象替换、同维读出及软关系修订均有实验；当前具体竞争链未稳定优于匹配成熟参照。不要继续把初始交接当未执行任务。R22发展R10附录A的群体共用处理函数：以其他成员实际节点对比任务选择共享特征处理规则，而非把群体关系直接当正负对。新候选未训练、未正式选题；群体共同学习范围开放。C²GMoE正式摘要已有相近群体路由，全文未得，不宣称排重。证据及详细机制见报告、当前权限见STATE。

**历史交接记录：W001进入实验驱动发展（用户已授权准备交接）**：[Suitable任务分支方法交接](https://github.com/coinrainy/Suitable/blob/d514e069a5eda9ba93da5646b3e70b0463af38b3/research/active/W001_GROUP_COMPETITION.md)，分支 `codex/w001-group-competition`，起点2c519a1f。核心是竞争条件组织组内共同学习，R21为可修改初始完整原型，多空间等发展路径开放。首轮以匹配多正/困难学习为参照，基于分类证据自主迭代而非重复局部调参。后续GPT应恢复Codex实际结果及STATE后再判断，不自动认定论文贡献或重启纯构思。当前仅交接文档，无新训练。最新[Suitable实验复盘](https://github.com/coinrainy/Suitable/blob/2c519a1f04bc9b41e054fa1d569b95c4fd30f2c8/reports/experiment_phenomena/README.md)纠正Cora历史20种子完整配方比较的归因（增强、H权重、图权重同时变化），R6已附注；不可当作纯正目标增益。

此前方法原型见[第二十一轮：群体竞争引导的成员共同对比](W001_COMPETITION_CONDITIONED_MEMBER_CONTRAST_2026-11-27.md)。用户指出R20仍不具体，已发展可实现原型：多依据可靠P图/Leiden，EMA全图近邻发现群体对手，当前对手的接触差别组织组内正成员与实际竞争负，最终r直接接受全局与局部任务；另完整发展全图共享的任务条件比较空间并保留联合r。新核CnC/DCMIP/HSAN，HSAN Eq10分子仍同节点，不能误称异节点吸引，新增C1-208。未证分类增益或论文贡献，累计21轮，第八次阶段检查后0轮，未实验。

此前[第二十轮：交叉成员关系与互补节点对比](W001_CROSS_RELATION_CONTRASTIVE_TASKS_2026-11-27.md)。由一种关系决定保留的共同性，另一种关系决定跨越的变化及相近竞争条件；正对象和竞争要求成套组织，全图共享关系表示并保留到最终r，r本身接受节点对比。明确继承R6来源分头和R19角色变化，不为多头/拼接/角色翻转主张首创。新核SCE-Net/DiscoverNet条件相似机制、FSGCL早期预印本及CoMM2025联合学习，比较MiCE/SepCLR与历史阶段方案。未建立分类增益或独立论文贡献；累计20轮，第七次检查后2轮，无实验。C1-069记录早期版本实核范围，正式全文仍未得。

此前[第十九轮：群体间竞争关系与互补对比任务](W001_GROUP_COMPETITION_LEARNING_DEVELOPMENT_2026-11-27.md)。按用户认可优先深化R18方案一的整体学习机制，暂不固定聚类、损失、参数。由群体间部分共同性与关系差异组织不同竞争任务；组内共同学习、组间竞争和跨任务判别复用相联系；保留广关系与细判别的互补，不强制正负角色翻转。新增定向阅读IFM、CCL-K、MCL，结合R6/R18与历史训练群体。未确立独立贡献、未实验；累计19轮，第七次检查后1轮。

此前[第十八轮：群体组织的对比任务与完整方法](W001_GROUP_ORGANIZED_CONTRASTIVE_TASKS_2026-11-27.md)。用户指出方法受限过多、过于严谨使思想难以生长；本轮主动解除将旧实现视为约束的倾向。优先发展“同一相关成员在不同竞争环境下学习不同共有线索”，全局身份任务与不同情境的主动跨成员任务经可学习投影共同训练最终H。另完整发展成员覆盖式集合对比＋保留读取器的最终r、共享变化空间，并比较局部专门学习再对比汇合。借鉴SACL/DnC/FOSSIL/STAR等完整机制，不把多头、OT或多阶段本身当贡献。补得NeRS/Fuzzy全文并更新INDEX；累计18轮，完成第七次提前检查后0轮，无实验。

此前[第十七轮：群体成员支持与困难负竞争](W001_GROUP_SUPPORTED_NEGATIVE_COMPETITION_2026-11-27.md)。用户提出困难负/假负结合并授权继续研究，暂不实验。形成排除端点的重叠成员支持、成熟负加权InfoNCE和同一最终h的完整候选；困难度沿用普通对比，不将低支持认证真负。明确软目标与分母负权共同决定学习要求、相对竞争与逐对保护的不同；R16主动软关系学习保留。共同困难候选路线已按历史原型/B3++复核，不为群体形式重提。补正LocWGCL题录，新增ProGCL/AUGCL/DPCAC静态代码边界。累计17轮，第六次检查后1轮，未建立新分类或独立论文贡献。

此前[第十六轮：重叠成员关系与完整节点对比](W001_OVERLAPPING_MEMBER_RELATION_DEVELOPMENT_2026-11-27.md)。用户认可核心思想，具体实现开放且明确暂不实验。继承STML成熟成员重叠、R9有限软目标及SCE组织，形成普通GCN/EMA、一张候选表、身份为主的软对比、最终同一h的完整起点；不再默认METIS/跨群/精细匹配。已比较共享支持自表达、连续负竞争、有界相对要求，并恢复历史OT/均值诊断。值得有限比较，尚未建立独立论文贡献；不因最后作用于正负关系就否定多粒度价值。补正GRAPE实现/划分与CaliGCL印刷Eq12边界。累计16轮，完成第六次检查后0轮，报告§9为待授权交接，无实验。

此前[第十五轮：从有效跨节点机制发展成员支持的节点对比](W001_MEMBER_SUPPORTED_NODE_CONTRAST_2026-11-27.md)。从GraphECL/IFL/COLA/SNCLR及成熟对应支持思想出发，提出并迭代“基础互近邻多正 + 其他成员支持的跨群体新对应”；同一个最终节点h承担逐正InfoNCE，群体只组织证据，非均值anchor或组标签。明确全图宽候选、端点分散支持、可变正质量、回退、去负与吸引的双重作用及完整读出。另完成来源分层和群体散布度量两条完整比较。该主候选值得继续发展，未正式选题、未验证分类/发表贡献。CACL已有监督跨社区思想；GPS仅摘要的近邻覆盖边界保留。累计15轮，第五次检查后2轮，无训练或模拟。

此前[第十四轮：核心机制复核与发展取舍](W001_CORE_MECHANISM_REASSESSMENT_2026-11-27.md)。用户要求熟悉的GCL语言，仍认为核心学习思想不够明确。本轮区分R13真实的群体共同反馈与尚不足的分类理由，纠正“同形式多尺度loss即缺陷”的评判。完整发展均值/残差分工并修订为组内及层次判别，另发展细组表示/粗图结构对比；两者均未获得优于成熟方式的充分依据，暂不升级新主方案。R13保留待发展比较原型，不默认继续局部优化或实现；多粒度入口开放。累计14轮，第五次检查后1轮，无新实验。

此前[第十三轮：共同特征学习的深入发展](W001_SHARED_FEATURE_LEARNING_DEVELOPMENT_2026-11-27.md)。按用户授权重新组织共同任务：部分在线成员用最终 h 的均值共同匹配另一部分实际成员，另保留真实节点实例对比，训练后只读单节点 h。取消强制层次/联合logit/群体头，明确随机角色、真实候选、成员加权、EMA及读出；解释平均 log 的正内概率竞争、与逐成员多正的精确差别、GNN信息边界。它是早期支持／查询与成熟集合学习的具体发展，不是首次成员拆分或高阶共同关系。完成条件集合备选修订并给出不优先理由；尚无分类收益或发表级贡献。第五次阶段检查后累计0轮，未训练。

此前[第十二轮：多粒度核心学习方式探索](W001_MULTI_GRANULARITY_CORE_LEARNING_EXPLORATION_2026-11-27.md)发展“个体与两级共同参照参与同一次真实节点判别”，以及COLA式实际支持与群体核响应联合读出，过程和修订仍保留。第十三轮撤回其默认优先地位，不是判定共同参照无效或被同组负例必然抵消；当前研究建议以STATE为准。COLA/HCSC/HIRL及2026近邻的实际证据边界继续由该报告 §10定位。

此前[第十一轮：A 的信息流与同配性复核](W001_METHOD_A_INFORMATION_FLOW_REASSESSMENT_2026-11-27.md)。用户质疑原 GNN 聚合与同配影响考虑不足；已纠正 A10 的优先建议，指出原两层 GNN 信息重叠、同群体重复读取、实际同配条件及节点对比的净作用未建立。A10 保留未验证原型，不自动追加机制或实验。

用户此前选择 A 再进行一轮实质性方法发展。历史实现见[第十轮：群体成员模式参与真实节点消息](W001_METHOD_A_CONTEXTUAL_MESSAGE_DEVELOPMENT_2026-11-27.md)：真实边两端提出读取需求，从发送者群体的其他成员中按需取用内容，形成具体消息后聚合为最终 R；R 直接接受真实节点 InfoNCE，并完整保留到冻结分类。本轮同时比较群体共用编码规则、节点查询和成员观察变化，未将它们叠加成主方案。A10 是具体候选，不是正式选题或已证实论文贡献。

[第九轮：从学习目的审查并修订训练目标](W001_LEARNING_GOALS_AND_CONTRASTIVE_OBJECTIVES_2026-11-27.md)保留目的与目标的更正：A使用普通 InfoNCE 合理，不要求 loss 创新或强制双向互教；B的 RMS 散布及群体关系软正目标作为历史成果保留，未自动成为本轮主线。HomoGCL的指定代码核查继续有效。

[第八轮：多粒度学习的具体发展与方法比较](W001_MULTI_GRANULARITY_LEARNING_DEVELOPMENT_2026-11-27.md)保留A的逐成员组合→细图汇聚、B的原始定义、最近层次架构与统计替代；B最新目标以第九轮为准。两套原型未训练、未正式选题。当轮建议优先研究A的具体价值，不能因改动发生在编码器而降级，也不能只凭配对信息的代数例子宣布贡献。

[第七轮邻域组成与共享成分](W001_COMPOSITIONAL_NODE_LEARNING_ITERATION_2026-11-27.md)的共享参照集合编码与硬码字组合保留为历史成果，按用户反馈暂缓继续OT/量化，不是永久排除。这两项当轮的内部排序不覆盖当前多粒度范围和第八轮判断。

同时保留[第六轮两仓库整合与候选](W001_CROSS_REPOSITORY_METHOD_IDEAS_2026-11-27.md)：更新Suitable到47050415，完整参照、20种子复核和读出控制已补入；最终保留“不同来源关系分别训练共享H”与“联合R节点任务＋Q集合任务、最终保留H/Q”两个候选。当轮优先建议是第一条，第二条明确以STAR等成熟完整范式为基础；均未实验或正式选题。旧缺少完整方法参照的判断已更新，阅读范围与证据等级见报告。

较早的 W001 具体优化见 [第五轮具体优化](W001_MULTI_GRANULARITY_DESIGN_REVISION_2026-11-27.md)：将原 A/C 的联合编码组织合并为节点中心多范围编码；原 B 改为完整图编码后的完整/采样成员区域辅助学习。已删除不必要的半图切边等设计负担，撤回旧 B 优先排序；保留两类成熟发展型候选，不因先例或尚未验证收益自动降级。[第四轮比较](W001_MULTI_GRANULARITY_OPTIONS_COMPARISON_2026-11-27.md)保留 DCMSL/StructComp/MHGCL-HA 指定证据和旧稿，入口已注明修订；当前选择与下一步仍以 STATE 为准，均非已确认方向。

## 1. 如何真正利用积累

以当前具体研究工作为入口，优先调用真正有帮助的完整 GCL 方法、已有重要问题、作者实验和历史结果；也可从跨领域思想或可信实验出发。已有成熟方法既可以成为研究起点，也可以作为合理替代和对照。结合原有有效机制及不同自然发展方式，不要等方案确定才查相近研究。已有实验同时保留有效认识、失败边界和不确定性，不只是排除清单。以下是知识导航而非研究边界；按需补核证据，不机械重读或再次做全量综述。

| 需要恢复的知识 | 优先入口及进一步追溯 |
|---|---|
| GCL 整体学习过程、节点角色及学习作用 | [第一阶段综合](PHASE1_SYNTHESIS.md)、[第四阶段综合](PHASE4_NODE_WISE_LEARNING_SYNTHESIS_2026-11-26.md)；其中含基础 GCL、节点关系、反馈及参与机制，原报告继续沿链接定位 |
| 已有方法如何在原框架上持续改进 | [第三阶段持续改进案例](PHASE3_GCL_RESEARCH_PROGRESSION_STUDY_2026-11-26.md)、[第三阶段整体复盘](PHASE3_OVERALL_REVIEW_2026-11-26.md)；比较 HeCo++、ASP、Str-GCL、Node Similarity、GRAPE 等实际改动、保留机制、消融及适用条件，不把论文拆成零件 |
| 表示形成、内部层次、辅助信号、特征分工、不同结构/属性来源 | [A 综合](PHASE3_A_SYNTHESIS_2026-11-26.md)、[第二阶段整合](PHASE2_INTEGRATED_REVIEW.md)、[A/B 关系证据协调评估](PHASE3_RELATION_EVIDENCE_REPRESENTATION_COORDINATION_ASSESSMENT_2026-11-26.md)；从 ASP/FB-GCL、LCN、Str-GCL、ASPECT、CDLG 等完整方法理解职责、最终读出及实现边界 |
| 正负关系、困难度、真实候选参与及学习反馈 | [B 综合](PHASE3_B_SYNTHESIS_2026-11-26.md)、[第一阶段综合](PHASE1_SYNTHESIS.md)、[第四阶段节点参与比较](PHASE4_NODE_PARTICIPATION_MECHANISM_COMPARISON_E2NEG_ADNGCL_NEGAMPLIFY_2026-11-26.md)；NCLA、HomoGCL、Node Similarity、GRAPE、IFL、NML-GCL、CaliGCL 等作用不同，不预设增加正样本、困难负或新评分 |
| 节点、群体、局部结构及训练组织 | [第二阶段整合](PHASE2_INTEGRATED_REVIEW.md)、[A 综合](PHASE3_A_SYNTHESIS_2026-11-26.md)、[第四阶段综合](PHASE4_NODE_WISE_LEARNING_SYNTHESIS_2026-11-26.md)；N2N、LS-GCL、TriCL、RELGCL、E2Neg、HCHSM 等任务/负样本边界须分别核实 |
| 已有实验究竟检验过什么 | 先看[实验资产与协议入口](../experiments/README.md)，再按需查[第四阶段实验整合](PHASE4_EXPERIMENT_LITERATURE_CROSS_INTEGRATION_2026-11-26.md)、[第五阶段实验整合](PHASE5_EXPERIMENT_LITERATURE_CROSS_INTEGRATION_2026-11-26.md)、[弱袋实验复核](PHASE5_GROUP_WEAK_RELATION_EXPERIMENT_REVIEW_2026-11-26.md)；区分局部机制对照与完整成熟方法比较，不并排排名不同协议的绝对分数 |

具体机制查 [LEARNING_MECHANISM_INDEX](LEARNING_MECHANISM_INDEX.md)，以其中原报告入口继续定位；论文身份、版本和阅读状态查 [INDEX.csv](../literature/INDEX.csv) 与 [ID_ALIASES](../literature/ID_ALIASES.md)。机制索引的 ESTABLISHED/OPEN 等是历史研究判断，不是当前技术许可、真实覆盖程度或已证明创新空间。A/B 以及原五阶段只是历史知识组织，不要求交叉或依次研究；旧报告中的研究范围和阶段建议不限制新研究。已出现的成熟方法也可以直接作为新构思基础。

## 2. 按实际学习行为调用历史案例

这里保留能够帮助下一次设计的认识与反例，不是负面结论清单或已证明规律。只有当前思路实质相近时才追溯。实际效果与机制诊断、作者实验与项目实验、未训练候选与训练失败必须分开。

- **关系估计、作用与候选质量**：[历史 H/Z 对照](PHASE5_EXPERIMENT_LITERATURE_CROSS_INTEGRATION_2026-11-26.md) 中 matched Cora 10 编码器种子 identity85.0844、positive-only85.5590、negative-only85.1112、both85.4530；历史 test-guided 开发，旧 H 正目标由核生成。它支持在具体目标下比较关系角色，不支持固定“正优于负”的原则。[Suitable 历史案例](https://github.com/coinrainy/Suitable/blob/24eaebeddaa3f753b4dc13a80571f1aff0acf4dc/docs/gcl_research_experience.md) 还记录邻域匹配/纯度、关系教学、普通均匀负权等对照。旧案例的本地 Windows 路径不是当前可访问的原始证据；优先用上述整合报告内固定 GitHub 链接。
- **学习因素、相似度、采样与退化**：[DENS 关系条件化因素](https://github.com/coinrainy/Suitable/blob/593a58d05ba9d833185c8fcca8a8a34b7ea21ace/reports/relation_factor_gcl/report.md) 的 Cora 单种子 FactorK81.4207 vs RandomK83.6531，最终98.3717%与容易负采样重合。具体关系条件对选样作用很弱；不能据此排除全部因素学习。相关的新候选应先考虑成熟替代和目标实际作用。
- **群体、集合、关系不确定性**：[弱袋独立复核](PHASE5_GROUP_WEAK_RELATION_EXPERIMENT_REVIEW_2026-11-26.md) 中106次训练、5独立确认编码器，strong83.2694、weak_struct83.2113、weak_random83.2814。结构分袋增加独立正质量要求，同候选的分袋无独立增量；不能推断群体筛选或其他群体学习无效。对固定群体中心、transport、forest 的证据见[第五阶段实验整合](PHASE5_EXPERIMENT_LITERATURE_CROSS_INTEGRATION_2026-11-26.md)。
- **辅助目标、表示职责、优化与读出**：同一实验整合中的 provider/PRESS、PCGrad、条件矩读出等没有稳定分类增量；多任务梯度关系、代理改善或增加读出容量不是最终价值。与之并列恢复 Str-GCL/LCN/ASP 等作者有实际依据的完整学习方式，不将旧 H/Z 当成唯一框架。
- **几何、关系约束与评价口径**：[候选 A 原始报告入口](https://github.com/coinrainy/Suitable/blob/3c3cdabf3ac457e0304087ca1971c0fbd40ae12f/candidate_a/README.md)。H0/MST 等具体目标未稳定超过对照；432/270标签预算复评不同；保留普通节点负样本。只限制对应机制和协议，不重开已结束的具体路线。早期 CCP-GCL、方向性几何等需要时再追溯旧分支，不批量迁移。

- **困难度、关系依据与竞争作用**：[第十七轮§3–4/§8](W001_GROUP_SUPPORTED_NEGATIVE_COMPETITION_2026-11-27.md)区分ProGCL后验、AUGCL二分不确定性及共同成员支持；AUGCL的collective不是两视图各成一组，低负权不等于吸引。LocWGCL题录已更正，原文仍不可得；DPCAC公开同簇降负与测试选择边界不能遗漏。固定软目标和负权同时使用时须分析完整目标，不把三档角色当作已有可靠分类。

## 3. 构思历史和候选去留

此处是具体候选的历史档案，不是近期任务队列。“储备/未选定”只表示资料保留，不表示仍有足够理由推荐实现；“未训练”不能写成实验证伪。当前可推荐方法可以为空。重新投入某项旧构思，应说明新增的具体依据，不要求用户逐一永久排除。用户正式决策见 DECISIONS。

| 候选 | 当前定位及原因 |
|---|---|
| [W001第十八轮：群体组织的对比任务](W001_GROUP_ORGANIZED_CONTRASTIVE_TASKS_2026-11-27.md) | 本轮优先发展群体组织不同节点比较任务，以可学习投影共同训练H；局部主动跨成员、全局保留身份。并行保留覆盖式集合任务及完整r、群体共享变化空间；局部专家再汇合是另一训练组织。完整候选均未训练/正式选题，合理假设保留，不再将旧单空间/只降负设为限制。 |
| [W001第十七轮：群体成员支持与困难负竞争](W001_GROUP_SUPPORTED_NEGATIVE_COMPETITION_2026-11-27.md) | 第十七轮完整比较原型；第十八轮按用户反馈拓宽组织方式，不再默认围绕本方案局部修改。互近邻共同成员支持决定负竞争系数，全部真实负保留，普通NCE体现困难度；不主动增正，不把低支持当真负。继承成熟机制/R16负竞争备选，未确立独立贡献；动态逐对保护和共用困难候选均已具体比较，未实验。 |
| [W001第十六轮：重叠成员关系与完整节点对比](W001_OVERLAPPING_MEMBER_RELATION_DEVELOPMENT_2026-11-27.md) | 完整主动软关系比较原型；第十七轮增加负竞争任务候选，未认定本方案更差，非正式论文方向。成熟重叠成员关系与个体相似共同组织有限软目标，全部实际节点共享分母，身份为主、最终h；p−t可吸引也可排斥。继承R9/SCE/STML，不称新目标或已具独立贡献。三条完整备选已比较，未训练、未授权运行。 |
| [W001第十五轮：成员支持的跨群体节点对比](W001_MEMBER_SUPPORTED_NODE_CONTRAST_2026-11-27.md) | 第十五轮完整比较原型；第十六轮不再默认优先其固定分区与匹配。成熟基础多正 + 端点外成员支持的新实际节点对应，同一最终h逐正对比；无群体支持回基础多正。完整比较来源分层与群体散布度量。支持不是语义保证，去负作用不能混成吸引贡献，成熟/GPS覆盖仍需认真比较；未训练。 |
| [W001第十四轮：核心机制复核及具体发展取舍](W001_CORE_MECHANISM_REASSESSMENT_2026-11-27.md) | R13有机制但核心学习主张仍不足；均值/残差与结构化粗图两条完整尝试经修订后均不升优先。纠正相同形式多尺度目标不是缺陷，不强加互教；当前无充分推荐的新主方案，保持多粒度研究入口。 |
| [W001第十三轮：成员共同匹配留出实际节点](W001_SHARED_FEATURE_LEARNING_DEVELOPMENT_2026-11-27.md) | 待进一步发展的比较原型，非正式方向；第十四轮不再默认优先局部优化。多个在线 h 形成群体级anchor，对比实际留出成员，与逐源节点分别承担同一多正要求比较；最终只读 h。继承旧支持／查询、STAR/IGCL-CS/COLA；正项仍为均值，放宽要求不等于分类更好。条件集合比较已具体化但暂不优先。 |
| [W001第十二轮：共同参照参与联合节点判别](W001_MULTI_GRANULARITY_CORE_LEARNING_EXPLORATION_2026-11-27.md) | 完整未验证原型；第十三轮撤回默认优先，保留共同key联合logit、COLA式适配、完整群体响应读出及成熟比较。未宣布失败，不以组内负例证明共同学习无效。 |
| [W001第十轮：A的群体条件消息](W001_METHOD_A_CONTEXTUAL_MESSAGE_DEVELOPMENT_2026-11-27.md) | A的历史具体发展入口；第十一轮已撤回较强优先建议，第十二轮起按用户要求暂时跳出逐边读取。真实边两端查询群体成员、完整R读出及N2C/SINC等参照仍保留，未训练或正式选题。 |
| [W001第九轮：学习目的与对比目标](W001_LEARNING_GOALS_AND_CONTRASTIVE_OBJECTIVES_2026-11-27.md) | 目标匹配与修订历史入口。A保留节点NCE；B改RMS散布而非强迫全坐标变化；群体关系weighted-log为成熟参照。纠正“普通loss所以不够GCL”和强制双向互教，历史优先级不替代当前STATE。 |
| [W001第八轮：成员与群体共同编码、最终节点群体统计](W001_MULTI_GRANULARITY_LEARNING_DEVELOPMENT_2026-11-27.md) | 历史完整原型，未训练；当时A优先建议及第十轮具体化均保留，当前范围以STATE为准。A先逐成员组合再细图汇聚，已有HC-GNN近先例；B最终单位节点的组均值稳定/有限散布与社区平滑密切，目标以第九轮修订为准。共享query与多正恒等可继续调用，不关闭宽泛方向。 |
| [W001第六轮：两仓库整合与来源/集合学习](W001_CROSS_REPOSITORY_METHOD_IDEAS_2026-11-27.md) | 203条文献与Suitable47050415的新实验入口保留；来源分工优先问题有更近的项目证据，两个新完整方案本身尚未验证。联合R/Q训练已保留集合，不应被后来候选误写为丢弃Q。 |
| [W001第七轮：有根邻域组成、有限共享成分组合](W001_COMPOSITIONAL_NODE_LEARNING_ITERATION_2026-11-27.md) | 两个已具体化并修订的完整候选，未选定、未训练；按最新用户反馈暂缓推进OT/量化。前者共享参照组织成员信息，后者限制最终表示为硬码字组合；均保留真实节点负项。在两个新增候选间优先深入共享成分的建议不是总体替代或精度排名；不自动将两个新稿设为长期路线。 |
| [W001第五轮：多范围融合、区域辅助对比](W001_MULTI_GRANULARITY_DESIGN_REVISION_2026-11-27.md) | 用户指出思想发展不足，不默认继续。已修订的工程组织和成熟参照仍保留，未由实验证伪。第三/四轮旧优先级不生效。 |
| [关系证据条件化表示协调](PHASE3_RELATION_EVIDENCE_REPRESENTATION_COORDINATION_ASSESSMENT_2026-11-26.md) | D005 暂搁具体方案：来源关系一致不自动要求表示强对齐或解耦 |
| [节点—属性、邻域集合](PHASE5_OPEN_METHOD_IDEA_EXPLORATION_2026-11-26.md) | 储备思想，未选定；旧实验及独立贡献边界见[第五阶段整合 §4](PHASE5_EXPERIMENT_LITERATURE_CROSS_INTEGRATION_2026-11-26.md) |
| [联合匹配、共同相似度](PHASE5_CORE_LEARNING_METHOD_DEVELOPMENT_2026-11-26.md) | 用户不满意，具体实现暂不推进；数学差异的分类依据不足、单分支退化风险，未训练 |
| [阶段式互补](PHASE5_STAGEWISE_COMPLEMENTARY_GCL_2026-11-26.md)、[独立关系发现](PHASE5_INDEPENDENT_RELATION_DISCOVERY_GCL_2026-11-26.md) | 未选定、未训练；用户指出双编码器路径依赖，互补/独立参考的价值缺充分依据，不是禁止多编码器 |
| [分群体负竞争](PHASE5_GROUP_CONDITIONED_GCL_FRAMEWORK_2026-11-26.md)、[群体条件判别](PHASE5_GROUP_RELATION_REFINEMENT_2026-11-26.md) | 历史未验证备选，不因未试就自动优先，也不被弱袋结果否定 |
| [群体弱袋 v1](PHASE5_GROUP_LEVEL_WEAK_RELATION_LEARNING_2026-11-26.md) | D006：已实验，无结构分袋独立增量，停止该实现；不调参挽救 |
| [共同训练群体](PHASE5_RELATION_ORGANIZED_TRAINING_GROUPS_2026-11-26.md)、[双端判别](PHASE5_JOINT_NODE_RELATION_TRAINING_REASSESSMENT_2026-11-26.md) | 未训练，组批主要改变真实候选，联合双端强调困难侧。用户明确对双端不感兴趣；不继续变体 |
| [固定维度分工](PHASE5_TASK_SCOPED_REPRESENTATION_GCL_2026-11-26.md) | D007：用户明确暂停，额外身份任务与固定投影缺充分理由；不自动换门控/维度继续，不代表否定多任务、正负样本或表示学习 |
| [相关节点间的对比关系传递](PHASE5_GRAPH_RELATION_TRANSFER_SOFT_CONTRAST_2026-11-26.md) | 按用户要求仅保留普通未选定、未训练候选。SCE 软目标保留身份及真实节点负样本，原图邻居共享 teacher 关系分布；实际核查 SCE 原文与 RGRL 代码。若相关节点的关系高度冗余，可能仅为普通动态多正的变体；独立收益和完整先例待核，不默认推进。 |
| [节点间可复用的判别能力](PHASE5_DEEP_OPEN_EXPLORATION_SUPPORT_QUERY_CONTRAST_2026-11-26.md) | 未正式选定、未训练；在线支持均值/临时求解方向、留出节点组间判别、真实节点基础任务及最终H均已具体化，是第十三轮直接历史前身。当前将支持集合置于query、实际成员置于key而重组训练，不重开旧求解器或把转置当原创。S3-CL公开main/论文不一致及伪组泛化边界仍保留。 |
| [成熟方法目标发展：SIGNA、RELGCL](PHASE5_MATURE_GCL_OBJECTIVE_DEVELOPMENT_2026-11-26.md) | 用户反馈不具吸引力，暂不优先推进；未选定、未训练，不否定宽泛研究方向。SIGNA：随机角色概率不等于实际损失系数，局部双向关系与全局负关系可独立归一化；须留意邻接判别任务边界和既有软目标先例。RELGCL：集合数目与相对平均关系强度可分开，原 sum/mean/等量采样须比较；不把简单归一化当独立贡献。另有 NCLA 联合多头成熟替代，不默认推进或合并。 |
| [共享特征学习、参照节点参与表示形成](PHASE5_OPEN_CORE_IDEAS_SHARED_FEATURES_COMPARATIVE_ENCODING_2026-11-26.md) | 原稿未选定、未训练，用户指出抽象描述不足。[第七轮](W001_COMPOSITIONAL_NODE_LEARNING_ITERATION_2026-11-27.md)将可复用成分具体发展为硬组合节点对比候选，不是首次提出共享思想，也未证明语义复用。NCL、GCFormer及成熟替代仍保留为知识；参照节点比较编码未被自动合并或关闭。 |

过去的完整阶段与候选状态历史仍可在 [旧 STATE 快照](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/3f6baa4ce3fa0a45e218b38875c16eae022d33b2/research/STATE.md) 及 [LOG](LOG.md) 追溯；旧报告中的“下一步”不覆盖当前 STATE。

## 4. 证据使用

[本轮复盘与证据修正](PHASE5_RESEARCH_WORKFLOW_REVIEW_2026-11-26.md#3-证据可靠性修正对历史核查声明的覆盖说明) 对此前若干第五阶段外部核查声明作出更正，并保存本轮实际核实的来源、版本、位置和失败情况。INDEX 的最新备注及该复核优先于历史无依据的核查措辞。历史机制报告可以提供启发及查找入口；决定核心机制、任务适配或直接先例时，使用能追溯的原文/代码证据，必要时定向复核。未核实不等于不相关或没有先例。当前不要求重审200篇论文。

以下成熟参考的知识与对应候选是否继续分开使用；无需为此把全部邻近来源新增为GCL canonical条目。

| 需要的成熟参考 | 最新记录与证据边界 |
|---|---|
| 群体关系形成与使用：STML、HomoGCL、HEATS、GRAPE、Node Similarity、NML、RELGCL；ROSEN/GTCA/CaliGCL参照 | [第十六轮§3–8](W001_OVERLAPPING_MEMBER_RELATION_DEVELOPMENT_2026-11-27.md)。有界定向原文/作者实验及GRAPE固定提交静态核查；STML视觉检索非图冻结证据，成员可含端点，非独立作证。GRAPE划分与论文/代码差别、CaliGCL印刷第7页Eq12记号边界均回写INDEX；GPS仍摘要级，2026MvCDSC仅摘要/引言，不扩库。 |
| 有效跨节点学习与成员对应：GraphECL、IFL、COLA、SNCLR、NCNet、CACL；度量参照GWGCL | [第十五轮§3–11](W001_MEMBER_SUPPORTED_NODE_CONTRAST_2026-11-27.md)。定向方法/作者消融与CACL固定提交三文件静态核查；跨社区同类学习已有监督先例，成员支持不等于独立证据。GPS C1-011作者摘要已有邻居重叠等选正依据，正文未得；2026 GCL-GroW仅摘要/引言，group为特征维度。没有作者代码运行或新分类结果。 |
| 核心学习作用与任务组织：CLD、FOSSIL、DKGCCL及历史群体条件判别 | [第十四轮§2–8](W001_CORE_MECHANISM_REASSESSMENT_2026-11-27.md)。CLD仅作者项目页概述，说明共享骨干的实例/群体任务可以自然并存；FOSSIL/DKGCCL定向原文复读。均值/残差与结构化粗图为本项目发展尝试，未实验、不作先例或效果事实。 |
| 成员共同学习、实际多正与训练梯度：STAR、IGCL-CS、COLA、Mugs、All4One | [第十三轮§5–10](W001_SHARED_FEATURE_LEARNING_DEVELOPMENT_2026-11-27.md)。STAR成员分半及最终H\|\|S、IGCL-CS群体到成员、COLA实际支持为直接近邻；Mugs必要跨域任务组织，All4One正文与固定提交三文件静态核查，缓存停止梯度不等于整个集合分支停止梯度。CAMEL C1-167核心方法补核，附录D/冻结协议未得；HNECL/MIRAGE正文受限。 |
| 条件读取与具体消息：AdamGNN、HC-GNN、N2C/Cluster-GT、NCMP/SINC；Hyper-CL | [第十轮§4–11及附录](W001_METHOD_A_CONTEXTUAL_MESSAGE_DEVELOPMENT_2026-11-27.md)。AdamGNN补读arXiv v3 §III-B—F/Eq2–10，不再仅依据摘要；N2C官方全文§3/4实际query/output在群体层，KV与查询已有先例；NCMP v2 §III Eq12–16及§IV-B为上下文改变消息的近先例，OpenReview最终版本未取得。Hyper-CL条件函数用于完整替代，监督条件/任务不移用；均未核新代码或实验。 |
| 按学习目的组织对比：HomoGCL、CoMM、VICReg | [第九轮§2–6](W001_LEARNING_GOALS_AND_CONTRASTIVE_OBJECTIVES_2026-11-27.md)。HomoGCL原文及固定提交main/model/utils静态核，saliency未整体detach、代码分母跨视图自身项重复等边界回写C1-007；CoMM完整目标含单来源—融合项；VICReg说明方差/标准差梯度，不转称本项目保证。 |
| 多粒度完整学习与成熟替代：DCMSL、STAR、HPoolGCL、MCGRL、HC-GNN；CoMM/VICReg/Symile | [第八轮§2–7](W001_MULTI_GRANULARITY_LEARNING_DEVELOPMENT_2026-11-27.md)。重读输入/目标/最终表示并区分标签、类别数和评价边界；MCGRL已有C1-203，不重复新增。HPoolGCL本轮官方索引与历史全文、HC-GNN有监督架构先例、跨领域条件边界分别保留。A的配对信息例子和B的方差分解是本项目分析，不是作者分类证据。 |
| 集合组成及完整节点训练：FOSSIL、STAR、OTKE、ConSM | [第七轮§2–3、§8](W001_COMPOSITIONAL_NODE_LEARNING_ITERATION_2026-11-27.md)。FOSSIL、STAR原文方法及最终读出已核；OTKE为成熟跨领域机制；ConSM仅核出版社索引正文，完整方法用真实标签，不作无标签GCL先例。 |
| 共享成分与量化：SPQ、GQT、SimCIT、DualVC、RGVQ | [第七轮§4、§8](W001_COMPOSITIONAL_NODE_LEARNING_ITERATION_2026-11-27.md)。图端RVQ求和已有GQT先例；纯对比量化已有SPQ/SimCIT；DualVC仅核官方索引正文，最终连续H及发表状态边界明确。不能将邻近任务结果当本项目冻结分类收益。 |
| 完整学习组织与关键更正：GraphECL、DKGCCL | [第七轮§2、§8](W001_COMPOSITIONAL_NODE_LEARNING_ITERATION_2026-11-27.md)。GraphECL是跨模型中心—邻居对比，不能按“预测分布”措辞直接排除；DKGCCL Eq6为两个不同映射，原文冻结线性评价已核，分区选参使用类别数。更正已回写C1-035/C1-145。 |
| 软对比、全局/局部关系分布：SCE、RGRL | [关系传递报告 §2](PHASE5_GRAPH_RELATION_TRANSFER_SOFT_CONTRAST_2026-11-26.md)；SCE原文为视觉任务，RGRL指定代码已静态核对，全文及作者实验未新核；[本次补核](REPOSITORY_AUDIT_2026-11-26.md#5-本轮实际补核及其边界) |
| 原型、判别任务与对比目标：S3-CL、DCL、NaQ、R2-D2 | [判别任务报告](PHASE5_DEEP_OPEN_EXPLORATION_SUPPORT_QUERY_CONTRAST_2026-11-26.md)；S3-CL公开main与论文关键机制不一致，不能直接作为忠实复现；跨域任务假设分别保留。C1-080已回写该代码警告 |
| 共享特征、比较编码：NCL、GCFormer | [共享特征与参照编码报告](PHASE5_OPEN_CORE_IDEAS_SHARED_FEATURES_COMPARATIVE_ENCODING_2026-11-26.md)；分别是视觉冻结评价、有监督图分类依据，不能外推为本项目增益。具体候选未成熟不撤销可追溯的成熟方法知识 |

本次为已受更正覆盖的11份历史报告加了证据附注，并调整C1-062/069/107/125的主要入口；原报告继续保留。S3-CL、RGRL的本轮核查只针对明确列出的代码文件，未运行复现，详见[审查报告](REPOSITORY_AUDIT_2026-11-26.md)。



