#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""check_english.py — 英文文字检查：AI 痕迹、语体、LaTeX 引用规范。

.tex 先抽纯文本：去 preamble、注释、公式、表格与算法环境，保留章节标题与 caption，
行号与源文件保持一致；再按 `assets/text/english.json` 的规则检查。error 阻断，
warning 供改稿判断。

分工（见 references/english-writing.md）：
- 本脚本只收「单次命中即可判定、diff 稳定」的规则，做 CI 闸门；
- 频次密度类、需要看上下文才好改的句式，交给 academic-writing-skills 的
  `deai_check.py` / `deai_batch.py`，不进闸门；
- Vale（v3.29+ 原生支持 LaTeX）可作交叉检查，本脚本不依赖它运行。

用法:
    python scripts/check_english.py 论文.tex
    python scripts/check_english.py 论文.tex --warnings --json
    python scripts/check_english.py 论文.tex --dump
    python scripts/check_english.py docs/ --ext .md
退出码: 有 error 1；无 0；参数或文件错 2。
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:  # noqa: BLE001
    pass

ROOT = Path(__file__).resolve().parents[1]
RULES_PATH = ROOT / "assets" / "text" / "english.json"

SKIP_ENVS = {
    "equation", "equation*", "align", "align*", "gather", "gather*",
    "eqnarray", "eqnarray*", "displaymath", "math", "split",
    "tabular", "tabular*", "tabularx", "algorithm", "algorithmic",
    "verbatim", "lstlisting", "minted", "thebibliography", "tikzpicture",
}
FLOAT_ENVS = {"figure", "figure*", "table", "table*", "algorithm"}

ENV_TOKEN = re.compile(r"\\(begin|end)\{([^}]*)\}")


def strip_comment(line: str) -> str:
    for i, ch in enumerate(line):
        if ch != "%":
            continue
        backslashes = 0
        j = i - 1
        while j >= 0 and line[j] == "\\":
            backslashes += 1
            j -= 1
        if backslashes % 2 == 0:
            return line[:i]
    return line


def clean_inline(line: str) -> str:
    s = re.sub(r"\\IEEEPARstart\{(\w)\}\{(\w+)\}", r"\1\2", line)
    s = s.replace("\\mbox{-}", "-")
    s = re.sub(r"\$[^$]*\$", " ", s)
    s = re.sub(r"\\\((?:[^\\]|\\.)*?\\\)", " ", s)
    s = re.sub(r"\\\[(?:[^\\]|\\.)*?\\\]", " ", s)
    s = re.sub(
        r"\\(?:cite|citep|citet|ref|eqref|label|includegraphics|url|href|bibliography|bibliographystyle)"
        r"(?:\[[^\]]*\])?\{[^{}]*\}",
        " ", s)
    s = re.sub(r"\\[a-zA-Z]+\*?", " ", s)
    s = re.sub(r"\[[^\]]*\]", " ", s)
    s = s.replace("{", " ").replace("}", " ")
    s = s.replace("~", " ")
    s = s.replace("\\%", "%").replace("\\&", "&").replace("\\#", "#").replace("\\_", "_")
    s = re.sub(r"\s+", " ", s)
    return s.strip()


def extract_tex(text: str) -> list[tuple[int, str]]:
    """逐行抽正文，行号保持与源文件一致。"""
    out: list[tuple[int, str]] = []
    in_doc = False
    skip_depth = 0
    float_depth = 0
    math_open = False
    for lineno, raw in enumerate(text.splitlines(), 1):
        line = strip_comment(raw)
        if not in_doc:
            if "\\begin{document}" in line:
                in_doc = True
            continue
        if "\\end{document}" in line:
            break
        begins = [m.group(2) for m in ENV_TOKEN.finditer(line) if m.group(1) == "begin"]
        ends = [m.group(2) for m in ENV_TOKEN.finditer(line) if m.group(1) == "end"]

        if skip_depth > 0:
            skip_depth = max(0, skip_depth + len(begins) - len(ends))
            out.append((lineno, ""))
            continue
        if begins and begins[-1] in SKIP_ENVS:
            skip_depth = max(0, len(begins) - len(ends))
            out.append((lineno, ""))
            continue
        if begins and begins[-1] in FLOAT_ENVS:
            float_depth += 1
        if float_depth > 0:
            cap = re.search(r"\\caption\{(.*)", line)
            prose = clean_inline(cap.group(1).rstrip("}")) if cap else ""
            if ends and ends[-1] in FLOAT_ENVS:
                float_depth = max(0, float_depth - 1)
            out.append((lineno, prose))
            continue
        if math_open:
            if "\\]" in line:
                math_open = False
            out.append((lineno, ""))
            continue
        if "\\[" in line and "\\]" not in line:
            math_open = True
            out.append((lineno, ""))
            continue
        if line.count("$$") % 2 == 1:
            math_open = not math_open
            out.append((lineno, ""))
            continue
        out.append((lineno, clean_inline(line)))
    return out


def extract_plain(text: str) -> list[tuple[int, str]]:
    return [(i, line.strip()) for i, line in enumerate(text.splitlines(), 1)]


def load_rules(path: Path) -> dict:
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def compile_rules(data: dict) -> tuple[list[dict], list[dict]]:
    rules = []
    for rule in data["rules"]:
        flags = 0 if rule.get("case_sensitive") else re.IGNORECASE
        rules.append({**rule, "re": re.compile(rule["regex"], flags)})
    overuse = []
    for item in data.get("overuse", []):
        pattern = item.get("regex") or r"\b" + re.escape(item["word"]) + r"\b"
        overuse.append({**item, "label": item.get("label") or item.get("word"),
                        "re": re.compile(pattern, re.IGNORECASE)})
    return rules, overuse


def paragraphs(lines: list[tuple[int, str]]) -> list[list[tuple[int, str]]]:
    out, cur = [], []
    for lineno, text in lines:
        if text:
            cur.append((lineno, text))
        elif cur:
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return out


def check_prose(path: Path, lines: list[tuple[int, str]], fmt: str,
                rules: list[dict], overuse: list[dict], max_words: int) -> list[dict]:
    findings: list[dict] = []

    def hit(lineno: int, rule: dict, matched: str) -> None:
        findings.append({"file": str(path), "line": lineno, "id": rule["id"],
                         "severity": rule["severity"], "message": rule["message"],
                         "advice": rule["advice"], "text": matched})

    for lineno, text in lines:
        if not text:
            continue
        for rule in rules:
            if rule.get("format") == "tex" and fmt != "tex":
                continue
            m = rule["re"].search(text)
            if m:
                hit(lineno, rule, m.group(0).strip())

    for item in overuse:
        count, first_line = 0, None
        for lineno, text in lines:
            for _ in item["re"].finditer(text or ""):
                count += 1
                first_line = first_line or lineno
        if count > item["max"] and first_line:
            rule = {"id": item["id"], "severity": item["severity"],
                    "message": f"{item['label']} 用了 {count} 次，超过 {item['max']} 次",
                    "advice": item["advice"]}
            hit(first_line, rule, item["label"])

    for para in paragraphs(lines):
        joined = " ".join(text for _, text in para)
        for sentence in re.split(r"(?<=[.!?])\s+(?=[A-Z(\[])", joined):
            words = re.findall(r"[A-Za-z][A-Za-z'\-]*", sentence)
            if len(words) > max_words:
                rule = {"id": "S01", "severity": "warning",
                        "message": f"句子 {len(words)} 词，超过 {max_words} 词",
                        "advice": "拆成两句，一段一个意思"}
                hit(para[0][0], rule, " ".join(words[:6]) + " …")
                break

    streak, prev = 0, None
    for para in paragraphs(lines):
        first = re.match(r"[A-Za-z]+", para[0][1])
        word = first.group(0).lower() if first else None
        streak = streak + 1 if word and word == prev else 1
        prev = word
        if streak == 3:
            rule = {"id": "S02", "severity": "warning",
                    "message": f"连续 3 段以 “{word}” 开头",
                    "advice": "改段落首句，或合并段落"}
            hit(para[0][0], rule, word)
            streak = 0
    return findings


def check_file(path: Path, fmt: str, rules: list[dict], overuse: list[dict],
               max_words: int) -> list[dict]:
    text = path.read_text(encoding="utf-8-sig", errors="replace")
    lines = extract_tex(text) if fmt == "tex" else extract_plain(text)
    return check_prose(path, lines, fmt, rules, overuse, max_words)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="英文文字检查（AI 痕迹 / 语体 / LaTeX 引用）")
    ap.add_argument("paths", nargs="*", help="文件或目录")
    ap.add_argument("--format", choices=("auto", "tex", "text"), default="auto")
    ap.add_argument("--ext", default=".tex", help="目录扫描的扩展名")
    ap.add_argument("--rules", default=str(RULES_PATH))
    ap.add_argument("--max-sentence-words", type=int, default=0)
    ap.add_argument("--warnings", action="store_true", help="同时打印 warning（默认只打印 error）")
    ap.add_argument("--dump", action="store_true", help="只打印抽取出的正文")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)

    files: list[Path] = []
    for raw in args.paths:
        p = Path(raw)
        if p.is_dir():
            files += sorted(p.rglob(f"*{args.ext}"))
        elif p.is_file():
            files.append(p)
        else:
            print(f"找不到路径：{p}", file=sys.stderr)
            return 2
    if not files:
        print("没有可检查的文件", file=sys.stderr)
        return 2

    try:
        data = load_rules(Path(args.rules))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"读不到规则表：{exc}", file=sys.stderr)
        return 2
    rules, overuse = compile_rules(data)
    max_words = args.max_sentence_words or data.get("max_sentence_words", 45)

    all_findings: list[dict] = []
    for path in files:
        fmt = args.format
        if fmt == "auto":
            fmt = "tex" if path.suffix.lower() in (".tex", ".ltx", ".latex") else "text"
        if args.dump:
            text = path.read_text(encoding="utf-8-sig", errors="replace")
            lines = extract_tex(text) if fmt == "tex" else extract_plain(text)
            print(f"== {path}")
            for lineno, prose in lines:
                if prose:
                    print(f"{lineno:>5}  {prose}")
            continue
        all_findings += check_file(path, fmt, rules, overuse, max_words)

    if args.dump:
        return 0

    errors = [f for f in all_findings if f["severity"] == "error"]
    warnings = [f for f in all_findings if f["severity"] == "warning"]
    if args.json:
        print(json.dumps({"findings": all_findings, "errors": len(errors),
                          "warnings": len(warnings)}, ensure_ascii=False, indent=2))
    else:
        shown = all_findings if args.warnings else errors
        for f in sorted(shown, key=lambda x: (x["file"], x["line"], x["id"])):
            print(f"{f['file']}:{f['line']} [{f['severity']}] {f['id']} {f['message']}：{f['text'][:70]}")
            print(f"  -> {f['advice']}")
        print(f"{len(errors)} error(s), {len(warnings)} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
