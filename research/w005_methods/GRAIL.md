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