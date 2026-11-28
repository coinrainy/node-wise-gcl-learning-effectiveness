# W005-E R3 — 多层次表示学习与最终读出
2026-11-28，W005总体路线A部分，E4首组与三轮轻量阶段检查。恢复main AGENTS/共同基础、W005路线及方法资产规范、本分支STATE和三个子分支资产目录；未重复建档。用户指令“继续”授权常规研究/记录，不授权训练和正式选题。
本轮先恢复历史[EA-MGCL审查](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/direction-2/research/phase2/direction-2/EA_MGCL_AUDIT_AND_DIRECTION_DECISION_2026-11-25.md)、[MGRD研究](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/PHASE3_A_MGRD_MECHANISM_REVIEW_2026-11-26.md)、[GL-GCL及LS-GCL发展脉络](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/PHASE3_A_GLGCL_MECHANISM_REVIEW_2026-11-26.md)。EA-MGCL正式预览/SSRN仍仅能确认三层任务和encoder augmentation，未获可读关键全文；MGRD及GL-GCL历史证据同样部分，LS-GCL v1 hinge方向/冻结读出未确认。选择有真实对照价值的S3-CL与DCMSL，后者为CSGCL的相关发展（出版社预览+端到端公开代码可核，作者原文/消融仍有缺口）；另复用F分支FB-GCL与H/Z已有主文档作为不同表示形成方式的直接比较，不重新读全部论文。此选择不宣称EA-MGCL/MGRD/GL-GCL已完成，也不是排除。

> **当前GCL术语说明（2026-11-29）：** 本报告保留当轮研究记录。涉及节点级跨视图同一实例匹配时，当前统一称“节点实例对比”；“其他真实节点负样本”不表示已知语义异类。多视图、多尺度、多粒度和层次化按具体对象与结构分别理解，统一规则见[GCL术语与研究内容全面复审](W005_E_GCL_TERMINOLOGY_AND_CONTENT_AUDIT_2026-11-29.md)。

## 1. 主文档及新增证据
- [S3-CL](w005_methods/S3_CL.md)（[固定版本09001f7](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/09001f77e05d3d125d98b231502d02524ab448c5/research/w005_methods/S3_CL.md)）：AAAI2023正式稿Eq2–12、Alg1/Table3与[实际代码9064e03f](https://github.com/kaize0409/S-3-CL/tree/9064e03f59ac06d077eb26ca9ce239f331e8538a)。PDF文本可读，截图调用DisabledError、arXiv PDF亦未取得；没有视觉复核或完整扩展附录。论文结构目标为多尺度真实节点对比（投影），语义目标为混合尺度H与在线推断原型，EMA辅助推断；最终投影前H。主脚本实际上只平均输入、同一投影向量self-contrast、固定KMeans，未调用另文件DPMM和EMA模型、没有完整冻结线性评价；不能称论文复现。动态簇数不是现有main.py实际能力。论文无真实标签/类数和真实节点负的框架成立；实际实现需另行匹配。
- [DCMSL](w005_methods/DCMSL.md)（[固定版本64256bb](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/64256bb78a6a26467d163f5a862f1d6c1680a87a/research/w005_methods/DCMSL.md)）：[出版社预览](https://www.sciencedirect.com/science/article/pii/S0950705124011067)及[实际代码a8d7a1e](https://github.com/HanChen-HUST/DCMSL/tree/a8d7a1e62c9dfd29b056a31b1a725f5e23359164)。真实节点对比和成员均值形成的社区对比共同作用于投影、最终原图GCN；固定Leiden组数不依赖真实类数。代码delta实际Photo/.5、Computers/.3、CS/.1、WikiCS/.1；在固定logit下削弱跨社区负竞争质量（相对同配方delta=1），不是必然加强跨组排斥。均值社区梯度可微，区别gCooL code的detach成员key。发现dynamic_community_strength把enumerate的社区编号作为nodes计算统计，get_edge_weight用社区ID索引nc节点向量，均为静态索引疑点；未运行或证明效果。预计算pagerank_hub来源未核，作者主张的属性作用不能仅据文件名确认。eval内部val选择但随机划分重生成，NNI报告的是对应test accuracy；测试隔离须修订。原文公式/消融表不可得，不虚构作者数值或认定作者必用该代码。
- 复用[FOSSIL](w005_methods/FOSSIL.md)（R2）、[FB-GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/FB_GCL.md)与[H/Z项目资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/HZ_project_asset.md)（F目录本次读取blob c374515a/ ec31b694）。后两者已有主文档，不在E重复创建。FB-GCL独立属性/拓扑编码器各自关系目标，融合表示本身再做关系+属性原型目标；GAE关联重建、非标准身份负等任务边界保留。H/Z是项目内部实际配方非论文，直接H目标与Z目标共用编码链，历史各图配置不同，非默认底座。

## 2. 关联研究：学习对象的层次、表示计算层次、最终读出是三件事
| 完整方法 | 表示形成 | 不同粒度的学习对象与梯度 | 最终读出 |
|---|---|---|---|
| gCooL（R1） | 共享GCN/投影 | 同投影实例对比+节点到社区，实际群体分配/中心key停止梯度 | 投影前GCN |
| S3-CL论文 | 不同传播尺度共享编码，混合输入形成H | 投影节点实例对比任务；投影前H和在线原型的语义任务，直接训练最终H；原型更新交替 | 混合输入的编码H |
| DCMSL代码 | 同一共享GCN/投影 | 同一h上的实例对比和社区-社区对比；c=mean(h_i)可微、成员共同受梯度 | 投影前GCN |
| FOSSIL（R2代码） | 共享权属性/结构分量、自适应融合H及生成H' | 节点与子图共同训练实际融合H，门控独立优化而非受对比直接梯度 | 融合H |
| FB-GCL（F已有资产） | 独立属性/拓扑编码、可学习融合 | 各分支学习其关系，融合本身学习原图关系及属性中心；梯度过attention | 训练过的融合表示 |
| 项目H/Z（F已有资产） | 同一编码链，H→Z | H直接任务及Z投影任务，H受二者作用 | 配方指定H或层组合 |
上述不是把“多层”按层数简单排名。S3-CL将结构观察尺度和语义原型职责区分，DCMSL用同一空间产生两个粒度，FOSSIL/FB-GCL让实际最终读出参与完整任务。LS-GCL历史机制是全图节点、局部中心、局部子图均值两两对比（v1真实其他节点/子图负、hinge方向疑点及冻结评价未确认），可作多对象组织对照，尚不宜当完整合规底座。MGRD是共享/残差分解、原图LLE先验及拼接读出（历史审稿/作者回复，非全文实证）；不混为群体层次或本轮新核事实。

以节点A、B同群体为例：DCMSL社区任务以(A+B+...)/n与其他社区比较，成员共享一个池化梯度分量，同时个体任务区分A/B。S3-CL语义任务直接让A与其原型比较，不要求B接收与A相同梯度，且实际身份学习在投影空间。FB-GCL则分别训练原图和属性图两种关系并让融合承担额外任务。多层目标由此可产生不同训练行为，不是简单“加入群体损失”。最终使用的节点表示可以从多个层次接收学习作用，也可以直接在自身空间承担不同学习任务；两者不能混同。

## 3. 证据与项目联系
S3-CL Table3（Cora/CiteSeer/PubMed）：仅语义83.3/73.1/80.0；仅结构82.2/71.9/79.3；完整84.5/74.6/80.8（%）。作者配方中两种学习目标有互补性，不是动态聚类、EMA或分空间的独立贡献证明，亦不能把公开简化代码对应作者表格。DCMSL只确认作者设计和整体实验主张，未获得消融数值；代码证明可实现的训练组织，不证明该组织独立有效。FOSSIL R2 Table3缺同架构node-only；Table4表明架构因素显著；FB-GCL TableIV作者去L_aug/去L_feat/full Cora84.47/84.66/85.00，Photo92.92/93.71/93.71，属性中心项并非每图均有增量；原任务适配边界保持。不同作者协议不可横向分数排序。
结合[main共同基础](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/SHARED_METHOD_DEVELOPMENT.md)和[H/Z项目资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/HZ_project_asset.md)：历史三seed调整纯GRACE→身份组合Cora83.8991→85.1937、CiteSeer72.1918→73.8816，同时改变多项配方；历史十seed H关系正目标+0.4746pp（Cora）仅表明特定学习位置确有收益；W004 V12自身辅助逐对84.9136与成员逐对85.0000很接近，CiteSeer未超GRACE。不能默认另一个群体目标或更大表示维度就是贡献。若今后实验授权，选择任务匹配的同容量、同读出、真实节点负基准，以及同群体简单替代。历史结果非盲测，本轮未重读所有原始运行/新增训练。

## 4. 发展空间（非定稿）
A. **不同粒度任务怎样分工而非相互抵消。** 从S3-CL已有效的直接H语义/投影身份职责和gCooL/DCMSL共同群体任务出发，比较个体区别、群体共同区别到底该在同一表示还是不同层承担。不是假定新增表示空间必要；同一H/Z既有历史证据需调用。与F自然交叉，不默认采用DPMM或改变传播。
B. **共同任务怎样真实作用于成员与最终读出。** DCMSL所有成员共享mean梯度，但个体目标仍不同；FOSSIL完整集合匹配和FB-GCL融合目标更丰富。可以在已成熟的成员学习方式上发展不同学习职责，保持真实节点竞争；不认为均值或OT天然好、不简单加分支。重点考虑如何产生可复用分类特征而不是组内紧致代理。
C. **群体形成与学习职责相匹配。** S3-CL在线表示簇、DCMSL固定结构群、gCooL在线结构密度、FOSSIL重叠子图已有不同组织。还需考察多观察一致/不一致、软关系与压缩群体，明确哪个信息用于选择、学习对象或竞争。是下一组研究的实际基础，不将“群体要动态”当普适问题。
这些是有完整方法依据的发展入口，尚未形成满足用户判断的新完整候选；不是寻找空白或排除宽泛方向。

## 5. 三轮阶段检查与下一项
| 入口 | 现有覆盖 | 真实不足 |
|---|---|---|
| E1 节点与群体协同 | gCooL/HomoGCL/CSGCL：三类群体职责、反馈和梯度；R3的DCMSL/S3-CL深化 | 尚未充分比较群体形成变化和共同任务的独立作用 |
| E2 成员共同学习 | GSC→FOSSIL直接方法发展，真实成员关系/重叠集合，节点实例任务兼容 | 不是所有成员共同任务；N2N具体期刊版本、STAR及其他对象组织待价值驱动 |
| E3 群体形成与利用 | 已知固定Leiden、在线DeCA、kmeans/DPMM、重叠采样 | 尚未独立比较多观察群体关系如何参与学习，以及社区作为压缩单位和保留节点实例任务的差别 |
| E4 多层表示与读出 | S3-CL/ DCMSL与FOSSIL、FB-GCL、H/Z关联：共享/独立表示、不同目标层次、最终读出 | DCMSL全文/作者消融、S3-CL对应代码不足，其他多层学习方式仍开放 |
本轮新增证据集中在S3-CL论文与公开脚本的实质差异、DCMSL完整训练/静态索引及delta实际行为、不同粒度目标与最终读出关系。E4首组目标基本完成但证据不对称，不能称两篇都全文/代码完整一致。三轮没有重复局部变体链，已获得互补研究知识，足以供总协调做部分吸收；E3仍是重要未独立展开部分，尚未做E方向完整综合。已达到需要用户共同判断的阶段节点，但无需新增规则/大复盘或先做穷尽文献。无正式选题、训练授权或新增效果数据。
**下一项E3首组：** 以已有DPCAC双观察社区划分/节点关系组织、IGCL-CS（UAI2025）社区作为压缩学习单位的研究线索为入口。先复用旧EA-MGCL审查与三个子分支索引，核对DPCAC精确题名、原文/固定主代码和真实类数依赖；核IGCL-CS正式原文及核心实现，明确群体形成粒度、固定/更新机制、正负对象与节点读出，核实真实节点负缺失/传播排除边界，仅将不合规方式作为学习思想对照。若某个核心来源无法取得关键证据，选择一项可靠且实质相关的群体形成方式替换，不再重复广泛检索。与前三轮固定/在线/重叠群体作用形成关联认识，重点是群体如何适配所承担任务，不是另设分组加权方法。之后开展E方向内综合（视E3实际质量而定），形成可交总协调的有依据发展入口、重要反例/未覆盖部分，并由用户选择是否提前进入具体方法发展。其他有价值的多层/成员研究可在综合后按需补足，不机械延长A部分。仅更新E分支，跨方向认识记录待总协调同步。
