# NDSCL — Node classification in complex networks based on multi-view debiased contrastive learning

Zhe Li et al., Complex & Intelligent Systems 10, 5683–5701 (2024). [正式全文](https://link.springer.com/article/10.1007/s40747-024-01441-z)。**历史索引C1-179已有摘要记录；本轮补核正式全文方法，属于半监督节点分类，不能作为本项目合规预训练方法。**

## 完整学习框架
两视图通过原图及图扩散增强生成，GNN+projection提取节点表示。分类器用少量真实标注节点监督训练，并为无标签节点产生伪标签；同伪标签节点不构成负样本，不同伪标签节点作为负样本。每轮只抽样部分节点参加对比以控制成本。作者还用强/弱扰动分支修正伪标签分布偏差，避免伪类别长尾和确认偏差。总目标同时包含有标签节点分类CE、抽样节点对比损失和自适应margin损失。伪标签类别数C与真实类别体系相连，分类器及CE显式使用真实训练标签。

## 任务边界与关联
其核心负样本选择机制依赖半监督分类器和真实标签训练，不能与ProGCL、AUGCL、FD4GCL、Probing Negative Sampling等无标签关系估计方法混为一谈。它是2024年直接节点级“伪标签选择负+类别分布去偏”路线的重要文献，但不符合本项目硬约束。无须再对其进行公式变体设计。
