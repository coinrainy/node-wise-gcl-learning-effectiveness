# W005阶段1资产身份核对R4：不同文件名下的同论文记录与近似名称排查

日期：2026-11-29  
分支：\`phase2/w005-open-gcl\`  
状态：**已完成214份本地资产的元数据级筛查；确认3组不同文件名但指向同一论文的重复记录；另识别若干相近论文/扩展关系，不作合并。未修改B/E/F源分支。**

## 1. 本轮做了什么

在R1目录盘点、R2七组同名核对和R3共享引用核对基础上，对B/E/F三个 \`research/w005_methods/\` 目录中的214份本地Markdown资产进行元数据级筛查。

检查范围：
- 每份文档的文件名、首个标题、作者/出版信息；
- 文档开头已有的DOI、arXiv编号和正式出版链接；
- README中的主入口、跨分支复用和重复登记说明；
- 对题名、作者、DOI或arXiv明显重合的候选，打开对应单篇文档核对身份和现有内容差异。

本轮**不是**重新阅读214篇论文，也没有重新研究其方法机制。只对身份候选查看必要内容；没有DOI/正式题录或仅有摘要线索的资产，不能仅凭名称相似认定重复。

资料隔离：
- 不使用W001–W004历史研究、Suitable项目实验或旧integrated-review报告作为论文证据。
- 对混合历史内容的单篇文档，仅使用可明确分离的正式题名、作者、出版信息及论文原始来源进行身份确认。
- 不修改B/E/F源分支，不合并、移动或删除文件。

## 2. 确认的三组不同文件名重复记录

### 2.1 PNS 与 Probing_Negative_Sampling（B分支内部）

两份文档：
- [B：PNS.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/PNS.md)
- [B：Probing_Negative_Sampling.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/Probing_Negative_Sampling.md)

**确认是同一篇论文。**

正式题名：*Probing Negative Sampling for Contrastive Learning to Learn Graph Representations*  
作者：Shiyi Chen、Ziao Wang、Xinni Zhang、Xiaofeng Zhang、Dan Peng  
ECML PKDD 2021，LNCS 12976，pp.434–449  
DOI：10.1007/978-3-030-86520-7_27。

Springer正式章节页列出相同题名、作者、会议、页码及DOI；两份B文档的题名、作者和DOI也完全一致。[Springer正式章节页](https://link.springer.com/chapter/10.1007/978-3-030-86520-7_27)

**建议W005主入口：PNS.md。**
- PNS.md是B当前专项研究中较新的单篇文档，明确记录正式题名、论文公开稿证据、核心机制和未核事项。
- Probing_Negative_Sampling.md是同一论文的另一份研究记录，不应另计一篇论文。它保留了一些历史分析，但其开头和正文明确引用W001 R25；该历史内容不得作为阶段1依据。
- PNS.md末尾另有Suitable/W001实验段落。阶段1使用该文档时，只能使用可明确分离的论文原文/作者证据部分，**不得使用该实验段落**。若某项论文事实无法从论文或作者证据中分离，应回到原论文。
- 不删除Probing_Negative_Sampling.md，也不把其历史分析混入W005总体认识；当前索引只把它记作PNS论文的重复/历史记录。

### 2.2 Injective Multi-Scale GCL 与 MS-CIA（E/F分支）

两份文档：
- [E：Injective_MultiScale_GCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-e-group-learning/research/w005_methods/Injective_MultiScale_GCL.md)
- [F：MS_CIA.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/MS_CIA.md)

**确认是同一篇论文。**

正式题名：*Multi-Scale Self-Supervised Graph Contrastive Learning With Injective Node Augmentation*  
作者：Haonan Zhang、Yuyang Ren、Luoyi Fu、Xinbing Wang、Guihai Chen、Chenghu Zhou  
IEEE Transactions on Knowledge and Data Engineering 36(1), 2024, pp.261–274  
DOI：10.1109/TKDE.2023.3278463。

IEEE正式记录确认了题名、作者、卷期页码和DOI。[IEEE Xplore正式记录](https://ieeexplore.ieee.org/abstract/document/10130468)

**建议W005主入口：E/Injective_MultiScale_GCL.md；F/MS_CIA.md作为补充入口。**
- E文档按完整题名登记，明确标记为摘要级证据，并列出三种粒度目标及尚未核实的公式、负样本对象、代码和冻结读出。
- F文档使用MS-CIA简称，保留同一作者摘要/正式题录，并补充一条二级survey的InfoNCE/JS任务分类线索。该survey属于二级来源，不能当作作者公式或作者实现证据。
- 两份文档目前都没有取得全文和作者实现，不能因为F文档增加了survey线索就提高论文机制的证据等级。
- F README一处把MS-CIA列为F本地方法文档，另一处又写“Injective Multi-Scale GCL复用E主文档，不重复建档”；但F目录实际存在MS_CIA.md。这是README归属说明与实际文件状态不一致，需在后续总索引中明确E主入口、F补充，不在本轮修改源README。

### 2.3 B的UGCL 与 F的UGCL_IJCAI2025（B/F分支）

两份文档：
- [B：UGCL.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-b-negative-learning/research/w005_methods/UGCL.md)
- [F：UGCL_IJCAI2025.md](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-f-task-organization/research/w005_methods/UGCL_IJCAI2025.md)

**确认是同一篇论文。**

正式题名：*Uncertainty-guided Graph Contrastive Learning from a Unified Perspective*  
作者：Zhiqiang Li、Jie Wang、Jianqing Liang、Junbiao Cui、Xingwang Zhao、Jiye Liang  
IJCAI 2025，paper 0629，pp.5653–5661  
DOI：10.24963/ijcai.2025/629。

IJCAI正式论文页面和PDF确认题名、作者、会议及DOI。[IJCAI 2025正式论文页](https://ijcai.org/proceedings/2025/629)

**建议W005主入口：F/UGCL_IJCAI2025.md；B/UGCL.md作为补充分析。**
- F文档依据正式全文和公式建立，内容更完整；F README也明确写明F保留主文档、B后续复用。
- B文档保留了对不确定性公式方向、σ索引、权重作用和负目标边界的简要独立分析，可作为补充记录，但不应再计为另一篇论文。
- B README仍将本地UGCL.md列为独立本地主文档；F README则称B复用F主文档。两者与实际存在的B本地文件之间有归属不一致，后续总索引应统一为F主、B补充，不在本轮修改源README。
- **缩写消歧：** F另有UGCL_2022.md，正式题名为*Unifying Graph Contrastive Learning with Flexible Contextual Scopes*（ICDM 2022，DOI 10.1109/ICDM54844.2022.00090），它与上述IJCAI 2025论文不是同一篇。不能只按“UGCL”缩写合并。

## 3. 近似名称或研究关系：确认不是重复记录

本轮还检查了若干容易误合并的名称/缩写。以下应保留为不同出版记录或不同论文：

| 候选 | 身份判断 | 处理 |
|---|---|---|
| CGC / CCGC | 不同DOI和出版记录；CCGC文档明确称其为CGC的压缩扩展，并新增压缩模块 | 两篇论文分别保留，并建立前序/扩展关系；不能当作同一份文档副本 |
| M3SGCL / MSSGCL | 不同作者、正式题名和发表 venue；M3SGCL是2025年节点分类相关方法，MSSGCL是IJCAI 2023图级表示学习 | 分开保留 |
| MHGC / MSCH | 不同作者、正式题名、DOI和出版记录；主题都涉及多尺度/困难样本，不代表同一论文 | 分开保留 |
| GTCA / GCL-GT | 不同论文。GTCA文档明确说明与B的GCL-GT不是同一论文；GCL-GT的DOI在GTCA文档中作为关联论文引用出现，不能据此合并 | 分开保留 |
| MDGCL（B）/ MDGCL-Multiple Diffusion（F） | 正式题名不同；F文档明确指出两者不是同一论文 | 分开保留 |
| UGCL（ICDM 2022）/ UGCL（IJCAI 2025） | 正式题名、作者、venue和DOI不同 | 分开保留；用年份/完整题名消歧 |
| ASP 2023 / ASP-adaptive 2025 | 不同正式题名、作者表和DOI，属于相关研究脉络，不是同一出版记录 | 分开保留 |
| MHVGCL / MHGCL-HA | 题名、DOI和出版记录不同；作者群有重合但不能据此认定同一论文 | 分开保留 |

这些关系用于防止“相似名称即重复”的误判。特别是CGC/CCGC，二者有明确扩展关系，但仍应保留各自的正式论文身份和证据状态。

## 4. 去重计数校正

### 4.1 先纠正R2报告中的算术错误

R2报告曾写“七组共涉及21份本地文档实例”。这不正确。

七组同名候选的实际文件数是：
- LCN：B/E/F三份；
- gCooL、DNGCL、CDLG、DCMSL、Str-GCL、SubG-Con：每组两份。

因此，七组实际涉及 **15份文档实例，对应7篇论文**；额外重复文件为8份（LCN多2份，其余六组各多1份）。214−8=206个文件名归并组的原算术结果不变。

### 4.2 合并R2与R4后的已确认身份关系

| 核对轮次 | 重复组 | 文件实例 | 对应论文 | 额外重复文件 |
|---|---:|---:|---:|---:|
| R2：同名文件 | 7组 | 15份 | 7篇 | 8份 |
| R4：不同文件名 | 3组 | 6份 | 3篇 | 3份 |
| 合计 | 10组 | 21份 | 10篇 | 11份 |

因此，按目前已确认的10组重复关系，214份本地Markdown资产可归并为 **203个已确认身份组**。

**203不是唯一论文总数。** 214份资产中仍有项目内部资产、跨领域参考、图级/超图方法、邻近研究、摘要/部分核查记录；另有少数元数据不完整的文档，不能据此宣称所有论文身份已穷尽。

R3的12项跨分支共享引用是README导航链接，不是额外本地文件，不再从214中重复扣减。

## 5. 对后续资产索引的处理决定

当前确认的W005主入口与重复记录关系：

| 论文 | 建议主入口 | 重复/补充记录 |
|---|---|---|
| Probing Negative Sampling | B/PNS.md | B/Probing_Negative_Sampling.md：同论文历史重复记录 |
| Injective Multi-Scale GCL | E/Injective_MultiScale_GCL.md | F/MS_CIA.md：同论文补充记录 |
| IJCAI 2025 UGCL | F/UGCL_IJCAI2025.md | B/UGCL.md：同论文补充分析 |

以上只用于W005总索引导航，不移动、合并或删除源文件。所有重复文档均保留，以免丢失分支独有的研究记录；但后续总体认识不应将其当作不同论文重复计数。

对含有历史内容的重复文档，严格遵守阶段0隔离：
- Probing_Negative_Sampling.md中的W001历史分析不作为阶段1证据；
- PNS.md末尾的Suitable/W001实验段落不作为阶段1证据；
- MS-CIA中的二级survey分类只标为二级来源，不等同作者原文/代码；
- 其余方法的论文身份以正式题名、作者、DOI/会议期刊记录为准。

## 6. 本轮未做的事情

- 未修改B/E/F任何README或单篇方法文档；
- 未合并、删除、移动或复制任何文件；
- 未把近似名称的论文强行合并；
- 未重新研究这些论文的学习机制；
- 未使用W001–W004历史研究、Suitable实验或旧integrated-review报告作为研究证据；
- 未提出研究问题、方法候选或实验方案。

## 7. 下一步

**资产身份核对阶段完成。** 下一步开始建立真正可供后续研究使用的简洁、去重、可追溯资产索引。建议按分支逐步进行，先B，再E、F；每个条目只保留正式题名、唯一主入口、其他分支补充链接、简要研究内容、证据状态和必要身份备注。不增加固定的机制字段，不把资产索引写成分类体系，也不在这一阶段撰写总体GCL认识。
