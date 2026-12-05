# URGC — Graph Contrastive Learning with No Augmentations

Xinglong Chang, Jianrong Wang, Jian Wang, Rui Guo, Jinghui Li, Dongxiao He, Yingkui Wang, Weixiong Zhang. *Information Sciences* 756 (2026), Article 123883, published 15 November 2026. DOI: [10.1016/j.ins.2026.123883](https://doi.org/10.1016/j.ins.2026.123883) · [出版社页面](https://www.sciencedirect.com/science/article/pii/S0020025526008145)。**证据状态：出版社摘要、Highlights、引言和章节片段已核；完整方法公式、代码及完整实验表未取得。** 2026-12-05 新增。

## 1. 作者提出的完整方法主张

URGC 研究是否可以在没有图增强、没有显式正样本对的情况下开展 GCL。

作者提出：
- 直接使用原始图结构和节点属性，不生成增强视图；
- 只使用原始图中的负样本关系；
- 通过 uniformity-preserving self-contrastive objective 保持节点表示在表示空间中的分布；
- 作者给出 InfoMax 下界分析，声称其理论下界与常规增强式 GCL 相同。

作者报告在 12 个数据集上进行实验，其中 5 个为节点级任务、7 个为图级任务；节点级任务中，相较 GRACE，作者报告平均每轮训练时间降低约 67%，同时取得有竞争力的准确率。

## 2. 对方向二的意义

URGC 提供了一个不同于 InfoNCE 的完整研究入口：多个负样本可以主要承担表示均匀分布和节点区分的作用，而不一定需要与一个显式正样本对共同进入标准 InfoNCE。

这与 COLES、SCE 的负样本整体分离思路有联系，但不能把它们视为同一种损失：
- COLES 使用正、负关系图共同构成矩阵目标；
- SCE 使用图传播隐式提供正向对齐，再用负样本对整体分离；
- URGC 作者声称仅依赖原始图负样本和 uniformity-preserving 自对比目标，不使用增强视图或显式正样本对。

## 3. 关键证据限制

出版社提供的实验片段明确说明：**在节点级基准实验中，作者使用未训练的 GNN 编码器，以隔离图传播本身的贡献。**

这对本项目非常重要：
- 目前不能确认节点级实验中哪些参数实际参与训练；
- 不能据此认为 URGC 已经证明“端到端训练的 GNN 编码器可以只依靠负样本目标学习出更好的节点表示”；
- 完整损失公式、负样本具体构造方式、表示归一化及冻结线性评价协议尚未核实；
- 未找到可确认的作者代码。

因此，URGC 是近期值得跟踪的负样本主导式 GCL 工作，但当前证据不足以直接迁移其方法或判断其满足本项目的完整训练目标。

**研究状态：** 近期邻近方法，保留为重要文献线索；不作为已核实的项目方法候选。
