# 论文工程

本项目使用 IEEEtran 排版。`main.tex` 负责加载宏包、设置图片路径、按顺序引入章节以及生成参考文献；论文内容在 `sections/` 中编写。

## 目录结构

```text
main.tex                         # 论文编译入口
IEEEtran.cls                     # IEEE 排版类
ref.bib                          # 统一的 BibTeX 文献库，当前为空
sections/
  frontmatter.tex                # 标题、作者与单位
  abstract.tex                   # 摘要与关键词
  intro.tex                      # 引言
  related_work.tex               # 相关工作
  preliminaries.tex              # 预备知识与符号
  problem_formulation.tex        # 问题定义
  method.tex                     # 方法
  experiments.tex                # 实验
  conclusion.tex                 # 结论
figures/                         # 论文使用的实验图、方法图
  README.md
data/                           # 绘图数据与绘图代码
  README.md
```

各章节文件已经包含章节标题、交叉引用标签和写作提示，正文留空。先在 `sections/frontmatter.tex` 中填写标题和作者，再补充各章内容。调整章节顺序或新增章节时，在 `main.tex` 中维护相应的 `\input{sections/文件名}`。

## 图片与绘图材料

论文中使用的图片统一放进 `figures/`。主文件已设置 `\graphicspath{{figures/}}`，章节中可直接写 `\includegraphics[width=\linewidth]{图片文件名}`。

绘图所需的数据和代码统一放进 `data/`，脚本生成的论文图片输出到 `figures/`。具体约定见这两个目录内的说明。

## 参考文献与编译

所有 BibTeX 条目统一添加到 `ref.bib`，正文用 `\cite{文献键}` 引用，参考文献按 IEEEtran 样式排版。

当前章节与文献库均为空，可以在项目根目录用以下命令检查排版：

```sh
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

添加文献条目并在正文引用后，用以下命令完成文献与交叉引用的编译：

```sh
latexmk -pdf main.tex
```
