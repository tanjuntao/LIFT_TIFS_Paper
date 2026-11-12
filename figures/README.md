# 论文图片

这里存放论文实际使用的实验图和方法图，供 `sections/` 中的章节引用。

- 按内容命名，例如 `method_overview.pdf`、`accuracy_comparison.pdf`。
- 绘图脚本生成的最终图片也输出到这个目录。
- 图片对应的数据和绘图代码放在 `data/` 中。

`main.tex` 已设置图片查找路径，章节中可直接用 `\includegraphics{文件名}` 引用。

## LIFT overview

`lift_overview.drawio` 是可编辑图源，包含原生文字、图形和连线。正文以双栏通栏方式加载 `lift_overview.pdf`；PDF 由 draw.io 32.6.10 原生导出，并嵌入可编辑图源。`lift_overview.png` 用于预览。

图分成 Weighted Aggregation、Split Selection 和 Leaf Computation 三个区域，分别展示树级 G/H 与秘密分区、评分完成与 GC 输入的共享交接，以及跨叶值求解器保留的路由状态。内部层循环与下一棵树的循环分开绘制。

`data/draw_lift_overview.py` 可重建 draw.io 和等价 TikZ 图源。直接在 draw.io 中调整后的版本应另存，避免重新生成时覆盖手工编辑。

从论文工程根目录导出：

```sh
python3 data/draw_lift_overview.py
drawio --disable-update --theme light -x -f pdf -e --crop -b 8 \
  -o figures/lift_overview.pdf figures/lift_overview.drawio
```

如使用便携版，将命令中的 `drawio` 替换为应用内的可执行文件路径。TikZ 源文件 `lift_overview.tex` 提供 LaTeX 重绘版本；当前正文使用 draw.io 原生导出的 PDF。图中全部元素均为自建矢量对象，无外部图标素材。
