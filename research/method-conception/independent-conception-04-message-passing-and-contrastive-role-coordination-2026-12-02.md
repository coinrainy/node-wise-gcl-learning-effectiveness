# W005独立方法构思04：消息传递参与方式与节点对比角色的协调

- 日期：2026-12-02
- 分支：phase2/w005-open-gcl
- 性质：从近期GCL完整方法及B/E既有论文资产中形成的新研究认识与待发展方向；不是正式选题、已确认研究空白或定稿方法。
- 研究基础：W005-B、W005-E论文资产、阶段1总体GCL认识；补充核对ReGCL、PiGCL、G2CL、SPGCL及SpeGCL等GCL方法。
- 资料边界：未调用W001–W004历史研究、Suitable历史实验；不读取、不引用、不延续此前open-method-development下旧R01–R08具体方法报告及候选。此前独立构思01–03仅作为当前对话中已知的历史研究状态，不作为本轮构思的起点或边界。

## 1. 本轮改变思考起点

此前几轮主要围绕：
- 节点与群体/上下文如何比较；
- 不同节点或节点对如何使用不同尺度；
- 关系证据如何影响正负样本角色。

本轮转向一个更基础的GCL问题：

**同一个节点在GCL训练中，可能同时承担消息传递来源和对比样本两种角色；这两种角色对共享编码器产生的作用，是否总是协调的？**

对节点级GCL而言，节点 \(j\) 不仅可能作为anchor \(i\) 的负样本出现在InfoNCE分母中，也可能通过GNN消息传递参与节点 \(i\) 的表示形成。于是，节点 \(j\) 的特征一方面可能通过消息聚合使 \(i\) 的表示靠近它，另一方面又作为负样本要求模型区分 \(i\) 与 \(j\)。

这不是简单的假负样本问题：
- **假负样本问题**关心 \(i\) 与 \(j\) 是否可能具有相近语义，却被错误地当成负样本；
- **消息传递与对比学习的作用冲突**关心即使 \(i\) 与 \(j\) 确实应该区分，GNN的消息聚合是否仍会在表示形成过程中产生与负向比较相反的作用。

两者可能同时发生，也可能分别发生。不能用一个相似度分数替代这两种判断。

## 2. 近期GCL方法提供了哪些不同的解决方式？

### 2.1 ReGCL：从节点特征梯度追踪消息传递与对比损失的冲突

ReGCL（AAAI 2024）不是只在embedding相似度上判断困难负样本。它分析InfoNCE经过GCN消息传递后，对输入节点特征产生的梯度，指出某些节点特征会同时参与正向与负向比较的梯度路径。

完整方法包含两部分：
1. **Gradient-guided Structure Learning（GGSL）**：使用与表示编码器参数关联的梯度估计器，估计哪些边所承载的消息传递作用与对比目标不协调；据此调整边权、删去部分边，并加入高阶邻居候选，形成新的编码图结构。
2. **Gradient-weighted InfoNCE（GW-NCE）**：根据梯度冲突程度，对原有正样本和负样本在InfoNCE中的贡献重新加权。

因此，ReGCL同时改变消息传递所使用的结构和对比目标中的样本作用。其节点级实例对比仍保留真实节点负样本，只是通过结构和损失权重改变其实际作用。作者在Cora、CiteSeer、PubMed、Photo、Coauthor-CS报告了节点分类结果；这些是作者协议，不是本项目复现。

**启发：** 节点作为消息来源与作为对比样本的角色不能分开看；但仅仅改变负样本权重，未必能解决消息传递路径造成的冲突。

### 2.2 PiGCL：根据训练过程中的相似度变化识别冲突样本

PiGCL（AAAI 2024）采用更直接的训练过程调整：
- 先以常规图增强和共享GCN获得两个视图的节点表示；
- 记录节点相似度矩阵；
- 训练若干轮后，比较当前相似度与先前记录的相似度；
- 根据相似度变化形成冲突候选掩码；
- 在后续InfoNCE中暂时忽略被识别出的部分负样本，并通过补偿项调整剩余负向作用。

作者将其描述为动态捕获消息传递与对比学习的隐式冲突。公开代码中，冲突识别实际使用当前相似度矩阵与上一记录矩阵的差值，并按阈值形成二值负样本掩码；因此不应将代码实现误述为直接计算每个样本的完整反向传播梯度。

PiGCL与ReGCL的区别：
- ReGCL通过梯度估计，同时调整消息传递结构和正负样本权重；
- PiGCL主要根据训练中相似度变化动态调整哪些负样本进入损失。

**启发：** 负样本在训练过程中承担的作用可能发生变化；但相似度上升既可能来自消息传递冲突，也可能来自有意义的语义关系形成，不能把所有相似度上升都视为冲突。

### 2.3 G2CL：把冲突识别、假负处理和长尾节点影响放在同一框架

G2CL（Neural Networks 2026）进一步提出：
- 基于正负样本梯度变化的gradient-guided dynamic capturer，并使用滑动窗口识别引发消息对比冲突的负样本；
- 基于图的语义和拓扑信息处理假负样本；
- 使用pheromone-based message passing处理长尾冲突效应。

目前可访问的出版社全文预览提供了摘要、部分理论分析和方法章节片段，但尚未完成完整公式、作者代码和最终读出核查。因此这里只确认作者公开描述的整体方法组织，不补写未核实的实现细节。

**启发：** 消息传递冲突、假负样本和节点参与不均衡是相互关联但不同的问题；方法可以在同一训练框架中处理它们，但不能把三个问题简单合并为一个权重。

### 2.4 SPGCL：消息传递可能在对比优化之前已经完成部分正向对齐

SPGCL（ICML 2026）提出“pre-alignment effect”：GNN消息传递可能在对比损失优化之前就使正样本表示变得相似，从而削弱正样本对齐目标的有效学习信号。

其完整设计包含：
- **Energy-Aware Propagation（EAP）**：按特征维度的Dirichlet energy划分高能量和低能量特征；高能量特征经过GCN传播，低能量特征通过MLP处理，最后相加形成节点表示。
- **Energy-Guided Positive Sampling（EPS）**：使用低能量特征形成相似度关系，筛选正样本；作者认为低能量特征虽然不适合承担有效消息传播，但可以提供较稳定的正样本关系依据。

作者的同配图公开实现还需要注意一个重要细节：其节点分类路径中的对比正样本由当前图视图的邻接关系决定，负样本由非邻接真实节点决定；它不是标准GRACE式的“同一节点跨视图为正、所有其他节点为负”。实现中低能量特征相似度用于对原图边进行概率采样，采样后保留的边进入正样本集合；高能量特征则经过GCN传播，低能量特征走不含消息传递的线性路径。最终节点表示是两条路径的相加。

因此，SPGCL并不是简单增加正样本，而是改变了不同特征维度在表示形成和正样本关系估计中的职责。

**启发：** 正样本关系是否可靠，与正样本对齐是否还能提供新的学习信号，是两个不同问题。一个关系即使可靠，也可能已被消息传递提前对齐，因而对比损失的额外作用有限。

### 2.5 SpeGCL：负向区分可以独立承担对比目标

SpeGCL（TNNLS 2025）提出不使用显式正样本的图谱域对比框架，以负样本分离作为主要对比目标，并使用FourierGNN处理不同频率成分。该方法说明正样本吸引并非所有GCL训练方式都不可缺少。

但SpeGCL依赖谱域表示和特定理论目标，不能据此直接推断普通GNN节点级GCL应当删除正样本。它更适合作为重新审视正向对齐作用的一个完整方法实例，而不是本项目默认底座。

## 3. 本轮最重要的研究认识：关系可靠性、学习信号有效性和梯度协调性必须区分

结合上述方法与W005已有论文，可以区分三个不同问题：

| 问题 | 核心含义 | 相关GCL方法 |
|---|---|---|
| 关系是否可靠 | 当前节点对是否适合被当作正样本或负样本 | Node Similarity、ProGCL、FD4GCL、GCLPS、HomoGCL |
| 对比信号是否有效 | 正样本是否仍能提供消息传递尚未提供的有效对齐信号 | SPGCL、SpeGCL |
| 对比作用是否协调 | 样本作为消息来源与正负比较对象时，梯度是否产生相反作用 | ReGCL、PiGCL、G2CL |

这三个问题不能混为一谈。

举例来说，节点A与节点B：
- B可能与A属于不同语义类别，因此B作为负样本是合理的；
- 但B又可能是A的邻居，B的特征会参与A的消息聚合；
- InfoNCE要求区分A与B，消息传递却可能使A的表示包含B的信息。

这时，B并不是假负样本，但它的消息来源角色与负样本角色可能产生冲突。

反过来，某个节点C即使不是A的消息来源，也可能与A具有相近语义；这属于关系可靠性问题，不是直接的消息传递冲突。

同样，一个正样本对可能在语义上可靠，但其表示已经被消息传递提前对齐；这属于正向学习信号有效性问题。

**因此，单纯提高正样本可靠性、降低负样本权重或增加多尺度关系，都不一定能够同时解决这三个问题。**

## 4. 与B、E既有研究的联系

### 4.1 B方向：负样本作用不只取决于候选是否困难或可靠

ProGCL主要考虑负样本可靠性与困难程度；PNS考虑负样本集合的多样性；NegAmplify关注不同难度负样本的覆盖；Node Similarity等方法使用属性和结构关系估计节点对的正负作用。

这些方法主要从候选关系和负样本集合角度组织学习。ReGCL、PiGCL和G2CL提示我们：即使一个真实节点是合理负样本，也要进一步考虑它作为消息来源时是否与当前负向比较发生冲突。

这为B方向增加了一个不同于假负识别和困难负挖掘的观察角度：**负样本的语义角色与它在共享编码器中的消息传递角色并不相同。**

### 4.2 E方向：成员既是群体信息来源，也可能是节点级负样本

N2N、NCLA、MGDRL、FOSSIL等方法展示了多个成员如何形成邻域、局部子图或成员集合表示。DCMSL、gCooL、HomoGCL等方法则让群体代表或成员关系参与节点表示学习。

这些方法说明成员可以作为：
- 节点表示的消息来源；
- 局部邻域或群体表示的组成成员；
- 节点级比较中的正向关系依据；
- 其他节点的真实负样本。

但这些角色不必天然一致。一个成员可以为A提供有价值的上下文，同时仍需要与A保持节点实例区分。

因此，B×E的一个新联系是：**群体/成员学习不仅可以改变正负样本关系，也可能帮助区分哪些成员信息应该共同形成上下文、哪些节点仍应作为独立实例参与比较。**

这不是把群体模块与负样本模块拼接，而是重新理解同一节点在完整训练过程中的不同职责。

## 5. 新的研究方向：协调消息来源角色与节点对比角色

本轮由此形成一条不同于此前多尺度关系轨迹的新研究方向：

**研究节点作为消息来源、群体成员和对比样本时，如何组织这些不同职责，使共享编码器既能学习共同上下文，又能保留节点实例之间的判别能力。**

这条方向不是直接复制ReGCL的梯度加权、PiGCL的冲突忽略或SPGCL的特征能量划分，而是进一步思考不同学习对象如何承担互补职责。

### 5.1 一个值得深入的设计问题

考虑节点A与节点B：
- B的特征参与形成A的局部表示；
- B又作为A的真实节点负样本参与对比；
- A与B可能需要保留共同上下文信息，同时保持个体区别。

当前成熟方法主要有几种处理方式：
- 调整消息传递图，降低冲突来源（ReGCL）；
- 在损失中忽略或降低冲突样本的作用（PiGCL、G2CL）；
- 改变不同特征维度的传播职责（SPGCL）；
- 使用群体或子图表示学习成员之间的共同关系（FOSSIL、MGDRL、DCMSL等）。

另一个值得发展的方向是：**不把共同上下文和节点实例区分都交给同一条节点表示路径承担，而是研究不同学习对象能否在完整GCL训练中承担互补的表示职责。**

例如，群体/成员表示可以承载多个节点共同拥有的上下文信息，而节点级实例对比仍然要求真实节点之间保持区分。关键不是简单增加两个分支，而是需要明确：
- 哪些信息由成员共同形成；
- 哪些信息必须保留在单个节点表示中；
- 节点级负样本作用于什么表示；
- 群体/成员学习如何通过共享编码器影响最终节点表示；
- 两类学习要求如何避免重复或相互抵消。

### 5.2 为什么这条方向与已有群体对比方法不完全相同

FOSSIL、DCMSL、MGDRL等已经证明群体或成员表示可以与节点级学习共同训练，但它们的主要设计重点分别在成员特征/结构匹配、群体表示比较或模糊成员贡献。

当前新的问题不是“再增加一个群体损失”，而是研究群体/成员信息是否能够承担节点消息传递中已经存在的共同信息职责，从而让节点级实例比较更专注于节点之间的区分。

这需要进一步与MUSE、FOSSIL、S3-CL、ReGCL及SPGCL的完整表示路径比较，尤其要检查它们是否已经通过不同表示来源或不同损失作用位置实现了类似的职责分离。当前不能声称这一方向是研究空白。

## 6. 当前判断与尚未解决的问题

我认为这条新方向值得继续，但现在还不能直接构造双分支模型或损失函数。

需要进一步回答：

1. **共同上下文是否已经由现有GNN消息传递充分表达？** 如果已经表达，再增加群体表示可能只是重复编码。
2. **节点实例对比究竟需要区分什么？** 是节点自身属性差异、局部结构差异，还是共享上下文之外的节点特有信息？
3. **成员作为消息来源和作为负样本的作用能否被区分？** 需要判断冲突究竟发生在表示形成路径，还是损失的候选角色。
4. **群体表示是否能承担共享上下文职责，而不让群体成员失去节点级区分？**
5. **不同表示职责是否能通过共享编码器自然协同？** 不能仅因为两个目标共享参数，就认定它们互补。
6. **最终冻结节点表示如何读取？** 如果新增的上下文表示只参与训练、却没有有效影响最终节点表示，则不能形成有价值的方法贡献。

## 7. 本轮独立判断

本轮形成的研究认识比此前单纯考虑节点尺度或多尺度关系轨迹更基础：

- 节点对的正负关系是一种学习角色；
- 节点在GNN中的消息来源是一种学习角色；
- 节点作为群体成员又是一种学习角色；
- 这些角色可能互补，也可能产生相互冲突的训练信号。

当前新方向不是要取消传统节点级负样本，而是研究如何让真实节点在消息传递、成员学习和负向比较中承担合理且互补的职责。

**我暂时更看重“共同上下文与节点实例区分如何分工”这一问题，而不是继续沿着多尺度关系轨迹增加关系指标。**

不过，这只是本轮研究判断，不意味着路线A、B或其他开放思路已经被否定。也不因为其他领域存在表示解耦或多视图分工，就限制GCL中新的训练组织方式。

本轮未形成最终公式、未确定正式研究问题、未修改Suitable、未启动训练。

## 8. 依据来源与证据边界

### GCL消息传递与对比冲突方法
- [ReGCL：Rethinking Message Passing in Graph Contrastive Learning（AAAI 2024）](https://ojs.aaai.org/index.php/AAAI/article/download/28698/29352)
- [PiGCL：A New Mechanism for Eliminating Implicit Conflict in Graph Contrastive Learning（AAAI 2024）](https://ojs.aaai.org/index.php/AAAI/article/download/29125/30128)
- [G2CL：Gradient-guided graph contrastive learning for eliminating the message contrastive conflict（Neural Networks 2026）](https://www.sciencedirect.com/science/article/pii/S0893608026000675)
- [SPGCL：Revisiting Positive Samples in Graph Contrastive Learning（ICML 2026）](https://proceedings.mlr.press/v306/shan26b.html)
- [SpeGCL：Self-Supervised Graph Spectrum Contrastive Learning Without Positive Samples（TNNLS 2025）](https://doi.org/10.1109/TNNLS.2025.3589861)

### 公开作者实现
- [PiGCL官方代码](https://github.com/hedongxiao-tju/PiGCL)
- [SPGCL官方代码](https://github.com/hedongxiao-tju/SPGCL)

### W005既有论文资产
- [Node Similarity](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/Node_Similarity.md)
- [ProGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/ProGCL.md)
- [PNS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/PNS.md)
- [HomoGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/HomoGCL.md)
- [DPCAC](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/DPCAC.md)
- [FOSSIL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/FOSSIL.md)
- [MGDRL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/MGDRL.md)
- [DCMSL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/DCMSL.md)
- [S3-CL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/S3_CL.md)

本报告中ReGCL、PiGCL、SPGCL的核心方法与代码路径有直接来源支持；G2CL当前依据出版社可访问预览，未完成全文和代码核查；SpeGCL仅作为负样本独立承担对比目标的完整方法实例，不推断其适用于本项目。所有方法的作者结果均不等于本项目冻结线性分类结果。
