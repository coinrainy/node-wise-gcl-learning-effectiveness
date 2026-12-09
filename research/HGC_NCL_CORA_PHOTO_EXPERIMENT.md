# HGC-NCL：Cora 与 Amazon Photo 实验执行说明

- 方法：HGC-NCL v1.1
- 数据集：仅 Cora、Amazon Photo
- 下游划分：两个数据集均采用 1:1:8（10% train / 10% validation / 80% test）
- 目标：检验 HGC-NCL 的群体关系组织、成员筛选和困难负样本学习是否能改善冻结节点表示
- 执行者：Codex
- 配套方法文档：\`research/HGC_NCL_METHOD.md\`

---

## 1. 本轮实验范围

本轮只针对 HGC-NCL，不开展宽泛基线比较。

**必须完成：**

1. Cora 和 Amazon Photo 的数据核对与 1:1:8 划分；
2. 两个数据集的群体层次离线诊断；
3. 双向成员关系与近/远候选池诊断；
4. HGC-NCL 小规模试运行和有限非核心参数调整；
5. HGC-NCL 正式多随机种子实验；
6. 记录足够的中间结果，供后续方法调整。

**本轮不做：**

- 不增加 PubMed、CiteSeer、WikiCS、Coauthor 等其他数据集；
- 不实现或训练 GRACE、ProGCL、AUGCL、E2Neg 等独立基线；
- 不开展大规模模型结构搜索；
- 不做节点聚类、检索等无关下游任务；
- 不增加新的损失、辅助预测任务或额外群体网络；
- 不为了凑齐实验而生成大量低价值消融；
- 不自行设定准确率达标线。用户有自己的结果标准，Codex 只需完整、客观地报告结果。

如需验证某个核心部件，只做本文第 10 节列出的少量方法内对照。

## 2. 执行前检查

开始编码前：

1. 阅读完整的 HGC-NCL 方法文档。
2. 检查当前实验工作区和已有数据加载代码，确认 Cora、Amazon Photo 的来源、预处理方式和版本。
3. 保留已有可复用代码，不重建无关项目，不覆盖其他实验。
4. 确认当前工作区的运行环境、PyTorch、PyG、igraph/leidenalg、scikit-learn 版本。
5. 先完成离线群体和成员关系诊断，不要一开始就启动所有正式训练。

如现有数据与本文统计不一致，先报告节点数、原始边数、对称化去重后的无向边数、特征维度及差异原因，不要静默替换数据版本。

本轮所有训练、日志和模型文件保存在实验工作区，不要把大型 checkpoint、embedding 或逐 epoch 日志提交到研究主仓库。

## 3. 数据集与划分

### 3.1 数据集

| 数据集 | 节点数 | 无向边数（常见统计） | 特征维度 |
|---|---:|---:|---:|
| Cora | 2,708 | 5,429 | 1,433 |
| Amazon Photo | 7,650 | 119,081 | 745 |

边数可能因数据加载器保存双向 edge_index 而显示为两倍。必须同时记录原始 edge_index 数量和去重对称化后的无向边数量。

### 3.2 1:1:8 划分

两个数据集统一采用：

- 10% 训练标签；
- 10% 验证标签；
- 80% 测试标签。

按总节点数，目标数量为：

| 数据集 | Train | Validation | Test |
|---|---:|---:|---:|
| Cora | 271 | 271 | 2,166 |
| Amazon Photo | 765 | 765 | 6,120 |

使用分层随机抽样，尽可能保持各类别在三个子集中的比例。可先分层抽取 20% 作为 train+validation，再将这 20% 等分为 train 和 validation；最终必须检查总数严格符合上表。

### 3.3 无监督预训练与标签边界

这是传导式无监督节点表示学习：

- 预训练使用完整图的无标签节点属性和图结构，包括 train、validation、test 节点；
- 预训练不得读取标签、类别数量或标签派生信息；
- 1:1:8 划分只用于下游线性评估；
- 训练标签用于拟合线性分类器；
- validation 标签用于选择线性分类器正则化参数，以及按预先规定的方式选择 checkpoint/非核心参数；
- test 标签只能在配置锁定后用于最终报告，禁止参与任何超参数、群体划分、成员阈值、checkpoint 或训练轮数选择。

**不得在训练日志、候选选择代码或群体预处理代码中读取 test 标签。**

### 3.4 随机种子

使用不同用途的独立种子：

- 开发调参 split seeds：100、101、102；
- 正式评估 split seeds：0–19；
- model seed、augmentation seed、Leiden seed 分开设置并写入配置。

调参阶段的 3 个开发种子与正式 20 个种子分开。最终参数锁定后，在正式 20 个种子上重新运行。

所有方法内对照使用相同的 split seeds 和 model seeds。

## 4. 数据预处理

### 4.1 图结构

- 将图对称化；
- 去除重复边；
- 社区发现前移除自环；
- 保留孤立节点；
- GCN 输入时再添加自环；
- 两个视图的边删除必须以无向边为单位对称执行。

### 4.2 节点属性

保存两种属性形式：

1. GCN 输入：采用统一的行归一化特征预处理；
2. 成员关系：对原始属性行 L2 归一化，计算余弦相似度。

如果某个节点属性向量全零，记录数量并按安全方式处理，不得产生 NaN。

不要使用标签做特征选择、特征排序或特征过滤。

## 5. 群体层次与成员关系参数

群体层次由原始拓扑构造，属性只用于成员关系判断。

### 5.1 Leiden 初始搜索范围

| 参数 | Cora | Amazon Photo |
|---|---|---|
| 父群体 resolution 候选 | 0.5、0.75、1.0 | 0.5、0.75、1.0 |
| 子群体 resolution 候选 | 1.0、1.25、1.5 | 1.0、1.5、2.0 |
| 最小子群体规模 | 10 | 20 |
| 每个候选配置 Leiden 重复次数 | 5 | 5 |
| 划分稳定性参考 | median pairwise ARI ≥ 0.6 | median pairwise ARI ≥ 0.6 |

这些是小范围结构搜索起点，不是已知最优值。

**分辨率选择不得使用下游标签或线性分类准确率。** 使用以下无监督统计：

- 两两 ARI 中位数；
- 社区规模分布；
- singleton/过小社区比例；
- 成功形成稳定子群体的节点覆盖率；
- 社区划分结构质量。

若父群体无法稳定细分，则将其作为终端群体，不强行制造子群体。小型 residual 子社区保留节点，但不作为近竞争候选群体。

如果所有候选分辨率都无法形成稳定且有实际覆盖率的层次，停止正式训练并报告，不得通过读取标签或不断提高分辨率强行得到层次。

### 5.2 成员关系

固定初始设置：

| 参数 | Cora | Amazon Photo |
|---|---:|---:|
| 每个群体参考成员上限 | 32 | 32 |
| Bootstrap 次数 | 100 | 100 |
| 群体对平均支持阈值 | 0.55 | 0.55 |
| 群体对 bootstrap 95% CI 下界 | > 0.50 | > 0.50 |
| 节点双向支持阈值 | 0.55 | 0.55 |

实现必须遵循方法文档中的 pairwise-rank 定义：

- 对 A 中节点，比较它对 A 内部参考成员与 B 参考成员的属性相似度排序；
- 对 B 中节点反向计算；
- 群体对整体支持通过后，具体节点对还必须满足双向节点支持；
- Bootstrap 以成员节点为重采样单位，不能把共享节点的所有成对比较当成独立样本。

成员关系计算应尽量缓存，避免每个 epoch 重复计算。参考成员抽样固定并记录随机种子。

阈值 0.55 是方法第一版的默认值。只有在候选覆盖率明显异常时，才允许做小范围敏感性检查（0.50、0.55、0.60）；不得通过测试集结果选择阈值。主结果仍需清楚标明使用的阈值。

### 5.3 候选池

- Near pool：同一父群体下、通过群体对和双向成员核查的兄弟子群体成员。
- Far pool：其他父群体中的普通随机候选，不宣称这些节点都是真实语义负样本。
- 同一细粒度子群体成员不作为负样本，也不自动作为额外正样本。

每个锚点预先构造固定候选 reservoir：

- Near reservoir 上限：128；
- Far reservoir 上限：128；
- 采用群体覆盖的候选预抽样；
- 候选 ID 固定，训练时只更新当前表示困难程度及最终入选集合。

候选 reservoir 上限属于计算设置，可以在 128/256 范围内按内存和速度调整，但必须记录。

## 6. 模型与训练初始参数

### 6.1 共同模型结构

| 配置 | 初始值 |
|---|---|
| Encoder | 两层 GCN |
| Hidden dimension | 256 |
| Encoder output dimension | 256 |
| Activation | ReLU |
| Projector | 两层 MLP，256 → 256 → 256 |
| Optimizer | Adam |
| Weight decay | 1e-5 |
| Encoder dropout | 0.0（允许有限搜索） |
| Contrastive objective | Symmetric InfoNCE |
| Final embedding | 冻结 GCN encoder 输出 h，不使用 projector 输出 |

两个数据集使用同一模型结构，避免将网络结构差异混入数据集参数。

### 6.2 数据集初始参数

| 参数 | Cora | Amazon Photo |
|---|---:|---:|
| Learning rate | 5e-4 | 5e-3 |
| Temperature | 0.4 | 0.3 |
| Edge drop view 1 | 0.15 | 0.20 |
| Edge drop view 2 | 0.20 | 0.30 |
| Feature mask view 1 | 0.15 | 0.10 |
| Feature mask view 2 | 0.20 | 0.15 |
| Maximum epochs | 1,000 | 2,000 |
| Warm-up ratio | 10% | 10% |
| Negative budget M | 32 | 32 |
| Near/Far initial quota | 16/16 | 16/16 |

这些初始值参考了 GRACE/GCA、ProGCL、HPoolGCL 及其他节点级 GCL 论文的常见设置，但不直接复制某篇论文的完整参数。不同方法的编码器、损失和数据预处理不同，参数只能作为搜索起点。

### 6.3 有限的非核心参数搜索

用户允许 Codex 对非核心设置进行有限调整，以获得更好的验证表现。搜索必须有上限，不能无限试参。

建议范围：

| 参数 | Cora 候选 | Amazon Photo 候选 |
|---|---|---|
| Learning rate | 1e-4、5e-4、1e-3 | 1e-3、5e-3、1e-2 |
| Temperature | 0.2、0.3、0.4、0.5 | 0.2、0.3、0.4、0.5 |
| Weight decay | 0、1e-5、1e-4 | 0、1e-5、1e-4 |
| Hidden dimension | 128、256、512 | 128、256、512 |
| Encoder dropout | 0、0.2、0.5 | 0、0.2、0.5 |
| Edge drop 强度 | 0.10–0.20 | 0.15–0.35 |
| Feature mask 强度 | 0.10–0.25 | 0.05–0.20 |
| Negative budget | 32、64、128 | 32、64、128 |
| Near quota ratio | 0.25、0.50、0.75 | 0.25、0.50、0.75 |
| Warm-up ratio | 0.05、0.10、0.20 | 0.05、0.10、0.20 |

执行要求：

- 每个数据集最多测试 6 组非核心配置；
- 使用 3 个开发种子评估；
- 以 validation linear-probe 表现选择配置；
- 记录全部候选配置及结果，不能只保留最优结果；
- 选定后冻结配置，再运行正式 20 个种子；
- 不得根据 test accuracy 选参数或 checkpoint。

如果算力有限，优先调整 learning rate、temperature、edge/feature augmentation 和 negative budget；不要为了微小差异进行大规模搜索。

## 7. 训练细节

### 7.1 Warm-up

前 10% 训练轮次，在已构造的 Near/Far candidate reservoir 中随机选择负样本，不按表示相似度排序。

预热后：

- 计算跨视图平均相似度；
- 按方法文档进行困难程度排序；
- 先保证不同竞争群体覆盖，再按困难程度补足预算。

群体划分和成员资格不随训练更新；当前表示和最终选出的负样本可以每个 epoch 更新。

### 7.2 负样本预算

初始总预算 M=32，Near/Far 各 16。

- 某一池候选不足时，将剩余名额转给另一池；
- 不强制凑满预算；
- 当合格候选总量少于 8 时，才允许从不同父群体普通随机回退；
- 每个锚点记录真实入选数量和回退标记；
- 不得把同一子群体成员静默加入负样本以凑数。

### 7.3 损失

严格按方法文档使用单一对称节点级 InfoNCE。不得擅自增加群体级损失、成员投票损失、额外重建损失或辅助分类目标。

### 7.4 Checkpoint

- 按固定间隔计算冻结线性 probe；
- validation accuracy 用于选择 checkpoint；
- 如使用 validation 选择 checkpoint，必须记录选中 epoch；
- test 仅在所有配置锁定后用于最终评价；
- 同时保留固定最后 epoch 的结果，便于检查 checkpoint 选择是否带来明显差异。

## 8. 线性评估

预训练完成后：

1. 冻结 GCN encoder；
2. 使用原始完整图生成节点表示；
3. 不向 encoder 反向传播；
4. 使用训练标签拟合 L2 Logistic Regression；
5. 使用 validation 选择分类器正则化参数；
6. 配置锁定后在 test 上报告最终指标。

建议 Logistic Regression 的 C 搜索范围：

\[
C\in\{10^{-4},10^{-3},10^{-2},0.1,1,10,100\}
\]

对冻结表示进行行 L2 归一化；是否进一步标准化作为固定预处理决定，不得按 test 结果改变。

主要报告：

- Test Accuracy；
- Test Macro-F1；
- Validation Accuracy；
- 选中的 C；
- 选中的 encoder checkpoint epoch。

最终 20 个种子报告 mean ± std。用户自行判断结果是否达到预期，本实验文档不设准确率达标阈值。

## 9. 执行阶段与运行预算

### 阶段 A：离线诊断（不训练 GNN）

仅对 Cora 和 Amazon Photo：

- 核对数据；
- 生成并保存 1:1:8 splits；
- 搜索少量 Leiden 结构配置；
- 计算群体稳定性；
- 计算群体对和节点双向成员支持；
- 构造 Near/Far candidate reservoir；
- 输出候选覆盖率与成员关系分布。

如果稳定层次无法形成，或绝大多数锚点没有可用近竞争候选，先停止并报告诊断，不要直接启动完整训练，也不要自行增加复杂模块。

### 阶段 B：有限试运行与非核心调参

- 每个数据集最多 6 组配置；
- 使用开发 seeds 100、101、102；
- 只运行 HGC-NCL；
- 使用 validation linear probe 选择非核心配置；
- 保存每一组配置和结果。

不需要实现 GRACE、ProGCL 等其他方法。

### 阶段 C：正式 HGC-NCL 运行

- 两个数据集分别使用冻结后的最佳非核心配置；
- 正式 split seeds 为 0–19；
- 每个 seed 独立初始化模型和图增强；
- 群体划分与成员关系预处理使用固定配置和固定随机种子，避免模型 seed 改变群体层次；
- 保存每次运行的 checkpoint、embedding 和完整诊断日志。

### 阶段 D：必要的最小方法内对照

只有完整方法完成且日志正常后，再运行以下三种简化版本。每个版本先用 5 个正式 split seeds 即可：

| 版本 | 变化 | 要回答的问题 |
|---|---|---|
| HGC-no-member | 保留父子群体，但不做双向成员关系核查 | 成员属性证据是否有用 |
| HGC-random | 保留合格候选池，但在池内随机选择，不按困难程度排序 | 困难负样本选择是否有用 |
| HGC-no-coverage | 保留合格候选池和困难排序，但不做群体覆盖，直接全局选最困难节点 | 群体覆盖是否减少重复负向信号 |

这些是 HGC-NCL 的内部诊断，不是额外方法基线。若完整方法尚未形成足够候选或训练不稳定，先不做这些对照。

## 10. 必须记录的内容

记录的目的不只是复现实验，还要让后续能判断 HGC-NCL 哪个环节需要调整。不能只保存最终 accuracy。

### 10.1 数据和运行环境

每个数据集记录：

- 数据来源和版本；
- 节点数、原始边数、对称去重后的无向边数；
- 特征维度、孤立节点数、度数分布；
- 特征归一化方式；
- split seed、model seed、augmentation seed、Leiden seed；
- Python、PyTorch、PyG、igraph/leidenalg、scikit-learn 版本；
- GPU 型号、显存、训练耗时。

### 10.2 群体结构诊断

保存：

- 父群体数、子群体数、terminal parent 数；
- 每个群体的规模；
- 子群体规模的均值、中位数、分位数；
- residual 节点比例；
- 成功细分节点比例；
- 各 Leiden 候选分辨率的 median ARI；
- 各父群体的 child partition 稳定性；
- 每个锚点的兄弟群体数量。

### 10.3 成员关系诊断

保存：

- 群体对 D(A,B) 的分布；
- bootstrap 置信区间；
- 双向节点支持 q 的分布；
- 群体对通过率；
- 节点对双向通过率；
- 每个锚点的近竞争候选数量；
- 没有近竞争候选的锚点比例；
- 不同群体规模下的通过率。

这部分可以帮助判断成员阈值过严、群体划分过细，还是属性关系本身无法支持当前设计。

### 10.4 负样本组织诊断

按 epoch 记录聚合统计：

- Near/Far candidate 数量；
- Near/Far 实际入选数量；
- 每个锚点实际负样本数；
- 候选不足和随机回退比例；
- 每个锚点覆盖的近竞争子群体数；
- 覆盖的远竞争父群体数；
- Near/Far 困难程度相似度的均值、中位数、P90；
- 入选候选的重复率；
- 不同 epoch 之间负样本集合变化比例。

固定抽取 128 个诊断锚点，每隔 25 个 epoch 保存其候选 ID、入选 ID、成员支持分数和困难程度。无需保存所有节点、所有 epoch 的完整负样本 ID，以免产生过大的文件。

### 10.5 训练稳定性

每个 epoch 或固定间隔保存：

- total InfoNCE loss；
- positive similarity；
- near negative similarity；
- far negative similarity；
- gradient norm；
- encoder embedding norm；
- embedding dimension-wise standard deviation；
- learning rate；
- epoch time；
- GPU memory peak。

这些指标用于识别表示塌缩、训练不稳定、困难负样本过强或远负样本占主导等情况。

### 10.6 下游评估

每个 seed 保存：

- validation accuracy；
- test accuracy；
- validation/test Macro-F1；
- selected C；
- selected checkpoint epoch；
- 最终冻结 embedding 的保存位置。

最终生成两个数据集各自的 20-seed 汇总表，报告 mean、std、median、min、max。不要只保留最高 seed。

## 11. 建议输出目录

在实验工作区创建独立结果目录，不覆盖其他实验：

~~~text
outputs/HGC_NCL/
  configs/
    cora.yaml
    amazon_photo.yaml
  splits/
    cora/
    amazon_photo/
  groups/
    cora/
      assignments.npz
      group_stats.json
      group_pair_support.csv
    amazon_photo/
      assignments.npz
      group_stats.json
      group_pair_support.csv
  runs/
    cora/
      seed_00/
        config.yaml
        train_log.csv
        epoch_diagnostics.csv
        member_support_summary.json
        candidate_pool_summary.json
        selected_negatives_diagnostic.npz
        best_encoder.pt
        final_embeddings.pt
        linear_eval.json
    amazon_photo/
      seed_00/
        ...
  ablations/
  summaries/
    cora_summary.csv
    amazon_photo_summary.csv
    combined_summary.csv
    HGC_NCL_EXPERIMENT_REPORT.md
~~~

实际目录可以按现有项目结构调整，但必须保留相同的信息。大体积 checkpoint 和 embedding 不要提交到研究主仓库。

## 12. Codex 最终需要交付的报告

Codex 完成后，报告应回答：

1. Cora 和 Photo 是否形成了稳定的父子群体？
2. 两个数据集有多少节点能够进入近竞争候选池？
3. 双向成员关系筛选是否过严或过松？
4. 每个锚点实际获得多少 Near/Far 候选和负样本？
5. 回退比例是多少，是否有大量锚点没有近竞争候选？
6. 困难程度排序是否确实让近竞争池中更难的候选进入训练？
7. 训练是否稳定，有无表示塌缩或梯度异常？
8. 20 个种子的 Accuracy 和 Macro-F1 均值、标准差是多少？
9. 最优非核心参数是什么，搜索过哪些配置？
10. 哪些中间诊断结果提示下一步应优先调整群体划分、成员关系、负样本预算还是训练参数？

**不要自行判断是否达到用户心中的目标数值，也不要用测试集结果继续调参。** 如结果不理想，提供证据和可定位的问题，不要静默修改方法核心后重新报告为同一个 HGC-NCL 版本。

## 13. 对核心方法的保护

Codex 可以优化非核心训练参数和实现效率，但以下定义不能未经说明而改变：

- 父子群体只从原始图拓扑构造；
- 近竞争群体来自同一父群体下的兄弟子群体；
- 近竞争候选必须通过群体对支持和节点双向成员关系核查；
- 困难程度由当前表示相似度决定；
- 远竞争候选来自其他父群体，作为普通背景负样本；
- 代表性选择优先覆盖不同竞争群体；
- 使用单一对称节点级 InfoNCE；
- 最终评价冻结 GCN encoder 输出。

如果实现中发现上述定义存在数学、工程或数据适配问题，先把问题、证据和最小修正方案写入报告，再等待确认；不要通过新增模块或更换核心机制来追求更高分数。
