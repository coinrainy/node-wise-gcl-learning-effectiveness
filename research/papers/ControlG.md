# ControlG — Feedback Control for Multi-Objective Graph Self-Supervision

## 身份及证据
Karish Grover, Theodore Vasiloudis, Han Xie, Sixing Lu, Xiang Song, Christos Faloutsos. ICML 2026, PMLR306:36834–36867。[正式题录](https://proceedings.mlr.press/v306/grover26a.html)，[公开作者稿](https://arxiv.org/pdf/2602.05036)。F-R14补旧C1-026。正式PDF raw链接返回unsupported content-type，作者稿34页全文可读，核§4 Eq2–11、Alg1/2、§5 Table1/2及App.D.1/D.3，截图4/5/6/24。**作者稿完整核心及作者消融已核；正式最终全文逐项一致性、源码未核。** 非本项目直接合规GCL：任务池包含预测与重建、无普通真实节点身份负对比。保留为训练任务组织的成熟邻近方式，不默认控制理论或历史梯度研究路线。

## 完整训练组织
共享GCN或GAT encoder，五个固定预训练任务（App.D.1 Eq13–19）：
1. 链接存在BCE，真边/采样非边；
2. 属性遮蔽恢复（默认mask fraction .5）；
3. 两增强的节点—局部子图汇总InfoNCE，其他节点的子图汇总为负候选，不是普通真实节点identity负；
4. 两视图经投影的相关矩阵去冗余（Barlow式对角1、非对角平方）；
5. 固定METIS分区ID的CE，默认20分区（非真实类数）。
下游用原图共享encoder的冻结节点表示logistic regression，验证选择weight decay，作者5个pretrain seeds；聚类评价用真类数而非此分区预训练。任务级资源分配不是节点级课程、不是每个任务不同编码器。每个epoch将batch步骤分成blocks；每block只更新选中的一个目标（及相应任务头），连续多个优化器步骤，不在同一更新内混合loss/投影梯度。全部目标通过共享参数产生相互影响。实际任务头optimizer状态、采样/训练图感知开销、源码未得，不能证执行与作者稿每处一致。

## 实际学习依据、计划和执行
- SENSE 每u个block在全图测量每项L_k；对节点表示梯度矩阵H_k做 normalized Laplacian Rayleigh quotient tr(H^T L H)/(||H||²+eps)，度量梯度在图上的变化频率；另对共享参数梯度单位化，MGDA仅测量权而非用于更新，按负余弦与MGDA权得到冲突量Conf_k。稳健跨任务归一及EMA得到有界D_k；EMA及固定尺度形成normalized loss。谱需求作为难度代理基于作者低通表示更新假设，不是逐节点进展、真实类别或一般GNN必然训练困难的证明。
- PLAN 根据当前损失向量与参考点r_k的log-hypervolume边际敏感度w_k=1/(r_k-Ltilde_k+eps)计算任务优先级；以1+gamma D_k作分母调节优先级再归一成当epoch的目标block份额f_k。注意高难度按该因子受到**抑制**，不是默认给困难任务更多时间；高loss离参考点距离会改变优先级，参考点单调保护更新使不同epoch的HV不能直接比较。最终计划是目标时间比例而非loss系数。
- CONTROL 第m个block之前的差额e_k=m f_k - N_k(m-1)，以该差额、累计差额及差额变化构成PID logits，softmax温度和epsilon均匀探索选择实际任务k，执行B_block步并计数；epoch重置计数和控制状态，按Alg1/2更新。控制量是任务执行次数，不直接用下游精度反馈。epsilon提供非零任务概率但不保证每个有限epoch都出现；分时执行不消除跨block的梯度干扰/遗忘，只避免同一步混合。固定参数且独立随机选任务时单步期望梯度可对应loss加权；有限步参数更新、动量和有状态调度的轨迹未必相等。不把调度简单等价于动态损失权，也不无条件认为分时优于联合。

## 作者实证（作者稿Table1/2，accuracy%，5 seeds，±95% CI）
| 方法 | Cora | CiteSeer | PubMed | Co-CS |
|---|---:|---:|---:|---:|
| Uniform混合 |77.14|58.68|82.38|93.97|
| CAGrad |80.40|62.66|82.84|94.31|
| Random分时 |79.06|58.10|80.56|93.39|
| Round-Robin分时 |78.52|59.90|80.78|94.11|
| ControlG |81.92|66.48|84.24|96.14|
Table2：去planner（uniform f）78.52/62.86/80.86/94.56；去controller（按f独立随机）80.28/64.96/82.96/95.52；去谱需求80.14/64.72/82.68/95.42；去干扰80.86/65.34/83.42/95.78；去两state信号77.86/61.92/79.94/94.18。作者同step预算及backbone family、验证选probe，完整方法在这几图有增益，但WikiCS Uniform80.48>ControlG80.45，Squirrel GRACE54.06>53.18，非全图最好。GRACE作者Cora68.88较许多其他研究低，不能将绝对提升外推。相同step预算不等于同总计算或累计任务曝光；App.Table9 Cora Random8.08ms/RoundRobin8.66/ControlG24.03/Uniform32.24每step，不能笼统声称分时节约全部资源。未获得代码/正式版实验一致性，不称复现。
## 关联认识与边界
与F-R4 CurGL节点任务转换、gCooL预定课程、F-R5温度日程和MERIT联合任务不同，ControlG的实际创新位置是共享编码器上任务级时间资源分配。其作者消融同时提供简单随机、轮换、去反馈比较，比只展示控制器loss曲线更有价值。任务池并非本项目GCL合规框架，真实节点identity负不在原五项中，且预测重建属于不做的核心任务。仅借鉴真实学习任务时间组织这一成熟思想，不能从作者数据声称GCL专用分时方案有效，不恢复历史梯度候选或预设复杂控制器。