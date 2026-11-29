# WLGCL — Graph Contrastive Learning via Weisfeiler-Leman Dual-View Sampling

## 证据范围
W005-B R7，2026-11-28。作者[OpenReview可读稿](https://openreview.net/attachment?id=uuk14WVKyj&name=pdf)，[官方仓库固定7cd958dc](https://github.com/172698691/WLGCL/tree/7cd958dce5251927c7b38e31df1d5287920cef1a)，作者主页/仓库标注 TMLR 2026，匿名可读稿不等于确认最新正式版。已阅读稿件§3.2–3.5、Eq1–10、Alg1、Tables3–5；PDF截图服务验证受阻，以可见正文为证，正式最终版本待确认。本轮实际重查 train.py、custom_loss.py、模型及数据相关入口，未运行。

## 完整学习方式及作者实证
原图双增强，编码器把节点表示用于身份与结构引导的对比。WL树由结构逐层细分，节点树距离用首次分离层对应的深度差定义；结构相似集合S与当前表示相似集合F分别取得。作者将交集与身份作为正关系，异或F△S作为困难负来源，然后采用MoCHi式难负—难负与query—难负插值，额外合成表示。稿件目标按多个正关系逐项平均，Eq9中的负项集中于异或和生成负，不能直接断言其保留全体其余真实异节点分母。作者稿表3 Cora 76.4±1.3、CiteSeer 67.8±1.0、Photo 77.4±3.4；表4不同编码器有不同结果。该稿使用不同于本项目常规设置的模型/评估，不能横向当作本项目增益；模型与选择消融并非单独证实异或有效。真实类数独立性仍须根据源码与最终稿核。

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
