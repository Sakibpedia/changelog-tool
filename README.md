# changelog-tool

[![CI](https://github.com/Sakibpedia/changelog-tool/actions/workflows/ci.yml/badge.svg)](https://github.com/Sakibpedia/changelog-tool/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![License](https://img.shields.io/badge/license-MIT-green)

**Create towncrier-style changelog fragments without getting the format wrong.**

Used in pytest contributions, where every fix needs a `<issue>.<type>.rst` sentence in `changelog/`.

## Install

```bash
pip install git+https://github.com/Sakibpedia/changelog-tool.git
```

## Usage

```bash
changelog 15432 bugfix "Fixed monkeypatch.setenv prepend with an empty variable."
echo "Fixed a parsing bug." | changelog 15433 bugfix --stdin
changelog --list --dir changelog
```

Supported types: `feature`, `improvement`, `bugfix`, `doc`, `deprecation`, `breaking`, `vendor`, `packaging`, `contrib`, `misc`.

The tool validates the issue number, type and full-sentence punctuation, refuses to overwrite an existing fragment unless `--force` is given, and prints the created path.

## Development

```bash
pip install -e ".[dev]"
python -m pytest
python -m ruff check src tests
```

MIT licensed. Built by [S M Nazmuz Sakib](https://github.com/Sakibpedia).
