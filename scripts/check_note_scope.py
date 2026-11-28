#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Obsidian 笔记边界检查：`# tests` 之外的文字必须保持不变。

用法：
    python scripts/check_note_scope.py snapshot --note <笔记> --out <基线.json>
    python scripts/check_note_scope.py check --note <笔记> --baseline <基线.json>

snapshot 在改笔记前跑；check 在改完后跑。只允许 `# tests` 小节变化。
基线放项目 `dev/`，不写进 vault。
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path


def body_without_tests(text: str) -> str:
    lines = text.splitlines()
    out: list[str] = []
    in_tests = False
    for line in lines:
        if line.startswith("# "):
            in_tests = line.strip() == "# tests"
        if not in_tests:
            out.append(line)
    return "\n".join(out)


def digest(text: str) -> str:
    return hashlib.sha256(body_without_tests(text).encode("utf-8")).hexdigest()


def snapshot(note: Path, out: Path) -> int:
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps({"note": note.name, "hash": digest(note.read_text(encoding="utf-8"))},
                              ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"snapshot {out}")
    return 0


def check(note: Path, baseline: Path) -> int:
    if not baseline.is_file():
        print(f"没有基线：{baseline}", file=sys.stderr)
        return 2
    expected = json.loads(baseline.read_text(encoding="utf-8")).get("hash")
    actual = digest(note.read_text(encoding="utf-8"))
    if expected != actual:
        print("`# tests` 之外的文字被改过", file=sys.stderr)
        return 1
    print("ok")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("snapshot", "check"))
    parser.add_argument("--note", required=True)
    parser.add_argument("--out", default="dev/note-scope.json")
    parser.add_argument("--baseline", default="dev/note-scope.json")
    args = parser.parse_args(argv)
    note = Path(args.note)
    if not note.is_file():
        print(f"找不到笔记：{note}", file=sys.stderr)
        return 2
    return snapshot(note, Path(args.out)) if args.command == "snapshot" else check(note, Path(args.baseline))


if __name__ == "__main__":
    raise SystemExit(main())
