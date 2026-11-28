# ID-MixGCL — Identity Mixup for Graph Contrastive Learning
IEEE Big Data 2023；[作者预印本v2](https://arxiv.org/html/2304.10045v2)，arXiv:2304.10045v2，2024-01-17，作者Gehang Zhang等。状态：完整原文核心方法/Algorithm1/主要结果已核；正式发表版逐项差异、官方代码与冻结评价细节未核。2026-11-28。
来源：v2 §III-B–F Eq8–19、Alg1，§IV-B–D TableIII/IV/VII、Fig5；[IEEE会议程序](https://bigdataieee.org/BigData2025/files/BigData2023_ProgramSchedule.pdf)列为regular BigD333；[W004 R7原文记录](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/b829864243e9dfaef7245a56f22740ebae77555b/research/W004_SHARED_MEMBER_CONTRAST_DEVELOPMENT_R7_2026-11-28.md)、[W005历史R2](../W005_R2_SHARED_COMPETITOR_TASKS_2026-11-28.md)。本轮无版本号HTML/PDF及指定PDF访问失败，成功取得v2 HTML；未获得可认证作者实现，不声称已审计代码。

## 作者问题与学习组织
作者认为图扰动可能改变语义，硬身份学习并不一定总适合增强后的对象；采用输入表示与身份目标同步混合，避免将混合对象强制对应单一身份。目标是更细粒度的节点/图表示，身份软目标不是真实类别概率。
A/X→两次删边与属性mask→共享两层GCN得H1/H2→一侧编码后表示混合→共享两层MLP投影。以i及选定j为例，H'_i=λH_i+(1-λ)H_j，P'_i=λe_i+(1-λ)e_j。随机策略在batch选成员；CutMixup按Bernoulli维度掩码替换表示、目标仍用λ；LocalMixup用L2寻找近表示。算法1随机策略从Beta(α,α)采λ并max(λ,1-λ)，random permutation允许不动点；若i=j则退化为原身份。实际有限掩码的替换比例未必严格等于λ。混合发生在编码后投影前，不是修改原图上的真实标签。
Eq19以混合侧投影为query，对另一视图N个真实节点归一softmax，目标为P'，可用λ CE(i)+(1-λ)CE(j)实现。两个来源节点在附加的混合身份任务中为软正，其他N-2个真实身份为负；原文/Alg1没有另加一套未混合GRACE全图同/跨视图目标或明确反向任务。共享编码器经混合侧与另一侧共同Adam更新；算法点积/温度，原式sim，未将归一或平均方式补成未核代码事实。对softmax logit的梯度p_k-y_k，两个软正的当前梯度也可能有排斥方向，不代表永久同类；线性混合query梯度按份额回到两成员，不能证明自动学习共同/独有语义。

## 证据、任务边界
TableIII GRACE与ID-MixGCL分别为Cora83.3/87.1、CiteSeer72.1/75.4、PubMed86.7/88.2；TableIV Photo92.53/95.69，Computers87.80/88.40。作者§IV-B3明确基线数字引自原论文而非统一复现；不可当同配方增益。TableVII双观察/单观察Cora87.1/84.9、CiteSeer75.4/74.7，表明观察组织也有影响，不是仅软标签消融。Fig5/历史原文核：Cora LocalMixup较好、CiteSeer RandomMixup较好；近邻混合不普适占优。v2 §IV-B2说预训练表示+L2逻辑分类，但又使用fine-tune措辞，未明确编码器参数完全冻结、读出H还是Z及完整划分/验证选择；无代码不作严格认证。无真实标签/类数参与算法1，真实负机制保留；评价需重新核或按项目协议实现。没有新训练。

## 可继承资产
这是将负角色与比较任务共同改变的直接成熟GCL先例，区别M-Mix单一硬身份与ProGCL额外负key。W005历史R2混合query/软身份已被此工作直接覆盖其基础机制，保留H/Z组合差异但不恢复旧候选或声称近邻混合身份首创。研究空间可以是不同真实关系在不同任务中承担不同要求，不必使用混合；若从此框架发展，需与原身份、随机混合、局部混合及等容量任务比较，而非只改系数或额外损失。