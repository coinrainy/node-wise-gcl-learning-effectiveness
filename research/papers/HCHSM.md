# HCHSM — Hierarchically Contrastive Hard Sample Mining for Graph Self-supervised Pre-training

Wenxuan Tu, Sihang Zhou, Xinwang Liu, Chunpeng Ge, Zhiping Cai, Yue Liu. *IEEE Transactions on Neural Networks and Learning Systems* 35(11), 16748–16761 (November 2024). [DOI](https://doi.org/10.1109/TNNLS.2023.3297607). [作者论文PDF](https://lab-ant.github.io/Papers/2024/Hierarchically_Contrastive_Hard_Sample_Mining_for_Graph_Self-Supervised_Pretraining.pdf)，[作者代码仓库](https://github.com/WxTu/HCHSM)。W005-B R15/R16，2026-11-28。**论文方法框架及公开仓库中主要训练、模型、判别器代码已静态核查；未运行。仓库README称完整代码将后续发布，当前文件不等于完整复现包。**

## 1. 完整学习方式

HCHSM采用多层次互信息判别任务，并逐级筛选困难节点。它不是普通的“给InfoNCE负样本排序”，也不是把同一负样本池简单复制成三个InfoNCE。

输入包含原始属性X、邻接A、一个基于邻接平滑的属性视图feat_L，以及扩散矩阵diff。模型由两个参数独立的GCN分别编码原始属性/邻接和变换属性/扩散图，得到两路节点表示。通过对节点特征行进行随机置换构造corrupted views，再用判别器比较正、负节点表示与图级摘要、局部子图摘要或节点表示之间的互信息得分。

训练包含三个层次：
1. **节点—图级**：所有当前节点参与，比较融合节点表示与两路全局图摘要，使用原始/打乱特征形成正负判别。
2. **节点—子图级**：根据第一层互信息正负分数差，选择一部分较困难节点；再将局部邻接/扩散聚合表示作为比较参照。
3. **节点—节点级**：从第二层选出的困难节点中继续筛选更小的子集，执行更细粒度的节点判别。

作者将三个BCE目标加权联合优化，而不是逐阶段只保留一个目标。其意图是先覆盖全局图关系，再将学习集中到局部和个体层面更难区分的节点。

## 2. 训练动态及公开代码核查

公开仓库主要文件包括 `train.py`、`HCHSM.py`、`discriminator.py`、`readout.py`、`dataset.py` 和 `utils.py`。

- `HCHSM.py`：两路GCN参数独立；最终embed返回两路原图表示之和\(h_1+h_2\)，用于下游分类。
- `discriminator.py`：先融合两路节点表示，分别与两路全局摘要比较；计算负分数与正分数之差，并按top-k选择困难节点。随后执行邻接/扩散局部聚合，再次打分和top-k，得到更小的第二层节点集合。
- `train.py`：每轮根据 `small_ratio = small_ratio_ * (1-epoch/nb_epochs)` 调整选择比例，最小截断为0.1；第二层比例约为其平方。总损失为三个BCE损失的加权和。因而后期不是简单“增加困难负样本”，而是逐步缩小参与后两级任务的节点子集。
- 训练中的节点选择由当前判别器分数重新计算，选择身份可以随模型变化；比例则由预设训练日程控制。这是“当前分数决定选谁、预设日程决定选多少”的组合。

代码中训练循环使用图、特征、平滑特征及其打乱版本；标签用于下游划分/分类器类别数，未进入所读预训练损失。但 `select_DatasSet(labels)` 用标签构造下游分层划分，项目复用时仍须隔离下游划分与预训练数据流程。代码还按连续节点索引区间抽取子图样本，不能默认它等价于均匀随机节点子集。

## 3. 关键任务边界

**HCHSM的负样本不是传统的其他真实节点实例负样本。** 它主要通过行打乱属性生成corrupted graph/node representations，再与全局摘要、子图摘要或节点表示进行正负判别。损失为BCE判别式目标，而非标准节点身份InfoNCE分母。因此：

- 它不作为满足本项目“保留传统真实节点级负样本”的直接合规底座；
- 它是多层次任务协同、困难节点逐级筛选和训练阶段调度的邻近参考；
- 不应把“选择困难节点”误写成“识别并选择困难负节点”，二者选择对象不同；
- 也不应把三个判别层次直接称为三个真实节点负样本集合。

## 4. 对B两个补充专题的价值

- **动态调整**：选择身份每轮依当前互信息分数变化，参与比例按训练进度下降；动态改变的是后两级辅助任务的节点参与范围，而非真实负样本池的身份、数量或权重。
- **任务协同**：全局图、局部子图、节点个体三种比较任务有嵌套样本范围和不同参照对象，三个损失共同更新两路编码器；它提供了“任务间共享表示、逐级聚焦不同难度对象”的完整实例。
- **局限**：其负样本类型与本项目核心节点级实例竞争不同；公开实现与论文/实验协议尚未完成逐项复现核查；不能据此声称对冻结线性分类有可直接迁移的增益。

本轮仅静态核查论文与公开代码，不运行训练、不使用Suitable结果、不正式选题。


## 5. 作者层次任务消融的具体结果（主题四第三轮补核）

正式论文Table IV比较三种配置：
- Algorithm 1：仅节点—图级 \(L_{Graph}\)；
- Algorithm 2：\(L_{Graph}+L_{Subgraph}\)，并启用困难节点选择；
- Algorithm 3：在Algorithm 2上再加入节点—节点级 \(L_{Node}\)。

| 数据集 | Algorithm 1 | Algorithm 2 | Algorithm 3 |
|---|---:|---:|---:|
| Cora | 83.3±0.5 | 83.8±0.8 | 84.0±0.3 |
| CiteSeer | 72.8±0.8 | 73.0±0.6 | 73.5±0.4 |
| PubMed | 78.9±0.7 | 80.0±0.9 | 80.4±0.5 |
| Amazon-Computers | 91.2±0.3 | 92.3±0.3 | 92.6±0.2 |
| Amazon-Photo | 87.1±0.1 | 87.4±0.3 | 87.8±0.1 |
| CoraFull | 54.6±0.8 | 55.6±0.5 | 56.0±0.5 |

作者报告Algorithm 2相对Algorithm 1提高约0.1–1.1个百分点；Algorithm 3相对Algorithm 2再提高约0.2–0.5个百分点。注意Algorithm 1→2同时引入困难样本选择和节点—子图目标，不能将该差值只归因于新增一个loss；Algorithm 2→3才更接近加入节点级判别的边际比较。

作者Table II还比较不同困难节点选择准则：完整HCHSM结合正、负MI agreement score，在PubMed上分别比HCHSM(spos)和HCHSM(sneg)高1.2和1.1个百分点。Fig.4显示选择比例过小会遗漏样本多样性、过大则难以聚焦困难节点；不同数据集的较优比例不同。

**项目边界仍然不变：** 上述结果支持作者的层次判别与困难节点选择配方，但HCHSM负对象主要是特征行打乱形成的corrupted views，损失为BCE而非传统真实节点InfoNCE。它是多粒度任务组织的邻近参考，不是保留传统节点负样本的直接候选。

来源：[作者正式论文PDF](https://lab-ant.github.io/Papers/2024/Hierarchically_Contrastive_Hard_Sample_Mining_for_Graph_Self-Supervised_Pretraining.pdf)，Table II、Table IV、Fig.4。公开代码仍不是完整复现包；本轮未运行。
