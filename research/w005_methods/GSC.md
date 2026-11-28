# GSC — Generative Subgraph Contrast for Self-Supervised Graph Representation Learning
ECCV 2022, Han et al.; DOI 10.1007/978-3-031-20056-4_6. [正式原文](https://www.ecva.net/papers/eccv_2022/papers_ECCV/papers/136900090.pdf)、[补充材料](https://www.ecva.net/papers/eccv_2022/papers_ECCV/papers/136900090-supp.pdf)、[arXiv](https://arxiv.org/abs/2207.11996)、[作者代码@ecb41ab](https://github.com/yh-han/GSC/tree/ecb41abebbfa0147c10d5731b5e2e3628e3152a0)。W005-E R2。**完整机制已核（原文§3–4、Fig1、Eq1–12、Tables1–3及公开转导主代码；归纳任务代码、原始运行未核）**。核原文截图索引5、8、10–12页。与[FOSSIL](FOSSIL.md)为直接发展关系，不是共同默认底座。

## 研究目的与完整学习流程
已有节点—子图和子图对比方法往往用读出向量或固定增强。作者希望对比保留局部成员特征和成员关系的子图，并通过可学习生成改变视图。
1. 输入A/X，用GNN在全图编码得到H。转导代码两层GCN(输入→2d→d)，每层激活；没有GRACE投影头。按中心节点采样固定k个节点（含中心）的BFS邻域；同一节点可能属于多个重叠子图，不是社区划分。
2. 用每个节点的邻域H与学习的注意力权形成插值表示Hhat；每个子图成员都有对应生成成员。原图子图含真实邻接及H；生成子图以生成Hhat的两两余弦定义内部关系。代码GATConv(add_self_loops=False)直接作用在全图H上，再索引子图成员。生成图不等同于均值池化，不是预测/重建任务。
3. 同中心原始/生成子图正；异中心子图负，论文每个anchor两个（原始、生成）。WD匹配跨子图节点特征，代价exp(-cos/tau)；GWD比较子图内关系经匹配后的差异，原子图关系用exp(-A/tau)，生成侧用exp(-cos(Hhat,Hhat)/tau)。节点质量均匀；WD及GWD均以运输矩阵表示成员间匹配。原文Eq7/11对距离指数分别做正负二元对比，Eq12以0.5/0.5组合WD、GWD两损失。不是全图真实节点InfoNCE；论文所谓WD node contrast仍是节点集合之间的距离。
4. 编码器和生成器共同Adam更新；一个节点经其所属多个子图及作为其他节点邻居接受梯度。最终冻结原图GCN H，用独立线性分类器；生成器和子图匹配不参与最终读出。采样/OT开销随子图大小和数量改变，不能用均值解释全部行为。

## 实际代码核查与边界
静态读取[model.py](https://github.com/yh-han/GSC/blob/ecb41abebbfa0147c10d5731b5e2e3628e3152a0/model.py)、[train_gene_ot.py](https://github.com/yh-han/GSC/blob/ecb41abebbfa0147c10d5731b5e2e3628e3152a0/train_gene_ot.py)、[function.py](https://github.com/yh-han/GSC/blob/ecb41abebbfa0147c10d5731b5e2e3628e3152a0/function.py)。
- 实际原图GCN含自环，GAT生成去自环。中心torch.randint有放回，按子图位置排除自身负索引而非按真实中心ID，重复中心可能被作为负。sub_sam中neighs别名与-=会原地修改adj_lists，采样不是严格固定原图BFS；扩邻域有迭代上限。未实测这些差异的影响。
- 正负子图批次构造后对WD与GWD都用BCEWithLogitsLoss，输入为exp(-wd/.01)、exp(-gwd/.1)，与论文Eq7/11直接log(exp(...))及log(1-exp(...))不同。WD代价经全批min+0.1 range阈值截断；OT_batch迭代可微，无detach。GWD的原侧使用阈值后的真实邻接指数代价，另一侧无论是真实或生成负子图均使用表示余弦代价；内部GW_batch得到gamma与Cgamma，虽返回gamma.detach()，调用者最终计算trace(Cst^T T_wd)，Cst是Cgamma且仍在计算图内，最终结构项显式使用WD运输计划而非仅用独立GWD最优计划；这也表明不能简单声称作者代码属性/结构完全独立匹配。GSC论文§4.2亦明确说WD和GWD共享参数T；因此FOSSIL对原方法分开计算的概括应理解为两种距离各自进入对比损失，而不是两种匹配完全独立。实际GSC实现已有耦合。
- 类数只设置下游LogReg，不进入预训练loss/模型输出维度；训练图形状用data.y.shape[0]仅节点数。真实负子图并非传统节点负池，故不符合本项目严格最终方法约束。不能把它直接命名为合规节点GCL。
- **评价的重要边界**：训练每10epoch用5次线性评估的测试平均accuracy决定bestacc并保存encoder checkpoint；val嵌入虽计算但未用于选择。结束加载best test checkpoint再评估50次。明确违反本项目测试隔离。不得将作者公开脚本结果当独立盲测。论文声称冻结线性评价，但无法由现有证据推定论文全部表格一定采用该脚本；若复用须锁定epoch或预定验证选择。代码未运行。

## 作者实验与可发展价值
Table1作者Cora/CiteSeer/PubMed 84.6/73.7/82.1；Table2三图生成+readout 83.6/72.0/78.5，扰动+OT 84.1/72.3/80.4，生成+OT 84.6/73.7/82.1。Table3 BFS对比重要性分数、随机游走在三图均较优。属于作者协议，不能把全部收益归于OT或直接外推到保留节点负的框架。作者代码的测试选择需明确对照。
独立分析：子图整体比较不强迫每个成员对应固定节点身份；与HomoGCL邻居多正、gCooL社区中心不同，能对重叠群体的内部关系施加学习作用。不过子图身份与语义类别不同、重叠/同类子图负可能冲突；结构模式区别未必改善线性分类。保留原成员比较思想，而非默认迁移昂贵OT、可学习增强或几何技术。直接后续[FOSSIL](FOSSIL.md)恢复传统真实节点对比并联合群体任务，是更匹配项目的完整发展例子。无Suitable新结果、未训练、未定题。


## E14-M4补充：仓库可复现范围复核（2026-11-28）

进一步核对[作者代码仓库](https://github.com/yh-han/GSC/tree/ecb41abebbfa0147c10d5731b5e2e3628e3152a0)的文件树：
- README给出的运行命令为train.py，但当前跟踪文件中实际训练脚本是train_gene_ot.py；config.yaml只配置Cora，训练脚本也只加载Planetoid数据。因此公开仓库不能直接复现论文报告的五个数据集。
- 训练脚本的test函数接收idx_val但没有用它选择checkpoint；每隔若干epoch根据idx_test上的准确率更新bestacc并保存模型。这是测试标签参与预训练checkpoint选择，违反本项目的测试隔离要求。论文声称的冻结线性评价与当前公开脚本的测试选择必须分开描述。
- 该发现补充了本主文档已有的BCEWithLogitsLoss输入形式与论文Eq.7/11概率损失表达不一致、GWD最终计算使用WD运输计划等代码—论文差异。它们是静态代码核查，不是运行复现结论。

E14-M4将GSC复用为“局部子图作为对比对象”的完整文献参照，不重复建立第二份主文档。它仍不满足传统节点级负样本要求。

## E14-M4补充：代码仓库范围（2026-11-28）
README给出的运行命令与当前跟踪脚本名不一致；当前目录只有train_gene_ot.py，config.yaml只配置Cora，不能直接复现论文全部五个数据集。训练脚本的test函数接收idx_val但没有用它选择checkpoint，而是按idx_test准确率更新bestacc并保存模型。该细节强化了主文档已记录的测试标签泄漏边界；不应把公开脚本结果视为无泄漏的冻结线性评价。
