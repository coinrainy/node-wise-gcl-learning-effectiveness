# MERIT — Multi-Scale Contrastive Siamese Networks for Self-Supervised Graph Representation Learning

## 身份与证据
Ming Jin, Yizhen Zheng, Yuan-Fang Li, Chen Gong, Chuan Zhou, Shirui Pan. IJCAI 2021, 1477–1483. [DOI](https://doi.org/10.24963/ijcai.2021/204)，[正式PDF](https://www.ijcai.org/proceedings/2021/0204.pdf)。F-R13，2026-11-28。历史direction-3已有MERIT非无负样本方法的修正认识；本轮补完整主文档，非首次发现。实际核原文§3.1–3.4 Eq1–11、Fig1/2、§4.1–4.4、Tables2/3（PDF截图索引2–5）。论文链接GRAND-Lab/MERIT已迁移至[TrustAGI-Lab/MERIT固定提交f36e9a99](https://github.com/TrustAGI-Lab/MERIT/tree/f36e9a99915a3855cf01b9dbd52f17e3f336f8fb)。**完整核心原文及公开训练、目标、冻结评价路径已核；未运行/复现。**

## 学习问题及完整框架
作者试图联合历史目标网络的稳定学习和现有节点判别任务，而不是以bootstrap完全替代传统负样本。
1. 原图A,X构造两个观察，公共节点子集（连续索引裁剪），一侧边修改与属性mask，另一侧PPR扩散与属性mask。共享online单层GCN及两层MLP projector得到Z^1,Z^2，再经online predictor得到H^1,H^2。target为online encoder+projector的同构副本，不含predictor，停止梯度，EMA更新参数。
2. Eq4–6 cross-network：以H^1_i对另一观察的target Z^2_i为正，其余真实节点target向量为负；反向H^2→Z^1。余弦指数softmax，原文没有单列温度。不是BGRL的仅正回归，也不是RGRL的关系概率匹配。异节点在EMA key中真实竞争。
3. Eq7–10 cross-view：两online predictor输出之间同ID正。分别计算跨观察真实异节点softmax和同观察异节点softmax（同一跨观察正进入后者分母），两损失相加，再两方向平均。Eq11总目标 beta L_cv+(1-beta)L_cn，online参数梯度更新，target EMA而非独立最优化。
4. 原图邻接及原图扩散分别通过训练好的online GCN（projection之前）得到H_A,H_S，和向量为最终表示；原文符号H与训练predictor输出复用，代码明确是GCN pre-projector。训练时两项共享online表示，读出不拼教师。

## 实际公开实现
- [net/merit.py](https://github.com/TrustAGI-Lab/MERIT/blob/f36e9a99915a3855cf01b9dbd52f17e3f336f8fb/net/merit.py) blob c3de4c92，forward中target no_grad/detach，参数EMA在optimizer.step后。MLP Linear-BN-PReLU-Linear，projector输入硬编码512。target参数冻结但未单独eval，BN running stats可在target forward更新；EMA函数只遍历parameters，不更新buffer。代码不使用温度。
- 实际cross-network损失同原文身份跨网络真实负；cross-view函数contrastive_loss_wo_cross_network用一个log，分母intra.sum+inter.sum-intra.diag，即GRACE式合并分母，**不同于论文Eq10分别求两个log再相加**。令a,b为正分数归一后的同/跨视图负总量，原文log(1+a)+log(1+b)=log(1+a+b+ab)，代码log(1+a+b)；一般不等价，不把原文消融当作此实现独立机制验证。两项beta权及两方向保持。
- [train.py](https://github.com/TrustAGI-Lab/MERIT/blob/f36e9a99915a3855cf01b9dbd52f17e3f336f8fb/train.py) 每epoch默认4次连续索引2000节点裁剪，在该真实节点池内比较；不是全图所有节点每步都参与。扩散先全图计算/缓存后裁剪；utils/aug.py的gdc有谱归一、阈值及归一处理，与纸面简式有差别。run_cora.py配置600epoch、beta=.5,m=.8,alpha=.05,edge=.2,features=.5/.5，run_citeseer.py 500epoch、beta=.6,m=.8,edge=.4,features=.4/.4。两条路径均Adam，无真实标签/类数进入上述pretrain目标；标签只供评价。未核全部扩散缓存来源及大图脚本。
- evaluation复制GCN参数，no_grad原图和扩散读出相加，LogisticRegression；不读取教师/投影。每eval_every=10用test accuracy更新best及patience，最后报告max(results)，**公开脚本明确test-guided选早停/结果**；n_runs读取但没有实际外层重复encoder训练。论文报告10次实验，不能宣称该公开脚本完整生成作者统计或适合严格独立测试。

## 作者证据
正式Table2 GRACE/MERIT accuracy：Cora80.0/83.1，CiteSeer71.7/74.0，PubMed79.5/80.1，Photo81.8/87.4，CS90.1/92.4；作者引文图Planetoid、Photo/CS每类30随机训练验证集合，不能跨论文绝对排名。Table3：
| 设置 | CiteSeer | Photo |
|---|---:|---:|
| 无跨网络 |73.8±.4|87.0±.1|
| 无跨视图 |73.6±.4|87.1±.3|
| 完整 |74.0±.7|87.4±.2|
作者Fig3报告beta=.4–.6通常较优，m=1较弱、m=0也可表现更好，并提出predictor/stopgrad可能是重要成分（作者推测）；不能认为较长历史一定改善分类。消融差距有限，源码存在测试选择边界，不称已验证独立因果。

## F关联认识
MERIT说明真实实例竞争、停止梯度教师及当前模型直接学习可以共同存在；有教师不自动去负。与RGRL的分布关系目标、GTCA共同训练两参数独立模型、WCL辅助困难判断相比，教师在此是真实候选key，当前模型承担另一完整对比；不预设EMA为研究核心。结合Suitable RGRL clean teacher历史反例（F-R2）认识稳定性不等于分类；作者m=0结果使“历史信息有效”不能脱离任务和更新职责讨论。保留成熟框架与精确负分区区别，后续可按需引用，不开展新候选/实验。
