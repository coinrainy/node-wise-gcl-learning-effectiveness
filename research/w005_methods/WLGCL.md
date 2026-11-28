# WLGCL — Graph Contrastive Learning with Weisfeiler-Lehman Guided Contrastive Sampling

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
