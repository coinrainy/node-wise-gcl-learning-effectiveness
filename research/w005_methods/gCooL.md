# gCooL — 群体形成与节点学习的共同发展
WWW 2022，arXiv:2110.14863 v2。状态：完整核心机制、单图作者代码与主要消融已核；实际类数选择和评价需适配。2026-11-28整理。
来源：[原文](https://arxiv.org/pdf/2110.14863) §3.1–3.3 Eq6–17、Table7、Appendix B/C；[固定代码85c2151d](https://github.com/lblaoke/gCooL/tree/85c2151d2130413cb8a5154c241d56f476fae12e)、[W005 R4](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/phase2/w005-open-gcl/research/W005_R4_MATURE_FRAMEWORK_DEVELOPMENT_2026-11-28.md)、[E-R1 §2.1](https://github.com/coinrainy/node-wise-gcl-learning-effectiveness/blob/490b7a23ce5b8d7c249db54214ee350e0c05ae48/research/W005_E_R1_NODE_GROUP_COLEARNING_2026-11-28.md)。

## 研究思想
节点实例区别不足以表达群体共同关系。作者在原真实节点对比之外，同时学习社区分配与节点—社区比较。即便两个节点同属一组，它们仍承担原实例竞争，又可以共同学习同一群体目标。

## 端到端框架
原A/X→两随机图观察→共享GCN输出H→MLP投影。DeCA用K个可学习中心产生R，按组内/组间边密度学习社区分配；ReSC保留同一节点跨视图正样本对与其他真实节点负样本；额外节点—社区目标以另一观察的所属群体为正、其他群体为负，论文RBF强调相近社区。L=L_node+alpha(t)L_DeCA+(1-alpha(t))L_com，alpha=exp(-t/eta)，学习重心从形成群体转向利用群体。最终冻结原图投影前GCN。社区目标不是替代其他真实节点负样本池，学习目的和对象互补。

## 作者实现与边界
固定代码分配输入detach，DeCA仅经中心更新；argmax形成硬成员，实际社区key为另一观察成员均值且detach；cos分支实际指数点积，未使用论文RBF重权；s21=s12导致重复行方向。训练实际使用GCA型增强和共同退场系数max(0,1-epoch/(alpha_rate*stride))，Computers配置社区项200轮后均退出而总2900轮，区别论文Eq17。编码器直接受节点及在启用时社区目标；其对分配的影响主要通过后续重算，不是可微分配反馈。Appendix B建议K近真实类别数，不能作为本项目无类数训练原样使用；需无标签确定粒度并重新验证。公开eval取test最大值，需严格重设协议。

## 作者证据与可发展资产
Table7 WikiCS指数余弦Micro-F1：仅node75.09、仅community65.78、两者77.29、完整78.74；作者协议支持联合学习，不分离所有实现差异。可发展实例与共同任务互补、群体形成与利用分开组织，比较HomoGCL可微在线关系、CSGCL固定竞争先验、FB-GCL直接训练融合。W001局部困难负集中反例提醒保留合理全局真实竞争；不能把群体纯度或辅助任务收益直接归为分类贡献。未复现作者或新方法。