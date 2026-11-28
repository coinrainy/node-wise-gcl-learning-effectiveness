# W005-F R1 — 表示、学习职责与最终节点表示的关联研究
2026-11-28。F 子工作第一轮，W005 总路线 A（关联成熟方法研究）。无训练、正式选题或新实验授权。继承 R1–R4 为历史证据，不计入 F 轮次。

## 1. 恢复范围与轻量研究地图
实际恢复 main 最新 AGENTS（blob 8edd6d4d）、RESEARCH_TOPIC（b13eb6bd）、SHARED_METHOD_DEVELOPMENT（bd257e04），W005 总协调 STATE 与 ROADMAP（4c7f5021），F 初始 STATE（adbe6b9b）、LOG，W005 R4 报告，W002 成熟方法证据 §2–3.1。遵循无标签/类别数、保留真实传统节点负、冻结线性分类、测试隔离；不默认 GRACE/任何强底座，不以重建或预测为核心任务。
| 组 | 学习问题与关系 | 起始资产、目前状态 |
|---|---|---|
| F1 表示与学习职责 | 跨模型、跨来源、分支—融合、同编码器多层次的任务如何共同形成表示 | GraphECL、Sp2GCL、FB-GCL、H/Z，本轮主研究；CoMM为已经核过的跨域联合/部分观察相关资产，不重开W002具体候选 |
| F2 关系与学习目标 | 相同节点表示如何承担不同比较目的；身份、局部/全局关系及相对判别目标如何配合 | RGRL、RELGCL，GraphECL作为已理解桥梁；ID-MixGCL及历史H正目标仅在真实联系时调用；下一组 |
| F3 共同与个体学习 | 节点自身区别、共同语义与不同粒度任务如何互相支持 | gCooL、STAR、DCMSL 等；与E共享证据，F侧聚焦学习职责、任务相互作用、最终读出而非重复群体构造；待研究 |
| F4 训练过程组织 | 不同学习任务/表示在时间上如何指导、协调或更新，何时共同或交替学习 | CoCLR、gCooL原/代码日程、历史学习过程研究；待研究，跨域方法仅作有依据的学习资产 |
不是固定分组、论文题目或轮次。F1优先区分多个完整组织方式而不是以同一双分支框架枚举变体。F2–F4保留，不因本轮关联成功关闭。

## 2. F1完整机制与作者证据
### 2.1 GraphECL：通过跨模型关系使最终单路表示获得学习能力
复用[W005 R4完整原文与静态代码记录](W005_R4_MATURE_FRAMEWORK_DEVELOPMENT_2026-11-28.md) §3，而非声称本轮重新运行或精读。原文[ICML2024](https://proceedings.mlr.press/v235/xiao24g.html)，[作者PDF](https://faculty.ist.psu.edu/vhonavar/Papers/ICML2024-CGL.pdf)，[代码@952f3868](https://github.com/tengxiao1/GraphECL/tree/952f38686caaca352bccb4f5bb56eafe8ea45cd5)。
原图单次输入：GNN(A,X)与MLP(X)，正为MLP中心和实际GNN邻居，广义分母含GNN内部与跨模型真实节点竞争，两者共同Adam训练，无EMA教师；最终作者使用投影前MLP。不是两套独立损失叠加、也不是固定教师传递。全库代码两分区的参照索引和方向与论文Eq4不同；采样分支未证等价，详见R4，后续研究保持版本明确。
作者Table5固定跨模型架构，普通InfoNCE→广义邻域对比 Cora74.55→84.25、CiteSeer67.15→73.15、Photo91.44→94.22。Table4 Flickr完整48.49，去cross/intra各42.34、两者去40.25，仅MLP44.83。支持不同真实负作用与关系组织，但不是纯负分区的跨小图独立增量或匹配所有架构的证明。
本项目GraphECL固定[结果@47050415](https://github.com/coinrainy/Suitable/blob/47050415e0d4b970416d46db27d668fba56a7a5f/runs/graphecl_reference/results.json)每图单encoder seed、十划分、118历史test-guided：Cora MLP84.9216/GCN84.0360，CiteSeer MLP71.4983/GCN72.8577。读出强弱随图不同，不证明拼接互补，不能事后换读出当训练贡献。

### 2.2 Sp2GCL：异来源共同完成同一真实实例任务
[NeurIPS2023作者PDF](https://smufang.github.io/paper/NeurIPS23_Sp2GCL.pdf) 本轮实际复核§4.1–4.3、Eq1–3、§6.1/6.4 Table2/5/6及截图（PDF索引2/6）。空间GNN(A,X)与谱编码器(特征值、特征向量)，一次图谱预计算；低频特征、EigenMLP的谱稳定性是源方法的重要设计，并非两份普通增强。原文两个projection，将同节点跨来源配为正、其他真实节点为负，双向跨来源InfoNCE；联合学习两编码器，无真实类数。不存在两个各自独立的实例任务。
作者PubMed Table6 GRACE80.6、+U81.2、+UA81.5（在GRACE中加入谱向量及特征值等谱特征的对照，§6.4描述）、Sp2GCL82.3；Table5 PubMed普通谱MLP同为82.3，说明该图不需要更复杂谱编码才能达到作者报告准确率，但不否定稳定性/其他数据优势。Table2 WikiCS79.42低于GRACE80.14，不能把共同性/谱信息默认更有效；作者节点线性评价10次。
复用[W002 §2.2完整代码核查](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w002-open-gcl/research/W002_MATURE_METHOD_EVIDENCE_2026-11-27.md) 固定[bdy9527/Sp2GCL@c22ad444](https://github.com/bdy9527/Sp2GCL/tree/c22ad44459b275f422712e848fe48e0945327be2)：node_main实际共享投影，读出(spa_emb+spe_emb)/2（拼接注释），非作者原文Eq2双投影；已有静态报告发现sign处理注释、形状/导入疑点以及验证并列使用test问题，未运行，不能声称复现。不同来源一致性训练不证明两路表示的全部独有信息都保存，平均读出与训练空间也不是同一个对象；这些是分析而非作者新消融。

### 2.3 FB-GCL：分支各自的关系任务与融合表示的联合目标
本轮实际新增主核查。[作者接受稿](https://pure.manchester.ac.uk/ws/portalfiles/portal/359884454/tmm_Graph_Contrastive_Learning_with_Fusion_Assumption.pdf)（TMM 2025 DOI 10.1109/TMM.2025.3542984），Fig2、Eq8–16、Algorithm1、§IV-D、TableIV和截图索引4/5/8。输入原图A与按X构建的KNN属性图A'，各自独立GCN处理同一X。学习到Z,Z'，共享attention评分后逐节点在两分支上softmax加权得到融合Zhat。没有跨分支同身份对齐。
原文L_adj(A,Z)=-mean log(sum_{邻居} exp(dot)/sum_{非邻居} exp(dot))；真实节点正/负为各自图的邻居/非邻居，分母仅负，不是GRACE/InfoNCE。L_aug=L_adj(A,Z)+L_adj(A',Z')。属性维度j当多标签成员：c_j= sum_i X_ij zhat_i / sum_i X_ij（不是下游真实类别、非预设类数），L_feat以具有该属性的中心为正、其他属性中心为负，同样是正负指数和的比。总目标 L_adj(A,Zhat)+alpha L_feat(X,Zhat)+beta L_aug。所有任务每epoch联合更新，所谓两阶段指表示计算层次而非先独立预训练再冻结。最终冻结融合表示。
作者TableIV（ACC%）：
| 数据 | w/o L_aug | w/o L_feat | 完整 |
|---|---:|---:|---:|
| Cora |84.47|84.66|85.00|
| CiteSeer |73.33|73.85|73.95|
| PubMed |81.18|81.49|81.49|
| Computers |88.63|88.96|89.61|
| Photo |92.92|93.71|93.71|
各分支目标在作者表内有一致正线索，属性中心任务在部分图没有均值提升；没有单独证明attention强于同容量简单融合、也没有证明其机制可直接迁移本项目。
本轮静态核[作者代码@2c172a7b0f3d6678f320fc849c5c4d47c15c2523](https://github.com/graphlearning1/FB-GCL/tree/2c172a7b0f3d6678f320fc849c5c4d47c15c2523)：
- [model_two_fusion.py](https://github.com/graphlearning1/FB-GCL/blob/2c172a7b0f3d6678f320fc849c5c4d47c15c2523/FB-GCL/codes/two_fusion_loss/model_two_fusion.py) ：独立GCN和逐节点attention，contrastive_adj_loss用 exp(归一化余弦) 而非原文未归一化点积；虽然保存temp，实际该路径未除temp。正和/负和之比（含epsilon）；属性中心从在线h_fuse与X加权相乘形成，未detach；属性正掩码X>0（原文式13二值1/0，文字非零）。联合Adam，lambda对应论文beta。分支任务直接给各自GCN梯度，融合目标同时给两GCN和attention梯度，属性中心还给其组成节点梯度。没有单独投影头；get_embedding计算同一融合表示detach。
- [main_fusion.py](https://github.com/graphlearning1/FB-GCL/blob/2c172a7b0f3d6678f320fc849c5c4d47c15c2523/FB-GCL/codes/two_fusion_loss/main_fusion.py)、[utils_data.py](https://github.com/graphlearning1/FB-GCL/blob/2c172a7b0f3d6678f320fc849c5c4d47c15c2523/FB-GCL/codes/utils_data.py)：A标签矩阵显式对称、对角为1，KNN逐行topk，未在该函数中显式对称化/删除自身；编码图加自环。训练不传真实labels/num_class给目标，评价才使用。固定epoch预训练，线性评价冻结，但验证并列时用test较大者，不能作为本项目严格协议。physics批处理及其他入口未全面审计；本轮未运行代码，不声称公开版本一定生成论文所有表格。
- 适配边界：真实非邻居节点作为负确实存在，但没有通常的跨视图身份对比/传统全节点负库；论文§IV-D直接关联GAE结构重建，属性中心依赖非负/二值属性语义。不是完全符合本项目要求的完整训练方案。保留学习职责和融合直接受训练的思想，不默认重新引入重建任务。
- 直接重读[Suitable FB-GCL v3 固定结果@47050415](https://github.com/coinrainy/Suitable/blob/47050415e0d4b970416d46db27d668fba56a7a5f/runs/fb_gcl_reference_v3/results.json)：Cora85.1199（内部reference85.7518），CiteSeer72.7225（73.6725），各一个encoder seed0；明确非作者分类器/数据协议，历史118/test_guided，无新方法贡献。不能把这两个数看成FB-GCL普适劣势；也不能用作者表格假定迁移后提升。

### 2.4 H/Z：同一表示形成链上的不同任务
实际重读[Suitable@ca613f1d predictive_gcl.py L117–154](https://github.com/coinrainy/Suitable/blob/ca613f1dac5f64cc6b2bb1960faa6a73cc517ac5/scripts/predictive_gcl.py#L117-L154)及[W002证据 §3.1](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w002-open-gcl/research/W002_MATURE_METHOD_EVIDENCE_2026-11-27.md)。共享GCN给H，投影给Z；原双视图Z身份真实负任务加权H直接双向跨视图身份CE。H既从Z目标间接更新又直接接收H目标，两者不独立。历史positive-only固定无标签算子组合归一化H为可微目标，只换H跨视图对角分数，不换非对角真实负，target仍身份；不是多正/软身份。CiteSeer特定配方另有负先验与edge gate；最终读取H/历史组合读出随配方。
[positive_alignment_ablation/comparison.json](https://github.com/coinrainy/Suitable/blob/ca613f1dac5f64cc6b2bb1960faa6a73cc517ac5/runs/positive_alignment_ablation/comparison.json)已有W002核查：full/H_off/Z_off/both_off Cora85.2260/82.9105/85.1753/81.7804，CiteSeer74.0819/74.0631/73.6913/73.3834。off不是只关闭对齐梯度，而是删分子与分母正项改用负logsumexp。各臂一个encoder seed、十划分、test_guided；Cora/CiteSeer H权重8/0.03、图和读出等不同，不推出H永远学分类、Z只需均匀性。共同基础另有匹配10seed Cora H正组合+0.4746pp、仅负库+0.0268pp，直接说明同关系在不同学习位置不对称；并非本轮训练或两图普适结论。

### 2.5 关联但未重新展开的成熟近邻
复用W002 §2.3 [CoMM ICLR2025](https://proceedings.iclr.cc/paper_files/paper/2025/file/108030643e640ac050e0ed5e6aace48f-Paper-Conference.pdf)及代码固定 f1fc87f8：共享融合器/投影，以两次完整观察及各部分观察构造六输出，完整—完整与部分—完整双向InfoNCE，共同学习完整最终读出，保留真实实例负。非图论文，理想多模态理论不能直接推广重叠A/X。用户之前未认可W002具体CoMM/CoCLR方案；本轮仅作为明确完整联合学习的比较资产，不恢复原候选。CoCLR交替挖正/自身空间学习留F4；RGRL/RELGCL留F2，不为了数量重复原文。

## 3. 关联认识与研究发展空间（独立分析，不是已建立方法）
| 方式 | 实际训练连接 | 最终表示及真实竞争 | 发展依据与边界 |
|---|---|---|---|
| GraphECL | 同一邻域任务跨模型，内部和跨模型分区共同发挥作用 | MLP；真实节点负 | 两模型不是必须融合，邻域学习如何迁移到最终读出比另加头重要 |
| Sp2GCL | 不同输入共享同一个实例识别任务，梯度共同进入两编码器 | 实际节点代码平均两路；跨来源真实负 | 共同学习可有收益；不能将额外信息和参数、融合及目标独立归因 |
| FB-GCL | 分支有各自关系目标，融合目标反向作用于两路 | 训练过的融合表示；非邻居负/属性中心负 | 独立与联合学习有作者证据，非传统身份对比且结构重建联系明确 |
| H/Z | 多层次目标通过同一编码链共同更新H | H/实际配方读出；传统真实负 | 直接任务与间接任务作用有历史差异，不靠多分支才存在任务协作 |
关联核心：表示形成过程、对比的比较目的、任务间实际连接及最终读出是同一学习系统。不能因为两个方法有两个编码器就视为同一种学习，也不能将FB-GCL套上普通对比就宣称新框架。FB-GCL与CoMM均直接训练最终联合表示，但前者不同图关系、后者完整/部分身份任务；GraphECL和Sp2GCL共享跨路学习方式却因正对象（邻居vs身份）、负分区、最终读出不同而有实质学习区别。H/Z证明不必增加第二编码器才能改变任务组织。
具体节点例（仅说明机制）：A和B相邻，A和C属性相近但不相连。GraphECL使A自身属性表示接受B的结构参照；Sp2GCL使A两来源对应并与B/C真实实例竞争；FB-GCL使拓扑分支学习A-B、属性分支学习A-C，融合同时接受结构关系和属性中心要求；H/Z即使共享一个编码器，也能让H对同一身份采用组合关系目标、Z保持原实例区别。这里不能默认A、B、C同类，差异不等于分类收益。
从成熟方法中保留三个有不同价值的发展入口：
1. **共同完成任务，而不只是多个表示各自学完再拼接。** 从GraphECL的真实跨模型竞争和H/Z多层目标出发，可研究一种表示学习的关系依据如何直接改变另一表示完成真实节点对比的方式；不必把一个模型固定为教师、不默认改正样本。须理解具体竞争对象与相互更新，不能重做W002未认可的交替教学或R4拼接。
2. **不同任务在最终表示上协作。** FB-GCL的分支和融合都训练，历史H直接任务及H关系正的证据支持关注任务真正作用的位置。后续可从保持完整身份/真实负的原生GCL发展直接训练联合表示的方式；与CoMM、FB-GCL及同容量简单融合比较，不能把融合/独立任务本身称创新，不照搬重建。
3. **即使同一个节点表示，也可承担不同种类的比较。** H/Z历史同关系在正/负位置效果不同，GraphECL普通/广义对比在同架构差异大。下一步优先从已有相对、局部/全局、实例关系学习方法理解其比较目的，而非立刻再增加一条分支或一个loss。这一入口可以与B负竞争或E共同学习有实际联系，但F不默认将其解释为群体关系。
这些是后续方法研究入口，不是完整候选或新颖性结论；没有新增公式/网络/训练。

## 4. 质量、局限与具体下一步
本轮目标：完成轻量地图及第一组实质关联研究。完成（F1首轮），总体A/F未完成。实际新增FB-GCL原文、图、公式、消融及作者代码核查、原项目结果；Sp2GCL补核原文和消融，利用已核代码；GraphECL和CoMM继承固定报告，H/Z重读关键源码与历史对照。已有多个实质不同的学习连接及真实负、更新、读出、证据和边界，足以接续F2。未全面覆盖F1所有近邻、未运行任何作者/项目代码；未重新审SP2作者实现、FB-GCL所有批量/数据评价入口、未证明跨图机制收益或论文创新。重要证据纠正：FB-GCL属性维度中心可微、其真实非邻居负不等于传统身份负，源代码评价并列用test；不要直接将该方法宣布合规底座或将项目v3与作者实验混为一谈。
**下一项 F2 第一轮：不同比较任务如何共同学习节点关系。** 以RGRL（CIKM2022，[原文](https://arxiv.org/abs/2208.10493)，[作者代码](https://github.com/Namkyeong/RGRL)）与RELGCL（IJCAI2025，[原文](https://ijcai.org/proceedings/2025/358)）为实际起点，GraphECL、历史H/Z及W005 R3作为桥梁。先恢复已有完整核查，定向补原文、必要代码；区分真实节点身份负与仅在分布归一化中竞争的参照、相对关系对比和不同距离关系排序、更新目标/教师/读出、原作者消融，明确哪些完整方式满足本项目要求；考察如何从多个比较目的理解完整表示学习，不预设必须转成群体、教师或负权。产出至少实质关联认识及下一组发展空间，非强制方法构思；如相关证据已足够可提前请用户选择发展。RGRL目前仅确认题名/官方入口与摘要方向，完整机制和传统负边界留下一轮，不能宣称已核。F3/F4及F1必要补核保留。
待总协调：本报告§2.3 FB-GCL代码证据与§3四种完整学习组织联系、历史H/Z对照边界；待吸收，固定报告提交由本分支STATE记录。按W005路线并行期间只更新本分支，不写main或总协调/Suitable。

## 单篇方法资产入口（2026-11-28 研究资产整理附记）
本组方法已根据原报告及既有固定证据整理为[单篇方法目录（固定提交）](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/4bc67c2667d598f36366ad904b1e421793baf484/research/w005_methods/README.md)：GraphECL、Sp2GCL、FB-GCL（3篇），另H/Z项目内部资产（非论文）。独立文档保存完整学习方式及原文/代码、作者实验与项目证据边界；本文保留关联比较和原轮次成果。此附记不改变原固定报告、不增加研究轮次或声称新增全文/代码核查。
