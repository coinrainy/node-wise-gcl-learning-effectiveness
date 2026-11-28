# AD-RGCL — Robust graph representation learning with asymmetric debiased contrasts

Expert Systems with Applications 2025, [DOI](https://doi.org/10.1016/j.eswa.2024.126345)。作者仓库线索[klapop-wq/AdRGCL](https://github.com/klapop-wq/AdRGCL)当前仅有README占位、未见可核训练源码。**直接图对比相关，但当前只核正式摘要/引言及代码仓库存在性；完整目标/实现/读出未知。**

## 可核学习意图
论文强调不同增强视图质量不对称，并认为对抗增强可能引入身份/语义偏移。因此提出非对称视图处理，降低不可靠对抗视图对表示学习的影响；同时设计weighted debiased negative contrast，根据负样本分布/可靠性调整负向作用，目标是保留更有价值的真实负、减轻潜在假负造成的错误排斥。
目前不能确认：对抗视图的具体生成与参数更新、两个视图各自权重、负样本先验估计公式、是否逐节点权重/全局修正、负池是否保留所有真实节点、去偏与难度如何共同作用、投影及最终读出、是否严格无标签及真实类别数独立。不得把其称作DCL或ProGCL的简单变体，也不能根据题名补公式。
## 关联与后续
与DCL的整体负质量修正、DGCL-PU的逐节点负倾向、ProGCL的可靠性×困难度、Node Similarity的独立正负软权比较。若取得正式全文，应优先核视图不对称与负去偏之间的交互，而非只摘取weighted debiased一项。未训练/未复现。
