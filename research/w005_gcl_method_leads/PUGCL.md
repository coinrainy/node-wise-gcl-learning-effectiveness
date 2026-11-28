# PUGCL — Pairwise Uncertainty-Based Graph Contrastive Learning（线索）

IEEE Transactions on Computational Social Systems 2026, [DOI](https://doi.org/10.1109/TCSS.2026.3713233)。**正式题录及摘要级证据，全文/公式/官方实现未取得。** 目前只保留研究线索，不计完整机制已核。
摘要称以每个anchor为中心，根据相似度分布构造affinity与estrangement两类样本，并用pairwise uncertainty estimator评估节点对关系不确定性，进而改善节点对比学习。不能推断其估计器是否直接识别假负、是否改变正负角色、只对负样本降权或采用额外正目标；也不能把pairwise uncertainty与AUGCL的anchor-dependent affinity uncertainty视为同一算法。真实标签/类别数、实际负池、训练反馈、读出和结果协议均未知。
后续应优先取得正式全文及作者实现，核其pairwise估计对象、监督来源与不确定性进入损失的精确位置，再与AUGCL、Node Similarity、ProGCL、AD-RGCL比较。未训练。
