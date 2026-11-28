# H/Z — Suitable 历史完整学习配方（项目内部资产，非独立论文）
状态：关键损失代码与已记录配方、匹配对照已核；不是默认开发底座或统一强基线。2026-11-28整理。
来源：[predictive_gcl.py L117–154](https://github.com/coinrainy/Suitable/blob/ca613f1dac5f64cc6b2bb1960faa6a73cc517ac5/scripts/predictive_gcl.py#L117-L154)、[对齐消融结果](https://github.com/coinrainy/Suitable/blob/ca613f1dac5f64cc6b2bb1960faa6a73cc517ac5/runs/positive_alignment_ablation/comparison.json)、[F-R1 §2.4](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/e66c64ce2d2e17b5a9e1665c64bf24c7fe2ce448/research/W005_F_R1_REPRESENTATION_TASK_ORGANIZATION_2026-11-28.md)、[W002证据](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w002-open-gcl/research/W002_MATURE_METHOD_EVIDENCE_2026-11-27.md)、[main共同基础](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/SHARED_METHOD_DEVELOPMENT.md)。

## 学习组织
原双观察共享GCN形成H，投影形成Z；Z保留身份及真实节点负，H另有双向跨视图身份CE，H同时受直接H目标和间接Z目标更新。历史positive-only以固定无标签算子组合归一H构造可微正目标，只替换H跨视图正对角，非对角真实节点负和身份target保持；不是多正/软身份。CiteSeer部分配方另有Z负先验与edge gate，历史H/组合读出依配方，不视为统一方法。

## 项目结果与可继承认识
对齐消融full/H_off/Z_off/both_off：Cora85.2260/82.9105/85.1753/81.7804、CiteSeer74.0819/74.0631/73.6913/73.3834；各臂单encoder seed、十划分、历史test-guided；off实际删正项并变更目标为负logsumexp，不是只移除对齐梯度。两图H权8/.03，图和读出不同，不能推出固定职责普适。main共同记录另有匹配10seed Cora只改关系正目标+0.4746pp，只改负库+0.0268pp；表明同一关系在不同任务位置有不对称作用，非新轮实验或盲测证明。
可继承同一编码链上直接与间接学习的职责、实际最终读出与训练任务配合；与GraphECL、Sp2GCL、FB-GCL的不同编码组织比较。保留项目任务边界、锁定验证/测试协议和具体版本；不默认从旧配方继续变体。