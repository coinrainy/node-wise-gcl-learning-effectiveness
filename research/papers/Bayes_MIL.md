# Bayes-MIL — A New Probabilistic Perspective on Attention-Based Multiple Instance Learning for Whole Slide Images

Yufei Cui, Ziquan Liu, Xiangyu Liu, Xue Liu, Cong Wang, Tei-Wei Kuo, Chun Jason Xue, Antoni B. Chan. ICLR 2023. [OpenReview正式论文PDF](https://openreview.net/pdf/2fc22942117b5645f3be532399184ac1fdedaa89.pdf)。

**证据状态：正式全文核心框架、Eq.(1)–(10)、不确定性分解、作者实验及消融已核；论文称代码随supplement提交，但本次核查未取得/核查supplement代码，未运行。** 这是跨领域多实例学习（MIL）参照，不是GCL或无监督节点表示学习。

## 1. 研究问题：重要性不等于可靠性

标准attention-based MIL将一个bag中的实例表示 \(h_k\) 通过attention权重 \(a_k\) 加权，形成bag表示 \(z=\sum_k a_k h_k\)。常见解释把高attention视为关键实例或正实例。

作者发现这种解释可能不可靠：
- 负bag中所有patch按MIL假设都应为负，但已有方法仍可能给部分patch较高attention；
- 正bag中的高attention区域也未必与专家标注的真实阳性区域吻合。

Bayes-MIL因此不只学习每个实例的重要性，还为实例attention建立概率分布，估计模型和数据两种不确定性。这里的实例对应WSI图像patch；在本项目中可作为“群体成员”的跨领域类比，但不等同于图节点。

## 2. 完整学习框架

### 2.1 概率化实例attention

作者从ABMIL的attention函数 \(f_\pi(H)\) 出发，不把attention参数 \(\pi\) 视为单一确定值，而是学习其后验 \(p(\pi|D)\)，并以变分分布 \(q_\phi(\pi)\) 近似。

为获得每个patch独立的概率及不确定性，作者将原本跨patch softmax attention改为逐patch sigmoid参数化：
\[
p(a_k|\pi,H)=f_\pi(H)_k.
\]
每个patch的attention \(a_k\) 是一个随机变量；bag表示由这些随机attention加权形成，并在数值上归一化。

作者使用三种方式建模概率attention参数：Batch-Ensemble、Concrete Dropout、Multiplicative Gaussian Noise；实验中选择Multiplicative Gaussian方案。训练通过变分推断最大化数据对数似然并减去参数后验KL项。

### 2.2 实例级不确定性分解

对测试bag中的每个patch，利用attention后验 \(p(a_k|\pi,H^*,D)\) 计算：
- **模型不确定性（epistemic/model uncertainty）**：不同参数后验样本对attention预测的分歧；
- **数据不确定性（aleatoric/data uncertainty）**：给定参数时attention分布自身的熵；
- **总不确定性**：attention后验预测分布的熵。

因此，attention均值表示模型倾向给该实例多少权重，而attention后验不确定性表示模型对这个权重有多确定。两者不应混为同一个“重要性分数”。

### 2.3 Slide-Dependent Patch Regularizer（SDPR）

作者利用bag级标签和MIL逻辑约束patch attention分布，但训练时不需要patch级标签：
- 负bag：所有patch都应为负，attention分布被约束在接近0的一侧；
- 正bag：至少有一个正patch；attention分布允许某些patch落在高attention侧、其余patch在低attention侧，并要求这些选择具有较高置信度。

实现上，作者用依赖bag标签的logit-normal先验，对每个patch的attention后验施加KL正则。正bag的先验允许高/低两种高置信模式，负bag则推动所有patch低attention。该目标不是从无标签数据中估计成员质量，而是利用弱监督bag标签和MIL逻辑校正成员贡献。

### 2.4 空间关系与最终目标

作者进一步使用近似convolutional CRF，让相邻patch的attention后验相互影响。为避免全局patch两两关系的 \(O(K^2)\) 计算，只保留局部空间依赖，并用卷积近似CRF推断。

总目标由三部分组成：
1. bag级分类数据似然；
2. 概率attention参数与先验之间的KL正则；
3. SDPR：patch attention后验与bag标签条件先验之间的KL正则。

CRF通过调整attention均值与局部结构关系改善patch定位。该模块不是独立的GCL对比任务。

## 3. 作者实验

作者在CAMELYON16和CAMELYON17两项WSI数据集评估，采用10-fold训练/验证/测试划分。CAMELYON16的Bayes-MIL-APCRF作者结果：
- patch precision：0.8107；
- patch FROC：0.4919；
- patch AUROC：0.9129；
- slide accuracy：0.9000±0.04；
- slide AUROC：0.9479±0.05；
- slide ECE：0.122±0.04。

作者还比较attention、model uncertainty和data uncertainty作为patch定位信号，报告data uncertainty在precision上较好，model uncertainty在FROC上较好。上述是作者在WSI弱监督分类/定位任务的结果，不是图节点分类或GCL实验。

## 4. 与成员可靠性研究的关系

Bayes-MIL提供了一个重要的概念区分：
- attention \(a_k\)：模型希望从该成员取多少信息，代表贡献/重要性；
- attention不确定性：模型对该贡献分配有多确定；
- 两者并非同一量。高attention可能仍有较高不确定性；低attention也可能是高置信的负成员。

对群体学习方向的价值是：群体成员聚合不必只学习一个确定权重，也可以区分“该成员是否重要”和“模型是否相信这个重要性判断”。

但其限制明确：
- 训练使用bag级真实标签及MIL正负bag逻辑；
- 任务为WSI图像分类/patch定位，不是无监督图节点表示学习；
- 不存在传统节点级InfoNCE中的其他真实节点负样本机制；
- SDPR直接依赖bag标签，不能直接搬到无标签GCL；
- 论文关注patch级解释与不确定性，不等于已经证明不确定性权重会改善节点表示分类。

因此Bayes-MIL是成员贡献与可靠性分离的跨领域成熟参照，不是本项目可直接采用的GCL底座。

## 5. 后续关联：UAMIPL（2026）

*Uncertainty-aware Multi-Instance Partial-Label Learning via Evidential Deep Model*, Gaowen Jie et al., *Neurocomputing* 701 (2026), Article 134578, DOI 10.1016/j.neucom.2026.134578。

正式摘要确认它进一步将不确定性用于instance aggregation：
- global uncertainty：对instance-scoring参数进行Bayesian建模；
- local uncertainty：通过evidential机制估计每个instance的局部不确定性；
- 将可靠性信号用于校准原始attention score，形成uncertainty-aware aggregation coefficients。

这是比Bayes-MIL更直接的“可靠性校准成员贡献权重”描述。但当前只能核正式摘要/引言片段，完整方法公式、监督目标、负样本/成员关系、代码和作者消融未取得。其任务是multi-instance partial-label learning，仍属于弱监督bag学习，不是无监督GCL。

## 6. 独立判断

1. **attention重要性与成员可靠性可以分开建模。** Bayes-MIL通过概率化attention给出完整例子；UAMIPL摘要进一步明确用不确定性校准attention。
2. **不确定性需要说明来源。** Bayes-MIL区分参数后验引起的模型不确定性与实例证据引起的数据不确定性；UAMIPL也区分global Bayesian与local evidential uncertainty。不能只输出一个未说明含义的confidence。
3. **弱监督约束是关键。** Bayes-MIL的SDPR利用bag标签和MIL逻辑；UAMIPL使用partial-label bag任务。把它们的成员可靠性估计搬到无标签GCL时，必须重新说明质量信号从何而来，不能暗中引入类别/标签。
4. **跨领域价值在成员贡献的概率化，而非直接迁移MIL公式。** 对图节点群体，节点可能对某个群体重要、对另一个群体不重要；模型也可能对这份贡献判断不确定。全局节点置信度、群体归属和pair相似度都不能自动代替这种条件化贡献。

本次核查未运行作者代码、未迁移实现、未开展实验。
