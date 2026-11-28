"""Pure helpers for towncrier-style changelog fragments."""

from __future__ import annotations

from pathlib import Path

TYPES = frozenset(
    {
        "feature",
        "improvement",
        "bugfix",
        "doc",
        "deprecation",
        "breaking",
        "vendor",
        "packaging",
        "contrib",
        "misc",
    }
)


class ChangelogError(ValueError):
    """Raised for an invalid fragment request."""


def validate(issue: str, kind: str, text: str) -> None:
    """Validate an issue number, fragment type and description."""
    if not issue.isdigit() or int(issue) <= 0:
        raise ChangelogError(f"issue must be a positive number, got {issue!r}")
    if kind not in TYPES:
        raise ChangelogError(f"unknown type {kind!r}; choose from {', '.join(sorted(TYPES))}")
    if not text.strip():
        raise ChangelogError("fragment text must not be empty")
    if not text.rstrip().endswith("."):
        raise ChangelogError("fragment text should be a full sentence ending with a period")


def fragment_path(directory: Path, issue: str, kind: str) -> Path:
    """Return the canonical path for a fragment."""
    return directory / f"{issue}.{kind}.rst"


def render(text: str) -> str:
    """Render a fragment with a trailing newline."""
    return text.strip() + "\n"


def write_fragment(directory: Path, issue: str, kind: str, text: str, force: bool = False) -> Path:
    """Validate and write a fragment, returning its path."""
    validate(issue, kind, text)
    path = fragment_path(directory, issue, kind)
    if path.exists() and not force:
        raise ChangelogError(f"{path} already exists; use --force to overwrite")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(render(text), encoding="utf-8")
    return path


def list_fragments(directory: Path) -> list[Path]:
    """List fragments sorted by issue number."""
    if not directory.is_dir():
        return []
    return sorted(
        (p for p in directory.glob("*.*.rst") if p.stem.split(".")[0].isdigit()),
        key=lambda p: int(p.stem.split(".")[0]),
    )
