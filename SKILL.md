---
name: kf-standard
description: kf 的全部个人规范：文字（语体、用词、Word 排版、落笔判据）、配图（框架图/技术路线图/计划矩阵的版式、画布与令牌、几何自检）、图表（字号、线号、颜色、图例、长宽比）、软件使用（文档管理、Obsidian、Zotero、读写权限与读取分层）。要定规范、查规范、校产物是否符合规范时用它；开发流程见 kf-personal-development，资源与仓库归属见 kf-resources-management。
---

# kf-standard

kf 的个人规范在本 skill 中维护：条文放在 `references/`，可用脚本判定的内容写成检查。产物生成方式由 `kf-proposal-exports` 规定。

## 能力分层

| 层 | 内容 | 何时加载 |
| --- | --- | --- |
| **常驻** | 本文件（五类规范的入口与边界） | 每次会话 |
| **选择性** | `references/` 各册，按触发读一册 | 对应任务出现时 |
| **交付前一次** | 产物自检脚本（几何、符号、间距、文字） | 产物定稿前 |

## 阶段路由

先按簇定位，再进簇入口文档找具体任务。簇内有多册时，入口文档负责导航，判据与命令仍在各参考文档。

| 簇 | 触发 | 先读 | 工具 |
| --- | --- | --- | --- |
| 文字规范 | 定语体、写文档、Word 排版、落笔判据、文件归属 | [writing](references/writing.md) | `<kf-service>/scripts/docs/format_docx.py` |
| 配图与图表 | 画框架图 / 技术路线图 / 计划矩阵、配色字体令牌、指标与图例写法、MATLAB 数据图、图表字号线号颜色 | [figure](references/figure.md) | `scripts/`、`assets/` |
| 文档管理 | Obsidian、Zotero、读写权限、读取分层 | [doc-management](references/doc-management.md) | `<kf-service>/scripts/config/notes.py`、`<kf-service>/scripts/docs/zotero.py` |
| 语言风格与文字质量 | 用词、去 AI 味、词表 | `<kf-proposal>/references/text-quality.md`、`text-norms.md` | `<kf-proposal>/scripts/text_check.py` |
| 开发流程与闸门 | 目录、测试、发布、闸门 | 调用 `kf-personal-development` | `<kf-dev>/scripts/check_all.py` |

## 边界

- 文档位置、仓库归属、配置与密钥：`kf-resources-management`。
- 产物生成与交付：页片与文字质量优化在 `kf-proposal-exports`，文档格式转换在 `kf-personal-service`。
- 开发流程、测试、发布：`kf-personal-development`。

## 参考

五类规范的原文都在 `references/`，判据以各册为准。规范改了先改这里，再改各项目里的生成脚本与测试；两份写法冲突时以本 skill 为准。
