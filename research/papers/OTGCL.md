# OTGCL — Structural Invariant Augmentation for Graph Contrastive Learning Based on Optimal Transport

Tao Xie, Cheng Liu, Zhuopeng Xu, Jun Tan, Jinglin Li, Ning Gui. *Knowledge and Information Systems* 68, Article 308 (2026). [正式出版页](https://link.springer.com/article/10.1007/s10115-026-02915-x) · DOI: 10.1007/s10115-026-02915-x。状态：出版社摘要、附录证明、复杂度与实验附加信息已核；正文方法主体受订阅限制，未取得作者公开代码。2026-12-05 整理。

## 1. 完整框架（当前可确认范围）

作者提出 OTGCL，包含两个部分：

- **DOTA（Diverse Optimal Transport Augmentation）**：将图拓扑视图构造为局部最优传输问题，在约束下保留每个节点的入、出加权度；随机子图采样用于增加视图多样性并限制传输规模。
- **MSS（Marginal Structure-based Sampling）**：利用节点度信息选择同视图负样本。

作者在八个图基准上报告了度预测收益，以及节点分类和链路预测方面的竞争性结果。论文重点是结构保持增强和度信息参与负样本选择，不是跨 anchor 的全局负样本耦合。

## 2. 负样本机制的证据边界

出版社附录的定理证明将每个节点的分母分为：
- 同节点跨视图正项；
- 跨视图其他节点负项；
- 同视图其他节点负项。

MSS保留正项和跨视图负项，并筛选同视图负项。附录记筛选后的同视图负项指数和为 \(\gamma_i^{MS}\)，完整集合为 \(\gamma_i\)，且 \(0\le\gamma_i^{MS}\le\gamma_i\)。作者据此给出筛选前后对比目标的代数关系。

**当前不能确认：** MSS的具体节点度打分、筛选方向、采样比例的完整公式，以及每个节点负样本身份如何随训练变化。正文方法主体不可访问，不能自行补写为“优先选高阶节点”或“优先删除高阶节点”。作者代码也未公开。

## 3. OT与图结构边缘

作者定义的 marginal structural distributions（MSDs）是加权邻接矩阵归一化后的行、列和。DOTA在局部最优传输中保持每个节点的入、出加权度边缘。附录报告了边缘误差和局部传输计算成本。

这与 IOT-CL/Neg-MMIOT-CL 的节点表示匹配耦合不同：OTGCL 的传输对象是图结构边权，用于构造增强视图；不是 anchor-negative 节点对的全局匹配计划。

## 4. 项目相关性与限制

- MSS说明图结构中的节点度已经被用于组织同视图真实负样本；因此，后续不能仅以“使用度信息调整负样本”作为新贡献。
- MSS仍属于基于节点度的负样本筛选；目前没有证据表明它在不同 anchor 之间建立联合负样本分配或全局列边缘约束。
- DOTA以结构增强为主要贡献，不符合当前不以图增强为核心创新的研究偏好；本项目不沿着DOTA继续发展。
- 论文附录描述冻结最终编码器后训练线性分类器和度回归器，但完整主文、超参数选择和全部预训练标签路径未能核实。不能将其作为已完整认证的项目合规基线。

**方法定位：** 近期图级 OT-GCL 邻近工作；MSS作为度信息参与真实负样本筛选的先例，DOTA作为结构边缘保持增强的先例。它不等同于全局 anchor-negative 耦合。
