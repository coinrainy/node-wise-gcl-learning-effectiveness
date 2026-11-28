# HiTCo-GCL — 拓扑关联正对象与额外构造负对象

## 证据范围
W005-B R7，2026-11-28。Xiaoyu Wang、Qiqi Zhang、Gen Liu、Zhongying Zhao；Expert Systems with Applications (2025)，[DOI](https://doi.org/10.1016/j.eswa.2025.127096)，[出版社预览](https://www.sciencedirect.com/science/article/pii/S0957417425007183)。正式全文和消融表未取得，论文摘要及可见介绍与实际源码分别记录。作者[固定代码](https://github.com/ZZY-GraphMiningLab/HiTCo-GCL/tree/9bbfc049baf8aad788b49d06120470926d1b795d)，ZIP blob 8b24a02dfa902542035840da8958596c59ebda36（407461 bytes）。本轮直接读取该 archive、解压 DEFLATE 并逐文件验证长度/CRC32，不执行训练、不加载pickle；已读取根目录 MA-GCL-main 中 main.py(c7704b8e)、pairs.py(2f80b050)、pGRACE/model.py(79b1559d)、1.py(c46c924a)、2.py(9972346f)、pGRACE/eval.py(b203bc5)、train.py(f25229ca)、param.yaml(be67f39)、utils.py(80d94179)。括号内为archive CRC32而非commit。不能确认多个入口中哪一个对应论文所有结果。

## 作者思路与完整框架（公开 main.py 路径）
目标是选择有代表性的相关邻居，并获得不同于原始正关系的困难比较对象。pairs.py 计算单跳邻居的 PageRank 排序及共同邻居数，归一排序和归一共同邻居数相加再挑选；脚本 num=1。compute_pr从全1开始迭代10次，teleport 为(1-damp)*旧x，不直接等同标准均匀teleport；共同邻居全相等时 minmax 无保护；无邻居回退到自身，按最大边索引遍历，尾部孤立节点需核。预计算pickle未执行，主脚本读取的具体数量与来源待核。
- 每轮两次删边/属性dropout得到普通观察；get_Neg 生成 X3（全图行随机置换）和X4（每行随机选择 int(sum(X)/N)+1 个属性位置置1的二值矩阵）。后两者均使用原拓扑，生成过程没有在线语义估计或反事实约束。共享GCN编码四路、ELU两层projector；真实节点原身份正与选定邻居正共同进入分子。
- 令 R、B、C、D 分别为同视图、另一真实视图、两额外观察的指数余弦矩阵；P1/P2 为 R/B 的选定邻居列求和，N1/N2 为 C/D 同一索引求和。实际 semi_loss 为
  L_i=-log[(B_ii+P1_i+P2_i)/(sum R_i+sum B_i-R_ii-P1_i-P2_i+N1_i+N2_i)]。
  反向交换两真实视图并复用额外观察、邻居索引。其余真实异节点负保留；额外负不是全体生成节点，而是邻居槽位对应的生成对象。置换行之后槽位不代表同一原节点的原始属性身份。
- 这里分子中邻居正指数没有完整留在分母，可能比值>1、出现负损失；回退自身时还可能重复正/扣除身份或自项，需运行前检查分母有效性。不是标准多正InfoNCE。额外生成表示仍通过共享encoder/projector反传，不同于固定detach混合key。
- 1.py 在训练前通过密集矩阵、sigmoid与距离I/KL目标得到阈值化拓扑 top_per，但所读训练函数未用该拓扑；z3/z4均取同一随机属性矩阵与原始边。2.py 在训练前50步优化ReLU矩阵，实际loss为norm(X-M)-norm(M)，计算的KL未加入loss；M被detach，另一路固定置换；X第一列有原地eps修改。不能将这些代码拼成一套在线反事实学习算法。train.py 中cal_info用真标签统计邻居同类关系，属于诊断入口，不是main/1/2优化路径。公开入口的预训练目标未见读取真实标签或类数，不认证所有发表结果均满足要求。

## 冻结表示及实证边界
test使用原始(A,X)上的H而非projection；eval中detach，Cora/CiteSeer/PubMed preloaded split，WikiCS 20个划分，rand 10/10/80；probe循环硬编码3000轮，验证选对应test，训练入口每100轮打印测试及最终测试。未见明确按test选encoder的main分支，但作者汇报选择协议未证。摘要与可见正文的数据集计数口径亦有差别；不填写未取得的消融/准确率。未执行代码、未复现。

## 可发展认识
真正不同的是把“相关节点原观察的匹配”与“相关节点槽位上构造观察的分离”放入共同学习框架；不是只对现有真实负增加困难权。与HNGCL共享生成负库、M-Mix/ID-MixGCL混合、IFL额外关系匹配比较：对象形成、实际语义、目标角色与最终H相互联系。属性随机破坏不保证语义不同或难度更有效，当前代码不证明反事实学习效果。可借鉴原有学习目的与任务配合，但不能凭上述实现疑点宣称新方法或实际分类增益。后续若使用需先核原文精确目标和关键消融、生成对象的身份、实际真实负池及严格冻结协议。
