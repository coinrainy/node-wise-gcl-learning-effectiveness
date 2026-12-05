# IDEAL — Interdependence-Adaptive Mutual Information Maximization for Graph Contrastive Learning

## 身份与证据
Qingqiang Sun, Kai Wang, Wenjie Zhang, Peng Cheng, Xuemin Lin. IEEE TKDE 36(12), 8556–8567 (2024), [DOI](https://doi.org/10.1109/TKDE.2024.3423409)。旧C1-151摘要入口，F-R13补深；[题录/摘要](https://www.researchgate.net/publication/382211094_Interdependence-Adaptive_Mutual_Information_Maximization_for_Graph_Contrastive_Learning)，[OpenReview入口](https://openreview.net/forum?id=yoTrqWKAT4)及IEEE DOI全文直开未取得。[作者公开代码固定99c4b284](https://github.com/sunisfighting/IDEAL/tree/99c4b2843cbe8a840eaa45223f7bed9fe2c2f8d0)。**部分已核：正式题录与摘要、公开主转导端到端路径；正式原文公式/数值消融和PPI入口未核。** 非首次发现、未运行。

## 作者学习思想（摘要）
以跨观察信息流为依据组织同节点与异节点的依赖关系，将对比与生成学习结合。不能仅凭摘要假定是额外生成decoder、普通InfoNCE加重建或固定某种MI推导；以下区分实际代码。

## 实际公开框架
[main.py](https://github.com/sunisfighting/IDEAL/blob/99c4b2843cbe8a840eaa45223f7bed9fe2c2f8d0/main.py) blobd0799c03、[model.py](https://github.com/sunisfighting/IDEAL/blob/99c4b2843cbe8a840eaa45223f7bed9fe2c2f8d0/model.py) bloba62ecc48、[utils.py](https://github.com/sunisfighting/IDEAL/blob/99c4b2843cbe8a840eaa45223f7bed9fe2c2f8d0/utils.py)、[eval.py](https://github.com/sunisfighting/IDEAL/blob/99c4b2843cbe8a840eaa45223f7bed9fe2c2f8d0/eval.py) blob5c7fffe1。
1. 每轮独立随机删边、feature dropout两观察，参数共享GCNConv/SAGEConv encoder（各层activation；GCN BN定义未调用）；Z1,Z2为实际输出。取两观察共同保留的原始边索引，edgeindex2adj补自环形成共同关系矩阵B。因而原图相连但只保留于一视图的边，在实际B目标中可能为负；不存在显式可学习关系评分或外部类监督。
2. 主train_big调用gc_loss；H1/H2=L2 normalize(Z1/Z2)，p_ij=(h1_i·h2_j+1)/2。每行分别对B_ij=1与B_ij=0进行计数归一的BCE：
   L_i = - Σ_j B_ij log(p_ij+eps)/Σ_j B_ij - Σ_j (1-B_ij) log(1-p_ij+eps)/Σ_j (1-B_ij).
   eps=1e-6，最终行均值；支持anchor分块但完整key池，不是抽负。补自环保留同ID正，其余共同边真实节点正、非共同边真实异节点负。一般二值B下是真实节点配对判别；非共同边不必真实异类。不是普通同ID全库InfoNCE，目标等价于跨观察邻接关系BCE（结构重构型）。代码中普通GRACE loss、projector、gcn_projection、对称gc_loss_asy另有定义，但默认转导main不调用，不把这些目标当作同时训练。
3. 实际默认只计算一方向 H1 H2^T，B常为对称（无向图的双向边删边后未必保持对称），两套H均反传共享encoder；不能称显式双向loss。按行正负分别取均值可抑制数量不平衡；固定H和B时，正项局部权重1/|P_i|、负项1/|N_i|，依赖余弦分数的BCE梯度，区别于InfoNCE分母内相对竞争。即使共同关系随增强变化，也不是学习进展驱动的任务切换。没有额外重建decoder（相似度本身即解码边关系），训练AdamW。边重复、全正行分母零、数值边界未运行。
4. main.py Model(...,data.y)只存self.y，所核gc_loss/forward未读取；标签用于下游。不因此认证全部入口无标签依赖；PPI未核。parsers默认GCN两层/PReLU, dim_h512,drop_edge=.4,drop_feature=.1,train_epoch=1，README明确按论文配置改参数，不能将默认值当作者实验设置。固定epoch后eval原图encoder H，未使用projector；test_cv额外报告原图边BCE诊断，不更新encoder。node_classification detach、L2 normalize、20次随机10/10/80划分，训练集OneVsRest LogisticRegression、验证选择C=2^(-10…9)，报告F1；WikiCS对应公开划分。主脚本无重复encoder循环/自动test选epoch，但全局配置选择未证。
   
## 评价与研究价值
作者摘要报告七图结果与训练效率，未获得正式数值及消融，不填写猜测数字。与F-R8 C2F、SimGRL、B SGCL/NeRS真实关系目标、FB-GCL结构目标关联：直接对真实节点关系施加分类式学习要求，不等同逐负权重或同一行缩放。与D&C连续关系回归（历史C1-059，无普通负池）对照可区分软目标、二元关系与真实身份竞争。实际main核心是边关系重构，按项目不以预测/重建为核心的边界仅作为邻近方法研究资产；不把代码重构式损失冒充完全合规源框架，也不从此重新启动已排除方向。保留真实学习机制，不将缺少源码一致性/正式全文或重构边界泛化成否定整个关系任务方向。
