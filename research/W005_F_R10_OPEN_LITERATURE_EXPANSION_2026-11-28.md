# W005-F R10 — 开放式关联论文拓展（2026-11-28）

## 定位与检索范围

继续用户明确的论文拓展阶段，而非综合、选题或方案构思。恢复 main 共同指导、W005 路线、本分支 STATE、B/E 最新索引和整合历史索引。F-R9 的六个待研究入口仅作为起点，不限定下一轮。围绕代表节点与训练覆盖、多个比较层级、不同观察之间任务安排，以及训练目标与最终表示的关系，检索并检查学术会议/出版方原文、作者仓库。

## 新增独立方法资产

| 方法 | 学习组织与证据增量 | 当前边界 |
|---|---|---|
| [E²GCL](w005_methods/E2GCL.md)（ICDE 2024） | 旧 C1-070 从题录补到全文；传播属性覆盖、加权真实代表节点、局部观察对比、最终原图编码；作者有同预算和全节点消融 | 梯度近似推导省略负项；实际负池/权重实现及技术报告未取得 |
| [GCL-LRR / LR-Attention](w005_methods/GCL_LRR.md)（UAI 2026） | 旧 C1-042 补为 F 主文档；实例对比、原型对比、整体低秩约束，另有分类前谱变换；核查公开仓库并区分训练与读出 | 机制和数值来自 arXiv v2，正式全文下载失败；印刷损失与公开代码不一致，类数、实际联合训练与评价待核 |
| [SMHCL](w005_methods/SMHCL.md)（ECAI 2025） | 新关联入口；多跳视图、秩一特征投影、随机中心对比其余视图，Eq.15 联合真实标签分类任务 | 半监督邻近方法，不能作为无监督冻结分类证据；未核实现，不转换为本项目方法 |

固定文档提交：E²GCL 539ef3250e9ec6afbfd023d9004f223833c998d2；GCL-LRR 5e2d84a26b5f03480c108453053c7307636f82b1；SMHCL a03047f67c600a8a251a645af1992fb1d4e0e404。

E²GCL 与 B 分支 E2Neg 并非同篇。前者选择覆盖传播属性的代表节点，后者基于中心选择与子图重构组织真实负样本。AdNGCL、CurGL 分别是负对象/节点任务安排的不同参照，不能将其理解为同一种采样。E²GCL 作者 Table VI 表明约40%代表节点训练与全节点训练具有相近分类结果，有升有降；理论覆盖条件不等于真实类别可替代。

GCL-LRR 原型与低秩分别约束群体区分和整体表示结构；读出 KH/λ_max 又影响谱方向尺度，不能把读出增益归因于预训练。已确认它在历史 C1-042 中存在，纠正 R9 未确认精确题名的状态，不重复计首次发现。SMHCL 的随机中心对比在均匀选择、对称对比及一致归一化条件下，其期望等于全视图对平均；因此不同实现拓扑不一定对应不同目标。作者分类项直接使用标签，作为邻近机制而非合规主方法。

## 保留的其他真实关联文献

仅记录本轮可追溯题录/摘要或既有记录，不声称完整方法已经深读，不强制下一轮依此顺序推进。

| 文献 | 与 F 相关的入口 | 证据状态 |
|---|---|---|
| [GradGCL, ICDE 2024](https://doi.org/10.1109/ICDE60146.2024.00095) | 梯度参与对比训练的目标组织 | 旧 C1-027，核题录和作者[论文入口](https://sdiaa.github.io/papers/ICDE2024-ran.pdf)，本轮未补全文机制；历史梯度方案不自动恢复 |
| [PiGCL, AAAI 2024](https://doi.org/10.1609/aaai.v38i11.29125) | 比较对象及关系变化 | 旧 C1-016，[代码入口](https://github.com/hedongxiao-tju/PiGCL)，本轮正式全文访问受限；不重启既有排除的传播—对比冲突研究 |
| [Feature-Universal Graph Contrastive Pre-training for Graphs with Diverse Node Features, NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/file/075b7d4bd7fc32d9cf468a7b67c38d15-Paper-Conference.pdf) | 跨图属性差异下的表示学习任务 | 摘要/原文入口；作者采用整体均匀性替代负采样，传统负边界，不是直接合规方案 |
| [Graph contrastive learning with multiple information fusion](https://doi.org/10.1016/j.eswa.2024.126129) | 信息来源与学习任务结合 | 出版页面摘要，完整训练机制待核 |
| [Structural entropy based graph contrastive learning for node classification](https://doi.org/10.1177/1088467X251395501) | 结构熵树参与对比组织 | 出版页面摘要，图树具体目标及负样本、评价待核 |
| [Graph Contrastive Learning with Contextual Integration: Dual Random Walks for Contrastive Views](https://doi.org/10.3233/FAIA251520) | 不同关系来源构成学习观察 | 出版题录与部分文本，完整目标待核 |
| [Mitigating Degree Bias Adaptively with Hard-to-Learn Nodes in Graph Contrastive Learning](https://doi.org/10.3390/a19070517) | 节点差异和学习任务适配 | 出版页面摘要，未做完整机制确认，不预设度偏差为研究主问题 |

保留 R9 中 HAGCL、MHVGCL、SLGGCL、MTGCL 等未完成入口。上述并非全新文献数量统计，尤其 GradGCL、PiGCL 和本轮两个完整资产来自历史索引。并行分支已有 E2Neg、gCooL、HomoGCL、FOSSIL 等直接调用，避免重复建主文档。

## 质量和后续

本轮建立2篇直接图对比相关主文档及1篇半监督邻近主文档。无新实验、无实现复现、无论文题目或技术路线选择。E²GCL 原文较完整，但补充报告/实际负池缺失；GCL-LRR 正式版和可执行一致实现未取得；SMHCL 原文可读但任务协议不满足。资产不等于已经认证可直接移植的方法。保留下一轮开放式论文拓展：继续扩大与学习任务组织有关的真实 GCL 方式，按价值补读重要原文与代码；不因十轮、某一比较关系或新论文数量结束阶段。可在后续若干轮作覆盖质量检查（不等同方向内综合），待用户决定何时转入综合与构思。

仅写 F 分支，供总协调后续按需引用；不修改其他分支、main 或 Suitable。
