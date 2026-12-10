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
- 明文曲线取 `runs/20261102_first_pass_v1/learning_curves/` 中五个数据集的 10、30、50 树检查点。CSV 记录源结果的 SHA-256。每个数据集的三个点来自同一训练，验证集从 seed-2026 的训练分区中划出。

## 12 月 10 日在线效率结果

以 `runs/20261102_first_pass_v1/overnight_queue_20261204.json` 为清单。前 46 项都有独立的 `efficiency/实验名/链路/方法/result.json`，双方记录使用 `prebinned_active_online_v2`。在线秒数取较慢一方的整林在线时间，再除以树数。每树 MiB 取发送量较大一方的应用层字节数，再除以树数和 1,048,576。两个主表的通信列使用 WAN-B 的实测值。

- `sample_scaling.csv` 收录 25 个配置。100K 沿用默认配置表，其余取本批 E01。运行 `python3 data/plot_sample_scaling.py` 可重绘 WAN-A 耗时、WAN-B 耗时和 WAN-B 通信三个面板。基线曲线随已测样本数停止。
- `parameter_study.csv` 共 16 个参数点，四条轴共享 100K 默认点，其余 12 个点取 `S_v8_*`。运行 `python3 data/plot_parameter_study.py` 可重绘参数图。补充表按参数值、每树秒数、每树 MiB 逐点列出。
- `real_wan_runs.csv` 记录 a9a、Skin 和 Covtype 的 20 个五树结果。正文的实际数据加速范围取每个数据集、每条链路上最快的已测基线。Gibbon-R64 指使用 General Ring64 分裂规划器的实现。
- 100K Matched FSS 的 LAN 行来自 `efficiency/primary_v8_f4v2_N100K_F16_B8_D4_T5/LAN/matched_fss/result.json`，五树在线时间 29.793554057 秒，单方最大发送量 203476156 字节。
- 第 47 项是 SiGBDT 的百万行 WAN-B 五树实验。第 48 项是 Guard-GBDT 的 Covtype WAN-A 单树探测。两项当前缺少可用结果。单树探测与正文五树表使用不同的森林大小。
- 补充材料里的整林展开时间和展开内存来自独立的 `runs/20261110_bcf_ready_v1/` 批次，用于报告已有材料的准备开销。

## 协议微基准

运行 `python3 data/plot_microbenchmarks.py`，生成 `figures/lift_microbenchmarks.pdf` 和 PNG 预览。CSV 逐项转录 `sections/supplement_experiments.tex` 的层级与叶子层微基准表，并与 `ppml_engine/research/paper_experiments/实验结果总表.md` 的 A02 汇总核对，保留原表显示精度。

这些结果来自 100K 样本的双角色内存链路，每个数值对应一次协议调用。聚合使用 16 特征、8 桶；评分使用每节点 112 个候选；叶子层包含 8 个父节点、16 个叶子。TX 取单次调用中较大发送方的发送量。根聚合包含树级载荷初始化；后续聚合从已建立的分区与 G/H 编码开始，零 TX 不包含分区更新。终端统计从父状态和最后一次分裂开始，预测回填从保留的路由状态和共享叶值开始。图中本地耗时与 WAN 整训耗时分别报告，叶值求解器数据继续列在补充表。

正文质量表统一展示六个数据集的 Accuracy 和 ROC-AUC，数值与补充材料质量表逐项对应；F1 继续在补充材料展示。
