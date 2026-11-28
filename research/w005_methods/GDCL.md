# GDCL：Graph Debiased Contrastive Learning with Joint Representation Clustering
## 来源与证据
IJCAI 2021，[正式全文](https://www.ijcai.org/proceedings/2021/0473.pdf) §3.2–3.3 Eq1–8、Algorithm1、§4 Table3；本轮新纳入，正式原文及页图、[官方仓库](https://github.com/hzhao98/GDCL) train.py 静态核查（blob 45ff18d48c8eb0b2b94cbcc743a51957fdfcdeef）。不运行，不确认公开脚本与论文实验完全对应。
## 完整学习框架（论文）
原图及随机特征掩蔽的视图通过共享 GCN gθ。anchor 和同身份增强表示形成正对，其他节点是真实负候选，随机采样 M 个。作者引入可学习聚类层，从当前原图 H 产生 Student-t 软分配 Q，Eq4 以 q²/簇质量做 sharpening 和频率校正后归一化目标 P；KL(P||Q) 训练聚类及编码器，P 每 T 次更新，不是每次随梯度变化。使用 argmax 伪标签更新候选集合，只从不同伪簇的实际节点随机采负。联合实例对比 L_cl+αL_clus，编码器与簇中心优化，形成“表示学习→聚类→负关系→表示”的反馈；聚类也作为下游结果。论文 §4.2 用 DGI 协议评估节点分类，另有聚类/图分类，作者表格并非本项目结果。
## 公开代码：与论文和项目条件的重要差异
train.py 210–248：实际加载预训练 MVGRL 参数，训练用 gcn2 对扩散矩阵的原/掩蔽特征编码，聚类 t-distribution 的 alpha=0.0001；原图 gcn1 不在这条 forward 中，最终 embed 输出两路之和 detach。预训练 checkpoint 来源和训练过程未认证。train.py 260–490：n_clusters Cora 设7、PubMed设3（真实类别数）；标签计算 cluster_acc、NMI、ARI，按全体真实标签聚类准确率最高保存 checkpoint，acc<0.688 则停止（不是无标签选择）。最后分类读该 checkpoint；每个线性 probe 在 test 上每 epoch 评估并取最大。故此公开路径不满足本项目真实类别数、无标签 checkpoint 和测试隔离约束。
实现还为每簇构造共享的异簇随机负集合（固定1000个）；同时有同簇正样本求和意图，但 class_sam_pos.append(class_neg[pos_sam_id]) 使用之前的负列表而非 class_pos，且 pos/neg 温度不一致；不能认定实际正对正确实现。论文 Eq1 单身份正，不宜直接等同代码的多正分子。features_mask=features 原地掩蔽的别名也需留意，未运行确认影响。上述问题作为源码风险，不从中推断论文一定使用相同流程或数值造假。
## 作者证据
论文 Table3：Cora w/o PL / w/o Lclus / full 为86.5/87.0/87.8，CiteSeer 73.3/73.8/74.5，PubMed 80.0/80.6/81.0（%）。说明作者报告负筛选和联合目标均有作用；不是在本项目协议的独立因果证据，不用于跨论文排名。
## 关联与可迁移价值
对比 FD4GCL 双条件重分类：GDCL 按全局伪簇屏蔽一批负关系、保留其他真实节点负；对比 DGCL-PU 软倾向赋权，GDCL 以硬排除配合聚类反馈；对比 IFL 在线逐对关系匹配，不依赖完整簇分配。重要价值是学习关系和表示的相互影响，不能直接使用该公开实现作为合规底座，也不因其标签问题否定所有聚类式负关系组织。若后续研究确需此思想，应重新定义无真实类别数与无标签训练/验证规则。
