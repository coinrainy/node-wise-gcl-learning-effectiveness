# W005-F R5 — 学习状态、相对难度与任务侧重
2026-11-28。F4第二组关联研究，F累计5轮；按用户最近反馈保持开放，暂缓整体综合，不设新论文题目、不训练。恢复main共同指导/任务/共同基础、W005总协调路线/STATE/方法资产规范、F STATE和B/E/F最新索引；F索引blob ecae373a，末次B/E索引2a674ebe/3247eeeac。没有WCL或TS重复主文档。复用B的[ProGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/ProGCL.md)、[AdNGCL v2](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/7943c98e6b2883c64dff2f4187be8ca58832d9aa/research/PHASE3_B_ADNGCL_V2_MECHANISM_REVIEW_2026-11-26.md)及F-R4、RGRL。实际恢复direction-3历史路径research/PHASE2_DIRECTION3_*，重读学习进展审查、进展可识别性、动态状态反馈比较中相关章节（前轮误查子目录404，本轮已找到）。不重启已暂停的DoCL直接迁移、历史梯度/损失EMA变体或预测编码。无新实验。

## 1. 新增实质关联研究（跨领域，借鉴而非称GCL）
本轮主动选择两个互补的成熟方式：有目的地构造另一编码器的判别能力（WCL），以及不改变任何候选身份而调节实例对比的学习侧重（TS）。直接GCL机制由既有ProGCL、AdNGCL、CaliGCL、CurGL等提供关联基础。没有因找到跨领域论文而宣称已证明图分类价值。
- [WCL](w005_methods/WCL.md)（[固定88e7df41](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/88e7df41e273c01832784b7903e40a0c0cdd167a/research/w005_methods/WCL.md)）：CVPR2023正式原文§4/5.2、Fig2/Alg1、§6.1 Table1。辅助编码器用无margin距离差目标偏向容易负对象；主编码器以两空间各自batch归一的相对距离计算w=1+d_d/(d_d+d_b)，进入带同类先验校正的真实负分母，最终只读主编码器。它仍是负权，非主任务转换。CIFAR10/CIFAR100冻结线性top1 SimCLR89.12/64.86、DCL91.66/68.26、HCL91.25/68.73、WCL主92.71/69.09、辅75.61/41.61。原文Alg1两分支输入符号对调，detach、零分母和校正细节不确定；未取得可核实官方代码。tau_plus是同类概率先验，不能用真类数确定；图任务不直接适配。不是所有难度差都有语义价值，也不能把低分类辅助必然当作好学习依据。
- [Temperature Schedules (TS)](w005_methods/Temperature_Schedules.md)（[固定cdec0ae5](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/cdec0ae5b9315f17c09e76b2ace9bab3499ee6cc/research/w005_methods/Temperature_Schedules.md)）：ICLR2023正式原文§3–4、Eq5、Table1/3/5/6，arXiv同版截图5/7成功（OpenReview截图429）；作者SimCLR公开代码3ac1db63，train_simCLR.py、utils.py、README静态核查。原身份正/真实负、编码、投影及最终冻结backbone保留，按epoch余弦振荡同一正/负温度（论文周期400、代码t_max200半周期）。不同温度改变负相对质量与正负梯度、而不是产生显式群体目标或在线学习状态反馈。作者CIFAR10-LT/CIFAR100-LT SimCLR LT线性probe61.86→65.03、31.20→33.28；Table5匹配范围.1–.5的MoCo CIFAR10-LT FS LP fixed68.89、random70.26、cos72.31；Table3 CIFAR100-LT SDCLR LT LP34.23>TS33.28。长尾图像非图节点，原文另有按真实head/tail频率给温度的粗监督诊断，不可迁移该监督。公开仓库未有MoCo路径、评价notebook未审；不把全部作者协议称已复现。
外围直接GCL ConCur（Neurocomputing2023 DOI 10.1016/j.neucom.2023.126525）已有旧方向三证据并重新核出版社摘要/引言，原/增强多路与按难度排序负库，全文/代码未取得；CGDS课程划分亦按历史报告作为邻近对照，不凭摘要补新完整主文档。此次不再展开HEATS/IFL-GCL正样本挖掘；不是排除这些方向。

## 2. 实际关联认识：动态学习不等于动态任务
| 完整方法 | 什么学习状态/依据 | 实际变化与真实负边界 |
|---|---|---|
| ProGCL | 主编码器当前相似度及BMM代理可靠性 | 原实例目标，软权或额外混合负；不是学习进展或任务转换 |
| AdNGCL v2 | 全图难度组近期平均正负竞争程度，比较相邻窗口 | 每个anchor候选池固定容量，组利用率全图共享，重评/刷新/扩增真实负参与；不是逐节点反馈或切换loss |
| WCL | 两个不同目标训练出的空间对同一对象的相对距离 | 辅助学习职责不同，主任务仍加权真实实例对比；去偏先验及实际代码边界 |
| TS | 预先设定epoch周期 | 候选和实例身份不变，正/负温度共同改变有效竞争；隐含侧重变化而非显式群体任务 |
| CaliGCL | 交替更新的编码和关系判断器 | 当前判定关系改变正负角色，后期身份负并非固定；原文/代码缺口保留 |
| CurGL | 当前伪簇熵及增长配额 | 实际anchor任务由实例转聚类，后期传统真实负退出；聚类评价非本任务 |
由这些真实组织可辨别三个不同发展层面：1）怎样判断什么值得比较（相对能力/实际关系）；2）同一候选如何获得更有效比较（权、温度、候选范围等）；3）节点实际承担何种比较任务。不同层面可以联动但不能互相冒称。真正值得探索的是从成熟完整方法形成有价值的学习能力、如何利用这些能力组织后续学习，不是用更多状态指标来包装普通难负加权。若A在一个表示中难以和B区分，在另一个表示能区分，可能说明某种特征有用，也可能只是模型容量/随机变化；需要明确另一学习任务实际提供的判断依据。TS的简单方式提醒：有实质价值的新学习组织应相对固定/简单调度及匹配真实竞争对象有增量，不强制所有新方法设计复杂动态任务。研究入口而非新方法候选。

## 3. 历史证据：为什么不直接重启学习进展代理
恢复[学习进展报告](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/direction-3/research/PHASE2_DIRECTION3_LEARNING_PROGRESS_REVIEW.md)（blob a75d2548）、[可识别性研究](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/direction-3/research/PHASE2_DIRECTION3_NODE_PROGRESS_IDENTIFIABILITY.md)（e3fdac28）、[状态反馈比较](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/direction-3/research/PHASE2_DIRECTION3_DYNAMIC_STATE_FEEDBACK_COMPARISON_2026-11-25.md)（85814444）。
DIHCL历史监督难度EMA决定样本参与；DoCL真正以真实目标残差与全数据预测动态内积识别learning frontier，旧官方实现读真实类别/one-hot，不能用GCL loss差分直接替换。GCL节点的anchor loss可以仅因其他负节点/增强/池变化而下降，不能定义为该节点学会真实类别。这个边界不否定基于当前状态选择比较任务，也不要求所有训练反馈是独立节点进展。WCL当前两个空间的相对状态、TS预定日程、AdNGCL组级近期响应均非DoCL；它们拓宽学习组织，不包装为历史进展发明。
- AdNGCL原v2消融十图平均No Gate下降0.13pp、No Swap下降0.21pp、All from Start下降0.17pp；Cora All from Start84.39>完整84.32，未严格匹配累计负曝光/预算。门控实际变化不证明主要贡献。
- ProGCL与W001原硬top替代反例：软可靠性估计变硬筛选并非等价；主文档原报告单seed随机83.9630、质量81.8148，已知端点同类重复曝光增加，不能据代理证明真实负质量。
- 复用RGRL clean teacher单encoder seed历史开发反例和W004自身属性强替代；不是本轮新数据。它们要求未来训练组织有可判断的真实比较/读出价值，不能把学习任务变简单或增加辅助模型本身算收益。

## 4. 质量与具体接续（不做整体综合）
本轮完成F4第二组目标：新两项跨域完整学习机制与直接GCL成熟资产建立实质联系，恢复前轮缺失历史路径并明确边界。TS主代码实际核查，WCL正文/作者实验已核但源码和原文伪码歧义未解；ConCur/CGDS仅共享旧证据/预览；未补新的GCL作者实验、未运行或发明方法。证据足以支持后续拓宽，不能声称F整体穷尽或存在论文创新。累计5轮轻量检查：F4连续两轮已覆盖反馈、任务转换、难度侧重；继续只沿困难负/EMA或温度调参易收窄。按用户最近要求暂缓整体综合，建议切换到更独立的关联研究组，而不是将其视为关停F4。
**下一项：不同学习任务的互补能力与特征学习。** 从F1表示职责和F4 WCL/TS的实际角色联系出发，优先恢复既有[W002成熟方法证据](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w002-open-gcl/research/W002_MATURE_METHOD_EVIDENCE_2026-11-27.md)（CoMM等）及历史ASPECT完整记录；选择一至两项实质不同成熟完整方法（优先直接GCL，按证据决定是否引入SDCLR等相关跨域方式），研究不同任务如何实际促使同一/不同表示获得互补判别能力，而非默认增加多分支、改温度、做梯度冲突修正或恢复未认可的W002候选。结合F1 GraphECL/FB-GCL/HZ及F3真实任务职责、W004简单辅助反例，核实际编码/比较、参数更新、真实负、最终读出与作者消融；沿真实联系开展关联研究并维护单篇资产。保持F4必要补核及其他入口，不机械加新编号，不规定下一轮必须综合；用户可随时选择汇合、具体发展或调整。
待总协调吸收两篇跨域学习资产、历史DoCL边界及本组比较认识（非同步触发）。只写F分支，main/B/E/总协调/Suitable不改。