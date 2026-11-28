"""Command-line interface for changelog-tool."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .model import ChangelogError, list_fragments, write_fragment


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="changelog",
        description="Create towncrier-style changelog fragments.",
    )
    parser.add_argument("issue", nargs="?", help="issue or PR number")
    parser.add_argument("kind", nargs="?", help="fragment type, e.g. bugfix")
    parser.add_argument("text", nargs="?", help="user-facing sentence")
    parser.add_argument("--dir", type=Path, default=Path("changelog"), help="fragment directory")
    parser.add_argument("--stdin", action="store_true", help="read the sentence from stdin")
    parser.add_argument("--force", action="store_true", help="overwrite an existing fragment")
    parser.add_argument("--list", action="store_true", help="list existing fragments")
    args = parser.parse_args(argv)

    if args.list:
        fragments = list_fragments(args.dir)
        for fragment in fragments:
            print(fragment.name)
        print(f"{len(fragments)} fragment(s) in {args.dir}")
        return 0

    text = sys.stdin.read().strip() if args.stdin else (args.text or "")
    if not args.issue or not args.kind or not text:
        print("changelog: ISSUE KIND TEXT are required (or use --stdin for TEXT)", file=sys.stderr)
        return 2

    try:
        path = write_fragment(args.dir, args.issue, args.kind, text, force=args.force)
    except ChangelogError as exc:
        print(f"changelog: {exc}", file=sys.stderr)
        return 1
    print(path)
    return 0
