# W005-F R12 — 开放式关联论文拓展（2026-11-28）

## 1. 研究任务与范围
按当前用户授权继续 F 方向论文拓展，不进入整体综合、方法构思、选题或实验。恢复 main AGENTS/共同研究基础/任务定义、W005 总协调与方法资产规范，读取 B/E/F 最新目录和相关历史 C1 记录。B 最新目录 5e34523430e796a90f4a233b8b2b4b308860e7e5、E 最新目录 fa7870c0ddd334c48497fc80b0d79013a90ee271、F 轮前目录 a62cdadebeba5a452ccdbf26a730f0a04e7bd446（blob）。以实际学习对象、任务协作、局部与全局比较关系为关联入口，拓展三项节点级图对比框架，兼顾旧记录补深和文献脉络，不以数量或未见先例作为判据。

## 2. 本轮独立方法资产
| 论文 | 原文与代码证据 | 完整学习组织、评价与限制 |
|---|---|---|
| [CDLG](w005_methods/CDLG.md)（2023） | [arXiv v1](https://arxiv.org/pdf/2306.11344v1)；作者仓库登记 CYBER2023；[固定主文档0aba0703](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/0aba07036e37fe3821cde9d3980a29bad891ae4c/research/w005_methods/CDLG.md)，[代码32b1c1f7](https://github.com/xiaomi4356/CDLG/tree/32b1c1f7750c610f2e351968cc8ef76f809602b6) | 邻域路由产生各通道，两观察同节点同通道正、异节点同通道及同节点异通道负；实际 sigmoid-cosine BCE，非 InfoNCE。预印本 TableII Cora/CiteSeer/PubMed 82.5/73.6/81.5；GRACE80.0/71.7/79.5。置换未排除 fixed point，观察固定一次采样、训练损失选择 encoder、同 encoder 十次下游。通道区别不证明统计独立，任务匹配消融不足。正式出版全文未取、未运行。 |
| [GTCA](w005_methods/GTCA.md)（AAAI2025，历史 C1-047） | [正式PDF](https://ojs.aaai.org/index.php/AAAI/article/download/34054/36209)，[固定主文档31d9e474](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/31d9e474b7052ebc620aba87837f87a60e85dbed/research/w005_methods/GTCA.md)，[代码635898be](https://github.com/a-hou/GTCA/tree/635898bee41b73fa12026935c2978482dbee6b62) | GCN/NodeFormer 两种当前近邻与固定拓扑近邻交集决定额外正；同身份正和真实异节点竞争共同更新两编码器，归一化加权读出。Table4 两GCN/两NodeFormer/去拓扑/完整 Cora80.4/77.6/79.8/82.5，CS90.0/92.1/92.0/92.5，Photo90.1/88.8/86.1/90.5。实际分块自身/同ID索引偏差，空额外正集合跳过，拓扑脚本不可达初始化零，未证所有实验使用该脚本。冻结线性主代码核查，未运行。 |
| [Local-GCL](w005_methods/Local_GCL.md)（2022预印本） | [arXiv v1全文](https://arxiv.org/pdf/2212.04604v1)，[固定主文档9fa912bd](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/9fa912bd4342a3c945e1d2c47d42ef6688fede8d/research/w005_methods/Local_GCL.md) | 单图局部邻居指数质量及全节点指数竞争；SORF近似共享全局汇总，不等于丢弃真实负或普通群体中心。Table6 origin/max/weighted Cora84.5/83.6/84.9，CiteSeer73.6/73.7/73.7，PubMed82.1/81.7/82.2。邻居正而非普通跨视图身份正；分母含自身/正邻居。编码器维度及预算不同，核函数印刷尺度和频率参数有歧义，实际实现、log保护、正式发表及严格测试隔离待核。 |

## 3. 完整学习方式关联认识（不是研究方案）
- CDLG 将节点区分和表示部分区分设置成不同实际比较关系，属于同一编码器的两种判别职责，而不仅是多头或分块相似度。与 CaliGCL、MHGCL-HA、MASS、HAGCL 对照：有多个通道、低通道相似度、通道承担不同有效语义三者不等价。保留 CDLG 的真实节点负与 CI，但不因先例存在就排除其他表示组织方式。
- GTCA 的两表示不是仅提供最终拼接，而同时构造真实关系和接受该关系下的训练。与 GraphECL 的跨模型最终单读出、ASPECT 的任务表现决定门控、CaliGCL 的关系判别交替训练形成不同完整协作。B 的 GCL-GT 和 E 的 CL-GCL 非同一方法。GTCA 作者消融更换编码器同时改变多个机制，不能只归因于交集。
- Local-GCL 区分对比学习对象与计算路径；对每个 anchor 显式全对不是全体真实节点参与的必要条件。不同于 E²GCL/E2Neg 的代表选择，也不同于 DCMSL/STAR 的群体表示。核空间汇总首先是一种全局比较计算组织；不将此直接认定为真实群体语义机制或当前效率方向选题。
- 三项都较贴近节点判别学习，仍需保留完整任务适配边界：CDLG 为真实节点配对 BCE 但采样可能含自身；GTCA 理论目标含身份正、真实负但实际实现与原文不一致；Local-GCL 为邻居正和全节点竞争，不等同普通身份 InfoNCE。作者性能非本项目实验，不跨协议排名。

## 4. 继续开放的文献入口及证据状态
- [C-AFGCL / ESWA 2025](https://doi.org/10.1016/j.eswa.2024.126129)：出版社预览确认其以 LOCAL-GCL 为基础，组合局部、全局和自身信息；后者涉及属性重建。全文/代码未得，不能认定完整目标、读出或适配。保留文献发展联系，非默认研究方向。
- [GLPACO / ESWA 2026](https://doi.org/10.1016/j.eswa.2025.130898)：摘要/预览，多通道子图、局部及全局任务、学习式动态平衡；完整比较对象、权重和最终读出待核。
- [SLGGCL / EAAI 2025](https://doi.org/10.1016/j.engappai.2025.110203)：已有入口，预览复核局部全局跨尺度组织，完整正文/源码待核。
- [SSD / TKDE 2026](https://doi.org/10.1109/TKDE.2025.3621758)：异配场景自蒸馏摘要入口，具体训练目标及任务适配未核，邻近研究。
- MHVGCL DOI10.1016/j.asoc.2025.112783 仍为原有待核入口。先查最新共享目录：R9 MTGCL 已有 E 主文档、R10/R11 MDGCL 已有 B 主文档；后续引用对方资产，不重复建立。原 E/F 重复 DCMSL、LCN、Str-GCL 保留待总协调归并，不覆盖其他分支。

## 5. 达成与接续
实际新增三份 F 单篇主文档（GTCA 历史证据补深，CDLG 曾有历史线索，Local-GCL 为本轮研究入口，不声称全部全新发现）。两项原文及固定核心代码、另一项预印本原文，分别记录证据边界与作者实验；非三项已复现/严格合规基线。当前 F 27 篇图学习/图对比相关论文文档（含邻近研究）、3 篇跨域、1份 H/Z 内部资产，非去重后的全局数量。下一轮仍为开放拓展，优先选择有真实相关学习方式及原文/必要实现证据的论文；可以顺文献发展脉络补深，也可从其他 F 关联组发现独立组织，不限定本轮三方法或四个摘要入口。未训练、未做新方案、未选题、未整体综合。仅更新 F 分支，总协调按需吸收，阶段切换由用户决定。
