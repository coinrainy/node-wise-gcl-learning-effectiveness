# Enhancing Contrastive Learning on Graphs with Node Similarity
KDD 2024（题录沿用既有核查），arXiv:2208.06743。状态：F1补核正式题录（DOI 10.1145/3637528.3671898）、早期预印本原文/消融及作者官方仓库GRACE+/GCA+主代码、读出；正式ACM全文版本差异仍待核，未运行。2026-11-28从已有研究整理。
来源：[预印本](https://arxiv.org/abs/2208.06743)、[W003 R8](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w003-open-gcl/research/W003_R8_EVIDENCE_AND_COMPARISON_2026-11-27.md)、[B-R1 §3.2](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/4819ef29015c0f2407ccb4c31e794acf03d2b6d2/research/W005_B_R1_NEGATIVE_SUITABILITY_HARDNESS_UTILIZATION_2026-11-28.md)。

## 研究问题与思想
节点身份对比将其他节点作为实例竞争者，但图中属性和结构关系可提供额外相似性证据。作者不是简单地屏蔽相似负，而是分别构造正向与负向关系，使相似性参与两种学习作用。

## 已知的完整框架与作用
原始X计算属性余弦，原图A计算PPR或PPR行之间的余弦；这些关系来源可以在当前编码器之外建立。以图的多观察编码和节点级对比为基础，原节点身份关系仍是学习框架的一部分；原文§3.3–3.4分别对关系进行正/负权变换并进入完整目标。原关系高不必然意味着该节点只作为正或完全没有负作用；两个权重不是互补概率，不能自行把dense软正权转为mask。关系依据改变节点吸引和排斥，模型在这些目标下学习表示；原始图关系与学习表示可能相关，非独立语义oracle。
当前整理不补写未经充分核对的精确编码/投影结构、所有公式归一、训练更新和最终读出；后续若选择完整框架作为方法发展起点，应回原文及代码逐项确认。保留传统节点负、标签/类数与冻结评价的细节也以核查版本为准，不将论文名称当任务适配认证。

## 实验、边界与发展
此前报告未在本轮重新核对完整作者表格和消融，暂不补报数字。可复用的是来自X/A的关系依据及其独立正负职责，区别ProGCL基于当前表示可靠性、GRAPE自表达关系和NML学习负度量。对一个近似节点，减少排斥与增加吸引在损失和梯度上不同；W003统一鲁棒正目标已能解释主要收益，不能把新增关系吸引或条件化直接当独立贡献。未来优先核真实节点目标、权映射及作者消融，比较成熟角色调整方式；不恢复旧多正候选或宣称已证新收益。

## B10-F1 正式题录、预印本与作者主代码补核（2026-11-28）
[KDD 2024](https://doi.org/10.1145/3637528.3671898)，[作者官方实现固定38bc4549](https://github.com/frankhlchi/SimEnhancedGCL/tree/38bc454925786c3d2543e39a3a291c153717f80d)（作者主页链接定位）。[2022预印本PDF](https://arxiv.org/pdf/2208.06743) §3.3.1–3.4 Eq16–19、§5.2/5.4 Table2/4，已核PDF第4、5、6、8页截图。ACM正式全文403；下面分开记录，不能假定两版本一致。Graph-MLP+是半监督端到端路径，不作本项目合规底座。

**预印本机制**：原属性余弦与图结构PPR值或PPR行余弦，按均值比例统一量级并线性混合；T(S)=exp(S/tau_p)−1、D(S)=exp(−S/tau_n)，正负估计独立归一（Eq19），非互补概率，作者希望正保守、负可更积极调整。Eq18分子为加权指数和，分母身份正及加权真实负指数和；两权参与同一学习过程而非硬性分离正负集合。

**实际公开实现**：核GracePlus/model.py(blob 8f2223b0)、train.py(b6679777)、propagate.py(7f78cfb1)、eval.py(33c931a5)，GCAPlus/pGRACE/model.py(80098c2f)、train.py(fae7484c)、propagate.py(3bd10ff9)、pGRACE/eval.py。训练前原图X/A固定预计算：APPNP(20,.1)扩散节点ID单位矩阵，非真实类别onehot；虽然函数传labels、读取len(labels.unique())，后者变量m未使用，身份矩阵只用节点数。特征余弦F，PPR矩阵A'，r=mean(A')/mean(F)，S=(1−beta)A'+beta*rF。负权W−=exp(−S/tau_n)对角0、每行归一至和N−1；正权W+=exp(S/tau_p)−1（上界clamp、nan_to_num、对角至少1），每行归一至和1（有限非零情况下）。负S可能使W+负，均值零及数值保护不保证一般有符号属性图稳定，不能自动视为概率。权固定缓存，不在线拟合。
双增强（GRACE随机、GCA自适应），共享GCN/ELU两层projector。dense semi_loss令r,b为两种视图的余弦除温度，D=exp(b_ii)+Σ_{j≠i} W−_ij[exp(r_ij)+exp(b_ij)]，Q=exp(Σ_{j≠i}W+_ij r_ij)+exp(Σ_j W+_ij b_ij)，L=log D−log Q，双向平均。注意Q先汇聚logit再exp，与预印本Eq18的加权exp和不同；D仍含所有非零权真实负，同节点还可进入Q，两权不是硬性互斥；Q/D不应未经证明当标准归一概率。固定权、非对角某一view logit的直接梯度=W−exp(l)/D−rho_view W+，rho_view为对应Q分量/Q，净作用可拉近或推远；不等于仅从分母去除假负或增加逐正log-prob。batched_semi_loss随机抽anchor行、全列候选，Q把同视图对角在指数后扣减，非dense中先移除对角，公式不等价；GRACE+的PubMed/DBLP使用5000，GCA+的CS/Physics 1024；其他所核路径dense。未运行验证。

**读出与评价**：GRACE+最终f(A,X) detach+L2归一，随机10/10/80，训练集内5折C搜索，3次重复同划分，Cora run脚本30个预训练seed；GCA+预训练每100epoch评估，末轮评估，原图H detach、LogReg，验证集最佳对应测试；每次rand:0.1代码重新抽划分，传入preload_split但rand分支未使用；WikiCS20官方划分。训练过程读取测试指标、NNI上报(val,test)元组，超参选择是否隔离未核；不能认证严格测试隔离。类别数用于下游线性分类，不认定真实标签参与预训练目标；若严格实施需移除未用类别信息及训练阶段测试输出。

**作者预印本Table4（ACC%，非正式版逐字核对）**：
| 方法 | Cora | CiteSeer | PubMed | DBLP |
|---|---:|---:|---:|---:|
| GRACE |82.56|71.23|86.12|84.43|
| +P |83.59|71.53|86.41|84.76|
| +N |83.20|72.19|86.31|84.89|
| +G |83.19|71.40|86.34|84.55|
| +F |82.71|71.90|86.11|84.65|
| +P+N |83.62|72.26|86.45|84.77|
Table2 GCA→GCA+ Computers87.49→88.15、Photo92.03→92.52、WikiCS76.46→78.64、Co-CS92.73→92.82。原文称两权有互补性，但DBLP仅负权更高；不能将早期表格效果视为当前不同实现的复现。实际净作用与相似权设置、共享模型和真实负池相关。该方法直接支持研究假负不必硬分配单一角色；独立正负信号和不同聚合方式是已有先例，不是新方法贡献。无新训练。

## R3-6前序关系补充（2026-11-30）

2022预印本Related Work明确将Node Similarity置于GRACE/GCA等节点实例InfoNCE、DCL假负偏差修正及Supervised Contrastive Learning多正样本研究背景下，并讨论Graph-MLP等邻近方法。作者提出的理想目标是：当前节点的分子应包含所有语义正样本，分母只包含真正的负样本；但真实标签只用于定义不可实现的理论理想目标，不作为实际预训练监督。

实际新增是使用属性相似与PPR结构相似共同估计anchor条件的正、负节点分布，再通过重要性采样逼近该理想目标。它不只是删除高相似负样本，也不只是将邻居增加为正样本。

与IFL-GCL的关系：两者都试图从关系信息恢复潜在正样本，但Node Similarity使用原始属性/PPR，IFL-GCL使用InfoNCE训练后的表示相似度；当前没有证据确认直接继承。与GALE相比，Node Similarity保留连续anchor条件分布和InfoNCE，GALE使用结构/属性等价交集及成对目标。

证据边界：本轮确认的是2022预印本的前序关系；KDD 2024正式ACM全文仍不可访问，不能默认正式版与预印本逐式、逐项消融完全一致。固定作者代码及评价边界按原文档保留。


## R3-6 R6：KDD正式版本题录与证据边界（2026-11-30）

KDD 2024官方Research Track页面、作者Yao Ma的正式出版物列表及DBLP记录确认正式论文题名为 **Enhancing Contrastive Learning on Graphs with Node Similarity**，作者Hongliang Chi、Yao Ma，发表于KDD 2024，页456–465，DOI 10.1145/3637528.3671898。

较早的arXiv:2208.06743版本题名为 **Enhancing Graph Contrastive Learning with Node Similarity**，作者和研究主题相同。正式版题名有变化，但不能据此推断公式和实验未变。

本轮对前序关系的具体机制分析仍以2022预印本可读全文和作者官方GRACE+/GCA+代码为依据：DCL与监督对比学习提供去偏/多正关系背景，GRACE/GCA是节点实例对比基础框架，Graph-MLP等为邻近方法。正式KDD 2024 ACM全文当前无法访问（出版社页面403），所以正式版Related Work、公式、消融和代码差异未能逐项复核；预印本公式和表格不能冒充正式KDD版结果。

**资料隔离说明：** 本次补充只使用2022 arXiv原文、KDD官方会议页面、作者正式出版物列表、DBLP题录和作者公开代码，没有使用W003或其他W001–W004历史研究内容。原方法文档中的历史链接仅保留为既有来源记录，不作为本轮判断依据。

## R3-6 R7补充：KDD 2024正式版本状态（2026-11-30）

KDD 2024正式发表题录/出版社入口已确认，但本轮定向检索仍未取得可逐页核查的ACM正式全文或作者最终PDF。因此当前前序关系和完整机制判断仍以2022预印本全文及固定作者代码为依据。不能把预印本的Related Work、公式、消融和实现未经核对地称为KDD最终版事实；正式版与预印本的差异继续保持未解决。当前可确认的是论文身份与正式发表状态，不是最终版逐项机制。
