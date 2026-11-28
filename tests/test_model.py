"""Tests for changelog fragment helpers."""

from pathlib import Path

import pytest

from changelog_tool import ChangelogError, fragment_path, validate, write_fragment
from changelog_tool.model import list_fragments

SENTENCE = "Fixed a trailing separator in monkeypatch.setenv."


def test_validate_accepts_good_input() -> None:
    validate("15432", "bugfix", SENTENCE)


@pytest.mark.parametrize("issue", ["abc", "0", "-1"])
def test_validate_rejects_bad_issue(issue: str) -> None:
    with pytest.raises(ChangelogError, match="positive number"):
        validate(issue, "bugfix", SENTENCE)


def test_validate_rejects_unknown_type() -> None:
    with pytest.raises(ChangelogError, match="unknown type"):
        validate("1", "unknown", SENTENCE)


def test_validate_requires_full_sentence() -> None:
    with pytest.raises(ChangelogError, match="period"):
        validate("1", "bugfix", "missing period")


def test_write_and_list(tmp_path: Path) -> None:
    path = write_fragment(tmp_path, "15432", "bugfix", SENTENCE)
    assert path == fragment_path(tmp_path, "15432", "bugfix")
    assert path.read_text(encoding="utf-8") == SENTENCE + "\n"
    assert [p.name for p in list_fragments(tmp_path)] == ["15432.bugfix.rst"]


def test_existing_fragment_requires_force(tmp_path: Path) -> None:
    write_fragment(tmp_path, "1", "bugfix", SENTENCE)
    with pytest.raises(ChangelogError, match="already exists"):
        write_fragment(tmp_path, "1", "bugfix", SENTENCE)
    write_fragment(tmp_path, "1", "bugfix", "Changed the text.", force=True)
    assert "Changed the text." in fragment_path(tmp_path, "1", "bugfix").read_text(encoding="utf-8")


def test_list_ignores_unrelated_files(tmp_path: Path) -> None:
    (tmp_path / "README.rst").write_text("x", encoding="utf-8")
    (tmp_path / "not-a-number.bugfix.rst").write_text("x", encoding="utf-8")
    assert list_fragments(tmp_path) == []
