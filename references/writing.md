# 写作规范（执行判据）

> 文字与格式规范不在本文件重复，按调用链继承：`sk 04 note` → `fundamental note-基础笔记表` → `data note`，笔记类再走 `note note`。会话开始跑 `python scripts/config/notes.py check`，按列出的必读笔记读。
>
> 本册与 `kf-proposal-exports` 的 `text-quality.md` 管**所有写出来的文字**，不按场景另立清单；写之前先按那份文件的「写作前」三步定读者、骨架与句式，写完跑同一条文本闸门。（check_all.py）

> **文字规范的唯一来源是本文件。** `kf-proposal-exports` 的 `text-quality.md` 只保留检查脚本的判据与示例，不再定义规范；两处说法不一致时以本文件为准。
>
> 规范原文的位置：

| 内容 | 在哪 |
| --- | --- |
| 写法、排版、字体的定义 | `fundamental note`「格式」 |
| 论文格式 | Word 见 `office word`（由 `data note`「格式规范」指向）；LaTeX 见 `academic-writing-skill` 的 `latex-paper-en` / `latex-thesis-zh` |
| 语体与用词 | `data note`「语言风格规范」；学术语体的细则在 `project note-产出-论文-语言风格` |
| 笔记写法 | `note note` |
| 文件与数据管理 | `data note` |

## 语言风格与情景匹配

先定情景，再定语体：情景决定用词与句式的松紧，不因作者习惯降级为口语。

| 情景 | 语体 | 例子 |
| --- | --- | --- |
| 论文 / 报告 / 申报书 / 技术方案 / 答辩材料 | **正式书面语（默认）** | 「将仓库打包为单个文件」不是「把仓库打成包」 |
| PPT 页片 | 结论式书面语，短句，一页一个结论 | 标题写结论，不写话题 |
| 口播稿 | 口语，但要说清楚 | 可以「我们先看…」，不能含糊 |
| README / 帮助 | 面向用户的规范书面语，说明操作与结果 | 「传输」不是「搬来搬去」；「丢失」不是「弄丢」 |
| 用户交互（通知 / 设置 / 报错） | 简短明确，一句状态或一句操作 | 仍禁口语、黑话、比喻 |
| 开发文档 / 注释 | 规范技术书面语 | 见「开发文字」一节 |
| 项目笔记 / 工作笔记 | 按操作组织的结论式清单，一条一个操作 | 「导出：完整副本为整库快照」不是「两种包：快照与差量」 |

学术语体（论文、调研报告、项目总结、评估报告）：论点先行，材料可核，引文标出处；结论写成可检验的判断。英文论文的撰写与审阅调用 `academic-writing-skills`：从零写用 `paper-writing-studio`，改稿与格式用 `latex-paper-en`，投稿审阅用 `paper-audit`，中文论文用 `latex-thesis-zh`；写完跑本 skill 的 `check_english.py`（英文与 tex）或 `text_consistency`（中文）。英文文字检查的判据与工具分工见 [english-writing](english-writing.md)。

AI 痕迹按语体分层：同一句式在不同语体里合法性不同。**technical**（技术文档、README、帮助、界面、注释）一律删填充句；**academic**（论文、研究报告）可保留「综上所述」「值得注意的是」「在一定程度上」这类结构，仍要改假对比、无来源权威与模板收尾；**official**（公文、申报书）可保留固定表述，仍禁空泛评价堆叠；**marketing** 仍禁事实错误与无依据比较。检查器默认按 technical 判断，用 `--register` 切换；词表在 `<kf-proposal>/assets/text/banned.json` 的 `register_profiles`。

### 定语体

写之前答三个问题：读者是谁；读完要做什么（照着做、作判断、被说服）；有没有官方格式。答完在科技、学术、政论三类里选一类，拿不准按学术语体写。

| 语体 | 用来写 | 语言特征 | 错写成这样 |
| --- | --- | --- | --- |
| 科技语体（说明性） | README、技术方案、使用说明、接口文档、注释、日志、任务书与大纲、skill 文档 | 客观、准确、步骤化；一条一个动作或一个结论；不夹立场与评价 | 写成议论文：通篇评价，读者照不到步骤 |
| 学术语体（默认） | 论文、调研报告、项目总结、评估报告 | 论点先行，材料可核，引文标出处；结论写成可检验的判断 | 写成技术文档：「本节回答什么」「缺口在这里」进了正文 |（人工：按 Word 排版检查单核对）
| 政论语体 | 申报书、答辩材料、评论、政策分析 | 立场与判断明确，一层一层推；说明部分仍按科技语体写 | 写成说明文：只罗列做了什么，读完不知道主张什么 |

三条错配的改法：技术文档口吻进了报告，把「本节回答什么」改成论点句起段；评价词进了技术文档，改成条件与数值；材料堆在论证里，每段先给判断再给材料。（人工：按 Word 排版检查单核对）

### 落笔

1. 一段一个意思，段首或段末点明与主题的关系。
2. 主语、谓语、宾语齐全，先说对象再说动作；不写只有对象和否定的压缩句。（scripts/readability_check.py）
3. 用词按项目术语表，同一概念只留一种叫法；动词用常见搭配。
4. 引用按所在文档的规范：论文与报告用上标编号加参考文献，笔记用文件内链接。
5. 直接描述内容：写清谁、在什么条件下、做什么、结果是什么。拟人、比喻、设问、虚假对比与否定祈使句都不承担说明；否定祈使句只用于必须列出的禁止事项，并写出对象与该禁止事项要排除的后果。（`别把临时文件留下` 写成 `临时文件用完即删`）（scripts/text_consistency.py）
6. 任务书、要求文档与投稿材料清单：条目写成对象、条件与判据，不写「照抄」「别改」「谁负责」这类口令式短句；表格单元格用名词短语，括号里不放提醒；小节标题写成名词短语。（`## 稿件信息（照抄，不改）` 写成 `## 稿件信息`，正文写 `下列信息以稿件为准`）（人工：任务书检查）

## 文字格式

### 论文格式

论文版式按交付格式分两套，成稿前都要过编译与页数：

| 格式 | 规范 | 入口 |
| --- | --- | --- |
| Word | 设置项原文在 `office word`「论文格式」（由 `data note`「格式规范」指向）；本 skill 只留交付判据与实现映射，见「Word 排版」 | `<kf-service>/scripts/docs/format_docx.py` |
| LaTeX | 版式与格式修订调 `academic-writing-skill`：英文 `latex-paper-en`、中文 `latex-thesis-zh`；期刊模板与页数按项目 `docs/requirement_docs/` 的要求 | 对应子 skill 的 `SKILL.md` |

判据：编译日志无 `!`、无未定义引用；页数不超过目标期刊或学校模板；图表字号与正文一致。

源码注释：`.tex` 只留模板自带注释，不给 agent 写提醒；核对 `python <kf-proposal>/scripts/check_tex_source.py 论文.tex`。

### Word 排版

Word 交付的设置项原文在 `office word`「论文格式」：标题三档与大纲级别、正文、引文编号、参考文献、三线表、页面与分节、目录域。本 skill 只留交付判据与实现映射；任务书另有规定的按任务书改数，版式结构不变。

交付前逐项核对：标题用 Heading 1–3 且设大纲级别；正文与参考文献的字号、行距；引文编号上标；参考文献按正文出现顺序；表格为三线表、无竖线；页码分节与目录域可刷新。设置值不在本节复述，按 `office word` 核对。

| 事项 | 由谁做 |
| --- | --- |
| 正文、标题字号字体、页面 | `md_to_docx.py`（`--font`、`--size`、`--spacing`、`--paper`）；标题写入 Heading 1 至 3 |
| 标题层级、正文行距、引文上标、参考文献 | `format_docx.py`（`--h1-pattern`、`--body-size`、`--body-spacing`、`--ref-size`、`--ref-spacing`、`--paper`） |
| 样式定义与大纲级别、三线表、表题、页码分节、目录域 | 由项目脚本完成，参考课程报告项目的 `src/build_report_docx.py`；通用前先看是否值得提到本 skill |（人工：按 Word 排版检查单核对）

排版命令：`python scripts/docs/format_docx.py 报告.docx --h1-pattern "^第.节|^参考文献$" --ref-size 10.5 --ref-spacing 1.25`。命令按上表设置标题、正文、上标引文与参考文献；表格边框、目录域与分节页码不在它范围内。

### 文件归属

新增文件先定归属再写：判断不了就用 `data note` 的单一功能规范，一份文件只回答一个问题，产物按功能拆分。项目内位置（`src/` 代码、`docs/` 文档、`outputs/` 产出、`inputs/` 输入、`data/` 数据、`dev/` 草稿）由项目的 `AGENTS.md` 规定。（check_layout.py）

## 文字规范总表

### 适用范围

一切写出来的文字：产物（报告、PPT、图表里的文字）、README、开发文档（含 AGENTS 与项目文档）、项目任务书与要求文档、投稿材料清单、Obsidian 笔记、测试文字、项目清单与 skill 清单。测试可以写得更细，细则放在对应测试条目下缩进。

### 严谨性

1. 专有名词与概念先调研，按项目术语表与领域通用说法写，不自造词。（scripts/text_consistency.py）
2. 判断写成可核对的结论：给条件、范围、来源与结果；不写无来源的权威背书。
3. 动词与宾语按常见搭配；不把两个流行词拼成新搭配（如 `立一套规则` 应写 `制定一套规则`）。

### 文本一致性

1. 同一概念只用一个叫法；改内容时同步改 README、开发文档、Obsidian 文档与测试文字。
2. 文档结构统一参照项目的 Obsidian 单独文档：问题、范围、做法、验证、遗留。
3. 检查覆盖产物、README、开发文档、笔记、测试、项目清单与 skill 清单；发现不一致先改源头，再改引用。（check_all.py）

### 去 AI 味

面向用户与 kf 的文字按 `humanizer-zh` 检查：删起跑式铺垫、空泛过渡、假对比、意义拔高、模板收尾、祈使式否定；保留事实、限定、来源与作者判断。语体不同，填充句的合法性不同：科技语体一律删；学术与政论语体可按规范保留常见结构。官话、套话、AI 填充句按语体分层检查，具体配置见 `kf-proposal-exports/assets/text/banned.json` 的 `register_profiles`。（check_all.py）

### 统一导出、逐条判断、回填

界面与用户可见文字不允许边查边改：

```bash
python <kf-proposal>/scripts/ui_text_check.py --root <项目> --export dev/ui-copy-review.tsv
# 逐条填 approved / rejected / unchanged；approved 的 replacement 必填
python <kf-proposal>/scripts/ui_text_check.py --root <项目> --review dev/ui-copy-review.tsv
python <kf-proposal>/scripts/ui_text_check.py --root <项目> --apply dev/ui-copy-review.tsv
```

有 `pending` 时 `--apply` 拒绝回填；行号或原文对不上时跳过并报错。回填后跑 `ui_text_check`、`text_consistency`、`readability_check` 与截图。检查脚本在 `kf-proposal-exports`，规范与语体判断在本文件。

### 界面文字

界面结构、状态、按钮与空态见 `kf-proposal-exports/references/interface.md`；语体与用词按本文件。界面默认用科技语体，称呼统一为「本电脑 / 其他电脑 / 你」，不写「本机 / 对方 / 我这边」。
