# 自动导出：固定模型的实际结果

确认阶段每行先对十次分类求均值，再汇总五个独立编码器；SD 为编码器间样本 SD。

| 方法 | 测试 Accuracy (%) | 编码器 SD (pp) |
|---|---:|---:|
| identity | 82.9428 | 0.7436 |
| mask | 83.0314 | 0.7224 |
| strong | 83.2694 | 0.5908 |
| weak_nodes | 83.2887 | 0.5558 |
| weak_nodes_group | 83.2408 | 0.5456 |
| weak_single | 83.2675 | 0.5094 |
| weak_struct | 83.2113 | 0.5638 |
| weak_random | 83.2814 | 0.5368 |
| weak_random_alt | 83.2408 | 0.5138 |
| strong_tuned | 83.1919 | 0.6722 |
| weak_random_tuned | 83.1624 | 0.4208 |

| 配对差（结构方法减对照） | 均值 (pp) | 95% t 区间 | 胜出种子 |
|---|---:|---:|---:|
| weak_struct - identity | 0.2685 | [-0.0765, 0.6134] | 4/5 |
| weak_struct - mask | 0.1799 | [-0.1732, 0.5330] | 3/5 |
| weak_struct - strong | -0.0581 | [-0.1620, 0.0457] | 1/5 |
| weak_struct - weak_nodes | -0.0775 | [-0.1227, -0.0323] | 0/5 |
| weak_struct - weak_nodes_group | -0.0295 | [-0.1111, 0.0520] | 2/5 |
| weak_struct - weak_single | -0.0563 | [-0.1643, 0.0517] | 2/5 |
| weak_struct - weak_random | -0.0701 | [-0.1239, -0.0163] | 0/5 |
| weak_struct - weak_random_alt | -0.0295 | [-0.1196, 0.0605] | 1/5 |
| weak_struct - strong_tuned | 0.0194 | [-0.2225, 0.2612] | 3/5 |
| weak_struct - weak_random_tuned | 0.0489 | [-0.3222, 0.4200] | 2/5 |
