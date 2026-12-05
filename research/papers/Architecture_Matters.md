# Architecture Matters: Uncovering Implicit Mechanisms in Graph Contrastive Learning
Guo et al., NeurIPS 2023. [正式论文](https://proceedings.neurips.cc/paper_files/paper/2023/file/5acf5a0ee5c17d372bfe7fdaeffd6e33-Paper-Conference.pdf)；[作者代码](https://github.com/PKU-ML/ArchitectureMattersGCL/tree/612131e60d442f20437c8318c49f5e1a12d8858b)。F-R15 复核；历史 C1-111 及 [既有报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/integrated-review/research/PHASE4_EXPERIMENT_LITERATURE_CROSS_INTEGRATION_2026-11-26.md) 已有核心认识。此次完成正式原文、作者 GRACE 训练/目标/评价/运行配置静态核查，未运行复现。

## 完整学习框架及任务分工
GRACE 路径：同一原图分别删边/遮蔽属性、共享 GCN 或 MLP 生成 H，经共享 MLP 投影得到 Z，双向身份对比。令 D_i=同侧所有指数余弦和减去自身项+跨侧所有指数余弦和。实际代码 info=-s(i,i')/τ+log D_i；uniform=log D_i；align=-s(i,i')/τ。uniform 去掉显式正向分子吸引项，却仍保留跨视图同身份候选在分母，并非分母只剩严格异身份；align 去掉真实负竞争，不是项目合规方案。保持其他机制时可辨析正向学习、负向竞争及编码器作用，不能把目标拆解直接当作新的类别监督。
作者用 GCN 的邻域传播解释隐式对齐，与无图结构的 MLP 做比较。论文定理有特定归一邻接、线性传播及对齐定义条件，不推出任意深层非线性网络或真实类别的普遍保证。CN 归一化另有隐式跨节点相互作用，不等于所有负向作用消失，不恢复项目排除的几何或无负方向。

## 作者实验（准确率 %，不同设置不可跨论文排名）
Table 2 GRACE Cora/CiteSeer/PubMed/Photo/Computers：无训练69.12/60.60/80.65/68.37/57.02；完整84.67/73.47/85.80/91.42/89.01；NO Pos 82.65/73.50/85.28/91.32/84.40；NO Neg 29.85/20.42/39.63/25.10/36.84。GCA、ProGCL也有类似但不同程度结果（ProGCL Cora完整85.42、NO Pos86.76）。Table 4 MLP同五图：完整67.72/65.51/83.29/87.92/80.89，NO Pos56.10/49.82/81.32/65.25/61.37，NO Neg51.69/50.36/79.00/61.33/55.07。GCN NO Pos并非全数据无损（Computers下降4.61点）。不能从这些结果推出普遍应该去掉正样本。

## 实现边界
[model.py](https://github.com/PKU-ML/ArchitectureMattersGCL/blob/612131e60d442f20437c8318c49f5e1a12d8858b/GCL/GRACE/model.py)、[train.py](https://github.com/PKU-ML/ArchitectureMattersGCL/blob/612131e60d442f20437c8318c49f5e1a12d8858b/GCL/GRACE/train.py)、[run_grace.sh](https://github.com/PKU-ML/ArchitectureMattersGCL/blob/612131e60d442f20437c8318c49f5e1a12d8858b/GCL/GRACE/run_grace.sh)。实际固定 epoch，原图 H 冻结，5次 probe 随机10/10/80，LREvaluator按验证F1选头；不能用probe次数代替encoder seeds。Cora完整/NO Pos公开脚本边drop分别0/.1和1/0，τ=.8/1；CiteSeer也有不同配置，故不是固定其余条件的单变量因果消融。Model构造时传入真实num_classes创建class_head，实际预训练forward/loss未使用它，但真实类数参与初始化，严格项目实现仍需移除，不声称整个源实现已合规。其他插件/评估入口未全面重审。

## 关联认识
C1：区分显式目标、编码器隐式学习、真实节点的负竞争；C2：辅助任务的收益须相对于完整框架已有能力判断。关联 H/Z、LCN、MERIT、Contrast-Reg、POT，不能仅因多一个损失就认为多一种能力。历史 Kernel DU 研究不因此恢复。后续追查相关基础目标文献及论文引用中的 SCE 等真实入口，不凭缩写判定机制。
