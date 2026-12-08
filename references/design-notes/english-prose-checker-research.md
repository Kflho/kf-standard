# 英文文本检查器前期调研（去 AI 味 / 散文 lint / IEEE 语体 / LaTeX 工具）

> 目的：为「中文技术写作规范仓库」新增的英文 LaTeX 文本检查器定规则、定边界、定依赖。
> 只给规则与出处，不含实现代码。
> 调研方式：web_search / web_fetch 实抓；Wikipedia 主站本机 DNS 被拦（`en.wikipedia.org` 解析到非公网地址），
> 正文改由 Wikimedia REST API（`api.wikimedia.org`）读取，详见文末「取证说明」。

严重级别沿用 Vale 三档：**error**（投稿硬伤，必须改）/ **warning**（语体不合）/ **suggestion**（风格建议）。

---

## 一、英文「去 AI 味」的成熟清单与词表

### 结论

1. Wikipedia 的 [Wikipedia:Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) 是 WikiProject AI Cleanup 维护的 **advice page（指导页，不是方针）**，开篇即声明清单是 **descriptive 而非 prescriptive**，并明确反对「只把表面痕迹改掉」——原话大意：把这些 sign 当成要修的问题本身，只会让检测更难。
2. 该页把可判定模式按大类组织（Content / Language and tone / Style 等；本机只取到 Content 段全文，其余段见文末说明），并在每小节顶部给出 `Words to watch` 词表，例如 significance/legacy 类的 *stands/serves as*、*is a testament/reminder*、*a crucial/pivotal/vital/key role/moment*、*underscores/highlights its importance*、*reflects broader*、*setting the stage for*、*evolving landscape*、*indelible mark*（[同页](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)）。
3. 维基百科条目 [Signs of AI writing](https://api.wikimedia.org/core/v1/wikipedia/en/page/Signs_of_AI_writing/html)（对该指导页的百科化摘要）确认清单核心是 **undue emphasis on symbolism and importance**、**rule of three（三段式排比）**、**negative parallelism**，并指出 em dash 属较早暴露、模型随后少用的「表层」痕迹。
4. 社区已把这份清单落成机器可跑的规则包：[tbhb/vale-ai-tells](https://github.com/tbhb/vale-ai-tells)（Vale 包名 `ai-tells`，**134 条规则**，v1.37.0 / 2026-09-15，152 star、393.6K downloads），规则名本身就是检查项，如 `EmDashUsage`、`SemicolonUsage`、`DoubleHyphen`、`HedgingPhrases`、`FillerPhrases`、`FormalTransitions`、`OverusedVocabulary`、`ContrastiveFormulas`、`ParallelStaccato`、`StackedAnaphora`、`MarketingHeadings`、`OpeningCliches`、`ConclusionMarkers`（[包页面](https://vale.sh/explorer/ai-tells)）。
5. Vale 官方 [AI Writing Detector](https://vale.sh/tools/ai-detector) 用同一套 pattern 给出**可量化的密度分档**：<5 处/千词为 light，5–15 为 noticeable，>15 为 heavy；同时强调它只能描述"读起来像不像机器写的"，不能判定作者身份——这为「密度类规则」提供了现成阈值。
6. 学术语料上的经验证据：Kobak 等（[arXiv:2406.07016](https://arxiv.org/abs/2406.07016)，Science Advances 2025）用 **excess vocabulary** 分析 1500 万篇 PubMed 摘要，估计 2024 年至少 **13.5%** 摘要经 LLM 处理——说明"风格词频"是可统计、可设阈值的指标。
7. 反面提醒：同页 Caveats 引 2025 年研究称人对 LLM 文本的识别率接近随机，因此检查器只能做"写作卫生"，不能做"作者判定"（[同页](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)）。

### 可落成规则

| 规则名 | 触发模式（建议） | 级别 | 依据 |
| --- | --- | --- | --- |
| `ai-vocab` | `\b(delve|delving|tapestry|testament|pivotal|crucial|robust|seamless|comprehensive|intricate|underscore)\b`（按学科白名单放行） | warning | [ai-tells OverusedVocabulary](https://vale.sh/explorer/ai-tells) |
| `ai-hedge-throatclear` | `it is worth noting that` / `it's worth noting` / `it should be noted that` / `needless to say` / `importantly,` | warning | [ai-tells HedgingPhrases / FillerPhrases](https://vale.sh/explorer/ai-tells) |
| `ai-negative-parallelism` | `not only .{0,80} but also` / `not just .{0,60}, it'?s` / `not X but Y` 句式 | warning | [百科条目：negative parallelism](https://api.wikimedia.org/core/v1/wikipedia/en/page/Signs_of_AI_writing/html) |
| `ai-rule-of-three` | 同句三个并列形容词/名词短语（`A, B, and C` 且无实质递进），或连续三句同构短句 | suggestion | [同条目 rule of three](https://api.wikimedia.org/core/v1/wikipedia/en/page/Signs_of_AI_writing/html) |
| `ai-emdash` | 源码中出现 `---`（LaTeX em dash）且**同段 ≥2 次**或全篇 >3 次/千词 | warning | [ai-tells EmDashUsage](https://vale.sh/explorer/ai-tells)、[密度分档](https://vale.sh/tools/ai-detector) |
| `ai-curly-quote` | 源码出现 U+2018/2019/201C/201D（LaTeX 应写 ` ``...'' `） | error | [proselint `typography.symbols.curly_quotes`](https://pypi.org/pypi/proselint/json)、[chktex 引号检查](https://www.nongnu.org/chktex/) |
| `ai-transition-flood` | `Moreover`/`Furthermore`/`Additionally`/`Notably` 合计 >6 次/千词 | warning | [ai-tells FormalTransitions](https://vale.sh/explorer/ai-tells)、[ai-tells 词频阈值](https://vale.sh/explorer/ai-tells) |
| `ai-vague-authority` | `experts (say|believe)` / `studies (show|suggest)` / `research suggests` / `it is widely (known|believed)` 且同句无 `\cite` | warning | [Wikipedia 页 over-attribution 小节](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)、[proselint `weasel_words`](https://pypi.org/pypi/proselint/json) |
| `ai-puffery` | `plays a (crucial|pivotal|key) role` / `is a testament to` / `reflects broader` / `setting the stage for` / `evolving landscape` | suggestion | [Wikipedia `Words to watch`](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) |
| `ai-density-gate` | 全篇命中数/千词 >15 → heavy | error | [Vale AI Detector 分档](https://vale.sh/tools/ai-detector) |

> 注意：第 5、7 条说明这类规则的正当性是「读感/写作卫生」而非「造假指控」，报告与规则文案都应避免"AI 生成"这类判定式措辞。

---

## 二、英文散文 lint 工具（prose linter）的成熟做法

### 结论

1. **Vale 已原生支持 LaTeX**：自 v3.29.0 起支持 `.tex/.ltx/.latex`，无需编译；默认忽略 preamble、数学（`$..$`、`equation/align`）、verbatim（`\verb/\texttt/\url/lstlisting/minted`）、`\cite/\ref/\label` 的参数、`tikzpicture` 与 `thebibliography`、`%` 注释；`\section` 映射为 `heading` scope、`\emph/\textit` 为 `emphasis`、`\caption` 为 caption，并支持 `class.abstract` 之类环境 scope 定点检查（[docs.vale.sh/formats/latex](https://docs.vale.sh/formats/latex)）。
2. 因此 **不需要先 detex 再跑 Vale**；Vale 会按印刷效果还原文本（`~`→空格、`` `` ``→"、`--`/`---`→破折号），并能把告警位置映射回源文件（[同上](https://docs.vale.sh/formats/latex)）。
3. Vale 规则语言是 **YAML**：`extends` 选检查类型，可选 `existence`、`substitution`、`occurrence`、`repetition`、`consistency`、`conditional`、`capitalization`、`metric`、`readability`、`spelling`、`sequence`、`script`；`level` 取 error/warning/suggestion；`scope` 可到 `sentence`/`heading`/`class.abstract`（[Checks 索引](https://docs.vale.sh/llms.txt)、[Scopes](https://docs.vale.sh/topics/scopes)）。
4. 配置层用 `.vale.ini`：`Packages` + `BasedOnStyles` + `MinAlertLevel` + `StylesPath`，`vale sync` 拉取包；`% vale off/on` 可在 .tex 内局部关闭（[docs.vale.sh/formats/latex](https://docs.vale.sh/formats/latex)、[keys 索引](https://docs.vale.sh/llms.txt)）。
5. 官方风格包维护活跃：[Google](https://vale.sh/explorer/google)（v0.7.2，2026-11-12，36 条规则）与 [Microsoft](https://vale.sh/explorer/microsoft)（v0.15.2，2026-11-12，47 条规则），仓库在 `vale-cli/Google`、`vale-cli/Microsoft`；两者都含 `Acronyms`（缩写未定义）、`Passive`（被动语态）、`Units`（数字与单位间空格）、`SentenceLength`、`Exclamation`、`We`/`FirstPerson` 等可直接复用的检查。
6. **proselint** 仍是活项目：[PyPI 0.16.0，2025-11-14](https://pypi.org/pypi/proselint/json)，约 80 个 check id，与英文写作强相关的有 `hedging`、`weasel_words`、`cliches.*`、`lexical_illusions`、`misc.metadiscourse`、`misc.narcissism`、`uncomparables`、`archaism`、`typography.symbols.curly_quotes`、`industrial_language.corporate_speak`；它只吃纯文本/Markdown，**不解析 LaTeX**。
7. **write-good** 已基本停更：[npm 1.0.8，2021-02-16](https://registry.npmjs.org/write-good/latest)，能力由依赖词表构成——passive-voice、weasel-words、adverb-where、no-cliches、too-wordy、e-prime；同样只吃纯文本，且对 LaTeX 会误报 markup。
8. **textlint** 走插件化：`textlint-plugin-latex2e`（[npm 1.2.1](https://registry.npmjs.org/textlint-plugin-latex2e/latest)，2023-05）用 `latex-utensils` 把 .tex 解析成 AST，之后可挂任意 textlint 规则（npm 生态），是「原生吃 .tex 的 JS 方案」（[GitHub](https://github.com/textlint/textlint-plugin-latex2e)）。
9. **LanguageTool 没有内建 LaTeX 过滤**：官方 wiki 明确说 TeX 标记不适合简单剥离（需真解析器），推荐 TeXtidote、Tex2txt、detex/opendetex、tex4ht 等外部方案（[LanguageTool wiki（归档页）](https://languagetool.wikidot.com/checking-la-tex-with-languagetool)）；TeXtidote 用 LT 库做拼写+语法，并把位置精确映射回 .tex（[textidote](https://sylvainhalle.github.io/textidote/)）。
10. CI 集成是 Vale 的成熟用法：官方文档有 pre-commit、LSP、AI review 等集成页，`--output=JSON` 便于接 CI（[Integrations](https://docs.vale.sh/llms.txt)）。

### 可落成规则

| 规则名 | 触发模式 | 级别 | 依据 |
| --- | --- | --- | --- |
| `unit-space` | `\d+\s*(ms|s|Hz|MHz|GHz|dB|bit|byte|KB|MB|GB|W|mW|V|mV|A|mA|Ω|°C|%|×)` 且数字与单位间不是 `~` | warning | [Google.Units](https://vale.sh/explorer/google) |
| `acronym-undefined` | 全大写/混合大小写缩写首次出现处上下文 20 词内无 `(XXX)` 展开 | error | [Microsoft.Acronyms](https://vale.sh/explorer/microsoft) |
| `contraction` | `\b(don't|can't|won't|isn't|aren't|doesn't|didn't|it's|that's|we're|I'm)\b` | error | [Google.Contractions（注意其为「鼓励使用」，学术场景需反向配置）](https://vale.sh/explorer/google) |
| `second-person` | `\b(you|your|yours)\b`（引文/URL 除外） | error | [Google 的 person 规则口径](https://vale.sh/explorer/google) |
| `passive-ratio` | 每段被动句占比 >40% 报警（阈值而非禁止） | warning | [Microsoft.Passive](https://vale.sh/explorer/microsoft) |
| `sentence-length` | 单词数 >30 warning、>45 error；同时给出全篇句长方差 | warning | [Microsoft.SentenceLength（<30 词）](https://vale.sh/explorer/microsoft) |
| `oxford-comma` | 三列以上列举缺逗号 | suggestion | [Google.OxfordComma](https://vale.sh/explorer/google) |
| `semicolon-spam` | 单段 ≥2 个分号 | suggestion | [ai-tells SemicolonUsage](https://vale.sh/explorer/ai-tells) |
| `latin-abbrev` | `e\.g\.`/`i\.e\.`/`etc\.` 在正文（非引用/表注） | suggestion | [Google.Latin](https://vale.sh/explorer/google) |

> 关键取舍：Google/Microsoft 包是**产品文档**口径（鼓励缩写、允许 you），学术论文口径相反。做法是把它们的**实现**当模板，把**开关**按 register 反转，而不是整套 `BasedOnStyles = Google`。

---

## 三、IEEE transactions 类论文的语体规范与可检查条目

### 结论

1. IEEE Author Center 对摘要给了硬指标：**单段、≤250 词、自包含（不含缩写、脚注、参考文献、数学式）**、含 3–5 个关键词；标题应避免 `new`/`novel`；结论「不要夸大发现」，参考文献「不要灌水」（[Structure Your Article](https://journals.ieeeauthorcenter.ieee.org/create-your-ieee-journal-article/create-the-text-of-your-article/structure-your-article/)）。
2. IEEE Editorial Style Manual 覆盖 **Punctuation / Capitalization / Abbreviations / Section headings / Numbers, equations / Footnotes / Biographies**；拼写以 Merriam-Webster 为准，ESM 未覆盖处退到 Chicago Manual of Style（[IEEE Editorial Style Manual 页](https://journals.ieeeauthorcenter.ieee.org/create-your-ieee-journal-article/create-the-text-of-your-article/ieee-editorial-style-manual/)）。
3. 分会把 ESM 落成更硬的条目，例如 TVLSI 要求：IEEE 双栏模板、摘要 **100–250 词**、单段、不含缩写/脚注/引用/displayed equation、≥5 keywords、参考文献用方括号数字 `[12]`（[TVLSI Style for Submission](https://tvlsi.ieee.org/submission-style/)）。
4. Manchester Academic Phrasebank 的组织方式正好适合做「功能句式」规则：两套分类——按章节（Introducing work / Referring to sources / Describing methods / Reporting results / Discussing findings / Writing conclusions）与按修辞功能（Being cautious / Being critical / Classifying and listing / Defining terms / Comparing and contrasting / Explaining causality / Giving examples / Signalling transition）（[Phrasebank](https://www.phrasebank.manchester.ac.uk/)）。
5. 「第一人称/被动语态」不能一刀切：Google/Microsoft 风格包都有 `We`/`FirstPerson` 且倾向**回避**第一人称复数，而 IEEE 论文正文普遍使用 "we"，说明这类规则必须按 register 配置（[Google.We](https://vale.sh/explorer/google)、[Microsoft.We](https://vale.sh/explorer/microsoft)）。
6. 数字与单位、百分号、日期、范围符号都有现成的机器可判定实现可抄（`Microsoft.Units`、`Microsoft.Percentages`、`Google.Units`、`Microsoft.RangeTime`），但它们面向产品文档，方向需按 IEEE/物理量习惯调整（[Microsoft 规则表](https://vale.sh/explorer/microsoft)）。

### 可落成规则

| 规则名 | 触发模式 | 级别 | 依据 |
| --- | --- | --- | --- |
| `abstract-length` | `abstract` 环境词数 ∉ [100, 250] | error | [TVLSI](https://tvlsi.ieee.org/submission-style/)、[IEEE Author Center](https://journals.ieeeauthorcenter.ieee.org/create-your-ieee-journal-article/create-the-text-of-your-article/structure-your-article/) |
| `abstract-selfcontained` | abstract 内出现 `\cite`/`\ref`/`\begin{equation}`/未展开缩写 | error | [同上](https://journals.ieeeauthorcenter.ieee.org/create-your-ieee-journal-article/create-the-text-of-your-article/structure-your-article/) |
| `title-novelty-word` | 标题含 `new|novel|state-of-the-art` | suggestion | [同上](https://journals.ieeeauthorcenter.ieee.org/create-your-ieee-journal-article/create-the-text-of-your-article/structure-your-article/) |
| `acronym-first-use` | 缩写首次出现未展开；或展开后又重复展开 | error / warning | [Microsoft.Acronyms](https://vale.sh/explorer/microsoft) |
| `contraction-banned` | 见 §2 `contraction` | error | [Google.Contractions 反向](https://vale.sh/explorer/google) |
| `second-person-banned` | `you/your` | error | [Google 口径](https://vale.sh/explorer/google) |
| `exclamation` | `!`（公式 `!` 阶乘除外） | error | [Google.Exclamation](https://vale.sh/explorer/google)、[Microsoft.ExclamationPoints](https://vale.sh/explorer/microsoft) |
| `rhetorical-question` | 正文（非引号、非 `\footnote`）出现 `?` 且句长 <12 词 | warning | [Microsoft.QuestionMarks](https://vale.sh/explorer/microsoft) |
| `para-open-repeat` | 相邻段落首 2–3 词相同或首句模板相同 | warning | [proselint `lexical_illusions`](https://pypi.org/pypi/proselint/json)（扩展为段落级） |
| `hardcoded-ref` | 正文出现 `Table \d`、`Fig(ure)?\.? \d`、`Section \d`、`Eq\. \(\d\)` 字面数字而未用 `\ref` | error | [chktex「引用前应留 ~」同类卫生](https://www.nongnu.org/chktex/)、IEEE 模板要求自动编号 |
| `etal-usage` | `et al` 缺句点；正文 `et al.` 后接动词单复数错误 | warning | [IEEE ESM（Abbreviations）](https://journals.ieeeauthorcenter.ieee.org/create-your-ieee-journal-article/create-the-text-of-your-article/ieee-editorial-style-manual/) |
| `unit-space` / `unit-nonbreak` | 见 §2；另检查 `%` 与 `°` 是否**不**加空格 | warning | [Microsoft.Units / Percentages](https://vale.sh/explorer/microsoft) |
| `numbering-consistency` | 图表编号体系与模板不一致（IEEE 惯例：图 `Fig. 1` 阿拉伯、表 `TABLE I` 罗马；正文大小写/缩写需统一） | warning | [IEEE ESM（Section headings / Numbers）](https://journals.ieeeauthorcenter.ieee.org/create-your-ieee-journal-article/create-the-text-of-your-article/ieee-editorial-style-manual/) ——**落地前须按目标期刊模板人工确认一次**（本机无法读 PDF，见文末说明） |
| `unverified-claim` | `significantly|substantially|dramatically` 后无数值/统计量 | warning | [IEEE「不要夸大」](https://journals.ieeeauthorcenter.ieee.org/create-your-ieee-journal-article/create-the-text-of-your-article/structure-your-article/) |

---

## 四、现成的英文 LaTeX 文本检查工具

### 结论

1. **chktex**（[1.7.10，2026-02-26](https://www.nongnu.org/chktex/)）自称 "LaTeX semantic checker"，40+ 警告：命令后空格、引用前应用 `~`、省略号选型（`\dots/\cdots/\ldots`）、缩写后空格、句末空格、**引号类型与方向**、括号/环境配对、`x` 与 `$\times$` 误用、连续空格、`\label` 前空格、脚注前空格等——属**排版与 TeX 卫生**层，不做散文风格判断。
2. **lacheck** 是 TeX Live 维护的「常见 LaTeX 错误」检查器（[CTAN: lacheck](https://ctan.org/pkg/lacheck)，原作者标注 inactive），定位同样在 LaTeX 语法/卫生，不判文风。
3. 没有事实标准的 `texlint` 单一工具；社区常见的是 [TeXlinter（PyPI）](https://pypi.org/project/TeXlinter/) 与 [FalkenDev/LaTeX-Linter](https://github.com/FalkenDev/LaTeX-Linter) 这类「可配置风格规则」的轻量实现，以及上文 `textlint-plugin-latex2e`——选型时不应假设 `texlint` 是既有标准。
4. 「LaTeX 转纯文本再检查」的路线是成熟的：**latexpand** 展开 `\input/\include` 并去注释（[CTAN: latexpand](https://ctan.org/pkg/latexpand)、[GitLab: latexpand](https://gitlab.com/latexpand/latexpand)）；**detex** 去命令保留正文（[CTAN: detex](https://ctan.org/pkg/detex)，opendetex 维护版更稳）；**pandoc** 可 `tex → markdown/plain` 便于喂给任意文本 linter（[pandoc.org](https://pandoc.org/)）。
5. **TeXtidote** 是这条路线里最完整的工程实现：直接读 .tex、剥离标记后送 LanguageTool，再把告警位置映射回源文件，并附带一些结构检查（图是否在正文被引用等），支持十余种语言（[textidote](https://sylvainhalle.github.io/textidote/)）。
6. 结论：**文字层**用 Vale（原生 .tex，v3.29+）最省事；需要 LanguageTool 的语言学规则时走 TeXtidote/detex；**排版层**交给 chktex/lacheck；**结构完整性**（`\label`↔`\ref`、图表是否被引、编号是否硬编码）只能自研，现成工具都不覆盖。

### 可落成规则

| 规则名 | 触发模式 | 级别 | 依据 |
| --- | --- | --- | --- |
| `duplicate-space` | 源码正文连续两个空格 | suggestion | [chktex](https://www.nongnu.org/chktex/) |
| `ref-tilde` | `Table~\ref`/`Fig.~\ref`/`Section~\ref` 缺失 `~` | warning | [chktex「引用前应用 ~」](https://www.nongnu.org/chktex/) |
| `quote-direction` | 引号未成对或方向错误（` `` ` 与 `''` 不匹配） | error | [chktex 引号检查](https://www.nongnu.org/chktex/) |
| `ellipsis-consistency` | `\dots/\cdots/\ldots` 混用 | suggestion | [chktex](https://www.nongnu.org/chktex/) |
| `label-orphan` | `\label{}` 从未被 `\ref` 引用，或 `\ref` 指向不存在的 label | error | 自研（chktex 不覆盖跨文件引用图） |
| `figure-unreferenced` | 图/表未在正文出现引用 | warning | [TeXtidote 的结构检查](https://sylvainhalle.github.io/textidote/) |
| `input-not-followed` | 若自研走纯文本路线，必须先 latexpand 展开再查，否则跨文件规则失效 | —（工程约束） | [latexpand](https://ctan.org/pkg/latexpand)、[Vale: 不跟随 \input](https://docs.vale.sh/formats/latex) |

---

## 五、与 `academic-writing-skills`（deai_batch.py / latex-paper-en）的分工建议

已装的 skill 在 harness 的 skills 目录下（`academic-writing-skills/`），其中 `academic-writing-skills/latex-paper-en/scripts/` 的关键脚本与能力：

- `deai_check.py`（≈58 KB）：按 section 切分，做 **密度型打分**，阈值来自 academic-writing-skills 的 `latex-paper-en/references/deai/tone-thresholds.yaml`（per-10k-words，`significant/comprehensive/novel/robust/...`、`furthermore/moreover/notably` 各有权重），并有 `throat_clearing`、`punctuation`、`overclaim`、`tense`、`sentence_length`、`burstiness` 等类别与 section 系数。
- `deai_batch.py`（≈11.5 KB）：**批量改写**流水线，`--section/--chapter/--all-sections/--output/--report`。
- `extract_prose.py`：LaTeX/Typst → 纯文本，`--keep-structure`、`--sentences`，即「转纯文本」这一层的现成实现。
- `tex_loader.assemble`：**会跟随 `\input/\include`** 组装全文（Vale 不会，见 §2 结论 1）。
- 另有 `check_format.py`、`check_figures.py`、`check_tables.py`、`check_references.py`、`analyze_grammar.py` 等。

**建议的分工边界（按「能否一眼判对错」切开）**

1. **我们（新检查器）= 确定性闸门**：只收「单次命中即可判错、且 diff 稳定」的规则——`hardcoded-ref`、`label-orphan`、`acronym-first-use`、`contraction`、`second-person`、`unit-space`、`ai-curly-quote`、`ai-emdash`、`abstract-length`、`abstract-selfcontained`。输出为 **Vale 兼容 YAML 为第一公民**（`.tex` 原生可跑，v3.29+），非 Vale 能力（`\label`↔`\ref` 图、跨段落首句重复、图表被引率）用自研脚本补齐。理由：只有这一层适合进 CI 做「不过就红」。
2. **`deai_check.py` = 密度评分器，不进 CI 闸门**：它按 per-10k-words 阈值 + section 系数打分，天然有波动（短章节尤甚），适合交互式诊断与改稿前后对比，不适合当 blocking gate。
3. **`deai_batch.py` = 只做 fix，不做 check**：它是改写流水线（`--all-sections` 直接产出新文件），**绝不应出现在 CI 或 pre-commit 里**；正确用法是人工触发、改完再用我们的闸门复检。
4. **不要重复实现**：`extract_prose.py` 已有「转纯文本」能力；`tex_loader.assemble` 已有「展开 `\input`」能力。我们的检查器若需纯文本视图，调用它们即可，不要再写 detex 包装。
5. **词表只维护一份**：AI 词表以 `ai-tells` 的 rule id 为上游（134 条，可 `vale sync` 直接装），`tone-thresholds.yaml` 的阈值作为**数据源**导入我们的 `metric`/`occurrence` 规则，避免两套阈值打架。
6. **避免双重报警**：`deai_check.py` 已覆盖 moreover/furthermore/delve 的**频次**判断；我们的闸门只保留「单次出现即错」的项，频率类规则统一交给它，两边用不同的规则名前缀（`ai-*` vs `deai.*`）并共用同一份严重级别映射。
7. **分工的直观判据**：需要**看上下文才能决定怎么改**的（句式重排、去空话、段落弧线、标题优化）→ `deai_batch.py` / `improve_expression.py`；**字符串/结构层面可判定的**（引用、编号、缩写、单位、标点、禁词）→ 我们。

---

## 取证说明（可复现性）

- `en.wikipedia.org` 在本机被 DNS 劫持到非公网地址（`URL hostname "en.wikipedia.org" resolves to a non-public IP address`），`web_fetch` 无法直连；`Wikipedia:Signs_of_AI_writing` 正文经 Wikimedia REST 取得：`https://api.wikimedia.org/core/v1/wikipedia/en/page/Wikipedia%3ASigns_of_AI_writing/html`（返回内容庞大，只读到 Content 段；Language and tone / Style 段未逐条取证，故本文对「三段式排比 / negative parallelism / em dash」的引用改用其百科化摘要条目 `Signs_of_AI_writing`，属同一来源、同级证据）。
- `huggingface.co`、`raw.githubusercontent.com`（部分路径）、`api.allorigins.win`、`web.archive.org` 在本机不可用或超时，故 GitHub 内容优先读 `github.com` 页面与 `registry.npmjs.org` / `pypi.org` JSON 元数据（版本与发布时间即维护状态证据）。
- `web_fetch` 对 `application/pdf` 直接报 unsupported content type，故 IEEE 官方模板 PDF（`Transactions-template-and-instructions-on-how-to-create-your-article-formatted_4.pdf`）未能读取；`TABLE I` 罗马数字一条属模板惯例，规则落地前需按目标期刊 PDF 复核。
- 版本/时间均取自页面即时渲染：ai-tells v1.37.0 / 2026-09-15；Google v0.7.2、Microsoft v0.15.2 / 2026-11-12；proselint 0.16.0 / 2025-11-14；write-good 1.0.8 / 2021-02-16；textlint-plugin-latex2e 1.2.1 / 2023-05；chktex 1.7.10 / 2026-02-26。
