# GraphTP — Topology Reorganized Graph Contrastive Learning with Mitigating Semantic Drift
Jiaqiang Zhang, Songcan Chen, Pattern Recognition 2025, DOI [10.1016/j.patcog.2024.111160](https://doi.org/10.1016/j.patcog.2024.111160)。**原文核心机制及实验已核，正式期刊全文和官方实现待核。** [作者arXiv v1](https://arxiv.org/html/2407.16726v1) §4 Eq2–16/Alg1、§5.3–5.6/Table3/6/7，复用历史A/B核查，区分2024预印本与2025出版。定向搜索未确认作者代码，不宣称不存在。

## 完整框架及实际角色
作者同时应对图观察改变语义、所有异节点视为负的语义偏移。原图A/X与重组图A_T/X构成两路观察：F版用原始属性余弦top-k构图，T版对归一Laplacian做U Λ^α U^T后逐节点取高权邻居；两者是替代版本而非必须同时使用。随后各用GCA式特征mask/删边；同一两层GCN生成Z1/Z2。原文f直接表示比较空间，投影头是否存在、最终实际编码输入没有源码认证；预训练后embedding用L2逻辑回归。
Warmup使用标准同ID跨视图实例对比；后续K-means对全节点当前表示生成K个原型c。Eq10–11按簇浓度ξ_c调节原型点积分数s(z,c)=z·c/ξ_c；ξ为簇内到中心距离和除以簇大小×log(簇大小+ε)。anchor原型c(z)取该调节分数最大项，不一定是普通KMeans的原硬标签。每候选j保留概率p_ij=1−softmax_c[s(z_j,c)]_{c(z_i)}，Bernoulli筛选实际异节点。Eq15/16以原跨视图身份正和筛后真实负指数分母双向平均；所有节点仍是anchor。原型**用于负关系筛选，不直接作为负key**；没有显式原型对比、每簇均衡预算或独立组分母。候选集合B(v)原文未完全明确定义同/跨视图分别如何计入，不补写为精确GRACE分母。原型重算频率、零浓度/空负池保护、同ID排除待实现。Alg1文字warmup而条件印E<T'，gradient ascent to minimize也不一致；不从排版猜执行。K固定100，Table7为10/50/100/200，不是用真类数。真实标签未出现在所读预训练步骤；冻结及原图读出实际路径/验证选择待核。

## 作者证据
Table3 ACC：GRACE→GraphTP-F/T（Photo92.53→93.69/93.72，Computers87.80→89.93/89.54，CS92.95→93.81/93.30，WikiCS78.31→79.01/79.07，CiteSeer72.1→73.8/74.1）。不是全部图最佳，WikiCS COSTA-MV79.12。Table6/Fig4有Graph/GraphP、两种拓扑版及各自+prototype筛选。作者明确拓扑增强贡献比负筛选更大，不把整方法增益归给负学习。Table7 K变化相对稳定；如Photo93.33/93.54/93.69/93.46。作者实验非项目复现；划分沿前作，独立encoder seeds及严格选参未确认。

## 关系与发展价值
与GDCL的硬同簇排除、DGCL-PU原图倾向、GRAPE自表达关系、GRAIL跨簇均衡思想对照。用原型相对分数决定真实负参与并不等于均衡区域：各非anchor簇的期望数量仍与候选数及p有关；在固定表示下期望指数负质量为sum_j p_ij exp(l_ij)，不是各区域相等，随机分母也不是直接以该期望代替的同一损失。不是声称实现有此问题。学习资产是全局多原型相对关系参与普通实例竞争，保留与表示形成的联系；不默认改图增强、聚类方法或硬top，不凭作者数字认定本项目收益。
