# DPCAC — Effective multi-scale graph contrastive learning via dual-perspective clustering and adaptive contrast

Fangjing Li, Zhihai Wang, Diping Wang, Haiyang Liu, Xinxin Ding. Knowledge-Based Systems 328 (2025), 114247. [DOI](https://doi.org/10.1016/j.knosys.2025.114247)、[出版社预览](https://www.sciencedirect.com/science/article/pii/S0950705125012882)、[作者固定代码1073eddb](https://github.com/elianafang/DPCAC_CSC/tree/1073eddb08e7871cf38e51f4d7a0c2d18079af40)。W005-E R4。**部分已核：正式预览的动机/贡献/数据集与公开端到端节点分类主代码已核，原文方法全文、消融表及最终发表配方未取得。** 恢复[旧EA-MGCL审查§2.3](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/direction-2/research/phase2/direction-2/EA_MGCL_AUDIT_AND_DIRECTION_DECISION_2026-11-25.md)。本轮未运行代码或新增实验。

## 研究目的及完整学习框架（公开实现）
作者希望互补属性相似和结构联系，用双聚类降低不可靠的负样本作用，同时学习群体关系。与gCooL的结构密度分配、节点与社区目标有直接机制联系；作者预览明确比较gCooL等。不将摘要的属性/结构二分直接视为实际独立原图X聚类和拓扑分区。
- [DPCAC/main_new39.py](https://github.com/elianafang/DPCAC_CSC/blob/1073eddb08e7871cf38e51f4d7a0c2d18079af40/DPCAC/main_new39.py) README指定入口。原图按degree/PageRank/eigenvector等固定中心性构造加权边和特征列dropout（GCA式），两个观察共享两层GCN（各层激活）、两层ELU投影且投影输出L2归一化。没有两套独立属性/结构encoder。
- [src/model_new39.py](https://github.com/elianafang/DPCAC_CSC/blob/1073eddb08e7871cf38e51f4d7a0c2d18079af40/DPCAC/src/model_new39.py)类名gCooL，fit每轮从投影h1/h2形成两个群体。第一视图R1=softmax(h1.detach()·normalize(center)/tau)，随机初始化可学习center；index1=argmax R1。第二视图h2做欧氏KMeans(K固定)，得到index2/C2。KMeans调用未显式detach输入，但离散index和后续C2.detach阻断loss到该路径；两种分配皆依赖在线编码（第二种不是原始属性聚类），第一种另受图结构目标影响。
- 令e_ij=exp(h1_i·h2_j/tau)，w_ij=fn_thod（两视图均同组）否则1；i=j正项独立保留，非对角进入带权真实节点分母。node_aug_contrast以两个co-membership矩阵求和构造，和为1/0者权1，和为2者权fn_thod，默认.5，README示例.1；不需要对齐两个聚类的簇编号。只要fn_thod>0，全部跨视图其他真实节点仍作为负样本参与竞争；无同视图负，不是GRACE的完整负池；s21=s12重复行方向而非转置，沿袭gCooL公开实现。关闭aug_node回到跨视图普通节点实例对比目标。
- com_strength按该观察的实际硬分组计算q_k=thod×组内边数/全观察边数+(1-thod)×成员数/n，默认thod=.5。既包含规模又包含内边占比（非组内密度，非直接类别置信度）。R_aug=R1+0.1 q广播到每行，再代入DeCA，未重新归一化；DeCA结构密度及分配正则优化center，h1已detach，q由hard assignment产生不对encoder求导。R_aug行和通常不再为1，不把它当规范概率分布。是否与论文CSC公式一致仍待全文。
- 第一视图C1取实际成员h1均值（空簇零向量）；第二视图C2取KMeans中心。节点-社区目标：h1_i对C2[index2_i]为正，h2_i对C1[index1_i]为正，其他中心为负；两类中心作为key均detach；默认cos_sim实际exp(dot/tau)，中心未重新归一化，不能当严格cos。默认cos分支给非正中心指数分数加0.1 q_k，正分数不加，再对正+其他加权质量取CE。区别RBF分支乘中心差异权（非README默认）。不是community-community对比，也不是每个成员从中心端获得可微池化梯度。
- 总目标实际 L_node+a(t)[b(t)L_DeCA+(1-b(t))L_com]，a=max(0,1-t/(.2*stride))，b=exp(-t/stride)。固定四配置stride=500/1000/500/500，故a在100/200/100/100 epoch变零，相较总训练2900/2900/1000/1500，直接社区损失仅占早期。此后双聚类与节点负权仍每轮计算，在线h变化、KMeans及分配继续改变；center从loss不再获得非零DeCA梯度，但Adam/权重衰减的参数变化未实测，不称严格冻结。前期关系形成→后期关系继续参与真实实例竞争是具体训练组织，而非另设永续社区损失。
- 最终在原图读取GCN投影前z并冻结做独立线性分类；聚类结果、center、投影不直接进入读出。Adam更新共享encoder/projection/可学习中心（有效梯度路径见上）。

## 证据边界
四个公开配置K=Photo8、Computers10、CS15、WikiCS10，与真实类别数相同；K硬编码而非运行时从label读取，未见作者无标签选K程序，不能原样当满足无真实类数约束；应以预定无标签粒度或独立无标签聚类方式设定并重新评价。公开预训练loss未见直接真实label。两类群体来源相互相关，二者一致并不自动证明同类。作者预览报告四图分类/聚类总体优势，未获得完整原文消融及具体成绩，不据此确认双聚类/负权/群体目标的独立收益。
[src/eval_new.py](https://github.com/elianafang/DPCAC_CSC/blob/1073eddb08e7871cf38e51f4d7a0c2d18079af40/DPCAC/src/eval_new.py)每5轮分别取测试acc/F1等最大；主训练每100epoch调用test，用测试指标更新各自最大值与patience、best_epoch，实际未见保存/恢复最佳encoder代码。故更准确说测试驱动停止及结果选择，而不是一定保存checkpoint。下游聚类使用标签评价。不能推定发表所有数据均由此版本生成；严格项目适配须重设验证/测试。代码静态核查、未执行KMeans或训练。

## 可继承与发展
DPCAC实质推进是同一节点在不同群体关系中有不同证据，并将关系交叉一致性用于原真实节点任务；群体目标和节点关系指导可以在不同训练时期承担职责。和HomoGCL单一在线软关系/可微saliency、gCooL结构中心目标、DCMSL固定社区及可微池化不同。值得研究多种群体关系如何匹配不同学习职责、早期形成与后期实际学习如何衔接，不把双聚类交集或普通负权本身说成创新，也不把不一致关系自动解释为假负/真负。可用该简单交集权重作为B/E/F后续匹配对照，结合W001局部竞争和W004自身辅助反例；不预设继续负权、增强或训练调度路线。未正式选题或新增训练。
