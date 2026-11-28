# RGRL — Relational Self-Supervised Learning on Graphs
Lee, Hyun, Lee, Park. CIKM 2022, DOI 10.1145/3511808.3557428. [正式作者稿 v2](https://arxiv.org/pdf/2208.10493), [官方代码](https://github.com/Namkyeong/RGRL/tree/fdff426213dabf6ff8fb77ee5931f8d2f7948f15)。状态：完整机制已核（同配单图原文§4–6，图3、6–9与表3/4，核心训练、评价、参数脚本静态检查）；未运行，不审计所有异构/大图路径。2026-11-28 F-R2。

## 1. 学习目的与来源
以BYOL/BGRL式在线/动量目标网络为基础，保留标准图扰动、在线预测头、EMA目标更新；将点对点同节点匹配替换为对真实参考节点的相似性分布一致性。全局学习保留广泛的相对区别，局部学习保留近邻细粒度关系。作者§5有意放弃硬二元正/负身份判断；不是在GRACE上简单增加一个关系损失。

## 2. 端到端方法
同一A,X经随机边删除/属性遮蔽得到两视图。在线GCN f_theta得到H，预测头g得到Z；目标GCN f_xi得到H^t。对query i和参考集S，目标概率 q_j=softmax_j(cos(h_i^t,h_j^t)/tau_t)，在线 p_j=softmax_j(cos(z_i,h_j^t)/tau_s)。参考节点全部来自另一视图的目标网络，目标分布自身也由该视图产生。原文Eq3印为 KL(p||q)；实际代码计算KL(q||p)，见§3。没有独立同节点身份CE。全局参考按 w_j=alpha^log(deg(j)+1)+beta 归一化后采样；alpha在(0,1)使低度节点获更高采样质量。局部参考由原图PPR型扩散预先选top-K，非训练中按相似度挖掘。全局、局部各自归一化，各有师生温度。L=L_global+lambda L_local，实际双方向，AdamW更新在线GCN/预测头，EMA更新目标GCN。推理原图，冻结在线预测头前GCN表示。无真实标签/类别数进入该预训练目标；标签用于作者动机分析与下游探针。
具体例：A对参考B/C/D的目标权重0.6/0.3/0.1，则在线分布偏高的项被压低、偏低的项被提高。即使D不是A，自身仍可能得到正的目标质量；所以这些是真实关系参照而非固定身份负。对相同一组参考，前向KL对在线logit梯度为p_j-q_j；低温尖锐q更强调少量高分参照，平滑q允许局部多个相似对象保持较接近的关系。此例非测量值。

## 3. 实际同配图代码及边界
固定提交 fdff426213dabf6ff8fb77ee5931f8d2f7948f15：
- [models/RGRL.py](https://github.com/Namkyeong/RGRL/blob/fdff426213dabf6ff8fb77ee5931f8d2f7948f15/models/RGRL.py)：两个GCN-BN-PReLU层（Encoder在embedder.py），student predictor两Linear及PReLU，teacher深拷贝且requires_grad=False，归一化后真实矩阵乘法。两方向共享同一批每次forward无放回采样的全局参考索引（而非每query独立抽），未显式排除自己；实际inverse-degree权加beta后截断到1再归一化。局部用缓存或PyG GDC topk索引，未全面核GDC版本默认值/索引形状，筛去零度query的局部项。两个方向的全局KL相加、local KL相加再加权；无传统身份loss。
- [utils.py](https://github.com/Namkyeong/RGRL/blob/fdff426213dabf6ff8fb77ee5931f8d2f7948f15/utils.py) KLD用F.kl_div(log_softmax(student), softmax(teacher), reduction='batchmean')，实际KL(teacher||student)，不同于原文Eq3符号顺序。EMA固定beta默认0.99，代码只平滑参数（非BN缓冲）；不把目标端BN状态说成纯EMA。
- [argument.py](https://github.com/Namkyeong/RGRL/blob/fdff426213dabf6ff8fb77ee5931f8d2f7948f15/argument.py)、[run_RGRL.sh](https://github.com/Namkyeong/RGRL/blob/fdff426213dabf6ff8fb77ee5931f8d2f7948f15/sh/run_RGRL.sh)：在线两个温度默认0.1，Computers/Photo全局目标0.01、局部目标1.0，局部top4，global 512；Cora global128/local2，400epoch；CiteSeer global128/local2，50epoch、局部目标0.1。不是所有图都采用同样平滑局部温度。
- [embedder.py](https://github.com/Namkyeong/RGRL/blob/fdff426213dabf6ff8fb77ee5931f8d2f7948f15/embedder.py)：infer_embeddings原图student1.detach；每次20个mask线性分类器、100步，严格大于best_dev_acc才保存对应test，打印test；实际trainer在循环前train()一次，infer_embeddings调用train(False)，周期评价后未见恢复train()，因此按静态路径后续BN可能在eval模式更新参数/使用运行统计，与预期训练模式不同；未执行验证。作者脚本固定seed0，20个probe不是20次独立encoder。不能断言论文表一定由该提交生成。
- 任务适配：无真实标签/类数的核心目标、冻结分类成立；真实节点归一化竞争存在，但没有传统实例负项，源完整目标不满足本项目保留传统负的要求。预测头用于关系分布匹配而非标签预测；仅继承不同关系学习职责，不能默认将预测式目标作为新研究核心。

## 4. 作者实验及项目实验（分开解释）
原文Table3/4作者ACC%：RGRL vs BGRL WikiCS80.29/79.60、Computers89.70/89.23、Photo93.43/93.06、Cora83.98/82.82、CiteSeer71.29/69.06、PubMed85.33/86.16。并非所有图对每基线都提升。§6.3 Fig6 Computers/Photo局部only明显低于global only，完整两者最好；Fig7低度节点采样有正线索；§6.4全局更尖目标/局部更平目标在这两图有依据，非通用温度定律。分类1:1:8或公开划分，验证选择；不跨论文直接排名。
Suitable固定[历史完整RGRL教师输入对照](https://github.com/coinrainy/Suitable/blob/2c519a1f04bc9b41e054fa1d569b95c4fd30f2c8/runs/rgrl_teacher_input/comparison.json)本轮重读原JSON：native→clean_teacher Cora83.5655→81.0839(-2.4815pp)、CiteSeer70.3680→69.3729(-0.9951pp)。教师global view JS均值从0.35585/0.30453分别降至约3.5e-10/3.7e-10，末期global/local KL也下降，但分类下降。记录显示同学生增强、参考抽样、初始化/终态RNG、教师BN调用数和非输入profile；固定作者最后epoch、118协议、单encoder seed0每臂十probe，4新GCN，test-guided开发，不是作者评价复现，未重放。不把更易匹配/更稳定教师当更优节点表示；反例约束具体clean teacher干预，不否定训练过程研究或关系学习。

## 5. 可发展资产（独立判断）
真正有用的是在不同参照范围设不同的学习目的、学习同一表示的全局区别和局部关系，而不是默认在普通身份任务外再叠两个KL。RGRL的局部/全局目标同一online表征但参考集不同，且各自归一化；与RELGCL固定结构集合的相对比较不同，参照分数由当前EMA学习状态决定。可发展真实节点身份竞争内部的任务组织，保留真实传统负及明确最终读出；历史W001局部难负集中、clean teacher反例、H/Z职责差异需要同时考虑。不把关系一致性本身当创新，也不默认教师越稳定越好。尚未验证此类发展。关联报告见[F-R2](../W005_F_R2_RELATION_COMPARISON_TASKS_2026-11-28.md)。