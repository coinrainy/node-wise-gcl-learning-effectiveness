# HNGCL — Adversarial Hard Negative Generation for Complementary Graph Contrastive Learning
SDM 2023，pp.163–171，DOI 10.1137/1.9781611977653.ch19。状态：正式题录与摘要、作者核心代码的候选生成/损失/更新/线性读出静态核查；正式论文PDF403，作者原始结果及消融未核全。2026-11-28 B-R3新增。
来源：[正式SIAM页](https://epubs.siam.org/doi/10.1137/1.9781611977653.ch19)、[作者Microsoft Research摘要](https://www.microsoft.com/en-us/research/publication/adversarial-hard-negative-generation-for-complementary-graph-contrastive-learning/)、[正式页指向的作者仓库](https://github.com/sktsherlock/HNGCL-V1/tree/f335acbb165be624dcdc2cb15fdafc14e3aeebe7)。main_0.py blob 89c40ab2f0e20d894e2eb34c235c2e1be19ad5bf、pHNGCL/model.py bd1701c1265fb453c8b8f7bb3cb4da9d0899949d、utils.py 3e44e43ede46156cadad5fea45a84a71573afd51、eval.py 0f26511c67d5814f8d139dfb6d0c025c320376cb。已实际读取，不声称运行。某公开清单误链接arXiv:2304.04779，实为GraphMAE2，不是HNGCL，不能据此引用。

## 论文已确认的思想
通过原始拓扑和属性kNN图互补观察学习节点表示；另设ADNet通过对抗学习主动构造困难负对象。真实节点分类是作者任务。只确认正式摘要所述总体组织，以下细节以作者代码为准，不能当论文公式/消融结论。

## 代码完整学习方式（main_0.py的hard路径，条件进入）
输入原图A和属性X；utils以归一X的余弦排序取k近邻构造属性图（跳过排名第一项，不额外保证自身/对称化）；对两图按GCA式权重删边及掩特征，经同一HNGCL GCN编码器得到Z1,Z2，经ELU两层投影。ADNet另有GCN，输出N×M系数矩阵C；Generate_hard执行G=C^T Z1（M×d），是基于所有实际节点的**共享生成负库**，不是为每个anchor单独生成，也未softmax归一系数/约束为凸组合。共享生成库经同一投影形成候选key。身份正仍为跨视图同ID，其余真实节点跨视图负保留；semi=='False'字符串路径还保留同视图异节点，默认loss_neg中semi布尔False走仅跨视图版本。每方向分母为原真实候选指数和+weight×生成负指数和，双向平均，最终原图encoder输出。
训练组织：train_hard先冻结编码器/判别器，ADNet最小化随机真实向量与生成向量的判别输出MSE；再冻结ADNet训练判别器以最小化1-MSE（输出sigmoid），使两者输出分离；随后固定编码器/判别器，令ADNet最小化负的loss_neg以制造高竞争分数。最后阶段代码对真实性MSE的联合约束被注释；不能称每步同时保证真实和难。train阶段固定ADNet参数、更新主编码器/投影以最小化loss_neg；但G=C^T Z1依赖在线Z1且未detach，因此生成负项还经Z1更新原编码器，不是独立固定记忆库。按hard/normal分支前stop轮更新生成器（可warmup），之后生成器固定但G仍随Z1变化。参数hard/warmup声明str而条件比较True布尔值，命令行/配置实际类型需核实，不能说README默认一定跑hard路径；uniform分支特征x1/x2赋值也存在未核运行边界。真实语义差异不由判别器MSE或最大化loss保证。

## 作者证据与适配边界
正式摘要报告多个节点分类结果优于基线；未取得全文表格和消融，不补报数字或称生成器独立有效。真实标签、类数未进入所读hard预训练损失；eval将Z.detach训练线性LogReg，验证选分类器、返回对应test。main_0.py定期用返回test accuracy追踪best并可触发停止；rand:0.1分支重新划分而不使用传入split。必须重设锁定验证/测试协议。实际训练所有入口及默认hard配置未运行认证。不能把固定代码性能当论文复现。

## 可发展资产
与ProGCL的有限候选软混合不同，HNGCL构造共享且可学习的负对象并交替优化；与NML-GCL学习每个anchor负度量也不同，直接改变被比较的表示。它仍以实际真实负对比为基础；生成负会改变竞争质量，可能只是增加排斥强度、造成重复或接近错误语义。原文/代码不足以证明分类收益及额外机制贡献。后续若用户有兴趣，可在成熟完整GCL内比较原真实负、等数量额外真实负/简单组合及可学习对象，不默认继续对抗生成或堆复杂模型。图级ANGCL/反事实工作仅作邻近资产，不当节点级结果。