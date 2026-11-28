# W005-B R9 — 多真实负对象的比较要求与共同学习

2026-11-28。恢复B STATE/R8、main共同指导/任务/共同研究基础、W005总路线/STATE/方法资产规范及E/F最新目录。按B9研究SUGRL，发现NCLA已由E-R9独立核查，复用避免重复。重点在多个真实负如何承担实际不同判别要求，而不是仅研究数目、抽样或新的权。无训练、正式选题或新候选定稿。

## 1. 实际证据及研究资产
| 方法 | 本轮实际工作及证据 | 独立资产 |
|---|---|---|
| SUGRL (AAAI2022) | 正式PDF Eq1–12、Fig2/3、Table1–3，截图2/3/5；固定367271f7作者train/model/args/数据预处理及读出静态核 | [SUGRL](w005_methods/SUGRL.md) |
| GCL-GT (CECNet2025，2026在线) | 全文局部/全局两正、真实负及边界意图、表2/3；公式5/6与图文矛盾、严格读出/协议/源码未证，部分已核 | [GCL-GT](w005_methods/GCL_GT.md) |
| NCLA (AAAI2023) | 直接复用E-R9的原文/核心train/loss/GAT及读出，固定86fe9f02 | [NCLA](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/86fe9f02e2f6abb711590971749a86245d2d8cec/research/w005_methods/NCLA.md) |
| GraphECL (ICML2024) | 复用F原文/同配主代码、两实际负分区及历史项目读出实验 | [GraphECL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/e2481074cd0e57e8a8f146887b70c31937c5b2ae/research/w005_methods/GraphECL.md) |
| SimGRL (C&I Systems2023) | 复用F正式原文及triplet机制，代码仍未得 | [SimGRL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/e2481074cd0e57e8a8f146887b70c31937c5b2ae/research/w005_methods/SimGRL.md) |
| C2F (TNNLS2024) | 复用F作者稿完整目标、Eq12方向/归一及实际实现缺口 | [C2F](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/e2481074cd0e57e8a8f146887b70c31937c5b2ae/research/w005_methods/C2F.md) |
| RELGCL (IJCAI2025) | 复用F现有共享主文档，真实结构距离集合的相对比较与停止条件；已登记，不重复计入 | [RELGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/e2481074cd0e57e8a8f146887b70c31937c5b2ae/research/w005_methods/RELGCL.md) |

另外定向核查了真正相关的近邻：
- [GCL-GT](https://doi.org/10.3233/FAIA251521)读全文确认多参照意图，但Eq6重复Eq5，主表/消融数值不一致，不把此部分证据升级为完整成熟实现。
- [CGEN (Entropy2026)](https://pmc.ncbi.nlm.nih.gov/articles/PMC13407747/) §3.5 Eq18–20及作者摘要：所谓dual-negative是原特征与置换属性mixup、与次近簇代表节点属性mixup；两项带权进入同一对比分母。主要节点聚类、无已核真实异ID负池及冻结分类，非本轮真实节点多负任务证据。仅此定向比较，未声称读完全文/源码，不新建主文档。
- [ConCur (Neurocomputing2023)](https://doi.org/10.1016/j.neucom.2023.126525)出版预览确认原图及增强三路、easy-to-hard负memory bank与统一目标；正文403，第三方索引列MindSpore实现入口404，未认证原实现。可保留B2/B7课程机制线索，不能据triplet network名称推断三元组距离目标。
- [GRASS (IJCAI2025)](https://ijcai.org/proceedings/2025/393)正式摘要/可见内容为节点—属性包含/非包含对比而非传统真实节点负，故不当作直接多负任务研究；未精读全机制，不将其按任务边界排除为其他学习思想的可能参考。
本轮新增2主文档（SUGRL核心已核，GCL-GT部分），共享登记NCLA/GraphECL/SimGRL/C2F四项；累计44个入口（34本分支、10共享，含邻近/跨域/部分/不合规），不等同44篇完整适配GCL或新增阅读。

## 2. SUGRL本轮实质新核
作者原文分别用共权MLP/GCN形成属性anchor和结构正，用采样邻居H均值形成另一正，以真实节点H行置换形成共同负。Eq8/9平方L2 triplet、Eq11上界，L=ω1L_S+ω2L_N+L_U。**公开小图实现**：一次MLP得到h_a，A_norm·dropout(h_a,.2)结构正，邻居预存索引循环、五项平均（含自环/重复可能），每轮K组随机排列真实h_a为负。两距离下界用普通L2 hinge；上界以stopgrad(结构正距)为阈值，过远真实负沿anchor/负路径可微缩短距离；两下界对K求和/每节点mean，上界对K平均/节点sum，不同N/K/活跃比例改变相对梯度尺度。不同图公开K为4/5/3/1/5（Cora/CiteSeer/PubMed/Photo/Computers）；Photo仅一负仍承担不同任务。最终读A_norm·MLP(X)的detach及L2归一；不是原文逐层GCN的精确同义实现，不等于MLP读出。真类信息用于主脚本下游类别/划分（Photo/Computers训练前的逐类随机划分与随机流需隔离），核心三目标无真实标签和类别数。未运行、未确认作者全部表格协议。
固定两参照距离s、n和某负距d，三个hinge的零值条件分别 d≥s+a、d≥n+a、d≤s+a+b。若n>s+b则在固定参照下不能同时满足，训练会由多个目标权重及表示相互影响决定。上界相对差值不等同绝对距离有界或类内收缩保证。不是说作者实验实际失败；该分析说明“共同学习”需要看不同要求的相互作用。真实负的身份并未分类或形成互补子集，不把多重目标本身误认为负之间的关系学习。

## 3. 关联比较：不同的学习位置及不同判别职责
| 机制 | 实际真实负职责 | 是否真正不同负对象的互补组织 |
|---|---|---|
| SUGRL | 相同负分别满足结构、邻居正参照及相对上界 | 同负多要求，不同负未分配不同职责；明确原图聚合读出 |
| SimGRL | 每anchor采实际邻居正和随机真实负，满足triplet间隔后该比较停止 | 单对完成条件，不同负未必协同；原H读出 |
| NCLA | 同/跨头真实节点指数竞争，邻居含入正质量；多头共同训练 | 不同比较空间共享结构关系，负候选仍普通归一化；不是每头独立负任务；最终concat |
| GraphECL | 同一目标内有GNN内部和跨模型两种真实候选指数质量，参照不同 | 真实的不同负比较对象/参照分工，仍在同一log分母内竞争；不是独立组目标。最终MLP；作者公式与实际代码边方向不同 |
| RELGCL | 同一真实节点在较近/较远集合的不同任务可分别为正/负，Pair/List独立版本 | 多任务相对要求，指数和受组大小/相似度影响；源法无普通身份NCE |
| C2F | 相同真实负在M增强任务共享；粗目标纯负、细目标保持原相对关系，联合同一score矩阵 | 原负在额外关系任务可获不同目标质量，非简单负权；Eq12方向/目标梯度未认证 |
| DPCAC/DCMSL（B6） | 双关系减负与节点—群体、异社区权与社区独立任务 | 群体既可组织真实负，又可作为另一学习对象；DCMSL公开delta<1、DPCAC真实K风险；不自动等于真实多负协作 |

NCLA原文Eq4把两头邻居指数和及跨头同ID形成联合正质量P_i，除(2d_i+1)是固定加性常数，不改变该行表示梯度；并非正成员逐项log平均或按邻居度数负均衡。复用E主文档已核真实非邻接负、固定head0作pivot（原文随机）、concat读出、验证无标签预训练停止及下游协议区别。作者Table4为1-shot，不当作通常冻结10%分类增量。
GraphECL公开model实际负分区N_GG(v)=sum exp(g_v·g_k/tau)、N_GM(u)=sum exp(g_u·q_k/tau)，边u→v的log(N_GG(v)+lam N_GM(u))；不能用作者Eq4不同参照补写代码，采样分支等价性仍未证。在固定分数下，分区作用由指数总质量及权决定，两个分区并不因名称而自动梯度均衡；但参照、key来自不同模型，实际学习路径并非等价同一负权。和W004多表示/辅助的项目控制一起思考，最终H究竟承担哪一作用非常关键。
区别三类可发展的实际思想：①同一负与不同正参照/有限比较条件；②不同观察或表示对不同负关系的学习职责；③多个真实负对象之间相对关系或不同集合的独立比较。它们可以独立发展，不要求组合。现有证据支持多个成熟方式，不证明所有负成员必须互补或设计独立群体。尤其B6数量覆盖不能当比较要求的覆盖。本轮不把“更远负需要不同margin”或新损失公式作为完成候选。

## 4. 作者及项目证据
SUGRL Table3 Cora/CiteSeer/Photo: L_S仅73.8/71.7/91.0；L_N仅78.1/71.8/79.7；两个下界78.5/71.9/91.6；完整83.4/73.0/93.2。支持作者配方中三目标联合有价值，不能把差值归因于多负对象身份互补，也不能把论文平方L2及未标detach和公开代码当完全相同。NCLA Table4一标签/类的NCL63.1/52.2/60.2/83.0/75.6（Cora/CiteSeer/PubMed/CS/Photo），InfoNCE60.9/48.5/59.7/80.4/75.3；独立作者协议，与普通10%不同。GraphECL Table5固定架构普通InfoNCE→广义邻域对比Cora74.55→84.25、CiteSeer67.15→73.15、Photo91.44→94.22；不将整体变化归因于单一负分区。RELGCL Table5 Pair/List内求和比逐正外求和有正线索；不是身份任务外增加集合任务的独立增益。C2F作者稿粗细目标联合有作者证据，但Eq12方向及实际代码未知。
复核项目[W001 R25固定记录](https://github.com/coinrainy/Suitable/blob/90178214d6fd5531de994a5447bd0c04b26d1128/reports/w001_negative_set/report.md)：同K64/背景32/候选256，三encoder seeds开发验证随机82.7654、质量83.0000、简单多样性83.0864、facility82.9012；未重跑。说明复杂覆盖未证独立增量，不是多任务比较的反证。结合[GraphECL历史读出结果](https://github.com/coinrainy/Suitable/blob/47050415e0d4b970416d46db27d668fba56a7a5f/runs/graphecl_reference/results.json)（F既有核查，单encoder seed、10划分、历史test-guided）：Cora MLP84.9216/GCN84.0360、CiteSeer MLP71.4983/GCN72.8577；不能把读出事后选择等同训练贡献。W003统一鲁棒强对照、W004简单自身属性辅助接近成员结果继续约束新方法的贡献判断。不要仅因多个loss、更多表示、代理指标或作者不同协议结果而认定新增学习能力。

## 5. 质量与下一步
本轮完成计划内SUGRL原文与主实现核查、NCLA证据复用，以及与多个成熟完整框架的实际比较；GCL-GT部分证据新纳入。**达到可接续质量，但目标“不同负对象之间真正互补的判别学习”仍仅部分覆盖**：SUGRL是同负不同要求，NCLA是多头共同任务，C2F是同负关系目标，RELGCL与GraphECL有更直接的不同任务/比较空间依据；不能把它们都称独立多负职责。B4/B5/B6/B7/B8直接未得原文/完整目标和新近方法缺口仍保留。不能凭44入口或完成九轮声称方向穷尽。无新训练、定题或证明项目增益。
**下一项B10：方向内研究综合与具体发展入口比较（不是结束研究）**。九轮已积累较广的实际学习方式，继续沿近邻链条可能反复落在采样、增正或公式；先把前九轮整体认识转化为具体可以展开的学习思想。恢复B R1–R9及全部主要方法资产，复用E/F最新成果和W001–W004历史实验认识；检查遗漏的实质学习方式与关键待核（GRAIL/B2实际多负目标、CGDS/PUGCL等），必要时有限补原文/实现。重点从成熟完整框架提出若干有区别的**可讨论发展入口**，用实际节点例子说明学习方式、继承机制、不同负职责、最终H、为何可能有价值和合理简单替代；分别列依据、待验证问题、开放其他方向，不自动选择正式方法、不把综合变成文献名单或新公式。根据实际质量向总协调提交可共享成果及重要缺口，由用户决定继续补研究、总体整合或进入具体方法发展。保留不确定关系、有效困难负、非混合构造、多负共同竞争等独立入口，不设研究结束条件。只写B，待总体协调吸收。