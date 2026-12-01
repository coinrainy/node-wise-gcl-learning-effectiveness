# W005：负样本比较要求与有限分离机制的定向审查（第十八轮）

- 日期：2026-12-01
- 分支：phase2/w005-open-gcl
- 工作性质：回到R1共同问题地图，比较负样本作用、有限比较要求与关系目标的完整训练方式
- 承接：第十七轮独立成员任务价值审查；重新检查R1中尚未形成具体方法的负向学习问题
- 状态：完成ProGCL、AUGCL、AdaS、PHASES、SUGRL、GraphRank、RELGCL、C2F、NeRS和Node Similarity的定向完整方法比较。发现一个值得继续研究、但尚未成为方法候选的问题：**真实节点负样本都保留时，模型是否需要对不同负样本施加不同的最低分离要求，而不只是改变候选参与或连续权重？** 现有方法已覆盖相似机制，但尚未在项目约束下找到明确完整的直接解决方式。未形成新方法，不启动Suitable训练。

## 一、从R1地图重新判断当前研究入口

第十三至第十七轮已说明：
- 节点级辅助任务权重尚无明确独立学习价值；
- 独立成员/群体任务已有成熟先例，作者消融和Suitable历史尚未建立其相对自身属性辅助的稳定独立分类价值；
- MUSE→AlignGate迁移及原候选一A/B/C均不作为当前主线。

因此本轮回到R1六项共同GCL研究问题，重点检查尚未形成完整方法的负向学习要求，而不是重新搜索群体或多视图模块。

本轮关注一个更具体的问题：

**一个真实节点作为anchor时，其他真实节点都继续参与负向比较；但不同负样本是否都应该受到相同类型、相同程度的持续排斥？关系证据能否改变“这个负样本至少需要与anchor拉开多大差距”，而不只是改变它是否进入负池或当前权重有多大？**

这里不是要把相关节点改成正样本，也不是再做一次假负识别。研究对象是不同真实负样本所承担的分离要求。

## 二、必须区分的五种负向学习方式

| 方式 | 改变什么 | 负样本是否仍在真实候选集合中 | 学习要求 |
|---|---|---|---|
| 候选筛选/屏蔽 | 哪些节点进入当前损失 | 被屏蔽者不参与该步 | 决定是否参与 |
| 连续权重 | 每个负样本的损失/梯度大小 | 通常仍保留，但作用变弱或变强 | 决定参与多少 |
| 困难度采样 | 当前步抽哪些负样本 | 未抽中者不参与该步 | 决定当前比较对象 |
| 有限间隔/hinge | 负样本达到一定分离程度后是否继续产生该项梯度 | 可保留所有候选，但已满足的比较不再由该项继续推动 | 决定至少分离到什么程度 |
| 相对排序/集合比较 | 不同负样本之间或负集合之间的相对关系 | 取决于具体候选构造 | 决定谁应比谁更接近/更远 |

这五种方式不能统称为“负样本加权”。特别是有限间隔与连续权重不同：前者在条件满足后可以使该项比较的梯度变为零；后者通常只是缩放梯度。

## 三、已有成熟方法的完整组织比较

### 3.1 ProGCL：负样本可靠性与连续权重

- 保留同节点跨视图正关系及其他真实节点负样本；
- 对每个anchor的候选负相似度分布拟合Beta混合模型，估计可靠性；
- ProGCL-weight把可靠性与相似度共同用于负向权重；
- ProGCL-mix进一步根据可靠性构造合成困难负样本；
- 仍使用原节点级对比框架及最终节点表示。

它改变的是负样本参与程度和部分负对象，不显式规定不同真实负样本必须达到不同的最低分离间隔。

来源：[ProGCL单篇方法资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/ProGCL.md)。

### 3.2 AUGCL：anchor条件的不确定性权重

- 对每个anchor，将候选真实负样本按当前相对亲和关系划为两个伪组；
- 训练Deep Gambler估计器，输出每个候选的边界不确定性；
- 用不确定性乘数调整InfoNCE分母中的真实负项；
- 所有候选仍保留在负池中，没有把低权负样本直接转正或删除。

它改变的是每个真实负样本的连续作用权重，不是显式的最低分离要求。作者节点级实验报告在Wiki-CS、Amazon Computers和Photo上有正向增益，但官方公开代码只核到GraphCL图级路径，节点GCA脚本未取得。

来源：[AUGCL单篇方法资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/AUGCL.md)。

### 3.3 AdaS：非单调负样本采样与极化

- 以当前anchor—候选负相似度定义困难度；
- 构造在相似度参数 \(\alpha\) 附近最大的非单调采样分布；
- 使用PU式分布校正，并增加Polarization正则；
- 仍保留节点级对比框架及真实节点负向比较。

它改变的是实际负样本采样分布和整体困难度区域，不是对每个负样本定义最低分离间隔。作者结果和消融支持其完整配方，但先验估计、公开实现及严格评价隔离仍有证据边界。

来源：[AdaS单篇方法资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/AdaS.md)。

### 3.4 PHASES：渐进屏蔽高相似负样本

- 保留双视图、共享编码器、同ID正和其他真实节点负；
- 根据当前表示逐步找出最相似的异节点；
- 按阶段逐步增加被屏蔽的高相似负样本范围；
- 被屏蔽负样本不转为正样本，只在当前损失中退出负向作用。

它改变的是哪些真实负样本继续参与，而不是给所有负样本设置不同的分离阈值。作者预印本实验显示不同数据集对K、p和屏蔽日程敏感，不能简单概括为屏蔽越多越好；公式分析还发现屏蔽会同时改变剩余负项梯度和正样本梯度。

来源：[PHASES单篇方法资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/PHASES.md)。

### 3.5 SUGRL：多个参照下的有限距离要求

SUGRL是本轮最直接的有限比较要求先例。

- MLP形成anchor表示，GCN传播形成同节点结构参照；
- 邻居均值形成另一种正向参照；
- 从真实节点表示中置换得到负样本；
- 对同一组真实负样本，相对于不同正向参照建立多个triplet/hinge要求；
- 还对结构正向距离设置相对上界；
- 三项目标共享编码器，最终冻结读出为结构传播表示。

SUGRL的实际代码使用同一组真实节点负样本承担多项距离要求；达到相应margin后，某个hinge项可停止对该比较继续施加梯度。

但它不是标准节点身份InfoNCE加辅助margin：论文以距离约束为核心，且公开小图代码的距离、负样本池和读出与论文表述存在差异。它说明有限比较要求已被用于GCL，不意味着它已与项目要求的传统身份InfoNCE形成同样的完整训练组织。

来源：[SUGRL单篇方法资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/SUGRL.md)。

### 3.6 GraphRank：有限hinge排序

GraphRank对同节点跨视图正样本与随机真实异节点负样本使用hinge ranking：

\[
\max(0,m-(s^+-s^-))
\]

达到margin后，该次比较的直接梯度为零。它没有标准InfoNCE的全负样本分母，算法明确每个anchor随机抽一个负样本；margin为0时存在所有表示相同即可使排序损失为0的坍塌解，非归一化点积还可能通过范数缩放满足目标。

因此它是有限排序要求的先例，但不是保留全体真实负样本InfoNCE的完整方法。

来源：[GraphRank单篇方法资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/GraphRank.md)。

### 3.7 RELGCL：按结构距离集合形成相对要求

RELGCL按图结构距离将真实节点划分为不同集合，使用Pair或List目标比较近距离集合与远距离集合的总相似度质量。达到比例阈值后，相应集合比较停止继续优化。

它改变的是不同负样本集合之间的相对要求，不是标准InfoNCE下每个负样本的最低分离间隔；原方法取消了传统跨视图节点身份InfoNCE，因此不能直接作为本项目底座。

来源：[RELGCL单篇方法资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/RELGCL.md)。

### 3.8 C2F：同一候选矩阵上的粗细关系分布

C2F在同一节点真实负候选矩阵上同时建立coarse和fine关系目标，再对两种目标做联合ListNet比较。它改变的是负候选之间的目标分布，而不是为每个真实负样本规定一个有限分离阈值。论文Eq.12目标与预测方向存在印刷/公式歧义，实际代码未取得，不能把未核公式修复当作方法事实。

来源：[C2F单篇方法资产](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/C2F.md)。

### 3.9 NeRS与Node Similarity：关系目标改变正负角色，但不是有限间隔

- **NeRS：** 一阶、二阶拓扑分别形成signed target，非邻居具有负目标系数，并与跨视图节点身份InfoNCE共同训练；它改变的是关系目标分布及负向作用，不是margin达到后停止。
- **Node Similarity：** 属性和PPR结构关系分别影响正负权重，仍在InfoNCE框架中连续调整作用；它不直接设置每个负样本的最低分离间隔。

来源：[NeRS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/NeRS.md)、[Node Similarity](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/Node_Similarity.md)。

## 四、一个可能值得继续研究的具体问题

以上方法说明，真实负样本的学习作用至少可以从三个不同层面改变：

1. **是否参与：** 通过采样、筛选或屏蔽决定；
2. **参与多少：** 通过可靠性或关系权重连续调整；
3. **需要分离到什么程度：** 通过margin/hinge等有限比较要求控制。

当前节点级InfoNCE把所有其他真实节点放入共同分母，负向作用由当前相似度和整个分母共同决定。它没有为不同关系的真实负样本显式指定不同的最低分离要求。

以节点A为例：
- B与A属性和结构关系都较强；
- C与A关系中等；
- D与A关系较弱。

三者仍然是不同真实节点，均保留在A的负样本集合中。一个潜在的学习问题是：是否需要让B、C、D承担不同的最低身份分离要求，而不是简单地把B降权、屏蔽或转成正样本？

这可能与现有方法形成区别：
- 相对连续权重：权重控制负项梯度大小，有限间隔控制何时停止该项比较；
- 相对候选屏蔽：负样本仍保留为真实节点候选，不必从池中移除；
- 相对pairwise rank：不只规定B、C、D谁比谁更相似，而是规定每个负样本相对于身份正参照至少需要达到什么分离程度；
- 相对signed target：不直接把负样本赋予负概率质量，而是规定一个有限的比较要求。

但这只是一个尚待检验的研究问题，不是已确定方法。

## 五、它为什么可能有价值，又为什么不能直接构造公式

### 5.1 可能的学习价值

在真实同配图中，不同真实节点之间的关系程度可能不同。它们仍需保持节点身份区别，但不一定需要同样强的分离要求。

如果所有负样本持续承受同样的InfoNCE竞争，关系较强的节点可能受到较大的排斥；如果简单降权或屏蔽，又可能丢失节点身份区分。有限分离要求有可能在“保留真实负样本”与“控制额外排斥程度”之间提供另一种解决方式。

### 5.2 目前的关键风险

1. **InfoNCE已经有自适应梯度。** 高相似负样本天然获得较大梯度，低相似负样本梯度较小；新增margin可能只是重复已有难度调节。
2. **有限margin不自动解决假负。** 关系较强的B仍可能是一个真实不同节点；如果margin太小，可能区分不足；太大则仍过度排斥。
3. **关系分数与margin的映射已有大量近邻。** Node Similarity、SUGRL、NeRS、RELGCL、C2F等已经用不同方式把关系信息变成正负权重、距离要求或相对分布。
4. **同一pair的正参照不同会改变分离要求。** 使用同节点跨视图正、结构正或邻域正会形成不同margin；必须说明它们如何共同作用，而不是简单增加多个hinge。
5. **若只是把InfoNCE与固定Triplet loss相加，贡献很弱。** 需要证明有限分离要求带来已有连续权重、采样或相对排序不能替代的学习行为。
6. **所有负样本仍在候选集合中，不代表它们都持续收到非零梯度。** 有限margin的核心就是满足条件后该项梯度停止；这与“保留负样本候选”必须分开表述。

## 六、当前独立判断

- R1六项共同问题中，负样本的**比较要求**与候选选择、连续权重、任务分配不同，仍值得进一步审查。
- SUGRL、GraphRank、RELGCL已经有有限margin、有限排序或集合相对要求；不能把hinge、margin或rank本身当作创新。
- ProGCL、AUGCL、AdaS、PHASES已覆盖可靠性、困难度、非单调采样和渐进退出；不能把有限分离重新包装成负样本筛选。
- NeRS和Node Similarity已覆盖关系依据进入正负作用；不能只把关系分数映射成一个margin就宣称方法贡献。
- 当前最值得继续的不是马上组合InfoNCE与margin，而是判断：**在保留传统节点身份真实负样本的完整训练中，显式有限分离要求是否提供InfoNCE已有梯度、连续负权或关系目标不能替代的学习行为。**

## 七、下一项研究

下一轮围绕上述具体问题开展完整方法发展前核查：

1. 比较SUGRL、GraphRank、RELGCL、C2F、NeRS与Node Similarity，准确确认有限margin、集合排序、signed target及连续权重分别改变什么；
2. 检查InfoNCE自身对易负/难负的梯度是否已经提供足够的有限分离效果，避免重复加入一个margin项；
3. 研究关系依据能否自然决定不同真实负样本的最低分离要求，而不是简单转成正负权重；
4. 结合项目真实同配属性图目标，明确节点身份正参照与关系参照是否需要不同职责；
5. 若找不到不能被已有InfoNCE、SUGRL、NeRS、Node Similarity等解释的具体学习行为，则撤回该观察，不构造InfoNCE+Triplet的表面组合。

未确定正式选题、未修改Suitable、未启动训练。
