# W005-F R8 — 有限相对判别与真实节点关系比较
2026-11-28。F累计8轮。本轮按照STATE研究同一节点表示上的不同比较要求，保持用户“不着急综合”的决定，不做全F综合、不定题、不训练。实际恢复main AGENTS/RESEARCH_TOPIC/SHARED_METHOD_DEVELOPMENT、W005总路线/STATE/单篇资产规范、本F STATE及B/E/F最新资产目录（F 2d480a83；B 17c06bf8、E fb98db55为末次读取blob），按实际关联复用F RELGCL/RGRL/IFM、B SGCL/NeRS以及H/Z和W004历史证据。核旧整合分支literature/INDEX.csv相关条目，不重复将RELGCL/LS-GCL登记为新发现；未全量重读历史。新方法SimGRL与C2F均未在三方向索引找到独立主文档。
## 1. 新增方法与证据层级
- [SimGRL](w005_methods/SimGRL.md)（[固定a0a85e2e](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/a0a85e2e7ef66b3b3e9e906699b51b5638a248b7/research/w005_methods/SimGRL.md)）：Complex & Intelligent Systems 2023，正式全文/PDF Eq1–5、Alg1、Table2/5/6、Fig3/5/6。实际单层GCN PReLU原图输出H，同一H上的anchor、一阶邻居正、全图随机真实节点负；每轮三元组hinge距离差要求，Adam更新encoder。非普通跨视图身份NCE；Eq3没有显式排除自身及正节点，非邻居负为比较方案，不声称严格全负池或保证每个负均为异ID。作者Cora/CiteSeer/PubMed 84.8/72.7/80.7；GRACE83.3/72.1/79.5（作者协议）；随机/非邻居负Cora84.8/84.4，CiteSeer72.7/72.4，PubMed80.7/80.9；更多负仍可改善但Cora/CiteSeer逐渐趋平。十次线性分类器不等于独立encoder十seed，margin选参、空邻域、实际采样排除、表示归一、多负loss未核。作者仓库未定位，未运行。
- [C2F](w005_methods/C2F.md)（[固定f17529ad](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/f17529ad6b4e6c6085405bbc7ec08da5481e8574/research/w005_methods/C2F.md)）：TNNLS 2024 DOI 10.1109/TNNLS.2022.3228556，正式题录与作者稿arXiv:2212.06423v1 §III–VI Eq2–17/Alg1/TableIII/IV/附录C/D/F已核，正式出版全文直开失败。原图和M个不同扰动视图共享GAT；每anchor的K个真实原图负对象在各增强比较中共享。粗排序对同ID正设置按扰动排序的目标质量，细排序用原图同ID及同一批真实节点相似度产生关系目标；统一M×(K+1)预测分布及J=alpha J_c+(1−alpha)J_f。J_c负列零、J_f负列分配非零相对目标；原图Z最终冻结线性。作者稿TableIV PubMed/Computers/Photo vanilla79.02/75.72/87.95，coarse79.70/76.38/89.39，fine79.78/77.03/89.76，完整81.10/77.79/89.88。fine标签指作者消融设置（非只训练L_fine），普通对比和完整增强配置不同；基线划分亦不全相同。Eq12实际印刷预测/目标CE方向与Eq2相反（PDF视觉核实），原图目标detach与memory bank/当前key等实现不明，源码未定位。传统真实节点竞争在粗目标中保留，细目标给异ID节点软质量，不能说每个负一直只被推远。作者原文无真类数/标签预训练、附录称冻结encoder、验证选择linear classifier；实际代码协议未核。
## 2. 本组实质机制增量
### 有限要求不同于简单地改变负样本权重
SimGRL给每个真实triplet规定距离差及满足条件。假设比较相同距离差D=d_pos−d_neg，hinge=max(0,D+M)在满足后停止该项学习；一负softmax对比softplus(D/tau)随距离差持续平滑变化。只有在匹配打分/候选下这个数学比较才成立，原框架的GCN、正关系及距离度量并非一一匹配。单项完成不等于节点完全停止更新（仍为其他任务的正负及共享参数）；原文未明确归一化，若d_neg>d_pos，放大未约束范数可能满足固定margin，故不能把满足约束率当分类能力。RELGCL是结构距离集合指数相似度比例阈值，不是逐对距离margin，组数/成员高分会影响完成条件；IFM统一epsilon只改变同一行梯度倍率而不产生新行内判别要求。三者已有不同直接先例；不因基本hinge已有而否定宽泛学习目标，也不把停止压力本身作为创新。
### 同一批真实负节点既承担竞争，也可以承担关系参照
C2F不把负向学习等同于恒定目标0，而将实例竞争与原图相对关系要求组织到同一候选预测中。例：A和B/C/D原图相似关系排序B>C>D，增强后关系发生改变；C2F希望保留原图的相对区别，同时仍使身份正区别于其他真实节点。示例只解释作者意图，非测量数据。**若**按正常前向CE且J固定，logit梯度p−J可使某个当前分数不足的真实负参照上升；与非负固定权重的负分母对该logit单向排斥有区别。若按印刷Eq12或目标参与梯度，不能直接使用p−J。固定目标本身也不是类别真值。真正值得发展的是原来的真实实例竞争怎样与另一个有依据的关系比较要求共同作用于同一表示；不是再加“关系损失”或一律保持历史/当前相似度。需要判断保留什么关系及为什么，不预设多分支、增强或教师。
## 3. 与既有成熟目标的关联
|方式|实际比较要求|学习边界|
|---|---|---|
|IFM默认|原身份对比和统一修改任务，同一行整体压力变化|负之间相对权不变，非特征移除|
|SimGRL|单图H的真实节点triplet距离差|有限完成条件；无普通同ID跨视图身份项，单负采样边界|
|RELGCL|同一anchor不同hop真实集合相对概率|比例达到阈值停止，不等于逐成员距离排序|
|C2F|身份竞争与同一批真实负对象的原图关系目标|同一预测矩阵两类目标；Eq12/实际detach待核|
|RGRL|另一视图目标网络全局/局部关系分布|实际KL，源法无传统身份负；项目clean teacher反例|
|SGCL|按结构关系平滑各真实节点对的匹配/分离要求|作者平方损失，代码标准化内积差异；非全库softmax|
|NeRS|一/二阶signed target另加真实身份NCE|目标可有负质量，实际额外排斥；融合/严格线性待核|
共享原文与证据见[F RELGCL](w005_methods/RELGCL.md)、[RGRL](w005_methods/RGRL.md)、[IFM](w005_methods/IFM.md)、[B SGCL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/SGCL.md)（blob5cab5d40）、[B NeRS](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/NeRS.md)（22427c0e）。E既有LS-GCL v1亦有多尺度真实triplet、公式及冻结评价边界，不能把基本triplet当新发现。
历史[RGRL clean teacher对照](https://github.com/coinrainy/Suitable/blob/2c519a1f04bc9b41e054fa1d569b95c4fd30f2c8/runs/rgrl_teacher_input/comparison.json)更低KL却Cora83.5655→81.0839、CiteSeer70.3680→69.3729；各臂单seed历史test-guided，提醒关系保持的对象/依据及实际任务重要，不能宣称RGRL或C2F普适无效。H/Z已有匹配十seed关系正目标+0.4746pp、关系负库+0.0268pp，W004成员vs自身辅助+0.0864pp且配对不一致；不是本轮新实验，也不把正样本改进作为唯一方向。新目标应相对同候选、同尺度、同真实负预算的简单权/温度/hinge或普通辅助有实质学习差异，再以冻结分类验证，而非以loss、排序完成、教师一致性当成功。
## 4. 质量与下一项
本轮完成两项直接GCL的有依据的目标组织核查，明确有限约束和同一真实负对象多种职责，联系已有成熟目标而非重做负样本权研究。两篇均无已核源码，SimGRL有正式完整原文，C2F为作者稿而非实核最终版，C2F CE方向及实际更新仍为重要缺口；未新训练或证明新方法价值。不将其作为已完全合规可直接运行的底座。
下一项**同一编码链中不同学习位置的实际职责与协作**。已连续研究特征/目标两组，若继续围绕margin/软标签变体易局部收窄。按真实研究价值回到表示与任务连接的另一入口：恢复既有LCN、Str-GCL、ASP等相关报告，优先选择1–2种有完整原文/公开实现的成熟GCL（如LCN浅层/深层与原输入比较，Str-GCL辅助分支对主GCN的实际约束），联系F1 GraphECL/H/Z与F8不同任务要求。重点研究不同训练任务作用在哪个实际表示/层次、怎样共同形成最终读出、辅助产物如何改变真实节点判别，而非默认堆多层或再次设计谱/传播方案。复用已有核实内容，只补真正缺口；若另一相关方法证据更充分可替换。维护单篇主文档/关联报告/STATE/LOG；不强制整体综合、不无限扩库、不定题或实验。保留F4及F8必要补核，用户随时决定提前方法发展或汇合。
待总协调吸收SimGRL/C2F完整作者证据与实现缺口、比较完成条件及真实节点关系职责。仅写F分支，不改main/B/E/总协调/Suitable，不自动触发整体综合。