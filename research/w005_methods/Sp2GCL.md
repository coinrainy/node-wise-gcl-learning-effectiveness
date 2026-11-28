# Sp2GCL — 空间与谱表示共同完成实例对比
NeurIPS 2023。状态：原文核心机制/消融已核，已有固定作者节点代码核查，未运行或重审所有入口。2026-11-28整理。
来源：[作者PDF](https://smufang.github.io/paper/NeurIPS23_Sp2GCL.pdf) §4.1–4.3 Eq1–3、§6.1/6.4 Table2/5/6；[代码c22ad444](https://github.com/bdy9527/Sp2GCL/tree/c22ad44459b275f422712e848fe48e0945327be2)、[W002证据](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w002-open-gcl/research/W002_MATURE_METHOD_EVIDENCE_2026-11-27.md)、[F-R1 §2.2](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/e66c64ce2d2e17b5a9e1665c64bf24c7fe2ce448/research/W005_F_R1_REPRESENTATION_TASK_ORGANIZATION_2026-11-28.md)。

## 研究思想与端到端框架
同一节点在空间关系和图谱中有不同观察。原图和属性输入空间GNN，图谱预计算的特征值/向量输入谱编码器；低频特征与EigenMLP的稳定性设计并非普通双增强。两编码结果投影后，同ID跨来源为正，其他实际节点为负，双向跨来源InfoNCE；两个编码器通过同一身份任务联合更新，不是各自独立对比后融合。训练不需要真实类数，作者节点任务进行冻结线性评价。既有节点代码实际共享投影、最终(spa_emb+spe_emb)/2，拼接注释；区别原文两个投影。sign处理、形状/导入疑点、验证并列用test见既有W002核查，不声称代码已复现。
空间与谱一致学习不保证各路全部独有信息保留；平均读出与对比空间不同，需区分输入新增信息、编码器容量、对比组织和读出。

## 作者证据、适配与发展
Table6 PubMed GRACE80.6、+U81.2、+UA81.5、Sp2GCL82.3；Table5普通谱MLP同82.3，复杂谱编码未在该图显示额外均值收益。Table2 WikiCS79.42低于GRACE80.14，不能泛化谱信息优势。作者节点线性评价10次；实际选择协议须重新验证。可继承不同来源共同承担同一真实节点比较，而非默认各自多任务；与GraphECL跨模型邻域关系、FB-GCL独立分支目标和H/Z同编码链任务对照。谱计算与稳定性需在选择框架时复核；不把更换谱模块或简单融合直接当贡献。