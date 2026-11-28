# W005-F R4 — 训练过程中的任务组织：关系反馈与任务转换
2026-11-28。F4首轮、F累计4轮，仍处W005 A部分。用户本轮明确“继续，但是不着急进行综合”，故进行本组关联研究，不开展F1–F4整体综合、不选题、不训练。保持后续开放性。实际恢复main AGENTS/RESEARCH_TOPIC/SHARED_METHOD_DEVELOPMENT、总协调路线/STATE/方法资产规范、F STATE及B/E/F最新索引（F 54c04064、B 25079842、E 8cf3a3c2 blob），重读F的RGRL、E的gCooL/FOSSIL、W002既有CoCLR证据段；定向查公开论文、代码入口及旧研究目录。早期direction-3目录直接访问404，未声称重新恢复全部早期训练过程研究。

## 1. 新增成熟方法研究资产
- [CaliGCL](w005_methods/CaliGCL.md)（[固定5d585d33](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/5d585d33b8b403e8405cd887685cfa2db2092297/research/w005_methods/CaliGCL.md)）：NeurIPS2025正式原文§3–4.1、Fig2、Eq5–14、Appendix B.2/3、Table1/5及Fig4。先以分块相似度和传统实例负训练编码器，再用原始特征近邻及图连接训练关系判断器；后续交替由判断器重新组织真实节点对比、由新编码器表示更新关系判断器。固定分块得分与交替反馈不是同一贡献。Cora/CiteSeer平均F1 85.87/74.13；附录Fig4只有一个节点分类数据集（另三个图级），没有单独隔离反馈迭代次数的匹配预算消融；Photo配置仅1次交替，不能将全部收益归于反复反馈。作者主页代码ZIP定位但无法读取（网页工具不支持ZIP，下载失败），式12同p抵消、式13分母与正例筛选歧义、投影/实际参数冻结、评价选择等留待代码核查。源法初始化真实传统负，后期对真实节点重新判定，不能声称所有身份负保持不变。
- [CurGL](w005_methods/CurGL.md)（[固定6060e3aa](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/6060e3aa8329a089fac71777e9e1db83153b0141/research/w005_methods/CurGL.md)）：IJCAI2025正式版（非早期CCGL），§3.1–3.5 Fig1/Eq1–15、§4 Table2/3及固定比例/课程速度实验。原图和增强图共享GCN，k-means伪簇分配熵辅助学习且每轮选择最低熵的节点执行聚类任务，其余执行实例任务，逐步增长聚类任务配额。任务变化不是简单权重变化：真实实例负与其他簇中心负是不同实际比较对象。作者Cora聚类ACC仅实例72.60、仅聚类71.52、动态转换78.66；AMAC59.70/58.38/67.79；固定中间比例优于单任务但低于动态（作者Fig5）。作者目标是节点聚类，未证无真类数确定k，后期真实节点身份负任务退出，不能当本项目完整底座或线性分类证据。原文Eq13/14权重符号互换、增强式4/5文字符号疑点、空任务平均、中心梯度及评价实际实现待核；未发现可核实官方代码。

## 2. 本组实质关联：训练任务怎样变化
| 完整方式 | 什么时候/依据什么改变学习 | 哪些任务或参数真正受影响 | 保留真实负及最终表示 |
|---|---|---|---|
| gCooL（E既有） | 预定epoch日程，社区形成逐渐转向社区利用；实际代码两社区项还会提前退场 | DeCA中心与节点-社区对比不同职责，编码器始终做节点对比 | 真实实例负保留，读H；K和评价需适配 |
| FOSSIL（E既有） | 每轮两步交替更新不同参数 | 先detach gate，更新encoder/generator；再detach两路表示，门控由其独立目标更新 | 节点负与子图任务保留，读融合H；不等同所有loss共同训练全部参数 |
| RGRL（F既有） | 当前online参数经EMA更新target，后续关系目标随之变化 | 全局/局部参照分布由目标网络产生，目标网络无反传 | 无传统身份负，读online H；历史clean teacher反例 |
| CoCLR（W002既有） | RGB/光流独立预训练后交替冻结/训练 | 一来源挖top-k索引，另一来源在自身空间用multi-instance InfoNCE学习，再交换；非互拟合向量 | 真实异实例竞争；视频非图任务，旧候选未获认可，不复开 |
| CaliGCL | 先初始化不同学习职责，之后交替刷新 | 可训练判断器直接改真实节点比较角色；新表示改变判断器监督 | 真实节点候选仍竞争但后期身份角色可改；读原图编码器；代码未核 |
| CurGL | 每轮按当前熵排序与时间配额分配节点任务 | 不同anchor承担实例或聚类比较，后期全体可能切换 | 原任务最终退出真实实例负；仅聚类评价 |
来源：[gCooL主文档](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/gCooL.md)、[FOSSIL主文档](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/FOSSIL.md)、[RGRL](w005_methods/RGRL.md)、[CoCLR历史完整方式](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w002-open-gcl/research/W002_MATURE_METHOD_EVIDENCE_2026-11-27.md#21-coclr完整关系协作制度)。后四种及前两种不是同一“课程学习”标签；CoCLR仅邻近证据，沿用历史报告不重复建档，本轮未重读其原文/代码。

## 3. 具体认识及可发展空间（仅本组，不做方向内综合）
A. **任务产物形成另一个任务的学习依据。** CaliGCL中编码器和可训练关系判断器之间有离散的真实角色反馈；CoCLR用不同观察检索成员、HomoGCL由在线关系进入对比，其机制不同。关键不是多一个判断器或EMA，而是任务A学习的区别能否实际帮助任务B形成下一次更有价值的比较，同时任务B是否能改进A的能力。可能在负竞争、群体成员、不同表示职责中发展，不默认挖正或用分块相似度。不把稳定性或一致性当有效性证明。
B. **不同节点承担的学习任务可随状态而变化。** CurGL展示在同一共享编码器中，部分节点做实例区别，部分做簇区别；不是简单按loss大小排序决定是否训练。例：A已有稳定邻域关系，B关系仍含歧义，可以使它们在共同的全图真实节点竞争之外承担不同的额外比较；选择何种任务和实际关系依据是待发展问题，不直接规定低熵、簇数或取消传统负，尚无方法候选。与F2不同节点角色/比较、F3共同与个体职责有实际联系。
C. **不同学习任务可以对参数和训练时点有不同控制。** FOSSIL实际两步隔离梯度，gCooL节点目标始终存在而群体目标早期退场，RGRL状态反馈不等于联合训练多项loss；不预设所有目标每轮同权作用于所有参数，也不先设计复杂梯度投影。需要比较同预算联合训练/一次反馈/固定分配等合理简单替代，说明怎样改善最终H，不把代理梯度差或损失下降当成功。
上述都是从完整学习方式获得的研究入口，未形成新的公式、模型、创新声明。实际分类效果未知。

## 4. 重要历史反例及本轮事实补正
- [RGRL F-R2主文档](w005_methods/RGRL.md)及原Suitable结果：Cora83.5655→81.0839、CiteSeer70.3680→69.3729，clean teacher几乎消除目标分布差异却使分类下降；各臂单encoder seed，历史test-guided。避免把更稳定、低熵、更易匹配的学习状态直接视为已学会有用区别。W003固定条件q未胜匹配统一q，W004成员相对自身原属性辅助仅+0.0864pp，均按main既有证据解释，不重新训练。动态机制应相对匹配学习量、任务对象及简单统一机制有真实价值。
- **DCMSL证据更正。** E最新索引出现并行重复DCMSL主文档；复用[E证据](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/DCMSL.md)（blob2fbd6b86），直接读取作者a8d7a1e6的四个param JSON，delta Photo=.5、Computers=.3、Coauthor-CS=.1、WikiCS=.1；默认1.5不等于实际配置。**上一轮面向用户例子“异社区负样本竞争权更大”不成立于四个公开配置**，它们实际降低异组指数分数、相对提高同组份额，传统真实异节点负仍保留；对最终训练效果不作代数外推。已补正[F主文档](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/9f5c67455d4d19f7d914eb1070ad0bdf60af31cf/research/w005_methods/DCMSL.md)，保留固定历史报告。F/E各有一份并行记录，提请总协调确认唯一共享主文档及归并，不擅自改其他分支或删档。关联认识“同一群体关系参与节点和群体任务”仍成立。

## 5. 质量与后续
本轮完成F4首组关联研究：两篇正式原文完整任务组织及作者结果，结合先前成熟方法辨别真实反馈、任务转换、隔离参数及固定日程。未取两篇作者实际实现，CaliGCL原文损失有歧义、CurGL原任务不合规、证据不支持直接声明新方法或分类增益；早期方向三历史未全量恢复。记录为F4首轮完成、需要按实际价值扩展；整体综合明确暂缓。
**下一项F4第二轮：训练状态、比较难度与学习任务变化。** 复用B已有ProGCL、AdNGCL v2及B负样本组织成果，F4的CurGL/CaliGCL作为对照；恢复历史DIHCL、DoCL/训练状态研究报告（从实际目录定位，不默认文件名）；定向寻找一至两项有完整依据的成熟学习方式，优先研究实际训练对象/要求怎样随学习状态变化、负样本难度与任务转换关系，并与单纯困难负加权、固定日程及简单统一目标区别。可按真实关联调用HEATS、IFL-GCL等动态关系机制，但不默认正样本挖掘或恢复未认可的历史候选，需选择实质不同完整组织。任务适配和思想价值分开。继续独立方法文档、关联报告及状态更新；不设整体综合为本轮或下一轮必做，也不无边界扩库。用户可随后决定何时整体综合或提前发展。
本轮只写F分支；新CaliGCL/CurGL资产、DCMSL重要补正与重复归属记待共享；main、B/E、总协调和Suitable不改。