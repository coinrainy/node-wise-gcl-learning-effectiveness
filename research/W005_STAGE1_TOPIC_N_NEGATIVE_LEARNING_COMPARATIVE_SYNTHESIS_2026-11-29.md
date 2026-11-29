# W005阶段1 R7-2：负样本学习专题的全量比较与机制综合

日期：2026-11-29  
分支：phase2/w005-open-gcl  
状态：**R7-2第一版比较、R7-3第一版反向检查及R7-4文档级扩展已完成；R7-5已复核全部剩余39篇资产并校准分类。** 当前覆盖43篇N主入口、47篇直接跨专题、19篇原第二圈、65篇扩展边界；另有15篇资料受限、8篇仅保留普通负样本背景、1篇与N专题无关、2篇支撑性分析/基准、2篇不计入负样本方法。202篇均已完成单篇文档层面的负向机制范围筛查，但不表示所有原始论文全文/作者代码均已取得。见[R7-5来源文档反向核查](W005_STAGE1_TOPIC_N_NEGATIVE_LEARNING_R7_5_SOURCE_AUDIT_2026-11-29.md)。阶段1仍开放。

## 1. 本专题要理解的不是“怎样挑最难负样本”

负样本学习经常被简化成：对每个节点，挑选与它最相似的其他节点作为困难负样本。但这只是一个很窄的做法，无法覆盖现有论文真正研究的内容。

在节点级GCL中，其他节点之所以成为负样本，是因为当前目标要求模型在某个比较任务中区分它们。负样本的“负”首先是**训练目标分配给它的比较角色**，不等同于已知真实类别不同。相似度高、结构距离近、伪簇相同、模型意见不一致等，都只是判断这种角色是否合适的证据，不是语义真值。

因此，负样本学习至少涉及六个连续环节：

1. **负向对象是什么：** 其他真实节点表示、扰动后节点表示、混合表示、整张负图、子图/社区表示，还是腐化样本？
2. **为什么让它承担负向比较：** 随机身份、结构距离、属性相似、当前表示、伪簇、多个模型的判断，还是人为生成？
3. **哪些对象进入当前比较：** 全部候选、抽样子集、每个伪簇固定数量、代表节点，或训练中逐步开放的候选？
4. **进入后怎样发挥作用：** 保留原负项、降低权重、提高权重、从分母移除、转为正关系、生成新表示，或改变比较目标？
5. **多个负对象如何共同影响损失：** 共用一个分母、分组归一、集合选择、相对排序、带符号目标，还是多个学习任务？
6. **训练过程中是否改变：** 固定先验、周期重估、逐轮更新、课程式增加/屏蔽，或与编码器交替学习？

这些环节会相互影响，不能把一篇论文简单归纳成“使用某种负样本分数”。

## 2. 先把几种常被混淆的操作区分开

以当前节点A和其他真实节点B、C、D为例。假设B与A的当前表示最相似，C次之，D较远。它们在一个普通节点实例对比目标中共同进入负向分母。

### 2.1 降低负样本权重

若把B的负项乘以较小权重，B仍然在当前比较中，只是它对分母和梯度的贡献减弱。它没有自动成为正样本，也没有从训练中消失。

ProGCL、AUGCL、DGCL-PU、UGCL、MUX-GCL等分别用不同依据调整负项权重，但这些权重的含义并不相同。

### 2.2 从负样本集合中移除

若将B从分母中移除，当前A对B不再产生这条负向比较的直接梯度。剩余负样本的归一化贡献也会随分母变化。

PHASES的屏蔽、MDGCL在特定条件下的去偏抵消、IFND的elimination，以及GDCL的伪簇过滤，属于不同形式的移除或排除。

### 2.3 将负关系改成正关系

若把B改为正关系，不仅要移除它原有的负向作用，还要明确它如何进入正样本目标。增加正样本质量、逐正样本计算损失、多个正样本共同进入一个分子，产生的梯度和归一方式都可能不同。

FD4GCL、IFND的attraction变体、FNC的attraction，以及部分邻居正样本方法涉及这种角色改变，但不能仅凭“检测到假负”就认定完整损失已实现了转正。

### 2.4 改变候选集合

若只抽取C、D，当前损失的分母已经改变；即使每组数量相同，softmax指数分数仍决定各对象的实际贡献。候选数量平衡不等于梯度贡献平衡。

GraphCL_Hafidi、B²-Sampling、GRAIL、PNS、NegAmplify、ConCur等涉及候选集合或其组成，但采用的依据和实际目标不同。

### 2.5 生成新的负向对象

若把C、D混合成新表示，或通过对抗网络生成新的负向表示，模型面对的已经不是原来的B、C、D集合。生成对象是否与原真实节点负样本共同参与、是否替代原池、生成器是否向编码器回传梯度，必须逐篇确认。

M-Mix、HNGCL、HiTCo-GCL、WLGCL、DCGCL等涉及生成或混合负对象，但具体作用差异很大。

### 2.6 改变谁承担直接训练任务

E2Neg、E²GCL、ImGCL改变的是直接参与训练的节点或代表节点，不只是为每个节点挑选几个负样本。未被选为直接参与对比的节点仍可能参与消息传递或提供候选表示。不能把“选代表节点”简单归为普通负采样。

## 3. 负样本可靠性与假负样本处理：不同论文到底估计了什么？

这是负样本专题中最成熟、也最容易被混为一谈的一组研究。

### 3.1 从整体负分布去偏，到逐节点负样本加权

**DCL**（P015）使用正样本先验修正整体负指数质量。它处理的是混合负分布中的总体偏差，不逐个识别哪一个负样本是假负。

**HBNM**（P032）在DCL基础上改变负样本难度分布，通过指数倾斜提高某些负样本的采样/估计权重，并结合去偏校正。它不是简单选择top-k，也不是逐个判断真实类别。

这两篇来自视觉对比学习，是图领域后续方法的重要思想来源，但不能直接将其图上适用性视为已证明。

### 3.2 ProGCL：可靠性与困难程度一起决定负样本作用

**ProGCL**（P054）明确指出，GNN消息传递会让潜在同类节点也具有较高表示相似度，因此仅按相似度挑困难负可能适得其反。

它先用二分量Beta混合模型估计负样本属于“较可靠负分布”的后验，再与当前相似度结合，为每个当前节点的真实节点负样本分配权重。权重不是直接的同类概率，也不保证语义校准。ProGCL-weight保留原负样本身份并调整其贡献；ProGCL-mix还从较困难的跨视图负表示中生成额外混合负向表示，原真实负项仍在分母中。

这两个方案的学习作用不同：前者改变已有负项的贡献，后者还改变了参与比较的表示对象。

### 3.3 AUGCL：困难程度来自当前节点条件下的关系边界

**AUGCL**（P004）并不直接把最高相似度当作最困难负样本。它围绕每个当前节点，把候选负样本分成相对亲和的两组，再用Deep Gambler不确定性估计器判断候选在两组之间的边界不确定性。

边界不确定性被用来提高相应真实节点负项的作用。它不是同类概率，也不把低不确定性对象硬删除或转正。其关键区别是：估计器输出依赖当前节点，困难性是相对该节点的关系边界，而不是一个全局固定的样本分数。

作者节点级结果与消融证据需要分开：论文报告了节点GCA结果，但公开代码仅核到图级GraphCL路径，节点GCA作者实现未取得。

### 3.4 AdaS：非单调采样、PU校正和极化正则共同工作

**AdaS**（P005）不主张“越相似越困难、越值得强化”。它以阈值α为中心构造非单调负样本采样分布，使采样权重在α附近较高；随后通过PU分解修正估计的负分布，并加入PoR极化正则。

它同时改变候选负样本分布和当前编码器学习，而不是只给每个负样本乘一个分数。PoR本身也不是“把所有负样本推远”：在其公式下，α两侧的相似度变化都可能受到不同作用，必须与采样目标及主对比损失共同理解。

AdaS作者团队此前已有距离极化研究，因此不能把“极化”本身说成该论文首次提出。其实际新增在于将单阈值极化、非单调采样和PU式校正联合用于图GCL负样本学习。作者公开仓库未找到可确认的AdaS训练实现，PU先验与部分理论条件仍有缺口。

### 3.5 PU估计、伪簇过滤和模型差异：三种不同的关系估计方式

- **DGCL-PU**（P016）：原图伪簇先提供已知正关系与未标记候选，再通过PU倾向估计器估计候选作为负样本的倾向，结合在线表示相似度调整真实节点负项。它是软估计，不等于把不同伪簇直接作为真类别。
- **GDCL**（P024）：通过联合表示聚类，直接从不同伪簇中采样真实节点负样本。它更接近硬过滤，而不是逐节点连续加权。公开实现的真实类别数、标签checkpoint和测试选择存在边界。
- **SAGCL-Zhao**（P056）：继承不同伪簇选择真实节点负样本的思路，同时学习中间图结构和伪监督结构目标。它不是单纯的负样本筛选插件，且预训练类别数独立性和实现边界尚未认证。
- **MDGCL**（P044）：使用两个独立编码器的相似度一致/差异来选择潜在假负。若固定筛选集合并满足论文简化公式条件，所选项在负分母中被抵消，剩余真实负项按比例重新归一；这并不等于直接增加一个吸引目标。两模型差异也可能包含输入观察差异，不能把一致性自动解释成语义可靠性。

### 3.6 结构和属性关系提供的假负证据

**FD4GCL**（P019）结合属性相似与PPR结构关系，意图识别潜在假负并调整其正负角色。但正式英文版本与同作者中文版本不能逐式等同，伪负如何进入完整分子/分母仍有缺口。

**LAD**（P041）将特征k近邻和一阶邻居用于局部分布拟合和视图生成，同时将对应局部节点视为潜在假负并施加加权惩罚。当前证据不足以断言它们被删除或转正，也不能确定原InfoNCE负池是否完整保留。

**LocWGCL**（P043）依据局部邻域层次和二阶结构关系识别假困难负，降低其负向作用。原始2024论文全文和源码未取得，后续论文的重述不能代替原文公式。

这些方法的共同点是利用图结构/属性为当前节点提供关系证据；区别在于证据如何组合、是否在线更新、是否改变正负角色，以及是否真正进入损失分母。

### 3.7 其他负权方法：不能把权重解释成“假负概率”

- **Node Similarity**（P050，交叉资产）：使用预计算属性相似和PPR结构相似，分别构造正、负权重；两种权重不是互补概率，权重进入完整目标后仍保留真实节点候选。作者代码的实际聚合与论文预印本公式存在差异。
- **HSAN**（P035）：在图聚类任务中结合伪簇关系与属性/结构相似度，周期性改变正、负pair的logit权重。它同时处理困难正和困难负，不等于单纯估计假负。
- **UGCL-IJCAI2025**（P061）：节点不确定性形成pair uncertainty，同一个不确定性矩阵既控制增强图的边保留，又控制真实节点负项权重。它是视图构造与负向学习协同，不是单一假负检测器。
- **MUX-GCL**（P177）：根据不同层次有效patch的拓扑亲和程度调整其他真实节点负项。论文文字称其与假负可能性相关，但公式中的ω实际是负向贡献权重，不宜直接称为校准后的假负概率。
- **GraphTP**（P031）：以多个原型的相对分数判断其他真实节点是否进入负样本集合，原型用于筛选而不是直接作为负向比较对象。它没有按每个伪簇均衡分配预算，不能称为区域均衡采样。
- **NML-GCL**（P047）：不是估计一个固定的“真负概率”，而是学习负度量网络，与图编码器交替优化。负度量输出、softmax权重和真实语义可靠性是不同概念。

### 3.8 逐步接受关系：IFND与FNC的作用区别

**IFND**（P039）来自视觉对比学习。它逐步增加被接受的伪标签关系比例，并重新聚类/选择；已接受的同伪标签实例不再承担普通负样本角色，未接受样本继续参与实例对比。论文讨论elimination和attraction两种方案，最终采用elimination。

**FNC**（P020）同样来自视觉对比学习，明确比较：
- elimination：从负分母移除被识别的假负；
- attraction：将它们作为额外正样本，同时保留原分母。

这两种操作不是同一个机制。前者消除直接排斥，后者增加吸引要求；后者还可能因正样本逐项平均而改变梯度分配。二者都不能未经图上验证直接移植。

## 4. 候选集合与参与方式：抽谁、抽多少、什么时候参与？

这一组论文研究的重点不一定是“某个负样本是否为假”，而是当前节点应该面对哪些比较对象。

### 4.1 固定关系依据的采样

**GraphCL_Hafidi**（P029）比较随机负、属性相似度区间负和不同跳数邻居负。属性/结构依据预先确定，不是训练中根据当前编码器动态反馈。作者在Cora等设置中观察到某些跳数有优势，但不能推广成所有同配图都应使用固定二阶邻居。

**B²-Sampling**（P007）将拓扑距离覆盖与表示距离偏置采样结合，并尝试修订高风险样本对关系标记。作者主页确认从局部到全局的最短路距离覆盖，但完整方法公式、biased relation更新和GCA节点实现未取得。不能把它简化成“按距离均衡采样”。

### 4.2 伪簇内均衡：数量平衡与梯度平衡不是一回事

**GRAIL**（P025）先在增强视图表示上形成伪簇，再从每个当前节点所属伪簇以外的各伪簇等量选困难负样本；作者还提出balanced contrastive loss，目标是平衡不同伪簇对损失梯度的贡献。

必须区分两层：
- 每个伪簇抽相同数量，只控制候选数量；
- 不同伪簇对最终损失的贡献是否相等，取决于完整分母和组间归一化。

GRAIL公开仓库中的关键选择文件为空，balanced loss调用缺失，无法确认其实际梯度平衡公式。不能用其他论文的同名损失补写。

### 4.3 负样本集合多样性：PNS不是直接的负样本两两对比

**PNS**（P053）围绕每个中心节点采样随机游走子图，以局部正集合拟合关系分布，再筛除潜在假负、使用DPP选择多样的剩余负样本，并为其分配权重。

其关键思想是把候选过滤、集合选择和负项权重分开。但原文DPP核的构造/采样实现有疑点：文中声称考虑负样本多样性，实际可见距离式却涉及当前节点与负样本之间的距离。节点对比损失中没有明确的负样本—负样本相似度项。因此，PNS可以作为“DPP用于负集合选择”的方法，但不能说它已在GCL损失中直接学习负样本之间的关系。

### 4.4 难度覆盖与数量变化：NegAmplify

**NegAmplify**（P049）按当前表示相似度把真实节点负样本分成easy、medium、hard三个池，通过CSS从各池抽样，并在训练变化趋缓时逐步增加负样本参与数量。

三组负样本共同进入同一个对比损失分母，并不是三个独立InfoNCE任务。各池抽样数量相同也不意味着梯度贡献相同，因为softmax仍由相似度、温度和共同分母决定。

作者特别提醒：不能把所有高相似或疑似假负都视为必须消除的噪声；只使用“真实负”也可能减少模型面对多样比较对象的机会。这是作者提出的研究立场，尚不能当作普遍规律。公开代码的池边界、mask和数量日程与论文并不完全一致。

### 4.5 课程式负样本参与：ConCur与CGDS不是PHASES

- **ConCur**（P012）：将候选难度排序并放入负样本记忆库，按easy-to-hard顺序向节点级对比训练提供负样本。三路网络参数是否共享、记忆库存储和刷新、每阶段预算及分母未核。
- **CGDS**（P011）：先依据结构/特征排序，把关系划分为正、负和fuzzy zone，再逐步扩展正、负集合，缩小模糊区。它改变正负集合边界，不只是增加负样本数量；完整公式和标签边界仍未核。
- **PHASES**（P051）：每轮根据当前表示重新排序最相似真实负样本，按训练日程逐步屏蔽其中一部分。被屏蔽者没有转正；剩余负样本在共同分母中的相对贡献增大，正样本对齐项的直接梯度也会变化。它不是假负检测器。
- **NegAmplify**（P049）：改变不同难度池的抽样组成和总数量。
- **IFND**（P039）：逐步接受关系并改变一部分样本的负向身份。

这些方法都带有训练进程，但课程对象不同：有的是负候选顺序，有的是正负集合边界，有的是负项退出，有的是关系身份接受。不能仅凭都称“curriculum”就认为它们相同。

### 4.6 代表节点与训练参与：E2Neg、E²GCL、ImGCL

**E2Neg**（P018）通过谱聚类选择真实代表节点，围绕代表节点构造局部星形训练图，让代表节点承担直接节点对比任务，其他节点主要提供结构信息。它不是从每个当前节点的全图负样本池中抽取少量候选负样本，而是改变训练图和直接参与学习的节点。

**E²GCL**（P145）同样选择真实代表节点，但其代表性依据、局部观察和加权训练组织与E2Neg不同。它研究的是训练覆盖与代表节点选择；实际负池和代表节点与未选节点之间的分母关系仍需完整实现核实。两篇论文不能因名称相似而合并。

**ImGCL**（P040）根据伪簇与节点重要性调整参与节点集合，主要针对不平衡节点分类。它改变哪些节点直接作为训练节点承担比较任务；但预训练聚类数K使用真实类别数，不符合项目无标签类别数约束。

### 4.7 DAENS：改变负样本来自哪些视图

**DAENS**（P013）通过异质特征增强形成差异更大的观察，并只使用跨视图其他真实节点作为负样本。它没有生成一批新的负向节点，也没有改变负样本身份；主要改变的是负项来源（不使用同视图负）和视图形成方式。不能将其称为“负样本生成方法”。

## 5. 生成或改变负向对象：不是所有“hard negative generation”都在做同一件事

### 5.1 图级反事实负图：CGC、CCGC、BalanceGCL

**CGC**（P010）与**CCGC**（P009）生成整张扰动图作为图级负向比较对象；CCGC进一步加入特征压缩和层间自蒸馏。**BalanceGCL**（P008）按图级伪类别为每个目标类别生成困难负图，并同时生成细粒度语义正图。

这些方法研究的是图实例级负对象，不是单图内部其他节点的负样本。它们应留在知识地图中，但不能计作节点级负样本机制的直接证据。

### 5.2 ACGA：两种节点级负角色并存

**ACGA**（P001）先生成正向图和负向图，并让同一节点在负向生成图中的表示承担跨图triplet负角色；另外还按节点度辅助变量构造真实节点间的正负关系。

所以ACGA同时有“同一节点在负向生成图中的表示”和“其他真实节点之间的负向比较”两类对象。公开节点分类代码没有忠实实现论文完整目标，并且加入真实标签CE，不能把该代码当成纯无监督节点级实现。

### 5.3 对抗生成共享负库：HNGCL

**HNGCL**（P034）通过ADNet生成共享困难负表示库，并与原有真实节点负样本共同进入对比目标。其生成库不是每个当前节点独立生成的负向量；生成对象由当前节点表示和对抗网络系数形成，并可能通过生成路径回传到编码器。训练分阶段冻结/更新不同网络，不能只概括成“增加一组困难负向比较对象”。

公开代码路径和正式摘要支持其总体机制，但正式全文、作者原始消融和hard路径默认配置仍有证据限制。

### 5.4 混合节点表示：M-Mix与WLGCL

**M-Mix**（P045）把多个节点表示混合后，让混合表示承担当前比较表示；论文还描述混合负表示进入分母。作者公开node路径实际采用跨视图分类式损失，混合进入局部表示本身，未另保留一套完整原始身份目标。论文与代码必须分开比较。

**WLGCL**（P062）先比较WL结构关系与当前表示关系，将两者交集作为正关系、异或关系作为困难负来源，并使用MoCHi式混合。作者代码的正样本掩码、原真实负池和额外混合路径与论文稿件存在差异，不能把论文与代码拼成一套已验证算法。

### 5.5 双通道扰动和邻居索引负对象：DCGCL与HiTCo-GCL

**DCGCL**（P014）明确提出对邻接和特征进行双通道可学习扰动，并在训练后期注入困难负样本。但完整正文和代码未取得，生成对象到底是整图、逐节点表示还是节点对，以及是否与原真实节点负池共同进入同一分母，仍不能确认。

**HiTCo-GCL**（P036）公开代码将原图邻居索引与特征置换/二值化构造的观察结合，在相应邻居槽位上抽取额外负对象；原真实节点负样本仍参与。但代码中正负项归一化和分母存在风险，生成对象也不保证具有反事实语义。它与HNGCL共享负库、M-Mix混合表示不是同一机制。

## 6. 不只改变负样本权重：对比目标本身也可能改变

负样本学习专题还包含一些论文，它们改变的是“如何定义正负关系的损失”，而不只是采样或权重。

- **NeRS**（P048）：把一阶、二阶图关系写成带符号目标。邻居获得总量大于1的正向目标质量，非邻居获得负目标质量；它不是概率软标签，也不是逐个假负可靠性权重。作者同时保留真实节点softmax比较和跨视图身份目标。
- **NML-GCL**（P047）：学习负度量网络并与编码器交替优化，负样本权重由网络产生。它改变负向度量，但不保证学到的是语义真负概率。
- **GraphRank**（B/GraphRank，非N主入口）：使用同节点跨视图正和随机真实节点负，以带间隔排序目标替代普通InfoNCE；重点在比较目标形式，而非复杂负样本筛选。
- **SGCL**（B/SGCL，非N主入口）：将节点关系写成软邻近目标，以平方吸引/排斥替代普通InfoNCE分母；不能与普通负样本加权等同。
- **RELGCL**（F/RELGCL，交叉专题）：按结构距离将真实节点分成多个集合，进行Pair/List相对相似度比较；同一节点在不同比较任务中可以承担不同角色，但源方法取消传统跨视图身份实例目标。
- **RGRL**（F/RGRL，交叉专题）：用在线/目标网络建立局部与全局真实节点参考分布匹配，保留真实节点之间的归一化竞争，但不使用传统硬身份正负角色。
- **POT**（F/POT，交叉专题）：保留GRACE式真实节点负样本，并增加基于正样本与平均负样本差异的紧致度目标。它不是困难负采样，也不是训练轨迹反馈。
- **AGE**（B/AGE，邻近方法）：通过属性表示的节点对相似度排序构造关系学习，不是标准节点实例GCL。
- **SimGRL**（F/SimGRL，交叉专题）：以真实邻居为正、随机真实节点为负，使用triplet hinge；它保留真实节点负向比较，但不是完整全库InfoNCE。

这些方法提醒我们：负向判别可以通过不同损失形式实现。不能将“负样本学习”限定为InfoNCE分母中的一个权重函数。

## 7. 43篇N主入口论文的逐篇覆盖

下表逐一列出N主入口论文的实际负向学习位置和证据边界。**N主入口表示主要研究问题，不意味着所有论文都属于标准无监督节点实例InfoNCE。** 图级、跨领域和监督方法仍纳入知识范围，但不能与直接节点级无监督方法混同。

| ID | 论文资产 | 实际负向机制 | 证据边界 |
|---|---|---|---|
| P001 | [ACGA](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/ACGA.md) | 负向生成图中的同一节点表示作triplet负对象，另有按度辅助关系组织的真实节点正负比较；两种负对象并存。 | 论文/代码目标有差异；公开节点分类代码使用真实标签CE。 |
| P002 | [AD-RGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/AD_RGCL.md) | 对抗视图非对称处理，并估计负分布、调整真实节点负项。 | 仅摘要/引言/方法入口可核；完整公式和代码缺失。 |
| P004 | [AUGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/AUGCL.md) | 当前节点条件下的亲和边界不确定性调整真实节点负项。 | 节点论文机制已核；作者公开代码只有图级路径。 |
| P005 | [AdaS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/AdaS.md) | 非单调相似度采样、PU负分布校正与PoR极化正则联合。 | 全文核心已核；作者代码未找到，先验估计和部分理论条件有缺口。 |
| P007 | [B²-Sampling](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/B2_Sampling.md) | 拓扑/表示距离覆盖与高风险样本对关系修订。 | 摘要/作者主页级证据；完整公式和GCA实现未取得。 |
| P008 | [BalanceGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/BalanceGCL.md) | 按伪类别生成均衡图级困难负图，同时生成语义正图。 | 图级方法，不是单图节点负样本。 |
| P009 | [CCGC](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/CCGC.md) | CGC图级反事实负图生成的压缩扩展。 | 图级负对象，含特征重建/自蒸馏。 |
| P010 | [CGC](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/CGC.md) | 结构扰动和特征掩蔽生成图级反事实负图。 | 图级InfoNCE，生成器类别预测边界未认证。 |
| P011 | [CGDS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/CGDS.md) | 预排序正/负/模糊关系，并逐步扩展正负集合。 | 全文公式、课程函数和标签边界未核。 |
| P012 | [ConCur](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/ConCur.md) | 难度排序、负样本记忆库和easy-to-hard参与顺序。 | 方法全文、记忆库更新和分母未核。 |
| P013 | [DAENS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/DAENS.md) | 改变视图差异，使用跨视图其他真实节点作负，不新增独立负向节点。 | 作者节点代码主路径已静态核，未运行。 |
| P014 | [DCGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/DCGCL.md) | 双通道邻接/特征扰动主动生成困难负对象，后期注入。 | 生成对象单位和原真实负池关系未知。 |
| P015 | [DCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/DCL.md) | 正样本先验修正整体混合负指数质量，不逐个识别假负。 | 跨领域视觉SSL基础。 |
| P016 | [DGCL-PU](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/DGCL_PU.md) | 伪簇与PU倾向估计结合在线相似度，调整真实节点负项。 | 论文核心公式已核；代码和标签边界待核。 |
| P018 | [E2Neg](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/E2Neg.md) | 谱代表节点与局部星形训练图改变直接训练节点和比较范围。 | 不是普通地为每个当前节点抽取负向比较对象；作者代码已静态核。 |
| P019 | [FD4GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/FD4GCL.md) | 属性相似与PPR共同识别潜在假负并调整正负角色。 | 完整损失/分母及版本差异仍有缺口。 |
| P020 | [FNC](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/FNC.md) | 比较假负直接消除与额外吸引。 | 跨领域视觉SSL参考。 |
| P023 | [GCNSS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GCNSS.md) | 监督分类器预测类别指导真实节点负样本选择。 | 半监督，使用真实标签/类别数。 |
| P024 | [GDCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GDCL.md) | 联合软聚类与节点表示，按不同伪簇筛选真实节点负样本。 | 作者实现使用真实类别数、标签checkpoint及测试选择。 |
| P025 | [GRAIL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GRAIL.md) | 按伪簇等量抽困难负，并提出平衡组间梯度贡献的loss。 | 关键选择文件与balanced loss实现缺失。 |
| P026 | [GRAPE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GRAPE.md) | 子空间保持/自表达残差估计关系，动态调整困难负集合。 | 论文与代码关系更新及损失路径有差异。 |
| P029 | [GraphCL-Hafidi](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GraphCL_Hafidi.md) | 比较随机、属性相似区间和不同跳数的真实节点负采样。 | 作者稿核心和实验已核；固定关系规则。 |
| P031 | [GraphTP](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GraphTP.md) | 原型相对分数决定真实节点负样本参与概率。 | 原文核心已核；作者实现和冻结读出待核。 |
| P032 | [HBNM](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/HBNM.md) | 指数倾斜改变负样本难度分布并结合去偏校正。 | 跨领域视觉SSL基础。 |
| P034 | [HNGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/HNGCL.md) | 对抗网络生成共享困难负表示库，与原真实节点负样本共同参与。 | 作者代码静态核；全文和消融未取得。 |
| P035 | [HSAN](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/HSAN.md) | 伪簇关系与属性/结构相似形成动态正负pair权重。 | 图聚类任务，类别数/评价边界。 |
| P036 | [HiTCo-GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/HiTCo_GCL.md) | 邻居正关系与扰动特征观察的额外负对象共同训练。 | 公开代码有非标准分母及正负索引风险。 |
| P039 | [IFND](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/IFND.md) | 逐步接受伪标签关系，已接受同伪标签实例不再承担普通负角色。 | 跨领域视觉SSL参考。 |
| P040 | [ImGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/ImGCL.md) | 按伪簇与节点重要性调整直接参与训练的节点集合。 | 主要改变直接参与训练的节点集合；K使用真实类别数。 |
| P041 | [LAD](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/LAD.md) | 局部kNN/一阶邻居用于分布式增强，并减弱对应潜在假负作用。 | 损失权重和原负池保留方式未完全核。 |
| P043 | [LocWGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/LocWGCL.md) | 局部层次和二阶结构证据识别假困难负并减弱其负向作用。 | 原始全文/源码未取得，部分依赖后续论文重述。 |
| P044 | [MDGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/MDGCL.md) | 双编码器相似度差异筛选潜在假负并修正负分母。 | 稿件状态、实现和边界条件待核。 |
| P045 | [M-Mix](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/M_Mix.md) | 多样本混合形成新表示，混合表示承担当前比较表示，其他节点仍作负。 | 论文与公开节点代码目标不同。 |
| P046 | [NDSCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/NDSCL.md) | 真实标签分类器伪标签组织多视图正负关系。 | 半监督训练，显式使用真实标签。 |
| P047 | [NML-GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/NML_GCL.md) | 学习负度量网络，与编码器交替优化真实节点负项贡献。 | 不是校准真负概率；作者代码未取得。 |
| P049 | [NegAmplify](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/NegAmplify.md) | easy/medium/hard分池、CSS抽样并逐步增加负样本数量；共用一个分母。 | 论文与代码的池边界/日程不同。 |
| P051 | [PHASES](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/PHASES.md) | 按当前表示逐步屏蔽最相似真实负；未把它们转为正样本。 | 预印本机制已核；正式全文/代码未取得。 |
| P053 | [PNS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/PNS.md) | 局部随机游走观察、候选过滤、DPP集合选择和负项加权。 | DPP核合法构造/负样本间多样性仍有公式疑点。 |
| P054 | [ProGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/ProGCL.md) | BMM可靠性后验与相似度共同形成软权；可额外混合困难负。 | 论文/代码静态核；mix路径与论文公式不完全一致。 |
| P056 | [SAGCL-Zhao](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/SAGCL_Zhao.md) | 按伪簇筛选真实节点负样本，并联合中间图/伪监督结构学习。 | 继承GDCL跨簇筛选；类别数独立性和代码待核。 |
| P061 | [UGCL-IJCAI2025](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/UGCL_IJCAI2025.md) | 同一不确定性机制共同控制视图边保留和真实节点负项权重。 | 视图构造与负向学习协同；代码和聚类边界待核。 |
| P145 | [E²GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/E2GCL.md) | 选择真实代表节点并组织局部观察，提高训练覆盖效率。 | 与E2Neg不同；实际负池与代表节点关系待完整实现核实。 |
| P177 | [MUX-GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MUX_GCL.md) | 按多层patch亲和度调整其他真实节点负项贡献。 | omega是实际负贡献权重，不宜称校准假负概率；实现缺依赖。 |

## 8. 跨专题论文：负样本机制也存在于群体、邻域和多粒度方法中

下表覆盖47篇不以负样本学习为主入口、但其完整方法中直接涉及真实节点负向比较或其他负向对象的论文。**这47篇不是47个已验证的合规节点级方法**；它们的任务、负对象和证据强度各不相同。

| ID | 论文 | 与负样本专题的实际联系 |
|---|---|---|
| P050 | [Node Similarity](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/Node_Similarity.md) | 属性相似与PPR结构相似分别形成正/负权重；真实节点负候选仍参与，但权重不是互补概率，公开实现与预印本目标有差异。 |
| P021 | [GALE](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GALE.md) | 结构等价与属性等价的交集确定正关系，其余真实节点对承担负向判别；目标不是标准InfoNCE。 |
| P048 | [NeRS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/NeRS.md) | 带符号节点关系目标中，邻居获得正向质量，非邻居承担额外负向质量；另保留跨视图实例比较。 |
| P062 | [WLGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/WLGCL.md) | WL结构关系与当前表示关系的交集/异或决定正关系和困难负来源，并引入混合负表示。 |
| P063 | [gCooL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/gCooL.md) | 节点实例真实负样本与节点—社区中心比较并行，社区形成/利用共同训练。 |
| P070 | [CAGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CAGCL.md) | 同社区真实节点为正、异社区真实节点为负；另含社区编码和监督检测任务。 |
| P072 | [CAP](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CAP.md) | 代表子图成员提供同社区真实节点正样本，其他社区真实节点作负；无独立社区向量对比。 |
| P077 | [CL-OND](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CL_OND.md) | 相邻时间快照中节点及邻居形成正关系，非邻居真实节点参与负向比较；任务是动态社区检测。 |
| P078 | [CSGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CSGCL.md) | 固定社区强度改变视图和候选logit，真实节点仍参与竞争；连正项也可能受候选偏置。 |
| P083 | [DCMSL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/DCMSL.md) | 节点实例真实负样本与社区级比较共同训练，社区强度还调节节点负项。 |
| P087 | [DPCAC](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/DPCAC.md) | 双聚类共成员关系给跨视图真实节点负项软权，并有节点—社区任务。 |
| P099 | [HomoGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/HomoGCL.md) | 邻居进入正向学习，非邻居真实节点承担负向比较；在线聚类关系反馈。 |
| P113 | [N2N](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/N2N.md) | 节点与邻域聚合表示对齐，其他真实节点作负向参照；不是常规跨视图身份正。 |
| P114 | [NCLA](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/NCLA.md) | 同身份与邻居分别作为正关系，非邻居真实节点为负；邻居仍在分母但也进入正分子。 |
| P117 | [ROSEN](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/ROSEN.md) | ego-network成员关系形成局部正质量，其余节点参与负向比较；独立身份正是否保留未清楚。 |
| P118 | [S3-CL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/S3_CL.md) | 其他真实节点负样本按DPMM伪原型分配筛选，并有节点—原型语义目标。 |
| P121 | [SMDGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/SMDGCL.md) | 语义匹配矩阵组织多通道正关系，部分原节点负关系转为正；其他真实节点仍参与比较。 |
| P122 | [SPGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/SPGCL.md) | 选择原图边作为正关系，未选中的真实节点（包括未选邻居）进入负集合。 |
| P127 | [TriCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/TriCL.md) | 节点级任务保留真实节点负样本；超边/成员任务使用各自的置换或腐化负对象。 |
| P140 | [DCLN](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/DCLN.md) | 节点级任务按相似度排名抽真实节点负；另有DGI腐化对象和维度级比较。 |
| P147 | [GCL-GATH](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GCL_GATH.md) | 拓扑/特征关系组织邻居正样本，负候选集合尚未由完整公式确认。 |
| P151 | [GTCA](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GTCA.md) | GCN与Transformer交集关系形成多正比较，其他真实节点仍参与分母。 |
| P157 | [HAGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/HAGCL.md) | 同配感知视图/掩码方法，公开路径以GRACE式节点实例对比为主。 |
| P165 | [Local-GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/Local_GCL.md) | 真实邻居为局部正，全体真实节点形成全局竞争；非传统跨视图身份目标。 |
| P171 | [MHGC-IPM](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MHGC_IPM2025.md) | 节点—节点任务保留真实节点负；节点—子图和子图—子图使用子图负对象。 |
| P182 | [POT](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/POT.md) | 保留GRACE真实节点负样本，并增加基于正样本与平均负差异的紧致度目标。 |
| P184 | [RELGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/RELGCL.md) | 真实节点按结构距离分组作相对比较；不保留传统身份实例InfoNCE。 |
| P186 | [RGRL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/RGRL.md) | 全局/局部真实节点参考分布匹配；没有传统硬身份正负目标。 |
| P187 | [SAGCL-AAAI2026](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/SAGCL_AAAI2026.md) | 打乱真实节点表示形成负对象，但不是全体其他节点InfoNCE分母。 |
| P194 | [SimGRL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/SimGRL.md) | 真实邻居为正、随机真实节点为负，使用triplet hinge。 |
| P199 | [UGT-GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/UGT_GCL.md) | 多尺度/近邻关系组织正样本；完整负池与读出未核。 |
| P200 | [USAF-GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/USAF_GCL.md) | pseudo-homology关系用于无增强自监督；真实节点负池未核。 |
| P202 | [h-GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/h_GCL.md) | node/local/global多层学习；核心损失和负池未取得。 |
| P038 | [IFL-GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/IFL_GCL.md) | warmup后按当前表示周期识别额外正关系并加入逐项正目标；原真实节点候选仍在分母，不能简化为删除假负。 |
| P103 | [LS-GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/LS_GCL.md) | 节点级真实异节点负比较与全局/局部群体摘要负对象并行；不是同一个InfoNCE分母。 |
| P110 | [MTGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MTGCL.md) | 全局节点任务和局部树结构任务分别使用真实节点负，正关系来源及负集合不同。 |
| P132 | [C2F](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/C2F.md) | 同一批真实节点负候选同时参与粗粒度实例比较与细粒度相对分布学习；不是负样本彼此直接比较。 |
| P139 | [CurGL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/CurGL.md) | 按聚类分配熵切换节点实际承担的任务；进入聚类任务的节点不再使用其他真实节点实例负分母，而改与簇中心比较。 |
| P022 | [GCL-GT](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GCL_GT.md) | 全局结构和邻居聚合形成不同正向比较，非邻接真实节点作为triplet负对象；不是标准InfoNCE。 |
| P067 | [AUAR](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/AUAR.md) | 作者称不进行负采样，但节点跨通道对齐分母仍包含其他真实节点；另有质心层面的均匀性目标。 |
| P071 | [CAMEL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CAMEL.md) | 多视图邻居分别形成正关系，其他真实非邻居节点参与负向竞争；不先合并为唯一正关系集。 |
| P080 | [Community-CL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/Community_CL.md) | 节点头保留其他真实节点负；社区头直接比较节点—群体归属向量，其他群体列作为负对象。 |
| P105 | [MCGRL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MCGRL.md) | 跨拓扑节点任务保留其他真实节点负，并另有跨拓扑群体匹配任务。 |
| P107 | [MGDRL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MGDRL.md) | 子图整体比较与节点/子图关系任务分别使用子图负和非成员真实节点负。 |
| P135 | [C-AFGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/C_AFGCL.md) | 局部任务以邻居为正、其他真实节点为负，并与全局信息和节点自身属性辅助任务共同组织。 |
| P158 | [HALO](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/HALO_IJAR2026.md) | 聚类分配差异改变节点级负向比较的权重，但其他跨视图真实节点仍留在分母。 |
| P161 | [HyperGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/HyperGCL.md) | NetCL按拓扑关系构造正样本，并从其他真实节点中选择top-t负样本；完整训练另含真实标签监督。 |

### 8.1 这些交叉论文揭示了什么

1. **群体关系不一定替代真实节点负样本。** gCooL、DCMSL、POT等保留节点实例负样本，同时增加节点—社区、社区级或紧致度目标；而IGCL-CS、CL-GCL等方法的群体目标可能替代传统节点实例负池。不能仅凭“community-aware”判断负样本是否保留。
2. **邻居成为正关系后，原负池是否变化必须逐项核实。** NCLA把邻居同时放入正分子，其他非邻居节点作为负；HomoGCL排除邻居作为负；SPGCL把未选中的原图邻居仍留在负集合。三者对节点关系的处理并不一样。
3. **局部群体/子图的负对象不等于真实节点负对象。** MHGC-IPM、G-Zoom、SUBG-CON、FOSSIL等方法中的子图摘要或腐化对象，需要与节点级负池分开记录。
4. **关系分布与硬正负标签不同。** RGRL和RELGCL仍使用真实节点作为比较对象，但不采用传统身份正/负二分；不能仅因“有负向比较”就把它们归为标准InfoNCE负样本方法。
5. **部分方法的负池证据仍未知。** GCL-GATH、UGT-GCL、USAF-GCL、h-GCL等不能因摘要提到对比学习就自动认证其负样本身份、分母和训练协议。
6. **没有负采样不等于没有负向竞争。** AUAR没有显式抽取负样本，但节点对齐分母仍包含其他真实节点；需要区分是否抽样与损失是否存在负向比较。
7. **社区/子图方法中的负对象单位并不统一。** Community-CL比较群体成员归属向量，MGDRL比较子图和非成员节点，MCGRL则把节点跨拓扑竞争与群体匹配并行；不能统称为社区原型负样本。
8. **群体信息既可能改变负项权重，也可能新增另一种负对象。** HALO保留其他真实节点负并改变其权重；IGCL-CS以群体比较替代节点实例负池；两者不能混同。
9. **负采样发生的位置必须区分。** HyperGCL的top-t负样本进入节点对比目标；CGKS的负采样用于拓扑感知图粗化，不能把两者视为同一负采样策略。

## 9. 第二圈边界与邻近方法：负向比较存在，但不是本专题的直接核心入口

除47篇直接跨专题关联论文外，还有一组论文需要保留在负向比较知识地图中。它们的主要贡献可能是正样本构造、表示层次、损失形式或多任务组织；这里列出它们，是为了避免把负样本专题缩窄成B分支方法清单，而不是把它们全部算成负样本学习论文。

| ID | 论文 | 与负向比较有关的机制或边界 |
|---|---|---|
| P033 | [HCHSM](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/HCHSM.md) | 节点—图、节点—子图和节点—节点多层比较中逐层选择困难样本；主要负对象来自corrupted views，不是传统真实节点负池。 |
| P030 | [GraphRank](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GraphRank.md) | 同节点跨视图为正、随机真实节点为负，但用margin排序目标而非全库InfoNCE；负样本主要是目标函数中的比较对象。 |
| P076 | [CL-GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/CL_GCL.md) | 公开同名实现以社区作为当前比较对象、所属成员为正、其他社区为负；论文全文和作者最终实现对应关系未确认。 |
| P037 | [ID-MixGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/ID_MixGCL.md) | 混合身份表示作为当前比较表示，对两个来源节点形成软正目标，其他真实节点仍作为负；没有额外保留一套完整未混合GRACE目标。 |
| P042 | [LCN](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/LCN.md) | 同一节点不同层表示为正，其他真实节点在层内/跨层分母中作为负；改变负比较所处的表示层次。 |
| P057 | [SGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/SGCL.md) | 用图邻近关系形成软吸引/排斥目标，改变普通InfoNCE负分母；不能按普通负样本加权理解。 |
| P058 | [SIGNA](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/SIGNA.md) | 单视图中保留邻接正关系，随机遮蔽的邻居也可能转为负；正负项独立归一，不是动态假负检测。 |
| P090 | [GCLPS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/GCLPS.md) | 拓扑候选与特征子图相似候选取交集作正，剩余节点对进入负向比较；改变正关系边界，负样本集合随之变化。 |
| P098 | [HPoolGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/HPoolGCL.md) | 层次池化后，累计被舍弃的真实节点在粗层成为负对象；不是完整全异节点负池，也不能把被舍弃节点视为真实异类。 |
| P136 | [CaliGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/CaliGCL.md) | 关系判断器交替校准真实节点pair的正负角色，更新后重新组织对比候选；伪关系不是语义标签。 |
| P141 | [DGI](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/DGI.md) | 节点—全局摘要判别使用特征打乱后的corruption patch作负对象，不是其他真实节点实例负样本。 |
| P152 | [G-Zoom](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/G_Zoom.md) | micro节点—节点任务保留真实节点负样本；meso节点—邻域和macro节点—子图任务使用corruption负对象，三类任务的负对象不同。 |
| P154 | [GraphECL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/GraphECL.md) | MLP属性表示与GNN结构表示共同组织节点—邻域比较，其他真实节点参与负向参考；分母中正负对象并非简单互斥。 |
| P170 | [MHGCL-HA](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MHGCL_HA.md) | 不同hop表示头之间进行同节点正向比较，其他真实节点在跨头分母中作为负；实际默认配对不是所有头两两比较。 |
| P178 | [MVGRL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MVGRL.md) | 节点—全局互信息目标的负对象来自corrupted view，不是其他真实节点embedding。 |
| P180 | [NHGMI](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/NHGMI.md) | 异构视图下逐节点选择正负真实节点候选；公开代码负掩码只保留相似度非正的节点，非全量负池。 |
| P190 | [SPAN](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/SPAN.md) | 主要贡献是谱增强；公开路径的负对象来自corruption生成的节点patch，不是干净真实节点。 |
| P195 | [Sp2GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/Sp2GCL.md) | 空间与谱表示共同进行节点身份对比，同一节点跨来源为正，其他真实节点为负；属于不同表示来源下的实例竞争。 |
| P198 | [UGCL-2022](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/UGCL_2022.md) | 主节点与多跳上下文表示匹配，其他真实主节点参与分母竞争；不是普通双视图身份InfoNCE。 |

**这19篇只作为第二圈边界/邻近资产，不计入47篇直接交叉论文。** R7-4另对46篇扩展边界/邻近方法完成文档级复核，涉及真实节点负样本与腐化、子图、社区、超边、原型、维度/通道及多任务负对象的边界；完整列表、机制与证据限制见[R7-4补充报告](W005_STAGE1_TOPIC_N_NEGATIVE_LEARNING_R7_4_DOCUMENT_LEVEL_FOLLOWUP_2026-11-29.md)。 它们有的保留真实节点负，有的改变负对象，有的只改变目标或表示层次。后续如果其他专题的综合结论依赖其中某一机制，再定向核对；不要求将所有使用负项的GCL论文都纳入N专题核心。

## 10. 研究脉络：相似方法之间真正的继承和区别

### 8.1 DCL/HBNM → ProGCL：从整体去偏到图上逐负可靠性与困难度

DCL修正整体负分布，HBNM改变难度分布并结合去偏；ProGCL将可靠性估计与当前困难度结合，形成逐节点负项软权重，并进一步提出混合困难负表示。它不是把DCL的公式换个网络，而是把“可靠性”和“难度”放到图节点负样本的同一学习过程中。

### 8.2 ProGCL、AUGCL、AdaS、DGCL-PU、MDGCL：不同的“负样本是否可靠”依据

- ProGCL：负相似度分布的BMM后验；
- AUGCL：当前节点条件下的亲和边界不确定性；
- AdaS：非单调采样目标与PU分布校正；
- DGCL-PU：伪簇提供正/未标记关系，再估计负倾向；
- MDGCL：两个编码器的相似度一致/差异；
- FD4GCL/LAD/LocWGCL：属性、PPR或局部结构证据。

它们不是同一个“假负概率估计器”的不同实现。估计对象、训练数据、更新频率、是否依赖当前表示、是否改变正负角色和实际损失位置均不同。

### 8.3 GDCL → SAGCL-Zhao：伪簇筛负与结构学习结合

GDCL将当前表示聚类，并以不同伪簇节点作为负样本；SAGCL-Zhao继承该筛选思想，同时将伪簇关系引入中间结构学习。两者的关系在方法层面有直接联系，但SAGCL-Zhao不是一个独立的全新假负识别原则。真实类别数、聚类参数和结构目标仍需分别审查。

### 8.4 PNS、GRAIL、NegAmplify、B²-Sampling：集合组成不等于负样本间直接学习

- PNS：先过滤，再用DPP选择一个多样负集合，最后加权；
- GRAIL：按伪簇等量选择，并提出组间梯度平衡loss；
- NegAmplify：按难度分层，改变同一分母中的负样本组成和数量；
- B²-Sampling：结合局部—全局覆盖与高风险关系修订。

这些工作都改变集合组成，但只有PNS明确尝试用DPP控制集合多样性；而其实际DPP核仍有公式疑点。**集合选择、组间数量平衡、梯度平衡和损失中直接比较负样本之间的关系，是四件不同的事。**

### 8.5 ConCur、CGDS、PHASES、NegAmplify：课程安排改变的对象不同

- ConCur排序候选并通过记忆库按易到难提供；
- CGDS逐步扩展正负关系集合；
- PHASES逐步屏蔽最相似的负样本；
- NegAmplify逐步增加不同难度池的负样本参与数量；
- IFND逐步接受伪标签关系。

它们并非同一种课程机制，也不能仅按“从易到难”统一描述。

### 8.6 E2Neg、E²GCL、ImGCL：从负样本选择转向直接训练节点选择

E2Neg和E²GCL改变哪些真实节点作为代表直接参与训练，并通过局部观察组织训练图；ImGCL按伪簇和重要性选择参与节点，目标是类别不平衡。它们与“每个当前节点从全体节点中选取负向比较对象”是不同的研究问题。

### 8.7 CGC/CCGC与节点级生成方法：不能混淆比较对象单位

CGC、CCGC、BalanceGCL生成整张图的负向对象；HNGCL、M-Mix、HiTCo-GCL、WLGCL等涉及节点表示或节点槽位上的生成/混合对象。即使都叫hard negative generation，其负对象单位和梯度路径完全不同。

## 11. 本专题得到的可靠认识

结合43篇主入口、47篇直接交叉论文、19篇原第二圈和65篇扩展边界/邻近方法，可以形成以下几条有证据支持的认识：

1. **负样本难度与负样本可靠性是两个不同量。** 当前表示相似度高可能意味着更难，也可能意味着潜在同类；二者不能互相替代。
2. **任何关系估计都只是代理。** 伪簇、属性相似、PPR、模型一致性、不确定性、原型分数和局部邻域都可能提供有用信息，但都不能直接当作真实类别标签。
3. **加权、删除、转正和抽样产生不同梯度。** 它们会分别改变负项质量、正项质量、候选身份和分母归一，不能用一个“负样本筛选”概括。
4. **负样本数量相同不代表贡献相同。** 即使不同难度池或伪簇抽取数量相同，指数相似度和共同分母仍决定实际梯度份额。GRAIL声称的梯度平衡必须依赖其完整损失公式，而不是从等量抽样推出。
5. **负样本集合多样性不等于负样本之间直接对比。** PNS的DPP用于集合选择；它没有在节点InfoNCE中显式增加负样本两两对比项，且核构造存在待核疑点。
6. **生成负对象与筛选真实节点是两条不同路线。** 生成器可能改变对象本身、分母构成和梯度路径；不能把合成负样本简单视作更困难的真实节点。
7. **训练参与范围和负样本池大小不是同一问题。** 代表节点方法改变直接承担学习任务的节点，负采样方法则改变某个节点的候选负对象。
8. **负向比较可以跨越节点实例任务。** 节点—子图、节点—社区、节点—全局摘要和不同层表示都可能包含负向对象，但必须明确对象单位和目标职责。
9. **并非所有方法都需要识别并消除所有假负。** NegAmplify提供了重要的反向研究立场：负样本多样性可能有助于表示泛化，但作者动机尚不能视为普遍定律。
10. **完整方法决定局部机制的意义。** 同一负权在不同编码器、视图、正样本构造、损失分母、训练日程和最终读出下，实际作用可能不同。不能脱离完整GCL框架比较某个分数或模块。

## 12. 仍需保留的证据缺口

下列论文不能因进入专题比较而标记为“全文和实现已核”：

- **P002 AD-RGCL：** 完整公式、训练实现、真实负池和读出未取得。
- **P007 B²-Sampling：** 关系修订模型、完整GCA目标和节点实现未取得。
- **P011 CGDS、P012 ConCur：** 课程/记忆库的完整更新公式和负样本分母未取得。
- **P014 DCGCL：** 生成对象粒度、身份角色和原真实负池关系未核。
- **P019 FD4GCL：** 伪负转正与完整损失分母的对应关系未完全核实。
- **P025 GRAIL：** balanced loss及选择器关键代码缺失。
- **P041 LAD、P043 LocWGCL：** 局部假负的实际权重、负池和梯度路径未核。
- **P044 MDGCL：** 论文稿件状态、完整实现和所有边界条件待核。
- **P047 NML-GCL：** 负度量网络的输入梯度和作者实现未取得。
- **P053 PNS：** DPP合法核的完整构造、实际采样和负样本间多样性证据有疑点。
- **P056 SAGCL-Zhao：** 作者代码、类别数独立性及严格冻结评价待核。
- **P062 WLGCL：** 正式最终版本与公开代码路径仍有差异。
- **P145 E²GCL：** 代表节点与实际负样本池的关系仍需完整实现核实。
- **跨专题P147 GCL-GATH、P199 UGT-GCL、P200 USAF-GCL、P202 h-GCL：** 负池和完整目标尚未核实。
- **R7-5新增资料受限项：P069 CAG、P073 CCCL：** 社区/跨层级对比已知，但正负对象、分母及是否保留节点实例负尚未确认；见[R7-5来源文档反向核查](W005_STAGE1_TOPIC_N_NEGATIVE_LEARNING_R7_5_SOURCE_AUDIT_2026-11-29.md)。
- **R7-4新增资料受限项：P052 PMGCL、P081 CueGCL、P088 FCGL、P091 GCL-CCSE、P093 GLPACO、P102 Injective MultiScale GCL、P104 M3SGCL、P106 MEDC、P120 SLGGCL、P123 SR-SPG、P172 MHVGCL、P175 MSCH、P188 SCGAT：** 目前无法确认完整负样本池、对象单位或损失分母；逐项边界见[R7-4补充报告](W005_STAGE1_TOPIC_N_NEGATIVE_LEARNING_R7_4_DOCUMENT_LEVEL_FOLLOWUP_2026-11-29.md)。

这些是当前证据边界，不代表这些研究无价值，也不意味着要立即开展大范围外部搜索。后续如某个专题判断确实依赖它们，再定向补核。

## 13. 全量B/E/F资产的文档级负向机制筛查状态

R7-2先完成索引级筛查，R7-4对其中资产进行文档级复核，R7-5又逐篇检查此前剩余的39篇单篇文档。当前202篇初始台账的筛查口径如下：

| 类别 | 数量 |
|---|---:|
| N主入口 | 43 |
| 直接跨专题 | 47 |
| 原第二圈边界/邻近 | 19 |
| 扩展边界/邻近 | 65 |
| 资料受限、待核 | 15 |
| 普通负样本背景、不计入N专题交叉 | 8 |
| 本专题无关 | 1 |
| 支撑性分析/基准 | 2 |
| 筛查后不计入负样本方法 | 2 |
| **合计** | **202** |

R7-5进一步把R7-4的46篇扩展边界拆分为34篇涉及不同负向对象/目标的边界方法和12篇仅保留普通节点负样本的背景方法；并从此前39篇中补入9篇直接跨专题、19篇扩展边界，保留2篇资料受限，另识别8篇普通负样本背景和1篇与N专题无关。完整机制、证据状态和单篇来源见[R7-5来源文档反向核查](W005_STAGE1_TOPIC_N_NEGATIVE_LEARNING_R7_5_SOURCE_AUDIT_2026-11-29.md)。

**以上是单篇文档层面的范围筛查，不表示202篇原始论文的全文、作者代码和所有实验协议均已重新核验。** 15篇仍受资料限制；其他专题如发现具体重要联系，可再定向补核。

## 14. 本专题结论与后续工作

本轮已经把负样本学习从“困难负样本论文列表”整理为一套跨B/E/F的机制比较与范围审查：

- 43篇负样本学习主入口论文均已进入比较；
- 47篇直接跨专题论文已补入节点正负角色、负对象或负向任务组织的不同机制；
- 原19篇第二圈方法保留为目标形式、层次、corruption、子图/群体对象等边界；扩展边界现为65篇，其中须区分不同负向对象/目标与普通负样本背景；
- 15篇论文仍受资料限制，不能根据摘要补写负池或损失；
- 另有8篇仅保留普通负样本背景、1篇与N专题无关、2篇支撑性分析/基准和2篇筛查后不计入负样本方法；
- 主要研究问题、方法间的继承与区别、负向对象边界及作者证据限制已形成可追溯报告。

**负样本学习专题已形成R7-2第一版比较、R7-3第一版反向检查、R7-4文档级扩展和R7-5来源文档复核。** R7-3只覆盖R7-2第一版；R7-5纠正了R7-4的覆盖和边界分类。由于R7-5协调者已读过R7-4，仍需一个未阅读R7-4/R7-5结论的独立对话进行盲审，才满足阶段0的严格独立审查标准。见[R7-5来源文档反向核查](W005_STAGE1_TOPIC_N_NEGATIVE_LEARNING_R7_5_SOURCE_AUDIT_2026-11-29.md)。阶段1整体仍开放。

本轮不提出项目方法候选，不决定是否永久保留传统节点级负样本约束，不设计实验，也不使用W001–W004或Suitable历史结果作为正反证据。
