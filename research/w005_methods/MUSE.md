# MUSE — Multi-View Contrastive Learning for Heterophilic Graphs

Mengyi Yuan, Minjie Chen, Xiang Li. CIKM 2023 pp.3094–3103，[DOI](https://doi.org/10.1145/3583780.3614985)；正式题名含“via Information Reconstruction”，见[DBLP](https://dblp.org/rec/conf/cikm/YuanCL23)。本轮实核为[作者预印本 arXiv:2307.16026v1](https://arxiv.org/pdf/2307.16026)（2023-07-29），正式ACM全文访问受限。**预印本核心学习方式已核，正式版差异和源码未核。** 原文§4–5、Eq3–18、Table2、Fig2/3，截图索引2–7。[匿名代码入口](https://anonymous.4open.science/r/MUSE-BD4B)不可访问，不宣称作者未发布代码或已复现。W005-E14-M1：覆盖审查发现的实际遗漏，是FOSSIL特征/结构分离及融合控制器的直接相关先例和作者比较对象；主要服务F专题，同时作为成员集合任务之外的表示学习对照。不是群体级对比论文。

## 完整学习组织（以下以v1为准）
语义视图使用同一GNN f(X,I)，只学习节点自身属性；全图共享随机列mask得到f(X~,I)。结构（作者称contextual）视图f(X,A)，固定X、随机边mask得到f(X,A~)，与属性视图共享encoder参数；两层GCN及两层MLP投影。
- L_s、L_c分别对自身属性表示及邻域结构表示做同一节点跨观察正样本对及同视图/跨视图其他真实节点负样本（Eq6/7/10）。第三项在H_f=H_s+λ_i H_c上比较原始及扰动组合的同身份，沿用节点对比；L_contrast=L_s+β1 L_c+β2 L_f（Eq11–13）。不同于只训练分支再直接拼接，最终融合表示也承担对比学习。实际两个空间未必解耦、不能称节点属性与邻居语义天然独立。原文Eq12使用同一λ符号融合原始与扰动表示，扰动侧实际控制器计算/复用方式未核。
- 融合控制器用两个一层MLP分别映射自身、邻域表示（作者称滤噪），再结合原图度用两层MLP生成节点系数λ_i（Eq14–16）。目标为Σ_i λ_i cos(h_i^s,h_i^c)+α1||λ||_2+α2|mean(λ)−ε|（Eq17）。高相似通常倾向低λ，图级均值/范数限制整体使用及个体差异。注意Eq16正文不明确输出激活/范围，不能直接假定λ∈[0,1]；相似度和度也不等于真实语义关系。该目标仅作用控制器，不直接优化表示间低余弦。
- 交替更新（§4.4.2）：固定控制器，以三项对比更新encoder及projector；固定encoder/projector，由L_φ更新controller。初次λ来自随机初始化控制器，随后交替。参数固定不必等价输入梯度截断，实际detach/执行次数、两观察系数计算方式待源码。最终H_f为冻结表示做线性探针；预训练未见真实标签或类数作为目标输入，聚类评价K-means才取真实类别数。作者同配引文图20/class train、500val/1000test，异配48/32/20，报告10 splits（同配固定公开划分与10 splits表述存在边界），独立预训练seed及严格验证选择未证。
- FOSSIL实际相似点：共享权的自身/邻域编码、节点融合系数及分离训练；但GAT生成观察、结构成员采样及OT子图任务由FOSSIL引入，MUSE三项始终是节点实例对比。FOSSIL R2实际detach两步、没有单独投影、直接用融合H做真实节点NCE及子图OT。不能把FOSSIL融合控制器当全新的群体机制，也不能将两作者完整方法性能差直接归因集合任务。

## 作者实验
v1 Table2 ACC% Cora/CiteSeer/PubMed：MUSE82.24/71.14/82.90，GRACE80.08/71.41/80.15，DSSL83.06/73.51/82.98。MUSE相对GRACE非全面优势，在这三个同配图也未超过DSSL。作者主要研究异配，不将异配优越性外推普通同配图；GRACE数值由另一工作报告，非同实现严格控制。Fig3四图（含Cora）删除任一表示/融合对比均下降，Cora去自身属性目标下降最明显；固定λ=1较完整略低，图中未列精确值不抄估计数值。支持作者配方中学习职责/读出作用，不证明每个成员集合的结构语义。
FOSSIL Table2在其不同统一协议下报告MUSE Cora62.52/CiteSeer58.05/PubMed79.08/CS54.32，FOSSIL80.02/68.24/79.76/94.49；前者是FOSSIL作者比较的MUSE结果，非MUSE原始Table2。FOSSIL Table3未提供同架构仅节点NCE对照，不能把与MUSE差距当作子图目标独立增益；CiteSeer、CS作者简单pooling+node配置还有优于完整FGWD+node的反例。见[FOSSIL](FOSSIL.md)。不预设MUSE为新底座、不恢复传播/增强主方向、不开展实验。可保留**学习最终使用的融合表示、个体和邻域信息的独立/共同职责**作为后续机制证据。
