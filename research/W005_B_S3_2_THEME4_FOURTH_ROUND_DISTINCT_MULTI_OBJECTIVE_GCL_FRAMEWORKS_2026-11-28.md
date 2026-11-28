# W005-B 阶段3.2主题四第四轮：机制不同的成熟多目标GCL组织

日期：2026-11-28  
分支：phase2/w005-b-negative-learning  
状态：**第四轮比较完成；下一步进行主题四覆盖检查**  
研究范围：复用E/F分支已有完整单篇方法文档与固定代码核查，不重复建档、不修改E/F主文档。重点比较MUSE、ASP 2023、FOSSIL、PARETOGNN、GraphTCM；同时定向排除AMPGCL、SMDGCL/CDLG、Contrast-Reg、RGC/DKGCCL等相近资产。未运行任何代码或训练。

## 1. 本轮目的与判断标准

前三轮已覆盖：
- 同一种节点级InfoNCE在不同视图配对中的重复使用；
- 多个表示来源的节点级对比目标；
- 节点—社区/节点—图等不同参照目标；
- 多个负比较分区进入共同分母；
- 同一负样本集合承担不同距离或关系要求；
- 多目标共享编码器、停止梯度/EMA、独立loss累加和最终冻结读出；
- 作者消融、训练日程和读出协议。

本轮只补充**组织方式确实不同**的成熟方法，不以多分支、多视图或loss数量作为新机制证据。比较维度：
1. 各目标的anchor、正样本、负样本和其他比较对象；
2. 是否保留传统真实节点负样本；
3. 目标之间共享哪些编码器、投影头或融合表示；
4. 是共同分母、独立loss相加、交替更新、不同粒度目标，还是共享编码器梯度协调；
5. 最终冻结读出是否直接受各目标影响；
6. 作者消融是否支持组合收益，以及是否符合项目的无标签/未知类别数/冻结线性分类边界。

## 2. MUSE：属性、结构与最终融合表示都承担节点级对比

来源：E分支[MUSE单篇文档](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MUSE.md)，固定文档快照SHA \`0a7ef4c63a692e87f683391bb5303173cf8d4a2b\`；作者预印本v1 arXiv:2307.16026，正式ACM版差异和源码未核。

### 2.1 三个目标的具体职责

MUSE从同一属性图中形成两种信息来源：
- **自身属性表示**：以单位邻接输入GNN，主要学习节点自身属性；
- **结构表示**：以原图邻接输入同一组共享GNN参数，学习邻域结构信息。

它在三个表示上分别使用节点实例对比：
1. \(L_s\)：自身属性表示在原始/扰动观察之间做同节点正、其他真实节点负比较；
2. \(L_c\)：结构表示在原始/扰动观察之间做同节点正、其他真实节点负比较；
3. \(L_f\)：先以节点相关系数融合 \(H_f=H_s+\lambda_iH_c\)，再对融合表示做节点实例对比。

总目标为 \(L_{contrast}=L_s+\beta_1L_c+\beta_2L_f\)。因此，MUSE并非仅分别训练两个表示再拼接；**最终使用的融合表示本身也直接接受节点级对比训练**。

### 2.2 融合控制器的交替更新

控制器由自身表示、结构表示及节点度生成节点级 \(\lambda_i\)。作者目标包含：
- 节点自身与结构表示的余弦相似度项；
- \(\lambda\) 的L2正则；
- \(\lambda\) 均值偏离预设 \(\epsilon\) 的约束。

训练交替进行：
- 固定控制器，使用三个对比目标更新共享GNN和投影参数；
- 固定GNN/投影参数，单独更新控制器。

因此，控制器不是由三个InfoNCE直接端到端更新；它根据当前两个表示调整融合系数，而融合表示仍由 \(L_f\) 直接训练。

### 2.3 负样本、读出和作者证据

三个对比目标均保留其他真实节点作为负样本。预训练目标没有使用真实标签或类别数；K-means中的类别数属于下游聚类评价。最终线性探针使用融合表示 \(H_f\)。

作者v1 Table2在Cora/CiteSeer/PubMed上报告MUSE 82.24/71.14/82.90，GRACE 80.08/71.41/80.15，DSSL 83.06/73.51/82.98。MUSE相对GRACE不是每个数据集都更好，且作者主要研究异配图；其同配结果不能直接证明在本项目真实同配图协议下有稳定优势。Fig.3显示删除任一表示/融合对比会下降，但源码未核，正式版差异、扰动系数路径和严格冻结评价细节仍待核。

**与ArieL/SP-AGCL的区别：** 后两者主要在不同图视图配对上重复同一种节点InfoNCE；MUSE则明确分开自身属性表示、结构表示和最终融合表示，并让融合结果本身成为第三个训练对象，同时交替优化融合控制器。这是不同的多目标组织方式。

## 3. ASP（AAAI 2023）：属性保持、结构保持与跨模块协调

来源：E分支[ASP 2023单篇文档](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/ASP_2023.md)，固定代码commit \`63ef805748e5633adc0a7aec2f1130ae8e464f99\`，文档SHA \`7880c3d3d521076be70da86be17ef9dfc1c8017f\`。

### 3.1 三个节点级比较目标

固定同配主路径中，作者代码实际使用：
\[
L=L(h_0,h_1)+\lambda_1L(z_0,z_1)+\lambda_2L(h_0,z_0).
\]

三项分别承担：
- **结构/高阶表示比较**：局部原图表示 \(h_0\) 与高阶结构表示 \(h_1\)；
- **属性保持比较**：原图属性表示 \(z_0\) 与属性KNN图表示 \(z_1\)；
- **跨模块协调**：共同原图来源的 \(h_0\) 与 \(z_0\)。

三项均按节点身份构造正样本，并让其他真实节点参与负向比较。它不是将所有视图放进一个统一分母，而是三个独立节点级对比目标，在对应分支参数处共同更新。

### 3.2 参数与最终读出边界

实际代码有三个使用中的独立GCN参数模块。最终embedding为 \(h_0+h_1+z_1\)，其中 \(z_0\) 不直接进入最终求和，但通过与 \(z_1\) 共享的属性模块及跨模块损失影响 \(z_1\)。值得注意：
- 跨模块项只直接比较 \(h_0,z_0\)，没有直接对最终求和后的embedding计算对比损失；
- 因此不能说最终读出整体被三个目标直接共同约束；
- 最终求和的不同分支都在训练中被更新，但它们的直接目标并不完全相同。

同配训练路径没有读取真实标签或类别数形成预训练损失；固定高阶传播步数K是实现超参，不等同真实类别数。最终读取代码存在dropout未关闭及评价协议边界，不能把作者表格视为严格复现。

### 3.3 作者证据与适配

作者Table2报告Cora/CiteSeer/PubMed：ASP-J为84.7/73.0/80.7，GRACE为80.9/67.0/80.5。ASP在Cora略低于GRACE，CiteSeer和PubMed有提升。Table4的模块消融主要在异配图上，完整模型相对去跨模块项的变化不能直接外推到同配图。

**与MUSE的区别：** ASP也有属性、结构和跨模块三项节点实例对比，但没有MUSE那样明确的节点级融合控制器及“融合表示自身再做第三项对比”；其实际最终求和表示也没有被直接作为一个整体对比对象。两者不能合并为同一种多视图InfoNCE。

## 4. FOSSIL：节点身份竞争与子图结构匹配共同训练

来源：E分支[FOSSIL单篇文档](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/FOSSIL.md)，固定作者代码commit \`d4703a62e721fa370b325c6364f14791841b4205\`，文档SHA \`bbb2f7fa520720032f4a18fb17e18ee0cbdd52da\`。

### 4.1 两种不同粒度的训练目标

FOSSIL在节点级与子图级同时组织学习：
- **节点级 \(L_{node}\)**：原始图融合表示与生成图融合表示做双向节点InfoNCE；同一节点为正，其他真实节点在视图内/视图间为负，保留传统真实节点负样本。
- **子图级 \(L_{ot}\)**：从原图和生成图中按中心节点采样局部子图，按相同中心形成正子图关系、不同中心形成负子图关系；用FGWD在同一运输计划中结合跨子图特征成本与子图内部结构成本。
- **融合门控 \(L_\theta\)**：根据自身属性与结构表示的相似关系，单独学习节点级结构融合系数。

总目标写作 \(L=L_{ot}+L_{node}+L_\theta\)，但固定代码的更新路径不是三个loss端到端同时更新所有参数。

### 4.2 实际梯度路径与读出

固定代码采用双步更新：
1. 第一阶段将门控系数detach，使用 \(L_{ot}+L_{node}\) 更新编码器和生成器；
2. 第二阶段重新前向，将表示与度信息detach，只用门控目标更新融合系数。

所以：
- 节点/子图比较目标直接更新编码器和生成器；
- 门控目标单独更新融合控制器，不直接通过该步骤更新节点表示；
- 最终冻结读出使用原图融合表示 \(H=H_f+\lambda H_s\)，而不是子图运输计划或生成视图。

这与HCHSM的节点—图/子图BCE判别不同：FOSSIL同时保留节点级真实负InfoNCE，并增加子图之间的结构—特征匹配；子图任务并没有替代节点实例负样本。

### 4.3 作者实验支持与边界

作者Table2中，FOSSIL相对GRACE在Cora、CiteSeer、PubMed、Coauthor-CS分别为80.02/68.24/79.76/94.49，对应GRACE为80.86/65.86/79.84/93.01：四图两优两劣。Table3中加入节点目标后，FGWD-only到FGWD+node的变化为Cora75.19→80.02、CiteSeer65.22→68.24、PubMed77.59→79.76、CS94.61→94.49，CS略降。没有同架构node-only对照，不能量化子图项相对单独节点InfoNCE的独立增益；作者表中简单mean-pooling+node对比在CiteSeer、CS等设置还高于完整FGWD配方。

项目适配上，FOSSIL保留真实节点负样本、不依赖真实类别数，最终使用冻结融合节点表示做线性分类；但公开代码的线性评价存在按test accuracy保留最佳结果的问题，不能直接作为严格协议基线。子图大小是粒度超参，不是类别数。

**与gCooL/HCHSM的区别：** gCooL的额外任务是节点—社区中心比较；HCHSM主要是corrupted-view的节点—图/子图BCE；FOSSIL则是节点实例对比InfoNCE与子图结构—特征运输匹配并存。这是本轮最明确的“保留真实节点负任务，同时增加不同对象单位的结构比较”实例。

## 5. PARETOGNN：共享编码器上的梯度协调，但不是合规GCL底座

来源：F分支[PARETOGNN单篇文档](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/PARETOGNN.md)，固定作者代码commit \`e6092b0a3db0b93342482cfcc295162ae284d0c3\`，文档SHA \`e47e02c305f9c4b4ad45a45a5887a4a183a255bf\`。

PARETOGNN是一般图多任务自监督框架，共享一个GNN encoder，五项预训练任务各有自己的采样路径和task-specific projection/decoder：
1. 特征重建；
2. 边存在性预测；
3. 表示去相关；
4. 节点—图级互信息；
5. 节点—子图级节点实例对比MI-NSG。

其中只有MI-NSG是标准节点级实例对比：同一节点跨观察为正，其他真实节点在同视图和跨视图进入负样本矩阵。其余任务使用被遮蔽特征、真实边/采样非边、特征打乱corrupted nodes或协方差约束，不能统称为传统节点负样本任务。

### 5.1 MGDA协调的实际对象

作者在共享encoder参数 \(\theta_g\) 上求各任务梯度的最小范数凸组合：
\[
\min_{\alpha_k\ge0,\ \sum_k\alpha_k=1}
\left\|\sum_k\alpha_k\nabla_{\theta_g}L_k\right\|_2^2.
\]

固定代码先逐任务反传收集共享encoder梯度，再用Frank-Wolfe近似求解权重；随后重新前向各任务并以权重和更新共享encoder及task-specific heads。MGDA核心协调的是**共享encoder梯度**，不是所有任务头之间的梯度，也不是逐节点动态路由。最优权重可以为零，因而不保证每个任务每一步都对encoder产生正贡献。

### 5.2 作者结果和项目边界

作者Table1节点分类平均rank为PARETOGNN 1.9，普通加权和版本2.1；但单图有反例，如WikiCS 82.87 vs 83.09、Computers 90.75 vs 90.81。MGDA的优势在link prediction和partition prediction更明显，不能将其概括为冻结节点分类普遍大幅提升。

**定位：** PARETOGNN提供了成熟的共享encoder梯度协调算法和真实任务冲突处理参照，但任务池包含特征重建与边预测，且只有MI-NSG保留传统节点级真实负样本。因此它是主题四的**跨任务梯度协调邻近参考**，不是本项目直接方法底座；不把其重建/预测任务带入本项目主方向。

## 6. GraphTCM：任务独立训练后再测量可迁移性和融合，不是联合训练

来源：F分支[GraphTCM单篇方法文档](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GraphTCM.md)，固定作者代码commit \`e742bda73b5ad4f80a2c2d1100e4dcb4e35fe38b\`，文档SHA \`c5a72aac8366632c5e36642c08a142b477d32af5\`。

GraphTCM先分别训练八种自监督任务，得到各自冻结节点表示；再通过跨任务线性探针损失比估计任务间迁移性，学习任务关系，并组合独立任务表示。它不共享一个encoder同时训练所有任务，也不在训练时累加任务梯度。

其任务池包含属性/结构重建、属性性质/距离预测、DGI及子图对比等；因此它不保留一个统一的传统真实节点负样本GCL目标。作者Table5的任务组合结果支持“不同任务表示的线性可迁移性可以作为组合依据”的研究思路，但不能证明联合训练的梯度兼容，也不构成项目直接方法。

**与PARETOGNN的区别：**
- PARETOGNN：同一encoder、同一训练过程中用MGDA协调多任务梯度；
- GraphTCM：各任务独立训练，随后用线性迁移能力估计任务关系并融合表示。

二者处理的不是同一个问题：前者协调训练时的共享参数更新，后者估计训练后任务表示之间的可迁移性。

## 7. 相近资产的定向排除

| 方法 | 与本轮最接近之处 | 本轮不计作新的独立组织方式的原因 |
|---|---|---|
| **AMPGCL** | ASP式多视图节点对比，再加Jaccard关系预测头 | 与ASP主线相近；预测辅助头及固定代码广播/读出问题不构成新的合规核心任务 |
| **SMDGCL** | 多语义子空间表示 | 多个子空间共享同一正/负关系矩阵并复用同类节点对比目标，尚未形成不同目标职责 |
| **CDLG** | 多通道/解耦表示及跨通道负关系 | 与SMDGCL/ASP通道路线邻近；未显示新的对象单位或独立任务更新方式 |
| **Contrast-Reg** | 在基础GCL外增加原始/腐化节点判别正则 | 与DNGCL的原始/增强节点判别属于相近腐化样本辅助任务，不形成新的多目标组织大类 |
| **G-Zoom/HCHSM** | 节点—子图/图级多粒度目标 | 已在前轮核查；负对象主要是corrupted views，不是保留传统真实节点负样本的完整多任务框架 |
| **RGC/DKGCCL/MHGC/RCLG/SCGAT/FCGL** | 节点—群体/聚类或多粒度目标 | 存在类别数K、聚类评价、真实节点负池缺失或全文/代码不完整等边界；保留邻近资产，不作为项目直接合规底座 |
| **h-GCL** | 节点/局部/全局多粒度目标 | 现有正式预览未暴露完整核心分母、负样本池和可执行实现，不据摘要补写机制 |

## 8. 本轮形成的实质认识

本轮补充后，主题四中“多目标组织”至少覆盖以下不同方式：

1. **不同表示来源上的多个节点实例对比任务**：MUSE、ASP。二者都保留真实节点负样本，但MUSE让最终融合表示直接接受第三项对比，并交替更新融合控制器；ASP通过属性保持、结构保持和跨模块协调三个目标共同训练，最终求和读出并未直接作为整体对比对象。
2. **节点实例对比与原型语义比较共同训练**：S3-CL。结构任务保留真实节点负样本，但按DPMM伪原型分配筛选负候选；语义任务让节点与所属原型为正、其他原型为负，两个目标共同更新共享encoder。它是本轮最贴近项目硬约束的新增参考，但官方main代码与论文方法不一致。
3. **节点级身份竞争与子图级结构匹配并存**：FOSSIL。节点InfoNCE保留真实节点负样本，FGWD在子图单位比较属性与结构；门控参数另行更新，最终读出是原图融合节点表示。
4. **共享encoder上的多任务梯度协调**：PARETOGNN。MGDA明确改变共享encoder的梯度合成，但任务池包含重建/预测，只有一个任务保留传统节点负，故只作为邻近机制参考。
5. **独立任务训练后的表示关系估计与融合**：GraphTCM。它研究的是任务间可迁移性，不是联合训练或梯度冲突。

这些组织方式不应与ArieL/SP-AGCL的“同一种节点InfoNCE在多个视图配对中重复使用”混为一类，也不应把MUSE/ASP的多个节点InfoNCE自动称为不同语义目标：它们的样本单位仍是节点身份，真正差异在表示来源、模块职责和融合路径。

## 9. 项目适配判断

- **MUSE**：预训练保留真实节点负、未用真实类别数；机制上可直接参考，但主要面向异配图、正式版/源码未核、同配作者结果不稳定。
- **ASP 2023**：同配代码路径保留真实节点负，未用真实标签/类别数形成预训练目标；作者表有正面结果，但最终求和读出未直接接受对比目标，推理dropout和评价协议需注意。
- **S3-CL**：论文层面不使用真实标签/类别数，保留经不同伪原型关系筛选的真实节点负样本，并增加节点—原型语义对比，最终冻结线性分类；但公开main代码没有实现论文的多尺度结构对比/DPMM动态K/动量分支，不能直接复现论文机制。
- **FOSSIL**：保留传统节点负，并增加不同粒度子图匹配；不使用真实标签/类别数，冻结线性读出；公开代码存在test-max选择问题，作者消融未给同架构node-only对照。
- **PARETOGNN**：共享encoder梯度协调机制值得借鉴，但任务池含预测/重建且仅一个节点身份负任务，不符合本项目完整训练目标。
- **GraphTCM**：任务迁移性和独立训练后融合可作为分析参照，不是无监督节点级真实负样本GCL底座。

本轮不提出新方法，不将上述方法直接合并，不启动训练。

## 10. 完成度与下一步

**本轮完成：** 复用E/F既有完整方法资产，补充MUSE、ASP、FOSSIL、PARETOGNN、GraphTCM五种不同任务组织方式；定向排除AMPGCL、SMDGCL/CDLG、Contrast-Reg及若干聚类/多粒度邻近方法，避免把多分支或多loss数量误计为新机制。

**质量判断：** 本轮真正新增的是三种此前主题四地图未充分展开的组织方式：节点—子图不同对象单位的联合训练（FOSSIL）、共享encoder的梯度协调（PARETOGNN）、独立任务训练后的可迁移性估计与表示融合（GraphTCM）；MUSE/ASP则细化了不同表示来源节点对比与最终融合读出的差别。直接项目适配仍以MUSE/ASP/FOSSIL为主要证据参照，PARETOGNN/GraphTCM只作邻近机制参考。

**下一项：主题四定向覆盖检查。** 对照B/E/F方法目录与R1–R16，确认是否还有未纳入、且确实改变任务对象单位、共享参数更新或最终读出职责的成熟多目标GCL方式。若无新的机制类别，则主题四阶段性收束，转入B-S3.3作者证据与项目历史实验整合；若有则只补关键方法。无训练授权、无正式选题。


## 11. 补充发现：S3-CL是此前主题四地图遗漏的直接节点—原型多目标方法

来源：E分支[S3-CL单篇方法文档](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/S3_CL.md)，固定论文机制核查文档SHA \`bdf6812cc1c3dd232c80aa44eeead1b1ce77c433\`。论文为AAAI 2023 *Eliciting Structural and Semantic Global Knowledge in Unsupervised Graph Contrastive Learning*，正式全文与固定作者main代码的边界已在E分支单篇文档核查。

### 11.1 论文中的两个目标如何共同训练

- **结构目标 \(L_{str}\)**：从原始图的不同传播尺度形成节点表示；局部尺度表示与更高阶同节点表示构成正样本。负样本是其他真实节点，但论文进一步按DPMM伪原型分配筛选：从被分配到不同原型的真实节点中采样负样本。因此它既保留真实节点身份负对象，又让伪群体关系改变负候选集合。
- **语义目标 \(L_{sem}\)**：根据共享表示运行DPMM推断动态原型和节点成员分配；节点与所属原型为正，其他原型进入负向softmax分母。
- 两个目标共享节点encoder，按论文 \(L=\gamma L_{str}+(1-\gamma)L_{sem}\) 联合优化；原型来自伪分配，不使用真实标签或预设真实类别数。最终读出为融合传播尺度后的节点表示，作者论文报告linear evaluation。

因此S3-CL与gCooL的区别不只是“都有节点—群体目标”：
- gCooL使用节点实例对比InfoNCE、DeCA社区分配、节点—社区对比；固定代码DeCA主要更新中心，且公开配置K接近真实类别数；
- S3-CL论文以DPMM动态推断未知K，节点—原型语义目标直接进入共享encoder，同时用伪原型分配筛选结构目标中的真实节点负候选。
它也不同于NCLA：S3-CL不把所有邻居转成正样本，而是以伪原型关系确定哪些真实节点进入负样本集合。

### 11.2 作者消融支持到什么程度

正式论文Table 3（Cora/CiteSeer/PubMed）：
| 版本 | Cora | CiteSeer | PubMed |
|---|---:|---:|---:|
| 去掉结构目标 | 83.3±0.3 | 73.1±0.2 | 80.0±0.3 |
| 去掉语义目标 | 82.2±0.5 | 71.9±0.4 | 79.3±0.2 |
| 完整S3-CL | 84.5±0.4 | 74.6±0.4 | 80.8±0.3 |

作者消融支持结构与语义目标在其论文协议下均有贡献。但不能从表格推断二者梯度始终互补，也不能据此认证作者公开main脚本实现了论文完整方法。

### 11.3 论文—代码差异与项目边界

固定作者main路径：
- 实际结构对比没有实现论文的多尺度同节点正关系；代码中两个视图变量指向同一个embedding；
- 聚类管理器调用固定KMeans（默认K=3），而不是论文的DPMM动态未知K；
- 没有在主训练路径中实现论文所述动量encoder/prototype推断；
- 公开评价脚本主要提供聚类评价，不能作为论文冻结线性评价的等价复现。

因此，**论文机制层面**S3-CL是直接值得纳入主题四比较的节点级多目标GCL：真实节点负样本、未知K的伪原型关系和节点—原型语义目标共同塑造节点表示；**代码层面**当前公开main路径不忠实实现论文，不能直接运行复现并把结果归因于S3-CL论文配方。

### 11.4 对主题四的增量

S3-CL补上了一种此前未被充分区分的组织方式：

**伪原型关系同时影响传统节点负候选，并通过独立的节点—原型语义目标直接更新共享节点表示。**

这比单纯在InfoNCE之外附加一个聚类loss更紧密：伪原型既影响结构目标中哪些真实节点承担负角色，也构成另一目标中的正/负比较对象。它是主题四覆盖检查中必须保留的直接机制，不因作者代码不一致而否定论文机制，但实现复现证据必须单独标记。


## 12. 覆盖检查中发现的补充直接/邻近机制：MERIT、Str-GCL、POT与HALO

本轮进一步对照F-R17、F-R29及其单篇文档，发现前三轮主题四地图还没有明确登记以下机制。它们不是MUSE/ASP/FOSSIL的重复，需补充到主题四覆盖地图。

### 12.1 MERIT：EMA目标网络上的跨网络对比 + 当前网络跨视图对比

来源：F分支[MERIT单篇文档](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MERIT.md)，固定作者代码commit \`f36e9a99915a3855cf01b9dbd52f17e3f336f8fb\`。

MERIT将两种比较目标共同训练：
- **Cross-network \(L_{cn}\)**：online predictor输出与另一观察的EMA target encoder/projector节点表示比较；同ID为正，其他真实节点target表示为负。
- **Cross-view \(L_{cv}\)**：两个online predictor输出之间做同ID正样本比较，其他真实节点进入同视图/跨视图负项。
- 总目标为 \(\beta L_{cv}+(1-\beta)L_{cn}\)，online encoder/projector/predictor接收梯度，target分支停止梯度并通过EMA更新。

最终读出使用原图GCN与扩散图GCN的online pre-projector表示求和，不读取教师/投影头。它不是单纯多视图同类InfoNCE：一项使用EMA target作为正/负key，另一项在online表示之间竞争。传统真实节点负样本在两类任务中均保留。

边界：固定代码的cross-view分母与论文Eq.(10)不等价；每轮只在连续索引裁剪的2000节点池内比较；公开evaluation按test accuracy选早停/结果，不符合项目严格测试隔离。作者Table2 Cora/CiteSeer/PubMed的GRACE→MERIT为80.0→83.1、71.7→74.0、79.5→80.1；Table3移除单个目标后的差异有限，不能说历史教师或双任务普遍带来大幅增益。

### 12.2 Str-GCL：主节点实例对比InfoNCE + 训练专用规则表示自对比 + 主/辅分布匹配

来源：F分支[Str-GCL单篇文档](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/Str_GCL.md)，作者稿与固定代码commit \`ff89406d9e87ff4f405fdaaa19439cfaa2d75141\`已核。

作者组织：
- 主分支：普通双视图节点实例对比InfoNCE，保留真实异节点负样本；
- 辅助规则表示分支：根据无标签结构/属性规则分数产生辅助节点表示，在同视图内做自身正、其他真实节点负的辅助自对比；
- 跨分支分布匹配：对两视图主/辅表示的均值与协方差做MSE匹配。

三个目标共同更新主/辅表示模块，但辅助分支不进入最终分类；它通过共享投影和矩匹配影响主表示。这里的新增任务不是另一个正样本来源，而是训练专用辅助表示与主表示分布协调。

代码边界：作者规则权重 \(q_i\) 在辅助自对比的归一化路径中可能相消，但仍通过矩匹配影响主表示；不能将其直接解释为节点loss权重。作者Table2在CiteSeer/Photo等数据上完整配方优于删项版本，但Cora只rule项低于基础；且没有匹配普通辅助MLP的强对照。最终读原图未投影GCN，辅助分支不直接读出。

### 12.3 POT：基础节点InfoNCE + 正样本/平均真实负关系的最坏情形稳定性目标

来源：F分支[POT单篇文档](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/POT.md)，复用此前integrated-review的完整历史机制报告及NeurIPS2023原文/作者GRACE代码核查。

POT保留普通双视图身份正与真实异节点负的NCE，同时对每个节点构造 \(W_i=\mathrm{normalize}(z_i)-\mathrm{mean}_{j\ne i}\mathrm{normalize}(z_j)\)，用另一观察的anchor与 \(W_i\) 的关系形成worst-case lower-bound/compactness分数，再将两个方向的分数作为BCE logit与全1目标训练。总目标为 \((1-\kappa)L_{NCE}+\kappa L_{POT}\)。

这不是新的负样本采样或困难负挖掘；它用同一个正样本和平均真实负集合形成的方向，额外约束另一个视图的节点表示。最终冻结读出仍为原图encoder。

项目边界：理论最坏情形界限不等于实际增强下的严格认证；作者代码的传播界实现与论文公式有差异，且引文图评估split解包顺序存在问题。POT已有历史项目实验和理论核查，不应重复作为新论文资产；但它应进入主题四的“基础NCE+稳定性辅助目标”类别。

### 12.4 HALO：群体分配关系改变节点级负项权重 + swapped assignment一致性

来源：F分支[HALO单篇文档](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/HALO_IJAR2026.md)，固定作者代码commit \`dc73ac0f40fdeef86979787a2504986eca1ff907\`静态核查。

HALO并不是另加一个centroid InfoNCE：
- 节点级对比仍以同节点跨视图为正，其他真实节点全部进入分母；
- 两视图cluster assignment差异与节点相似度结合，形成pairwise weight，改变不同真实节点负项对anchor的贡献；
- 另有Sinkhorn/swapped assignment一致性目标训练cluster head和共享encoder。

因此它提供一种“群体分配关系改变节点比较权重，但不替换真实节点负对象”的不同组织方式。与S3-CL按伪原型筛选负候选不同，HALO保留其他真实节点在分母中，通过pair weight改变其贡献。

项目边界：公开代码按数据集类别数硬编码cluster数，且下游主要是聚类评价；不能作为本项目直接合规方法，但可作为关系权重与节点负竞争共同训练的邻近机制。

### 12.5 其他R17–R29资产的定向边界

- **C-AFGCL**：基础局部任务将一阶邻居作为正、其他真实节点为负；再增加global propagation instance-discriminative分支和attribute reconstruction分支。它不是保留GRACE同ID正样本的纯辅助任务配方；重建目标与完整负池/梯度路径缺少全文代码证据，不作直接候选。
- **MS-CIA**：摘要确认subgraph-level、graph-level、node-level三粒度目标；二级分类出现InfoNCE node-instance与JS node-graph双任务线索，但原文公式、负池、联合梯度和冻结读出未核，保持部分证据。
- **HyperGCL**：三个粒度任务共享节点视图，但论文包含真实标签交叉熵/监督分类，不满足无监督预训练约束。
- **MDGCL（Multiple Graph Diffusion Methods）**：PPR/Markov扩散把全局信息放进视图，训练仍是同ID跨视图正、其他真实节点负的local-local InfoNCE；不是独立global task。
- **MHGCL-HA**：多个hop/head输出使用同一种节点实例对比InfoNCE，属于同一任务在多表示配对中重复，不是不同任务类型。
- **CurGL**：在实例判别和聚类判别之间按节点动态分配任务，但节点可能退出实例负竞争，不符合持续保留传统真实节点负样本的要求。
- **MGDRL**：node-subgraph/subgraph-subgraph对象任务值得保留，但没有独立node-node节点实例对比InfoNCE，不能作为完整保留传统节点负池的直接方案。
- **RGC/MHGC/RCLG/CGWD/DPCAC/IGCL-CS**：分别有未知K聚类、真实类别数、中心替代真实节点负、聚类评价或测试选择等边界，作为群体任务邻近参照，不计直接合规覆盖。

