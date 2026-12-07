# 论文图片

这里存放论文实际使用的实验图和方法图，供 `sections/` 中的章节引用。

- 按内容命名，例如 `method_overview.pdf`、`accuracy_comparison.pdf`。
- 绘图脚本生成的最终图片也输出到这个目录。
- 图片对应的数据和绘图代码放在 `data/` 中。

`main.tex` 已设置图片查找路径，章节中可直接用 `\includegraphics{文件名}` 引用。

## LIFT overview

`lift-overview-v4.drawio` 是当前的可编辑图源。正文在双栏通栏位置加载由 draw.io 原生导出的 `lift_overview.pdf`，PDF 内嵌可编辑图源。

图分为 Weighted aggregation ($\Pi_{\mathsf{Agg}}$)、Split selection ($\Pi_{\mathsf{BestSplit}}$) 和 Leaf computation ($\Pi_{\mathsf{Leaf}}$) 三栏。虚线标出跨树桶编码、树级 g/h 和叶层秘密路由的复用。内部层通过追加掩码分支位推进到下一层，更新后的预测分数份额从右侧传给下一棵树。

在论文工程根目录运行以下命令导出当前图。

```sh
drawio --disable-update --theme light -x -f pdf -e --crop -b 8 \
  -o figures/lift_overview.pdf figures/lift-overview-v4.drawio
```

如使用便携版，将 `drawio` 替换为应用内的可执行文件路径。`data/draw_lift_overview.py` 对应旧版 `lift_overview.drawio` 和 `lift_overview.tex`。图中全部元素均为自建矢量对象，无外部图标素材。

## 协议微基准图

`lift_microbenchmarks.pdf` 是正文通栏四面板图，由 `data/plot_microbenchmarks.py` 读取 `data/microbenchmarks.csv` 生成，`lift_microbenchmarks.png` 为预览。四个面板分别展示聚合本地耗时、聚合发送量、评分发送量，以及终端统计和预测回填发送量。图使用嵌入字体的矢量 PDF；聚合发送量保留真实零值，叶子层发送量采用对数轴与数值标注。测量边界及来源见 `data/README.md`。
