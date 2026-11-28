# SLGGCL — Simultaneously local and global contrastive learning of graph representations

Shuai An, Binsheng Hong, Zhaori Guo, Shunzhi Zhu, Kaibiao Lin, Fan Yang. Engineering Applications of Artificial Intelligence 145 (2025), Article 110203. [DOI](https://doi.org/10.1016/j.engappai.2025.110203)、[出版社文章页](https://www.sciencedirect.com/science/article/pii/S0952197625002039)。E14-M3。**部分核查：正式摘要、Highlights、引言及章节摘要可读；完整公式/表格/作者代码未取得。** 与M3SGCL作者团队高度重合（Binsheng Hong、Zhaori Guo、Kaibiao Lin、Fan Yang），但不能据此认定两篇使用相同损失。

## 已确认的框架
作者研究node classification，构造两类观察：
- local views：通过edge perturbation及attribute masking生成subgraphs；
- global views：使用graph diffusion生成。
然后采用multi-level contrastive learning，作者摘要/引言明确说最大化local-local之间以及local-global之间的互信息。作者报告多个真实数据集，Cora相对最优基线提升1.01%。
当前没有完整公式和实验表，不能确认local-local/ local-global的具体anchor、正负对象、是否保留其他真实节点负样本、是否采用InfoNCE或MI估计器、最终节点表示融合及冻结线性读出。摘要明确使用augmentation，属于相邻方法而非本轮默认创新方向。
## 对E14-M3的作用
这是M3SGCL同一作者团队在多尺度节点学习上的相邻研究。它表明该团队在2025年同时探索了local/global subgraph views和multi-scale Siamese subgraph views；可以帮助追踪研究脉络，但未核实二者的具体机制演变。它是否存在独立成员集合对比仍未知，不能当作M3SGCL的代码或公式替代。
