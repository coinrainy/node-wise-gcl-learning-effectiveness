# Experiments

本目录是实际实验资产与协议的入口。部分代码和原始结果位于独立实验分支或 Suitable 固定快照；未合并到当前分支，不代表没有开展实验。当前实验投入与停止状态以 [STATE](../research/STATE.md) 为准。

## 已有实验资产

| 资产与固定来源 | 支持什么研究判断 | 协议和使用边界 |
|---|---|---|
| [群体弱袋v1：代码、协议与报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/tree/7edd8c59ef4b4a4aa8a1349ac2b35970eab33d0d/experiments/group_weak_relations_20261126)；[独立复核](../research/PHASE5_GROUP_WEAK_RELATION_EXPERIMENT_REVIEW_2026-11-26.md) | 106次预训练；同弱候选下结构分袋没有超出strong/随机分袋的独立增量；strong相对identity有局部积极结果 | 5个独立确认编码器，各10次探针划分；Cora固定270/270/2168训练/验证/测试。identity是跨视图参照，非完整原样GRACE。v1已停止，Photo未扩展，测试已开放 |
| [Suitable H/Z角色对照](https://github.com/coinrainy/Suitable/blob/2241a0276ee83248dc4fa20096b6a0552b8e34fe/runs/context_roles/comparison.json)；[交叉整合](../research/PHASE4_EXPERIMENT_LITERATURE_CROSS_INTEGRATION_2026-11-26.md) | 比较关系生成的表示作为正目标、负候选时的不同作用；Cora有匹配设置下的积极机制线索 | 10个编码器种子，历史test-guided开发；框架、readout与弱袋协议不同。不是直接多正目标的证明，也不是新方法独立盲测 |
| [Suitable后续局部试验整合](../research/PHASE5_EXPERIMENT_LITERATURE_CROSS_INTEGRATION_2026-11-26.md) | 负库、提供者、群体中心、森林、PCGrad等对照帮助辨别具体作用与代理解释 | 多项为固定H/Z profile、单编码器种子；固定来源见报告。不能汇总为宽泛方向无效或统一性能排名 |
| [早期因素与候选A等入口](../research/RESEARCH_GUIDE.md) | 需要相近机制时追溯退化行为、普通替代和评价预算差异 | 不重启已结束具体实现，不批量导入旧代码/日志 |

这些资产主要提供局部机制证据，尚不能替代少量完整成熟方法在可比协议下的实际研究参照。未单独验证的群体筛选等问题不自动成为新任务。详细审查见 [仓库审查 §3、§5](../research/REPOSITORY_AUDIT_2026-11-26.md)。

## 使用方式

- 经用户授权的成熟方法比较、复现、机制诊断、有限探索或候选验证，均可用 [`EXPERIMENT_TEMPLATE.md`](EXPERIMENT_TEMPLATE.md) 建立记录；不要求先确定新方法。
- 每个实验批次使用唯一 ID 和独立记录；重要配置或机制变化应能够追溯。
- 记录对应学习过程、方法版本、代码 commit、配置、最终读出、数据划分和独立训练种子；分类器划分次数与编码器训练次数分开。
- 原始大规模日志、数据集、缓存和模型权重不直接提交；保留必要的配置、摘要结果和复现信息。

## 结果要求

- 只填写真实运行得到的结果；未运行、失败或中断必须明确标注。
- 区分实验观察、可能解释和待验证假设。
- 保留不利结果和失败实验，不只记录最好的结果。
- 评价协议应符合 `research/RESEARCH_TOPIC.md` 的任务约束，测试集不得用于模型选择或超参数调节。

历史结果按原协议保留。Cora可继续作为开发数据；新的种子或重新划分不能自行消除既往测试反馈。后续实验应预先明确开发依据、最终评价边界及选参指标，不事后改评旧结果选择更高分数。
