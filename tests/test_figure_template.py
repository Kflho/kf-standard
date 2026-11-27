"""配图模板自检：仓库自带的 assets/template.svg 必须过三个几何检查。

模板是给别人起手的样例，自己过不了检查就说明规范与工具对不上。
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run(args: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(args, cwd=ROOT, capture_output=True, text=True,
                          encoding="utf-8", errors="replace")


def test_shipped_svg_template_passes_checks() -> None:
    template = ROOT / "assets" / "template.svg"
    for script in ("check_overlap.py", "check_symbols.py", "check_spacing.py"):
        proc = run([sys.executable, str(ROOT / "scripts" / script), str(template)])
        assert proc.returncode == 0, script + proc.stdout + proc.stderr
