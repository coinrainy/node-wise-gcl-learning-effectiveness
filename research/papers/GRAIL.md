# GRAIL — Graph contrastive learning with balanced negative sampling
Xu, Wang, Chen, Chen, Li, Pan. Information Processing & Management 62(5), 104211 (2025). [正式DOI](https://doi.org/10.1016/j.ipm.2025.104211)、[出版社预览](https://www.sciencedirect.com/science/article/pii/S0306457325001529)。**部分已核：作者摘要/引言/方法预览和公开外围训练、编码、评价；关键选择和balanced loss缺失，全文未取得。** B-R6实质新增：原链接xushucheng-coder/GRAIL API返回Moved Permanently，仓库ID970406988元数据确认迁至[ccxu0226/GRAIL](https://github.com/ccxu0226/GRAIL/tree/a1e1f24dab7d44ac5bd55edeeb884042312dcf8d)，当前可见唯一commit a1e1f24d。历史[覆盖复核](../W005_B_COVERAGE_REASSESSMENT_2026-11-28.md)及W004的访问限制得到部分解决，不声称读到了缺失的核心实现。

## 学习问题与作者完整思想（已知部分）
作者针对不均衡图，认为大类负节点占据较多排斥作用；平衡anchor不足以解决此问题。出版社正式文章预览进一步明确：在增强视图表示上聚类得到伪标签；多头相似度同时考虑anchor—candidate及candidate—cluster centroid关系，并结合维度元素相关的混合概率分布；从每个非anchor伪簇等量选择hard negatives。正样本侧另用WL子图结构相似度结合特征相似度扩展多个高正确率正样本；最终采用balanced contrastive loss。作者声称该损失用于平衡不同负类别的梯度贡献。

因此GRAIL不只是“每个簇抽相同数量”：它还明确设计balanced loss，试图平衡各负类别的梯度质量。等量样本本身不自动保证梯度相等，真实作用仍取决于完整loss公式。该公式、数值表/消融和核心选择代码尚未取得，不能填补其具体梯度、簇数量设置、比例或实际更新。作者报告6个不均衡图的分类/聚类/链路预测，与16个baseline比较；伪簇非真实类，不将作者“梯度平衡”动机当已证明结果。

## 伪簇分组与balanced contrastive loss的证据边界（2026-11-28补充）

作者预览中所称的negative classes应结合其前文理解为增强视图聚类得到的伪标签/伪簇组，不能等同真实节点类别。作者明确提出两层机制：每个非anchor伪簇等量选择hard negative；再使用balanced contrastive loss，目标是平衡不同负伪簇对损失梯度的贡献。

这两层不能合并：等量采样只约束每组负样本数量，不自动保证每组进入InfoNCE后的梯度贡献相同。真正的损失层平衡需要核对不同伪簇是否分别归一、是否有组权重，以及正样本项如何参与归一化。出版社预览没有给出足以恢复这些细节的完整公式；公开仓库的sel_pos.py/sel_neg.py为空，loss.py中cont_loss调用未定义的bal_loss。因此不得把标准InfoNCE、其他论文同名balanced contrastive loss或一般的组均值公式补写成GRAIL的实际目标。

当前可确认的是作者提出了balanced loss及其梯度平衡目标；不能确认实际分母结构、组间梯度平衡程度，亦不能断言它形成了多个独立的分组对比损失。整体方法还同时扩展正样本集合，不能将作者整体结果单独归因于负样本机制。

## 公开实现实际能确认的框架
- [train.py](https://github.com/ccxu0226/GRAIL/blob/a1e1f24dab7d44ac5bd55edeeb884042312dcf8d/train.py)（30c30086…）每轮随机删边、属性列mask，各自输入共享两层GCN（2d→d，ReLU），原H1/H2送Sel_Pos(num_nodes,edge_index,hop=1,lamda)及Sel_Neg(num_clusters,epoch,device)，后者接收H1、pos_indices、H2和top_neg等；ELU两层共享projection得Z1/Z2，再以选择结果调用cont_loss，Adam更新。test读取原图未投影H，no_grad。train签名传y但该可见函数体未用y；不能由此认证缺失模块无标签依赖或论文真实训练协议。
- model.py（d1c029c1…）与GRACE相似，utils.comp_cent为sklearn KMeans，对candidates.detach().cpu().numpy拟合，返回伪标签和中心；实际何时调用/双视图组对应/是否更新仍未知。
- **sel_pos.py和sel_neg.py均为0字节**（empty blob e69de29…）；[loss.py](https://github.com/ccxu0226/GRAIL/blob/a1e1f24dab7d44ac5bd55edeeb884042312dcf8d/loss.py)只有cont_loss，调用未定义bal_loss，双向同ind_pos/ind_neg平均。train另import eval.node_classification，而eval.py无该函数。公开路径无法按所见直接运行；不自行实现缺失算法当作者方法。
- 默认仅Amazon-Computers YAML，CLI num_clusters=10（与该图真实类别数一致）、top_pos=10/top_neg=70、hidden2048、lambda=.7/tau=.2；多数实际读取CLI，YAML的tau=.7/epochs1000等不是一定使用。不能断言作者预训练独立选K；严格任务适配待核。eval.py原图H detach后L2归一，随机10/90、训练集内5折C搜索，20次探针；训练每20epoch打印test，未见显式test-based encoder selection，但作者最终选择和全部协议未知。未运行。

## 研究分析与可发展认识
假设每个区域取同样数量m，单个统一InfoNCE下组质量D_g=sum_{j∈g}exp(l_ij)，该组logit梯度份额D_g/(P+sum D_g)依然取决于分数分布。组内均值或分组独立目标也并不等同；这里是一般比较，不是补写GRAIL的balanced loss。若作者实际损失额外均衡组质量，应从原文核实。其重要资产是不同负区域的学习职责，可对比ImGCL整体参与均衡、DPCAC同组负降权、DCMSL节点/群体共同任务、RELGCL分组比较，以及W001简单覆盖/等预算反例。现有证据不支持基于GRAIL创新断言或严格合规结论，仍需后续全文/完整代码。

## 2026-12-01 R04补充核查：作者主分支实际文件、标签路径与线性评价

本轮通过作者迁移后的[ccxu0226/GRAIL固定主分支](https://github.com/ccxu0226/GRAIL/tree/a1e1f24dab7d44ac5bd55edeeb884042312dcf8d)重新检查文件树和核心脚本，补充以下事实：

1. **作者论文主张：** 从增强视图聚类得到伪标签；多头相似度同时考虑候选节点与当前节点的相似度、候选节点与群体中心的相似度；从每个非当前伪簇等量选择困难负样本。作者另提出balanced contrastive loss，目标是平衡不同负伪簇对节点表示梯度的贡献。正样本侧使用WL子图核和特征相似度选择多个正样本。
2. **核心代码仍不完整：** 当前固定主分支中sel_pos.py和sel_neg.py均为0字节；loss.py中的cont_loss调用未定义的bal_loss。train.py确实调用两种选择模块并将选择结果送入损失，但当前代码不能恢复其实际选择算法或balanced loss。不能自行补写一个分组CE后称为作者实现。
3. **预训练标签路径：** train.py的训练函数接收y参数，但当前可见函数体没有用y计算预训练损失。num_clusters是独立参数，默认10；未找到无标签选K流程。默认数据集Amazon-Computers有10类，不能据此认定所有实验都直接使用真实类数，也不能据此确认作者实现完全未知K。
4. **冻结评价路径：** eval.py从detach后的原图节点表示提取embedding，L2归一化后训练One-vs-Rest Logistic Regression；每次使用随机10%训练、90%测试，训练集内通过5折GridSearchCV选择C，重复20次。train.py每20轮调用评价用于打印，当前可见代码未发现以test结果选择encoder checkpoint的逻辑。该评价是冻结embedding线性分类，但数据划分不是项目当前固定协议。
5. **作者证据与实现证据：** 论文摘要/引言明确提出等量伪簇困难负样本和balanced loss；公开实现只能确认训练外围、KMeans中心工具和评价代码，无法确认核心选择与平衡损失的实际执行。论文方法主张和代码可执行性必须分开记录。

**对B×E研究的意义：** GRAIL已经明确将伪群体关系用于组织真实节点负样本，并且不仅控制每组抽样数量，还提出损失层梯度平衡。因此不能将“按群体组织负样本并平衡贡献”作为宽泛新问题。其与DPP集合多样性、DPCAC/DCMSL pair权重、MHGC多粒度pair权重的差异仍需按实际损失位置比较。