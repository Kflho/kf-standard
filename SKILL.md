---
name: kf-standard
description: kf 的个人规范：文字规范（语体、用词、落笔判据）、论文格式（Word 与 LaTeX）、界面规范（弹窗、设置页、状态栏，转 kf-proposal-exports）、配图与图表（三类图版式、画布与令牌、图表字号线号颜色、MATLAB 数据图）、文档管理（Obsidian、Zotero、读写权限、读取分层）。适用于要定规范、查规范、查界面规范、检查产物是否符合规范时；开发流程与闸门（目录、测试、发布、闸门）转发给 kf-personal-development，资源与仓库归属见 kf-resources-management。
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

先按簇定位，再进簇入口文档找具体任务。（人工：按开发规范与阶段路由核对）

| 触发 | 先读 | 工具 |（人工：按开发规范与阶段路由核对）
| --- | --- | --- |
| 文字规范：定语体、写文档、落笔判据、文件归属；论文格式（Word 与 LaTeX） | [writing](references/writing.md) | `<kf-service>/scripts/docs/format_docx.py` |
| 配图与图表：画框架图/技术路线图/计划矩阵、配色与令牌、指标与图例、MATLAB 数据图、图表字号线号颜色 | [figure](references/figure.md) | `scripts/`、`assets/` |
| 文档管理：Obsidian、Zotero、读写权限、读取分层 | [doc-management](references/doc-management.md) | `<kf-resources>/scripts/config/notes.py`、`<kf-service>/scripts/docs/zotero.py` |
| 语言风格与文字质量：用词、去 AI 味、词表 | `<kf-proposal>/references/text-quality.md`、`text-norms.md` | `scripts/check_text.py`（总入口，内部调用文字检查） |
| 界面规范与审查：弹窗、设置页、状态栏、界面乱 | `<kf-proposal>/references/interface.md`、`interface-review.md` | `<kf-service>/scripts/ui/cdp.py` 截图 |
| 开发流程与闸门：目录、测试、发布、闸门 | 调用 `kf-personal-development` | `<kf-dev>/scripts/check_all.py` |
## 边界

- 文档位置、仓库归属、配置与密钥：`kf-resources-management`。
- 产物生成与交付：页片、文字质量与界面规范在 `kf-proposal-exports`；文档格式转换在 `kf-personal-service`。
- 开发流程、测试、发布：`kf-personal-development`。

## 参考

五类规范的原文都在 `references/`，判据以各册为准。规范改了先改这里，再改各项目里的生成脚本与测试；两份写法冲突时以本 skill 为准。（tests/）
