# SUGRL — Simple Unsupervised Graph Representation Learning

Yujie Mo, Liang Peng, Jie Xu, Xiaoshuang Shi, Xiaofeng Zhu. AAAI 2022, 36(7), 7797–7805. [正式论文](https://ojs.aaai.org/index.php/AAAI/article/view/20748)，[PDF](https://cdn.aaai.org/ojs/20748/20748-13-24761-1-2-20220628.pdf)，[固定作者代码 367271f7](https://github.com/YujieMo/SUGRL/tree/367271f73770f759d70fe6f41d15e84b9365397b)。W005-B R9，2026-11-28。**论文核心机制及同配小图公开主训练/模型/参数/读出已核，未运行。** 核 Eq1–12、Fig2/3、Table1–3；PDF页图索引2、3、5。实际代码 train.py（ca880e97…）86–158、169–352，models/model_SUGRL.py（12cf1cfa…），args.yaml，data_unit/utils.py。未审全OGB训练/链路预测/聚类分支。 

## 完整学习方式
作者用较低成本的多重距离比较替代双增强和学习判别器。论文MLP对原属性X产生anchor H；GCN(A,X)与MLP共享W，产生同节点结构正H^+；采样一阶邻居的H均值构成第二正H~^+。按行置换H生成真实节点负H^-，不是重新编码一张打乱属性图或混合负。以相同anchor、不同正关系建立两个triplet目标，共用随机真实负集合；结构正目标另有相对距离上界。论文Eq8/9为平方L2距离，Eq11为负距过大时的hinge（同结构正的相对间隔）。总L=ω1 L_S+ω2 L_N+L_U。无真实标签/类数参与所读原文目标；latent classes仅为理论语义说明。作者使用DGI式线性评价。

## 公开小图路径（与论文分开）
- get_dataset：A+I对称归一，X按L1行归一化；为小图先密集构造A+I再to_sparse。SUGRL_Fast的forward仅一次MLP(F.dropout(X))得h_a，结构正h_p=A_norm·dropout(h_a,.2)。**不是逐层独立GCN与MLP共权运行**，而是在MLP输出上一次传播。没有projector。预建100份邻居索引（按稀疏行内顺序循环而非每轮独立均匀随机），包含A+I的自环。每epoch取epoch、epoch+2/+4/+6/+8的5组索引求h_a平均作h_p1，度低时会重复成员。每epoch K=NN组np.random.permutation(N)在同一h_a取负；未排除自身、邻居或相同语义；不是不同类型的负采样池。
- 代码实际 d_s=pairwise_distance(h_a,h_p)，d_nbr=pairwise_distance(h_a,h_p1)，d_k=pairwise_distance(h_a,h_a[permutation_k])，**非平方**。设a=margin1,b=margin2。两个下界项分别 Σ_k mean_i relu(d_s−d_k+a)、Σ_k mean_i relu(d_nbr−d_k+a)。上界项 (1/K)Σ_k sum_i relu(d_k−stopgrad(d_s)−a−b)。总损失按w_loss1/2/3相加，Adam。两下界没有除K、上界没有按节点平均；不同K、N及配置权重改变相对尺度。上界阈值的d_s停止梯度，而负距仍通过anchor/key共享模型可微；不能说上界直接把结构正拉近。原文Eq11未注明该stopgrad。三者是不同实际学习要求，但共享的负池不是互补负集合。Cora K4,a=.8,b=.2,权重10/10/1,500轮配置,512→128；CiteSeer K5,a=.8,b=.4,5/5/1,100轮,单层128；PubMed K3；Photo K1（a=.9,b=.9,100/100/1），Computers K5。Photo只有一负也能承担多任务，不能将整篇论文价值称为多负互补组织的实证。
- embed()读h_a、h_p=A_norm·MLP(X)均detach；主分类**用h_p再逐行L2归一**，非MLP或三路concat。此读出与GraphECL的原图MLP不同。预训练循环开始到epochs+1含端点，最终固定时点评价；分类两次固定训练长度探针，Cora/CiteSeer/PubMed公开mask，Photo/Computers逐真类10%train、余test。实际下游分割在训练前读取真标签并调用random.sample，虽不进入pretrain loss，仍须将分割与随机流从预训练隔离后才认证项目硬约束；作者模型宽、K和三目标未见使用真类数。未核全部超参选择/独立seed及论文一致性。仅静态检查。

## 实证与独立分析
Table1 GRACE/SUGRL Cora83.1/83.4、CiteSeer72.1/73.0、PubMed79.6/81.9、Photo91.9/93.2；Table3 Cora/CiteSeer/Photo: L_S only73.8/71.7/91.0；L_N only78.1/71.8/79.7；L_S+L_N78.5/71.9/91.6；完整83.4/73.0/93.2。作者报告五次随机种子、grid search、DGI线性协议，具体测试隔离待核。Table3是作者消融，不证明不同负成员相互互补；上界相对间隔并非绝对距离上限，若同时放大d_s和d_k，差值仍可能在区间。相对尺度与共享模型共同决定效果。
固定参照距离且将d_k视为单变量时，两下界要求d_k≥max(d_s,d_nbr)+a，上界要求d_k≤d_s+a+b；若d_nbr>d_s+b则三者不能同时为零，完整共享表示训练仍可能改变参照和负距。由此看出“多任务”不是简单加两个相似目标：必须分析共同满足条件、权重、归一及最终H。此为独立静态分析，非作者或项目新实验。

## 研究价值
与SimGRL单triplet的停止条件、GraphECL跨模型不同真实负分区、RELGCL跨距离集合相对要求、C2F同真实负不同关系目标、NCLA邻居指数质量共同参与对照。可以发展从不同参照/比较要求继承的完整学习方式，不必把SUGRL直接改造成多组负、固定底座或再加margin。原法保留真实异节点负机制（采样，偶然自身），不保留普通双视图身份NCE；项目若采用需明确传统负要求与下游隔离。无新训练、正式选题或分类收益。