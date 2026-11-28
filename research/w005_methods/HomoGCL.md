# HomoGCL — 在线群体关系参与节点学习
KDD 2023，arXiv:2306.09614。状态：原文机制、节点代码、作者主要结果已核；完整选参和各版本待确认。2026-11-28整理。
来源：[论文](https://arxiv.org/pdf/2306.09614) §3.1–3.5 Eq5–12、Table2/7；[固定代码a253ee1a](https://github.com/wenzhilics/HomoGCL/tree/a253ee1a0c0cbbb75850398ae7b680248f42277a)、[E-R1 §2.2](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/490b7a23ce5b8d7c249db54214ee350e0c05ae48/research/W005_E_R1_NODE_GROUP_COLEARNING_2026-11-28.md)。

## 研究思想
利用同配图的成员关系，但不默认所有邻居等价。在线聚类得到软分配相似性，组织邻居正质量及原图同配辅助目标，随着节点表示更新而变化。

## 端到端框架
原图及两次删边/特征mask共享GCN，原图H用于每轮k-means求K中心，增强U/V用于节点双向对比（代码可选投影）。**论文Eq.(5)–(6)：**先用共享方差σ²的Gaussian likelihood计算 (p(h_i|c_j)\propto\exp(-\|h_i-c_j\|_2^2/(2\sigma^2)))，再在等先验下得到 (R_{ij}=p(c_j|h_i)=\operatorname{softmax}_j(-\|h_i-c_j\|_2^2/(2\sigma^2)))。节点对saliency (S_{ij}) 是两个cluster-assignment向量沿cluster维L2归一化后的内积（即余弦相似度），用于给连接邻居的正项赋权。论文正质量是身份跨视图指数分数+同视图邻居指数分数乘S_ij；真实负是两视图非自身且非邻居节点。跨视图邻居仅移出负池，同视图低saliency邻居也不会恢复普通负；不是全原GRACE负库。辅助同配项为原图边两端R的MSE。训练后原图GCN detach用于线性分类。
固定作者代码@a253ee1a中，faiss KMeans使用x.detach()形成中心；随后utils.py实际计算logits=-||x-c_j||²/sigma并softmax，**没有论文Eq.(6)中的2σ²**，代码参数sigma直接作为距离平方的分母，不能把代码式子误写成论文高斯后验公式。main.py以sim(R,R)计算confmatrix，sim会先对每行L2归一化再点积，与论文按cluster维归一化后求内积的saliency一致。中心本身停止梯度，但x未detach，因此R和saliency可微；节点损失不仅通过增强表示更新GCN，也通过saliency→原图H更新同一个GCN，同配项另有梯度；在线重聚类提供反馈。这区别gCooL的detach分配，不是单纯给负或正关系一个固定权。

## 代码差异与任务边界
实际negative去同视图自身和两视图邻居，但邻接无自环，未扣跨视图身份B_ii；相对论文Eq9多计B_ii，代码正分数与负变量重叠，尚未实测影响。README Cora mean对邻居正质量除degree+0.01，不等同论文Eq8 sum。K独立超参，公开值不直接等于真类数；下游聚类用真实类数不等同预训练。原图冻结线性分类逐轮报告val/test，原作者表格最终选择规则尚未完全认证；不采用无真实节点负的大图BGRL路径。

## 作者证据与发展
Table2 GRACE→HomoGCL：Cora81.5→84.5，CiteSeer70.6→72.3，Photo92.15→92.92。Table7 Cora硬邻居去同配83.9，硬邻居84.2，软邻居去同配84.1，完整84.5。不能将总收益归为可微saliency一项；需同关系detach等控制。值得继承的是群体关系参与目标和可微反馈，而不只作静态选择；可结合B的关系度量、F的任务组织。软分配相似不等于同类概率，两个均匀R也可能cos=1；反馈可能强化错误，分类价值待验证。