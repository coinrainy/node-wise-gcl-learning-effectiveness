# Current Research State — W005

> 2026-11-28；分支 `phase2/w005-open-gcl`，从整合后的main独立建立。W005 ACTIVE，已完成第2轮实质方法研究，检查后2轮。非正式选题，无训练授权。用户最新要求优先。

## 当前目标
依据[main任务](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/RESEARCH_TOPIC.md)、[共同指导](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/AGENTS.md)及[共同证据](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/SHARED_METHOD_DEVELOPMENT.md)，发展真实同配属性图上完整无监督节点级GCL，保留真实节点负样本，预训练不使用真实标签或真实类别数，冻结线性分类；测试不参与选择。负学习、群体成员、多层次表示、不同学习任务等兴趣可独立或交叉发展，不预设底座，不默认续接W001—W004原候选。

## 最新进展
[第2轮：竞争节点共同参与的对比任务](W005_R2_SHARED_COMPETITOR_TASKS_2026-11-28.md)。不默认续接R1构造额外困难负key，直接核Suitable历史10种子匹配角色结果与predictive_gcl.py，明确H关系正目标是可微组合向量替换对角分数（非多正/软标签）；继承原完整Cora H/Z positive-only，参考i-Mix软身份与M-Mix混合anchor，构思相关且存在实例竞争的两节点共同构成query：H对混合关系目标、Z对份额化身份目标，原真实节点任务和最终H不变。该机制仍属混合对比正则化的发展，单次混合query梯度按系数共同作用，不能保证提取共同/独有特征。无新增训练、未证分类增量与独立贡献、未正式选题。优先有限判断实际价值或横向拓展，不围绕原型长期调参。

### 历史 R1
[第1轮：群体构造困难负对象](W005_R1_NEGATIVE_GROUP_MIXING_2026-11-28.md)。恢复main共同证据及定向历史记录，补核ProGCL-mix与M-Mix作者论文方法/实验，后者已多成员混合与邻接先验，不把混合或利用图结构本身当首创。优先研究先以相关负节点构造额外合成对手、后根据当前anchor判断竞争价值，与原ProGCL-mix先按个体可靠困难度筛选后混合、M-Mix混合anchor目标区分。完整原型保留原GCA/ProGCL-mix真实节点任务与H读出，以同预算比较原mix、无结构混合及简单组均值。重点风险是成员同质退化、假负放大和额外负质量解释；未训练、未验证分类效果或发表级独立贡献。用户尚未选择该具体方向。未更改Suitable。

## 接续
按用户兴趣可从R2的两层学习任务有限发展或在授权下比较成熟i-Mix/原完整方式及相关成员任务；R1/R2不自动成为下一轮技术路线，若价值不足可转向其他成熟完整负样本、群体、多层次学习。保持具体方法研究，约3–5轮或偏移时复盘。不重开大综述或无明确价值的Goal。具体研究见[LOG](LOG.md)与[RESEARCH_GUIDE](RESEARCH_GUIDE.md)，共同指导读main最新。
