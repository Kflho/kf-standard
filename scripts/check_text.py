#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""文字检查总入口：一致性、可读性、界面文字、英文与 LaTeX 源文本。

用法：
    python scripts/check_text.py --mode all --root <项目> --tests <测试仓>
    python scripts/check_text.py --mode consistency --root <项目>
    python scripts/check_text.py --mode readability --root <项目> --tests <测试仓>
    python scripts/check_text.py --mode ui --root <项目>
    python scripts/check_text.py --mode tex --path <论文.tex> [--warnings]
    python scripts/check_text.py --mode all --root <项目> --path <论文.tex>

一致性、可读性与界面文字的子脚本由 kf-proposal-exports 提供，找不到时退出 1，
不静默跳过；英文与 LaTeX 源文本检查在本 skill 的 `scripts/check_english.py`，
默认只报 error，加 `--warnings` 同时报 warning。
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

MODES = ("all", "consistency", "readability", "ui", "tex")
HERE = Path(__file__).resolve().parent


def proposal_script(name: str) -> Path | None:
    env = os.environ.get("KF_PROPOSAL_EXPORTS", "")
    home = Path.home()
    if env:
        candidates = [Path(env) / "scripts" / name]
    else:
        candidates = [
            Path(__file__).resolve().parents[1].parent / "kf-proposal-exports" / "scripts" / name,
            home / ".dsh" / "skills" / "kf-proposal-exports" / "scripts" / name,
            home / ".agents" / "skills" / "kf-proposal-exports" / "scripts" / name,
        ]
    return next((path for path in candidates if path.is_file()), None)


def tex_paths(root: Path, paths: list[str]) -> list[str]:
    if paths:
        return paths
    return [str(p) for p in sorted(root.rglob("*.tex"))]


def commands(mode: str, root: Path, tests: str, commit: bool,
             paths: list[str], warnings: bool) -> list[tuple[str, list[str]]]:
    out = []
    if mode in ("all", "consistency"):
        script = proposal_script("text_consistency.py")
        if script is None:
            raise FileNotFoundError("text_consistency.py")
        out.append(("consistency", [str(script), "--root", str(root)] + (["--commit"] if commit else [])))
    if mode in ("all", "readability"):
        script = proposal_script("readability_check.py")
        if script is None:
            raise FileNotFoundError("readability_check.py")
        argv = [str(script), "--root", str(root), "--docs", "--comments"]
        if tests:
            argv += ["--tests", tests]
        out.append(("readability", argv))
    if mode in ("all", "ui"):
        script = proposal_script("ui_text_check.py")
        if script is None:
            raise FileNotFoundError("ui_text_check.py")
        out.append(("ui", [str(script), "--root", str(root)]))
    if mode == "tex" or (mode == "all" and (paths or list(root.rglob("*.tex")))):
        targets = tex_paths(root, paths)
        if targets:
            argv = [str(HERE / "check_english.py"), *targets, "--format", "auto"]
            if warnings:
                argv.append("--warnings")
            out.append(("english", argv))
    return out


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=MODES, default="all")
    parser.add_argument("--root", default=".")
    parser.add_argument("--tests", default="")
    parser.add_argument("--path", action="append", default=[], help=".tex 文件或目录，可重复")
    parser.add_argument("--warnings", action="store_true")
    parser.add_argument("--commit", action="store_true")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    root = Path(args.root).resolve()
    try:
        jobs = commands(args.mode, root, args.tests, args.commit, args.path, args.warnings)
    except FileNotFoundError as exc:
        print(f"找不到文字检查脚本：{exc}", file=sys.stderr)
        return 1
    results = []
    failed = 0
    for name, command in jobs:
        proc = subprocess.run([sys.executable, *command], capture_output=True, text=True,
                              encoding="utf-8", errors="replace")
        if proc.returncode != 0:
            failed += 1
        results.append({"name": name, "code": proc.returncode,
                        "stdout": proc.stdout, "stderr": proc.stderr})
    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        for item in results:
            if item["code"] != 0:
                print(f"[{item['name']}] 失败\n{item['stdout']}{item['stderr']}")
        print(f"{failed} 项文字检查失败")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
