# CL-GCL：社区锚点与成员联合学习

## 身份、证据状态
Jianqing Liang, Xinkai Wei, Zhiqiang Li. **CL-GCL**, ICML 2026, PMLR 306:73611–73630。[正式题录与摘要](https://proceedings.mlr.press/v306/liang26y.html)。[公开同名实现](https://github.com/a-hou/CL-GCL/tree/4d5ccef54613259038e010d031a4e8fa6ec51ba6)。R10 核实正式发表摘要；PMLR raw PDF 的内容类型不支持，OpenReview 页面验证未通过，未获完整论文、公式或数值表。核查题名对应的公开仓库核心路径；未从正式论文独立确认该仓库为作者最终官方版本，以下机制是该公开实现的事实，不以此反推所有论文实现或作者实验。未运行。

## 公开实现的端到端机制
[train.py](https://github.com/a-hou/CL-GCL/blob/4d5ccef54613259038e010d031a4e8fa6ec51ba6/train.py)、[model.py](https://github.com/a-hou/CL-GCL/blob/4d5ccef54613259038e010d031a4e8fa6ec51ba6/model.py)、[loss.py](https://github.com/a-hou/CL-GCL/blob/4d5ccef54613259038e010d031a4e8fa6ec51ba6/loss.py)、[weight.py](https://github.com/a-hou/CL-GCL/blob/4d5ccef54613259038e010d031a4e8fa6ec51ba6/weight.py)、[utils.py](https://github.com/a-hou/CL-GCL/blob/4d5ccef54613259038e010d031a4e8fa6ec51ba6/utils.py)。
- 原始 X/A，METIS 固定分区默认300，去重 partptr。社区节点属性为成员原始属性均值；任意原边连接两个社区即建立粗图边，二值对称；转 edge_index 时去除粗图自环（GCNConv 默认再加自环）。
- 同一个 CombinedModel：2层 GCNConv + PReLU，中间 dropout，分别处理原节点图和粗图。self.fc 初始化但未使用，无独立投影器。两端向量均可微。每轮生成原图节点向量 z_i、社区向量 c_g，用社区为 anchor 学习所属多个节点的正关系、其他社区的负关系，非节点身份 InfoNCE。
- 成员权重预处理：每个 x_i 对所属原始社区均值 μ_g 求一维 ridge 系数 w=μ_g^T x_i/(||μ_g||²+ε)，ReLU后 squeeze，若 w>0 则 w/w.sum()=1，否则设1。因此正常有限值下所有成员权重均为1，而非区分成员贡献的自适应权重。权重矩阵 N×C，仅所属社区位置1，其他0。该事实只针对固定公开代码，不能断言论文全部实验同样。
- loss normalize(z)、normalize(c) 后，membership mask 乘相似度再 exp，随后权重矩阵将非成员置零。P_g=Σ_{i∈g} exp(cos(c_g,z_i)/τ)+ε；N_g=(1/(C−1))Σ_{h≠g} exp(cos(c_g,c_h)/τ)+ε。目标为社区均值 −log(P_g/(P_g+N_g))。ε默认10，不是微小稳定常数；正项求和没有除成员数，在固定成员相似度时大社区正质量更大。负项是其他社区表示，非真实节点实例负池。共同损失通过共享编码器及节点/群体两路更新。
- 最终原图 GCN 向量 eval/no_grad/detach，20次随机划分 LogisticRegression，20/class 以验证选 C 后报告 test。第1 epoch和每20 epoch反复评价，未见有效 best_loss 保存或自动 test-max 筛选；不能认证测试隔离。真实标签/类数用于下游构造划分，未见进入训练目标，cluster默认固定数；论文实际选参未知。

## 对本项目的适配与研究价值
作者数值结果/消融、正式理论和精确实现对应关系均未核实，不填猜测数据。这里的真实关系是“社区锚点与多个成员的共同学习、社区之间竞争”；与 DKGCCL 的节点 anchor 双核组合不同；与 DCMSL 的传统实例负+群体对比并行不同；与 TriCL 独立成员目标不同。其学习对象组织可借鉴，但当前公开训练缺传统节点级负样本。保留成员作用、群体学习的启发及实现风险；不把权重退化修复当新贡献，不由本篇自动转向图压缩或复杂传播方向。
