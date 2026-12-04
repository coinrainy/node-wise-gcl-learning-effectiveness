> **历史归档（2026-12-04）**：本文件属于已经退出当前流程的旧三入口研究体系，仅用于历史追溯，不作为当前研究指令或新对话启动提示。当前统一入口见仓库根目录 `AGENTS.md` 和 `research/STATE.md`。

# W005：项目背景恢复

继续GitHub仓库`coinrainy/node-wise-gcl-learning-effectiveness`的研究。

使用分支：`phase2/w005-open-gcl`。

本轮研究入口目录：`{填写对应入口目录}`

本轮只恢复必要背景，不开展方法构思。

## 一、项目目标与正式边界

请读取：

**main：**
- `AGENTS.md`
- `research/RESEARCH_TOPIC.md`
- `research/DECISIONS.md`

**W005：**
- `AGENTS.md`
- `README.md`
- `research/STATE.md`
- `research/RESEARCH_GUIDE.md`

特别区分项目硬边界与方法设计选择：

- 无监督节点级GCL、真实同配属性图、预训练不使用真实标签/类别数/标签派生信息、核心任务不采用预测或遮蔽重建、冻结表示线性评价等，按main正式文件执行。
- InfoNCE、双视图、传统节点级真实负样本、群体学习、B/E交叉、特定编码器和损失形式都不是所有方法必须采用的硬约束。
- 遵守D001，但不要把它扩大解释为禁止普通GNN消息传递或所有节点关系学习。

## 二、恢复已有知识基础

读取：

**B：**
- 分支`phase2/w005-b-negative-learning`
- `research/STATE.md`
- `research/w005_methods/README.md`

**E：**
- 分支`phase2/w005-e-group-learning`
- `research/STATE.md`
- `research/w005_methods/README.md`

**F：**
- 分支`phase2/w005-f-task-organization`
- `research/STATE.md`
- `research/w005_methods/README.md`

**W005：**
- `research/stage1/final-overall-gcl-understanding-2026-11-29.md`
- `research/paperwise_problem_collection/README.md`

理解B/E/F的主要知识积累、阶段1总体GCL认识，以及P001–P202论文记录的作用。不需要通读全部论文；具体研究需要时再定向调用。

B/E/F是已有知识的组织方式，不是必须遵循的研究路线。B/E是重要积累，但不要求每项研究都围绕B/E或进行交叉组合。

## 三、恢复本轮入口

读取指定目录中的：
- `README.md`
- `STATE.md`

对`IDEATION_ISSUES.md`只需了解其中归纳的反复出现的构思问题；不要把它当作研究禁令、固定检查表或排除某类方法的依据。只有当前思路确实涉及某个问题时，再查阅对应细节。

不要默认读取另外两个入口的全部过程记录。若有直接相关的研究认识，可按需查看对方的当前STATE或相关记录。

不要默认延续STATE中最近出现的某个候选。此前构思均是研究历史，是否重新发展应由当前研究判断决定。

## 四、研究恢复结果

简要说明：
1. 项目目标和正式边界；
2. B/E/F已有知识的作用；
3. 阶段1总体认识和P001–P202记录的作用；
4. 本轮入口的初始思考视角；
5. 当前研究状态，以及哪些历史构思不应被默认当作主线。

本轮不开展方法构思、不制定额外研究计划、不修改仓库。完成后等待正式研究任务。
