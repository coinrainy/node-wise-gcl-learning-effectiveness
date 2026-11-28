# CDLG — Contrastive Disentangled Learning on Graph for Node Classification

Xiaojuan Zhang, Jun Fu, Shuang Li. IEEE CYBER 2023, pp.23–28, [DOI](https://doi.org/10.1109/CYBER59472.2023.10256657). [作者预印本 arXiv:2306.11344](https://arxiv.org/pdf/2306.11344)、[固定代码32b1c1f](https://github.com/xiaomi4356/CDLG/tree/32b1c1f7750c610f2e351968cc8ef76f809602b6)。W005-E R11。**核心预印本、作者实验及公开主训练/损失代码已核；正式出版社PDF未单独取得，未运行代码。** 复用历史[第三阶段A路线综合](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/PHASE3_A_SYNTHESIS_2026-11-26.md)及机制索引中的代码疑点，本轮核v1关键截图及真实梯度路径，不算首次发现。

## 完整框架（原文）
输入普通属性图X,A。依DisenGCN思想，节点属性经各通道线性变换、激活/归一化得初始向量z_{u,k}，每个节点同样的K个通道（K为因素数量，不是真实类数）。对每个邻接关系u→v，按当前接收方通道向量与邻居初始通道向量的相似度沿通道轴softmax，得到p_{uv,k}。式2–3用初始自身表示加权聚合各邻居再归一化、迭代更新通道；不同邻居可以对同一节点的不同通道贡献不同权重。该路由是表示形成机制，不等于从原图发现了K类真实语义。两个随机边/属性mask观察使用共享encoder。
- Node Specificity (NS)：同节点同通道跨观察为正，置换节点的对应通道为负；学习真实个体区别。不是常规全量InfoNCE，而是判别式采样对比。
- Channel Independence (CI)：同节点的不同通道跨观察形成另一类负关系；意图避免通道学习重复。原文式5/6排印的1−log D与标准−log(1−D)有差别，且正文cos判别器未完整说明概率映射；不能按字面认定为实际BCE或替作者补正确公式。代码如下。
- 三类关系共同更新同一encoder，无独立投影/融合训练目标；最终拼接K通道为节点向量并做冻结线性分类。实际通道形成既有共同图输入、跨通道路由竞争，又有不同负关系组织；不是独立训练K个互不关联模型。

## 实际公开实现
[model.py](https://github.com/xiaomi4356/CDLG/blob/32b1c1f7750c610f2e351968cc8ef76f809602b6/CDLG/model.py)、[main.py](https://github.com/xiaomi4356/CDLG/blob/32b1c1f7750c610f2e351968cc8ef76f809602b6/CDLG/main.py)、[utils.py](https://github.com/xiaomi4356/CDLG/blob/32b1c1f7750c610f2e351968cc8ef76f809602b6/CDLG/utils.py)。
- 一个Linear输出K*d，切分后L2归一化，无论文式显式激活；z=x[src]预取，c=x，循环先算cos/dot路由softmax，再c.index_add_(0,trg,weighted z)，分通道归一化。后续迭代累加上一次c，而非每次重新从初始自身z开始；第一步别名/in-place可能有autograd兼容风险，未运行，不断言代码必报错。两增强view在训练循环之前生成一次，非每epoch重新增强。
- 主路径调用cos_loss：P=Σlog sigmoid(cos(同节点同通道))。每轮m次全节点randperm采样其他节点作为负样本，各通道同索引；NS=Σlog(1−sigmoid(cos))。另n次randperm(K)采样同节点跨通道负；固定点/原索引没有排除，可能出现正例碰撞。默认m=10,n=4。保留其他真实节点负样本，但负样本池为随机采样子集，并非全图节点实例负样本池。无真实标签进入loss，类数nclass只用于下游LogReg。
- **关键实现差异：** cos_loss及未使用的pretext_loss在CI循环内每次覆盖neg_intra_loss，然后加上NS循环中遗留的变量loss，最终得到 −[P+(1/m)ΣNS_t+(1/n)(CI_last+NS_last)]/(N K)。不是完全没有CI梯度，而是仅最后一次跨通道负项保留，并额外混入最后一次NS负项；其余CI采样不累积。不能把公开结果当论文中完整CI目标已实证。
- 默认K=5,d=32（160维），routit=4，固定200epoch，按无标签loss保存最优（在对应optimizer.step之前保存）；原始图eval/no_grad取得拼接H。一个encoder后默认10次LogReg训练（同Planetoid划分而非10独立预训练），val最高保存头再test；外部超参开发未核。设备表达式gpu>=−1总走cuda:1（默认−1），正seed分支固定356，均为公开代码可运行性/复现注意点，未执行或修复。

## 作者证据及研究价值
arXiv v1 Table II：Cora/CiteSeer/PubMed CDLG82.5/73.6/81.5，GRACE80.0/71.7/79.5，MVGRL82.9/72.6/79.4。作者提供通道数、负采样及可视化分析，但未取得NS/CI各自去除的匹配消融；不是同容量严格隔离通道目标的因果证据，公开CI路径还存在上述实现差异。不能声称通道独立性已被作者结果充分证明。
可继承的研究思想是同一个节点的各表示通道可组织不同关系、节点区别与通道区别可由不同任务承担。与SMDGCL各通道共享节点关系、ASPECT的节点门控、MHGCL-HA的不同hop配对不同；需验证最终分类，而非将独立/低相关或更复杂路由本身当贡献。保留真实传统节点负及任务边界，不默认重启传播、增强或纯几何正则研究。无新实验/选题。
