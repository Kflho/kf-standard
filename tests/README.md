# kf-standard 测试入口

测试在本 skill 的 `tests/`，直接跑：

```text
python -m pytest -q tests
```

## 覆盖映射

| 脚本 | 测试 |
| --- | --- |
| `scripts/tokens.py` | `test_figure_template.py` |
| `scripts/compose_render.py`、`nested_box.py`、`nested_render.py`、`grid_layout.py`、`lines.py`、`fit_canvas.py`、`render_svg.py` | `test_figure_template.py`、`test_layout_flow.py` |
| `scripts/gv_figure.py`、`svg_to_pdf.py` | `test_svg_to_pdf.py`、`test_figure_checks.py` |
| `scripts/audit_text.py` | `test_layout_flow.py`（文字越界与行首标点） |

## 人工项

- 真实 PPT 导入后的字体与线宽；
- Graphviz 版本差异；
- 图目的视美观与配色，按 `figure-types.md` 逐图核对。
