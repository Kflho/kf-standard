# 英文文字与 LaTeX 源文本（执行判据）

## 何时读

写或改英文论文、英文 README、英文注释；用户说「英文写作规范」「英文 AI 味」「tex 文字检查」；英文正文改完要过闸门。

## 情景与语体

论文与报告用正式书面语，学术语体：论点先行、材料可核、引文标出处、结论可检验。按 IEEE 口径：允许 We，不用 you，不写缩略形式，不用设问与感叹号，图表引用用 `\ref`。语体总表见 [writing](writing.md)「语言风格与情景匹配」。

中文 LaTeX 论文的正文检查走 `text_consistency`（`banned.json`）；本检查器只管英文规则，并兜底检查英文稿里混入的中文与全角标点。

## 检查入口

```bash
python scripts/check_english.py 论文.tex              # 只报 error，有错退出 1
python scripts/check_english.py 论文.tex --warnings   # 连 warning 一起看
python scripts/check_english.py 论文.tex --json       # 机器可读
python scripts/check_english.py 论文.tex --dump       # 只看抽取出的正文
python scripts/check_text.py --mode tex --path 论文.tex
```

规则表是 `assets/text/english.json`。error 必须清零；warning 逐条判断，读过上下文再决定改不改。

## LaTeX 抽取规则

- 只取 `\begin{document}` 之后，去 `%` 注释；
- 公式、`tabular`、算法、`verbatim`、`tikzpicture`、参考文献整段跳过；`figure` / `table` 只保留 `\caption`；
- `\cite`、`\ref`、`\label`、`\includegraphics` 的参数清空，`\IEEEPARstart`、`\mbox{-}`、`~` 还原成文字；
- 行号与源文件一致，命中位置可直接跳转；
- 不跟随 `\input` / `\include`：多文件稿先展开（academic-writing-skills 的 `tex_loader.assemble` 跟随输入，或 `latexpand`）。

## 规则表

| 组 | 规则 id | 触发 | 级别 |
| --- | --- | --- | --- |
| AI 模板词 | E01–E17 | it is worth noting、delve into、realm of、shed light on、plays a crucial role、leverage、utilize、seamless 等 | error |
| 语体 | E18–E20 | 缩略形式、第二人称 you、感叹号 | error |
| 中英混排 | E21–E22 | 英文稿里混入中文、全角标点 | error |
| LaTeX 引用 | E23 | 正文硬编码 `Table 3` / `Fig. 2` / `Section 4`，未用 `\ref` | error |
| LaTeX 字符 | E24、W15 | 源码出现弯引号、直引号 | error / warning |
| 模板开头结尾 | W01–W04 | in order to、more than just、in conclusion、this paper aims to | warning |
| 营销腔与 AI 高频词 | W05–W08 | cutting-edge、myriad、holistic、showcase | warning |
| 问句与第一人称 | W09–W10 | 设问、I / my / me | warning |
| 口语与收尾 | W11–W13 | stuff、kind of、etc.、et al 缺句点 | warning |
| 数字与符号 | W14、W17 | percent 写成单词、`---` 破折号 | warning |
| 对仗句式 | W16 | not only … but also | warning |
| 频次阈值 | O01–O12 | moreover / furthermore / additionally / overall, / notably / novel 等超出上限 | warning |
| 结构 | S01–S02 | 单句超过 45 词、连续 3 段同一开头 | warning |

规则全文与阈值在 `assets/text/english.json`；新增规则时同时补正例与反例到 `tests/test_check_english.py`。

## 与外部工具的分工

| 工具 | 管什么 | 是否进闸门 |
| --- | --- | --- |
| 本检查器 | 单次命中即可判定的项：禁词、语体、`\ref`、弯引号、中英混排、频次上限 | 是 |
| academic-writing-skills 的 `deai_check.py` | per-10k 词密度评分（`tone-thresholds.yaml`），看改稿前后的趋势 | 否：密度随章节长度波动，不做阻断 |
| academic-writing-skills 的 `deai_batch.py` | 批量改写句式与空话 | 否：只做 fix |
| Vale（v3.29+ 原生支持 LaTeX） | 交叉检查；`ai-tells` 包 134 条规则可对照词表 | 可选 |
| chktex / lacheck | 排版卫生：引号方向、引用前 `~`、省略号、缩写空格 | 可选 |
| 人工 | 句式、段落弧线、论证结构、能否读懂 | 必须 |

Google 与 Microsoft 的 Vale 风格包是产品文档口径（允许 you、鼓励缩写、回避 We），学术稿只能借鉴规则实现，不能整套套用。

## 不做什么

- 不判作者身份、不判是否 AI 生成：人对 LLM 文本的识别接近随机，规则只做写作卫生；
- 不替代人工润色：规则只负责「单看一句就能判」的项；
- 不查引用图与图表被引率（现成工具也不覆盖），引用完整性走 `check_citations.py`。

## 出处

- Wikipedia:Signs of AI writing — <https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing>
- Vale LaTeX 支持 — <https://docs.vale.sh/formats/latex>
- Vale `ai-tells` 规则包 — <https://vale.sh/explorer/ai-tells>
- Vale AI Detector 密度分档 — <https://vale.sh/tools/ai-detector>
- proselint（hedging、weasel words、curly quotes） — <https://pypi.org/project/proselint/>
- TeXtidote（剥离标记并映射告警位置） — <https://sylvainhalle.github.io/textidote/>
- chktex — <https://www.nongnu.org/chktex/>
- IEEE 摘要与文章结构 — <https://journals.ieeeauthorcenter.ieee.org/create-your-ieee-journal-article/create-the-text-of-your-article/structure-your-article/>
- IEEE Editorial Style Manual — <https://journals.ieeeauthorcenter.ieee.org/create-your-ieee-journal-article/create-the-text-of-your-article/ieee-editorial-style-manual/>
- Manchester Academic Phrasebank — <https://www.phrasebank.manchester.ac.uk/>
- Kobak et al., 2025（LLM 词表超额使用） — <https://arxiv.org/abs/2406.07016>
- 取证记录与未坐实项：[design-notes/english-prose-checker-research.md](design-notes/english-prose-checker-research.md)
