# HAGCL — Homophilic-aware Graph Contrastive Learning

## 身份与证据
Li Zhang, Hua Mao, Wai Lok Woo, Jie Chen. Pattern Recognition 177 (2026) 113328，online 2026-02-16。[DOI](https://doi.org/10.1016/j.patcog.2026.113328)，[作者代码固定提交 403da187](https://github.com/LiZhang222/HAGCL-master/tree/403da18744f08cf11bb63bd02bba7939736ce597)。历史 C1-098/F-R9 待核入口；本轮正式摘要/预览、作者存档入口及主转导代码核查。接受稿下载 403，正式全文及作者主表/消融未取得。以下明确区分摘要的多关系/频率设计描述与实际公开代码，不声称二者全部一致。

## 实际训练框架（固定提交）
- utils.py 的 load_dataset 两个分支均设 add_edges=None，compute_k 被注释；虽配置 Cora add_edge_rate=.4，默认高阶候选边添加并不执行。不能将论文描述的高阶关系直接认定为该公开运行路径。
- adversarial_masking.py 的 GAT/MLP 生成二元 ST Gumbel-softmax 属性保留掩码；adversarial_masking_edge.py 用节点输出的端点乘积经 MLP 选择边。edcoder.py 的 encoding_mask_noise 根据训练日程混合随机和学习掩码；mask_edge 使用离散索引构建 DGL 图。两观察共享 encoder。Cora/CiteSeer/PubMed 配置使用 FAGCN：FALayer 的 tanh 有符号边分数乘归一度系数，叠加 .3 raw 残差；部分异配图走 m_fagcn 多头（同一图，拼接/平均后映射）。未见该默认路径构造多个独立关系图；正式 DRFA 详细结构待全文。
- edcoder.py 389–468：节点属性恢复 SCE node_loss 被计算，**不进入主 encoder loss**；masked edge 两端的负余弦 edge_loss 用于 edge-mask 优化。主 loss = args.std * std_loss + args.sim * sim_loss + args.cov * cov_loss，外加训练脚本 L2。projection 为 fc1/ELU/fc2/dropout，semi_loss 是标准双向 GRACE 形式，包含真实同视图及跨视图异节点负，τ=.4。另一 projector 输出计算 ReLU(1-std) 方差项；跨视图相关项使用 encoder 返回的行归一化表示，再按维标准化，交叉相关对角趋 1、非对角平方惩罚权 1/d。它不是单视图协方差。Cora 的 std/sim/cov 权为 20/5/1，CiteSeer 10/15/5，PubMed 10/10/1。
- main_transductive.py 三套优化器：分别更新属性掩码、边掩码，然后重算观察/表示，更新 encoder 与投影器。属性掩码损失是 -SCE(recon,target) 加 1/sin(π/N sum(mask[:,0])) 的比例障碍项；边掩码为 -edge_loss 加类似障碍。离散 edge index 构图阻断 edge_loss 到边选择概率的直接可微路径，障碍项仍可更新；属性掩码有可微乘法路径，部分位置又被覆写。主属性解码器不在主损失路径中接受恢复损失训练；掩码反向中的 encoder 梯度不等于 encoder optimizer 实际使用该损失。以上静态核查，不宣称已运行验证或完整实现错误已确定。
- 训练固定 epoch，最终 model.embed(original graph,x) 在 no_grad 下冻结编码；configs linear_prob True。实际 probe 按 val 选择（>=，并列保留最后），同时计算每 epoch test 并返回最终及最佳验证结果；更外层配置选择隔离未确认。Photo/CS/CoraFull 在 seed 循环外一次 10/10/80 随机划分，Cora 等使用既有划分。图对象带标签，但已核掩码和主目标不读真标签/类数，num_classes 用于下游。无作者表数字可可靠引用。

## F 关联及边界
与 COIN/FOSSIL 的任务间参数分工、ASPECT 的表示组织相联系。这里主目标并非重建，但辅助掩码以恢复或边差异为依据，必须保留完整组织来理解；不从论文摘要推断各频率分支具体作用，不将增强/重建作为默认研究路线。可用于理解实例对比与跨维相关约束、辅助任务和主任务的职责差异。正式全文、实际默认路径与论文描述差异、作者消融和运行证据待核。