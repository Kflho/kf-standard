# 配图与图表

本簇管申报图的版式、画布与令牌、指标表述，以及数据图的图表规范。主文档只列这一簇的触发词，具体任务按本册导航。

## 簇内路由

| 任务 | 先读 | 入口 |（人工：按图型入口逐项核对）
| --- | --- | --- |
| 画框架图、技术路线图、计划矩阵 | [figure-types](figure-types.md) | `scripts/layout_flow.py`、`scripts/fit_canvas.py`、`assets/template.svg` |
| 选引擎、定画布与导出方式 | [figure-engine](figure-engine.md)、[基准用例](design-notes/bench/content.md) | `scripts/render_svg.py`、`scripts/svg_to_pdf.py` |
| 配配色、字体、字号、线宽、间距 | [design-tokens](design-tokens.md)、[style-tokens](style-tokens.md) | `scripts/tokens.py` |
| 指标、术语、图例与标注写法 | [indicator-wording](indicator-wording.md) | — |
| 用 Graphviz 画关系图与流程图 | [graphviz-usage](graphviz-usage.md) | `scripts/gv_figure.py` |
| 数据图的字号、线号、颜色、图例、长宽比 | [chart-norms](chart-norms.md) | — |
| MATLAB 数据图产物 | [matlab-figures](matlab-figures.md) | `assets/matlab/export_figure.m`、`figure_cases.m` |
| 产物定稿前的几何自检 | [figure-types](figure-types.md) 的「自检」 | `scripts/check_overlap.py`、`check_symbols.py`、`check_spacing.py`、`check_connectors.py`、`check_consistency.py`、`audit_text.py` |

## 硬约束

坐标、字号与间距取自 `scripts/tokens.py`，单个图内不重复定义这些数值。作图前先将格子布局与每格文字写成纯文本，结构与文案确定后进入画布。定稿前依次执行越界、压线、禁用符号与文字清单检查，全部通过后查看渲染结果。仅以颜色区分的数据序列，灰度打印后仍须可分辨。

## 本簇不做

页片、报告文字与产物审美由 `kf-proposal-exports` 负责；文档排版与格式转换由 `kf-personal-service` 与 [writing](writing.md) 负责。
