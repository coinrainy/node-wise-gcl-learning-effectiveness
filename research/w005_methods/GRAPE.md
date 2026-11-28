# GRAPE — 关系发现与正负学习职责
WWW 2024，DOI 10.1145/3589334.3645327。状态：作者公开核心训练/目标/读出代码已核，正式全文403，原作者消融未新核。2026-11-28整理。
来源：[正式题录](https://doi.org/10.1145/3589334.3645327)、[作者代码](https://github.com/zz-haooo/WWW24-GRAPE)、[B-R1 §3.4](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/4819ef29015c0f2407ccb4c31e794acf03d2b6d2/research/W005_B_R1_NEGATIVE_SUITABILITY_HARDNESS_UTILIZATION_2026-11-28.md)。所读blob：main.py a9e60698、model.py 68d35102、utils.py d9f49d26、hyper_para.py c039d579。

## 研究问题与机制
仅用逐对相似度判断节点关系不一定充分；自表达通过其他节点共同解释某一节点表示的能力发现相关关系，然后选择改变正项或负项。识别关系与利用关系分别组织。

## 完整代码框架
原始图A/X和双随机删边/特征增强共享GCN；原图H用于学习关系，增强表示（可选投影）用于节点对比。每隔interval更新C→Phi→C→S：在当前原图H停止梯度下，用非负自表达残差||H-ReLU(C)H||_F和列L1/L2正则拟合C，Phi按残差与节点嵌入相关及k-hop限制更新梯度支持；S=对称非负C，mask路径抽取非零值缩放并截断至1。S停止梯度，输入对称节点损失。关系辅助拟合不是编码器重建主任务；C为N×N，扩展成本需关注。
记R/B为同/跨观察指数相似矩阵。mask：P=B_ii，N=sum(R_i)+sum(B_i)-R_ii-sum(S_i*(R_i+B_i))；weight：P=B_ii+sum(S_i*R_i)（mean开关按邻接度数归一），N为原R/B总和去R_ii；双向均值-log(P/(P+N))。前者软减排斥，后者额外增加同视图关系正质量但原竞争仍在。代码N含跨视图同ID，mask也未显式清除S对角，不能默认标准GRACE分母；尚未运行验证数值。最终原图GCN detach、单层线性分类。

## 证据与发展边界
主训练代码计算true_Y但已读损失路径未使用；类别数进入分类器，不能据加载标签断言训练使用，也不能全面认证未核加载/选参。线性评价逐轮打印val/test、返回末轮，项目需测试隔离。作者原始结果/消融受全文访问限制，不用NML论文表格替代。可继承周期性关系学习与两种利用方式；与Node Similarity原图静态关系、ProGCL软负权、HomoGCL可微关系反馈比较。重要对照为同关系降权、增正、两者组合与原完整目标；自表达不自动保证语义正确或分类收益。