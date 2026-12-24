---
name: kf-standard
description: kf 的个人规范：语言风格与情景匹配（情景定语体；严谨性：专有名词与概念先调研、首现解释与论文英文对照、禁用别名、禁止自造词；文本一致性；去 AI 味；统一导出、逐条判断、回填；学术语体，论文撰写、改稿与投稿审阅调用 academic-writing-skills）、文字格式（落笔、论文 Word/LaTeX 格式、文件归属）、英文文字与 LaTeX 源文本检查、配图与图表（画框架图、路线图、计划矩阵、配图版式与令牌、三类图版式、画布与令牌、图表字号线号颜色、MATLAB 数据图、论文报告 PPT 结构）、文档管理（Obsidian、Zotero、读写权限、读取分层）。适用于要定规范、查规范、判断语体是否匹配情景、检查产物是否符合规范时；开发流程与闸门转发给 kf-personal-development，资源与仓库归属见 kf-resources-management。
---

# kf-standard

kf 的所有个人规范都在本 skill：条文放 `references/`，能脚本判定的写成 `scripts/` 的检查，产物生成方式由 `kf-proposal-exports` 规定。

## 能力清单

| 能力 | 规范 | 脚本 | 状态 |
| --- | --- | --- | --- |
| 语言风格：情景匹配、语体选择、AI 痕迹分层 | [writing](references/writing.md)「语言风格与情景匹配」 | `scripts/check_text.py` | 已建 |
| 严谨性：专有名词与概念先调研、禁止自造词 | [writing](references/writing.md)「严谨性」 | `check_text.py --mode consistency` | 已建 |
| 术语、公式、概念首现：论文英文对照、领域通用概念、论文自提概念解释 | [writing](references/writing.md)「术语、公式、概念与方法的首现解释」、[paper-report-ppt](references/paper-report-ppt.md) | 人工逐节/逐页核对；术语登记项目术语表 | 人工 |
| 文本服务对象：读者路径、概念先解释后使用、目标与问题对应 | [writing](references/writing.md)「文本服务对象：读者路径与逻辑检查」 | 人工按读者顺序通读 | 人工 |
| 文本一致性：覆盖范围、结构参照、同步维护 | [writing](references/writing.md)「文本一致性」 | `check_text.py --mode consistency` | 已建 |
| 去 AI 味与 humanizer | [writing](references/writing.md)「去 AI 味」、`<kf-proposal>/references/text-quality.md` | `check_text.py --mode consistency --warnings` | 已建 |
| 文字格式：落笔、论文 Word/LaTeX、文件归属、tex 源码注释 | [writing](references/writing.md)「文字格式」 | `<kf-service>/scripts/docs/format_docx.py`、`<kf-proposal>/scripts/check_tex_source.py` | 已建 |
| 英文文字与 LaTeX 源文本：去 AI 味、学术语体、`\ref` 与引用 | [english-writing](references/english-writing.md) | `scripts/check_english.py` | 已建 |
| 配图：框架图 / 路线图 / 计划矩阵、SVG 版式与令牌 | [figure-types](references/figure-types.md)、[figure](references/figure.md)、[figure-engine](references/figure-engine.md) | `check_overlap.py`、`check_symbols.py`、`check_connectors.py`、`check_consistency.py`、`check_spacing.py` | 已建 |
| 图表：可读性、线号、颜色、图例、长宽比例、指标表述 | [chart-norms](references/chart-norms.md)、[indicator-wording](references/indicator-wording.md) | 人工 | 人工 |
| MATLAB 数据图 | [matlab-figures](references/matlab-figures.md)、`assets/matlab/` | 人工 | 人工 |
| 论文报告 PPT 结构：页序、页型、术语首现与内容规则 | [paper-report-ppt](references/paper-report-ppt.md) | `<kf-proposal>/references/paper-report-deck.md`、`deck_gate.py` | 已建 |
| 文档管理：Obsidian、Zotero、读写权限、读取分层 | [doc-management](references/doc-management.md) | `<kf-resources>/scripts/config/notes.py`、`<kf-service>/scripts/docs/zotero.py` | 已建 |
| 检查入口 | — | `scripts/check_text.py --mode all\|consistency\|readability\|ui\|tex` | 已建 |

## 能力分层

| 层 | 内容 | 何时加载 |
| --- | --- | --- |
| **常驻** | 本文件（能力清单、边界） | 每次会话 |
| **选择性** | `references/` 各册，按能力取一册 | 对应任务出现时 |
| **交付前一次** | `scripts/` 自检（文字、几何、符号、间距） | 产物定稿前 |

## 阶段路由

| 触发 | 先读 | 工具 |
| --- | --- | --- |
| 定语体、判断情景是否匹配、写论文 / 汇报稿 / PPT / 报告 / 申报材料 | [writing](references/writing.md)「语言风格与情景匹配」 | `check_text.py` |
| 学术语体：论文撰写、改稿、投稿审阅 | [writing](references/writing.md)「语言风格与情景匹配」、[english-writing](references/english-writing.md) | `academic-writing-skills` 的 `paper-writing-studio` / `latex-paper-en` / `paper-audit`（按需调一个）；写完跑 `check_text.py` |
| 专有名词、概念、禁用别名、禁止自造词 | [writing](references/writing.md)「严谨性」 | `check_text.py --mode consistency` |
| 术语、公式、概念、方法首现解释；论文原文英文对照；领域通用概念分解 | [writing](references/writing.md)「术语、公式、概念与方法的首现解释」、[paper-report-ppt](references/paper-report-ppt.md) | 人工逐节/逐页核对；术语登记项目术语表 |
| 观众看不懂、逻辑跳步、概念未解释、目标与问题不对应 | [writing](references/writing.md)「文本服务对象：读者路径与逻辑检查」 | 按读者顺序通读并逐条核对 |
| 文本一致性：README / 开发文档 / Obsidian / 清单同一说法 | [writing](references/writing.md)「文本一致性」 | `check_text.py --mode consistency` |
| 去 AI 味、humanizer、用户说「注意文本规范」 | [writing](references/writing.md)「去 AI 味」 | `check_text.py --mode consistency --warnings` |
| 统一导出、逐条判断、回填 | [writing](references/writing.md)「统一导出、逐条判断、回填」 | `<kf-proposal>/scripts/ui_text_check.py` |
| 论文格式：Word 排版、LaTeX、tex 源码注释 | [writing](references/writing.md)「论文格式」 | `format_docx.py`、`check_tex_source.py` |
| 英文文字、LaTeX 源文本的 AI 味与学术语体 | [english-writing](references/english-writing.md) | `check_english.py` |
| 画框架图 / 路线图 / 计划矩阵、配图版式与令牌 | figure-types、figure、figure-engine、design-tokens、style-tokens | 检查脚本见能力清单 |
| 图表可读性、线号、颜色、图例、比例、指标表述 | chart-norms、indicator-wording | 人工 |
| 写论文报告 PPT、答辩 PPT 结构、论文汇报页序 | [paper-report-ppt](references/paper-report-ppt.md) | `<kf-proposal>/references/paper-report-deck.md`、`deck_gate.py` |
| 文档位置、Obsidian、Zotero、权限、读取分层 | [doc-management](references/doc-management.md) | `notes.py`、`zotero.py` |
| 文字、几何、符号、间距的收尾检查 | — | `scripts/check_text.py --mode ...` |

## 边界

- 文档位置、仓库归属、配置与密钥：`kf-resources-management`。
- 产物生成与交付：页片、文字质量、界面规范在 `kf-proposal-exports`。
- 开发流程、测试、发布：`kf-personal-development`。

## 参考

条文都在 `references/`，判据以本 skill 为准；两份写法冲突时改这里，再改引用它的脚本与测试（`tests/` 记录脚本覆盖映射）。
