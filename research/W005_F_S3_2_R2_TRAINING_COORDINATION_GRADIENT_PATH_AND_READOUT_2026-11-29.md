# W005-F S3.2 R2：训练协调、梯度路径与最终节点表示比较

日期：2026-11-29  
阶段：W005-F方向内部知识整合 / F-S3.2  
状态：**R2完成。** 本轮比较同一步联合更新、交替更新、EMA/target参照、全局任务权重、共享编码器梯度协调、block级时间调度及独立任务训练后融合，并核对最终冻结读出。没有新增论文池、方法候选、正式选题或实验。

主要依据：
- [F-S3.2 R1：学习对象与关系信息作用位置比较](W005_F_S3_2_R1_TASK_OBJECTS_AND_RELATION_CONTROL_COMPARISON_2026-11-29.md)
- [F-S3.1 R3：统一任务地图反向压力审查](W005_F_S3_1_R3_REVERSE_PRESSURE_AUDIT_2026-11-28.md)
- F分支gCooL、DCMSL、S3-CL、MERIT、LCN、MUX-GCL、CaliGCL、AutoSSL、PARETOGNN、ControlG、GraphTCM等既有单篇主文档；
- E分支FOSSIL、MUSE、ASP主文档；
- B分支S3.2主题四前四轮报告，尤其[梯度相互作用与节点角色变化](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/W005_B_S3_2_THEME4_GRADIENT_INTERACTIONS_AND_NODE_ROLE_CHANGES_2026-11-28.md)、[作者消融、训练日程与冻结读出](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/W005_B_S3_2_THEME4_ABLATION_SCHEDULE_AND_FROZEN_READOUT_EVIDENCE_2026-11-28.md)、[不同多目标GCL组织](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/W005_B_S3_2_THEME4_FOURTH_ROUND_DISTINCT_MULTI_OBJECTIVE_GCL_FRAMEWORKS_2026-11-28.md)；
- Suitable历史[实验现象汇总](https://github.com/coinrainy/Suitable/blob/2c519a1f04bc9b41e054fa1d569b95c4fd30f2c8/reports/experiment_phenomena/README.md)、[W004完整记录](https://github.com/coinrainy/Suitable/blob/e1b7b897eb7bd853796f253a6d930eb7edebb620/reports/w004/README.md)和[W003记录](https://github.com/coinrainy/Suitable/blob/43412707d857c4328324db61f33876c07b9ea095/reports/w003/REPORT.md)。

---

## 1. 先把几种经常被混称为“多任务协同”的训练方式分开

### 1.1 独立损失在同一次更新中共同作用

若两个目标分别计算损失，并在共享编码器参数 \(\theta\) 上相加：

\[
L(\theta)=\lambda_1L_1(\theta)+\lambda_2L_2(\theta),
\qquad
\nabla_\theta L=\lambda_1\nabla_\theta L_1+\lambda_2\nabla_\theta L_2.
\]

两个目标各自有自己的归一化和损失值，最后在共享参数处累加梯度。梯度可能方向相近、部分重合或相反；仅凭“共同更新”不能判断互补或冲突。

### 1.2 多个比较项处于同一个InfoNCE分母

这不是两个独立损失的简单相加。各负项先共同进入同一个softmax分母，其归一化概率会相互影响。某个负项的贡献不仅取决于它自己的相似度，也取决于同一分母里的其他项。

因此要分清：
- **一个InfoNCE里有多个负比较分区**：共同分母内竞争；
- **多个独立InfoNCE相加**：独立归一化后，在共享参数处累加梯度；
- **两个任务共用候选但目标分布不同**：候选相同，不代表优化要求相同。

这项区分已在B分支主题四第二轮完成，F本轮沿用，不重新建立一套术语。

### 1.3 交替更新参数，不等于交替执行两个GCL任务

有的方法先更新节点编码器，再固定编码器更新关系判断器或融合系数；也有的方法在每个M-step里仍然同时计算多个损失。要分别记录：
- 哪些参数在当前步骤可训练；
- 哪些表示被detach或stop-gradient；
- 这一阶段是否仍计算节点对比损失；
- 新更新的判断器/中心/系数会不会改变下一阶段的样本角色或最终读出。

### 1.4 EMA/target参照不等于第二个独立训练任务

target/teacher通常不接收当前对比损失的梯度，而由online参数的指数移动平均更新。它仍会影响后续训练，因为online节点要与它产生的正/负参照比较；但不能说target分支和online分支在同一步共同反向传播。

### 1.5 任务权重、梯度协调和训练时间分配是三种不同控制

- 任务权重：改变各loss对共享参数更新的系数；
- 梯度协调：先看各任务在共享参数上的梯度，再决定如何合成；
- 时间分配：改变每个任务实际执行多少次参数更新，而不是直接改变同一步loss的权重。

独立任务预训练后再融合则又是另一种情况：任务之间根本没有共享编码器的联合梯度。

---

## 2. 直接GCL方法：同一步联合更新时，真实梯度路径并不相同

### 2.1 gCooL、DCMSL与S3-CL：都包含节点和群体目标，但群体目标如何更新节点差别很大

| 方法 | 同一步优化什么 | 群体/原型参照如何产生 | 对节点编码器的实际作用 | 最终冻结读出 |
|---|---|---|---|---|
| [gCooL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/gCooL.md) | 节点身份、DeCA分配、节点—社区比较按加权目标组织 | 可学习社区中心；代码用硬成员分配，社区key为另一视图成员均值 | 节点身份和community contrast更新GCN；DeCA输入H被detach，主要更新社区中心；community key也detach，梯度主要从anchor节点侧回传 | 原图GCN投影前节点表示 |
| [DCMSL](w005_methods/DCMSL.md) | 节点对比与社区均值对比同一步联合优化 | 固定Leiden分组；同一投影表示按组求可微社区均值 | 节点损失和社区损失均通过共享投影/GCN更新；社区均值路径将梯度分回成员 | 原图GCN投影前节点表示 |
| [S3-CL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/S3_CL.md) | M-step中结构节点对比与节点—原型语义目标共同优化online encoder | E-step根据动量表示推断DPMM原型和成员 | 两项损失均更新online encoder；原型推断/动量target不接收当前损失梯度，target之后由EMA更新 | 混合传播输入经冻结encoder得到的投影前节点表示 |

这三种方式不能只用“节点任务+群体任务共享编码器”概括。

**gCooL的关键细节：** 论文表面上有三项loss，但固定代码中的DeCA分配输入detach，主要更新社区中心，不直接更新GCN；community contrast的社区key也detach，只有在线anchor节点侧经该项更新编码器。DeCA仍可能通过后续重新计算成员关系影响之后的训练，但这不是DeCA损失直接回传到当前节点表示。

**DCMSL的关键细节：** 社区均值没有detach。同组多个节点共同形成一个可微表示，社区损失可以通过均值路径回传到各成员；每个成员的社区均值梯度按组内成员数分摊，再叠加各自的节点身份梯度。这与gCooL的停止梯度社区key是实质差异。DCMSL固定作者代码中的Leiden分组和参数配置已核，但正式全文及数值消融未取得，不能把代码机制升级成作者实验的独立因果结论。

**S3-CL的关键细节：** E-step/M-step交替的是原型与成员推断、online编码器优化；不是结构任务和语义任务轮流训练。两个目标在M-step中按论文权重共同更新online encoder。动量分支产生原型参照，结构任务的真实节点负候选又按不同伪原型筛选。论文Table3对结构/语义目标分别有消融支持，但公开main脚本并没有忠实实现论文的多尺度、DPMM和动量路径，不能把脚本当成论文配方的复现。

### 2.2 MERIT：online与EMA target共同构成两类比较，但只有online分支接收梯度

[MERIT](w005_methods/MERIT.md)同时保留两种真实节点竞争：

- Cross-network：online predictor表示与另一观察中的EMA target节点表示比较，同ID为正、其他真实节点target表示为负；
- Cross-view：两个online predictor表示之间执行同ID身份比较，使用同视图和跨视图的其他真实节点负样本。

两个目标按权重组合，在同一次online更新中共同反传到online encoder、projector和predictor。target encoder/projector停止梯度，只在online更新后通过EMA更新。

最终读出并不是target或predictor，而是原图和扩散图上的online GCN投影前节点表示相加。由此可见：**target没有直接梯度，却通过后续正负key改变online表示学习；它也没有进入最终冻结读出。**

作者Table2报告MERIT相对GRACE在Cora、CiteSeer、PubMed、Photo、CS上分别为80.0→83.1、71.7→74.0、79.5→80.1、81.8→87.4、90.1→92.4。但固定公开代码的cross-view损失把论文中两个独立log项合并为一个log，且评价脚本用test accuracy选早停/结果。因此作者结果、论文目标和固定代码执行路径必须分开，不能把这些数字当成项目复现。

### 2.3 LCN与MUX-GCL：多个表示层共同训练，但核心仍可能是同一身份任务

- [LCN](w005_methods/LCN.md)：浅层与深层节点表示执行身份对比，固定代码另有输入属性到浅层的辅助InfoNCE。两项有独立分母，但梯度覆盖不同：层间目标更新浅层和深层路径；输入—浅层辅助项更新输入变换、浅层表示和共享decoder，不直接使用深层表示。最终只读深层GCN输出。
- [MUX-GCL](w005_methods/MUX_GCL.md)：最终层表示固定作为一侧，另一侧遍历不同层的节点表示；所有跨尺度目标加权后共同更新共享GCN。中间层作为训练参照，最终只读最后一层，不拼接所有层。PAE的拓扑patch affinity改变真实节点负贡献，不是额外的node-to-prototype任务。

它们说明“多表示共同训练”有两种不同价值：可以让中间层直接参与最终层的训练，也可以给浅层和深层不同的梯度职责；但不能因为有多层、多loss，就声称学习了多个独立语义任务。LCN作者消融在Cora/CiteSeer/DBLP上完整版本相对最佳单项仅约+0.2/+0.1/+0.2个百分点，PubMed反而约−0.3个百分点，组合收益并不跨图稳定。MUX-GCL作者消融支持MPC和PAE在其协议下有贡献，但公开代码缺依赖/配置并存在test-selection问题，尚不能视为项目复现。

---

## 3. 交替更新：真正变化的是“谁先更新、谁被固定，以及更新结果如何进入下一步”

### 3.1 三种不同的交替组织

| 方法 | 交替的对象 | 每一步实际做什么 | 最终表示如何形成 | 证据边界 |
|---|---|---|---|---|
| [CaliGCL](w005_methods/CaliGCL.md) | 节点编码器与关系判断器 | 先用分块相似度训练节点编码器；再用图连接与属性近邻关系训练判断器；之后固定判断器更新节点对比关系，再用新表示更新判断器 | GCN节点表示 | 论文核心流程已核；代码未取得，公式12–14及detach/optimizer细节仍有歧义 |
| [FOSSIL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/FOSSIL.md) | 编码器/视图生成器与融合门控 | 第一步detach门控系数，用节点InfoNCE+子图匹配更新编码器/生成器；第二步detach表示和度，只更新融合系数 | 原图融合表示 \(H=H_f+\lambda H_s\) | 原文与主代码核心已核；代码的子图代价、采样和测试选择有边界 |
| [MUSE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MUSE.md) | 表示编码器/投影头与融合控制器 | 固定控制器训练属性、结构及融合表示的节点对比；再固定编码器/投影头，单独更新融合控制器 | 最终融合节点表示本身参与第三项对比 | 以作者预印本v1为依据；正式版差异、源码、λ范围和实际detach仍待核 |

这三种交替并不等价。

- **CaliGCL**让一个模型学出的关系判断结果，重新决定之后哪些节点承担正/负比较角色。关系判断器的输出会改变后续GCL任务本身。它是“表示学习—关系判断—重新组织节点比较”的反馈过程，但实际代码与精确梯度路径尚未核实。
- **FOSSIL**的节点身份InfoNCE与子图匹配在编码器更新阶段共同作用；融合门控在另一阶段单独更新。门控并不是从节点对比损失直接接收梯度，而是通过独立的融合系数目标学习。最终融合表示仍直接参与节点对比。
- **MUSE**同样分开更新表示和融合控制器，但融合表示本身也参与对比目标。它与FOSSIL在控制器目标、子图任务及参数更新路径上不同。

所以“交替更新”必须说明交替的是任务、模型参数组，还是关系估计与样本角色；不能只按训练循环里有两个阶段就归为同一机制。

### 3.2 S3-CL的E/M与MERIT的EMA也不是上述参数组交替

- S3-CL在E-step推断伪原型，在M-step同时优化结构与语义目标，再更新动量编码器；
- MERIT每次online更新后EMA更新target，online损失始终共同计算cross-network与cross-view目标。

它们都存在target/状态更新，但不是让两项GCL任务轮流占用同一个编码器。

---

## 4. 任务权重、梯度协调和分时执行：三种不同控制层级

### 4.1 AutoSSL：用全图代理调整任务loss权重

[AutoSSL](w005_methods/AutoSSL.md)共享一套GCN编码器，五项任务各有自己的判别/预测头；各任务loss加权后更新共享encoder。

- ES版本用CMA-ES搜索全局任务权重，每组候选权重对应训练共享encoder并计算伪同配性；
- DS版本通过一步元梯度近似在线调整权重，梯度从伪同配性代理经参数更新路径回到任务权重；
- 代码中的各权重限制在[0,1]，但不要求总和为1，因此权重变化还会改变总loss尺度。

它控制的是**全图层面的任务loss权重**，不是逐节点任务分配、不是任务执行时间，也不是直接根据各任务梯度冲突来协调。

项目边界：五个任务中只有DGI是互信息对比且负对象为corruption；PAIRSIM/PAIRDIS是伪关系目标，不是标准同ID正/真实异ID负InfoNCE；任务池还含其他邻近自监督目标。它是任务权重搜索参考，不是项目直接GCL底座。

### 4.2 PARETOGNN：按共享encoder上的任务梯度来决定合成方向

[PARETOGNN](w005_methods/PARETOGNN.md)每次迭代先分别计算各任务对共享encoder的梯度，再用MGDA近似求一个最小范数凸组合，最后用该权重组合更新共享encoder。作者代码中，task-specific heads随后随加权总loss更新；MGDA的核心协调对象是共享encoder参数，不是所有任务头之间的梯度。

它和AutoSSL的区别：
- AutoSSL根据伪同配性代理选权重；
- PARETOGNN根据当前共享encoder上的任务梯度几何关系选权重。

MGDA的最优权重可以让某个任务为零，因此它不保证每项任务在每一步都直接推动encoder。作者节点分类平均rank为1.9，相比普通加权和版本2.1，优势有限且有单图反例；link prediction等其他任务上的差异更明显。

项目边界：PARETOGNN的五项任务包括重建和边预测，只有MI-NSG保留标准节点身份负样本；只作为共享encoder梯度协调的邻近参考，不把预测/重建任务带入项目核心训练。

### 4.3 ControlG：按block给不同任务分配训练时间

[ControlG](w005_methods/ControlG.md)不是在同一步把多个loss加权求和。每个训练block只执行一个选中的任务，连续更新若干步；下一block再根据当前计划和累计执行次数选择任务。

- SENSE估计任务损失、梯度在图上的变化特征及任务梯度冲突；
- PLAN根据任务状态确定每个epoch的目标block份额；
- CONTROL用累计执行次数与目标份额之间的差额决定下一个block运行哪个任务。

它改变的是**任务实际得到多少次参数更新**，而不是同一步的loss系数。分时执行避免同一次参数更新混合多个任务梯度，但不自动消除跨block干扰、遗忘或顺序依赖。

项目边界：原任务池含预测与重建，没有传统节点身份负样本GCL；作者稿/代码的一致性仍未完全核实。只保留任务时间组织的机制参考。

---

## 5. GraphTCM：独立任务训练后融合，不存在共享encoder的联合梯度

[GraphTCM](w005_methods/GraphTCM.md)先分别训练多种自监督任务，得到固定节点表示 \(H_t\)；再通过冻结表示上的线性探针估计任务间可迁移性，学习任务关系并组合这些固定表示。

因此：
- 各任务预训练时不共享同一套encoder参数；
- 一个任务的loss不会在训练中通过共享encoder直接改变另一个任务的梯度；
- 任务关系估计描述的是冻结表示之间的线性可迁移性，不是梯度兼容性；
- 最终融合改变的是节点表示组合，不会回头更新各任务原始编码器。

作者Table5中GraphTCM在Cora/CiteSeer/Photo报告81.50/72.83/92.06；但其任务池包括重建、预测及corruption对比，且独立任务预算、拼接维度和代码实现有边界。不能据此得出“先独立训练再融合普遍优于共享encoder联合训练”。

---

## 6. 最终冻结读出：训练时出现的分支，不一定都成为最终节点表示

把训练任务和最终读出放在一起看，可以区分以下情况：

| 最终表示组织 | 代表方法 | 哪些训练信号会影响最终读出 |
|---|---|---|
| 只读共享encoder的原图节点表示 | gCooL、S3-CL、DCMSL | 直接更新该encoder的节点/群体目标会影响读出；detach的中心或target不直接成为节点表示 |
| 只读最后一层 | LCN、MUX-GCL | 中间层参与训练但不拼入读出；它们通过共享/相连的编码参数改变最后一层 |
| 读online节点表示，不读EMA target | MERIT | target提供正负参照，online参数接收梯度；最终读出仍来自online GCN |
| 读两路/多路表示的融合 | MERIT、MUSE、FOSSIL、ASP | 需要进一步检查融合结果本身是否直接参与对比，以及融合系数由什么目标更新 |
| 只读一个分支，另一分支提供训练参照 | GraphECL | GNN分支在训练时提供关系参照并更新，但最终只读MLP属性分支 |
| 独立任务表示的后融合 | GraphTCM | 每个任务编码器保持独立，最终组合器融合固定表示，不发生共享encoder梯度协作 |

其中MUSE、FOSSIL和ASP尤其能说明“融合读出”也有不同组织：
- MUSE的融合表示直接承担第三项节点对比；
- FOSSIL的融合节点表示进入节点InfoNCE，门控系数在独立阶段更新；
- ASP将不同模块的表示求和作为读出，但固定代码中的三个对比目标分别作用于各分支/连接点，没有直接对最终求和张量再做一次对比。

所以不能只看到最终输出是拼接或求和，就说所有训练任务都直接约束了最终融合表示。

---

## 7. 作者实验与Suitable历史结果：能支持什么，不能支持什么

### 7.1 作者消融支持具体配方，不证明多任务普遍互补

- **gCooL：** WikiCS作者结果node-only 75.09、community-only 65.78、node+community 77.29、完整78.74，支持该配方的组合收益；但代码中DeCA不直接更新节点encoder，社区key也detach，不能将三项loss说成同等塑造节点表示。
- **S3-CL：** Cora/CiteSeer/PubMed的结构/语义目标删项与完整模型有作者消融支持；但论文/公开main实现不一致，不能据此认定每条梯度路径已被代码复现。
- **LCN：** 完整模型相对最佳单项在Cora/CiteSeer/DBLP仅约+0.2/+0.1/+0.2个百分点，PubMed约−0.3个百分点。跨层和输入辅助目标并非每图都增益。
- **MERIT：** 作者报告整体模型高于GRACE，但目标删项差异有限；历史target不必然有益，且公开脚本test-guided选择不满足项目测试隔离。
- **AutoSSL/PARETOGNN/ControlG：** 说明任务权重、梯度协调、训练时间分配均可能改变多任务结果，但其任务池或评价边界与项目GCL不同，不能将邻近任务的作者收益直接外推。
- **GraphTCM：** 作者结果支持冻结任务表示之间的迁移性可用于组合，但不证明联合训练的梯度兼容或真实节点负GCL中的互补。
- **FOSSIL/MUSE/ASP：** 提供融合表示、独立门控训练及分支目标的不同组织方式；作者同配结果和代码/评价协议各有边界，不能跨论文准确率排名。

### 7.2 Suitable历史结果对“任务互补”的约束

**W004成员辅助与自身属性辅助：**

- Cora：成员辅助+逐对门控85.0000%，相同门控的自身属性辅助84.9136%，只差0.0864个百分点，三个配对方向并不一致；
- CiteSeer：成员方案70.9639%，低于普通GRACE H的71.2851%；
- 后续梯度探测中，成员辅助与自身属性辅助的编码器梯度存在较高方向相似性，不能将小幅收益直接解释为成员共同信息带来的独特判别能力。

**W003关系条件鲁棒目标：**

- 条件关系确实改变了训练梯度，但条件版本与统一平均关系版本的GCN梯度余弦约为0.9918–0.9938；
- 加入共享身份项后，总GCN梯度相对差异约1.22%–1.63%；
- 条件版本没有超过匹配的统一鲁棒目标。它说明“任务权重确实改变梯度”不等于形成了新的有效学习能力。

**历史H/Z及上下文正目标：**

- Cora十种子中，上下文正目标在匹配设置下有+0.4746个百分点、10/10种子为正的历史结果；
- 同时修改负样本库没有获得同等收益；
- 早期H/Z完整配方和读出组合也有正面结果，但不同配置同时改变了编码器、图权重、负先验和最终读出，不能把完整提升归给单一辅助任务。

这些项目结果共同提醒：**任务对梯度产生影响、任务之间存在联系、辅助表示更稳定，均不是冻结节点分类增益的替代证据。**

---

## 8. 本轮得到的实质认识

1. **同一步联合训练不代表各目标都直接更新节点编码器。** gCooL的DeCA主要更新中心；社区key detach后，community contrast只从anchor侧向encoder回传；DCMSL可微社区均值则让成员共同接收社区路径梯度。
2. **E/M交替、EMA更新和任务交替不是同一件事。** S3-CL在M-step联合优化两个目标；MERIT用EMA target提供key；CaliGCL交替更新关系判断器与节点编码器；FOSSIL/MUSE交替更新表示模块和融合控制器。
3. **loss权重、梯度协调和训练时间是不同控制位置。** AutoSSL改变全局任务权重，PARETOGNN改变共享encoder的梯度合成，ControlG改变每个任务获得的block更新次数。
4. **独立训练后融合不等于多任务共同训练。** GraphTCM测量冻结任务表示之间的迁移关系，不存在共享encoder上的任务梯度协作。
5. **最终读出必须纳入完整训练机制判断。** 辅助分支不进入读出，仍可能通过共享encoder影响最终节点表示；target不读出，仍可能改变online训练参照；融合表示是否直接进入对比目标，也因方法而异。
6. **作者消融和历史实验不支持“多目标普遍互补”或“分时更新普遍更好”。** 有具体配方的组合收益，也有跨数据集反例、目标提前退场、梯度方向高度相似和简单替代接近的情况。

### 仍需保持开放的研究判断（不是方法候选）

- 节点身份任务和群体任务共享encoder时，什么样的目标来源与梯度路径才能真正提供身份任务本身没有的判别要求？
- 对某个目标停止梯度，是在稳定参照，还是使它只更新中心/控制器而不能直接改善节点表示？这种间接影响是否足够？
- 同一步联合、交替更新和block级调度，是否会在同样任务、同样更新次数和同样最终读出下产生不同的节点表示？现有作者比较尚不能作普遍结论。
- 任务间迁移性、共享encoder梯度兼容性与最终融合表示的分类价值，是否存在可验证联系？GraphTCM测到的迁移性不能直接代替梯度证据。

这些判断仍需在F-S3.2整体比较中与R1的任务对象、负对象及关系控制位置一起看；本轮没有将任何一项确定为正式研究问题或方法方向。

## 9. 本轮质量判断与下一项

**目标达成：完成。** 已比较项目直接GCL及邻近方法中的主要训练协调方式，补充了B/E已有研究和Suitable历史结果；没有重复扩展论文池。

**研究质量：达到F-S3.2 R3综合比较的条件，但不代表已完成F方向内部综合。**
- 训练机制区分已较清楚：同一步独立loss、共同分母、交替参数更新、EMA参照、全局权重、共享encoder梯度协调、block时间分配、独立任务后融合均有可追溯实例。
- 读出路径已能区分直接作用、共享encoder间接作用、stop-gradient/EMA参照和独立表示融合。
- 证据仍不均衡：DCMSL全文/消融、CaliGCL代码、MUSE正式版/源码等缺口保留；AutoSSL/PARETOGNN/ControlG/GraphTCM为邻近任务组织参考，不是项目合规GCL底座。
- 作者消融支持具体方法配方，不支持多任务普遍互补；Suitable历史正反例也要求对自身属性辅助、统一关系目标及简单替代保持比较。

**下一项：F-S3.2 R3——R1/R2完整学习组织综合与作者/项目证据交叉判断。**

不新增论文池，不立即构思方法。将R1的学习对象/关系作用位置与R2的训练协调/梯度/readout放在一起，比较几种真正不同的完整学习组织：
1. 同一身份目标跨表示执行；
2. 身份目标与独立群体/上下文任务联合训练；
3. 关系估计反馈并改变后续节点比较；
4. 多任务梯度协调或时间调度；
5. 独立任务训练后融合。

判断哪些方式在任务对象、负样本保留、参数更新和最终读出上真正不同，作者实验与Suitable历史分别支持什么，哪些只是邻近机制或待验证假设。最终形成F-S3.2综合比较和可发展入口，仍不替用户选择正式方向、不启动训练。
