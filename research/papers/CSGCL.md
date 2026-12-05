# CSGCL — 社区强度组织图观察与节点竞争
IJCAI 2023，arXiv:2305.04658。状态：原文机制/消融沿用历史核查，固定公开训练、损失和评价代码已核；本轮PDF直开失败。2026-11-28整理。
来源：[论文](https://www.ijcai.org/proceedings/2023/0229)、[固定代码23a0236c](https://github.com/HanChen-HUST/CSGCL/tree/23a0236c37d7038505125303ec79e4d0ddc697ad)、[E-R1 §2.3](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/490b7a23ce5b8d7c249db54214ee350e0c05ae48/research/W005_E_R1_NODE_GROUP_COLEARNING_2026-11-28.md)。

## 研究思想
不同社区的结构强度反映不同可靠结构模式，可参与图观察构造与节点对比。社区在这里是固定先验，不是另一个群体学习对象。

## 端到端框架与实际作用
原图转无向图，默认Leiden获取社区，强度为各社区模块度贡献（组内边占比减总度占比平方）。CED以组内/组间强度构造边保留概率；CAV由节点强度汇总属性列重要性。两增强共享GCN、ELU两层投影、双向节点InfoNCE，原图未投影编码器读出。Team-up warmup后增加gamma，把gamma(c_i+c_j)加到全部有效候选logit（再除温度）。固定anchor i的公共项gamma*c_i/tau在分子分母抵消，实际候选按exp(gamma*c_j/tau)加权，同一节点跨视图正样本对也会受到候选权重影响。不是同组互吸、anchor直接loss加权或独立社区对比；所有真实异节点竞争仍在，训练不更新社区。batched路径按行分块，候选仍全图。

## 任务与实现边界
Leiden无需真类数；固定社区→输入和竞争条件。代码gamma=min(max(0,(epoch-t0)/100),gamma_max)，只有编码器和投影优化。冻结线性eval有val时按严格val提升记录（无val时取test最大），train每100轮报告test；rand split实际重生成，encoder超参/checkpoint选择协议不能完全认证。后续按项目测试隔离，不因每轮报告就断言作者选了测试。

## 作者证据与发展
历史Table5 Photo普通增强+InfoNCE92.52，仅CAV/CED+InfoNCE93.26，完整93.32；Computers88.29/90.12/90.17，后两者p=.278。作者主要收益来自增强，Team-up独立增量有限；不把总增益归于负竞争，也不排除先验在其他框架的价值。可继承固定结构先验及候选竞争机制，与gCooL独立群体目标、HomoGCL在线反馈比较；若发展B负样本权，应明确候选全局偏置及简单控制，不重复W001全局密度旧变体。