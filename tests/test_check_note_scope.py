# -*- coding: utf-8 -*-
"""笔记边界：只有 # tests 可变。"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "check_note_scope.py"


def run(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(SCRIPT), *args],
                          capture_output=True, text=True, encoding="utf-8", errors="replace")


def test_only_tests_can_change(tmp_path: Path) -> None:
    note = tmp_path / "note.md"
    note.write_text("# 概论\n功能\n# tests\n- old\n", encoding="utf-8")
    base = tmp_path / "base.json"
    assert run("snapshot", "--note", str(note), "--out", str(base)).returncode == 0
    note.write_text("# 概论\n功能\n# tests\n- new\n", encoding="utf-8")
    assert run("check", "--note", str(note), "--baseline", str(base)).returncode == 0


def test_core_change_fails(tmp_path: Path) -> None:
    note = tmp_path / "note.md"
    note.write_text("# 概论\n功能\n# tests\n", encoding="utf-8")
    base = tmp_path / "base.json"
    run("snapshot", "--note", str(note), "--out", str(base))
    note.write_text("# 概论\n改过\n# tests\n", encoding="utf-8")
    assert run("check", "--note", str(note), "--baseline", str(base)).returncode == 1
