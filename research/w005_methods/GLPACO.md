# GLPACO — Global and local perspective adaptive collaborative optimisation for graph contrastive learning

Lei Meng, Mingyuan Li, Yanlin Yang, Zhonglin Ye, Haixing Zhao. *Expert Systems with Applications*, 305:130898 (2026-04-05).  
[DOI: 10.1016/j.eswa.2025.130898](https://doi.org/10.1016/j.eswa.2025.130898) · [Publisher abstract](https://www.sciencedirect.com/science/article/abs/pii/S0957417425045130)

**研究状态：部分核查（出版社摘要与作者/索引元数据；正文付费，未取得可读全文或作者实现）。** 本文此前在F-R12及E覆盖审查中仅作摘要级线索；本轮将其作为E4重要候选单独记录，不能把摘要中的框架描述补写成已核损失公式。

## 1. 研究目标与可确认框架

论文定位为self-supervised graph contrastive learning，目标是同时捕获局部细粒度交互与宏观结构规律。出版社摘要确认其框架包括：

1. **Multi-channel subgraph perturbation：** 通过多通道子图扰动构造互补观察；
2. **Three-channel architecture：** 使用三通道架构编码这些观察，得到节点表示；
3. **Dual-perspective representation learning：** dual-stage extractor通过非线性变换提取局部细粒度语义，并使用self-attention聚合全局模式；
4. **Adaptive loss calibration：** 自适应校准不同学习目标的贡献，形成端到端联合优化。

作者将其描述为global and local perspective adaptive collaborative optimisation（GLPACO）。这些信息足以确认它研究的是局部与全局表示的协同，而不是只在最终节点表示上做简单拼接。

## 2. 作者实验与评价线索

出版社摘要报告：
- 在六个基准数据集上进行节点分类评估；
- 使用linear-probe node classification；
- 作者称六个数据集中四个取得改善；
- Amazon-Computers数据集上的表现低于部分强基线。

这使GLPACO成为E4值得补足的近期方法：它既关注local/global表示协同，也报告线性探针结果。但当前未取得原文，不能核实分类器是否严格冻结编码器、具体划分、验证/测试选择协议和最终使用的表示分支。

## 3. 当前不能确认的关键机制

下列内容均需要正文或作者实现，不能根据“contrastive”“local/global”名称推断：
- 三个通道各自的输入、编码器参数是否共享、输出表示分别是什么；
- 多通道子图扰动的构造方式、是否改变原图结构及是否依赖标签/类别数；
- local objective和global objective的anchor、positive、negative分别是什么；
- 是否保留传统真实节点级负样本，负池是节点、子图还是全局摘要；
- adaptive loss calibration具体优化什么信号、是否有独立任务权重、梯度如何影响共享编码器；
- 最终线性探针使用哪个通道或融合表示，是否严格冻结；
- Amazon-Computers上的退化来自局部/全局任务冲突、增强偏差还是其他因素。

本轮对GLPACO、完整题名、DOI及作者开展定向GitHub检索，未找到可确认的作者官方代码。不能据此断言不存在代码。

## 4. 与E4已有方法的关系

| 方法 | 已确认的多层次/多视角组织 | 与GLPACO的区别 |
|---|---|---|
| MTGCL（2026） | 全局跨视图节点实例对比＋多尺度树视图局部结构对比 | MTGCL的两类负对象和局部结构关系较明确；GLPACO的具体负池尚未知 |
| G-Zoom（2024，复用F） | micro节点—节点、meso节点—邻域、macro节点—采样子图三任务联合 | G-Zoom明确区分三种任务及负样本来源；GLPACO摘要只确认local/global两类视角和自适应协同 |
| MGDRL（ICLR 2026投稿稿） | 重叠ego-subgraph模糊成员聚合，node-subgraph和subgraph-subgraph对比 | MGDRL明确以成员集合为对象；GLPACO是否形成独立子图级学习对象未核 |
| MUSE（复用F） | 自身、邻域、融合三种表示任务 | MUSE是来源表示分工与任务交替；GLPACO强调局部/全局提取和自适应损失校准 |

## 5. 项目适配判断

- **无标签预训练：** 摘要明确self-supervised，暂未发现真实标签进入预训练的证据；需正文核实。
- **未知类别数：** 摘要未显示类别数依赖；不能据此确认完全不依赖。
- **传统节点实例对比中的其他真实节点负样本：** 未核，不能计为保留。
- **冻结线性评价：** 摘要报告linear probe，但严格冻结、输出分支和测试隔离未核。
- **任务适配：** 普通图GCL与节点分类方向高度相关，但完整方法和负样本单位仍未知。

**独立判断：** GLPACO是E4的重要近期候选，尤其值得核实其局部/全局目标如何协同、adaptive loss calibration是否真正改变任务贡献，以及是否保留传统节点负。当前只能作为部分证据方法资产，不计为已核合规方法，也不作为直接底座。

本轮没有运行代码或训练。
