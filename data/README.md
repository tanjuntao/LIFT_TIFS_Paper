# 绘图数据与代码

从论文项目根目录运行下列脚本。实验图使用 Python 3 和 Matplotlib，从同目录读取 CSV，并把矢量 PDF 写入项目的 `figures/`。当前 Overview 直接从 `figures/lift-overview-v4.drawio` 导出，命令见 `figures/README.md`。

| 图 | 脚本 | 数据 |
| --- | --- | --- |
| LIFT overview（旧版） | `draw_lift_overview.py` | `sections/method.tex` 中的协议依赖 |
| 双 WAN 整训阶段、WAN-B 消融阶段 | `plot_training_phases.py` | `training_phases.csv`、`ablation_phases.csv` |
| 合成样本规模 | `plot_sample_scaling.py` | `sample_scaling.csv` |
| WAN-B 单参数扫描 | `plot_parameter_study.py` | `parameter_study.csv` |
| Q16 明文验证学习曲线 | `plot_plaintext_learning_curves.py` | `plaintext_learning_curves.csv` |

数据来源为 PPML Engine 的 `research/paper_experiments/`。

- 整训阶段取《实验结果总表》的 P01 六阶段分解。消融阶段取首轮 A01 的 WAN-B 原始 `result.json`。阶段耗时来自该次完整训练较慢的一方，发送量来自该次完整训练发送量较大的一方。每棵树的量以完整五树训练摊销。
- 样本规模取 `runs/20261110_bcf_ready_v1/cells/` 中 250K、500K、1M 对应的六个 E01 原始结果。
- 参数扫描的 CSV 逐点记录原始结果相对路径及测量批次。图使用独立数据点，各批次使用不同的标记。
- 明文曲线取 `runs/20261102_first_pass_v1/learning_curves/` 中五个数据集的 10、30、50 树检查点。CSV 记录源结果的 SHA-256。每个数据集的三个点来自同一训练，验证集从 seed-2026 的训练分区中划出。
