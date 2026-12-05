# SSD — Self-Supervised Distillation for Heterophilic Graph Representation Learning

## 身份与证据
Yuan Gao, Yuchen Li, Bingsheng He, Hezhe Qiao, Guoguo Ai, Hui Yan. IEEE TKDE 38(1), 631–644 (2026-01; online 2025), [DOI](https://doi.org/10.1109/TKDE.2025.3621758)，[作者机构题录/摘要](https://ink.library.smu.edu.sg/sis_research/11069/)，[同名公开实现](https://github.com/gaocodecell/DCGRL/tree/56e1da630c9e0c81352da3e5db614f2da39e24d1) README题名与论文一致。2026-11-28整理并补充核查。**部分已核：正式摘要、公开examples/main.py/models.py的完整主路径；正式全文、作者数值/消融、代码是否最终作者版本未确认，不从代码反推全部论文公式。** README列Cora/CiteSeer/PubMed/Computers/Photo及五异配图，另有hetemain/DualModel、GNNtoMLP路径，本轮未全核。

## 作者思想（摘要级）
TIB与FIB两个蒸馏块分别学习结构及特征不变性，各有teacher/student；正向匹配同节点，负向区分其他teacher/student及隐藏表示，交叉蒸馏连接任务，旨在缓解异配图表示坍缩。作者报告10图节点分类，未得原表，不能填数值或声称实际全部目标对应下列代码。

## 固定公开examples/main.py及models.py实际路径
- [main.py](https://github.com/gaocodecell/DCGRL/blob/56e1da630c9e0c81352da3e5db614f2da39e24d1/examples/main.py) blob6547e80a，预处理原图去重复自环后加self-loop；另建仅N个自环的图g，两路相同X（drop_feature虽定义但未在主循环调用）。构造同一Model（不是两套各自独立teacher/student），共享在线GCN、深拷贝EMA target与单层Predictor。每轮model(graph,X,tau1)和model(g,X,tau2)，GCN有邻域传播 vs 只自身传播，输出各自v/u/contrastive loss。真实标签及num_class被读取/打印，但不传入Model预训练构造或上述目标。
- [models.py L256–340](https://github.com/gaocodecell/DCGRL/blob/56e1da630c9e0c81352da3e5db614f2da39e24d1/examples/models.py#L256-L340) blobea4c8f09：target requires_grad=False，pos_score在线v经predictor归一化q，target u归一化；对真实图边计算s_{ji}=cos(u_j,q_i)/tau，在每个目标节点的入边上平均；g只自环时为同身份匹配。正目标为这些边分数的负平均。原图一阶邻居均承担正关系。
- 实际neg_score(v,u,graph,tau)：z=normalize(v)；R_i=Σ_j exp(z_i·u_j/tau)+Σ_j exp(z_i·z_j/tau)，含其他真实节点，但也含自身与邻居，u没有在此路径normalize。再对正边取mean_j log(R_i+exp(s_{ji}))，以负pos+该项均值作为loss。正分数使用predictor q与归一化u，R使用未投影z与原始u；不是统一余弦InfoNCE的同一分母，不称严格排除正例。另有neg_score_v2但默认forward不调用。若相似度高，真实异节点指数质量提高分母并形成竞争；不能把所有j都视为严格负标签。
- L=loss1+loss2+lambda(MSE(v1,v2)+MSE(u1,u2))。v1/v2共享在线encoder，MSE可更新它；u1/u2来自冻结target、输入X无梯度，故在所核路径中teacher MSE无参数反传，不等于双向训练teacher；teacher仍由EMA更新。此为静态梯度分析，未运行。optimizer Adam step后EMA .99默认。默认PubMed50epoch、hid/out2048、tau1/tau2=.75、lambda=1，非作者各数据正式配置。
- 固定epoch后chose_stu：一般同配图用原图online GCN输出，Cornell/Texas/Wisconsin用仅自环输出；get_embedding detach，未在评价前显式model.eval，模式相关行为需核运行。下游单线性LogReg、10次按类随机划分（约10/10/80）、500epoch，验证>=保留对应test，每轮计算test但未见encoder以test自动早停。10次probe不是10 encoder seeds；完整超参/正式协议待核。

## 与相关方法的关系和适用边界
公开主路径的两个观察具有不同的正关系，并通过共享在线编码器、共同真实节点竞争和在线MSE相互联系；target由EMA更新，MSE对target输出不产生参数梯度。与MERIT的online/target跨网络对比、GraphECL的GCN/MLP异构角色、LCN的层次表示比较及GTCA的双编码器共同关系判断不同。摘要中的双蒸馏块不能直接等同于当前可见的共享模型实现。异配学习动机及其表示坍缩结论不能直接推广到一般同配属性图。正式全文和消融未获得，未复现。
