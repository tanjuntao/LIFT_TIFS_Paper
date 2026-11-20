# 论文工程

本项目使用 IEEEtran 排版。`main.tex` 负责加载宏包、设置图片路径、按顺序引入章节以及生成参考文献；论文内容在 `sections/` 中编写。

## 目录结构

```text
main.tex                         # 论文编译入口
supplement.tex                   # 独立双栏补充材料入口（最多 5 页）
latexmkrc                        # 自动生成正文和补充材料的互引辅助文件
IEEEtran.cls                     # IEEE 排版类
ref.bib                          # 统一的 BibTeX 文献库
sections/
  frontmatter.tex                # 标题、作者与单位
  abstract.tex                   # 摘要与关键词
  intro.tex                      # 引言
  background.tex                 # II. Preliminaries
  problem_and_threat_model.tex   # III. Problem Formulation
  method.tex                     # IV. The LIFT Framework
  security_analysis.tex          # V. Security and Correctness
  supplement_protocols.tex       # 补充协议构造
  supplement_security.tex        # 完整安全证明
  supplement_numerics.tex        # 正确性和数值误差推导
  supplement_experiments.tex     # 附加实验
  experiments.tex                # VI. Performance Evaluation
  related_work.tex               # VII. Related Work
  conclusion.tex                 # VIII. Conclusion
figures/                         # 论文使用的实验图、方法图
  README.md
data/                           # 绘图数据与绘图代码
  README.md
```

Preliminaries、Problem Formulation、The LIFT Framework、Security and Correctness 和 Related Work 已写入英文初稿。Performance Evaluation 和 Additional Experiments 已按大纲展开，绘图数据和复现命令见 data/README.md。补充材料还包含构造、联合安全证明和数值推导。摘要、Introduction 和 Conclusion 已依据最新正文和研究写作大纲完成。真实数据相对最快安全基线的在线加速范围在 Introduction 中以红色 XXX 标出，待对应实验完成后填写；实验章节原有待补结果继续保留占位。当前工作标题为 `LIFT: Low-Interaction FSS-Based Training of GBDTs via Secret-Partition Reuse`，标题与作者信息统一在 `sections/frontmatter.tex` 中维护。调整章节顺序或新增章节时，在 `main.tex` 中维护相应的 `\input{sections/文件名}`。

2026-11-12 全文审校补充了协议输入输出、两层树示例、分区聚合伪代码、公开数值范围检查及归一化误差推导，并统一了实际桶数与 FSS 补齐域、学习率缩放和掩码记号。实验按既有数值和比较方式统一报告在线时间。该轮正文编译为 11 页，补充材料为 5 页；正文后续为摘要、Introduction 和 Conclusion 预留篇幅。审校记录与验证结果位于 `ppml_engine/research/paper_planning/20261112_full_review/`。

后续结构调整以 commit `55b02cc` 为基线：正文集中解释有界残差评分、评分到选择的交接、联合归一化，以及跨叶值求解器保留路由状态的收益。具体精度配置、公开范围检查、Q78/Q117 尺度推导和截断解码集中在补充材料 I-C、III-B、III-D；正文的数值保证引用这些配置。Overview 中的简短例子沿用原文。该轮正文为 11 页、补充材料为 5 页，记录位于 `ppml_engine/research/paper_planning/20261112_method_numerics_restructure/`。

Overview 图在 commit `ea9a641` 之后重绘为通栏机制图，采用可编辑 draw.io 源文件及原生导出的矢量 PDF，突出树级载荷复用、评分与选择的共享交接、跨叶值求解器保留的路由状态。图源和重建方式见 `figures/README.md`，本轮记录位于 `ppml_engine/research/paper_planning/20261112_overview_redesign/`。

方法节现包含四个算法：Weighted Aggregation、Split Selection、Leaf Weight Computation and Prediction Update、Secure GBDT Training。所有算法在开头统一列出 Input / Output；两个新增协议算法突出评分完成与 GC 输入的联合交换，以及跨叶值求解器保留路由状态的顺序。该轮以 commit `8ee2a5e` 为基线，正文 13 页、补充材料 5 页，记录位于 `ppml_engine/research/paper_planning/20261112_algorithm_blocks/`。

2026-11-12 内容扩充增加了 Introduction 中树级统计与秘密分区的直观解释，将质量主表扩为六个数据集的 Accuracy / ROC-AUC 双指标表，并新增四面板协议微基准图。图的数据、单调用边界与复现脚本见 `data/README.md`。该轮正文为 13 页（含参考文献），补充材料为 5 页；跨方法规模比较在实验章节保留注释模板，待基线结果完成后替换现有规模图。正文当前已接近 13 页预算，后续新增图表需要结合现有图表布局安排。构建、数值核对与页面检查记录位于 `ppml_engine/research/paper_planning/20261112_content_expansion/`。

## 图片与绘图材料

论文中使用的图片统一放进 `figures/`。主文件已设置 `\graphicspath{{figures/}}`，章节中可直接写 `\includegraphics[width=\linewidth]{图片文件名}`。

绘图所需的数据和代码统一放进 `data/`，脚本生成的论文图片输出到 `figures/`。具体约定见这两个目录内的说明。

LaTeX 编译中间文件以及项目根目录、`sections/` 中的编译 PDF 已加入 `.gitignore`。`figures/` 中的 PDF 图片正常纳入版本管理；临时构建和检查材料放在 `build/` 或 `tmp/` 中。

## 参考文献与编译

所有 BibTeX 条目统一添加到 `ref.bib`，正文用 `\cite{文献键}` 引用，参考文献按 IEEEtran 样式排版。

在项目根目录用以下完整流程编译正文、文献与交叉引用：

```sh
pdflatex -interaction=nonstopmode -halt-on-error main.tex
bibtex main
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

也可以使用以下命令自动完成所需编译轮次：

```sh
latexmk -pdf main.tex
```

## 补充材料

`main.tex` 和 `supplement.tex` 通过 `xr` 读取彼此的交叉引用。补充材料的公式与引理采用 S 前缀；文献编号沿用正文，不重复排印完整参考文献。`latexmkrc` 会在编译选定入口前自动准备两份文档的 `.aux` 和正文参考文献，支持本地与 Overleaf 的干净编译；无需上传生成的 `.aux` 文件。

在项目根目录运行：

```sh
latexmk -pdf main.tex
latexmk -pdf supplement.tex
```

Overleaf 的 Main document 选择 `main.tex` 或 `supplement.tex` 即可分别预览；同一配置会检查两份文档。手动逐轮编译时，也可以在完成前述正文编译流程后建立双向引用：

```sh
pdflatex -interaction=nonstopmode -halt-on-error supplement.tex
pdflatex -interaction=nonstopmode -halt-on-error supplement.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error supplement.tex
```

正文预算为 13 页（含参考文献），补充材料为 5 页。当前论文协议的叶值最终截断采用精确 floor 和额外的低位进位 DCF；此前运行时间对应修改前的协议，正式实验需要先完成这一步的实现与验证并计入成本。详细状态和推导校验记录保存在研究归档中。
