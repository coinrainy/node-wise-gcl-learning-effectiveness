# 第三阶段 A 路线第三轮：H²CL 机制研究与 TriCL 官方实现对照

日期：2026-11-26  
研究对象：A-NEW-25，Kaixuan Yao, Ting Guo, Feilong Cao, Ming Li, H²CL: Heterogeneity-Aware Hypergraph Contrastive Learning for Robust Representation Learning, ICML 2026, PMLR 306:147476–147488.  
范围：表示形成、成员关系异质性、增强/编码/对比目标的相互作用、任务协议；不设计方法，不开展 A/B 交叉研究。

## 1. 研究恢复与证据边界

恢复当前分支 AGENTS、RESEARCH_TOPIC、STATE、A/B 整合、MGRD、GL-GCL/LS-GCL、A 路线第三轮扩展、机制索引、正式索引与日志。B 同期已完成 AdNGCL v2 正文研究，下一篇 HGMS；不改其安排。

- 正式发表：[PMLR](https://proceedings.mlr.press/v306/yao26e.html)。正式摘要确认 HAVG（异质性感知视图生成）和 HAHE（异质性感知超图编码），并宣称异质性加权 Dirichlet energy 的坐标下降解释、标准及较大规模超图的性能与鲁棒性实验。
- [正式 PDF](https://raw.githubusercontent.com/mlresearch/v306/main/assets/yao26e/yao26e.pdf) 由 PMLR 指向 GitHub raw；网页读取返回 unsupported content-type: application/octet-stream，PMLR 同站 PDF 路径、CDN、直接下载尝试均失败。[OpenReview](https://openreview.net/forum?id=CPEld7VE6T) 论坛/PDF 触发浏览器验证，API 亦不可读。未取得完整原论文、补充材料或逐表数据；不是论文不存在或不公开。不能声称完成逐式原文核查。
- 官方仓库由 PMLR 指定：[HHCL](https://github.com/sxu-yaokx/HHCL)，固定核查 commit [809bc0b](https://github.com/sxu-yaokx/HHCL/tree/809bc0b7019a9c1f23ebba60a8fa8c3c14e336f5)。静态读取 train.py、config.yaml、HHCL/utils.py、layers.py、models.py、evaluation.py、logreg.py、dataset.py、loader.py。未运行、未检查 dataset.7z 的实际二进制内容。
- 对照 [TriCL](https://github.com/wooner49/TriCL/tree/22ecbc2d9df59fd39cbc09d0f6dfa7d7f134a4c5) 的 train.py、TriCL/models.py、layers.py、utils.py、evaluation.py。两仓库 models.py 自 def f(self, x, tau) 至文件末尾去除末尾空白后文本完全一致，实际确认损失与投影头继承，而非根据论文名称推断。
- 二手摘要/成绩索引（Lacuna、scime atlas）可作为寻找实验原文的线索，但不能替代完整作者表格。下文数学记号和公式均由官方代码还原，非声称论文原式编号。

## 2. 完整训练框架与 TriCL 的实际增量

原始超图 G=(V,E,X)，H 是二值关联矩阵，H_ve=1 表示节点 v 属于超边 e。与普通图邻接不同，一个 e 可以包含多于两个节点，节点可参与多个 e。H²CL 的异质性针对每个非零 H_ve，而非全图标签同配率。

原 TriCL：独立随机删除两视图的关联与属性维度；共享超图编码器按度归一化执行节点→超边→节点，输出节点与超边向量；独立节点/超边投影头；节点级、群体级、成员级三个损失联合优化；原始超图冻结节点表示评价。

H²CL 公开代码：
1. 保留两个增强视图和全局特征维度随机遮蔽。
2. 将随机关联删除替换为按原始属性的节点—超边相似度选择性删除。
3. 共享 ProposedConv 改为先普通聚合得到初步超边向量，再由当前隐藏表示余弦相似度计算两方向归一化权重，重新聚合并回传到节点。
4. 原 TriCL 节点/群体/成员投影头及损失不变；默认 model_type=tricl。
5. 评价时使用原始 X、H 和修改后的编码器，不生成增强视图，也不拼接节点与超边表示。

对应 train.py L34–79、82–103、106–158；models.py L12–78、97–207；对照 TriCL 同名文件。实际增量在视图结构和编码，不在损失。单个节点的属性与多个超边结构关系决定其参与方式，改变的是关系级信息贡献，而非一个节点统一的可靠性权重。

## 3. HAVG：原始属性决定关联删除

依据 [utils.py L126–181](https://github.com/sxu-yaokx/HHCL/blob/809bc0b7019a9c1f23ebba60a8fa8c3c14e336f5/HHCL/utils.py#L126-L181)，[train.py L41–45](https://github.com/sxu-yaokx/HHCL/blob/809bc0b7019a9c1f23ebba60a8fa8c3c14e336f5/train.py#L41-L45)。

对于 e，先由原始成员属性求平均 m_e=mean_{v in e} x_v，再计算 s_ve=cos(x_v,m_e)。对全图所有有效关联的相似度取最大最小值，w_ve=min(0.9,(s_max-s_ve)/(s_max-s_min+1e-8))。权重是越不相似越大的关联删除倾向，并非标签定义的异配概率；目标节点也参与 m_e，无 leave-one-out。

当前实际调用 multiround 函数，而不是后面单次函数。设关联数 M、删除目标 D=int(M*p)。每轮对所有关联以 1-w_ve 为保留概率独立 Bernoulli，再与累计保留 mask 做 AND，直到保留数 <= M-D。权重在函数内固定，反复采样不更新 m_e/s_ve；训练每 epoch 对两视图各自调用，输入始终原始 X/H，之后才各自做 feature dropout。若 X/H 不变，权重数值静态，但随机视图每轮变动。此路径没有由编码器状态学习删除权重或对离散采样反传。

代码细节：w*p 被注释；p 作为目标删除数量阈值而非逐关联概率。最后一轮可能超出 D，没有截断/补足；w=0 关联永不被删除，若要求的 D 超过可删除数量则 while 不能终止（所有相似度相同时尤其如此）。这是静态边界分析，非实际运行观察。对于与群体中心相差较大的但有用成员，属性代理不一定正确。保留低异质关系是作者的分类/抗噪动机，不是一般超图中所有异质关联均有害的证明。

## 4. HAHE：两阶段聚合的真实计算

依据 [layers.py L55–164](https://github.com/sxu-yaokx/HHCL/blob/809bc0b7019a9c1f23ebba60a8fa8c3c14e336f5/HHCL/layers.py#L55-L164)、[models.py L12–78](https://github.com/sxu-yaokx/HHCL/blob/809bc0b7019a9c1f23ebba60a8fa8c3c14e336f5/HHCL/models.py#L12-L78)。

每个视图输入 X^a,H^a。模型先为每个节点添加独立只包含该节点的自环超边；无论增强后原有超边是否丢失，节点仍有自己的信息路径。新增单节点超边参加传播，但在返回的超边向量中被切除，不进入群体目标。

令 u_v=W_1 h_v（当前层节点特征），初次常规行归一化聚合 e0_e=act(mean_{v in e}u_v+b_1)。代码在其后有 dropout，ProposedConv 默认 p=0，HyperEncoder 未覆盖。计算 c_ve=cos(u_v,e0_e)，是当前可学习特征的关系分数，不等于 HAVG 中原始特征分数。按接收方分别归一化：

a_ve=exp(c_ve)/sum_{q in e}exp(c_qe)，节点→超边；
b_ve=exp(c_ve)/sum_{f:v in f}exp(c_vf)，超边→节点。

二者来自同一个 c 矩阵，但归一化集合不同；不是两个独立学习的 attention 网络。代码有 (1-beta)*norm+beta*sim_norm 的残差形式，实际 beta=1.0 硬编码，最终权重完全使用相似度 softmax，无可学习的 beta/额外温度（与损失 tau 区分）。

e1_e=act(sum_{v in e} a_ve u_v+b_1)（同样有默认关闭的 dropout）；
h'_v=act(sum_{e:v in e} b_ve W_2 e1_e+b_2)（最后 act 在 HyperEncoder 执行）。

重要：b_ve 同样来自第一次 e0_e，而不是对更新后 e1_e 重新计算；具体是普通 n2e → 计算分数/双向归一化 → 加权 n2e → 加权 e2n。没有 detach 相似度或初步超边向量，loss 可经聚合和权重路径更新共享编码参数。训练每次前向按当前视图、当前表示重新计算，评价同样在原始图上动态计算。所有十个公开 config 数据集 num_layers=1，所以不能误读为多个循环交替更新层；一层本身有上述两次 n2e 和一次 e2n。

机制分析：一个超边成员的贡献不仅影响自己的回传，还影响共同的超边表示，随后影响其他成员。忽略激活、偏置并视当前权重固定时，节点 u 经共同超边 e 到节点 v 的路径系数包含 a_ue*b_ve；成员与群体、群体与接收节点两个因素共同决定作用。softmax 是相对重加权，并不等于硬剔除；所有有效关联权重为正，余弦范围 [-1,1] 且无温度时同一归一化组内最大未归一化权重比不超过 exp(2)。单成员自环也在接收节点的归一化集合中。

PMLR 摘要声称编码器具有异质性加权 Dirichlet energy 的坐标下降解释。因正式 PDF 未取得，无法逐式核对能量定义、固定权重条件、非线性和动态权重适用范围，不能把该结论扩大到端到端训练或原始余弦权重的全局最优。代码机制与摘要方向一致，精确论文—代码差异仍待原文。

## 5. 三种对比目标、样本池及相互作用

依据 [models.py L97–207](https://github.com/sxu-yaokx/HHCL/blob/809bc0b7019a9c1f23ebba60a8fa8c3c14e336f5/HHCL/models.py#L97-L207)、[train.py L47–79](https://github.com/sxu-yaokx/HHCL/blob/809bc0b7019a9c1f23ebba60a8fa8c3c14e336f5/train.py#L47-L79)。

节点和超边分别使用 Linear→ELU→Linear 投影头。节点目标是对称 cross-view InfoNCE：单方向 l_i=-log(exp(cos(z_i^1,z_i^2)/tau_n)/sum_j exp(cos(z_i^1,z_j^2)/tau_n))，双方向平均后节点平均。默认主循环 num_negs=None，另一视图全部其他真实节点为负；batch_size_1 不为空时仅分批 anchor 行，另一视图仍全量分母。不含 GRACE 同视图负样本项，但满足保留传统节点级负样本的任务定义。node_mask 已计算却未用于 loss_n；因每个节点有自环超边，即使原关联全被删仍参与。

群体目标同样是对称 cross-view InfoNCE，正对为同一个超边的两视图向量，负对为共同存活的其他超边。edge_mask=两个视图非空超边掩码的交集，只有这些超边参与该目标；新增单节点自环不返回为超边目标对象。

成员目标：对两方向分别使用 n1/e2、n2/e1 的投影表示；正例使用原始 hyperedge_index，经目标视图的非空超边列掩码筛选与重新编号，非直接使用增强后的 H^a。一个关联在该视图中被删除，只要原超边尚未完全消失，仍可能是成员正例。通过随机置换超边、随机置换节点分别构造两组 corruption 负例；未显式排除仍是真实成员的置换或原位置固定点，故不能称为严格的全部非成员关系。双线性判别器输出 sigmoid，p=exp(D(n_i,e_j)/tau_m)，两个负分数 q1/q2，各项为 -log(p/(p+q1)) 与 -log(p/(p+q2))，求和再平均；最后双方向平均。非节点—节点完整负池，也不是普通 BCE。TriCL 原始公开实现同样使用置换，此项作为对既有 A-NEW-23 论文层面“非成员为负”描述的实现补充。

L=L_n+w_g L_g+w_m L_m；例如 Cora config w_g=4,w_m=1。三个目标及所有负样本策略与 TriCL 基础实现一致。成员目标和群体目标均通过共享编码器/超边路径影响节点；节点目标反过来也通过 e2n 影响超边。增强改变表示和群体存活集合，非按异质性直接重写 InfoNCE 节点正负关系，也没有在成员损失中按异质性对原关联显式降权。

因此不能将“减少假正样本”理解为直接把异质成员从成员级正例移除；当前实现仍学习原图成员关系。原始成员目标提供结构约束，与视图过滤存在潜在作用差异，是否产生优化冲突、对分类是否有益待实验，不能仅凭代码宣布缺陷或声称已经解决。

## 6. 训练/评价协议与可复现性边界

依据 train.py L34–79、L82–103、L106–158；[evaluation.py L24–45](https://github.com/sxu-yaokx/HHCL/blob/809bc0b7019a9c1f23ebba60a8fa8c3c14e336f5/HHCL/evaluation.py#L24-L45)、[dataset.py L33–95,L97–128](https://github.com/sxu-yaokx/HHCL/blob/809bc0b7019a9c1f23ebba60a8fa8c3c14e336f5/HHCL/dataset.py#L33-L128)、config.yaml。

| 检查 | 代码核查 |
|---|---|
| 预训练无真实标签/真实类别数 | loader 读取 labels，但训练函数只读取 X、H、节点数、超边数；编码维度、温度、增强率、权重由 config 给定，无 class-dependent 目标。标签最大值+1仅在线性评价时设输出维度。数据原始构建和离线调参是否使用标签无法从本代码确认。 |
| 传统节点级负样本 | 默认双向、全部另一视图其他节点作为负样本；无同视图负项，支持任务要求。 |
| 冻结线性 | 预训练结束调用 model.eval()，用原始 X/H 得到节点向量 n（非投影向量、非与超边拼接）；linear_evaluation 直接 z.detach()，只优化 nn.Linear 及训练标签交叉熵。 |
| 选择协议 | 默认固定 epochs、5 pretrain seeds（特殊 flag 可改变）、每次20个数据划分；默认 use_stored_split=True，加载存储的 train/val/test mask。函数参数默认10/10/80只用于非存储划分路径，不能由参数断言存储比例。固定分类器训练轮数，结束后计算三组 accuracy；未发现默认脚本用 test 或 val 选预训练 checkpoint。外部人工调参/数据来源及论文主实验协议未核。 |
| 数据边界 | config/loader 支持 Cora/CiteSeer/PubMed cocitation、Cora/DBLP coauthorship、Zoo、20newsW100、Mushroom、NTU2012、ModelNet40 十种超图；Cora cocitation 不是普通 Planetoid 邻接。 |
| 可复现性 | train.py L12–16 与 HHCL/models.py L9 仍使用 TriCL.* import，但发布的源码目录为 HHCL；train.py L121,L127 与 dataset.py L17–25 含旧 Semester_2/TriCL_hater 路径；README 极简，未直接运行验证，需路径/包名适配。utils.py L260–272 对 N×M incidence 转 dense 作掩码，node/group InfoNCE 默认全量跨视图竞争，存在大规模内存/计算成本；公开 config 不包括作者摘要所称大型超图的额外设置。不可直接声称复现完整主表。 |

## 7. 作者证据能支持的范围

官方摘要声明标准/较大规模超图的竞争性结果、结构噪声鲁棒性、重加权降低传播异质性，并提出能量解释。由于没有正式全文与补充材料，无法核对主表每个数据集、均值标准差、具体噪声注入、对比公平性、同等删除比例、HAVG/HAHE 独立及组合消融、度/规模诊断及理论假设。

二手来源如 [Lacuna 摘要](https://lacuna.tiptreesystems.com/work/h-2-cl-heterogeneity-aware-hypergraph-contrastive-learning-for-robust/wrk_cbfaff30f03708a1194c15a204f20111) 声称生成/编码及三层损失消融、不同距离度量、结构噪声实验；[scime ModelNet40](https://atlas.scime.ai/benchmarks/modelnet40) 将 97.40% 标为 H²CL Table 1，[scime 20News](https://atlas.scime.ai/benchmarks/20news) 列 H²CL 80.05%。这些不是原表核查，且各索引里的其他论文分数可能采用不同协议，不据此计算相对 TriCL 的增益，不把摘要说法写成已核作者消融，更不当成本项目实测。

独立判断：代码证明改动路径清晰且保留基础训练，但不能证明性能收益来自异质性估计而非删除比例、加权聚合、配置或其他变化。尤其应看等实际删除比例的随机 mask、仅 HAVG/仅 HAHE、两者联合、完整 TriCL 对照；上述为判断实验归因所需条件，不要求本轮新增实验。作者报告的鲁棒性不直接等于本项目一般真实同配属性图的冻结分类增益。

## 8. 在 A 路线中的位置

- TriCL 已定义节点、群体、成员三个对比层次；H²CL 直接继承实现，改变同一群体内部成员关联的保留与贡献权重。不是首个节点—群体对比方法。
- SE-HSSL 则重新组织各粒度学习目标：节点/群体 CCA 无负样本、分层成员关系对比；H²CL 不替换目标，区别是编码和增强层面，保留节点负样本。
- LS-GCL/GL-GCL 围绕目标节点抽取 PPR 子图，群体不是原生超边；LS-GCL 三类表示的两两 triplet（v1，符号疑点及冻结协议待核），GL-GCL 四类对比对象已确认但公式/评价待核。H²CL 群体是超边，在编码中承担中间聚合对象和直接群体对比对象，其成员权重是关系级。不能把一阶/多跳邻域直接当成原生超边并宣布可迁移。
- ASP/FB-GCL 等直接任务工作组织属性和结构来源；MGRD 将共享与残差互补表示分开。H²CL 不是新属性分支或分解表示，其主要目标是选择/加权已有结构关联。
- 一般参考：区分节点全局质量与特定群体关系的可靠性、结构限定候选与属性衡量贡献、群体自身作为可学习中间对象。超图专有部分：incidence、两次方向归一化、singleton hyperedge 和真实成员目标。对真实同配属性图的适用性未证实，不据此开展已排除的普通传播—对比协同研究，不提出新方法。

## 9. A 路线是否具备内部复盘条件

建议现在开展 A 路线内部阶段性复盘，而非机械继续增加超图论文数量。不是 A 路线完成最终研究或已饱和，而是已经积累了足够不同的学习方式，值得将整体认识作为下一轮工作重点：

1. 已有较直接任务机制锚点：MUL、ASP 2023/2025、FB-GCL、CDLG 等（利用既有全文/代码记录，核实其实际表示构造、目标及评价），不能只比较这三篇新增代表。
2. 共享/互补与独立空间：MGRD 的公开材料和审稿回复、HeCo++、CDLG。MGRD 全文和代码缺失，主表冻结协议不能确定。
3. 多层次表示对象：LS-GCL v1、GL-GCL、TriCL、SE-HSSL、HPoolGCL。前两者任务较接近但有协议/实现限制；后几项为邻近参考，不能把负样本缺失或超图设置算成直接任务证据。
4. 群体关系改变编码：H²CL 官方代码核查完成，原文和消融未确认；其任务适配主要是超图上的无标签、保留负样本和冻结分类，不代表一般同配属性图适用。

复盘应从完整 GCL 机制比较各路径的学习目标、形成表示的来源和粒度、共享/独立参数和作用、最终读出、实际对分类的证据，回答研究为何持续发展，而不是列论文/找空白。如果复盘发现有实质知识缺口，再定向补少量代表：例如不同编码/聚合体系之间的一致性与独立性如何协调（DasaHGCL 已列为邻近线索，待核）、多个不同粒度目标如何协调且保留传统节点负样本（优先直接任务已有方法）。不规定必须阅读 DasaHGCL，也不因 H²CL 同作者有更多超图工作而自动扩展；有全文时再补 MGRD/GL-GCL/H²CL 的缺证部分。

**本轮未设计方法、未跑实验、未关闭方向、不开展 A/B 交叉研究。** 将 H²CL 登记为正式条目 code_checked（官方代码静态核查，verification_status=metadata_verified，不能表示原文逐式已核），A-NEW-25 与正式条目建立映射；更新 STATE、LOG、机制索引与 A/B 整合报告，保持 B 最新状态。
