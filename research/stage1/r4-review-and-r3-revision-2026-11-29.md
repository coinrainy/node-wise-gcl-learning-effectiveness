# W005阶段1 R4独立反向审查：与R3对照、事实核验及修订决定

日期：2026-11-29  
分支：phase2/w005-open-gcl  
来源：用户提交的《W005阶段1 R4：总体GCL研究认识独立反向审查》完整报告  
状态：**R4审查完成；R3已形成修订版；阶段1完成状态待用户确认。**

## 1. 总体判断

R4是一份有实质内容的独立反向审查报告，不只是重复R3的六环节分析。它补充了R3尚未展开的具体学习方式：负样本自由的bootstrap/正样本学习、特征相关性约束、local-global互信息、节点—属性比较，以及超图节点—群体—成员三方向对比。

R4与R3在“GCL不能简化为节点实例InfoNCE”“B/E/F是互补入口”“完整方法需要追踪对象、目标、梯度和readout”等方面结论一致。这种重合本身不代表路径依赖，因为两个报告读取的是同一批原始研究资产，且这些结论有具体方法支持。R4报告自述未阅读R1–R3；仅凭报告文本不能证明对话过程是否完全遵守，但其新增内容足以构成独立审查意见。

**结论：R3主线保留，吸收R4新增认识，并修正R4自身的少数术语和实现表述。**

## 2. R3与R4的实质对照

| 内容 | R3初稿 | R4新增或推进 | 处理 |
|---|---|---|---|
| 完整方法理解 | 从观察、表示、关系、目标、更新到readout | 继续强调对象和比较关系，并增加更多具体方法 | 保留R3主线 |
| 负样本自由学习 | 概念上提到非对比自监督和教师—学生 | BGRL、AFGRL、CCA-SSG三种不同方式 | 纳入修订版，并区分严格GCL与邻近图SSL |
| 节点—全局学习 | 有全局摘要对象，但代表案例较少 | DGI、MVGRL及corruption负patch | 纳入修订版 |
| 节点—属性学习 | 没有具体方法案例 | GRASS的node-attribute inclusion/non-inclusion | 纳入修订版，单独于超图/高阶对象 |
| 高阶群体 | 已有群体和子图，但未展开超图 | TriCL的node/group/membership三方向目标 | 纳入修订版 |
| 群体成员参与 | 有逐成员、聚合、集合匹配等认识 | PASCAL作为“高阶成员信息影响节点表示，但不一定形成高阶比较任务”的对照 | 纳入修订版 |
| 证据边界 | 强调论文、代码、实验分开 | 新增若干代码差异及事实分歧 | 保留，并指出R4引文需补齐 |

R4没有推翻R3的完整学习过程认识，也没有建立一个必须替代R3的唯一分类。它主要扩充了R3尚未充分具体化的学习方式。

## 3. R4新增学习方式的原始证据核验

### 3.1 BGRL、CCA-SSG、AFGRL：不是一种“去掉负样本”的统一方法

- **BGRL**：两个增强图视图分别进入online和target网络；online预测target表示，target通过EMA更新，不需要显式负样本。原文：[ICLR 2022论文](https://misovalko.github.io/publications/thakoor2022bootstrapped.pdf)。
- **CCA-SSG**：两个增强视图经GNN编码，优化跨视图特征相关性并抑制不同特征维度之间的相关性；不使用负样本。原文明确将其与instance-level contrastive methods区分，因此应作为邻近的非对比图自监督方法，而非不加限定地归为严格pairwise GCL。[NeurIPS 2021论文](https://proceedings.neurips.cc/paper_files/paper/2021/file/00ac8ed3b4327bdd4ebbebcb2ba10a00-Paper.pdf)。
- **AFGRL**：不依赖随机图增强，通过局部结构邻居与全局语义候选形成正向对象集合，online网络预测EMA target表示；没有传统负样本池。原文：[AAAI 2022论文](https://cdn.aaai.org/ojs/20700/20700-13-24713-1-2-20220628.pdf)。

三者都不使用传统其他节点负样本，但学习机制不同：BGRL是bootstrap预测，AFGRL是正向对象发现与bootstrap，CCA-SSG是特征级相关性/去相关。修订版将它们保留为GCL的重要邻近图自监督脉络，不混为同一种GCL损失。

### 3.2 DGI与MVGRL：local-global目标和corruption负对象

DGI以节点局部patch表示和全图summary之间的互信息为核心，单图设置通过corruption产生负patch，典型方式是打乱节点特征行；这不是其他干净真实节点embedding的传统负样本。[DGI原文](https://openreview.net/pdf/67df6b5ffbf0ef252ee5f21442c63f5a1bab1023.pdf)。

MVGRL使用原始图与扩散图两种结构视图，执行跨视图local-global互信息比较；节点任务中的负对象也来自corruption，而非简单把其他真实节点表示作为负样本。[MVGRL原文](https://proceedings.mlr.press/v119/hassani20a.html)。

这两篇方法使R3原先“节点—全局摘要”的概括有了更具体的完整方法证据。

### 3.3 GRASS：节点—属性，不是节点—超边

GRASS将属性视为属性节点，利用节点—属性包含关系构造正对象，利用不包含关系构造负对象。它没有显式的传统node-node InfoNCE负样本池。论文通过节点—属性二部图上的两跳共属性关系解释其隐式节点关系作用，但显式比较对象仍是节点和属性。[IJCAI 2025原文](https://www.ijcai.org/proceedings/2025/0393.pdf)。

因此，R4第6.1节把GRASS放在“节点—高阶结构（超边、motif）”一行不准确。修订版将GRASS单独归入节点—属性比较，不把属性对象等同于超边或motif。

### 3.4 TriCL：节点、超边群体和成员关系

TriCL在超图两个增强视图中建立三种一致性：同一节点、同一群体（超边成员集合），以及群体与其成员之间的关系。超边允许成员重叠，因此它与互斥社区划分不同。[AAAI 2023原文](https://ojs.aaai.org/index.php/AAAI/article/download/26019/25791)。

### 3.5 Community-CL：对应社区成员分配向量的跨视图比较

Community-CL的community-level head将节点的社区归属概率转置为社区成员分配向量，比较原视图与增强视图中的对应社区向量，并以非对应社区参与竞争。它不是节点—社区中心比较，也不是任意两个社区之间的无条件比较。[原文](https://pmc.ncbi.nlm.nih.gov/articles/PMC10296852/)。

## 4. R4报告本身需要修正或保留的边界

### 4.1 gCooL的代码描述需要更精确

R4第5.4节写“社区中心作为对比目标时被detach”，容易让人误解为代码直接把可学习社区中心作为社区对比key。此前R2对固定作者代码的核验更精确：代码先对社区分配取argmax，再对另一视图的硬成员节点表示求均值形成社区key，并detach该均值；学习中心参与分配，但社区对比key不是该学习中心。应区分这两个对象。

此外，R4第4.4节的gCooL标题写作“Community-aware Graph Contrastive Learning”，正式论文标题应为*Graph Communal Contrastive Learning*。[正式论文](https://par.nsf.gov/servlets/purl/10332505)。

### 4.2 LCN事实正确，但F源文档仍有冲突

R4对LCN的判断与R2核验一致：正式论文Eq.(11)包含输入特征X0—第一层X1以及第一层X1—最深层XL的加权层对；实验设置明确给出w(0,1)=0.01、w(1,M)=1。[正式论文§3.4](https://doi.org/10.1016/j.neucom.2026.132736)。

但F源分支的LCN单篇方法文档仍保留一段旧说明，将输入—第一层项称为论文未提出的额外代码目标。这与正式论文及W005 R2/R1-F修正报告矛盾。由于阶段0要求不修改B/E/F源分支，本轮只在W005总协调认识中明确记录，暂不修改F源文档；后续若需要修复，应作为独立源文档维护任务处理。

### 4.3 新增论文的引用需要正式归档

R4对BGRL、CCA-SSG、AFGRL、DGI、MVGRL、GRASS、TriCL等方法的描述有对应原文支持，但报告正文没有为每篇新增论文提供完整书目信息和可追溯链接，部分位置使用了博客或favicon图片链接。正式归档时应以论文原文和作者代码链接替代图片/博客链接。

## 5. R3修订决定

本轮生成R3修订版，采取以下处理：

1. 保留R3从图观察、表示对象、关系与参与、学习目标、参数更新到最终readout的完整方法理解主线；
2. 补入BGRL、AFGRL、CCA-SSG，明确三种负样本自由方法的不同机制及其与严格GCL的术语边界；
3. 补入DGI、MVGRL的local-global目标和corruption负对象；
4. 补入GRASS的node-attribute比较，避免与超边/motif混淆；
5. 补入TriCL的node/group/membership三方向学习，以及PASCAL的高阶成员信息参与节点表示聚合但不形成独立高阶比较任务的区别；
6. 补充真实节点负样本、corruption负对象和无负样本目标之间的区别；
7. 保留gCooL、S3-CL、LCN的R2核验结果，不把R4少数不精确表述直接照搬。

## 6. 阶段1完成判断

R1完成B/E/F独立认识恢复；R2完成三个跨分支完整案例核验；R3形成总体认识初稿；R4提供了实质性的独立反向审查；本轮又将R4新增认识和事实修正纳入R3修订版。

因此，**我建议阶段1可以进入完成确认**。这里的“完成”指当前项目所需的总体GCL研究认识已经建立到足以支撑下一阶段讨论的程度，不代表GCL领域文献穷尽、所有作者代码均已复现，或所有源分支文档没有遗留错误。

仍保留的边界：
- B/E/F之外没有进行大范围拓展；只有出现具体重要盲区才定向核查；
- F的LCN单篇源文档仍有旧说法，需要以后按源分支维护流程修正；
- R4新补充方法的论文/代码证据深度不完全相同，需保留证据等级；
- 不据此决定具体研究问题、方法候选、实验协议或是否调整传统节点级负样本约束。

## 7. 原始论文参考

- BGRL: [Large-Scale Representation Learning on Graphs via Bootstrapping, ICLR 2022](https://misovalko.github.io/publications/thakoor2022bootstrapped.pdf)
- CCA-SSG: [From Canonical Correlation Analysis to Self-supervised Graph Neural Networks, NeurIPS 2021](https://proceedings.neurips.cc/paper_files/paper/2021/file/00ac8ed3b4327bdd4ebbebcb2ba10a00-Paper.pdf)
- AFGRL: [Augmentation-Free Self-Supervised Learning on Graphs, AAAI 2022](https://cdn.aaai.org/ojs/20700/20700-13-24713-1-2-20220628.pdf)
- DGI: [Deep Graph Infomax, ICLR 2019](https://openreview.net/pdf/67df6b5ffbf0ef252ee5f21442c63f5a1bab1023.pdf)
- MVGRL: [Contrastive Multi-View Representation Learning on Graphs, ICML 2020](https://proceedings.mlr.press/v119/hassani20a.html)
- GRASS: [Universal Graph Self-Contrastive Learning, IJCAI 2025](https://www.ijcai.org/proceedings/2025/0393.pdf)
- TriCL: [I'm Me, We're Us, and I'm Us: Tri-Directional Contrastive Learning on Hypergraphs, AAAI 2023](https://ojs.aaai.org/index.php/AAAI/article/download/26019/25791)
- Community-CL: [Community-CL: An Enhanced Community Detection Algorithm Based on Contrastive Learning, Entropy 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10296852/)
- LCN: [Layer-wise Contrastive Network for Unsupervised Graph Representation Learning, Neurocomputing 2026](https://doi.org/10.1016/j.neucom.2026.132736)
