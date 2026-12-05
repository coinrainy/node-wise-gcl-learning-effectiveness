# NegAmplify — 数量、困难度覆盖与负样本动态参与
Adnan Ali, Jinlong Li, Huanhuan Chen, Ali Kashif Bashir；Applied Soft Computing 170 (2025), 112672，[DOI](https://doi.org/10.1016/j.asoc.2024.112672)。[arXiv v1](https://arxiv.org/html/2406.15044v1) 2024-06-21。
**证据状态：核心框架已核；作者预印本及固定公开主训练代码静态核查，版本不完全一致。** 2026-11-28 W005-B R2。复用[历史完整参与比较](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/7943c98e6b2883c64dff2f4187be8ca58832d9aa/research/PHASE4_NODE_PARTICIPATION_MECHANISM_COMPARISON_E2NEG_ADNGCL_NEGAMPLIFY_2026-11-26.md) §5，重新读原文§3.1–3.4 Eq14/15 Alg1、§4.1、§5.3 Table4；[固定源码6647e2ad](https://github.com/mhadnanali/NegAmplify/blob/6647e2adc7a6a62bcc858c11d418ce9ae3b970ff/NegAmplify.py) blob 0b5ff2f982abf1b55d96b629e05f8bf10190a47f。本轮未运行，未核正式出版全文与全部实验配置是否一致。

## 学习问题与思想
负样本学习不只依赖最难负或精确真假判断；过度集中某一种困难程度可能损害表示，负数量与身份也会影响训练。作者用同一对比任务同时覆盖不同困难度，并在训练变化趋缓时逐步增加负样本比例；保留节点自身的学习，而非只选少数anchor。作者有关过拟合的解释是研究动机，不能由分类表直接证明因果。

## 论文完整框架
原属性图A/X→两次随机edge dropping/feature masking→共享GCN→MLP投影→每个节点跨视图同ID正样本；其余实际同/跨视图表示为候选负。对每个anchor按相似度排序，低25%、中50%、高25%为E/M/H（不是语义类别）。CSS从各池用相同kappa采样，初始10%，组成当前实际负集合；跨epoch采样身份变化与全局数量增加均参与。论文Eq14为标准分母（身份正exp+实际同视图负exp+实际跨视图负exp），温度点积，两方向节点对比更新共享网络。根据全局loss历史窗口是否明显下降，决定保持或每次增加采样比例，设最大比例。Eq15/Alg1中不等式/initial记号与自然语言有疑点，不以文本修订当作者实现。所有节点仍各自承担anchor/正key，并参与全图GNN聚合；抽取的是某anchor的负key，非全局节点丢弃。最终原图未投影编码器表示作L2正则logistic regression，1:1:8划分，Micro-F1。未用真实类别数建难度池。

## 多难度池与对比损失的关系（2026-11-28补充）

论文Eq.14把从Easy、Medium、Hard池选出的负样本共同放入同一个对比损失分母；同视图与跨视图负项也在该分母中相加。E/M/H是候选负样本的难度分组，不是三个独立对比任务，也没有证据表明论文为三个池分别定义独立InfoNCE损失或不同的组权重。CSS改变的是进入同一个分母的负样本身份和数量。

因此，池间样本数量相同不代表其对损失的梯度贡献相同；实际贡献仍由各anchor–negative相似度、共同分母归一化和温度决定。该结论依据论文Eq.14，不应被固定公开代码的实现差异覆盖或混同。

## 实际固定代码（新复核）
- GConv两层128 ReLU，Encoder返回原图z及双增强z1/z2，ELU两层project训练h1/h2；Adam联合更新。train忽略实例化的DualBranchContrast，实际使用getMasks(h1,h2)及逆向，只有跨视图余弦矩阵。每行包含对角后argsort；不是论文的同/跨视图候选全库。
- easy选择排序头部、hard尾部、middle选择sorted_indices[:, num_middle:num_middle+num_middle]，不是固定25%–75%中间池。初始easy/hard/middle分别占全行.025/.025/.05；没有在每个完整分层池中随机sample，固定分数时选择完全由排序决定。不同epoch的表示和增强才可能改变身份。随比例增大区间可能重叠，M=三个mask相加也可能>1；不能把M默认布尔集合。num_hard=0的负零切片还可能选全行，属于小样本/比例边界，未运行。
- getMasks返回P=I、N=M-P；compute用P+N=M乘exp。若对角不在M，损失分子仍用对角logit但分母无正项；若组重叠会重复权重。不可直接作为标准InfoNCE代码。该静态代数观察不等于已观测到实际训练失败。
- 每20 epoch（满足len>=50）比较两个10轮窗口loss sum，若latest+.1<previous则保持；否则总比例低于.5时E/H各+.01、M+.02（每次合计+4pp），可能越过上限。这与论文各池kappa+1pp的日程不同。
- test调用原图z及LREvaluator，get_split 10/10/80；每50轮调用并跨epoch取最高test Micro/Macro-F1，十次循环还重置相同torch/random seed。不能把脚本结果当严格测试隔离或十独立encoder种子。LREvaluator内部冻结细节未重审，论文明确先预训练后线性评价；不得推断正式表一定来自此版本。

## 作者证据（arXiv v1 Table4，Micro-F1%）
| 起步或采样方式 | Cora | CiteSeer | Photo |
|---|---:|---:|---:|
| Easy | 86.80 | 73.74 | 94.09 |
| Medium | 86.47 | 73.08 | 94.12 |
| Hard | 84.37 | 31.11 | 95.20 |
| 全池随机r | 87.53 | 74.56 | 94.09 |
| 综合CSS c | 87.43 | 75.92 | 93.73 |

作者描述为不同池起步的方案，不理解为恒定只用该难度（具体后续切换需代码）。混合覆盖在部分图有优势、非所有图最优；CiteSeer hard低、Photo hard高。作者没有提供足以排除配方/采样数量轨迹差异的全部证据，不直接归因于假负消除。与AdNGCL v2统一协议重新比较的数值不能混用。

## 可发展资产
难度覆盖与PNS负间互补性、AdNGCL跨时身份刷新是不同学习行为。若在完整成熟GCL中固定实际预算，同一anchor对不同难度层负样本可有互补作用，但分层数量相等/按比例并不意味着梯度贡献均衡，softmax仍偏重高指数分数。全局loss会因增加负数机械增大，因此训练信号与数量混杂；AdNGCL v2用按组平均指数竞争响应弱化计数影响。后续可研究不同难度对象的实际任务职责及阶段参与方式，不默认更多采样或新分数是贡献。比较同预算随机、固定难度覆盖、同数量轨迹不同身份、相同身份不同任务；不恢复W001失败的质量硬top或复杂覆盖。

## B10-F3 作者对“假负是否必须消除”的明确立场（2026-11-28）
补读[2025正式出版摘要及引言/方法](https://www.sciencedirect.com/science/article/abs/pii/S1568494624014467)（Applied Soft Computing 170, 112672）和作者v1预印本。作者明确提出：假负不一定总是需要解决，过度聚焦假负检测可能计算昂贵且相似度不能保证真实语义；只训练“真实负”也可能使表示偏向已知正例、损害未见数据鲁棒性。作者主张负样本的quality、quantity、variety共同重要，三池easy/medium/hard的覆盖可比单一hard更泛化。该论点是作者研究立场与动机，不等于已用严格受控实验证明假负能普遍促进泛化。
这使NegAmplify成为本专项的重要反例/平衡证据：ProGCL、PHASES、GRAPE等研究如何减少有害排斥，而NegAmplify提醒不要把所有高相似/疑似假负都视为必须消除的噪声。需在同一完整节点GCL目标中区分假负误排斥与对潜在语义邻近节点保持区分能力；作者报告不同难度池结果并非所有数据集Hard最优。其代码与论文CSS池边界/损失差异仍按上文静态核查，不把作者观点当成项目结论。

