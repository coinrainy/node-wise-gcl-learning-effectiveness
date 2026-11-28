# Current Research State — W005

> 2026-11-28；分支 `phase2/w005-open-gcl`，从整合后的main独立建立。W005 ACTIVE，已完成第1轮实质方法研究，检查后1轮。非正式选题，无训练授权。用户最新要求优先。

## 当前目标
依据[main任务](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/RESEARCH_TOPIC.md)、[共同指导](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/AGENTS.md)及[共同证据](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/SHARED_METHOD_DEVELOPMENT.md)，发展真实同配属性图上完整无监督节点级GCL，保留真实节点负样本，预训练不使用真实标签或真实类别数，冻结线性分类；测试不参与选择。负学习、群体成员、多层次表示、不同学习任务等兴趣可独立或交叉发展，不预设底座，不默认续接W001—W004原候选。

## 最新进展
[第1轮：群体构造困难负对象](W005_R1_NEGATIVE_GROUP_MIXING_2026-11-28.md)。恢复main共同证据及定向历史记录，补核ProGCL-mix与M-Mix作者论文方法/实验，后者已多成员混合与邻接先验，不把混合或利用图结构本身当首创。优先研究先以相关负节点构造额外合成对手、后根据当前anchor判断竞争价值，与原ProGCL-mix先按个体可靠困难度筛选后混合、M-Mix混合anchor目标区分。完整原型保留原GCA/ProGCL-mix真实节点任务与H读出，以同预算比较原mix、无结构混合及简单组均值。重点风险是成员同质退化、假负放大和额外负质量解释；未训练、未验证分类效果或发表级独立贡献。用户尚未选择该具体方向。未更改Suitable。

## 接续
下一轮根据用户兴趣可深化该学习方式、从M-Mix原完整训练任务另行发展、或转向实质不同的成熟负样本/群体/多层次学习机制。若有足够依据且用户授权，可尽早做有限有区分力的实验；不默认固定该原型、调参数、扩展大综述或启动Goal。具体研究见[LOG](LOG.md)与[RESEARCH_GUIDE](RESEARCH_GUIDE.md)；main共同入口始终读最新，历史状态以各W为准。
