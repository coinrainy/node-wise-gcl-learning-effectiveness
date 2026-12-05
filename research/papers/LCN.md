# LCN — Layer-wise Contrastive Network for Unsupervised Graph Representation Learning
Xianglu Zhu, Zhang Zhang, Zilei Wang, Liang Wang, Tieniu Tan. Neurocomputing 671 (2026-03-28), 132736. [DOI](https://doi.org/10.1016/j.neucom.2026.132736), [正式页面](https://www.sciencedirect.com/science/article/pii/S0925231226001335), [作者固定代码56390966](https://github.com/XiangluZhu/LCN/tree/56390966b668ec4b46e6301435e56b0852133598)。W005-F R9，2026-11-28。**历史原文机制与实际完整主训练/评价代码已核；本轮正式全文直开403，作者消融数值未重新取得，Wide LCN代码新增核查。** 旧C1-038，复用[历史A路线综合](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/PHASE3_A_SYNTHESIS_2026-11-26.md#33-同一图内部的多层学习不必生成新的图来源)和[旧方向发现](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/PHASE2_DIRECTION_DISCOVERY_2026-11-25.md)。不是首次发现论文；未运行。
## 完整学习方式
作者以同一编码链的不同层作为真实节点对比的两种观察，保留真实异节点竞争，避免普通方法必须生成两张扰动图。固定代码继承GRACE对比损失，原图X,A经单GCN得到浅层H_s、深层H_d；浅/深经共享两层decoder（LeakyReLU）映射同一投影空间，原始X经独立data_trans映射。CL(a,b)是GRACE式双向InfoNCE：同ID跨层为正，同层其他节点与跨层其他节点为负，扣同层自己。训练L=CL(decoder(H_s),decoder(H_d))+0.01 CL(data_trans(X),decoder(H_s))，三部分共同Adam更新，无浅层教师、stop-gradient或交替训练。基础LCN在原图上一次编码，无随机删边/独立图扰动，但encoder内存在dropout。代码初始化第一层、后续层均同hidden宽；在后续层outs.append之后才执行x=x+outs[0]用于下一层，返回的H_d为最后一次残差相加前输出。不是最终H_s+H_d或拼接读出。若只有两层，最后残差相加不进入返回结果。
## Wide LCN新增核查及实际边界
[train-wide-LCN.py](https://github.com/XiangluZhu/LCN/blob/56390966b668ec4b46e6301435e56b0852133598/train-wide-LCN.py)：原图与p=.5删边图分别通过同一encoder，前者浅/深z1,z2，后者z3,z4。实际loss三项：原图浅深、X与原图浅层(0.01)、原图深层与增强图深层(gamma)；z3未直接进入loss但通过编码链影响z4。作者意图在PubMed/DBLP用单向half_CL减少开销；实际条件 if dataset == 'PubMed' or 'DBLP': 在Python恒真，所以固定公开代码所有数据均走half_CL_loss。该函数仅以第二个输入为anchor、第一输入为跨侧候选，保留真实同侧与跨侧异节点负；不是三项双向。此为静态可验证差异，未运行或断言论文表一定用此路径。基础LCN的CL仍双向。不能将Wide的额外图增强增益简单归于层间任务；若补实验应按实际版本区分。
## 评价与作者实证边界
[train-LCN.py](https://github.com/XiangluZhu/LCN/blob/56390966b668ec4b46e6301435e56b0852133598/train-LCN.py)、[lib/model.py](https://github.com/XiangluZhu/LCN/blob/56390966b668ec4b46e6301435e56b0852133598/lib/model.py)、[lib/eval.py](https://github.com/XiangluZhu/LCN/blob/56390966b668ec4b46e6301435e56b0852133598/lib/eval.py)直接复核。预训练固定配置epoch，eval模式原图取未投影深层H_d，detach并L2 normalize；10%随机标签训练OneVsRest logistic regression，训练子集内部5折CV选C=2^(-10…9)，90%测试，repeat(3)仅重复探针（非三次独立encoder训练）。默认未见测试选择encoder checkpoint，原始配置全局选参未审。预训练主目标不输入真实标签/类数，传统真实节点负保留；本轮仅取得正式摘要、引言和部分方法/结论片段，作者报告四转导图及Reddit归纳实验，不填未经核实的表格和消融数字。无Suitable本轮结果。
## 关联价值
区别于H/Z的层前/层后分别做观察匹配，这里浅/深层本身构成一对身份比较对象，输入投影又与浅层配对；区别GraphECL不同模型协作、MHGCL-HA不同传播范围拼接，LCN最终只读深层。不同任务改变同一编码链的直接梯度职责，原始属性任务可间接影响深层，未证明更强一致性必然保留更多有用特征。可复用这一完整方式而不把深层/传播改进当成默认研究主线；Wide单向代码问题、匹配相同读出/训练预算与作者消融均为后续需要时的补核入口，不以代码修复冒充创新。

## R22补充：正式论文全文与作者固定代码交叉核查（2026-11-28）

本轮取得并阅读2026年正式出版页面可检索全文内容（Neurocomputing 671, 132736, 2026-03-28），并重新核对作者固定代码 56390966b668ec4b46e6301435e56b0852133598 的主训练和评价路径。

### 1. 正式论文中的任务对象

论文将同一图网络中浅层 \(X_s\) 与深层 \(X_k\) 视为两种观察。对节点 \(i\)，正样本是同一节点的跨层表示；负样本包含：
- 深层 anchor 与其他节点的深层表示；
- 深层 anchor 与其他节点的浅层表示。

反向目标以浅层为 anchor，同样使用两层中其他节点作为负样本。正式论文的目标是两个方向的对称 InfoNCE 平均：

\[
\mathcal L_{\mathrm{LCN}}
=\frac{1}{2}\left[\Theta(X_k,X_s)+\Theta(X_s,X_k)\right].
\]

因此，基础 LCN 是**单一节点身份对比任务的跨层双向组织**，不是 node-node、node-subgraph、node-global 三种独立粒度任务，也不是把每个网络层都作为单独任务头。负样本池同时包含同层和跨层的其他真实节点。

### 2. 基础 LCN 与 Wide LCN 必须分开

- **基础 LCN**：只输入原图一次，利用同一编码链的浅层和深层输出构造正负关系；不需要额外生成两张增强图。
- **Wide LCN**：在基础 LCN 上增加一条共享编码器的增强图分支，作者示例为随机删边；它是扩展版本，不应将增强分支算作基础 LCN 的必要组成。

### 3. 正式论文与固定代码的实现边界

作者代码的 train-LCN.py 实际目标为：

\[
\mathcal L_{\mathrm{code}}
=\mathrm{CL}(D(H_s),D(H_d))
+0.01\,\mathrm{CL}(T(X),D(H_s)),
\]

其中 \(D\) 是共享的两层投影头，\(T\) 是将原始输入属性投影到隐藏空间的独立 data_trans 模块。

第一项对应论文中的浅层—深层身份对比；第二项额外将原始属性表示与浅层表示进行对比。正式论文展示的核心目标主要是浅层—深层双向对比，故**不能把代码中的输入属性辅助项直接写成论文公式已明确提出的第三个任务**。它是固定公开代码中的额外训练信号。

固定代码 Encoder.forward 返回第一层和最后一层输出；残差连接用于后续层输入，但最后一层返回值是在本轮残差相加之前记录的。论文的残差架构描述与代码具体返回张量之间存在这一实现细节差异。

### 4. 评价协议核查

正式论文写明转导数据集采用 10%/10%/80% 的 train/validation/test 划分；固定公开代码的 label_classification 则使用 train_test_split(test_size=0.9)，即 10% 训练、90% 测试，并只在训练子集内部通过 5-fold GridSearchCV 选择 Logistic Regression 的 C，没有显式使用论文所述的 10% validation split。两者不能合并成一个完全一致的评价协议。

代码在 encoder.eval() 下提取深层表示，L2 normalize 后交给 One-vs-Rest Logistic Regression；编码器不随分类器更新，属于冻结表示线性评价。代码中的 repeat(3) 只重复下游分类器训练，不是三次独立预训练编码器。

正式论文 Table 8 报告 LCN 在 Cora/CiteSeer/PubMed/DBLP 上分别为 84.2±0.5、72.5±0.4、85.2±0.2、84.4±0.1；与同深度、带残差的 GRACE* 相比，LCN 在其中三个数据集更高，在 PubMed 略低。该表属于作者报告，不能直接等同于本项目实验。

### 5. 对 W005-F 的定位

LCN 是本轮值得保留的直接节点级 GCL 证据：无标签预训练、真实其他节点负样本、基础方法不依赖图增强、冻结线性分类。它与 G-Zoom、LS-GCL 的区别在于，LCN 不构造额外邻域/子图对象，而是让同一节点在浅层和深层表示之间进行身份竞争。

它说明“多种观察”不必来自多张增强图，也不必然意味着多个不同任务；网络内部的层级表示也可以承担对比视图。其额外 data_trans 代码目标和论文/代码评价划分差异应在后续比较中保留。


## 合并记录：负样本来源消融（另一份单篇核查记录补充）

正式论文 Table 6 对完整 LCN 与仅保留一组负样本的变体进行比较：

| 数据集 | 完整LCN | 仅跨层负样本 | 仅层内负样本 |
|---|---:|---:|---:|
| Cora | 84.2±0.5 | 83.3±0.4 | 84.0±0.5 |
| CiteSeer | 72.5±0.4 | 72.4±0.4 | 72.2±0.4 |
| PubMed | 85.2±0.2 | 85.5±0.1 | 85.0±0.2 |
| DBLP | 84.4±0.1 | 84.2±0.2 | 84.3±0.2 |

该消融支持在这组实验中联合两类真实节点负样本通常有帮助，但PubMed的跨层负样本单独使用更好；不能推广为两类负样本在所有图上都互补。
