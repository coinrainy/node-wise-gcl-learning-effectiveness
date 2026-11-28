# W005-F R14 — 开放式关联论文拓展：辅助判别、稳定比较与任务时间分配

2026-11-28。依据F-R13轻量检查，提高有真实节点竞争和冻结节点分类原文证据的直接GCL研究比重；仍处用户确认的开放拓展阶段。恢复main AGENTS/任务/共同基础、W005总协调STATE/路线/资产规范、F STATE（blob1c4ef022）、F/B/E最新方法索引（ad9025d5/20888d05/52d3ebff）。定向检索近期/重要前序论文，复核历史C1索引及POT完整记录。选两项直接相关GCL插件及一项任务组织高度相关的邻近SSL，不限定后续机制。

## 1. 本轮三份方法资产
| 论文 | 核实的完整学习方式 | 证据等级及边界 |
|---|---|---|
| [Contrast-Reg](w005_methods/Contrast_Reg.md)，TMLR2023 | 原NCE+原始/腐化节点表示对同一随机参考向量的二元判别，共享编码器；LC社区/表示关系与课程种子、ML层间身份正及随机真实负、GCA插件保留原任务。 | [正式PDF](https://openreview.net/notes/edits/attachment?id=zssPDzckAt&name=pdf) §4–6 Eq7/Alg1/Table1/5/6与截图6/8/9；旧C1-075补深；未取得可确认官方实现，具体扰动、r刷新、GCA投影/权重及选参待核。 |
| [POT](w005_methods/POT.md)，NeurIPS2023 | 双观察共享GCN及真实身份对比；额外在H构造同ID正与平均异节点负的差向量，拓扑范围稳定判别BCE，H/Z任务共同反传。 | [正式PDF](https://proceedings.neurips.cc/paper_files/paper/2023/file/9d75de47462ffe77addaa7b985fc6d8e-Paper-Conference.pdf) Def1/2 Eq3–5/Alg1/Table2及截图3/6；[固定作者代码ad4910b9](https://github.com/VoidHaruhi/POT-GCL/tree/ad4910b9b400a51c14d5f4205a0d2a633da3e610) GRACE核心路径和评价补核；历史C1-001完整证据复用；不认证最坏情况理论下界和引文图公开评价。 |
| [ControlG](w005_methods/ControlG.md)，ICML2026 | 同一共享编码器上的五任务按训练block分时执行；测任务难度及干扰、计划时间比例、按实际份额差额反馈选择任务。 | [正式题录](https://proceedings.mlr.press/v306/grover26a.html)、[作者稿全文](https://arxiv.org/pdf/2602.05036) Eq2–11/Alg1/2/Table1/2/App.D.1/D.3，截图4/5/6/24；正式raw PDF返回不支持内容类型，最终版逐项一致性/实现未核。旧C1-026补深，邻近SSL任务池含预测/重建、无普通真实节点身份负对比。 |

固定主文档：[Contrast-Reg@9d8cecdd](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/9d8cecddf2526ea821c412171e1981be3aec6cdc/research/w005_methods/Contrast_Reg.md)、[POT@023edae6](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/023edae6e89c5ee96ca84b1fe1c67f9376b8229d/research/w005_methods/POT.md)、[ControlG@8b5f6ca5](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/8b5f6ca563c77aa40e5e0a3d4977bf95983d5afc/research/w005_methods/ControlG.md)。

## 2. 与已知完整GCL方式关联的实际增量
- Contrast-Reg原文Fig1–2在LC/PubMed中报告loss下降和后验校准/正关系同类率不同步；标签只作诊断。Eq7的W r在固定非零r时是一条可学习的辅助判别方向，真实/腐化判别与传统真实节点身份区别是不同学习目的。Table1 GCA→GCA+reg Cora82.51→83.90、CiteSeer70.83→72.39、PubMed85.69→87.06、Computers87.47→88.21、Photo92.07→93.13。Table5 LC/ML配方有L2 normalization、weight decay直接对照；例如LC Cora79.73/81.09/81.94/82.33，而Reddit weight decay94.44>reg94.43。作者结论有正面依据但非无条件；范数解释不能直接外推至归一余弦GCA。与Str-GCL、DNGCL、GraphECL等实际辅助职责比较，不把辅助判别成功视作语义互补。
- POT并非重设全部节点的负权。平均负差向量在H（投影前）产生辅助稳定比较，原Z对比保持真实同/跨观察负；代码Wcl未detach。与H/Z既有有效位置认识、IFM/SimGRL的不同判别要求关联。历史POT Eq19→20索引问题及旧四节点反例边界保留，不复算历史未存参数。新核实际第二层界由原图固定首层H形成，逐节点变换后用采样的扰动邻接传播，并非穷举或对界显式求最小；批次裁剪排除外部消息。新核评价：GRACE/train.py引文图preload_split按(train,val,test)构造而eval.py按(train,test,val)解包，普通路径用真test选classifier epoch并返回真val对应数值。非引文图generate_split次序相合。不能推断论文所有实验都用此路径；不因实现疑点否定其经验思想。Table2作者Micro-F1 GRACE Cora78.2→79.2、CiteSeer66.8→68.7、Photo91.2→91.8；GCA78.6→79.6/65.0→69.0/91.5→92.0。
- ControlG原任务池为link prediction、masked feature reconstruction、节点—子图InfoNCE、相关矩阵去冗余、固定20 METIS分区预测。不是本项目要求的完整传统节点负GCL。任务时间分配不同于CurGL节点角色迁移、WCL/TS同任务竞争强度、MERIT逐步混合、gCooL预定日程。困难因子1+gamma D在计划分母，难度大反而压低该项优先级，不说给困难任务更多时间；高loss相对参考点距离有另一个作用。PID反馈实际控制每任务已执行block数，不直接控制节点分类或loss。有限更新路径及动量可使分时与同期混合不等价，但跨block仍有干扰。作者稿Table1 Cora/CiteSeer/PubMed/Co-CS Uniform77.14/58.68/82.38/93.97，Random79.06/58.10/80.56/93.39，Round-Robin78.52/59.90/80.78/94.11，ControlG81.92/66.48/84.24/96.14；Table2去controller80.28/64.96/82.96/95.52，去planner78.52/62.86/80.86/94.56。WikiCS Uniform80.48>80.45、Squirrel GRACE54.06>53.18，非全图最佳。作者same-step及5个pretrain seeds、冻结LR，但相同更新步数不等同累计曝光/计算预算；无实现/正式最终版数值一致性认证。只保留任务时间安排的真实先例，不启用复杂控制器、历史梯度、重构或预测主线。

## 3. 扩展检索与其他入口
本轮多组检索发现近期若干相关论文为半监督或去负样本；不把它们作为直接方法凑数量。以下保留确有机制联系的入口，区分摘要/历史证据。
| 文献 | 本轮证据和关联边界 |
|---|---|
| [GraphSculptor: Sculpting Pre-training Core Sets for Graph Self-supervised Learning](https://doi.org/10.24963/ijcai.2026/316)，IJCAI2026 | 正式会议目录核题录，训练参与/预算入口，与E²GCL和E2Neg相联系，机制、真实节点负、监督及读出尚未核。 |
| [CAMEL: Strategy-Architecture Synergy: A Multi-View Graph Contrastive Paradigm for Consistent Representations](https://www.ijcai.org/proceedings/2025/811)，IJCAI2025 | 历史C1-167/W001原文局部证据；本轮正式摘要复核，不重读整篇。多来源任务协作及扩展邻域比较，非普通单属性图已证协议。 |
| [SNGCL](https://arxiv.org/abs/2601.10150)，2026预印本 | 历史C1-134；摘要复核局部/全局平滑、在线目标网络、三元组；真实负与类数及严格冻结待核，不能按简称判为合规。 |
| [HAUL](https://doi.org/10.1016/j.neucom.2026.133691)，Neurocomputing2026 | 旧C1-036，正式摘要明确无传统负，仅邻近多层次对齐/分布学习；不计直接合规。 |
| [Architecture Matters](https://proceedings.neurips.cc/paper_files/paper/2023/file/5acf5a0ee5c17d372bfe7fdaeffd6e33-Paper-Conference.pdf)，NeurIPS2023 | 旧C1-111及历史原文/代码证据；本轮检索复现其核心研究入口，既有研究涉及隐式消息传播对齐、NO Pos保留负等，作为任务职责解释参照，未重读整篇/另建主文档。 |
非新增五篇深读。继续保留F-R9–R13其他入口；B/E已建的新SIGNA、ROSEN等应复用。E/F已有DCMSL、LCN、Str-GCL、CDLG重复，仍待总协调确认唯一入口与补充证据；不改其他分支。

## 4. 达成与下一轮
完成三份单篇主文档（均有历史题录/认识，非三篇全新发现），两篇正式原文直接GCL及一篇正式题录+作者稿任务组织邻近证据；POT新代码核查增量扎实，另两篇官方可确认实现未得。当前F33篇图学习/图对比相关论文文档（含邻近、不等同可用合规基线）、3篇跨域、1份H/Z内部资产，非全局去重数。用户仍要求论文拓展。下一轮继续有实际关联的开放式论文拓展，优先直接节点级GCL真实负及冻结分类、原文/必要实现较充分的研究，兼顾已核论文的引用与发展脉络、F各组遗漏及真实相关的新近方法；历史证据直接复用，不能为数量重复精读或只研究摘要；非固定正则、调度或梯度路线。不开展整体综合、方法候选、选题及训练，不修改main/B/E/总协调/Suitable。阶段转换用户决定。
