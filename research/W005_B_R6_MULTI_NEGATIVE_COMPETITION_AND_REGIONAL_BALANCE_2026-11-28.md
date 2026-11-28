# W005-B R6 — 多真实负对象的竞争、区域均衡与节点参与
2026-11-28。恢复main AGENTS、RESEARCH_TOPIC、SHARED_METHOD_DEVELOPMENT，W005总路线和共同方法资产规范，B最新STATE及三方向最新目录。B6不等于重做W001负集合选择：研究节点参与、各区域实际竞争、不同对象的学习职责与最终表示。利用R2、R4/R5认识和E/F已有完整研究，不预设GRACE/聚类/群体方法，不开展训练或正式选题。

## 1. 实际研究与方法资产
| 论文 | 实际证据、完整度和本轮增量 | 独立资产 |
|---|---|---|
| E2Neg (AAAI 2025) | 恢复历史参与比较，正式PDF正文/arXiv v1 Eq11–15、Table1/3/4，截图工具对AAAI PDF失败，使用HTML；再核059c5baa train/utils/networks/eval/run.sh，中心槽位、图/负池、原地交换/谱选取差异；非新发现 | [E2Neg](w005_methods/E2Neg.md) |
| GraphTP (PR 2025) | 原文v1 §4 Eq2–16/Alg1、§5.3–5.6/Table3/6/7；全局原型相对概率过滤、保留全部anchor、两种替代图观察与作者消融；未确认代码/正式全文，不擅补候选具体同跨视图索引 | [GraphTP](w005_methods/GraphTP.md) |
| GRAIL (IPM 2025) | 出版预览；原作者链接的仓库迁移（repo ID970406988）；现已实际取得ccxu0226/GRAIL@a1e1f24d外围核心文件，两个选择模块空、bal_loss缺失、未定义eval import；原文全文/完整目标/实际参数待核 | [GRAIL](w005_methods/GRAIL.md)（部分） |
| B2-Sampling (KDD 2023) | DOI403；正式摘要、[作者项目页](https://sites.google.com/view/b2-sampling/home)、会议报告的作者文字描述；确认拓扑及表示距离覆盖、slow-learning关系纠正、GCA/HeCo适配。Drive代码包跳登录页，未得全文/实现/完整评价 | [B2-Sampling](w005_methods/B2_Sampling.md)（部分，重要缺口入口） |
| ImGCL (AAAI 2023) | 作为相关但不同的整体参与均衡方式补入，正式PDF §3 Eq2–5/Alg1、§5/Table1（截图索引3/4/5），K真实类数明确、自然图任务边界；实现未确认 | [ImGCL](w005_methods/ImGCL.md) |
| DPCAC / DCMSL / RELGCL | 直接读E/F固定主文档，复用原文与源码已核证据，不重复新建论文副本 | [DPCAC](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/a88479277577710f6cd88dcbeee70b484ee4df63/research/w005_methods/DPCAC.md)、[DCMSL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/536857ffd0f152ad8ef8990d2000e8c54d177c30/research/w005_methods/DCMSL.md)（F原记录及补正，E重复档[证据](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/a88479277577710f6cd88dcbeee70b484ee4df63/research/w005_methods/DCMSL.md)待协调）、[RELGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/536857ffd0f152ad8ef8990d2000e8c54d177c30/research/w005_methods/RELGCL.md) |

E2Neg/GRAIL已静态检查固定公开代码，没有运行。未获得B2精确损失/代码、GRAIL完整实现，不升级为完整机制。补查同领域AIGCL（Neurocomputing 2025, DOI10.1016/j.neucom.2025.131280）摘要以VGAE/混合重采样/增强为主，NT-GCL（Neural Networks 2025, DOI10.1016/j.neunet.2025.107674）摘要强调节点迁移与均衡；两者当前仅作邻近线索，不把类别不均衡作为本文默认主题，不由题名认证无真实类数/冻结/负库或建空档。

## 2. 从完整学习方式比较负样本组织
| 方式 | 谁直接学习、谁承担负作用 | 区域/负集合发挥什么作用 | 编码、读出与边界 |
|---|---|---|---|
| E2Neg | 实际谱代表中心在重构图中承担anchor/正/异中心负；其他选中节点供消息 | 中心代表学习；更少直接比较对象且改变消息图 | 单层共享GCN，中心投影比较，原图全节点H；源码svds低频及增强alias边界 |
| ImGCL | 全图编码后选择表示参与base目标 | 动态伪簇与中心性决定整体学习机会，从自然不均衡逐渐走向均衡 | base原有双分支与最终H；源方法K=真实类别数、特殊不均衡实验；具体掩码/负池待实现 |
| GRAIL | 作者称每个anchor非本簇等量困难真实负，多正 | 负区域等量取样及balanced loss；不能证明实际均衡梯度 | 共享GCN→选择→投影→双向loss→原图H；核心实现缺失，默认K10符合Computers真实类数、独立性未知 |
| B2-Sampling | 在base上采代表性负、迭代纠正伪正负关系 | 拓扑/表示距离覆盖与关系纠正两个过程 | 同质GCA/异构HeCo有作者证据；精确分母与实现未核 |
| GraphTP | 全节点anchor、原身份正、Bernoulli筛选异节点负 | 用多个原型相对关系估计单个负的参与概率，而不是每簇配额 | 原图/重组图两观察GCN，K=100，最终embedding LR；读出输入/候选细节待核 |
| DPCAC（E） | 双视图真实跨视图负，双同组降权；节点—社区额外目标 | 两种在线群体形成用于关系可靠性，群体辅助主要在早期，后续分配仍更新 | 实际共享GCN+投影，最终H；中心detach、无同侧负；四配置K匹配真实类数/test选择不合规 |
| DCMSL（E/F） | 所有真实负（delta>0）与可微均值社区对比同时学习 | 固定社区进入两任务：节点负权和群体正负对象 | 原图H；作者四配方delta=.5/.3/.1/.1，异组负作用实际下降而非加强；NNI选参/预计算来源边界 |
| RELGCL（F） | 实际节点按距离成为不同任务的正负集合 | Pair/List独立比较各距离集合而非全部负合一；同一节点在不同任务角色可改变 | 原图单GCN+projector，H线性评价；源方法替代普通身份目标，须明确传统真实节点负机制边界 |

本轮不要求一个方法同时做代表选择、均衡、聚类和群体任务。上述是不同学习目的与实际框架。负样本区域是组织依据、不是新增训练类别；区分群体作为选负依据/群体自身成为key/多个实际成员共同承担任务。

## 3. 本轮独立认识（非作者实验）
1. **参与与比较对象不同。** E2Neg中心既是anchor又为其他中心key，训练图还改变；ImGCL全图先编码、动态选择直接比较节点；GraphTP全节点anchor并对每个负关系做Bernoulli筛选。R2 NegAmplify、AdNGCL管理每anchor负key。这些方式影响共享编码器的路径不同，不是调整同一个负样本数。
2. **数量覆盖不等于学习贡献覆盖。** 对固定anchor普通真实负softmax，组g指数质量D_g=sum_j exp(l_ij)，负logit梯度总量D_g/(P+sum_h D_h)。若两组均取2个节点但第一组logit全为2、第二组全为0，第一/第二组实际负质量比e²而非1；即使平均每组指数质量也可能不等，独立组目标又有不同正归一及梯度尺度。这个简单例子说明不能凭GRAIL等量选择推断实际梯度均衡（其balanced loss未知），也不主张均衡必然更好。群体大小、关系可靠性、困难性、作用强弱、最终分类分布是不同量。
3. **全局关系不等于均衡任务。** GraphTP的Bernoulli保留概率来自候选对于anchor原型的相对匹配，DPCAC的双同组权来自两个关系一致性，二者主要调整真实负资格或强弱；并不保证每组代表性。DCMSL实际delta<1导致异社区负相对弱化，同时可微社区级对比提供另外的共同判别任务。把两种任务理解为不同判别要求比只增加一个“群体权”更有价值；同社区可能包含异类，不把社区一致直接当真类。
4. **不同负集合可以有不同学习职责。** RELGCL用实际多跳节点集合进行近远相对比较，不需要把集合均值先当虚拟对象，区别于GRAIL/B2覆盖或DCMSL群体自身竞争。源方法不保留普通跨视图身份任务，不能原样当项目合规底座；实际指数和还受集合规模影响。未来可利用成熟任务组织研究真实节点负在不同比较范围下的具体贡献，不必增加群体或合成负。此为可发展入口，非已确定创新候选。
5. **表示的最终用途不能省略。** E2Neg训练少量中心后仍读完整原图H，DPCAC/DCMSL训练社区相关任务但最终只读GCN投影前H；ImGCL训练选择集的收益要体现于所有节点读出而非仅采样均衡。不要以采样多样性、伪簇平衡或代理梯度改善代替分类验证。

## 4. 作者证据与项目反例
E2Neg Table4 Photo Random92.42/Full92.01/NoAug92.54/完整93.36，Computers87.83/88.17/88.18/88.72，WikiCS79.80/79.94/79.45/80.89。作者Table3报告每epoch显著内存及时间下降，未将预处理与原图最终编码成本混入；消融并未只隔离相同anchor/图上的负key数量。
GraphTP Table3 Photo GRACE92.53→F/T93.69/93.72，Computers87.80→89.93/89.54，CiteSeer72.1→73.8/74.1。作者§5.5明确拓扑增强贡献较大，prototype负过滤有额外正线索，非独立超强负学习证明。ImGCL Table1在Exp factor100且valid/test按类均衡的特殊协议下GRACE→ImGCL+GRACE：Computers41.54→77.54、Photo45.24→68.89；不可外推自然类别分布，更不得使用真实类别数进入项目预训练。GRAIL/B2只保留作者报告的整体优势，没有可核具体表值；DPCAC/DCMSL正式数值消融受限，RELGCL沿用F原文证据。
重新核[W001 R24/R25真实实验固定报告](https://github.com/coinrainy/Suitable/blob/90178214d6fd5531de994a5447bd0c04b26d1128/reports/w001_negative_set/report.md)：原配方R24三seed82.8765，不扣anchor全局密度82.8642，仅差.0123；R25同K64/背景32/候选256三seed开发验证随机82.7654、质量83.0000、简单质量×去重复83.0864、facility82.9012，强配方seed0随机83.9630/质量81.8148/简单多样性82.1481。没有重跑。这些结果限制复杂选负作为独立贡献的判断，不否定E2Neg不同完整学习组织、GRAIL不同区域目标或其他多对象比较。若后续发展，按目的选择同配方、同图/anchor集合、同实际预算、同读出及简单成熟替代；不强制把所有因素都纳入一个庞大实验矩阵。没有项目新效果证据。

## 5. 质量与接续
实际新增5个独立方法入口（E2Neg、GraphTP、ImGCL为原文核心机制已核，E2Neg有固定核心代码；GRAIL/B2为明确部分已核），共享登记DPCAC/DCMSL/RELGCL三个成熟资产。累计29个入口（23本分支、6共享），不是29篇完整论文复现/合规数。与R2相比新增固定代表节点参加/动态图内选择全体学习节点、原型相对过滤、区域均衡负、关系覆盖与纠正、群体与节点任务/相对任务的实质比较；GRAIL迁移仓库及源码缺口明确。B6取得可接续质量但未充分覆盖：GRAIL全文及balanced loss、B2全文及HeCo/GCA代码、GraphTP实际实现/选参、ImGCL掩码实际实现、其他均衡/多负任务近邻保留，DPCAC/DCMSL原文限制及DCMSL唯一主文档由总协调处理。不可凭本轮完成名单或数量宣布B结束。

**下一项B7/R7：负关系形成、训练反馈与非混合式困难对象。** 恢复已有WLGCL原文/源码核查，HiTCo-GCL（拓扑与反事实关系）、DCGCL及相关近年非混合式负学习候选，优先选择真实节点级目标、与既有机制有实质差别的完整方式；定向寻找有可靠原文/代码的近邻。重点理解结构与表示关系如何使不同真实节点承担有效比较要求、训练反馈真正改变什么、构造或筛选在完整方法的角色、传统真实负保留及原图冻结读出。可关联NML、IFL、AdaS、CaliGCL及B6，避免恢复旧混合候选、已排除传播—对比冲突、仅为改权而改权。不默认只研究图增强或正样本。若访问受阻明确证据/选择可靠近邻，不将摘要充当精读。继续积累重要单篇文档与关联比较；B4/B5/B6缺口保持开放，B7后作阶段覆盖检查（不是自动收束），可根据实际发现进一步扩展或经用户判断开展发展。不正式定题、不训练。
仅写B分支；E/F、main及总协调不并发修改。待总协调读取固定证据吸收：实际参与角色与区域贡献、GRAIL地址及缺口、GraphTP筛选和均衡区别、ImGCL真实类数/实验协议边界、跨任务成熟方法的真实负/社区/相对比较分工。