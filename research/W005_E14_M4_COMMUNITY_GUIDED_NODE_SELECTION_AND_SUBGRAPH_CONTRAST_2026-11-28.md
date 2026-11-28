# E14-M4：社区引导节点选择与社区—子图联合方法补强

> **当前GCL术语说明（2026-11-29）：** 本报告保留当轮研究记录。涉及节点级跨视图同一实例匹配时，当前统一称“节点实例对比”；“其他真实节点负样本”不表示已知语义异类。多视图、多尺度、多粒度和层次化按具体对象与结构分别理解，统一规则见[GCL术语与研究内容全面复审](W005_E_GCL_TERMINOLOGY_AND_CONTENT_AUDIT_2026-11-29.md)。

日期：2026-11-28  
分支：phase2/w005-e-group-learning  
轮次：第17轮  
状态：本轮证据核查完成；目标论文的完整机制仍未全部取得。**不进入正式方向内综合，不启动训练或选题。**

## 1. 本轮任务与证据原则

接续E14-M3的未完成项，优先核查MEDC、GCL-CCSE、M3SGCL的原文、作者代码及相关成熟方法。重点确认群体/子图到底改变了哪个学习对象、正负关系和训练目标；不把“使用community/subgraph”自动解释为独立群体损失，也不把Siamese自动解释为无负样本。

本轮将来源分为：
- **正式全文**：可以核对方法章节、公式和实验；
- **正式摘要/章节元数据**：只能确认作者公开摘要明确说出的机制；
- **二手摘要**：只作为线索，不当作作者原文的完整方法事实；
- **公开代码**：只说明跟踪代码实际写了什么；若缺少导入模块或与论文公式不一致，不把静态代码直接当成可运行复现。

## 2. MEDC：社区结构引导节点正负样本选择

论文：Yafang Li, Wenbo Wang, Guixiang Ma, Baokai Zu, KSEM 2023, LNCS 14117, pp.300–314，DOI 10.1007/978-3-031-40283-8_26。

### 正式来源确认
Springer正式章节摘要确认：MEDC使用Siamese network学习增强图视图中的节点表示，并引入deep clustering layer；潜在community structure帮助模型选择positive和negative node samples；作者在三个真实数据集上实验。正式参考文献表还列出MERIT（Jin et al., 2021）和GDCL（Zhao et al., 2021）。

### 机制边界
全文及可确认作者代码未取得，因此以下均未核实：community来自原图拓扑还是表示聚类；聚类数如何确定；正负节点如何选；同群节点是否排除出负池；是否存在独立community-level loss；Siamese的target更新和梯度路径；传统节点级实例负是否完整保留；真实类别数是否参与训练/调参；三数据集名称和冻结线性评价协议。

摘要的英文句子对positive/negative similarity的表述存在语义歧义，不能据此补写损失方向。

### 重要引用链
- MERIT的完整原文已在F分支核查。Siamese online/target与传统节点负样本可以并存：MERIT有跨网络InfoNCE和跨视图对比，其他真实节点仍进入负样本竞争。
- GDCL的完整研究已在B分支核查。其聚类关系参与负样本候选组织，仍有节点级对比目标；类别数、评价和代码边界见B分支GDCL主文档。

MEDC值得继续追踪的核心不是“它用了聚类”，而是潜在community membership如何转化为节点正负关系，以及是否在普通节点竞争之外形成了新的群体共同学习任务。当前只能定位为直接候选，不能判定已满足项目硬约束。

## 3. GCL-CCSE：社区与子图联合信息

论文：Dongqi Wang, Meiwen Tan, Zhicheng Gao, Tianqi Du, Dongming Chen, IJCNN 2025, pp.900–907，DOI 10.1109/IJCNN64981.2025.11227153。官方会议目录及作者主页确认题名、作者和页码。

### 可确认与二手信息
未取得IEEE全文或可确认作者代码。EurekaMag二手摘要称，该方法将community detection与subgraph auxiliary models结合，利用局部和全局结构；除node-level信息外还使用community-level、subgraph-level信息；使用random edge dropping、feature masking和GCN；通过community partitioning及subgraph sampling生成positive/negative samples；在四个数据集进行node classification，并做community/subgraph消融及subgraph size、community数量敏感性实验。

这些内容仅是二手摘要级证据，尚未由正式正文核对。尤其不能把它写成三个独立InfoNCE目标，也不能认定社区和子图分别编码或保留传统节点级负样本。

### 必须取得全文才能回答的问题
community partition算法及类数来源；子图中心、采样、成员重叠和动态更新；node/community/subgraph分别作为anchor、positive、negative还是只参与样本构造；各层级编码与损失；传统真实节点负样本是否仍在分母；多任务梯度如何更新共享编码器；最终节点表示及冻结线性读出；作者消融是否能分离各层级的实际增益。

### 与已有资产的关系
gCooL、DPCAC、CSGCL、IGCL-CS、Community-CL和GSC分别覆盖了社区关系参与节点学习、社区强度、社区结构压缩、节点/社区对比及局部子图整体比较等不同机制。它们不能被压成同一种“群体对比”。GCL-CCSE可能提供社区与子图的联合组织，但全文缺失使其具体新增任务仍不确定。

EurekaMag参考文献列出Graph-CoRe（2024）、SaaN 2L-GRL（2024）、SOLA-GCL（2025）等，可作为下一轮子图对象研究入口；GSC已在E2建立主文档，不重复建档。

## 4. M3SGCL：多尺度子图视图与Siamese学习

论文：Rende Hong, Kaibiao Lin, Binsheng Hong, Zhaori Guo, Fan Yang, Applied Soft Computing 182 (2025), Article 113608，DOI 10.1016/j.asoc.2025.113608。

### 正式摘要与引言确认
作者将框架分为三个模块：
1. Multi-scale sub-graph view generation：构造多个结构视图及sampled subgraph sets，提出high-order subgraph和global subgraph视图；
2. Siamese network：online encoder和target encoder处理不同子图视图，形成多尺度表示；
3. Multi-scale contrastive module：建立多个contrastive paths，以subgraph-level embeddings构造多尺度损失。

作者称该方法形成更多positive/negative sample pairs并降低对负样本的依赖；报告在五个真实数据集、10个基线上的node classification实验，并特别报告Wisconsin相对第二名提升19.76%。这属于论文报告，不应解释成19.76个百分点，也不能外推为同配属性图上的稳定收益。

### 仍未知的关键机制
high-order/global subgraph如何构造；子图成员集合的定义与重叠方式；各路径的anchor/positive/negative对象；是否保留传统其他真实节点负样本；target更新及多路径梯度；是否使用真实类别数；五个数据集和冻结线性评价协议；作者代码。全文和公式未取得。

### 对Siamese引用脉络的交叉核查
M3SGCL引言将Jin et al. (2021)的工作写作“MEIRT”，很可能指F分支已有完整资产MERIT，但参考文献表未取得，暂记为高置信度映射。MERIT不是完全negative-free：它结合自举式online/target关系与跨网络InfoNCE、跨视图对比，仍使用其他真实节点作为负样本。M3SGCL对MERIT的简述不能作为其负样本已被移除的证据；它对target network“过时/被忽略”的批评是作者动机，须以完整公式和消融判断。

M3SGCL还引用MPGCL（DASFAA 2023）。Springer摘要称MPGCL用相似性全局信息构建higher-order network，结合adaptive/random augmentation形成两视图，并以全局信息识别正样本。其公开代码可见PPR/GDC扩散与feature-KNN关系交集补边、online/target表示Top-k正样本及额外对齐损失；可见损失路径包含节点间对比项。但训练脚本导入的bgrl.bgrl源文件不在当前跟踪目录中，无法确认完整运行时实现。MPGCL是全局相似性引导正样本选择的引用背景，不是社区成员学习方法。

## 5. 复用GSC作为完整子图方法对照，不重复建档

GSC（ECCV 2022）已在E2有完整主文档及原文/代码核查。本轮复用它作为M3SGCL、GCL-CCSE的全文替代参照：
- 以中心节点采样固定大小的局部子图，成员可重叠，不做community partition；
- 同一中心的原始子图与生成子图构成正对，不同中心对应子图构成负对；
- 使用Wasserstein距离比较子图成员特征分布，Gromov-Wasserstein距离比较子图内部关系，并联合优化；
- 其负样本是其他中心节点的子图，不是传统全图节点级InfoNCE负样本，故不能作为满足本项目硬约束的直接方法。

E14-M4补核了公开仓库：只配置Cora，README运行命令与实际训练脚本名不一致；训练脚本按测试集准确率选择checkpoint，idx_val未用于选择。现有主文档还记录了代码损失输入与论文概率公式、GWD运输计划等实现差异。它可帮助理解“子图作为整体比较对象”，但不能把其作者表格当作严格无泄漏复现实验。

## 6. 横向比较：不同方法的群体对象和负样本角色

| 方法 | 群体/子图对象 | 参与学习的方式 | 传统真实节点负样本 | 证据状态 |
|---|---|---|---|---|
| MEDC | 潜在community成员关系 | 指导节点positive/negative选择 | 未知 | Springer摘要与参考文献 |
| GCL-CCSE | community与sampled subgraph | 二手摘要称共同生成positive/negative samples，并加入多粒度信息 | 未知 | 官方题录＋二手摘要 |
| M3SGCL | high-order/global subgraph sets | online/target多尺度表示与subgraph-level多路径损失 | 未知 | 正式摘要/引言/章节片段 |
| GSC | 中心节点局部子图 | 同中心原始/生成子图为正，不同中心子图为负；WD/GWD | 否，只有子图对比 | 正式全文＋公开代码，代码评价边界明确 |
| GDCL | 表示聚类形成的伪类别 | 聚类关系调整节点负样本候选，联合节点对比/聚类目标 | 是 | B分支完整主文档；类数/评价边界另有记录 |
| MERIT | 节点跨视图、online/target | 自举路径＋跨网络/跨视图对比 | 是 | F分支完整主文档 |
| MPGCL | 全局相似性关系与Top-k节点 | 高阶图、正样本扩展及节点对比 | 可见代码路径包含节点对比；仓库不完整 | 正式摘要＋部分代码 |

## 7. 本轮独立判断与尚未解决的问题

本轮三个目标论文并不是同一种机制：
- MEDC重点是潜在community关系指导节点样本选择；
- GCL-CCSE从二手证据看同时涉及community和subgraph样本组织；
- M3SGCL重点是多尺度子图视图及Siamese多路径学习，尚无证据证明它使用显式社区划分；
- GSC提供完整的子图整体比较方式，但不保留传统节点负样本；
- GDCL、MERIT、MPGCL分别提供聚类引导节点负样本、Siamese节点对比、全局相似性引导正样本的成熟参照。

**当前仍没有取得一篇同时完整核实以下条件的直接方法：普通图节点级预训练、明确的community/subgraph共同学习任务、保留传统真实节点负样本、不依赖真实标签/类别数、冻结节点表示线性分类。** 这是证据缺口，不是方向不存在或已被否定的结论。

## 8. 下一轮E14-M5安排

继续开放扩展，不进入综合。沿GCL-CCSE引用链优先核查Graph-CoRe（2024）、SaaN 2L-GRL（2024）及SOLA-GCL（2025）；先判断其学习任务是节点级、图级还是仅把子图作为计算单元，再决定是否精读。GSC已研究，不重复。继续寻找MEDC、GCL-CCSE、M3SGCL的新正文或作者代码入口，但不重复访问已确认受限的同一来源。

重点围绕：子图成员如何形成；子图之间如何建立正负关系；community与subgraph是否承担不同任务；其他真实节点负样本怎样与群体/子图对象共同参与优化；群体/子图任务怎样影响最终冻结节点表示。新论文不限于上述三篇引用，也不预设增强、池化或社区检测为主线。

本轮不新增方法主文档：GSC、GDCL、MERIT均复用既有E/B/F资产；本分支仍为46份方法文档。E14-M4完成的是一次有边界的证据补强，不代表E方向覆盖充分。