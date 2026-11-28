# GTCA — GNN-Transformer Cooperative Architecture for Trustworthy Graph Contrastive Learning

## 身份与证据
Jianqing Liang, Xinkai Wei, Min Chen, Zhiqiang Wang, Jiye Liang. AAAI 2025，[正式 PDF](https://ojs.aaai.org/index.php/AAAI/article/download/34054/36209)，[作者托管正式版](https://cicip.sxu.edu.cn/docs/2025-03/5286d98f64454324806f7cd3795c553d.pdf)。历史 C1-047、W001 R16 已有原文证据，本轮补核 Eq.5–12、Algorithm 1、Table3/4、Fig4 和实际代码；不混用 arXiv:2412.16218v1 的题录作者/版本。
[作者代码 635898bee41b73fa12026935c2978482dbee6b62](https://github.com/a-hou/GTCA/tree/635898bee41b73fa12026935c2978482dbee6b62)。完整框架与核心代码已核；未运行验证。与 B 的 GCL-GT（DOI10.3233/FAIA251521）、E 的 CL-GCL 并非同一论文。

## 完整学习框架
- 相同原图 A,X 输入两套参数不共享的编码器：GCN 负责局部图聚合；NodeFormer 负责全局关系建模。无额外图增强步骤，不等同无 dropout 或随机注意力。
- 每轮用两套当前表示分别计算余弦近邻集合，再与按原图最短路径选出的固定拓扑近邻取交集 P_i。三个集合的角色是共同判断同一节点的额外正关系；不使用真实类别判定。交集并非一定可靠或能覆盖足够成员。
- 双向节点多正对比。以 GCN 的节点 i 为 anchor，另一编码器的同身份 i 为正，P_i 内节点的同、跨编码器表示共同贡献正指数质量；其他真实节点参与分母。反向交换两个编码器。公式分母含同侧/跨侧全节点项并扣除同侧自身；正指数和在 log 内。额外 P_i 即使为空，原文仍有身份正项。两编码器接受同一对比目标的梯度；topk/交集的离散关系选择不直接求导。
- 编码器训练完成后，原图两套归一化表示按 alpha 加权和形成最终向量，冻结向量训练 logistic regression。没有把后验标签诊断参与预训练；拓扑与近邻数/融合权是超参，测试隔离仍需核。

## 主代码与原文差异
固定版本文件：main.py blob ab31e48ef3c378bec3eab92ca2c433017effc261；loss.py dc59c822cd84edf0a6d0148ffaa2269f399ec8ad；model.py be6fd51bef16a42b139da9333ca895fabe1ac756；knn.py a3f7f182064736176326d02e8c7de0d97974e371；topology.py c97f4171a7ff4503e3e434adbfb92c89f76e4627。
- main.py 对正属性值二值化，构造原图自环。GCN 实际两层，有未使用层/残差模块；NodeFormer 默认一层、4 heads、30 random features，返回边损失列表但未加到训练目标，代码无独立投影器。每轮生成全 N×N 余弦矩阵与近邻索引；两个模型联合 Adam。Cora 默认 k=520、hidden=512、out=440、tau=.5、alpha=.7、batch=300、最大500 epoch、patience=3。
- loss.py 对 anchor 分块，但对形状 B×N 的同侧分数矩阵用 torch.diagonal 去自身，且跨侧正例列使用 i-start_idx。后续块 start_idx>0 时正确的全局列应为 i，而非 i-start_idx；因此公开实现存在确定的分块索引差异。P_i 为空时实际跳过两方向对比，仍除以2N；损失还会随有效 anchor 数改变。不能将该路径直接当作原文全体身份对比。
- knn.py topk(k+1) 后去掉第一个，假定第一个是自身；相似度并列/零向量时未确保自身排除。topology.py 示例距离矩阵初始化为零，仅填可达最短距离，不可达节点也为零，排序可能错误列为近邻；自身也参与距离排序。未确认作者各数据集预生成矩阵的来源，不能断言所有实验发生该问题。
- 最小训练损失选择编码器（更新前保存），load 后 eval；两向量归一化加权、detach。标签与真实类别数虽加载，Y_indices 在训练循环内未参与目标，类数 c 用于下游划分。20次下游随机划分是单次 encoder 的重复 probe；20/class train，Cora 500 val，其他30/class val；验证选择 C（不是用 test 自动选择编码器）。未证整体超参选择及论文实验和此提交完全相同。

## 作者实验（原文）
Table3，Cora/WikiCS/CS/Computers/Photo：
| 方法 | Cora | WikiCS | CS | Computers | Photo |
|---|---:|---:|---:|---:|---:|
| GRACE |79.6|67.8|90.0|76.8|87.9|
| GTCA |82.5|69.7|92.5|79.2|90.5|
Table4：
| 设置 | Cora | WikiCS | CS | Computers | Photo |
|---|---:|---:|---:|---:|---:|
| 去拓扑近邻 |79.8|69.0|92.0|75.7|86.1|
| 两个 GCN |80.4|69.1|90.0|78.1|90.1|
| 两个 NodeFormer |77.6|68.8|92.1|76.9|88.8|
| GTCA |82.5|69.7|92.5|79.2|90.5|
NCLA 的 WikiCS 和 Computers 更高，Photo 与 SUGRL 持平。作者正确正样本比例随 k 变化（Fig4），不能说始终超过80%。同类比例用真实标签作后验诊断；理论中交集质量/分布假设与损失界不能自动证明真实语义正确。替换编码器改变容量、传播、采样关系和最终融合，不是单一关系判断的匹配因果消融。无项目新增实验。

## F 关联认识
不同编码器既共同构造任务又共同被任务更新，比仅在最终层拼接更完整。与 CaliGCL 的额外判别器交替校准不同，与 ASPECT 根据任务损失确定融合门控不同，与 GraphECL 跨 GNN/MLP 最终只读 MLP 不同。保留真实异节点负及两模型协作思想；实际训练分块、关系自包含/空集合及选参边界需要单独补核，不能把修代码当论文新贡献。不定题、不自动转为正样本选择专题。
