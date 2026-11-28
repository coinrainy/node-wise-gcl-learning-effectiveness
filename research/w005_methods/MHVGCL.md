# MHVGCL：Robust Graph Contrastive Learning with Multi-Hop Views for Node Classification

## 文献身份与证据状态

- 作者：Yutong Wang、Junheng Zhang、Ren Cao、Minhao Zou、Chun Guan、Siyang Leng。
- 期刊：Applied Soft Computing，171（2025），文章号 112783。
- 出版方页面：<https://www.sciencedirect.com/science/article/pii/S1568494625000948>
- 证据等级：出版方摘要/检索可见正文片段，以及同研究组后续 SMHCL 对该文的明确引用与讨论；原文全文和官方训练代码本轮未取得。

## 1. 已确认的学习方式

MHVGCL 从节点表示出发，利用多跳邻域信息构造多个 hop views，并设计 multi-hop contrastive loss：

- 同一个节点在不同 hop views 中的表示构成正向对应；
- 不同节点的表示作为负向比较对象；
- 论文给出 MHVGCL-MV 与 MHVGCL-2V 两个版本，分别使用多视图比较和仅使用两端视图的比较。

因此，它的主要变化是**同一节点表示从不同传播范围/跳数获得的多视图组织**。从目前可见证据看，它仍然围绕同身份节点跨视图对比展开，没有证据表明它另外设置了独立的社区级、图级或全局摘要对比任务。

## 2. 当前不能确认的细节

由于没有取得原文全文或官方训练代码，以下内容暂不作确定判断：

- 多跳视图的完整计算顺序、各 hop 是否共享全部编码参数；
- multi-hop loss 的完整分母、负样本是否严格包含所有同视图和跨视图其他节点；
- 预训练是否完全不使用标签；
- 论文所称 semi-supervised node classification 的标签预算究竟只用于下游分类器，还是也参与表示训练；
- 是否严格采用冻结表示后的线性分类。

论文将其定位为自监督 GCL，但仅凭摘要不能替代对完整训练目标和代码的核查。

## 3. 后续研究脉络

同研究组后续的 SMHCL（Multi-hop Self-augmented Graph Contrastive Learning for Node Classification）明确引用 MHVGCL，并指出 MHVGCL 已利用多跳邻域信息，但未考虑特征增强。SMHCL 在多跳视图之外增加谱特征增强。

需要注意：SMHCL 的方法部分将真实标签交叉熵加入总目标 (L=L_{ssl}+mu L_{class})，因此不能作为严格无监督方法的直接证据；其第 4.3 节对“无监督表示后接 Logistic Regression”的描述与该训练目标存在内部矛盾，详见 [SMHCL.md](SMHCL.md)。

同一研究组还发表了 UniGCL、Stepwise Diffusion Contrastive Learning 和 MHGCL-HA 等相关工作。它们属于相关研究线索，但不能因为作者重合就默认是 MHVGCL 的直接后续或同一方法变体。MHGCL-HA 已有独立文档 [MHGCL_HA.md](MHGCL_HA.md)，本文件不与其合并。

## 4. 对 W005-F 的研究价值

MHVGCL 是“多跳视图不等于多个独立任务”的重要候选案例：多种传播范围可以改变节点表示来源，但仍可能由同一个节点级跨视图对比目标统一训练。

当前只把这一机制记为已部分确认。获得原文全文或官方实现前，不将其负样本细节、标签使用和冻结线性评价写成已核实事实。