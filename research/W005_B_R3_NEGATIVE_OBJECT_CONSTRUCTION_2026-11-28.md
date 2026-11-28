# W005-B R3 — 负对象构造及实际学习作用
2026-11-28；B第三轮关联研究。恢复main共同指导、主题及共同证据、W005总路线/总STATE、资产规范、三个子分支目录、本分支STATE，既有W005 R1/R2、ProGCL主文档和DropMix、W004 R7记录。遵守真实同配属性图、无真实标签/类数、保留真实节点负、冻结线性分类；无训练授权。本轮不恢复此前W005群混合原型，选择五种实际职责有差别的学习方式，并做方向阶段检查。

## 1. 方法资产及证据边界
- [ProGCL](w005_methods/ProGCL.md)：既有原文/固定代码核查，尤其论文mix合成负key与主非分块代码score-mix之区别。本轮直接复用，不声称新读全代码。
- [M-Mix](w005_methods/M_Mix.md)：KDD2022，原文[PDF](https://sherrylone.github.io/assets/KDD22_M-Mix.pdf) §3.2–3.3、§4.1/4.4，Eq5–10及Table2/7/8，视觉核索引3/4/5/7。新增[作者固定源码f853f484](https://github.com/Sherrylone/m-mix/tree/f853f4845d3bde3f77c93e4afa6c7e503d9107ef) node/model.py、node/main.py、README与node目录静态核查。
- [ID-MixGCL](w005_methods/ID_MixGCL.md)：IEEE BigData2023，[会议程序](https://bigdataieee.org/BigData2025/files/BigData2023_ProgramSchedule.pdf)，原文[arXiv v2 HTML](https://arxiv.org/html/2304.10045v2) §III-B–F/Eq8–19/Alg1、§IV-B–D/TableIII/IV/VII，既有Fig5比较。无版本号HTML/PDF及指定PDF失败，v2 HTML成功；作者源码与严格冻结/选参未核。不是首次发现软身份机制（W004 R7与W005 R2后更正已核）。
- [DropMix完整共享专篇](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/7943c98e6b2883c64dff2f4187be8ca58832d9aa/research/PHASE3_B_DROPMIX_MECHANISM_REVIEW_2026-11-26.md)：复用既有原文及官方代码深读，ICDMW2023，原文[arXiv:2310.09764](https://arxiv.org/abs/2310.09764)，实际MVGRL/DGI节点—图摘要BCE，非已验证传统节点身份负；不重复建档、不声称本轮重审原码。
- [HNGCL](w005_methods/HNGCL.md)：SDM2023，[正式页](https://epubs.siam.org/doi/10.1137/1.9781611977653.ch19)；PDF403，新增[作者固定代码f335acbb](https://github.com/sktsherlock/HNGCL-V1/tree/f335acbb165be624dcdc2cb15fdafc14e3aeebe7) main_0.py、pHNGCL/model.py、utils.py、eval.py及README、备选train.py静态检查。正文消融和全部配置未知。公开文献清单有错误arXiv号2304.04779（实际GraphMAE2），不得当HNGCL原文。
- 定向核近邻：2026 [CCGC](https://doi.org/10.1049/cit2.70102)及[DCGCL](https://doi.org/10.1016/j.neunet.2026.109277)摘要表明反事实/双通道扰动生成困难对象已有研究，但完整比较层级、目标、负对象与冻结协议未确认；[ANGCL](https://doi.org/10.1016/j.aiopen.2023.10.005)摘要为图实例负表示优化。保持线索，不将其当节点冻结实证、不新建空档。避免因题名作创新或饱和判断。

## 2. 比较完整学习方式
| 方法 | 表示来源 | 实际负/正角色 | 训练更新及最终表示 |
|---|---|---|---|
| ProGCL-mix | 两增强共享GCN/投影 | 原身份正和真实节点负不变；额外候选混合负key。论文向量混合，主代码分数混合 | 可靠性估计/难度筛选后加分母，训练原编码器，原图H |
| M-Mix论文 | 双观察GNN、多节点相似度加权、混合后MLP | 混合query对应原节点唯一正；其他同侧混合和跨侧真实节点竞争 | 混合权可学并加多样性目标；线性节点评价 |
| M-Mix实际node代码 | 原局部/扩散两路独立GCN，局部邻接注意力混合 | 跨两路余弦矩阵双向身份CE，其他真实身份负；无论文同侧混合负分区 | 共同更新注意力/两GCN，减去div_loss；读已混合局部H+扩散H，非仅训练时附加负 |
| ID-MixGCL | 共享GCN、两观察，混合一侧H后共享MLP | 混合query的两个来源为软身份目标；另一侧其他真实身份负 | Eq19/Alg1直接替代一侧身份目标，不默认再叠原全库；训练共享网络；作者称预训练表示+logistic，严格冻结未确认 |
| DropMix实际代码 | 原/打乱属性经局部、PPR两个独立GCN | 筛选后的打乱节点部分混合，替换负表示；anchor实际为图摘要 | 跨视图节点—摘要BCE；最终两路H和detach；不满足本项目传统实例负机制 |
| HNGCL实际hard路径 | 原图/属性kNN双观察共享GCN；另ADNet | 保留身份正及实际跨视图负，生成C^T Z1共享库另加入分母 | 判别/生成/主编码器交替训练；主编码器更新时G仍依赖Z1，最终原图H |

关键新增：M-Mix公开节点代码不是Eq9同/跨两类负池，其混合机制成为最终局部表示的一部分；ID-MixGCL算法将混合query承担软身份目标，而不是同时保留全部未混合原节点损失；HNGCL可学习共享生成库并非逐anchor混合，非凸系数和判别输出MSE不能保证真实语义，难度更新阶段真实性项未启用。其主训练hard/warmup str与布尔判断需要确认实际配置；公开脚本用test返回值追踪最佳/停止。分别保留作者方法与公开路径，不能凭原文框架补写实际代码。

## 3. 作者证据与项目实验联系
- ProGCL作者Table5 GCA→mix Photo92.55→93.64、Computers87.82→89.55、CS92.40→93.67，额外构造有作者证据；同源代码分数凸组合不超端点，不证明实际表示更接近anchor。
- M-Mix Table7 MVGRL→binary→mo-mix-op→mo-mix-wp：Cora84.3/84.9/85.4/85.9，CiteSeer73.1/74.1/75.1/75.8，PubMed80.1/81.4/82.6/82.9。Table8 DBLP GRACE复现83.8、i-mix84.6、mp-mix w/o div85.2、mp-mix85.6。与Table2原MVGRL Cora86.8/复现84.1协议不同。代码50探针不等于50独立编码器；默认PubMed配置及dataset模块缺口，不假设可直接复现全部表。
- ID-MixGCL v2 TableIII/IV GRACE→ID-MixGCL Cora83.3→87.1、CiteSeer72.1→75.4、Photo92.53→95.69，作者基线来自原论文，非匹配复现；§IV-B2 fine-tune措辞与logistic并列、严格冻结和选参未证。TableVII双观察vs单观察Cora87.1/84.9，说明观察也有作用；Cora LocalMixup较好，CiteSeer RandomMixup较好，不能推定相关成员普适优。HNGCL原消融受限，不填数字；DropMix既有作者GCA结果不能由公开BCE代码认证。
- 历史W005 R1/R2原型没有训练证据，且ID-MixGCL直接覆盖R2的软身份混合基础，不能换名恢复。W001 R25同预算复杂覆盖不优于简单多样性；将ProGCL软权硬选亦有反例。W003统一鲁棒目标解释主要效果、W004自身辅助近似成员辅助，约束新增机制的独立贡献。[main共同证据](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/main/research/SHARED_METHOD_DEVELOPMENT.md)及[R1](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/4819ef29015c0f2407ccb4c31e794acf03d2b6d2/research/W005_B_R1_NEGATIVE_SUITABILITY_HARDNESS_UTILIZATION_2026-11-28.md)/[R2](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/d149f697879e6ed2cd7cbbf927ff2174d6fc5b2d/research/W005_B_R2_NEGATIVE_SET_ORGANIZATION_2026-11-28.md)保留固定项目来源。另历史[Suitable匹配10seed](https://github.com/coinrainy/Suitable/blob/ca613f1dac5f64cc6b2bb1960faa6a73cc517ac5/runs/context_roles/comparison.json) Cora正目标+0.4746pp、负库+0.0268pp、both85.4530低于positive-only85.5590；并非本轮训练，旧test-guided，不能认为负学习普适无效。该证据说明关系的利用位置与最终表示密切相关。

## 4. 关联认识（独立分析）
负对象构造不是同一技术路线。①额外负key扩大竞争对象；②改变已有表示及读出（M-Mix代码）；③改变身份目标（ID-MixGCL）；④交替生成共享负库（HNGCL）；⑤替换判别负样本（DropMix任务边界）。这些改变在学习过程的位置不同。
对于保持原身份任务并附加合成负项的框架，分母由D变D+S，新负贡献同时压低已有负的归一化权；即使多了高难度对象也可能只增加总排斥，未自动形成新的判别要求。分数凸组合不能超端点，归一化向量或非线性投影不是同一行为。若两个端点混合query且软身份目标，logit梯度p-y会改变两成员的角色；一次线性混合回传按份额同方向，不自动学习共同/独有语义。生成库若C随状态改变，可提供普通固定权不同的优化作用，但若无合理判别依据也可能产生无益竞争。**不要把合成困难度、生成器训练成功或表示混合合理性当冻结分类证据。**
F-R2已核[RELGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/RELGCL.md)不同距离集合在不同任务中转换真实节点正负角色，这是无需混合的近邻成熟学习方式；源原方法取消传统身份任务，不能直接当项目完整合规底座。该关联说明负对象研究可自然连接任务组织，但不强制三个入口交叉合成。

## 5. 质量与接续
第三组目标完成到可接续程度；新增M-Mix/ID-MixGCL/HNGCL主文档，登记DropMix已有主文档，ProGCL复用。真实新证据为M-Mix代码的完整表示/读出与论文差别、ID-MixGCL v2实际身份目标及评价边界、HNGCL固定代码的共享生成库与交替训练；非五篇全从零重读。HNGCL全文/消融、ID-MixGCL代码及严格冻结、M-Mix数据入口/其他版本、近年反事实与非混合式方法全覆盖均未完成。没有新训练、分类效果或正式选题。
本轮随附[方向阶段综合](W005_B_PHASE_SYNTHESIS_2026-11-28.md)。B已具阶段性汇合质量（非穷尽研究）；建议用户返回W005总协调读取B/E/F最新成果，形成多方向实质比较和方法发展选择。不自动启动额外纯文献轮次或选择唯一路线。如用户明确希望在B继续，优先按阶段综合中有限补核任务比较真实负关系角色/反馈，而不是恢复旧混合或选择公式。仅更新B分支，供总协调吸收，不并发改main、W005总分支、其他子分支或Suitable。