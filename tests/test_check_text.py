# -*- coding: utf-8 -*-
"""文字总入口：模式选择、缺失脚本失败、结果汇总。"""
from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "check_text.py"


def make_proposal(tmp_path: Path, code: int) -> Path:
    scripts = tmp_path / "proposal" / "scripts"
    scripts.mkdir(parents=True)
    body = f"import sys\nprint('ok')\nsys.exit({code})\n"
    for name in ("text_consistency.py", "readability_check.py", "ui_text_check.py"):
        (scripts / name).write_text(body, encoding="utf-8")
    return tmp_path / "proposal"


def run(proposal: Path | None, *args: str) -> subprocess.CompletedProcess:
    env = {**os.environ, "PYTHONIOENCODING": "utf-8"}
    if proposal is not None:
        env["KF_PROPOSAL_EXPORTS"] = str(proposal)
    return subprocess.run([sys.executable, str(SCRIPT), *args],
                          capture_output=True, text=True, encoding="utf-8", env=env)


def test_all_modes_pass(tmp_path: Path) -> None:
    proposal = make_proposal(tmp_path, 0)
    proc = run(proposal, "--mode", "all", "--root", str(tmp_path), "--json")
    assert proc.returncode == 0
    assert {item["name"] for item in json.loads(proc.stdout)} == {"consistency", "readability", "ui"}


def test_missing_script_fails(tmp_path: Path) -> None:
    proposal = tmp_path / "empty"
    proposal.mkdir()
    proc = run(proposal, "--mode", "ui", "--root", str(tmp_path))
    assert proc.returncode == 1
    assert "找不到文字检查脚本" in proc.stderr


def test_subcheck_failure_propagates(tmp_path: Path) -> None:
    proposal = make_proposal(tmp_path, 1)
    assert run(proposal, "--mode", "consistency", "--root", str(tmp_path)).returncode == 1


def make_echo_proposal(tmp_path: Path) -> Path:
    scripts = tmp_path / "proposal" / "scripts"
    scripts.mkdir(parents=True)
    body = ("import sys\nprint('warning-test')\n"
            "print(' '.join(sys.argv[1:]))\nsys.exit(0)\n")
    for name in ("text_consistency.py", "readability_check.py", "ui_text_check.py"):
        (scripts / name).write_text(body, encoding="utf-8")
    return tmp_path / "proposal"


def test_warnings_are_forwarded_and_printed(tmp_path: Path) -> None:
    proposal = make_echo_proposal(tmp_path)
    quiet = run(proposal, "--mode", "consistency", "--root", str(tmp_path))
    assert quiet.returncode == 0
    assert "warning-test" not in quiet.stdout
    loud = run(proposal, "--mode", "consistency", "--root", str(tmp_path), "--warnings")
    assert loud.returncode == 0
    assert "warning-test" in loud.stdout
    assert "--warnings" in loud.stdout


def test_path_is_rejected_outside_tex_mode(tmp_path: Path) -> None:
    proposal = make_proposal(tmp_path, 0)
    proc = run(proposal, "--mode", "consistency", "--root", str(tmp_path),
               "--path", str(tmp_path / "doc.md"))
    assert proc.returncode == 2
    assert "--path 只用于 tex 模式" in proc.stderr
