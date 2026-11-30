# W005阶段1：DCLN、GGD及DGI/MVGRL前序关系与学习机制核查（R3-6 R10）

> 日期：2026-11-30。范围：核对DCLN（P140）、GGD（P092）及其与DGI、MVGRL的实际机制关系；同时校正R3-6 R9中的论文编号错误。仅复用B/E/F已有单篇资产，并定向核对DCLN作者代码、GGD正式论文和作者代码。没有扩大原始论文池，没有使用W001–W004或Suitable项目实验，没有提出项目方法或实验方案。

## 1. 先校正论文身份与交接编号

R3-6 R9末尾将“P085 DCLN”列为下一项，这是编号错误。202篇论文身份台账显示：

- P085：When decoupled GCN meets group discrimination: A special graph contrastive learning framework，即DGD；
- P092：Rethinking and Scaling Up Graph Contrastive Learning: An Extremely Efficient Approach with Group Discrimination，即GGD；
- P140：Dual Contrastive Learning Network for Graph Clustering，即DCLN。

本轮按论文身份和已有单篇资产核查P140 DCLN与P092 GGD。P085 DGD不与DCLN混淆；它在E14-M2中已有部分核查，作者明确将其定位为GGD范式的后续发展。后续台账和交接均使用正确编号。

## 2. DGI与MVGRL：共同的corruption方式，不同的比较组织

### 2.1 DGI

DGI在单图节点任务中用GNN得到原图节点表示，并通过mean readout形成全图摘要。正向比较是原图节点表示与原图摘要；负向比较是将节点特征行打乱、重新经过编码器得到的腐化节点表示与原图摘要。其判别器采用双线性打分和BCE/JSD形式。

因此，DGI的负对象不是原图中其他真实节点的干净表示，而是特征行打乱后形成的节点表示。它的核心比较单位是节点表示与全图摘要，不是节点—节点身份InfoNCE。

### 2.2 MVGRL

MVGRL在原始图视图之外增加PPR或heat diffusion视图，分别编码两种图观察，并进行对称的跨视图local-global比较：一个视图的节点表示与另一个视图的全图摘要比较，反方向再执行一次。单图节点任务同样通过特征行打乱构造corruption negatives。

因此，MVGRL不是简单把DGI重复两次；它改变了图观察来源和节点—全图摘要的配对方式。其最终节点表示还融合两个视图的节点表示。

### 2.3 两者的共同点和区别

| 方法 | 节点表示来源 | 正向比较 | 负向对象 | 主要目标 |
|---|---|---|---|---|
| DGI | 单一原图视图 | 原图节点—同视图全图摘要 | 特征行打乱后的节点表示 | 节点—全图摘要判别 |
| MVGRL | 原图与扩散图两个视图 | 跨视图节点—全图摘要，双向 | 两视图对应的腐化节点表示 | 跨视图local-global判别 |

两者都使用corruption negatives，但不能因此认为其视图和比较任务完全相同。

## 3. GGD：把原图/腐化来源判别直接组织为两组样本分类

### 3.1 作者的问题解释与方法变化

GGD（NeurIPS 2022）明确将DGI和MVGRL作为分析对象。作者认为两者的summary向量经过sigmoid后在Cora、CiteSeer和PubMed上接近常量，并据此质疑其节点—摘要互信息交互是否真正发挥了预期作用。

作者随后将节点样本按来源分成两组：
- 正组：来自原图或可选增强图的节点样本；
- 负组：来自特征行置换等图腐化操作的节点样本。

共享GNN编码器和projector分别处理两组样本。每个节点样本经过相同aggregation得到一个标量，再用BCE判断其来自正组还是负组。这里的group是样本来源组，不是社区、语义群体、多个成员的池化表示或群体之间的比较。

### 3.2 相对DGI/MVGRL的实际新增

GGD的主要改变不是增加了一个群体向量，而是取消节点表示与全图摘要之间的双线性相似度计算，将任务改为逐节点样本的来源组判别。正负两组仍然由原图与腐化图产生，判别标签来自样本来源。

作者在理论分析中将其BCE目标联系到正、负嵌入分布之间的Jensen–Shannon divergence；并通过DGI_BCE实验展示去掉节点—摘要相似度计算后，训练时间和显存开销显著降低，而作者报告的节点分类结果与DGI接近或略高。作者还将GGD扩展到超大图，以训练效率和可扩展性为主要贡献。

### 3.3 不能过度解释的地方

1. GGD的group不是语义社区或真实成员集合。每个节点样本单独得到标量预测，没有把多个真实节点池化成一个群体表示，也没有群体—群体比较。
2. 负组由特征置换等corruption生成，不是其他真实节点的干净表示。
3. GGD作者关于DGI/MVGRL summary近常量的判断来自特定数据集和实验分析。它是作者对相关实现的机制诊断，不应未经验证就推广为所有DGI/MVGRL架构、所有数据集和所有训练设置的普遍结论。
4. 即使summary接近常量，DGI/MVGRL中的可学习双线性判别器仍可能对节点表示形成可学习打分；这意味着全局摘要所提供的区分性可能变弱，但不能仅凭“summary近常量”断言整个判别分支没有梯度。
5. GGD的来源组BCE与一般节点实例对比并非同一目标的不同名称。GGD主要以效率和可扩展性替代节点间相似度计算，不保留传统真实节点负样本池。

## 4. DCLN：跨视图local-global判别与两类DCCM比较共同训练

### 4.1 论文证据与作者代码

DCLN（TNNLS 2024）正式题录和作者摘要可核；摘要将核心贡献概括为Dual Curriculum Contrastive Module（DCCM），分别使节点相似矩阵接近高阶邻接关系、特征维度相似矩阵接近单位矩阵，并通过课程策略逐步改变参与比较的样本。

完整论文正文当前未取得，因此下面的完整训练路径以作者公开代码为依据。已静态核对作者代码固定提交：
- [model/model.py](https://github.com/XinPeng97/TNNLS_DCLN/blob/556f57315d0fe11a40aafe014b78102a8792c9dc/model/model.py)
- [train.py](https://github.com/XinPeng97/TNNLS_DCLN/blob/556f57315d0fe11a40aafe014b78102a8792c9dc/train.py)
- [dataset.py](https://github.com/XinPeng97/TNNLS_DCLN/blob/556f57315d0fe11a40aafe014b78102a8792c9dc/dataset.py)

### 4.2 第一项：跨视图节点—全图摘要判别

代码中有两个独立GCN：
- 一个处理归一化原图邻接；
- 一个处理PPR diffusion图。

两路节点表示分别经过mean readout和sigmoid得到全图摘要。特征行打乱后，再通过相同的两路编码器得到腐化节点表示。判别器使用双线性打分，正项为“扩散视图节点—原图视图摘要”和“原图视图节点—扩散视图摘要”，负项为相应的跨视图腐化节点—摘要配对。四组分数通过BCEWithLogitsLoss联合优化。

这里需要纠正一个容易造成误解的简称：代码中的Readout和Discriminator模块注释注明借自DGI，但实际配对是对称跨视图local-global比较，组织方式更接近MVGRL，而不是单视图DGI。该分支的负对象仍是corruption representations，不是其他真实节点的干净表示。

### 4.3 第二项：节点级DCCM

节点级DCCM先将两路节点表示相加，再计算节点之间的cosine相似度并指数变换。正向质量由高阶邻接矩阵加权汇总；作者代码默认使用归一化邻接矩阵的二阶矩阵。负向候选从真实节点表示之间的相似度矩阵中按列排序，再按训练进度指定的rank区间抽取并汇总。

因此：
- 该项确实使用其他真实节点表示作为负比较对象；
- 正关系不是普通跨视图同身份正样本，而是由高阶邻接提供；
- 负样本按当前表示相似度排名和训练进度选择；
- 目标是正项总量与所选负项总量之间的比值，不是标准InfoNCE分母；
- 排序使用cosine的平方，因此高绝对值的正、负cosine都会获得较大相似度分数；不能简单把它说成只按正cosine从易到难选择困难负；
- 负候选没有显式屏蔽全部高阶正关系，存在正负集合重叠的潜在风险。

### 4.4 第三项：特征维度级DCCM

代码将融合节点表示转置后，计算不同表示维度之间的相似度。相同维度的对角项作为正向对象，其他维度按相似度排序并通过课程策略选作负向对象。

这是表示维度之间的比较，不是另一组节点负样本。节点级DCCM和维度级DCCM虽然都使用相似度矩阵及课程采样，但比较对象不同。

### 4.5 三项任务如何共同训练与最终读出

作者代码使用一个Adam优化器共同更新两路GCN及判别器参数，训练损失为：
- 跨视图local-global BCE判别；
- 特征维度级DCCM；
- 节点级DCCM。

它们不是三个独立模型训练后再融合，而是在同一训练过程中共同影响编码器。冻结读出使用两路GCN节点表示之和；local-global判别器及DCCM的中间相似度矩阵不作为最终分类表示。

### 4.6 DCLN与GGD的关键区别

DCLN和GGD都出现了corruption来源判别，但完整学习方式不同：

- GGD将原图/腐化图节点样本直接组织为正负来源组分类，核心目标不再计算节点间相似度。
- DCLN保留跨视图local-global corruption判别，同时增加节点级真实节点比较和特征维度比较；节点级DCCM仍然计算节点相似度矩阵。
- DCLN的节点级负样本来自其他真实节点表示，GGD的负组来自腐化样本。
- DCLN最终读出为两路编码器表示之和；GGD作者代码在编码器输出上还增加了多跳邻接传播的embedding reinforcement。

因此，不能把DCLN称为GGD的简单实现，也不能把两者都概括为“group discrimination方法”。

## 5. GGD对DCLN的潜在机制启示：风险可迁移，但结论不能直接迁移

GGD作者指出DGI/MVGRL使用的sigmoid(mean(H))摘要在若干数据集上接近常量。DCLN代码也采用PReLU编码、mean readout和sigmoid，因此其local-global分支具有相似的潜在风险，值得在以后有必要时检查摘要的初始化与训练后统计。

但当前不能断言DCLN也已出现该现象：
- 本轮没有运行DCLN代码，也没有计算两个摘要的方差；
- DCLN有两个独立视图编码器和可学习双线性判别器；
- 即使摘要接近常量，双线性打分仍可能成为节点表示的可学习线性打分；
- DCLN还有节点级和特征维度级DCCM目标，它们不依赖该全图摘要。

因此，GGD提供的是对DCLN其中一个训练分支的风险提示，而不是对DCLN整体方法有效性或失效的证明。

## 6. DGD：GGD后续发展线索及其证据边界

P085 DGD的作者明确将GGD作为Group Discrimination前序，并尝试将消息传递与特征变换解耦，以多个hop视图和partial corruption构造难度可变的负组，再通过可学习聚合进行BCE组别判别。

但DGD目前只有出版社摘要、引言和部分方法结构信息，完整公式、作者实验表及可确认代码尚未取得。可以确认作者提出了对GGD范式的后续发展，但不能确定partial corruption的全部实际对象，也不能推断其保留传统真实节点负样本。

这条关系应写成“GGD→DGD的作者明确方法发展”，并保留DGD证据不完整的限制。

## 7. 前序关系与贡献边界汇总

| 关系 | 当前判断 | 证据边界 |
|---|---|---|
| DGI → GGD | GGD作者明确分析并重写DGI式节点—摘要目标 | GGD关于summary近常量的诊断属于作者实验与解释，不是对所有实现的普遍定理 |
| MVGRL → GGD | GGD作者明确将MVGRL纳入同一summary问题分析，并将其视为可解释为GD的代表方法 | MVGRL本身仍有扩散视图和跨视图local-global组织，不能与DGI视为同一完整框架 |
| DGI组件 → DCLN | DCLN作者代码明确注明Readout/Discriminator借自DGI | 完整DCLN论文正文未得，不能据此补写作者论文中的引用和动机 |
| MVGRL式任务组织 ↔ DCLN代码 | DCLN代码实际使用原图/PPR双视图对称local-global配对 | 这是代码结构比较，不等于已确认DCLN直接继承MVGRL算法或代码 |
| GGD → DGD | DGD作者明确的Group Discrimination方法发展关系 | DGD完整机制和作者代码尚未核实 |
| GGD ↔ DCLN | 都含corruption local-global/source判别相关机制，但完整目标不同 | 当前没有证据确认DCLN直接继承GGD；不能仅凭BCE或corruption认定直接继承 |

## 8. 本轮结论与质量判断

### 已完成
- P140 DCLN：作者代码完整核心训练、比较对象、三项损失、参数更新和最终读出已静态核对；论文全文仍受资料限制。
- P092 GGD：正式论文核心机制、作者理论分析、实验主张和已有作者代码静态核查记录已重新对照。
- DGI/MVGRL：复用已有完整原文和作者实现核查，明确单视图与跨视图local-global任务区别。
- P085 DGD：确认它是DGD而非DCLN，并复用E14-M2对GGD后续关系的部分核查。
- 修正R3-6 R9的P085/P140编号错误。

### 研究认识增量
1. “group discrimination”中的group是样本来源组，不自动意味着真实语义群体或成员集合学习。
2. DGI、MVGRL、GGD和DCLN都可能涉及corruption，但节点—摘要配对、跨视图配对、逐节点来源分类和多目标联合训练是不同学习方式。
3. 一个方法可以同时使用corruption negatives和真实节点负样本；必须按损失项分别识别负对象。
4. DCLN的代码显示：真实节点负样本、特征维度比较和跨视图local-global判别共同训练；但其节点目标不是标准InfoNCE，且存在正负集合可能重叠的实现风险。
5. GGD关于summary近常量的分析可提示DCLN的local-global分支，但没有DCLN自身统计证据时不能直接迁移结论。

### 未完成与限制
- DCLN正式全文、完整消融和作者论文对DGI/MVGRL/GGD的引用关系未核实；
- DCLN代码未运行，未独立测量summary统计、rank采样行为或各损失梯度；
- DGD仍只有部分原文证据；
- 没有重新审计所有202篇论文的前序关系。

**目标达成：R3-6 R10完成本批指定的DCLN/GGD与DGI/MVGRL机制及关系核查。** 本轮没有提出项目方法、没有新增训练、没有确定方向，也没有提高未核资料的证据等级。

## 9. 本报告定位与完成边界

本报告完成R3-6 R10指定的DCLN、GGD与DGI/MVGRL机制及关系核查，并校正R9中的P085/P140编号错误。它是202篇论文台账定向关系审计的一批记录，不代表202篇论文的所有前序关系均已完成同等深度核查。

阶段1后续已完成N专题R7-6独立审查、总体独立反向审查和最终验收，并于2026-11-30正式关闭。当前总体结论以[阶段1总体GCL研究认识](W005_STAGE1_FINAL_OVERALL_GCL_UNDERSTANDING_2026-11-29.md)为准。本报告不构成当前待办，不提出项目方法候选或实验安排。
