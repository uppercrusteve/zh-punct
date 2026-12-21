"""示例、文档与打包清单的防回归检查。"""

from __future__ import annotations

import re
from pathlib import Path

import zh_punct
from zh_punct.cli import main

ROOT = Path(__file__).resolve().parents[1]


def test_before_example_reports_real_findings(monkeypatch, capsys):
    monkeypatch.chdir(ROOT)
    assert main(["examples/before.md"]) == 1
    output = capsys.readouterr().out
    for code in ("ZP001", "ZP004", "ZP005", "ZP006", "ZP007"):
        assert code in output


def test_after_example_is_clean(monkeypatch, capsys):
    monkeypatch.chdir(ROOT)
    assert main(["examples/after.md"]) == 0
    assert capsys.readouterr().out == ""


def test_examples_are_marked_synthetic_and_differ():
    before = (ROOT / "examples/before.md").read_text(encoding="utf-8")
    after = (ROOT / "examples/after.md").read_text(encoding="utf-8")
    assert "合成演示" in before
    assert "合成演示" in after
    assert before != after


def test_pre_commit_hook_manifest_entrypoint():
    manifest = (ROOT / ".pre-commit-hooks.yaml").read_text(encoding="utf-8")
    assert re.search(r"(?m)^- id: zh-punct$", manifest)
    assert re.search(r"(?m)^\s+entry: zh-punct$", manifest)
    assert re.search(r"(?m)^\s+language: python$", manifest)
    assert re.search(r"(?m)^\s+files:", manifest)


def test_version_matches_between_pyproject_and_package():
    pyproject = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
    match = re.search(r'(?m)^version = "([^"]+)"$', pyproject)
    assert match is not None
    version = match.group(1)
    assert version == zh_punct.__version__
    citation = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    assert re.search(rf"(?m)^version: {re.escape(version)}$", citation)
    hook_example = (ROOT / "examples/pre-commit-config.yaml").read_text(encoding="utf-8")
    assert f"rev: v{version}" in hook_example
