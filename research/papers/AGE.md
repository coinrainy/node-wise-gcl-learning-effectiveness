# AGE — Adaptive Graph Encoder for Attributed Graph Embedding

Ganqu Cui, Jie Zhou, Cheng Yang, Zhiyuan Liu. KDD 2020。[DOI](https://doi.org/10.1145/3394486.3403140)，[作者PDF](https://nlp.csai.tsinghua.edu.cn/documents/80/Adaptive_Graph_Encoder_for_Attributed_Graph_Embedding.pdf)，[固定源码 f5ee4195](https://github.com/thunlp/AGE/tree/f5ee4195fbf0523bc1830b7c264c265c06794cdb)。R8核§3.3–3.4 Eq11–17、实验任务及train.py/model.py/optimizer.py/layers.py；PDF第4页截图访问超时。**邻近图表示学习，非传统身份负GCL完整底座**。原文核心+公开主路径已核，未执行。

## 完整学习
原图经过固定多层Laplacian低通滤波（论文H^t X），共享线性变换W产生Z，按节点表示计算全局相似矩阵。第一次以滤波属性初始化。全N²节点对整体排名（不是每anchor独立top-k）：高端标1、低端标0，中间不进入该轮pair目标；从低端采与正数相同的真实节点对，独立二元损失更新W。随训练周期重新计算当前嵌入排序；r_pos下降、r_neg上升，两端池缩小，保留更高置信度。未选对象没有此pair loss的直接比较，但其他pair仍可更新该节点。无普通同身份跨视图正或全负分母、非预测头/重建主要目标。

## 源码实际行为
train.py blob 5ed1edbb…：固定平滑后调用update_similarity，以numpy全局内积flatten/argpartition得到高低索引，不显式去对角；默认upper .0015→.001、lower .1→.5、400 epoch、每10轮更新。起始滤波特征L2 normalize；每步取正样本批及等数np.random.choice负样本（默认可放回）。当前代码update_threshold先一步、每周期先更新再选，末端可能越预设终点一个步长；原文日程和该实现勿等同。
model.py blob 9493ec8f…：线性层后逐节点min-max scale、L2 normalize；无显式零范围保护。layers.py SampleDecoder使用恒等act，内积为logits，optimizer.py使用binary_cross_entropy_with_logits；**不同于论文Eq15直接以s∈[0,1]写概率BCE**。训练实际目标、可达分数与公式须分开。不将LogReg类的存在当实际线性评价。
聚类循环用各数据集真实簇数（Cora7、CiteSeer6、PubMed3、Wiki17）初始化SpectralClustering；每次更新按无标签Davies–Bouldin选最优聚类状态，同时计算标签ACC/NMI等汇报，真实标签/类数未直接进入pair优化，但下游选择依赖固定簇数。论文实验主要节点聚类及链路预测，不是冻结节点分类；未审链路预测全路径。故不援引为本任务效果。

## 可发展认识
与CGDS（预排序，扩大参与范围）、IFND（动态聚类，扩大可信伪标签采用）明确区分：AGE在训练状态变化时重新选择极端关系，暂缓中间关系，是全局pair独立判别，不是身份竞争中的负消除。说明先暂停直接比较、以后重新组织已有图学习先例。无需复制全局N²排序或收缩日程，不能将“三段分配”本身当新贡献。


## R6逐篇梳理补充：研究问题、前序工作与贡献边界（2026-11-29）

**直接前序工作与实际新增：**
- **SGC**：AGE继承了先固定图滤波、再做线性变换的分离结构，但将其用于无监督属性图嵌入，并增加节点对伪关系训练目标。
- **AGC**：AGC已经采用低通图滤波和高阶传播，并依据聚类内部距离选择传播阶数；AGE改为依据归一化拉普拉斯最大特征值确定滤波系数，再通过可训练线性编码器和节点对训练目标学习连续表示。
- **DAC（Deep Adaptive Image Clustering）**：AGE明确受其自适应节点对伪标签训练启发，但不是直接照搬。DAC使用预设聚类数和one-hot约束，逐步扩大被选择的样本对；AGE使用图平滑后的属性初始化节点关系，学习连续嵌入，并逐步收紧高/低相似节点对的参与范围。
- **GAE/VGAE/MGAE/GALA**：这些前序方法以邻接或属性重建等目标训练表示；AGE认为这类重建目标不一定与下游聚类/嵌入质量一致，因而改用当前节点表示诱导的正负节点对伪关系。

**真正的贡献判断：** AGE不是首次提出图低通平滑，也不是首次提出自适应节点对伪监督。它的贡献在于把图谱平滑、连续节点嵌入和迭代节点对选择结合起来，构成属性图表示学习框架。尤其是与DAC相比，图结构平滑、无需在表示维度中预设类别数、全局节点对排名和逐步收紧的样本对日程，是更具体的差异。

**任务边界：** AGE不是标准节点级GCL。它没有两种随机增强视图、同节点跨视图正样本或InfoNCE分母；正负节点对是根据全局相似度排名产生的伪标签，使用二元交叉熵训练。它与B方向负样本研究的联系是“如何构造和使用负向节点对”，而不是传统GCL负样本池机制。

**作者结果边界：** Table 2中PubMed的NMI为0.316，低于GALA的0.327；因此作者结果并非所有数据集、所有聚类指标均优于最强基线。Table 4的Cora消融显示，滤波带来最大增量，编码器、adaptive pair selection和threshold update继续提供增益，不能把整体提升归于负样本选择。

**固定代码补充：**
- `link_pred.py`确实调用`mask_test_edges`，用训练边构造滤波图；链路预测代码并非直接使用完整邻接矩阵。
- 论文Eq.(15)按相似度概率写二元交叉熵；固定代码`SampleDecoder`返回归一化表示点积，并交给`BCEWithLogits`，二者不等价。
- 节点聚类代码使用真实类别数初始化SpectralClustering，但以DBI选择最佳epoch；真实标签用于ACC/NMI/ARI报告，而非节点对训练目标。
- 训练中的全局相似度矩阵包含对角线，代码负样本抽样有放回，阈值更新在首次训练前先执行一步；这些属于固定代码的静态行为，不等于作者实验的运行复现。

详细逐篇梳理见[W005 R6-2报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/W005_STAGE1_ALL_PAPERS_R6_02_B_P002_P003_2026-11-29.md)。代码未运行。
