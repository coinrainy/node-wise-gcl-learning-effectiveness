# GBNS-GCL — Granular Ball-Guided Negative Sample Selection for Graph Contrastive Learning

## 基本信息

- 作者：M. Li, J. Wang, G. An
- 会议：2026 9th International Conference on Computer Information Science and Application Technology (CISAT 2026), pp.495–500
- DOI：[10.1109/CISAT71030.2026.11682350](https://doi.org/10.1109/CISAT71030.2026.11682350)
- 证据状态：目前仅取得第三方文献数据库中的题录和摘要转述；未取得 IEEE 正式摘要页、论文全文、附录或作者代码。以下内容不能视为全文核实。

## 摘要级方法轮廓

可见摘要转述称，GBNS-GCL 使用可学习 granular balls 表达层次语义，并以其指导负样本选择：
1. 通过聚类将节点划分为语义一致的 granular balls；
2. 引入跨视图 granular-ball 分布一致性约束；
3. 联合优化 granular-ball 级和节点级对比学习；
4. 节点级对比采用边界感知负样本选择，选择远离 granular-ball 中心的节点作为困难负样本。

## 尚未核实的关键细节

目前无法确认：
- granular balls 的生成、层次划分及更新算法；
- granular-ball 级与节点级目标是共享一个分母，还是两个独立损失；
- 负样本是否为真实节点表示，是否保留传统节点级负池；
- “远离 granular-ball 中心”如何结合锚点表示与正样本关系；
- 聚类数量是否使用真实类别数；
- 无标签预训练和冻结节点分类协议；
- 作者实验、消融及实际训练代码。

## 对当前研究的意义

该工作是当前节点—群体与困难负样本融合研究的直接近邻：摘要已经同时提到 granular-ball 级学习、节点级困难负样本和跨视图群体分布一致性。因此，不能将“群体学习与困难负样本联合”本身作为本项目的宽泛创新点。

本项目当前混合对象方法的待核差异应进一步具体化为：
- 群体成员是否作为一个 pooled group key 进入节点级比较池；
- 群体键与独立节点键是否在同一归一化目标中共同竞争；
- 群体键的均值相似度是否形成成员指数证据的几何平均，而不是逐成员困难负筛选；
- 正群体和负群体是否都在同一对象池中参与，同时保留有独立依据的个体正负节点。

上述差异尚未与 GBNS-GCL 完整方法核对。取得原文前不能宣称二者不同，也不能推断 GBNS-GCL 使用独立损失。

本记录仅保存摘要级线索，不能作为完整前作排查或效果证据。
