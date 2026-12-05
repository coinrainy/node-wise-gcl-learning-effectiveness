# PMGCL — Positive mining in graph contrastive learning

Guodong Zheng, Yongli Cheng，International Journal of Machine Learning and Cybernetics 17, Article 98 (2026-02-16)，[正式 DOI](https://doi.org/10.1007/s13042-025-02924-2)。历史C1-157已见摘要及Algorithm 1，非首次发现。**正式版部分已核：摘要/出版信息与Algorithm 1图；另外找到同名匿名审稿稿，完整目标来自该稿，不能将稿件公式和数字直接认证为正式版。** [匿名ICLR2025审稿稿](https://openreview.net/pdf/6753ab13c28315103230ec8b96aa4344180c217d.pdf)（题名、PMGCL/BMM、算法与正式页高度对应，但作者身份及最终版本对应未独立验证，PDF截图访问验证页阻塞，可读正文）。[正式算法图](https://media.springernature.com/m312/springer-static/image/art%3A10.1007%2Fs13042-025-02924-2/MediaObjects/13042_2025_2924_Figa_HTML.png)。正式全文订阅受限，官方代码未确认。

## 机制
正式Algorithm 1：每epoch两增强t1/t2，使用共享f得到H1/H2，epoch=E进行BMM条件概率计算；E前InfoNCE，E起选择k正集合、Eq12联合目标训练。正式摘要确认二分量Beta模型识别潜在真实正对。两类分量为正/负关系而非真实节点类别。真实标签/类别数不在该算法图输入中，不据此保证完整实际实现。

匿名稿§3.2–3.4、Eq1–12、Appendix C Algorithm1：用两个观察的节点表示归一化余弦（min-max）随机抽部分相似度拟合BMM，EM后验作为潜在正关系概率，正文§3.4明确整个训练仅拟合一次，附录说明每anchor抽100个相似度。排除自身再选top-k，额外节点的同/跨视图各1对，加原跨视图身份正形成2k+1对。匿名稿Eq9（按正文重建，印刷文本解析换行而截图未得）：令P为身份与选中k节点两视图的指数相似度总和，D为身份+全部非自身节点两视图指数质量，目标 −log[(P/(2k+1))/D]，Eq12双向平均。即真正的其余节点负仍留在D，选中项也不从D删去。固定k时除以2k+1仅给损失加常数，不等于每个正的log概率分别平均；联合正质量内高相似项更主导。固定集合/独立logit下，选中项的直接梯度 exp(l)(1/D−1/P)≤0，未选负为exp(l)/D≥0；不同于仅降权或排除。真实标签不可据BMM代理后验代替。仅明确一次拟合，后续是固定关系矩阵还是用固定BMM重估当前相似度与top-k仍未核代码；不宣称动态刷新或固定全程。GNN两层GCN，投影、EM数值保护、选择边界及实际最终读出未核；匿名稿Eq4文本方差缺平方疑似排版/提取问题，未认证原式。

## 关联与证据
与ProGCL相同家族估计器，但ProGCL主要按可靠真负×困难度赋权/构造难负，PMGCL将潜在假负转为联合正质量；与FD4GCL静态双信号额外正、GRAPE-pos联合质量、IFL逐正log-softmax软目标不同。并非全新BMM思想，不把转正当唯一研究方向。匿名稿§4.1称10/90下游划分与20次平均，未明验证隔离、独立encoder seed及严格冻结；正式版主表未得，不用匿名稿结果冒充期刊实验。后续重点核正式Eq9–12、实际关系刷新、消融与读出。无项目新训练。

## R3-6 R6前序关系与正式版本补充（2026-11-30）

### 正式发表信息与作者引用前序

正式版本为 **Positive mining in graph contrastive learning**，Guodong Zheng、Yongli Cheng，International Journal of Machine Learning and Cybernetics 17, article 98 (2026)，2026-02-16发表。Springer正式页面可见摘要、参考文献及Algorithm 1图像，但正文公式/完整实验仍为订阅内容；匿名ICLR 2025稿的完整公式不能自动当作正式版逐式事实。

正式参考文献明确包括：
- **ProGCL**：图上困难负样本学习；
- **NCLA**：基于可学习图增强的邻居对比学习；
- SimGRACE、DGI、MVGRL、GRACE/GCA等标准GCL基础；
- Beta分布及Beta-mixture应用文献。

### ProGCL是最接近的估计器前序，但两者改变的关系角色相反

ProGCL对当前节点与候选负样本的相似度分布拟合BMM，估计候选成为可靠真实负样本的后验，再用于负项加权或混合负样本构造。

PMGCL将BMM应用于跨视图节点对相似度分布，估计候选正关系的后验，并在warm-up后选择多个正样本。官方Algorithm 1图像确认：在指定epoch E拟合BMM，随后训练阶段依据估计概率选择正样本并使用新的对比目标。其主要发展是**把BMM估计从负样本可靠性转向正样本关系识别**。这是对ProGCL估计器的机制借鉴/角色扩展，不是ProGCL的直接完整算法继承。

### NCLA及其他正关系方法的边界

NCLA以拓扑邻居作为额外正样本；PMGCL依靠跨视图相似度分布和BMM后验选择正样本，关系来源不同。Node Similarity使用属性/PPR分布，IFL-GCL使用InfoNCE表示相似度和IOD排序假设，GCLPS使用拓扑与子图图核相似交集，WLGCL使用特征与WL结构相似交集。这些方法都涉及正样本扩展，但不能合并为同一“正样本挖掘”机制。

### 证据边界

正式Springer页面的Algorithm 1图像支持BMM在指定epoch拟合、后续用于正样本选择；正式正文付费墙阻止完整公式和逐项消融核验。具体损失公式、阈值/Top-k细节和最终读出仍以匿名稿为机制线索，不升级为正式版已逐式确认。未找到作者公开代码。不能把整体作者结果全部归因于BMM正样本选择，也不能把BMM后验称为真实类别概率。

## R3-6 R6：正式期刊版本与前序关系复核（2026-11-30）

### 正式版本可确认的内容

Springer正式期刊页面确认：**Positive mining in graph contrastive learning**，Guodong Zheng、Yongli Cheng，*International Journal of Machine Learning and Cybernetics* 17, Article 98，2026-02-16正式发表。正式页面目前可访问摘要、参考文献和Algorithm 1图，但完整正文公式及实验表格仍受订阅限制。

正式Algorithm 1图可确认的高层训练顺序：
1. 两次图增强、共享GNN编码；
2. 在指定epoch E计算节点对相似度并拟合BMM后验；
3. E之前使用InfoNCE；
4. 从E开始依据估计概率选择正样本子集，并使用论文提出的联合对比目标训练。

因此，匿名稿中“先warm-up、在指定epoch拟合一次BMM、后续用正样本关系”的总体描述得到正式算法图的支持。正式图并不能确认匿名稿Eq.9–12的每个符号、归一化、数值和实现细节完全未变。

正式参考文献明确列有ProGCL与NCLA。故二者属于作者正式承认的相关前序：
- NCLA用拓扑邻居作为额外正样本；
- ProGCL用BMM估计候选负样本的可靠性；
- PMGCL将BMM用于跨视图节点对的潜在正关系估计，并在warm-up后增加多正样本学习。

### 关系身份与贡献边界

**ProGCL → PMGCL：跨方法机制借鉴/估计器角色转用，不是直接算法继承。** 两者使用BMM并不意味着学习任务相同：ProGCL估计可靠负关系，PMGCL估计潜在正关系。正式参考文献确认引用关系，但没有证据说明PMGCL沿用ProGCL的完整算法或代码。

**NCLA → PMGCL：同一正关系问题下的不同解决方式与问题细化。** NCLA直接把拓扑邻居作为额外正样本；PMGCL不把所有邻居都当正，而是根据跨视图表示相似度的BMM后验选出正样本。不能称为NCLA的直接代码/算法扩展。

### 仍未核实

- 正式版Eq.9–12及附录是否与匿名稿逐式一致；
- 正式版的k、采样量、阈值、EM细节及完整消融数值；
- 作者代码及其是否实现正式Algorithm 1；
- 最终冻结节点读出和评价选择协议。

匿名稿的公式和实验数字仍作为版本受限的机制线索，不冒充正式期刊版逐式事实。未运行代码或实验。
