# EA-MGCL 机制核查与方向二阶段性判断

- 日期：2026-11-25
- 仓库：`coinrainy/node-wise-gcl-learning-effectiveness`
- 分支：`phase2/direction-2`
- 本轮开始时分支 HEAD：`0787c9702d05897f6d477674f6b507677a1c3a53`
- 范围：只新增本报告；不修改 main、共享状态文件或文献索引。

## 0. 结论先行

1. EA-MGCL 的论文摘要和引言确认其提出节点级、节点—社区级、社区级三个学习层次，并引入 multi-layer information weighting aggregation 进行 encoder augmentation。但本轮无法取得可读的论文全文和官方 ZIP 内部源码，因而**不能核实社区数量、各层正负样本对象、节点级负样本池、联合损失细节、冻结线性评价和消融结果**。这些项必须保留为未知，不能根据任务名称补全。
2. 方向二的宽泛研究主题并未被“解决”，但普通节点对重加权、邻域多正样本、节点—社区中心对比、社区池化对比、社区强度调节 InfoNCE、多层关系联合优化等主要入口已经有直接先例。
3. 其中 DCMSL 是当前最重要的任务适配先例：Leiden 自动社区划分、节点级负样本仍在分母中、池化社区表示跨视图对比，并联合优化。它说明“保留传统节点负样本，同时让群体关系参与学习”本身不能再作为创新主张。
4. 我不建议继续把方向二作为当前活跃的方法设计候选，也不建议启动实验。建议结束本轮方向探索，把已有论文作为后续研究的可复用知识。这个判断不是说节点关系学习已经穷尽，而是目前没有找到一个足够具体、区别清楚且有文献依据的剩余问题。

---

## 1. EA-MGCL 原始资料获取与证据边界

### 1.1 已查来源

- 出版论文：Wang et al., *Encoder augmentation for multi-task graph contrastive learning*, Neurocomputing 630 (2025), Article 129650. DOI: [10.1016/j.neucom.2025.129650](https://doi.org/10.1016/j.neucom.2025.129650)。
- SSRN 预印本：[SSRN 4633298](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4633298)；另找到与该题目相关的较短版本记录。
- ResearchGate 论文页明确显示当前无全文可读，提供向作者索取全文的入口。
- 官方代码：[ZZY-GraphMiningLab/EA-MGCL](https://github.com/ZZY-GraphMiningLab/EA-MGCL)。仓库公开内容为一个约 24.6 MB 的 ZIP 文件，没有可逐个浏览的源码文件。已尝试通过 GitHub 文件接口读取 ZIP，但接口没有返回可用内容；当前环境无法下载并解包该二进制文件。

### 1.2 已确认的论文事实

从出版页面可读的摘要、引言和章节摘要确认：

- 方法名为 EA-MGCL。
- 作者提出 multi-layer information weighting aggregation，用于多层信息加权聚合和 encoder augmentation；作者声称该设计有助于增加视图差异并减少图增强造成的信息损失。
- 对比学习部分明确列出三个层次：node-level、node-community-level、community-level。
- 引言使用 density-based community contrastive tasks 和 pooling community contrastive tasks 描述社区相关任务。
- 作者把 gCooL 作为已有节点级与节点—社区级学习的代表，并据此提出还需要社区级学习。
- 摘要声称在六个真实数据集上进行实验。

### 1.3 不能核实的具体机制

| 核查项 | 当前结论 | 原因 |
|---|---|---|
| 社区数量如何确定 | 未知 | 未取得方法章节和代码 |
| 社区生成算法 | 未知 | “density-based”不能直接等同于 DBSCAN 或其他特定算法 |
| Node-level 正样本 | 未知 | 不能仅凭任务名称假定为跨视图同一节点 |
| Node-level 负样本 | 未知 | 不能据此断言全体其他节点仍在 InfoNCE 分母中 |
| Node-community 正负样本 | 未知 | 社区中心、成员池化表示及其他社区是否作为负样本均未核实 |
| Community-level 正负样本 | 未知 | pooling 的具体对象、跨视图匹配和负候选范围未知 |
| 三个目标的联合优化 | 未知 | 损失权重、调度、对称化及梯度共享均未核实 |
| 冻结线性评价 | 未知 | 分类器类型、数据划分、检查点选择和报告方式未核实 |
| 消融能够支持的结论 | 未知 | 无法读取消融表格和实验细节 |

**证据边界：** 可以确认作者提出了三个任务层次及 encoder augmentation；不能确认这三个任务的实际数学实现，更不能确认 EA-MGCL 保留了传统节点级负样本。摘要所述六数据集实验只能支持作者报告了整体实验结果，不能替代对各组件独立贡献的消融核查。

因此，本报告不把 EA-MGCL 视为已经完成源码审计的工作，也不根据常见 GCL 写法替它补写损失函数。

---

## 2. 与最接近工作的机制比较

### 2.1 gCooL

原论文：[Graph Communal Contrastive Learning, WWW 2022](https://par.nsf.gov/servlets/purl/10332505)。

已核实机制：

- 通过可学习社区中心矩阵和软分配矩阵形成社区划分。
- DeCA 优化社区内外的结构密度，是社区划分目标，不是社区—社区对比损失。
- Node loss 是标准跨视图节点 InfoNCE。
- Community contrast 实际是跨视图的 node-to-community-centroid 对比：节点所属社区中心为正对象，其他社区中心进入负候选，并通过 RBF 权重重加权。
- 联合目标为 node loss、DeCA 和 community contrast 的加权组合；DeCA 权重随训练衰减。
- 论文明确说明实验中社区数按数据集类别数设置，并建议采用真实类别数。
- WikiCS 消融显示：node contrast 对区分性表示很重要；community contrast 相比单独 node loss 有收益；加入 DeCA 后 community contrast 进一步改善。
- 评价使用自监督编码器表示训练分类器；论文采用多次随机划分，WikiCS 使用公开划分。

**与 EA-MGCL 的关系：** gCooL 已经覆盖节点级与节点—社区中心对比，但没有独立的社区—社区跨视图对比。EA-MGCL 的潜在推进是增加社区层次，而不是首次引入社区信息。gCooL 的真实类别数依赖也意味着它不能直接作为当前任务约束下的完整方案。

### 2.2 DCMSL

论文：[Dual influenced community strength-boosted multi-scale graph contrastive learning](https://doi.org/10.1016/j.knosys.2024.112472)；官方代码：[HanChen-HUST/DCMSL](https://github.com/HanChen-HUST/DCMSL)。

已核实官方实现：

- 在原图上运行 Leiden，社区数由检测结果产生，不使用真实类别数。
- 论文引言给出的推进依据是：作者认为 gCooL 关注社区但未区分不同社区的影响；CSGCL 虽引入社区强度，却假设同一社区内节点影响一致。DCMSL 因而把同时考虑拓扑与节点属性的 dual influenced community strength、以及 node cruciality 引入学习过程。
- 作者的实验问题 RQ2 明确考察 NCNAM、NCED 和 MSGCL 各组件的影响；这比单纯增加一个社区损失更具体地对应其提出的节点重要性和多尺度学习设计。
- 社区表示通过对同一社区内的节点表示做平均池化获得。
- Community-level loss 对跨视图同一社区表示进行正向对比，其他社区表示参与负候选；同视图社区表示也进入分母。
- Node-level loss 仍计算节点表示之间的相似度。代码分别计算同视图和跨视图节点相似度，并按社区成员关系加权：同社区权重为 1，不同社区权重为 δ。其他节点仍参与分母，没有移除传统节点级负候选。
- 两部分共同优化：节点级项加权社区级项，并对两个视图方向对称计算。

**这是当前方向二最关键的先例。** 它已经实现自动社区划分、传统节点级负样本保留、社区池化对比以及联合优化。因此不能再把这四者的简单组合描述为尚未有人研究。

评价代码补充核查：

- 表示在 logistic regression 评价前被 detach，属于冻结表示后的线性分类器评价。
- 每次调用评价函数时使用 `split='rand:0.1'`，会重新生成随机划分；虽然分类器内部根据验证集选择分类器训练轮次，但不同编码器检查点的评价划分并不固定。这会增加检查点间比较的噪声，实验协议不如固定划分严谨。
- 这项评价问题不改变其学习机制已经覆盖“节点级负样本 + 社区级对比”的事实。

### 2.3 DPCAC

官方代码：[elianafang/DPCAC_CSC](https://github.com/elianafang/DPCAC_CSC)。

已核实公开实现：

- 一个视图使用可学习社区中心形成软分配，另一个视图使用 K-means 聚类。
- Node-level loss 使用节点级对比；启用 `aug_node` 时，根据两个视图中的社区归属调整节点负样本权重。两个视图都归入同一社区的节点对被降低权重，但这些节点候选仍在分母中。
- Node-community contrast 以节点所属社区中心为正对象，其他社区中心为负候选，并使用社区强度进行调节。
- DeCA 是社区结构/分配约束，不是独立的社区—社区对比损失。
- 总目标联合节点级项、DeCA 和 node-community 项，并采用训练过程中的权重变化。

社区数量核查：

- Amazon Photo: 8
- Amazon Computers: 10
- Coauthor-CS: 15
- WikiCS: 10

这些值与对应数据集类别数一致。因此公开配置依赖真实类别数，不能直接视为符合当前无标签、未知类别数的训练要求。

评价代码还存在更严重的问题：线性分类器每五轮根据测试集指标更新最佳指标；外层预训练每一百轮也根据测试指标决定是否更新最佳编码器和 early stopping。测试集参与模型选择，因而公开结果不能视为严格独立测试集上的冻结线性评价。

**与 EA-MGCL 的关系：** DPCAC 已覆盖节点级、node-community 和社区结构约束，但没有独立的社区—社区跨视图对比。EA-MGCL 若确实增加了社区级对比，属于目标组合上的推进；具体推进程度仍取决于其实际实现和消融。

### 2.4 CSGCL

原论文：[CSGCL, IJCAI 2023](https://www.ijcai.org/proceedings/2023/0229.pdf)；官方代码：[HanChen-HUST/CSGCL](https://github.com/HanChen-HUST/CSGCL)。

已核实机制：

- 使用 Leiden 等无监督社区检测方法。
- 根据社区强度设计 CAV、CED 两种增强。
- Team-up 采用两个阶段：先进行普通节点级 InfoNCE，再逐步把社区强度加入跨视图节点相似度。
- 它没有独立的 node-community 或 community-community 对比损失；社区信息主要调节节点级对比和视图构造。
- InfoNCE 仍保留节点级负候选。
- 论文的消融比较 CAV、CED、Team-up 和社区强度，支持这些组件对其模型表现有贡献；分类评价采用 L2 正则 logistic regression，10 次随机划分，WikiCS 使用 20 个公开划分。

**与 EA-MGCL 的关系：** CSGCL 证明群体关系可以直接影响节点级对比目标，而不必额外增加社区级损失。EA-MGCL 的三层目标是不同的组织方式，但不能仅凭“层次更多”判断更有效。

### 2.5 IGCL-CS：社区关系替代节点级负样本的另一条路线

论文：[Improving Graph Contrastive Learning with Community Structure, UAI 2025](https://proceedings.mlr.press/v286/chen25a.html)；代码：[chenx-hi/IGCL-CS](https://github.com/chenx-hi/IGCL-CS)。

本轮补充核查了官方实现：

- 通过图划分形成社区，社区数由 `cluster_ratio × 节点数` 控制，不依赖真实类别数。
- 将节点表示按分区聚合为社区表示，并使用 EMA target encoder。
- 正关系来自社区表示与所属成员节点目标表示之间的对应关系；负相似度在社区表示之间计算，并通过粗化后的社区图关系进行调节。
- 其对比单位转向社区，不再使用传统全体节点级负样本池。

这项工作说明社区关系还可以用于替代节点级全量对比，解决计算复杂度问题；但它不满足当前保留传统节点级负样本的要求。它是相关机制先例，不是当前任务的直接方案。

### 2.6 节点对和邻域关系的补充边界

- CaliGCL 已研究节点对语义一致性判别与对比监督校准，说明节点对关系并不局限于静态相似度或固定正负样本。
- HomoGCL 使用邻居特定权重扩展正样本集合；N2N 研究中心节点与邻居/邻域表示的对齐。
- GSCL、RELGCL 等进一步研究不同 hop 关系及节点间相对相似度。RELGCL 已给出 pairwise 和 listwise 两种相对相似度目标，并采用冻结编码器后的 logistic regression 评价。

这些工作机制并不相同，也不都保留标准 InfoNCE 负样本。但普通邻域多正样本、邻域聚合、hop 分组和相对排序都已有直接先例。

---

## 3. EA-MGCL 相较已有工作的实际推进：能说到哪里

从作者可见的论文主张，只能形成以下有限判断：

| 比较对象 | 已有机制 | EA-MGCL 的论文级主张 | 当前能否确认实质推进 |
|---|---|---|---|
| gCooL | node-node + node-community，另有 DeCA | 增加 community-level 任务及 encoder augmentation | 目标组织上有推进主张；公式未核实 |
| DCMSL | node-node + community-community，节点关系按社区加权 | 增加 node-community 任务及 encoder augmentation | 目标组织上有推进主张；公式未核实 |
| DPCAC | node-node + node-community + DeCA | 增加独立 community-level 任务及 encoder augmentation | 目标组织上有推进主张；公式未核实 |
| CSGCL | 社区强度调节 node-level InfoNCE 和增强 | 改为显式多层次对比任务 | 学习目标组织不同；实际效果未核实 |
| IGCL-CS | 社区作为主要对比单位，替代节点级负样本池 | EA-MGCL 声称保留 node-level 任务并加入社区任务 | 是否真正保留节点级负样本未知 |

EA-MGCL 值得保留的论文级贡献主张有两个：

1. 将 node-community 与 community-level 两种群体关系任务放进同一多任务框架，而不只是采用其中一种。
2. 通过 multi-layer information weighting aggregation 改变编码器的多层信息聚合方式。

但它们目前只能被称为作者提出的贡献，不能被称为已经通过消融证实的贡献。

尤其不能写成“EA-MGCL 已证明三个目标各自有效”“EA-MGCL 保留了标准节点负样本”或“EA-MGCL 不需要真实类别数”。这些结论都需要全文或源码。

---

## 4. 对方向二的重新判断

### 4.1 不同关系形式的覆盖程度

| 关系形式 | 已有直接研究 | 当前判断 |
|---|---|---|
| 节点对相似度/关系校准 | CaliGCL、NML-GCL、AUGCL 等 | 普通重加权和关系校准不构成空白 |
| 邻域多正样本 | N2N、HomoGCL 等 | 普通多正样本和邻域对齐已有先例 |
| 多 hop / 相对关系 | GSCL、RELGCL 等 | 不同形式仍有差别，但基本入口已有直接工作 |
| 节点—社区中心关系 | gCooL、DPCAC、EA-MGCL 主张 | 已有直接先例；类别数约束需逐篇核查 |
| 社区—社区跨视图对比 | DCMSL、EA-MGCL 主张 | 已有直接先例 |
| 社区强度调节节点对比 | CSGCL、DCMSL 等 | 已有直接先例 |
| 社区关系替代节点负样本 | IGCL-CS、Dual-Kernel GCCL、CL-GCL 等 | 已有直接先例，但不等同于保留传统节点负样本 |

### 4.2 “已有先例”不等于“已经解决”

本轮不采用“某种机制出现过，所以整个方向结束”的判断。

例如：

- gCooL 的节点—社区中心对比，不等于 DCMSL 的社区—社区对比。
- CSGCL 的社区强度调节，不等于增加独立的社区级对比目标。
- IGCL-CS 把社区作为主要对比单位，不等于保留节点级负样本的多层次 GCL。
- DPCAC 的 DeCA 社区结构约束，不等于社区—社区 InfoNCE。

这些机制具有真实差异，不能简单归为同一类。

但是，研究贡献也不能只依靠把已有机制重新组合。DCMSL 已经证明，自动社区划分、节点级负样本、社区级对比和联合优化可以共存；gCooL、DPCAC、CSGCL 又分别覆盖节点—社区对比、社区强度调节和结构约束。EA-MGCL 的三层目标主张进一步缩小了“多层群体关系联合学习”作为新方法入口的空间。

### 4.3 当前最值得投入的空间

本轮没有找到一个足够有依据、同时又能与上述工作清楚区分的具体剩余研究问题。

最接近的候选仍然是：群体关系如何真正改变节点级判别过程，而不是只额外增加一个群体损失。但 DCMSL 已经将社区成员关系引入节点级相似度权重，同时保留节点负样本；CSGCL 也已将社区强度引入节点级 InfoNCE。因此，不能再把这个概括性问题本身作为新的研究空白。

如果继续推进，就必须进一步提出一个有明确文献依据、并且不是现有机制简单组合的具体学习问题。目前还没有找到这样的依据。此时继续构思方法或启动实验，容易重新陷入反复调整关系形式和损失组合的低效过程。

### 4.4 最终建议

**建议结束方向二作为当前活跃研究候选。**

这里的“结束”有明确范围：

- 不表示节点关系学习已经被彻底解决。
- 不表示 EA-MGCL 已经完成全文和源码核验。
- 不表示以后不能借鉴社区、邻域或节点对关系机制。
- 表示当前不再为方向二寻找表面差异，也不进入方法设计和实验阶段。

EA-MGCL 如果后续获得全文和 ZIP 解包源码，可以补做一次定向机制核查，修订已有工作边界；但即使它最终满足所有任务约束，也不能仅凭这一点重新认定方向二存在创新空间。

---

## 5. 本轮记录的证据修订

1. 明确区分 gCooL 的 node-community centroid contrast 与 DCMSL 的 community-community pooled contrast，不能把二者都笼统称作社区级对比。
2. 明确区分 DPCAC 的 node-community contrast 与 DeCA 社区结构约束；公开实现没有独立的 community-community contrast。
3. 明确记录 DCMSL 是目前最清楚的任务适配先例：Leiden 自动社区划分、节点级负样本保留、社区池化跨视图对比、联合优化。
4. 补充 IGCL-CS 官方代码证据：其负候选主要在社区表示层面，不是传统节点级负样本池。
5. 对 EA-MGCL 的社区数量、正负样本、联合优化、冻结线性评价及消融结论全部标记为未核实，不以推测替代证据。
6. 对 DPCAC 公开代码的测试集模型选择问题作出说明；对 DCMSL 随评价调用重新生成随机划分的问题作出说明。

## 6. 资料链接

- [EA-MGCL 出版论文](https://doi.org/10.1016/j.neucom.2025.129650)
- [EA-MGCL SSRN 预印本](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4633298)
- [EA-MGCL 官方代码仓库](https://github.com/ZZY-GraphMiningLab/EA-MGCL)
- [gCooL 原论文](https://par.nsf.gov/servlets/purl/10332505)
- [DCMSL 官方代码](https://github.com/HanChen-HUST/DCMSL)
- [DPCAC 官方代码](https://github.com/elianafang/DPCAC_CSC)
- [CSGCL 原论文](https://www.ijcai.org/proceedings/2023/0229.pdf)
- [IGCL-CS 原论文](https://proceedings.mlr.press/v286/chen25a.html)
- [IGCL-CS 官方代码](https://github.com/chenx-hi/IGCL-CS)
- [CaliGCL 原论文](https://arxiv.org/abs/2503.14325)
- [RELGCL 原论文](https://ijcai.org/proceedings/2025/358)

---

## 7. 提交约束

本报告为本轮唯一新增文件。提交后需核对：
- 提交所在分支为 `phase2/direction-2`；
- 变更文件只有本报告；
- main、共享状态文件及文献索引未修改；
- 记录最终 commit SHA，并确认分支 HEAD 与提交一致。
