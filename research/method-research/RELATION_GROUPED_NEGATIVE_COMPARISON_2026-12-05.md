# 关系相关负样本集合的整体比较：工作性方法构思

- 日期：2026-12-05
- 状态：工作性方法构思，尚非正式方法候选；未启动训练。
- 研究范围：真实同配属性图上的无监督节点级 GCL，目标为冻结编码器后的节点线性分类。

## 一、研究判断

本轮比较了 ProGCL、NegAmplify、PNS、Node Similarity、NML-GCL、RELGCL 等完整学习方式。已有方法分别研究了负样本可靠性、困难程度、候选集合选择、属性/结构关系估计和集合之间的相对比较。

值得继续发展的不是再给每个负样本设计一个独立分数，而是改变一组相关负样本在节点对比目标中的参与单位：

**如果多个负样本具有相近的属性或结构关系，是否仍应让它们分别作为独立负样本，对同一个 anchor 产生累加的排斥作用？**

工作性判断：可以让这些候选仍然参与负向学习，但将它们形成一个组级负向比较对象；其余缺少明显属性/结构关系证据的节点继续逐个参与比较。这样既不删除相关候选，也不把它们直接改成正样本。

## 二、拟发展的完整学习方式

### 1. 根据原始属性和图结构形成候选组

对每个 anchor 节点 i：

- 根据原始节点属性余弦相似度，选取相似度排名靠前的一组节点，记为 A_i；
- 根据原图的结构相似度（例如 PPR 相似度或 PPR 行余弦），选取结构关系较强的一组节点，记为 S_i；
- 将两组的并集 C_i=A_i∪S_i 作为关系相关候选组；
- 其余非自身节点 R_i=V\\setminus(\{i\}∪C_i) 继续作为逐个参与的负样本。

这里的 A_i、S_i 是无标签关系证据，不表示真实同类或真实假负。采用并集是为了避免只有属性或只有结构证据的相关节点被直接当作完全独立的负样本。候选比例按节点内排名确定，不使用真实标签和类别数。候选组由原始图和属性形成，预训练期间保持固定。

### 2. 节点编码与正样本

对原图构造两个常规图视图，使用共享图编码器和投影头得到两组节点表示。

同一节点在两个视图中的表示仍然构成身份正样本。所有节点均作为 anchor 参与训练。

### 3. 负样本的两种参与方式

对 anchor i：

- R_i 中的节点继续作为独立负样本，分别与 anchor 比较；
- C_i 中的节点不再分别进入该 anchor 的负样本分母，而是先计算 anchor 与组内各节点表示的相似度，再取平均，形成一个组级负向比较分数。

因此，C_i 不是被删除，也不是转成正样本，而是作为一个整体参与负向比较。组内每个成员都通过这个平均相似度向共享编码器传递梯度。

### 4. 单一对比目标

令 s_ij 表示 anchor 与候选节点的跨视图相似度，组级分数为：

\[
\bar{s}_{i,C}=\frac{1}{|C_i|}\sum_{j\in C_i}s_{ij}
\]

当 C_i 非空时，anchor 的分母由三部分构成：

1. 同一节点跨视图的正样本；
2. R_i 中逐个参与的真实节点负样本；
3. C_i 对应的一个组级负向比较项。

其单向目标为：

\[
\mathcal L_i=-\log
\frac{\exp(s_{ii}/\tau)}
{\exp(s_{ii}/\tau)+
\sum_{j\in R_i}\exp(s_{ij}/\tau)+
\exp(\bar{s}_{i,C}/\tau)}
\]

若 C_i 为空，则不加入组级项。反方向使用相同方式计算，两个方向共同更新共享编码器。该设计改变的是同一对比目标中的负样本比较单位，不额外增加独立辅助损失。

### 5. 最终节点表示

预训练结束后，移除投影头，在原始图上提取编码器节点表示并冻结；下游仅使用训练集标签训练线性分类器。

整个预训练过程不使用真实标签、类别数或标签派生关系，也不引入预测或重建任务。

## 三、为什么选择这种实现

### 1. 不直接删除相关候选

直接过滤 C_i 会使这些节点不再对 anchor 提供任何负向区分信号，也容易把关系相似误当成正样本。组级比较保留其整体负向作用，但限制多个相关候选分别累加的排斥贡献。

### 2. 不继续采用逐节点软权重

Node Similarity、ProGCL 和 NML-GCL 已经分别提供了基于属性/结构关系、可靠性估计和可学习负度量的逐节点权重机制。本构思希望改变负样本的比较单位，而不是再设计一种逐节点可靠性分数。

### 3. 不采用负样本选择作为主要机制

PNS 和 E2Neg 等方法改变候选集合或实际参与比较的节点。本构思不以筛选少量负样本为核心，而是让相关候选通过组级比较继续参与训练。

### 4. 不额外堆叠损失

组级负向比较直接进入节点身份对比目标的分母，不另设一个群体损失或额外任务，避免引入多项损失之间的权重协调问题。

## 四、仍需认真审查的问题

1. **组级平均可能过度削弱有效困难负样本。** 组内所有节点共同形成一个负向分数，单个高相似候选的影响会被平均。这有利于限制单个潜在假负样本的主导作用，但也可能削弱真正有价值的困难负样本。
2. **关系候选组的形成仍有不确定性。** 属性相似和结构相似均只是无标签证据。并集可能使组过大，交集又可能遗漏只得到单一证据支持的相关节点。
3. **组级分数的具体实现需要比较。** 平均相似度、log-mean-exp 和组表示池化具有不同的梯度行为。目前暂以平均相似度为首选，因为它让组内成员共同承担一个比较项，不让单个极端相似节点独占组级负向作用。
4. **组规模不直接决定组级负向项的数量。** 这是方法希望实现的效果，但小组与大组获得相同比较位置是否合理，仍需验证。
5. **最终分类收益尚未得到证据。** 该设计可能减少相关负样本的重复排斥，也可能损失有用的节点区分信号，不能仅凭目标形式认定有效。

## 五、相关论文资产

- [ProGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/ProGCL.md)
- [NegAmplify](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/NegAmplify.md)
- [PNS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/PNS.md)
- [Node Similarity](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/Node_Similarity.md)
- [NML-GCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/NML_GCL.md)
- [RELGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/RELGCL.md)
- [E2Neg](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/E2Neg.md)

上述论文的具体机制和证据深度以各自单篇资产为准。本构思不是这些方法的简单组合，也不据此宣称已经证明新的研究空白。

## 六、当前结论

目前值得保留的核心想法是：**让属性或结构关系相近的一组候选负样本共同形成一个负向比较对象，同时保留其他节点逐个参与的实例区分。**

它改变的是负样本的实际比较组织方式，而不是单纯改变采样、权重或增加损失。当前仍是待深入审查的工作性构思，不作为正式方法候选或已验证结论。

本轮未修改 Suitable，未启动训练。
