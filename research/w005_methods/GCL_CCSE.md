# GCL-CCSE — Empowering Graph Contrastive Learning with Consolidated Community and Subgraph Essentials

Dongqi Wang, Meiwen Tan, Zhicheng Gao, Tianqi Du, Dongming Chen. IJCNN 2025, pp.900–907（8页）。[DOI](https://doi.org/10.1109/IJCNN64981.2025.11227153)、[官方会议目录](https://www.proceedings.com/content/082/082657webtoc.pdf)、[作者东北大学主页](https://faculty.neu.edu.cn/wangdq/en/lwcg/38963/content/36018.htm)。E14-M3。**题录/作者/页码和摘要级机制已核；全文、公式、代码和消融未取得。** 这是E14-M3最接近题目要求的直接候选之一，但不得凭题名推断完整三层目标。

## 已确认信息
作者摘要称提出GCL-CCSE，结合community detection与subgraph auxiliary models，联合利用local/global structural information。方法不只考虑node-level contrastive information，还纳入community-level及subgraph-level information，目标是避免仅比较节点与整图并保持节点表示的独特性。作者定位为自监督graph representation learning。
- 会议目录正式条目页码900–907，作者主页确认第一作者王冬琦、通讯作者陈东明、共同作者杜天琦/谭媚文，会议IJCNN2025，DOI一致。作者主页只给元数据，无PDF下载链接。
- **不能确认**：community检测如何进行、是否使用标签/真实类别数、subgraph如何采样、community/subgraph是正/负对象还是辅助表示、节点真实实例负样本是否保留、三个层次的损失/梯度如何合并、最终节点读出是否冻结线性、数据集及作者消融结果、是否有公开代码。
- “Consolidated Community and Subgraph Essentials”不自动等于节点/社区/子图三个独立InfoNCE目标。摘要只支持多粒度信息被纳入，具体训练对象须等全文。
下一步优先获取IEEE Xplore PDF、作者机构库/会议presentation材料或通讯作者公开代码。若始终不可得，则保留为证据不足的直接候选，不重复循环访问同一受限页面，也不将其当作已经完整研究的方法。
