# ASP / ASP-adaptive (2025) — Unifying Attribute and Structure Preservation for Enhanced Graph Contrastive Learning
Jialu Chen, Rui Chen, Gang Kou. IEEE TNNLS 36(6), 10479–10490 (2025). [DOI](https://doi.org/10.1109/TNNLS.2025.3545111)、[正式摘要](https://pubmed.ncbi.nlm.nih.gov/40117148/)、[固定作者代码a6db067](https://github.com/JialuChenChina/ASP-adaptive/tree/a6db067fb972e5ea4b75c2ce241105db1a68e1e4)。**证据状态：** 2025正式论文摘要、可读全文文字镜像及固定作者代码a6db067已核；未取得出版社PDF图像页和Fig.5精确消融数值；代码未运行。AAAI 2023的ASP是另一篇独立论文，已单独建立[ASP2023主文档](ASP_2023.md)。TNNLS 2025论文在自身框架中提出ASP及ASP-adaptive两个版本；目前没有足够证据将2025论文认定为AAAI 2023 ASP的直接后续。
## 学习框架及相关工作关系
AAAI 2023 ASP的完整机制是属性保持、结构保持和跨模块节点对比三个目标共同训练，并保留其他真实节点负样本。TNNLS 2025论文则在其自身ASP框架中设置属性保持与结构保持两个模块，再提出ASP-adaptive版本：将固定属性/结构组合改为逐节点自适应组合，并将结构模块扩展为多尺度组合。2025版本没有其基础ASP内部的跨模块直接对比目标。两篇论文存在作者重合和同一简称，但2025可读参考文献中未发现对AAAI 2023 ASP的引用；因此这里只比较两套实际机制，不把“删除2023跨模块目标”写成已经确认的直接继承关系。历史原文证据：作者在Cora/CiteSeer观察视图共享信息和分类效果非单调关系；仅作者配方证据，不作普适规律或重理论研究。无真实标签或真实类数用于2025训练；理论标签变量非训练输入；2023不同图型选择涉及标签派生同配指标，不直接照搬这种选择。
## 2025公开实现
[model.py](https://github.com/JialuChenChina/ASP-adaptive/blob/a6db067fb972e5ea4b75c2ce241105db1a68e1e4/code/model.py)、[train.py](https://github.com/JialuChenChina/ASP-adaptive/blob/a6db067fb972e5ea4b75c2ce241105db1a68e1e4/code/train.py)、[eval.py](https://github.com/JialuChenChina/ASP-adaptive/blob/a6db067fb972e5ea4b75c2ce241105db1a68e1e4/code/eval.py)。
- 固定属性KNN图（K邻居数而非真实类别数）、原图随机drop边、不同调用有输入dropout。forward h0=GCN_s1(X,A,K=2)，先线性得到输入表示再在Prop计算0–10步传播，各节点每尺度Linear打分sigmoid，非归一化权重求和得到h1；Prop权重不保证总和1。z0=GCN_f2(X,A,K=2)，z1=w GCN_f2(X,A,2)+(1−w) GCN_f2(X,AkNN,1)，局部及KNN共用f2线性映射；w=Linear(z0)，无sigmoid/clip，可能超出[0,1]，不是凸融合；各次GCN_f2调用dropout不同。结构/属性模块实际使用不同参数；gcn_s2/f1定义但forward未用，不是四路独立实际学习。
- 两组loss分别对(h0,h1)、(z0,z1)做same-ID跨表示正。semi_loss分母含两侧各自异节点总质量与一侧跨表示质量（减两侧自身），不是标准双向GRACE形式。train传(h0,h1,z0,z1)，形参定义(z0,z1,h0,h1)，故实际self.l1权重作用属性项；tau2/l2未用，两项均tau1。共同Adam等优化但两个模块间没有显式对齐目标；各自内部真实节点对比及其融合权可微。与LCN同链跨层直接对齐、Str-GCL两个分支有cross交互不同。
- 最终embed=(h0+h1+z1).detach()，不含z0单独加项、没有最终拼接，也无独立最终融合对比目标。**分析：** 两模块各自余弦对比目标不直接约束相对坐标方向；若输出分别正交变换，模块内目标保持但逐坐标相加一般不保持。该性质说明读出组织是独立问题，不能据此断言实际模型一定存在不兼容或训练失败。
- 训练按预训练loss最小保存/停止，加载后未model.eval即embed，dropout可能仍启用。eval.py的`X_train, X_test, y_train, y_test = (X, Y, test_size=1 - 0.1)`为非法Python语法，当前文件不能直接运行。其余代码显示意图以10%标签训练LR、训练内CV选择C；不能将公开评价脚本当已复现作者协议。训练主路径不读标签或类数，实际真实负保留；验证/测试隔离和冻结读出需独立修订。未运行。
## 证据和可发展价值
作者论文报告了Cora、CiteSeer、PubMed、Coauthor-CS和Amazon Photo等同配图上的冻结线性分类结果，并讨论视图共享信息与分类表现的关系。当前可读全文文字镜像未提供Fig.5精确消融数值，故不补写未经核实的数值。代码差异不否定论文整体学习思想，也不能据此断言作者实验必然使用了当前公开代码中的问题路径。可与[ASP2023](ASP_2023.md)、[AMPGCL](AMPGCL.md)、[CAMEL](CAMEL.md)、[MUL](MUL.md)、[FB-GCL](FB_GCL.md)、[GTCA](GTCA.md)和[ASPECT](ASPECT.md)对照。可发展价值在于研究多来源、多尺度表示的学习职责及其与最终读出的配合，而不是单纯增加分支、加权函数或图增强。

## 补充核查：正式版全文与公开代码
已取得2025正式版[公开全文文字镜像](https://www.researchgate.net/publication/390072625_Unifying_Attribute_and_Structure_Preservation_for_Enhanced_Graph_Contrastive_Learning)，核查§III–V、Eq.8–13、Fig.1/3/5文字及评价协议。未取得出版社PDF图像页和Fig.5精确消融数值，因此不报告未经核实的图表数值。固定a6db067作者代码仅作静态检查，未运行。
- **修正两篇论文的关系描述**：AAAI 2023 ASP的AP已经将Ho与属性图项相加形成Ha再对比；TNNLS 2025论文自己的ASP也使用视图聚合，并在其ASP-adaptive版本中增加逐节点自适应组合和多尺度结构聚合。2025论文在可读参考文献中未发现对AAAI 2023 ASP的引用，故不能把两者写成已确认的直接继承链。2025 Eq10为AP+λSP；实际代码参数形参错序，l1作用属性项，tau2未用（见上）。
- 2025原文Eq11的w即线性预测，未写sigmoid/clip，故无界w不只是公开代码单独差异，不能默认凸组合；理论论述的权重条件与实际forward分开。Eq12各尺度权重独立，不保证总和1；原文求和索引与实际0..10有边界。可读文字的Eq9跨节点分母存在索引重复，未取得出版社公式图像，不能据抽取字面判定实际错误；固定代码实际包含真实异节点。理论中的真实类别变量不等于训练输入。
- §IV Fig1 Cora/CiteSeer作者改变组合权重后估计共享信息与分类性能，性能随共享信息近似倒U形，非单调增益。只说明作者设置下有适当组合点，不推广到所有图、不据此设计重统计目标。Fig3作者报告不同节点权重范围，非真实语义已验证；Fig5文字报告去AP/去SP性能下降，无精确柱值不填。期刊§实验称1:1:8、十次及Logistic Regression；与公开eval语法错误及embed未eval分开，实际严格评估待核。
- 相关方法的完整训练组织存在差异：不同来源的表示可以在编码阶段、对比目标或最终读出阶段发生联系。不能默认统一对齐或增加分支数量就会带来收益。
