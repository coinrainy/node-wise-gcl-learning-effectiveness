# gCooL — Graph Contrastive Learning via Learnable and Optimal Community Assignment

WWW 2022. [正式发表作者稿 arXiv v2](https://arxiv.org/pdf/2110.14863)，[作者代码固定版本](https://github.com/lblaoke/gCooL/tree/85c2151d2130413cb8a5154c241d56f476fae12e)。  
证据状态：论文§2、§3.1–3.3、§4.1–4.3、Appendix A–C、Table 3/7及作者固定代码model.py、functional.py、main.py、eval.py已核；未运行代码。

## 1. 完整学习框架

gCooL将节点实例对比与社区级学习放在同一个单图GCL框架中。原图经两次独立随机删边/属性dropout得到两个视图，共享GCN编码器产生节点表示，再由投影头映射到对比空间。

它包含三个不同作用的目标：

1. **节点实例对比 \(L_{node}\)**：保留常规跨视图身份正样本和其他真实节点负样本。对同一节点的两个视图表示做正样本比较，其他节点在视图中的表示作为负样本。
2. **社区分配目标 \(L_{DeCA}\)**：通过可学习社区中心和节点—中心相似度得到软分配，结合社区内边密度与社区间边密度学习社区分配。该目标主要学习社区中心/分配结构，不等于节点类别监督。
3. **节点—社区对比 \(L_{com}\)**：将节点表示与另一视图中其所属社区中心进行比较，其他社区中心作为负向参照；论文使用RBF权重强调相近社区。

论文Eq.(17)将三项组合：

\[
L=L_{node}+\alpha(t)L_{DeCA}+(1-\alpha(t))L_{com},
\quad \alpha(t)=\exp(-t/\eta).
\]

训练初期更强调社区分配，随后逐渐提高节点—社区比较的相对作用；节点实例对比始终保留。最终冻结原图GCN编码器表示进行节点分类。

## 2. 任务之间的实际关系

gCooL不是简单把社区向量拼到节点表示上：
- 节点实例对比保留原始真实节点负样本；
- 节点—社区对比增加不同于节点身份的正负参照；
- DeCA学习节点如何分配到社区，为后续社区比较提供成员关系。

因此，节点表示同时受到节点身份对比与节点—社区比较的约束，而社区分配目标负责形成群体结构。

## 3. 官方代码中的梯度路径与论文差异

固定代码：\`85c2151d2130413cb8a5154c241d56f476fae12e\`。

- 两层GCN输出节点表示 \(z\)，MLP投影并归一化后的 \(h\) 用于节点对比与社区目标；最终forward返回原图GCN表示 \(z\)，detach后训练LogReg。
- \`community_assign(h.detach())\` 使用停止梯度的节点表示更新可学习社区中心；分配矩阵的argmax不向编码器回传梯度。
- 实际community_contrast按argmax分配聚合另一视图成员均值作为社区表示，并detach；它不是直接使用可学习中心作为正/负参照。节点表示 \(h\) 本身仍参与相似度，因此社区对比梯度可以回到编码器。
- 因此DeCA主要更新社区中心/分配结构，不通过该分支直接更新GNN；\(L_{node}\) 与 \(L_{com}\) 则共同更新节点编码器和投影头。
- cos分支未使用论文RBF重权；RBF分支使用centroid-centroid权重，并非论文逐节点权重。
- 代码的node_contrast中s21=s12而不是转置，实际两个方向重复同一行方向；论文公式Eq.(13)的印刷log/sum位置也与代码逐行mean不同。
- 作者代码的fit日程为 \(\alpha=\max(0,1-\mathrm{epoch}/(\mathrm{alpha\_rate}\cdot\mathrm{stride}))\)，另有 \(\mathrm{coef}=\exp(-\mathrm{epoch}/\mathrm{stride})\)，实际损失为 \(L_{node}+\alpha(\mathrm{coef}L_{DeCA}+(1-\mathrm{coef})L_{com})\)。Computers默认stride=1000、alpha_rate=.2，200 epoch后两项社区损失都退出，早于总训练轮次。与论文Eq.(17)不完全一致。
- main.py实际使用degree/PPR/eigenvector centrality加权增强（GCA型），不能把作者代码当作简单均匀随机增强的逐项实现。

## 4. 作者实验与任务边界

作者Table 7的WikiCS指数余弦消融Micro-F1：
- 仅node：75.09；
- 仅community：65.78；
- node+community：77.29；
- DeCA+community：72.88；
- 完整模型：78.74。

RBF版本分别为75.71、63.48、77.47、68.18、78.74。作者结果支持节点实例任务与社区任务共同训练的完整配方，但不能证明任何社区辅助目标在本项目上都能提升冻结分类。

**项目适配边界：**
- 论文Appendix B建议社区数量K设置在真实类别数附近；作者Computers公开配置K=10，与该数据集真实类别数相同。不能直接照搬该配方用于本项目无真实类别数预训练。
- 可保留“节点实例对比不被群体任务替代，群体形成和群体比较是两个可区分目标”的学习组织认识。
- 代码中DeCA分支与编码器梯度隔离、community_contrast实际使用detach成员均值、评价脚本每5步记录test F1最大值等差异必须保留，不能将论文和代码写成完全一致。

本轮未运行、未复现。
