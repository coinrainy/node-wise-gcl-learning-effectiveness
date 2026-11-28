# S3-CL — Eliciting Structural and Semantic Global Knowledge in Unsupervised Graph Contrastive Learning
Ding, Wang, Yang, Liu, AAAI 2023, 7378–7386, DOI 10.1609/aaai.v37i6.25898. [正式原文](https://ojs.aaai.org/index.php/AAAI/article/download/25898/25670)、[扩展稿](https://arxiv.org/abs/2202.08480)、[官方代码@9064e03f](https://github.com/kaize0409/S-3-CL/tree/9064e03f59ac06d077eb26ca9ce239f331e8538a)。W005-E R3。**完整论文核心机制已核、公开主代码已核但不是论文完整对应实现**。正式稿可读正文§3–4、Fig1文字、Eq2–12、Alg1、Tables1–3；本轮PDF截图和arXiv PDF直开失败，未视觉复核图表，扩展附录中标签传播细节未核。不从代码名称推断论文。未运行。
## 研究思想与完整论文机制
结构传播尺度与全图语义群体是两种不同层次；目标是在一个共享表示形成过程中同时获得局部/全局结构和语义判别性，非多个独立空间拼接。
- 输入真实A/X；T为加自环对称归一化邻接。预先计算X^(l)=T^l X，l=1,...,L。共享轻量编码器 f_theta (论文Eq2为单层线性+ReLU)，每尺度H^(l)；两层MLP投影g_psi得U^(l)。Eq3以局部U^(1)与各高阶表示中的同一节点构成正样本对，采样其他真实节点的增强表示作负，文中说明分母含L-1个正与M个负；符号中l复用，不直接当作严格实现。保留其他其他其他真实节点负样本样本的论文原则。
- Eq4将原特征与不同传播阶混合后再编码H，而非拼接各阶H。字面式系数1/L、求和l=0..L（不是严格1/(L+1)均值）；应记原式并明确适配归一化，不将排版细节默默归为新机制。结构项经各尺度的投影与共享参数影响H，语义项直接作用于H。
- Eq5–6在潜空间从当前/动量编码表示构造原型：DPMM小方差近似，分配给平方距离最近中心；若最小距离超过阈值xi则创建中心，成员均值重估，迭代至收敛；K由推断形成，不是预置真实类数。论文称再用标签传播细化原型（伪标签非真实标签）；具体扩展附录未核。Eq10–11以H和所属原型点积为正，其他原型竞争，归一化后温度tau2。节点实例对比任务与节点—原型任务同时更新共享encoder。
- Eq12 L=gamma Lstr+(1-gamma)Lsem。Alg1交替E步推断原型/成员、M步优化编码器/投影后更新动量编码器；原型是训练参照而非最终类别输出。Fig1动量侧生成原型；论文未明确本轮所见主文的全部EMA超参/初始化细节。最终使用Eq4混合传播输入经冻结f得到投影前H，线性分类；聚类任务另用K-means评价。不是从两个分支读取表示。
## 实际实现差异
固定[main.py](https://github.com/kaize0409/S-3-CL/blob/9064e03f59ac06d077eb26ca9ce239f331e8538a/main.py)、[models.py](https://github.com/kaize0409/S-3-CL/blob/9064e03f59ac06d077eb26ca9ce239f331e8538a/models.py)、[dpmm.py](https://github.com/kaize0409/S-3-CL/blob/9064e03f59ac06d077eb26ca9ce239f331e8538a/dpmm.py)、[process.py](https://github.com/kaize0409/S-3-CL/blob/9064e03f59ac06d077eb26ca9ce239f331e8538a/process.py)、utils.py、evaluation.py静态阅读。
1. main直接process.load_data得到未经归一化/加自环的邻接；multi_scale_feature_propagation默认三步后把原特征及三次传播结果np.mean，未返回逐尺度表示。MLP(输入→512→200默认)加两层投影，forward只返回投影结果embedding。structural_contrastive_loss中u1=u2=embeddings，同向量自点积正，所有节点指数点积和为分母；真实异节点竞争仍在，但不含真正跨尺度/双观察，不做显式L2归一化，可能受范数影响。这不是论文Eq3。
2. 名为DPMMPrototypeInference的manager实际调用KMeans(n_clusters=args.n_clusters, n_init=20)，默认K=3，不是自动决定K。簇中心与伪标签在no_grad中算，作为常量输入同一投影embedding的语义loss；model.prototypes虽注册为参数但未被loss使用；manager.update对中心做EMA存储，但下一轮inference重新独立KMeans，未读EMA中心。没有动量编码器或动态簇数参与main路径。Lstr+Lsem等权。
3. models.py另有S3CL_Model及动量encoder/projector，dpmm.py另有动态中心实现；主脚本未导入/调用。不能将零散实现存在视为论文训练实现。models.py momentum方法依赖未初始化的self.m、projector输入维度用in_dim而接收out_dim，静态风险未运行。main读取data/<dataset>.txt及new_data目录，与所见文件清单不一致，预训练路径变量未保存/读取模型；没有完整冻结线性分类代码路径，evaluation.py主要聚类指标。因此不能原样当合规复现或确证作者表格使用该脚本。未断言代码在所有环境无法运行。
4. 论文无标签/类别数、其他真实节点负样本、冻结线性评估在机制层有依据。main默认K=3独立超参，不能说依赖真实类数；训练没有用真实标签做损失，读取标签供数据/评价；实际复现需重新实现论文路径及预先定义验证选参、固定最终测试。原始测试选择流程未充分核。下游聚类真实类别数/标签评价不等于预训练监督。
## 作者结果及评价
正式稿Table3（Cora/CiteSeer/PubMed）：w/o structural 83.3±0.3/73.1±0.2/80.0±0.3，w/o semantic 82.2±0.5/71.9±0.4/79.3±0.2，full 84.5±0.4/74.6±0.4/80.8±0.3；两项均有作者同框架正面依据。Table1作者全方法Cora84.5、CiteSeer74.6、PubMed80.8；按论文十次训练评价，不等于项目盲测复现或主脚本效果。Fig3为随传播步数的聚类准确率，不将其当节点分类消融；未复核独立原型推断、动量、所有归一化细节的消融。
## 可发展资产
值得继承的是不同层次任务共同作用于最终节点表示：投影空间维护节点实例区分，最终H直接获得语义群体任务。这与gCooL投影层两项、DCMSL同投影H的社区池化、FOSSIL实际融合读出不同；与项目H/Z直接H目标有真实组织联系（非等价）。动态原型不等于真类；可能反复强化早期表示划分、与实例竞争相互作用，待验证。不默认以改传播为创新（D001）、不围绕DP概率推导或K扫描做方法。论文双任务证据较好，代码需独立实现；若用户授权实验须使用同架构/同读出结构-only和简单原型对照，不声称代码修复本身是贡献。无新训练。


## R28跨方向补充：其他其他真实节点负样本样本按伪原型关系筛选（2026-11-28）

F方向R28重新对照AAAI正式PDF §3.2–3.3、§4.1–4.2，补充一个对W005-F很重要的精确机制：

- 论文明确说明，语义目标产生的伪标签Z也用于结构对比的负样本采样。对每个anchor，Eq.(3)的M个负样本从**被分配到不同原型**的真实节点中选择（正式PDF第7382页，§4.1）。
- 因此，S3-CL并非将所有其他真实节点无差别放入负池；它保留真实节点embedding作为负对象，但以当前DPMM伪原型分配过滤候选。它既不是群体原型替代节点负，也不是纯均匀全节点负池。
- 语义项Eq.(11)以节点表示对所属原型为正，所有推断原型进入softmax分母；该项直接作用于节点表示并更新共享encoder。它与结构项中的其他其他真实节点负样本样本承担不同判别职责。
- 作者节点分类评价写明采用linear evaluation，并在学习到的节点表示上训练独立Logistic Regression；不把这项作者协议夸大为已核实所有冻结/选参细节。

**对F-R28的意义：** S3-CL在论文层面同时具备DPMM未知K、基于不同伪原型筛选的其他其他真实节点负样本样本、节点—原型语义对比及线性节点分类评价，是目前最接近R28目标的既有完整方法之一。它并非本轮新发现论文，之前已在E分支建档；R28补足的是它与F任务组织及B负样本组织的交叉定位。公开main代码与论文方法存在既有文档所述的重大不一致，不能把代码视为论文的忠实复现。
