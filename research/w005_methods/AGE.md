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
