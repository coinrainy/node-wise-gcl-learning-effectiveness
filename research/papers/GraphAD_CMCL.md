# GraphAD-CMCL — Community-aware Multi-granularity Contrastive Learning for Graph Anomaly Detection

Panpan Meng, Chenxu Wang, Shihao Wang, Kay Liu, Yankai Chen, Zhanggong Wang, Philip S. Yu. *Expert Systems with Applications* 305 (2026), Article 130872. [DOI](https://doi.org/10.1016/j.eswa.2025.130872) · [ScienceDirect正式文章预览](https://www.sciencedirect.com/science/article/pii/S0957417425044872)。

**证据状态：正式摘要、Highlights、引言及方法章节结构已核；完整损失公式、附录和可确认作者代码未取得。** 这是节点—社区—全图多粒度学习的邻近方法，任务为图异常检测。

## 1. 研究问题

作者研究伪装异常（camouflaged anomalies）：异常节点刻意连接正常节点，导致普通GNN聚合受到污染，进而使节点表示不可靠。作者认为仅使用节点级信息不足以检测不同尺度的异常，需要同时考虑社区与全图层面的正常结构模式。

## 2. 已确认的学习组织

1. **社区发现**：结合图拓扑与节点特征划分社区，构造相对稳定的正常模式。
2. **异常视图生成**：通过feature perturbation生成增强图视图，并构造synthetic anomalies，作者明确称其作为negative samples。
3. **节点—社区对比**：节点表示与其community prototype建立一致性约束，检测节点是否符合局部社区模式。
4. **节点—全图对比**：节点表示与global graph structure建立一致性约束，捕捉局部社区之外的全局偏离。
5. **异常判别**：作者将对比损失作为异常指示信号，并进一步分析多粒度表示的互信息、熵及计算复杂度。

作者在五个真实基准数据集上评估，报告优于多数已有异常检测方法。

## 3. 仍待核实的机制

当前摘要没有给出足够信息确认：
- 社区检测算法、社区是否重叠以及社区数量如何确定；
- community prototype和global graph representation的具体计算方式；
- 两个对比目标的anchor、positive、negative和分母；
- synthetic anomaly如何生成、是否在两个目标中共用；
- 是否另有真实异节点负样本池，传统节点实例负是否保留；
- 两个层次的损失怎样组合、梯度怎样更新共享编码器；
- 最终异常分数如何由两个对比损失组成，是否存在额外监督信息。

目前只能确认synthetic anomalies被用作负样本；没有证据证明该方法同时保留传统真实节点级负样本，不把未核机制补成标准InfoNCE。

## 4. 与群体学习方向已有方法的关系

- **gCooL**：节点—社区中心关系进入对比目标；GraphAD-CMCL进一步同时引入节点—社区与节点—全图两种层级。
- **DCMSL**：节点实例对比和社区池化表示对比联合优化；GraphAD-CMCL强调局部正常模式和全图正常模式的双尺度异常判别。
- **CCCL**：节点图与社区粗化图之间做跨视图对比，最终预测社区价值；GraphAD-CMCL从节点出发，对齐局部社区和全局图模式，最终检测异常节点。
- **CAP**：社区和代表性子图决定真实节点正负样本；GraphAD-CMCL则使用社区原型/全图结构作为多粒度比较对象，并生成合成异常。

## 5. 项目适配判断

GraphAD-CMCL提供一个值得保留的完整问题视角：同一节点可能需要同时判断其是否符合局部群体模式，以及是否符合整个图的整体模式。两个层次的判别不必等同于增加一个社区均值正样本。

但它的任务是异常检测，synthetic anomalies是明确的负样本来源，特征扰动也是方法组成。当前未证实传统节点实例对比中的其他真实节点负样本被保留，也没有冻结节点表示线性分类证据。因此它属于群体学习方向跨粒度学习的邻近参照，不是本项目合规方法。未取得作者代码、未运行或复现。
