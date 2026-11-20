# 绘图数据与代码

从论文项目根目录运行下列脚本。实验图使用 Python 3 和 Matplotlib，从同目录读取 CSV，并把矢量 PDF 写入项目的 `figures/`。当前 Overview 直接从 `figures/lift-overview-v4.drawio` 导出，命令见 `figures/README.md`。

| 图 | 脚本 | 数据 |
| --- | --- | --- |
| LIFT overview（旧版） | `draw_lift_overview.py` | `sections/method.tex` 中的协议依赖 |
| 双 WAN 整训阶段、WAN-B 消融阶段 | `plot_training_phases.py` | `training_phases.csv`、`ablation_phases.csv` |
| 聚合、评分与叶子层协议微基准 | `plot_microbenchmarks.py` | `microbenchmarks.csv` |
| 合成样本规模 | `plot_sample_scaling.py` | `sample_scaling.csv` |
| WAN-B 单参数扫描 | `plot_parameter_study.py` | `parameter_study.csv` |
| Q16 明文验证学习曲线 | `plot_plaintext_learning_curves.py` | `plaintext_learning_curves.csv` |

数据来源为 PPML Engine 的 `research/paper_experiments/`。

- 整训阶段取《实验结果总表》的 P01 六阶段分解。消融阶段取首轮 A01 的 WAN-B 原始 `result.json`。阶段耗时来自该次完整训练较慢的一方，发送量来自该次完整训练发送量较大的一方。每棵树的量以完整五树训练摊销。
- 样本规模取 `runs/20261110_bcf_ready_v1/cells/` 中 250K、500K、1M 对应的六个 E01 原始结果。
- 参数扫描的 CSV 逐点记录原始结果相对路径及测量批次。图使用独立数据点，各批次使用不同的标记。
- 明文曲线取 `runs/20261102_first_pass_v1/learning_curves/` 中五个数据集的 10、30、50 树检查点。CSV 记录源结果的 SHA-256。每个数据集的三个点来自同一训练，验证集从 seed-2026 的训练分区中划出。

## 协议微基准

运行 `python3 data/plot_microbenchmarks.py`，生成 `figures/lift_microbenchmarks.pdf` 和 PNG 预览。CSV 逐项转录 `sections/supplement_experiments.tex` 的层级与叶子层微基准表，并与 `ppml_engine/research/paper_experiments/实验结果总表.md` 的 A02 汇总核对，保留原表显示精度。

这些结果来自 100K 样本的双角色内存链路，每个数值对应一次协议调用。聚合使用 16 特征、8 桶；评分使用每节点 112 个候选；叶子层包含 8 个父节点、16 个叶子。TX 取单次调用中较大发送方的发送量。根聚合包含树级载荷初始化；后续聚合从已建立的分区与 G/H 编码开始，零 TX 不包含分区更新。终端统计从父状态和最后一次分裂开始，预测回填从保留的路由状态和共享叶值开始。图中本地耗时与 WAN 整训耗时分别报告，叶值求解器数据继续列在补充表。

正文质量表统一展示六个数据集的 Accuracy 和 ROC-AUC，数值与补充材料质量表逐项对应；F1 继续在补充材料展示。跨方法样本规模图在 `sections/experiments.tex` 保留注释模板，待基线实验完成且各序列的计时范围一致后，替换现有 LIFT-only 规模图。
