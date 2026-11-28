# PMGCL — Positive mining in graph contrastive learning

Guodong Zheng, Yongli Cheng，International Journal of Machine Learning and Cybernetics 17, Article 98 (2026-02-16)，[正式 DOI](https://doi.org/10.1007/s13042-025-02924-2)。历史C1-157已见摘要及Algorithm 1，非首次发现。**正式版部分已核：摘要/出版信息与Algorithm 1图；另外找到同名匿名审稿稿，完整目标来自该稿，不能将稿件公式和数字直接认证为正式版。** [匿名ICLR2025审稿稿](https://openreview.net/pdf/6753ab13c28315103230ec8b96aa4344180c217d.pdf)（题名、PMGCL/BMM、算法与正式页高度对应，但作者身份及最终版本对应未独立验证，PDF截图访问验证页阻塞，可读正文）。[正式算法图](https://media.springernature.com/m312/springer-static/image/art%3A10.1007%2Fs13042-025-02924-2/MediaObjects/13042_2025_2924_Figa_HTML.png)。正式全文订阅受限，官方代码未确认。

## 机制
正式Algorithm 1：每epoch两增强t1/t2，使用共享f得到H1/H2，epoch=E进行BMM条件概率计算；E前InfoNCE，E起选择k正集合、Eq12联合目标训练。正式摘要确认二分量Beta模型识别潜在真实正对。两类分量为正/负关系而非真实节点类别。真实标签/类别数不在该算法图输入中，不据此保证完整实际实现。

匿名稿§3.2–3.4、Eq1–12、Appendix C Algorithm1：用两个观察的节点表示归一化余弦（min-max）随机抽部分相似度拟合BMM，EM后验作为潜在正关系概率，正文§3.4明确整个训练仅拟合一次，附录说明每anchor抽100个相似度。排除自身再选top-k，额外节点的同/跨视图各1对，加原跨视图身份正形成2k+1对。匿名稿Eq9（按正文重建，印刷文本解析换行而截图未得）：令P为身份与选中k节点两视图的指数相似度总和，D为身份+全部非自身节点两视图指数质量，目标 −log[(P/(2k+1))/D]，Eq12双向平均。即真正的其余节点负仍留在D，选中项也不从D删去。固定k时除以2k+1仅给损失加常数，不等于每个正的log概率分别平均；联合正质量内高相似项更主导。固定集合/独立logit下，选中项的直接梯度 exp(l)(1/D−1/P)≤0，未选负为exp(l)/D≥0；不同于仅降权或排除。真实标签不可据BMM代理后验代替。仅明确一次拟合，后续是固定关系矩阵还是用固定BMM重估当前相似度与top-k仍未核代码；不宣称动态刷新或固定全程。GNN两层GCN，投影、EM数值保护、选择边界及实际最终读出未核；匿名稿Eq4文本方差缺平方疑似排版/提取问题，未认证原式。

## 关联与证据
与ProGCL相同家族估计器，但ProGCL主要按可靠真负×困难度赋权/构造难负，PMGCL将潜在假负转为联合正质量；与FD4GCL静态双信号额外正、GRAPE-pos联合质量、IFL逐正log-softmax软目标不同。并非全新BMM思想，不把转正当唯一研究方向。匿名稿§4.1称10/90下游划分与20次平均，未明验证隔离、独立encoder seed及严格冻结；正式版主表未得，不用匿名稿结果冒充期刊实验。后续重点核正式Eq9–12、实际关系刷新、消融与读出。无项目新训练。
