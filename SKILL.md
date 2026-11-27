---
name: kf-standard
description: kf 的全部个人规范：文字（语体、用词、Word 排版、落笔判据）、配图（框架图/技术路线图/计划矩阵的版式、画布与令牌、几何自检）、图表（字号、线号、颜色、图例、长宽比）、软件使用（文档管理、Obsidian、Zotero、读写权限与读取分层）。要定规范、查规范、校产物是否符合规范时用它；开发流程见 kf-personal-development，资源与仓库归属见 kf-resources-management。
---

# kf-standard

kf 的个人规范只有这一个入口。规范写在 `references/`，可执行的检查写成脚本；产物由谁生成不在这里定。

## 能力分层

| 层 | 内容 | 何时加载 |
| --- | --- | --- |
| **常驻** | 本文件（五类规范的入口与边界） | 每次会话 |
| **选择性** | `references/` 各册，按触发读一册 | 对应任务出现时 |
| **交付前一次** | 产物自检脚本（几何、符号、间距、文字） | 产物定稿前 |

## 阶段路由

| 触发 | 先读 | 工具 |
| --- | --- | --- |
| 定语体、写文档、Word 排版、落笔判据、文件归属 | [writing](references/writing.md) | `<kf-service>/scripts/docs/format_docx.py` |
| 语言风格、用词、去 AI 味、词表 | `<kf-proposal>/references/text-quality.md`、`text-norms.md` | `<kf-proposal>/scripts/text_check.py` |
| 画框架图 / 技术路线图 / 计划矩阵 | [figure-types](references/figure-types.md)、[figure-engine](references/figure-engine.md) | `scripts/layout_flow.py`、`scripts/fit_canvas.py`、`assets/template.svg` |
| 配色、字体、画布尺寸、间距令牌 | [style-tokens](references/style-tokens.md)、[design-tokens](references/design-tokens.md) | `scripts/tokens.py` |
| 指标、术语、图例的写法 | [indicator-wording](references/indicator-wording.md)、[graphviz-usage](references/graphviz-usage.md) | `scripts/gv_figure.py` |
| MATLAB 数据图产物 | [matlab-figures](references/matlab-figures.md) | `assets/matlab/export_figure.m`、`figure_cases.m` |
| 图表的字号、线号、颜色、图例、长宽比 | [chart-norms](references/chart-norms.md) | — |
| 产物定稿前的几何自检 | [figure-types](references/figure-types.md) 的「自检」 | `scripts/check_overlap.py`、`check_symbols.py`、`check_spacing.py`、`check_connectors.py`、`check_consistency.py`、`audit_text.py`、`render_svg.py`、`svg_to_pdf.py` |
| 文档管理：Obsidian、Zotero、读写权限、读取分层 | [doc-management](references/doc-management.md) | `<kf-service>/scripts/config/notes.py`、`<kf-service>/scripts/docs/zotero.py` |
| 开发流程、目录与闸门 | 调用 `kf-personal-development` | `<kf-dev>/scripts/check_all.py` |

## 边界

- 文档位置、仓库归属、配置与密钥：`kf-resources-management`。
- 产物生成与交付：页片与文字质量优化在 `kf-proposal-exports`，文档格式转换在 `kf-personal-service`。
- 开发流程、测试、发布：`kf-personal-development`。

## 参考

五类规范的原文都在 `references/`，判据以各册为准。规范改了先改这里，再改各项目里的生成脚本与测试；两份写法冲突时以本 skill 为准。
