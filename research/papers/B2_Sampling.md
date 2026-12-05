# B²-Sampling — Fusing Balanced and Biased Sampling for Graph Contrastive Learning
Mengyue Liu, Yun Lin, Jun Liu, Bohao Liu, Qinghua Zheng, Jin Song Dong. KDD 2023. [DOI 10.1145/3580305.3599262](https://doi.org/10.1145/3580305.3599262)、[KDD论文集摘要](https://www.kdd.org/kdd2023/wp-content/uploads/2023/08/toc.html)、[作者项目主页](https://sites.google.com/view/b2-sampling/home)、[作者会议报告描述](https://www.youtube.com/watch?v=NroowDq7Q5I)。**部分核实：正式摘要、作者补充项目说明及报告描述；全文/核心公式/实际代码未得。** ACM DOI403，作者链接的HeCo代码+数据Drive文件夹跳登录页；未审视频内容，仅可见作者描述；未核实同质GCA改动源码。当前记录仅为部分证据入口，不计为完整精读。

## 作者明确的研究思想与框架边界
既有GCL的启发式正负关系有噪声，巨大负池也有重复。作者在原有GCL模型上迭代组织两种方式：balanced采样从拓扑距离和表示距离获得多样、较具代表性的负节点；biased采样面向容易错误分类的关系，根据作者所称slow learning现象学习并纠正对比伪关系标记。作者主页明确以最短路距离覆盖局部至全局，提供GCA+B2同质图敏感性/收敛结果图和HeCo+B2异构代码入口；后者说明在原HeCo基础上加模块。作者报告适用于节点分类/聚类和图分类。由此确认“覆盖学习对象”和“修订对比关系”是两个相互作用的过程，而非仅基于当前相似度选hard negatives。
尚未取得完整方法/实现，无法确认两个距离如何联合分桶、概率与候选量、biased relation修订模型及阈值、更新频率、具体GCA负分母及正项、最终冻结读出、标签/类数及实际评价协议。不能把文中的labeled pairs误读为真实节点类别监督，也不能认定一定无真实标签。保留GCA/HeCo源架构差异，不依据摘要补写节点框架或作者表格。

## GCL术语边界（2026-11-28补充）

KDD摘要和作者报告将biased sampling描述为学习并纠正高风险negative pairs的labels。这里应按GCL上下文理解为正/负样本对的关系标记，而不是直接使用节点真实类别标签。作者称balanced sampling与biased sampling可以迭代应用；现有摘要/主页尚不足以恢复关系修订如何进入具体InfoNCE分母、是否增加独立损失或如何影响正样本项。

因此当前只确认B²-Sampling在sampling层面组织代表性负样本对，并修订高风险pair关系；不把它描述成负样本之间直接进行对比，也不补写未取得的GCA同质图目标函数。严格预训练标签边界仍待完整GCA实现和公式核实。

## 与相关方法的关系
与PNS的负样本集合多样性、NegAmplify的难度覆盖、AdNGCL的跨训练阶段刷新、E2Neg的代表性节点参与和GRAIL的分簇均衡相关。B²-Sampling的特点是将负样本代表性与高风险pair关系修订放入迭代过程；但现有摘要和主页材料不足以确认关系修订如何进入具体损失及候选集合。已有同预算负样本集合对照只约束本项目中复杂选择算子的额外价值，不直接反驳作者方法。它也可与其他基于不确定性调整节点关系的方法比较，但不能据此声称两者训练机制相同。

## 补充证据与实现边界
定位到[作者高校个人主页PDF入口](https://linyun.info/publications/kdd23a.pdf)，主页确列论文，但当前PDF连接超时；ACM DOI及PDF仍403；DDST入口超时。进一步打开[作者B²-Sampling项目主页](https://sites.google.com/view/b2-sampling/home)：主页明确说明最短路径距离用于采样不同距离的负样本，覆盖从局部到全局的拓扑多样性；同时展示GCA+B²同质图敏感性/收敛分析。主页可见的代码入口仍是HeCo+B²-Sampling，并明确说明该代码是在官方HeCo代码上添加B²模块；未提供可验证的GCA+B²完整实现。因此可以确认作者在GCA同质图上做过实验性展示，但不能据此恢复同质节点级GCA实现细节或推断HeCo代码中的模块与GCA损失完全相同。保持biased sampling更新规则、核心公式、GCA实现、标签/类别数边界及最终冻结读出未核。未用HeCo异构任务推断GCA同质节点负目标。

## 2026-12-05 — anchor覆盖与负样本pair角色补充核查

### 新增可核实的作者证据

作者项目主页明确说明：B²-Sampling是对已有GCL方法的插件式扩展；其HeCo+B²代码是在官方HeCo代码上添加BBSampling模块，作者主页还展示了GCA+B²在同质图上的敏感性/收敛实验。但主页没有提供可核验的GCA+B²代码。HeCo+B²代码链接指向Google Drive共享文件夹，本次核查无法取得文件；作者高校主页PDF、ACM全文入口也未能取得可读全文。因此，以下严格区分HeCo基础实现和B²-Sampling实际实现。

### HeCo基础实现中的角色（已静态核查，不等于B²代码）

官方HeCo固定版本的 `code/module/contrast.py` 对目标类型的全部节点构造跨视图相似矩阵。矩阵每一行都参与正样本集合概率的归一化和损失平均，因此HeCo基础方法中全部目标节点均承担anchor角色；每个anchor的正样本由 `pos` 矩阵指定，其他目标节点进入其候选比较范围。

官方作者仓库：
- [HeCo训练入口](https://github.com/liun-online/HeCo/blob/main/code/main.py)
- [HeCo对比目标](https://github.com/liun-online/HeCo/blob/20e8ca2042838877b2c815279920218b6bbea1db/code/module/contrast.py)

B²作者主页说明其HeCo版本在基础代码上添加BBSampling模块，这使“保留HeCo原有目标节点anchor覆盖、改变负pair参与”成为合理的工作性理解；但由于B²实际代码不可访问，**尚不能确认每个anchor行是否始终保留、负pair如何筛选/修正、被修正的pair是否进入正项或仅退出负项**。不得将HeCo基础代码直接当作B²实现证据。

### 对B²角色组织的当前结论

目前可确认的采样单位是anchor—candidate负样本对，而不是已经确认的一组全局共享代表节点ID。balanced sampling根据拓扑距离与表示距离选择具有代表性的负pair；biased sampling根据slow-learning信号修订难以学习的pair关系。由于论文全文、算法公式和B²代码均未取得，尚不能判断pair选择是在每个anchor内部独立完成，还是在全图pair集合上统一组织；也不能确认是否有部分anchor没有负pair、是否使用统一共享候选池。

因此：
- 可以把B²作为“全体anchor可能保留、负pair按关系与覆盖进行调整”的重要近邻；
- 不能把它描述成“所有anchor共享同一组代表性真实节点负样本”；
- 不能据此声称该角色组织已被B²完整覆盖，也不能声称它未被覆盖。

本次核查只补充了作者主页、HeCo基础代码和证据边界，没有补造B²算法细节，也没有运行代码。
