# WLGCL — Graph Contrastive Learning via Weisfeiler-Leman Dual-View Sampling

## 证据范围
W005-B R7，2026-11-28；R3-6 R6补核，2026-11-30。TMLR正式目录、作者主页和官方仓库README已确认2026年8月正式发表；[OpenReview可读匿名稿](https://openreview.net/attachment?id=uuk14WVKyj&name=pdf)仍是目前可读的详细方法正文，[作者官方仓库固定提交7cd958dc](https://github.com/172698691/WLGCL/tree/7cd958dce5251927c7b38e31df1d5287920cef1a)与当前main关键文件一致。最终去匿名TMLR PDF尚未取得，匿名稿公式/表格不自动等同正式版。已静态核查稿件§3.2–3.5、Eq1–10、Alg1、Tables3–5及官方main的train.py、custom_loss.py、models/wlhn.py、utils.py；未运行。

## 完整学习方式及作者实证
原图双增强，编码器把节点表示用于身份与结构引导的对比。WL树由结构逐层细分，节点树距离用首次分离层对应的深度差定义；结构相似集合S与当前表示相似集合F分别取得。论文层面：保留同节点跨视图身份正关系，并将原图一跳邻居集合P_v与特征相似/ WL结构相似交集P_inter=F∩S合并为扩展正关系P_extend；特征与WL集合的对称差F△S作为困难负来源，然后采用MoCHi式难负—难负与query—难负插值，额外合成表示。稿件目标按多个正关系逐项平均，Eq9中的负项集中于异或和生成负，不能直接断言其保留全体其余真实异节点分母。作者稿表3 Cora 76.4±1.3、CiteSeer 67.8±1.0、Photo 77.4±3.4；表4不同编码器有不同结果。该稿使用不同于本项目常规设置的模型/评估，不能横向当作本项目增益；模型与选择消融并非单独证实异或有效。真实类数独立性仍须根据源码与最终稿核。

## 固定源码的真实学习
- 原图结构矩阵预计算：load_wl_data 使用Degree替代属性，单独WLHN初始化并构建结构距离；训练时独立WLHN使用实际属性，edge/feature随机删减，两层默认H256，投影参与对比。源码默认结构深度6、阈值6、TOP_N128、两类合成各64，beta≤.5，350epochs、5 runs，和稿件设置有差别。
- custom_loss.py 中投影余弦/τ用于top-N负选择；with no_grad 散布F掩码、计算S掩码，算交集 extra_pos 与异或 extra_neg，再fixed_length_true_indices(pad_value=0) 形成safe_idx。topN_pos 默认None，交集不会进入正掩码；可选加正路径取的是safe_idx的前几项（不是原先交集）。异或及补零后未明确再过滤原pos，可能选到原身份或非有效负，需实际审计。
- 生成难负—难负、query—难负在no_grad块；生成logit对当前anchor有梯度，合成对象所源的真实key不经该路径反传；原真实比较矩阵仍有正常梯度。默认原positive/negative mask保留，真实池和额外生成池拼接logsumexp，按pos数平均，而非稿件的仅异或负池与额外交集正。train.py中DualBranchContrast(mode="L2L",intraview_negs=True) 与预计算NxN WL mask的实际shape兼容性待核，依赖PyGCL采样器实现，不能只从源码推断运行成功。本轮尝试取PyGCL具体sampler源码未成功。
- 对结构与表示证据不一致的处理随H更新而变化，结构距离固定；没有独立反馈模型。WLHN初始化与结构预计算传入dataset.num_classes构建分类头，训练走embedding返回路径，未见真标签进入contrast loss；仍不能严格认证原源码没有真实类别数输入，去除未使用的头须重新核。
- 训练末冻结原图embedding，accuracy_evaluator使用预设split或fallback，PyGCL LREvaluator为另一个随机split评价；最后保存checkpoint而非代码中明确test选最优。最终稿、全部评价选择协议、是否存在依赖修订与真实运行均未证。

## 可发展认识
区别于FD4GCL等交集转正，实际源码利用两种依据异或选择混合来源，真实负原池仍竞争。它提供的是“依据不一致时赋予什么比较任务”的研究线索，不是异或自动得到可靠负的证明。两个集合差异也可能来自噪声、未学好表示或结构等价不等于语义。与HiTCo-GCL原始邻居/构造观察配合、GALE固定等价关系、GraphTP原型相对关系、NML/IFL反馈比较；保留不同构造位置、关系职责，不恢复历史混合候选。无新训练或正式选题。

## R3-6 R6正式发表与代码实现补充（2026-11-30）

### 正式发表身份

TMLR正式目录已列出 **Graph Contrastive Learning via Weisfeiler-Leman Dual-View Sampling**，作者为Ziyu Wu、Daniele Malitesta、Giannis Nikolentzos、Fragkiskos D. Malliaros，正式发表时间为2026年8月。当前可读方法正文仍来自OpenReview匿名投稿PDF，最终去匿名版本的完整正文尚未直接取得。因此本条区分正式发表元数据与匿名稿的方法细节，不把匿名稿自动视为最终版逐字一致。

### 作者明确的前序工作

匿名稿Related Work明确指出：作者将MoCHi（CVPR 2020）作为hard-negative mining前序，并说明其工作是在图上将MoCHi式负样本插值发展到structure-aware multi-positive setting。该关系应标记为**明确的跨领域机制适配**，而非全新发明负样本插值。

另一条前序是Weisfeiler-Leman算法、WL-subtree graph kernel及GNN表达能力研究。它们提供结构相似度依据，不是GCL算法继承关系。GRACE、DGI、BGRL、MUSE、PolyGCL、EPAGCL和FOSSIL主要是GCL背景/比较对象。

### 与GCLPS（P090）的近邻关系

WLGCL和GCLPS都将两种不同来源的节点关系取交集形成正关系，属于需要直接并列比较的近邻方法：

- GCLPS：原图一跳拓扑候选，与k-hop子图图核得到的特征/结构相似候选求交；其余候选作为负关系。
- WLGCL：当前特征表示相似候选，与WL结构相似候选求交；不一致的候选作为hard-negative来源，再用MoCHi式插值构造额外困难负样本。

因此，WLGCL并非简单重复GCLPS：它将结构关系来源从一跳拓扑/子图图核改为WL refinement，并明确利用两种相似度不一致的部分构造困难负样本及MoCHi插值。但二者在“特征关系与结构关系取交集定义正样本”这一核心设计上高度接近。GCLPS的可访问预印本/正式在线时间早于WLGCL正式TMLR发表；WLGCL匿名稿的可读Related Work未发现GCLPS条目。当前只能标记为**较早近邻方法/未确认影响关系**，不能推断直接继承或抄袭；最终TMLR版参考文献仍需核对。

### 作者代码与论文多正目标的关键差异

对官方仓库main与既有固定提交7cd958d的train.py、custom_loss.py、models/wlhn.py、utils.py逐文件比较，内容完全一致。因而先前静态代码核查仍适用于当前公开main：

1. 论文定义的额外正关系来自特征相似集合与WL结构相似集合的交集。
2. 代码确实计算extra_pos交集和extra_neg对称差，但默认self.topN_pos=None，且train.py没有传入topN_pos，因此extra_pos不会加入正样本mask。
3. 若手动设置topN_pos，当前实现从safe_idx取样；safe_idx来自extra_neg对称差，而不是extra_pos交集。因此该分支也不能正确实现论文所述的交集正样本。
4. 默认对比损失保留原始真实节点负样本mask，并额外加入从extra_neg得到的MoCHi合成负样本；故不能说它完全替换了传统真实节点负样本。
5. train.py调用return_embedding=True，WLHN forward在分类器前返回嵌入；num_classes虽被传入以构造未使用的分类头，但当前对比预训练路径不使用该分类器。该依赖仍应从项目实现中移除或明确隔离。

**关键判断：** 论文声称的multi-positive交集学习在当前默认作者代码中没有实际进入损失。作者结果不能直接作为“额外交集正样本”已被正确实现且有效的证据；目前代码更明确执行的是原有节点正样本/真实节点负样本，加上WL不一致候选和MoCHi合成负样本的训练。

### 当前证据边界

正式TMLR发表信息与作者身份已确认；完整最终PDF尚未取得。当前公开main与固定旧提交核心代码一致，但未运行。作者实验和论文多正目标的机制主张应与实际代码路径分开。评价协议、encoder classifier参数及默认多正分支问题均需保留。

## R3-6 R6补充：正式发表状态、GCLPS近邻及默认代码中的正样本缺失（2026-11-30）

### 正式发表与作者版本

TMLR正式目录已确认该论文于2026年8月发表，作者为Ziyu Wu、Daniele Malitesta、Giannis Nikolentzos、Fragkiskos D. Malliaros。当前可直接读取的方法正文仍是OpenReview匿名投稿稿，正式去匿名PDF尚未取得。作者公开仓库main分支的train.py、custom_loss.py、models/wlhn.py和utils.py与固定旧提交7cd958d逐文件完全相同，因此既有静态实现审查适用于当前公开main。

### 论文实际正负关系

匿名稿定义：
- P_v：原图一跳邻居集合；
- P_feat：当前节点表示中的特征相似候选；
- P_struct：WL refinement得到的结构相似候选；
- P_inter = P_feat ∩ P_struct；
- P_extend = P_v ∪ P_inter；
- N_hard = P_feat △ P_struct。

因此，WLGCL的完整论文正样本不是单纯的两种相似集合交集，而是**一跳邻居与特征/WL交集的并集**；两种相似来源不一致的候选形成hard-negative集合，再加入MoCHi式负样本插值。

### 与GCLPS（P090）的精确差异

- GCLPS：原图一跳拓扑候选与k-hop子图图核特征/结构相似候选求交；正关系是两者交集，其余候选作为负关系。
- WLGCL：原图一跳邻居本身进入基础正关系，另加特征相似与WL结构相似的交集；两种相似集合的对称差作为hard-negative来源，并进一步加入MoCHi插值。

二者都将特征关系与结构关系共同用于正样本构造，但并非同一个集合公式。GCLPS更严格地要求拓扑一跳与子图核相似同时成立；WLGCL保留全部一跳邻居，并额外加入feature/WL交集。GCLPS可访问预印本/正式在线时间早于WLGCL TMLR正式发表；WLGCL匿名稿可读Related Work未发现GCLPS条目。当前标记为**较早近邻方法/未确认影响关系**，不推断直接继承或抄袭。

### 默认作者代码与论文多正目标的关键差异

对官方仓库main与固定提交7cd958d的train.py、custom_loss.py、models/wlhn.py、utils.py逐文件比较，文件内容完全一致。

- 论文定义的P_v一跳邻居和P_inter交集应共同进入P_extend。
- 代码通过标准get_masks/ DualBranchContrast构造pos_mask和neg_mask；当前路径的正样本是同节点跨视图身份对应，负样本是其他真实节点，并没有把P_v一跳邻居加入pos_mask。
- 代码虽然计算extra_pos = feature_similarity_mask ∩ structure_similarity_mask，但默认self.topN_pos=None，且train.py没有传入topN_pos，因此extra_pos不会进入损失。
- 若手动设置topN_pos，当前分支从safe_idx取样；safe_idx来自extra_neg对称差，而不是extra_pos交集。因此该可选分支也不能正确实现论文所述的交集正样本。
- 默认negative_mask仍保留原有真实节点负样本，MoCHi插值产生的合成负样本额外进入损失。

**实现判断：** 当前公开main默认没有实现论文的P_v一跳邻居正样本，也没有实现P_inter额外正样本；其实际训练更接近身份正样本、真实节点负样本、WL/特征不一致hard-negative及MoCHi合成负样本的组合。不能把作者结果当作额外交集正样本机制已被正确实现且有效的证据。

### 类别数参数边界

train.py向WLHN传入dataset.num_classes以构造分类器层；但预训练调用return_embedding=True，forward在分类器前返回嵌入，当前对比损失路径不使用该分类器或类别标签。该参数仍形成不必要的类别数配置依赖，项目实现时应移除或明确隔离；不应把它夸大为真实标签已进入对比损失。


### R3-6 R6补充：论文正样本集合与代码路径的精确区分

对可读匿名稿中的集合定义作进一步校正：论文层面不是“只将F∩S与身份作为正关系”。它保留原图一跳邻居集合P_v，并将特征相似集合F与WL结构相似集合S的交集P_inter=F∩S加入扩展正关系，整体可写为P_extend=P_v∪P_inter（再保留同节点跨视图身份正关系）。F△S是额外困难负样本来源。这里的“交集”只发生在F与S之间，不能误写为P_v也必须与F、S三者取交集。

当前官方代码的默认路径与该论文定义仍有差异：
- train.py/custom_loss.py没有构造P_v的一跳邻居正样本mask；
- 虽然计算F∩S的extra_pos，但topN_pos默认None，因此不加入pos_mask；
- 默认pos_mask仍由DualBranchContrast提供的同节点跨视图身份关系构成；
- F△S进入合成负样本来源，原始真实节点负样本仍保留。

因此，论文主张的扩展正关系P_v∪(F∩S)在当前默认公开代码中均未完整实现。此前“交集正未进入损失”的判断仍成立，但需补充：不只是F∩S未进入，P_v一跳邻居正关系也未进入。


### R3-6 R6代码细节复核：结构签名、候选补齐与类别数路径

对当前官方main的models/wlhn.py、train.py、custom_loss.py和utils.py进一步逐函数检查：

1. **WL距离固定来源。** 训练前的load_wl_data用Degree()替换节点特征，独立初始化WLHN，调用get_wl_tree后生成wl_distance_matrix；该矩阵在训练前计算一次并repeat到双视图候选维度，训练中不刷新。
2. **WL树不是离散颜色哈希。** get_wl_tree使用随机初始化fc0和GIN层生成连续表示，并对拼接的多层向量用torch.unique按精确数值相等进行分组。其距离来自首次分组不同的层次。这是代码中的连续表示分组式结构签名，不应直接称为标准离散1-WL颜色细化。
3. **异或候选的实际范围。** extra_neg=F△S是对称差，包含F\S与S\F两部分；它不等于仅保留“特征hard但结构不相似”的单侧候选。代码注释只描述了其中一侧，实际张量运算是双侧对称差。
4. **pad_value=0会进入合成负样本池。** utils.fixed_length_true_indices在有效候选少于topN时用0补齐；后续负负插值和query-negative插值从safe_idx所有位置均匀抽取，没有携带有效位掩码。因而补齐位置可能把节点0作为合成负样本来源；若某anchor没有有效extra_neg，safe_idx可能全部为0。当前仅确认静态代码路径，未运行评估发生频率。
5. **类别数对预训练的间接依赖。** 主模型将dataset.num_classes传入WLHN以构造未在预训练forward中使用的fc3分类头；return_embedding/return_both_embedding路径绕过该分类头。但fc3在proj_fc1/proj_fc2之前初始化，类别数改变fc3的参数规模及随机数消耗，可能改变后续投影头初始化。因此它不是标签损失泄漏，但不符合“预训练代码完全不读取真实类别数”的严格实现要求。
6. **最终读出和评价。** Encoder.forward在原图上得到z，在两增强图上得到z1/z2；训练对增强视图投影表示执行对比。evaluate最终读取原图z（投影头前、分类头前）。同一evaluate函数又分别运行随机划分LREvaluator与数据集mask/另一个fallback split的accuracy_evaluator，因此accuracy与micro/macro-F1不一定来自同一划分。该代码结果不能直接当作严格统一冻结线性协议。

以上均为作者公开代码静态行为，不是作者论文正式公式或运行复现；最终TMLR全文尚未取得，不能把这些代码观察自动推广成正式论文结论。
