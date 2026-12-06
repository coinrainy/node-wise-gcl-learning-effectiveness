# CGEN — Deep Graph Clustering Framework Based on Confidence-Guided Graph Enhancement and Dual-Negative Sample Contrastive Learning

## 基本信息

- 作者：Qiuming Wang, Sheng Zhang, Bing Wu, Jiangnan Zhou, Chennan Wu, Yirong Zeng, Ka Sun, Chang Liu
- 期刊：Entropy 28(7), 763 (2026)
- 发表日期：2026-07-03
- DOI：[10.3390/e28070763](https://doi.org/10.3390/e28070763)
- 原文：[MDPI Open Access](https://www.mdpi.com/1099-4300/28/7/763)
- 证据状态：正式全文、主要公式、算法和消融已核；未核作者代码。

## 完整学习方式

CGEN 面向属性图聚类，联合局部—全局表示、保守图结构更新和两类困难负样本学习。

1. 局部 GCN 表示与 PPNP 全局表示融合，形成综合节点表示。
2. 预热后周期性根据综合表示估计伪聚类、节点置信度及多视图一致性。
3. 只有同时满足属性相似、同伪簇、跨视图一致和节点置信度要求的候选边才用于增强图结构；图记忆通过 EMA 平滑更新。
4. 节点对比目标使用两类负样本：
   - **属性混淆负样本：** 原始特征与随机置换特征按训练进度进行 Mixup：
     \[
     \widetilde X_{\mathrm{neg}}=(1-\lambda_t)\widetilde X+
     \lambda_tP\widetilde X.
     \]
   - **簇间混淆负样本：** 将节点特征与第二近伪簇的代表节点特征混合：
     \[
     X_i^{\mathrm{pro-}}=(1-\beta_t)X_i+
     \beta_tX_{\rho_{y_i'}}.
     \]
     其中 \(y_i'\) 是与节点当前伪簇距离第二近的簇，\(\rho_{y_i'}\) 是该簇的代表节点。
5. 两类负样本进入同一个 InfoNCE 分母，但使用不同动态权重：
   \[
   \mathcal L_{\mathrm{con}}=
   -\log
   \frac{\exp(o_i^+/\tau)}
   {\exp(o_i^+/\tau)+
   w_{\mathrm{feat},t}\exp(o_{i,\mathrm{feat}}^-/\tau)+
   w_{\mathrm{proto},t}\exp(o_{i,\mathrm{proto}}^-/\tau)}.
   \]
   早期主要使用属性混淆负样本，后期逐步提高簇间原型负样本的作用。
6. 编码器由对比目标及可选的聚类指导目标共同训练，最终在表示空间执行聚类。

## 作者实验与边界

作者在 Cora、CiteSeer、Amazon Photo 和 ACM 等四个图上进行无监督聚类实验，并报告双负样本及其课程式权重对聚类表现有帮助。

但 CGEN 的结构更新和第二类负样本均依赖伪聚类及 \(K\) 个原型；其目标是聚类而非冻结节点表示分类。不能直接使用真实类别数设定 \(K\)，也不能将聚类结果当作本项目冻结线性收益证据。

## 对当前研究的意义

1. 两种负样本可以在同一分母中承担不同作用，而不是拆成互不相关的损失。
2. 不同负样本类型可以在训练不同阶段逐步参与，而不必从训练开始就施加相同压力。
3. 属性混淆与簇间混淆是不同来源的困难负样本，说明负样本拓展不应只围绕同一种相似度定义。
4. 其双负样本课程和伪簇边界设计已有直接先例；本项目若发展群体负样本，必须说明群体关系如何在不使用真实类别数的情况下形成，以及其相对于普通属性混淆负样本提供了什么不同的训练作用。

本记录不将 CGEN 作为项目直接合规方法；保留其双负样本共同参与及分阶段组织的完整机制。
