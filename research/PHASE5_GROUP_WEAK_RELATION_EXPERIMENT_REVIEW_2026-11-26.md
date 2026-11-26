# 第五阶段：群体级弱关系联合对比首轮实验的独立复核与研究判断

日期：2026-11-26。主研究分支 phase2/integrated-review；实验分支 codex/group-weak-relations-cora，固定证据快照 7edd8c59ef4b4a4aa8a1349ac2b35970eab33d0d。性质：实验结果整合和独立判断，不是新实验、正式论文选题或下一轮训练授权。

## 1. 恢复与审查范围

用户告知实验完成。定位实验分支及 HEAD，比较研究分支（5e7772a）到实验分支的10次提交；阅读实验 [REPORT](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/7edd8c59ef4b4a4aa8a1349ac2b35970eab33d0d/experiments/group_weak_relations_20261126/REPORT.md)、[PROTOCOL](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/7edd8c59ef4b4a4aa8a1349ac2b35970eab33d0d/experiments/group_weak_relations_20261126/PROTOCOL.md)、[配置](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/7edd8c59ef4b4a4aa8a1349ac2b35970eab33d0d/configs/group_weak_relations/cora.json)、[方法](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/7edd8c59ef4b4a4aa8a1349ac2b35970eab33d0d/methods/GROUP_WEAK_RELATIONS.md)、[损失](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/7edd8c59ef4b4a4aa8a1349ac2b35970eab33d0d/group_gcl/loss.py)、[关系构造](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/7edd8c59ef4b4a4aa8a1349ac2b35970eab33d0d/group_gcl/relations.py)、[预训练](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/7edd8c59ef4b4a4aa8a1349ac2b35970eab33d0d/group_gcl/train.py)、[数据准备](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/7edd8c59ef4b4a4aa8a1349ac2b35970eab33d0d/group_gcl/data.py)、[评价](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/7edd8c59ef4b4a4aa8a1349ac2b35970eab33d0d/group_gcl/evaluate.py)、[测试前审计](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/7edd8c59ef4b4a4aa8a1349ac2b35970eab33d0d/experiments/group_weak_relations_20261126/results/audit_pre_release.json)、[配置选择](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/7edd8c59ef4b4a4aa8a1349ac2b35970eab33d0d/experiments/group_weak_relations_20261126/results/selection.json)、[逐种子](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/7edd8c59ef4b4a4aa8a1349ac2b35970eab33d0d/experiments/group_weak_relations_20261126/results/encoder_results.csv)、[事后关系诊断](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/7edd8c59ef4b4a4aa8a1349ac2b35970eab33d0d/experiments/group_weak_relations_20261126/results/posthoc_relation_quality.json) 等。对逐种子 CSV 独立复算确认阶段平均验证/测试准确率及配对差；未访问远程权重、运行训练、验证服务器执行时间或重新审计全部 artifacts。原始报告的封存/哈希审计依据仓库记录和代码，不冒称本轮亲自运行。

## 2. 实际方法与实验可靠性

原方案没有被悄悄替换：PPR top20 与互为属性近邻 top20 形成 R；固定 Louvain 分组，组内 S/F 均命中且无精确共同正 R 才产生 B；只使用候选成员而非整组，其他不确定关系屏蔽。双视图共享 GCN/投影，损失在 Z 空间，冻结原图 H 线性评价。loss.py 中独立身份和强正单点、各弱袋 logsumexp，目标质量和为1、共用一个真实节点分母，弱方法共享 R/union/N，随机袋保留每个 anchor 的袋数及逐袋大小。原 GRACE 还包含同视图负样本，本实验仅用跨视图，故 identity 不是原样 GRACE。没有发现静态代码层面改变核心思想的明显错误。数据准备用标签做分层，预训练与关系构造只读 graph.npz，分类器用开发标签；代码与审计记录支持当前任务边界。

51 次开发（3个独立编码器种子）+55 次确认（5个独立种子），固定200 epoch最后检查点；固定外层2168个测试节点，540个开发节点反复分为270训练/270验证。十次分类不是十次独立预训练。确认配置仅凭开发验证固定，Photo gate 在测试发布前 false。真实数据已有历史研究，不称跨全部研究历史的绝对盲测。OVR/liblinear 以验证 subset accuracy 选 C、报告 argmax accuracy，需在未来维持统一协议。没有必要因为整体结果不佳而任意怀疑基线或重跑。

## 3. 复算结果与适用范围

确认阶段（每编码器先平均十次线性分类）：

| 方法 | 验证Acc% | 测试Acc% |
|---|---:|---:|
| identity | 81.6741 | 82.9428 |
| mask | 81.8074 | 83.0314 |
| strong | 82.2889 | 83.2694 |
| weak_nodes | 82.6444 | 83.2887 |
| weak_nodes_group | 82.5778 | 83.2408 |
| weak_single | 82.4444 | 83.2675 |
| weak_struct | 82.2963 | 83.2113 |
| weak_random | 82.5407 | 83.2814 |
| weak_random_alt | 82.5111 | 83.2408 |
| strong_tuned | 82.1259 | 83.1919 |
| weak_random_tuned | 81.8667 | 83.1624 |

strong-identity +0.3266 pp, 5/5胜；weak_struct-identity +0.2685 pp, 4/5；weak_struct-strong -0.0581 pp, 1/5；-weak_nodes -0.0775 pp, 0/5；-weak_single -0.0563 pp；-weak_random -0.0701 pp, 0/5；-weak_random_alt -0.0295 pp, 1/5。与验证选择的 strong_tuned +0.0194 pp，区间跨零；不能只挑该比较宣布有效。同权重 strong 为必要机制参照。复算用1e-8 pp容差识别平局：weak_struct vs weak_single 实为1胜1平3负，原报告2/5胜来自约1.4e-14 pp的浮点误差。该小问题不改变均值或去留判断。五个确认种子与固定图/测试集下的配对区间只是局部不确定性，不作跨图普适性结论。源结果见 [逐种子数据](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/7edd8c59ef4b4a4aa8a1349ac2b35970eab33d0d/experiments/group_weak_relations_20261126/results/encoder_results.csv) 和 [配对差](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/7edd8c59ef4b4a4aa8a1349ac2b35970eab33d0d/experiments/group_weak_relations_20261126/results/paired_test_effects.csv)。

结论：相对 identity 的小增益可主要由成熟多正+mask 解释，未得到弱关系集合学习或结构分袋的独立收益证据。遵循实验分支 D006 的条件性投入停止：不扩展 Photo、不继续围绕 v1 调参。D006 是用户原先实验授权下的具体实施停止，不是用户关闭群体关系或确定新论文方向；本分支不自动复制正式决策，保留原始 [D006](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/7edd8c59ef4b4a4aa8a1349ac2b35970eab33d0d/research/DECISIONS.md#d006--完成群体弱关系首轮实验暂停该具体实现的扩展)。

## 4. 更重要的研究认识

- 原构思混合了两个命题：候选成员不确定时，不必给每个成员固定正质量；不同结构组的弱关系都值得各自得到固定正质量。前者用 logsumexp 实现，后者来自按袋均分的目标质量。相同 union 和分母下，L_struct-L_single=w_B(log G+KL(U_G||pi))，pi 为弱节点分数在各袋之间的分布；本来袋内允许不确定，并不意味着组间没有强约束。只有多袋 anchor（23.04%）才可能受这一分袋差别影响，弱袋总覆盖54.62%，不能称完全无覆盖。
- 标签在测试开放后作诊断：R逐对同类89.55%，弱候选65.69%；2307个结构袋中23.75%没有同类成员，而相同 union/袋数/袋大小的两种随机切袋为16.64%/17.17%。多袋 anchor 更明显（28.31% vs17.01%/17.84%）。结构分袋使部分非同类候选集中成一个仍被要求取得正概率质量的事件，可能是负结果原因；未干预证实唯一因果，不能用标签挑选下一版本的组。
- 允许袋内不均匀分配不等于学会识别正确成员：事后非同类成员责任质量结构约42.00%，strong约42.01%，单袋约42.00%。Z相似度升高而H分类无增益，与前期 Suitable 对关系代理和最终分类的认识一致。不是要回到投影头或代理诊断作为默认创新。
- **群体筛选和群体组织是两个不同作用。** weak_random 固定结构筛选后的 union，仅替换分袋。因此结果直接约束的是同弱候选下结构分袋；不单独回答结构群体是否帮助发现弱候选。全局随机分组重筛使 union 和覆盖不同，不能作为同条件训练对照。尚未验证也不意味着值得马上开新筛选方案。
- 历史候选分群负竞争、全图与群体内条件判别未由当前实验检验；群体中心的其他历史负面结果亦是特定实现。不把不同实验混为群体方向无效的证据。

## 5. 下一步建议（待用户选择）

当前应结束这一具体弱袋候选，不追加相同机制的权重/阈值/聚类算法变体。短阶段复盘回到用户认可的最初群体思想：从群体关系如何组织真实节点的对比任务出发，比较先前的分组负向竞争、群体条件下的关系判别以及其他有完整 GCL 研究依据的学习方式；不要求保留弱正集合，也不默认把群体筛选当新主线。吸收强正+mask 的成熟基线作为对照，而非把小幅收益当新贡献。只在出现明确不同的学习职责且与冻结分类目标相符时构思新方法；群体思想仍不吸引时允许重新开放整体研究。GRAIL 完整公式/源码仍未核实，本轮没有进行外部文献核查。若后续开发吸收本轮测试/标签诊断，新实验须预先建立未使用的最终评价边界，不能复用已开放的 Cora 外层测试并称盲测；新方法可先用开发数据，独立图/未使用标签评价按实际可行性确定。未启动新实验。

仅将关键实验结论同步到主研究分支报告、STATE和LOG，不合并 Codex 代码、改动 AGENTS/RESEARCH_TOPIC/DECISIONS/main、覆盖实验分支或重写旧报告。正式研究方向由用户选择。
