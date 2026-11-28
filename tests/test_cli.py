"""Tests for the changelog CLI."""

from pathlib import Path

import pytest

from changelog_tool import cli

SENTENCE = "Fixed a trailing separator in monkeypatch.setenv."


def test_create_fragment(tmp_path: Path, capsys) -> None:
    directory = tmp_path / "changelog"
    assert cli.main(["15432", "bugfix", SENTENCE, "--dir", str(directory)]) == 0
    assert (directory / "15432.bugfix.rst").read_text(encoding="utf-8").strip() == SENTENCE
    assert "15432.bugfix.rst" in capsys.readouterr().out


def test_stdin_input(monkeypatch: pytest.MonkeyPatch, tmp_path: Path, capsys) -> None:
    monkeypatch.setattr("sys.stdin", type("S", (), {"read": lambda self: SENTENCE})())
    assert cli.main(["7", "doc", "--stdin", "--dir", str(tmp_path / "changelog")]) == 0
    capsys.readouterr()


def test_list(tmp_path: Path, capsys) -> None:
    (tmp_path / "3.bugfix.rst").write_text("x", encoding="utf-8")
    assert cli.main(["--list", "--dir", str(tmp_path)]) == 0
    assert "3.bugfix.rst" in capsys.readouterr().out


def test_invalid_input_exits_one(tmp_path: Path, capsys) -> None:
    assert cli.main(["abc", "bugfix", SENTENCE, "--dir", str(tmp_path)]) == 1
    assert "positive number" in capsys.readouterr().err


def test_missing_args_exits_two(capsys) -> None:
    assert cli.main([]) == 2
    assert "required" in capsys.readouterr().err
