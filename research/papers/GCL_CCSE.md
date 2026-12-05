# GCL-CCSE — Empowering Graph Contrastive Learning with Consolidated Community and Subgraph Essentials

Dongqi Wang, Meiwen Tan, Zhicheng Gao, Tianqi Du, Dongming Chen. IJCNN 2025, pp. 900–907. [DOI](https://doi.org/10.1109/IJCNN64981.2025.11227153) · [官方会议目录](https://www.proceedings.com/content/082/082657webtoc.pdf) · [作者东北大学主页](https://faculty.neu.edu.cn/wangdq/en/lwcg/38963/content/36018.htm)。

**证据状态：官方题录、作者信息和页码已核；另有二手摘要级方法描述；未取得IEEE全文、公式、作者补充材料或可确认的官方代码。** 本文是社区与子图联合学习的直接候选，但目前不能声称已还原其完整学习框架。

## 1. 官方来源与二手方法描述分开记录

官方会议目录及作者主页确认论文题名、作者、IJCNN 2025和页码900–907。作者主页没有提供可下载的全文或代码。

[EurekaMag条目](https://eurekamag.com/research/103/418/103418022.php)提供了更具体的二手摘要，称GCL-CCSE：
- 将community detection与subgraph auxiliary models结合，以利用局部和全局结构信息；
- 除node-level信息外，还引入community-level和subgraph-level信息；
- 使用random edge dropping、feature masking及GCN编码；
- 通过community partitioning和subgraph sampling生成positive/negative samples；
- 在四个数据集上进行node classification，并报告community/subgraph消融及subgraph size、community数量敏感性实验。

上述细节来自二手摘要，尚未由论文正文或作者代码独立核实。尤其不能把“同时考虑node/community/subgraph information”直接解释成三个相互独立的InfoNCE损失。

## 2. 完整框架仍待确认的关键部分

- community partition由什么算法产生，是否使用属性、拓扑或模型表示；community数量如何确定，是否依赖真实类别数。
- subgraph以什么为中心、如何采样，成员是否重叠，采样是否动态。
- community与subgraph分别作为正样本、负样本、编码对象，还是只参与节点正负样本的构造。
- node/community/subgraph是否分别编码；是否共享GCN；各层级对象如何形成表示。
- 传统节点实例对比中的其他真实节点负样本是否仍保留，节点级InfoNCE分母是否改变；社区/子图负样本与其他真实节点负样本怎样共同竞争。
- 不同层级损失如何组合、梯度是否共同更新同一编码器，最终节点表示是否仍来自原图编码器。
- 四个数据集的名称、冻结线性分类协议、标签/类别数使用情况、作者消融具体数值及代码实现。

在这些问题得到原文支持之前，不把它描述为“节点、社区、子图三个独立任务”，也不宣称它保留了传统节点级负样本。

## 3. 与群体学习相关研究已有方法的区别

- **gCooL、DPCAC**：已有社区/聚类关系参与节点表示或负样本组织的具体机制；不能因GCL-CCSE也使用community就认定二者相同。
- **CSGCL**：社区强度参与增强和节点对比关系组织；与显式community/subgraph对象是否共同承担学习任务不同。
- **IGCL-CS**：社区信息参与邻接关系压缩及消息传递；不能据此推断它有community-level positive/negative loss。
- **Community-CL**：明确使用节点头与community membership表示，但主要任务是社区检测，真实类别数及评价边界已单独记录。
- **GSC**：已有E2完整主文档，直接比较局部子图的成员特征和内部关系，但其负样本是其他中心节点对应的子图，不是传统节点级负样本。

GCL-CCSE可能把社区成员关系与子图内部关系放入同一学习框架；但目前缺少足够证据判断它相对上述方法真正新增了哪种学习任务。

## 4. 引用链与下一步线索

EurekaMag列出的参考文献包括Graph-CoRe（2024）、Generative Subgraph Contrast（GSC，2022，已有单篇论文记录）、SaaN 2L-GRL（2024）及SOLA-GCL（2025）等。这些论文可作为子图对象和多粒度学习的相关参考；比较时须区分图级预训练、节点级预训练、子图作为计算批次和子图作为独立对比对象，不能按标题归为同类。

## 5. 当前定位

GCL-CCSE是本次核查最直接的community-subgraph联合候选，但当前只有官方题录和二手摘要支持其大致机制。**其他真实节点负样本、群体/子图对象、损失组织、类别数依赖和冻结读出全部未核。** 不以二手摘要替代完整机制，不把它计为已经完成研究的合规节点级方法。
