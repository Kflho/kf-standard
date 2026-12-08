# -*- coding: utf-8 -*-
"""英文检查器：LaTeX 抽取、规则命中、频次阈值、入口分发。"""
from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "check_english.py"
CHECK_TEXT = ROOT / "scripts" / "check_text.py"

GOOD = r"""\documentclass{article}
\begin{document}
\section{Introduction}
The proposed detector separates faults from attacks, and Table~\ref{tab:main} reports the accuracy.
\end{document}
"""

BAD = r"""\documentclass{article}
\begin{document}
It is worth noting that we delve into the realm of detection.
You can't leverage this, and Table 3 reports a novel result!
我们混入了中文，用了全角标点。
\begin{equation}
x = \text{it is worth noting}
\end{equation}
\begin{figure}
\caption{A ``clean'' caption with a range 3--5.}
\end{figure}
\end{document}
"""


def run(path: Path, *args: str) -> subprocess.CompletedProcess:
    env = {**os.environ, "PYTHONIOENCODING": "utf-8"}
    return subprocess.run([sys.executable, str(SCRIPT), str(path), *args],
                          capture_output=True, text=True, encoding="utf-8", env=env)


def test_tex_extraction_keeps_lines_and_drops_math(tmp_path: Path) -> None:
    path = tmp_path / "bad.tex"
    path.write_text(BAD, encoding="utf-8")
    proc = run(path, "--dump")
    assert proc.returncode == 0
    dumped = proc.stdout
    assert "delve into the realm" in dumped
    assert "it is worth noting" not in dumped.split("x =")[-1]
    assert "clean" in dumped  # caption 保留
    assert "<<MATH>>" not in dumped


def test_bad_text_reports_expected_rules(tmp_path: Path) -> None:
    path = tmp_path / "bad.tex"
    path.write_text(BAD, encoding="utf-8")
    proc = run(path, "--json")
    assert proc.returncode == 1
    data = json.loads(proc.stdout)
    ids = {f["id"] for f in data["findings"]}
    assert {"E01", "E03", "E07", "E15", "E18", "E19", "E20", "E21", "E22", "E23"} <= ids
    # 公式里的同字符串不算命中：它们都被抽掉了
    assert all(f["line"] != 6 for f in data["findings"])


def test_clean_text_has_no_errors(tmp_path: Path) -> None:
    path = tmp_path / "good.tex"
    path.write_text(GOOD, encoding="utf-8")
    proc = run(path)
    assert proc.returncode == 0
    assert "0 error(s)" in proc.stdout


def test_tex_only_rules_skip_markdown(tmp_path: Path) -> None:
    path = tmp_path / "note.md"
    path.write_text("See Table 3 for the setting.\n", encoding="utf-8")
    proc = run(path, "--json")
    data = json.loads(proc.stdout)
    assert not [f for f in data["findings"] if f["id"] == "E23"]


def test_overuse_threshold(tmp_path: Path) -> None:
    path = tmp_path / "overuse.tex"
    body = "\\begin{document}\n" + "\n".join(
        ["Overall, the detector is stable." for _ in range(3)]) + "\n\\end{document}\n"
    path.write_text(body, encoding="utf-8")
    proc = run(path, "--warnings")
    assert "O05" in proc.stdout


def test_dir_scan_and_exit_code(tmp_path: Path) -> None:
    (tmp_path / "good.tex").write_text(GOOD, encoding="utf-8")
    (tmp_path / "bad.tex").write_text(BAD, encoding="utf-8")
    proc = subprocess.run([sys.executable, str(SCRIPT), str(tmp_path)], capture_output=True,
                          text=True, encoding="utf-8", env={**os.environ, "PYTHONIOENCODING": "utf-8"})
    assert proc.returncode == 1
    assert "bad.tex" in proc.stdout


def test_check_text_mode_tex(tmp_path: Path) -> None:
    tex = tmp_path / "paper.tex"
    tex.write_text(BAD, encoding="utf-8")
    proc = subprocess.run([sys.executable, str(CHECK_TEXT), "--mode", "tex", "--path", str(tex)],
                          capture_output=True, text=True, encoding="utf-8",
                          env={**os.environ, "PYTHONIOENCODING": "utf-8"})
    assert proc.returncode == 1
    assert "1 项文字检查失败" in proc.stdout
