# B²-Sampling — Fusing Balanced and Biased Sampling for Graph Contrastive Learning
Mengyue Liu, Yun Lin, Jun Liu, Bohao Liu, Qinghua Zheng, Jin Song Dong. KDD 2023. [DOI 10.1145/3580305.3599262](https://doi.org/10.1145/3580305.3599262)、[KDD论文集摘要](https://www.kdd.org/kdd2023/wp-content/uploads/2023/08/toc.html)、[作者项目主页](https://sites.google.com/view/b2-sampling/home)、[作者会议报告描述](https://www.youtube.com/watch?v=NroowDq7Q5I)。**部分核实：正式摘要、作者补充项目说明及报告描述；全文/核心公式/实际代码未得。** ACM DOI403，作者链接的HeCo代码+数据Drive文件夹跳登录页；未审视频内容，仅可见作者描述；未核实同质GCA改动源码。B-R6更新旧摘要记录。作为重要比较的部分证据入口，不计为完整精读。

## 作者明确的研究思想与框架边界
既有GCL的启发式正负关系有噪声，巨大负池也有重复。作者在原有GCL模型上迭代组织两种方式：balanced采样从拓扑距离和表示距离获得多样、较具代表性的负节点；biased采样面向容易错误分类的关系，根据作者所称slow learning现象学习并纠正对比伪关系标记。作者主页明确以最短路距离覆盖局部至全局，提供GCA+B2同质图敏感性/收敛结果图和HeCo+B2异构代码入口；后者说明在原HeCo基础上加模块。作者报告适用于节点分类/聚类和图分类。由此确认“覆盖学习对象”和“修订对比关系”是两个相互作用的过程，而非仅基于当前相似度选hard negatives。
尚未取得完整方法/实现，无法确认两个距离如何联合分桶、概率与候选量、biased relation修订模型及阈值、更新频率、具体GCA负分母及正项、最终冻结读出、标签/类数及实际评价协议。不能把文中的labeled pairs误读为真实节点类别监督，也不能认定一定无真实标签。保留GCA/HeCo源架构差异，不依据摘要补写节点框架或作者表格。

## GCL术语边界（2026-11-28补充）

KDD摘要和作者报告将biased sampling描述为学习并纠正高风险negative pairs的labels。这里应按GCL上下文理解为正/负样本对的关系标记，而不是直接使用节点真实类别标签。作者称balanced sampling与biased sampling可以迭代应用；现有摘要/主页尚不足以恢复关系修订如何进入具体InfoNCE分母、是否增加独立损失或如何影响正样本项。

因此当前只确认B²-Sampling在sampling层面组织代表性负样本对，并修订高风险pair关系；不把它描述成负样本之间直接进行对比，也不补写未取得的GCA同质图目标函数。严格预训练标签边界仍待完整GCA实现和公式核实。

## 与本阶段研究的关系
与PNS负间集合多样性、NegAmplify难度覆盖、AdNGCL时间刷新、E2Neg代表性实际节点参加、GRAIL分簇均衡均有直接联系，但这里还将负对的代表性与错误关系纠正迭代结合。值得在取得全文后研究覆盖方式是否真正改变判别职责及反馈而非仅组合两个采样器；现有W001同预算质量/简单多样性/facility反例要求同条件比较，不直接反驳作者框架。与R4不确定关系利用自然关联，不当作新颖性证明，也不因访问受限而关闭方向。

## B10-H2 访问补核
定位到[作者高校个人主页PDF入口](https://linyun.info/publications/kdd23a.pdf)，主页确列论文，但当前PDF连接超时；ACM DOI及PDF仍403；DDST入口超时。进一步打开[作者B²-Sampling项目主页](https://sites.google.com/view/b2-sampling/home)：主页明确说明最短路径距离用于采样不同距离的负样本，覆盖从局部到全局的拓扑多样性；同时展示GCA+B²同质图敏感性/收敛分析。主页可见的代码入口仍是HeCo+B²-Sampling，并明确说明该代码是在官方HeCo代码上添加B²模块；未提供可验证的GCA+B²完整实现。因此可以确认作者在GCA同质图上做过实验性展示，但不能据此恢复同质节点级GCA实现细节或推断HeCo代码中的模块与GCA损失完全相同。保持biased sampling更新规则、核心公式、GCA实现、标签/类别数边界及最终冻结读出未核。未用HeCo异构任务推断GCA同质节点负目标。