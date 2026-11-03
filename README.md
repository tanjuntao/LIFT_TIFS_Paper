# 论文工程

本项目使用 IEEEtran 排版。`main.tex` 负责加载宏包、设置图片路径、按顺序引入章节以及生成参考文献；论文内容在 `sections/` 中编写。

## 目录结构

```text
main.tex                         # 论文编译入口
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
  experiments.tex                # VI. Performance Evaluation
  related_work.tex               # VII. Related Work
  conclusion.tex                 # VIII. Conclusion
figures/                         # 论文使用的实验图、方法图
  README.md
data/                           # 绘图数据与绘图代码
  README.md
```

Preliminaries、Problem Formulation 和 Related Work 已写入英文初稿和文献引用；其余章节保留章节标题、交叉引用标签和写作提示，等待后续撰写。章节顺序遵循研究写作大纲，Introduction 的完整正文最后撰写。当前工作标题为 `LIFT: Fast Secure GBDT Training via Secret-Partition Reuse`，标题与作者信息统一在 `sections/frontmatter.tex` 中维护。调整章节顺序或新增章节时，在 `main.tex` 中维护相应的 `\input{sections/文件名}`。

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
