# MSSGCL — Multi-Scale Subgraph Contrastive Learning

Yanbei Liu, Yu Zhao, Xiao Wang, Lei Geng, Zhitao Xiao. IJCAI 2023, pp.2215–2222. [正式论文PDF](https://www.ijcai.org/proceedings/2023/0246.pdf)。E14-M3。**完整正式原文（§2–4、Eq1–15、Algorithm1、Tables1–5）已核；未找到可确认作者代码，未运行。** 这是图级表示学习，不是本项目节点级直接方法；保留为M3SGCL多尺度子图学习的重要前置邻近参照。

## 1. 核心观察和完整训练对象
作者先实测同一图随机游走采样的不同尺寸子图间语义相似度：规模越大，平均相似度越高、方差越低；小子图可能包含不同局部内容。于是对每个原始图用random walk采样两份global views和两份local views，分子图尺寸：分子图数据global 80%/local20%，社交图global90%/local10%。共享GIN encoder、sum READOUT和MLP投影得到四个图级向量。
三项关系不是统一将所有增强子图拉近：
- **global-global**：同源图两个大子图为正，其他原始图的global representations为负，标准NCE。
- **global-local**：同源图global representation与两个local representations分别为正，其他图的global representations为负。作者认为大子图保留local view较多内容。
- **local-local**：同一原始图的两个local views可能语义不同，不直接拉近。用可学习5层MLP+BN+ReLU+sigmoid的regressor fθd衡量local对。regressor先最大化同源local pair与不同图随机local负对的分数差；随后固定已学得的regressor作为度量，encoder最小化同源local pair的度量值，即推动同图不同局部视图保持一定差异。
总目标min Lgg+λ1Lgl+λ2Lll。训练是双层交替/对抗式优化：更新regressor区分同源与异源local pair，再更新encoder兼顾global-global、global-local及local-local目标。这里的“群体/子图”是整张图内部抽取的图级子图，不是节点级社区成员集；其他真实图的图表示是负对象，不是同一大图内其他真实节点负。

## 2. 作者实验与边界
八个图分类数据集（四分子图、四社交网络），无监督图分类10-fold CV、5次重复、GIN+sum pooling、SVM评价。Table2 ACC% NCI1 81.45±.48、PROTEINS75.49±.70、DD79.73±.44、MUTAG89.68±.57、COLLAB73.48±.83、REDDIT-B91.08±.78、REDDIT-M5K56.17±.18、IMDB-B73.14±.38，平均77.52。无节点级冻结线性分类，也没有节点级其他真实节点负样本机制。
作者的关键贡献是**根据不同尺度视图的语义关联设置不同任务**，特别是同一图两个局部子图不一定为正样本；local-local的判别器和encoder方向相反，且global-local又保持局部—全局关联。它不是普通的多尺度一致性约束。可作为M3SGCL研究中“尺度不同，关系任务不能一律相同”的源方法参照，但不能直接证明节点级子图成员学习有效。
