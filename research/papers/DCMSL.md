# DCMSL — Dual influenced community strength-boosted multi-scale graph contrastive learning
Han Chen, Yuhua Li, Philip S. Yu, Yixiong Zou, Ruixuan Li. Knowledge-Based Systems 304 (2024) 112472, DOI [10.1016/j.knosys.2024.112472](https://doi.org/10.1016/j.knosys.2024.112472). 2026-11-28。**部分已核（正式出版预览和作者主训练、增强、节点/社区损失、线性评价核心代码已核；原文全文/数值消融未取得）**。官方[固定a8d7a1e6](https://github.com/HanChen-HUST/DCMSL/tree/a8d7a1e62c9dfd29b056a31b1a725f5e23359164)。复用旧及。未找到旧独立主文档，新建此唯一资产，不重复存历史报告。

## 作者问题与代码的完整学习流程
出版预览强调社区、节点重要性的共同作用及节点/社区多尺度学习，延续CSGCL的社区先验与GCA式增强/节点对比。正式页面完整方法与表格403，以下计算来自固定公开实现，而不是假称原文逐式核实。
- [train.py](https://github.com/HanChen-HUST/DCMSL/blob/a8d7a1e62c9dfd29b056a31b1a725f5e23359164/train.py)：原图转无向NX，Leiden固定社区com，无真实类别数；读取预存pagerank/hub JSON，dynamic_community_strength生成节点cruciality；NCED与NCNAM分别构造两增强（边和属性列）。共享多层GCN（默认2层）输出H，双向共享ELU MLP投影为Z。训练Adam，固定com、delta、gamma，每轮联合loss，不依赖在线聚类/EMA。
- [src/model.py](https://github.com/HanChen-HUST/DCMSL/blob/a8d7a1e62c9dfd29b056a31b1a725f5e23359164/src/model.py)实际community_contrastive：w_ij=1若同社区，否则delta。对所有同视图和跨视图指数余弦分数乘w（温度tau），正跨视图身份权1、同侧自己扣除，保留其余真实节点负。delta>1等价于只对异社区候选logit加log(delta)（若未除温度的原相似度单位则tau log(delta)），不是硬间隔损失、不是删除同组负。即使delta=1仍有普通节点对比。
- 同一Z按com scatter_add/count形成每个社区均值c，未detach（可微）。以同社区跨视图为正，其他真实社区在同/跨视图为负、扣同侧自身，普通双向社区InfoNCE；L=L_node+gamma L_com。单成员收到社区均值路径的1/|C|梯度，多个成员共同影响c，同组成员间的社区梯度相同（对Z），叠加各自不同的节点梯度，再经共享投影/GCN传播。不是要求所有成员直接向社区中心匹配。
- 例：A/B属于G1，C/D属于G2，A身份任务仍与C/D竞争，异组C/D指数分数乘delta；同时c_G1与另一视图c_G1对齐、与c_G2竞争。com同时组织节点负向要求和社区学习对象。任务联系来自同一固定分组和共享Z，而非社区目标更新节点权重；社区与节点梯度仍可能冲突，真实社区不必等于类。
- [src/eval.py](https://github.com/HanChen-HUST/DCMSL/blob/a8d7a1e62c9dfd29b056a31b1a725f5e23359164/src/eval.py)：原图encoder H.detach，线性LogReg，社区表示/投影不进入读出；label和num_classes用于评价。WikiCS公开split，其他随机1:1:8，随机分支忽略preload_split；验证严格提升选分类器epoch，但test()返回test acc，use_nni把该值上报为中间/最终优化指标，存在明确测试参与超参选择风险，若使用该模式不合规；不推断论文全部表格一定由此产生。

## 增强实现限制
[src/functional.py](https://github.com/HanChen-HUST/DCMSL/blob/a8d7a1e62c9dfd29b056a31b1a725f5e23359164/src/functional.py)：dynamic_community_strength代码试图计算alpha*conductance+beta*1e4*平均pagerank，再乘node hub_score。但枚举communities时把社区序号append到community_dict[key]而非全部真实成员，实际conductance/PageRank计算可能仅针对序号对应节点；后续node membership又用原tuple。get_edge_weight传入的是com[u],com[v]，内部索引nc时使用社区号而非u,v，不能宣称实现了预期每节点重要性；跨组负号表达式也非对称。NCNAM按abs(X)^T nc做log和反向归一概率，整属性列mask；NCED依edge_weight/mean采样。未运行，不能从静态问题断言实际发表实验错误，JSON来源/其他版本未完整核验。核心节点/社区loss路径清晰，增强原文和代码精确等价性待核。预训练核心不读真类数，传统真实负保留；若未来选择该方法需先确定无标签输入、核预存JSON、纠正选参协议。
## 证据及可发展思想
出版预览称七数据集三任务有积极结果，未取得具体作者表/消融数值，故不填数字；不把整体收益归于社区辅助或delta一项。旧报告已有Leiden、节点/社区并行、真实负的证据，补充核查固定代码的精确任务耦合、梯度路径、实际评价与增强索引边界；不是新发现多尺度对比。
可继承：同一群体关系进入节点竞争与群体任务，同一共享表示接受两者；不同于CSGCL候选全局偏置、gCooL节点-社区、STAR集合读出。相比历史既有辅助目标对照成员辅助及自身属性强替代，关注共同任务是否实质改变节点学习，而非仅加均值/额外头；简单组间负权和普通社区NCE是成熟比较资产。全图真实负及群体间关系协同有研究空间，不将已有机制等同新贡献，也不因其已有否定宽泛方向。未新训练。

## 证据补正及跨分支归属（2026-11-28）
重新读取群体学习相关研究最新[DCMSL文档](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/papers/DCMSL.md)（blob 2fbd6b86），确认并行期间出现同论文重复主文档。本F原文档为已存在的历史主记录，保留其固定证据，不再另建副本；建议以F既有主文档及E新增证据合并为一个共享入口，最终归属由总协调处理（不直接删除/覆盖E文件）。
本次核查直接读取固定a8d7a1e6的[param/amazon_photo.json](https://github.com/HanChen-HUST/DCMSL/blob/a8d7a1e62c9dfd29b056a31b1a725f5e23359164/param/amazon_photo.json)、[Computers](https://github.com/HanChen-HUST/DCMSL/blob/a8d7a1e62c9dfd29b056a31b1a725f5e23359164/param/amazon_computers.json)、[Coauthor-CS](https://github.com/HanChen-HUST/DCMSL/blob/a8d7a1e62c9dfd29b056a31b1a725f5e23359164/param/coauthor_cs.json)、[WikiCS](https://github.com/HanChen-HUST/DCMSL/blob/a8d7a1e62c9dfd29b056a31b1a725f5e23359164/param/wikics.json)，实际delta依次0.5/0.3/0.1/0.1，gamma1.5/1.5/1.1/1.1，均非默认delta=1.5。**修正对用户示例中的“异社区负权更大”**：该方向仅在delta>1成立；公开四配方均减弱异社区节点的指数分数，相对提高同组候选的分母质量，仍保留所有真实异节点负。以固定logit的异组负质量D、其他有效质量B（含正）为例，实际异组份额delta D/(B+delta D)随delta增加；不能由静态比值直接推出整体训练效果。主文档正文原有delta>1条件正确，但历史关联报告示例需读此补正。不能据此声称论文表格使用默认delta、证明实际收益或否定方法；真正可继承的是固定群体关系同时进入两个学习任务，以及可微共享池化。原文全文仍待核。
