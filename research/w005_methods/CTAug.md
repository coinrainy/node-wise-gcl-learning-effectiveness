# CTAug — Graph Contrastive Learning with Cohesive Subgraph Awareness

WWW 2024, DOI [10.1145/3589334.3645470](https://doi.org/10.1145/3589334.3645470). [作者稿 v2 HTML](https://arxiv.org/html/2401.17580v2)，[固定公开代码00c5fe1](https://github.com/wuyucheng2002/CTAug/tree/00c5fe11a4b2e370587a54afdc2fa443c89ab145)。W005-E R12。**原文核心和作者节点实验、固定节点路径主代码已核；原文PDF访问受限，依据HTML；未运行，未逐项审计图级实验或对应作者运行版本。**

## 完整学习组织
作者主要研究图级GCL中的凝聚子图结构保留，同时验证在普通属性图节点级GCL中的适用性。k-core要求子图节点度至少k；k-truss要求子图边参与至少k−2个三角形。由原图最高阶及其邻近层次的凝聚子图统计节点/边的参与程度，形成固定结构重要性。它们可以嵌套、重叠，不是互斥的语义类别。原文§3.1 Eq3–8在原始增强策略基础上按凝聚程度降低删除概率（节点分数由参与高阶结构次数归一，边由两端分数形成），另有扩散增强和结构标识的编码器。图级路径与节点级插件需分别判断。
节点路径继承GRACE/GCA：两次删边及属性mask，共享GCN和投影，双向同节点跨视图正，其他真实节点在同视图和跨视图下作为负样本；没有新增子图实例对比目标、成员关系判别或群体竞争目标。结构先验改变观察，普通实例目标直接训练节点编码器。最终取原图未投影节点表示；可选不同凝聚类型分别训练再拼接，并非一个联合群体损失。

## 固定节点实现的实际行为
[CTAug_node.py](https://github.com/wuyucheng2002/CTAug/blob/00c5fe11a4b2e370587a54afdc2fa443c89ab145/CTAug/methods/node_cls/CTAug_node.py)、[utils_ctaug.py](https://github.com/wuyucheng2002/CTAug/blob/00c5fe11a4b2e370587a54afdc2fa443c89ab145/CTAug/methods/node_cls/utils_ctaug.py)、[pGRACE/model.py](https://github.com/wuyucheng2002/CTAug/blob/00c5fe11a4b2e370587a54afdc2fa443c89ab145/CTAug/methods/node_cls/pGRACE/model.py)、[pGRACE/eval.py](https://github.com/wuyucheng2002/CTAug/blob/00c5fe11a4b2e370587a54afdc2fa443c89ab145/CTAug/methods/node_cls/pGRACE/eval.py)：
- get_core_weights由边表建无向NX图，最高core及下降2级的三层累计每次1/3，core下限0；truss从core_order+1向下寻非空最高truss，再取三层，最低2。未出现在边表的孤立节点得分0。返回1−factor*计数，边两端均值乘原有drop_weights。
- 重要实现差别：只要method包含GRACE，drop_scheme即设uniform；drop_edge的uniform分支直接调用dropout_adj，不读取传入的凝聚权重。故该公开路径虽然预计算凝聚权重，实际均匀删边概率不会由它改变。GCA的degree/pr/evc路径才使用加权drop_edge_weighted（threshold .7）。不能将作者Table4的全部改进归于该GRACE公开路径的凝聚保留；未确认作者运行版本/参数。
- feature=one时id_dim=0，仅原属性；feature=sub读取离线结构计数identifiers，沿节点轴L2归一后与原属性拼接；Encoder_OGSN在后续层重新注入输入标识。特征也可能参与mask，不保证全部始终保留。args.core=both且method含AUG时两套完全独立模型与优化器，分别用core/truss，最终原图表示拼接；无联合梯度或显式跨模型比较。默认配置按数据集读取；如Coauthor-CS 256维、1500epoch。
- GRACE semi_loss保留同/跨视图真实异节点全分母（扣同侧自身），双向平均；Physics按anchor行分块，候选仍全节点。预训练未见真标签/类数输入；原图eval，log_regression detach。预载10/10/80划分，5个线性评估按val选分类器，但外层每50epoch以其平均test选best_acc，另按均值选择best epoch；不满足严格test隔离。5次模型训练是同一随机流的重复而非已核独立seed方案。公开CTAug_node.py的args.dataset_file is None分支只有注释，静态看存在空分支语法风险；未执行确认或修改。

## 作者证据及价值
作者v2 Table4 CS/Physics/Computers: GRACE 92.83/95.56/86.96，CTAug-GRACE 92.96/95.68/87.59，GCA92.89/95.55/87.48，CTAug-GCA92.98/95.61/88.30。作者解释凝聚结构为子图级属性，节点分类收益小于图分类；不直接与本项目历史配方比较。相较PASCAL的多motif编码及FOSSIL的集合比较，CTAug结构群体只作为观察/编码先验，不是实际对比对象。保留对结构先验如何服务完整GCL的证据，不建议以增强或传播为默认创新，不以修复代码作为贡献。
