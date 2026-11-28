# IGCL-CS — Improving Graph Contrastive Learning with Community Structure

Xiang Chen, Kun Yue, Liang Duan, Lixing Yu. UAI 2025, PMLR 286:568–585. [正式题录](https://proceedings.mlr.press/v286/chen25a.html)、[作者论文全文可读版](https://openreview.net/pdf/aa9ac4d13602d35a2ee199cd0a8f5d444b513f4b.pdf)、[作者代码@829891c](https://github.com/chenx-hi/IGCL-CS/tree/829891cade83063650770bdb9b0b369beb790e39)。W005-E R4。**完整核心机制已核：论文§3 Eq3–7/Alg1/§4 Table5/Fig3–4/App.B.2，公开同配中型图main/model/data/eval路径；大图、异配专用实现及所有理论证明未逐项核。** PMLR PDF链接返回不支持content-type，OpenReview PDF正文可读但索引3、5、6页截图均触发验证，表格为文本核查，未视觉复核。未运行作者代码/训练。旧[EA-MGCL审查§2.5](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/direction-2/research/phase2/direction-2/EA_MGCL_AUDIT_AND_DIRECTION_DECISION_2026-11-25.md)已知不保留真实节点级负，本轮补精确机制及实现差异。

## 论文学习思想与完整训练
用固定图分区同时减少逐边传播和全图逐节点负比较的开销，保留局部共同关系和群体间关系。与gCooL/DCMSL在完整节点对比外引入群体目标不同，群体在本方法中代替细粒度训练的主要单位。
1. 原图A/X；METIS产生固定互斥分区P∈{0,1}^{n×m}，m=预定partition ratio×n（非真实类数）；P列归一化得Pbar。组成员聚合形成群体表示C=Pbar^T X W；论文将PCN解释为原图扩散的低秩近似、训练只需群体聚合。群体的粗图PTAP给出相邻群体。原图结构决定分区，训练不重聚类。无需普通随机双视图。
2. 同时以EMA feature-only encoder对X生成每个真实节点目标v_j；online社区中心经投影q_i，成员一致性目标Lcr比较q_i和所属社区的v_j（潜在表示平方距离，不是原始特征/遮蔽重建）。社区内部不是每个成员之间两两对比；目标取组内平均。图中相邻社区centroid由Lcn鼓励接近，其他群体/全体centroid的uniformity防止塌缩。
3. 论文Eq7以p_i=组内mean(q_i^T v_j)为成员正分数，另α c_i^T c_k（k为相邻社区）加入正向项，分母exp(p_i)+sum_t exp(c_i^T c_t)；按组/邻组平均（温度在实际配方）。这是整合上述三个目标的上界式，不是普通标准节点InfoNCE或所有独立loss直接相加；相邻群体也可进入群体竞争总和。参数θ/φ通过此损失更新，ξ通过EMA；没有传统节点实例对比中的其他真实节点负样本池。论文以同配等假设分析扩散近似和分类界；理论界依赖标签同配量，仅为分析，非可用于项目训练的监督。
4. 训练完保留online权重，换成真实原图归一化扩散σ(Ahat^k X W)形成个体节点表示，独立线性分类。社区内训练表示共享，不代表推理时所有同组节点完全相同。此完整训练/推理切换和成员参照思想是研究重点，而非单一新损失。

## 公开实现精确核查（中型同配路径）
[code/main.py](https://github.com/chenx-hi/IGCL-CS/blob/829891cade83063650770bdb9b0b369beb790e39/code/main.py)、[code/model.py](https://github.com/chenx-hi/IGCL-CS/blob/829891cade83063650770bdb9b0b369beb790e39/code/model.py)、[code/util/dataset.py](https://github.com/chenx-hi/IGCL-CS/blob/829891cade83063650770bdb9b0b369beb790e39/code/util/dataset.py)、[code/util/data_utils.py](https://github.com/chenx-hi/IGCL-CS/blob/829891cade83063650770bdb9b0b369beb790e39/code/util/data_utils.py)、[code/params.py](https://github.com/chenx-hi/IGCL-CS/blob/829891cade83063650770bdb9b0b369beb790e39/code/params.py)、[code/logreg.py](https://github.com/chenx-hi/IGCL-CS/blob/829891cade83063650770bdb9b0b369beb790e39/code/logreg.py)。
- load_data用torch_sparse partition（METIS）和round(args.cluster*n)，过滤重复partptr；归一化的稀疏Pbar每节点唯一列、值1/该组人数。粗图实际B=Pbar^T graph Pbar，graph为sym_adj归一化原图（不等于未归一化的二值PTAP邻接）。online encoder先逐节点linear（可选BN/LN，多层时无显式激活），再Pbar^T聚合；默认同配中型多为1层。target encoder deepcopy，参数requires_grad=False；每Adam更新后EMA。训练无随机增强，projector用于成员正分数，centroid竞争用未投影的归一化C。
- pos_score返回p形状(m,1)：每个目标v_j与所属q_i归一化点积/τ，Pbar^T聚合平均。neg_score返回S形状(m,m)：归一化centroid全相似度/τ（包含对角self constant，没有逐节点负）。partition_score=B@S形状(m,m)，不是逐相邻社区的单个相似度。
- **新核广播差异（静态代数）**：forward的loss写为mean[-log(exp(p+lambda B S))+log(exp(p)+exp(S).sum(1))]。exp(S).sum(1)形状(m,)，在p(m,1)加法中沿列广播，产生(m,m)，而不是每个i自己的匹配分母。数学上（忽略数值溢出）实际为 m^-2 Σ_i Σ_t[-p_i-lambda(BS)_it+log(exp(p_i)+Σ_u exp(S_tu))]。即使lambda=0仍有跨组混合分母，不等于mean_i[-p_i+log(exp(p_i)+Σ_u exp(S_iu))]。粗图项也平均所有t，并非论文Eq7对邻接k取S_ik后按邻居数平均；不应将代码描述成与论文邻群体目标逐式相同。这是静态形状/数学推断，未执行作者模型，未证明对成绩的影响。Cora公开lambda=0, cluster=.02, k_hop=3, hidden=1024；CiteSeer lambda=.2, cluster=.04, k=2, hidden=2048；PubMed .4/.05/2/1024。不能声称所有图均使用邻群体项。若未来借鉴需明确论文式和作者实际式分别建对照，不将修正broadcast当研究贡献。
- get_emb冻结online encoder，用真实归一化图spmm重复k次、ReLU，输出节点向量，LogReg单层训练。论文§4说明Cora等public split、其他同配图10/10/80；公开代码默认rand_split_class=True、每类20、500val/1000test，按实际dataset与args决定，不能直接视为论文所有划分。外层仅一次encoder训练后进行20次线性头训练，不能声称这20次是独立编码器种子；val accuracy和loss均改善才更新，同时final_test=max(current_test, prior_test)，测试仍参与最终指标选择；需固定验证选择后一次测试。论文写20次重复，实际表格生成协议未完全确认。真实标签/类数用于下游划分和头，不用于分区或核心训练。
- 任务适配：不满足保留传统真实节点级负样本硬要求；成员重构式潜在目标及压缩传播为原方法核心，涉及已排除传播—对比协同/非预测任务边界，只作为学习组织参照，不原样发展为当前方法。

## 作者结果及研究价值
论文Table5（CiteSeer/PubMed/Photo）：完整74.2/82.8/93.8，去Lcr 70.8/45.7/90.2，去Lcn 72.7/80.9/93.3，去推理图传播69.5/76.2/88.3。作者配方支持成员与邻组关系及最终传播各自有贡献；不能直接归因于代码广播、某个群体粒度或外推本项目。Fig3显示分区比例增大后效果会趋平/下降；Fig4作者报告结构熵分区优于其他选择，METIS取效率折中，未视觉核具体曲线数值。论文Appendix B.2明确模型及粒度超参按数据集调节。未确认作者所有消融代码与公开main一致。
可继承的是群体可作为共同学习单位，学习到的参数可服务个体最终表示；群体内部、群体之间的关系是两种职责，不必用一个固定群体标签处理所有对象。与DCMSL保留其他真实节点负样本的节点实例任务并行组织、FOSSIL保留成员内部关系的集合任务、STAR集合直接读出对照。对本项目仍须保留含其他真实节点负样本的节点实例对比，不以替换传播、移除其他真实节点负样本或引入预测重建为默认创新。没有新增项目实验、未定题。


## R27跨方向补充核查：EMA更新方向与分区目标实现（2026-11-28）

本轮F方向从“节点实例对比任务与群体任务怎样共同组织”的角度重新检查了同一公开代码快照，确认以下额外实现细节。该补充不改变E-R4原研究归属，也不重复建立主文档。

### 1. 目标编码器EMA方向与论文算法相反

固定代码快照：chenx-hi/IGCL-CS@829891cade83063650770bdb9b0b369beb790e39，检查code/model.py与code/main.py。

论文Algorithm 1规定在线PCN编码器参数theta通过梯度更新，目标MLP编码器参数xi通过EMA更新：

\[
\xi\leftarrow \beta\xi+(1-\beta)\theta.
\]

公开代码中：
- encoder_target由encoder deepcopy初始化，并设置requires_grad=False；
- Adam更新model.parameters()时，target encoder没有梯度；
- update_moving_average()的循环顺序是zip(self.encoder_target.parameters(), self.encoder.parameters())，但实际执行ma_params.data = EMA(ma_params.data, current_params.data)，其中ma_params是online encoder参数、current_params是target encoder参数。

因此代码实际把online encoder向固定的target初始参数做EMA，而不是把target encoder向online encoder做EMA。encoder_target没有被该函数更新，保持初始化副本。这是明确的论文—代码更新方向差异；公开代码中的target node embeddings因此不是论文Algorithm 1描述的动态EMA目标。该判断来自逐行静态检查，未运行代码。

### 2. 分区数量与真实类别数

code/util/dataset.py调用partition(..., round(args.cluster * data.x.size(0)))；code/util/data_utils.py通过torch_sparse.SparseTensor.partition(..., recursive=False)生成METIS图分区。中型同配数据的分区数由每个数据集的partition ratio乘以节点数确定，分区输入来自图拓扑，不从真实类别数读取。Cora默认ratio=.02，约54个群体，而不是7类；CiteSeer .04，PubMed .05。

Dataset.to_train()将每个节点映射到唯一分区，并按分区大小赋值1/|P_i|，形成归一化稀疏成员矩阵P。coarse_g=P^T A P由原图和成员矩阵构造。训练forward只接收特征X、P和coarse_g，不接收y或num_classes；真实标签/类别数在下游划分与Logistic Regression中使用。

### 3. 社区相似矩阵与对角项

neg_score(h)直接计算归一化群体中心两两相似度h @ h.T / tau，未显式屏蔽对角线。coarse_g从带自环的归一化图计算，因此其对角线也可能非零，partition_score=coarse_g @ neg_score会包含本群体自身项。论文Eq.7以相邻群体集合N(P_i)表达群体邻居贡献；代码没有显式将coarse_g对角置零，不能直接假定其与“仅邻接的其他群体”完全相同。

### 4. 评价的测试隔离问题

code/main.py在每轮分类器训练后计算validation和test；当validation accuracy与validation loss同时满足更新条件时，使用final_test=max(acc_test, final_test)更新最终test值。因此最终报告可能在多个validation合格轮次之间按test accuracy取最大值，测试集参与了跨轮选择。论文正文写明冻结表示后训练Logistic Regression，但该公开实现不满足严格的验证选择后一次性测试协议。

### 5. 对F方向的关键意义

IGCL-CS提供一个有价值的对照：它用METIS分区比例避免真实类别数依赖，并把成员节点、群体中心及群体之间关系放入群体级目标；但它以群体中心竞争替代传统节点级负样本。与gCooL、DPCAC、SCGAT相比，这形成不同取舍：
- gCooL/DPCAC保留节点实例竞争，并另加群体关系目标，但原配置依赖K个社区/中心；
- IGCL-CS使用不依赖真实类别数的图分区，但没有传统其他真实节点embedding负样本；
- SCGAT预览描述node InfoNCE与node-community cross-entropy并存，但负池和K-means簇数均待核。

该比较仅用于理解已有方法的实际机制与适配边界，不构成新方法设计或项目训练授权。
