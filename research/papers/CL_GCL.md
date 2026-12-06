# CL-GCL：社区锚点与成员联合学习

## 论文与证据状态
Jianqing Liang, Xinkai Wei, Zhiqiang Li. **CL-GCL**, ICML 2026, PMLR 306:73611–73630。[正式题录与摘要](https://proceedings.mlr.press/v306/liang26y.html)。[公开同名实现](https://github.com/a-hou/CL-GCL/tree/4d5ccef54613259038e010d031a4e8fa6ec51ba6)。补充核实正式发表摘要；PMLR raw PDF 的内容类型不支持，OpenReview 页面验证未通过，未获完整论文、公式或数值表。核查题名对应的公开仓库核心路径；未从正式论文独立确认该仓库为作者最终官方版本，以下机制是该公开实现的事实，不以此反推所有论文实现或作者实验。未运行。

## 公开实现的端到端机制
[train.py](https://github.com/a-hou/CL-GCL/blob/4d5ccef54613259038e010d031a4e8fa6ec51ba6/train.py)、[model.py](https://github.com/a-hou/CL-GCL/blob/4d5ccef54613259038e010d031a4e8fa6ec51ba6/model.py)、[loss.py](https://github.com/a-hou/CL-GCL/blob/4d5ccef54613259038e010d031a4e8fa6ec51ba6/loss.py)、[weight.py](https://github.com/a-hou/CL-GCL/blob/4d5ccef54613259038e010d031a4e8fa6ec51ba6/weight.py)、[utils.py](https://github.com/a-hou/CL-GCL/blob/4d5ccef54613259038e010d031a4e8fa6ec51ba6/utils.py)。
- 原始 X/A，METIS 固定分区默认300，去重 partptr。社区节点属性为成员原始属性均值；任意原边连接两个社区即建立粗图边，二值对称；转 edge_index 时去除粗图自环（GCNConv 默认再加自环）。
- 同一个 CombinedModel：2层 GCNConv + PReLU，中间 dropout，分别处理原节点图和粗图。self.fc 初始化但未使用，无独立投影器。两端向量均可微。每轮生成原图节点向量 z_i、社区向量 c_g，用社区为 anchor 学习所属多个节点的正关系、其他社区的负关系，非节点实例InfoNCE。
- 成员权重预处理：每个 x_i 对所属原始社区均值 μ_g 求一维 ridge 系数 w=μ_g^T x_i/(||μ_g||²+ε)，ReLU后 squeeze，若 w>0 则 w/w.sum()=1，否则设1。因此正常有限值下所有成员权重均为1，而非区分成员贡献的自适应权重。权重矩阵 N×C，仅所属社区位置1，其他0。该事实只针对固定公开代码，不能断言论文全部实验同样。
- loss normalize(z)、normalize(c) 后，membership mask 乘相似度再 exp，随后权重矩阵将非成员置零。P_g=Σ_{i∈g} exp(cos(c_g,z_i)/τ)+ε；N_g=(1/(C−1))Σ_{h≠g} exp(cos(c_g,c_h)/τ)+ε。目标为社区均值 −log(P_g/(P_g+N_g))。ε默认10，不是微小稳定常数；正项求和没有除成员数，在固定成员相似度时大社区正质量更大。负项是其他社区表示，非真实节点实例负池。共同损失通过共享编码器及节点/群体两路更新。
- 最终原图 GCN 向量 eval/no_grad/detach，20次随机划分 LogisticRegression，20/class 以验证选 C 后报告 test。第1 epoch和每20 epoch反复评价，未见有效 best_loss 保存或自动 test-max 筛选；不能认证测试隔离。真实标签/类数用于下游构造划分，未见进入训练目标，cluster默认固定数；论文实际选参未知。

## 对本项目的适配与研究价值
作者数值结果/消融、正式理论和精确实现对应关系均未核实，不填猜测数据。这里的真实关系是“社区锚点与多个成员的共同学习、社区之间竞争”；与 DKGCCL 的节点 anchor 双核组合不同；与 DCMSL 的传统实例负+群体对比并行不同；与 TriCL 独立成员目标不同。其学习对象组织可借鉴，但当前公开训练缺传统节点级负样本。保留成员作用、群体学习的启发及实现风险；不把权重退化修复当新贡献，不由本篇自动转向图压缩或复杂传播方向。


## 2026-12-07 补充：正式摘要中的理论主张

通过ICML 2026正式PMLR页面再次核对，作者摘要明确声称：CL-GCL在温和条件下近似节点级对比损失，并以图粗化保留社区结构语义、流形学习捕获局部几何关系，目标之一是消除负样本采样偏差。正式页面：[PMLR论文页面](https://proceedings.mlr.press/v306/liang26y.html)。

**证据边界：** 本次只核实正式摘要，未取得可逐式检查的论文全文，因此不能推断其近似的是哪一种节点级损失、误差项如何定义、条件是否适用于一般同配属性图，也不能据此断言公开代码中的社区锚点损失与理论推导完全一致。公开代码仍按前文静态核查单独记录。

**对当前方法发展的影响：** 若在CL-GCL式群体锚点—成员集合目标上再增加节点级身份对比，必须先确认作者的理论近似已经保留了哪些节点区分信息。新增节点任务不能仅以“补充细粒度信息”为理由；需要证明它提供了群体目标没有覆盖、且对冻结节点分类有用的独立约束。


## 2026-12-07 补充：与 IGCL-CS 理论结果严格区分

本次再次检查 CL-GCL 正式 PMLR 摘要和仓库中 [IGCL-CS](IGCL_CS.md) 的正式论文记录，明确两者必须分开：

- **CL-GCL（ICML 2026）**：正式摘要确实声称其方法在温和条件下近似 node-level contrastive loss；但当前未取得可逐式核查的 CL-GCL 全文，因此具体定理、假设、被近似的节点级目标和误差界仍未知。
- **IGCL-CS（UAI 2025）**：其正式论文 Theorem 2 有可核查的显式误差界：
  \[
  \|L_{gc}-L_P\|
  \leq L\|\hat A^k-P\hat P^T\|\|X\|\|W_m\|.
  \]
  该结论基于其论文定义的社区粗化与图同配假设，证明细节见 [IGCL-CS 原文及项目核查记录](IGCL_CS.md)。这一定理**属于 IGCL-CS，不属于 CL-GCL**。

二者摘要/论文均涉及社区级目标近似节点级对比的表述，但不能把 IGCL-CS 的具体公式、误差界或假设移植给 CL-GCL。当前方法评估时，CL-GCL只能作为“作者提出近似主张、细节待核”的证据；IGCL-CS才是已有明确误差界的理论先例。

**对方法发展的影响：** 当前群体—节点分层目标不能仅凭“群体任务与节点任务不同”就认定互补。需要先明确每个任务实际比较的对象，再判断它是否提供了另一项任务没有覆盖的节点区分信号。IGCL-CS 的界还提示：群体粗化能否近似节点级目标，取决于图传播算子与群体粗化算子的接近程度，不能将该结论无条件推广到任意社区划分或任意属性图。
