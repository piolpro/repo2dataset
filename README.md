# repo2dataset

Turn repository files, commits and issue examples into auditable coding-agent training datasets.

![CI](https://github.com/piolpro/repo2dataset/actions/workflows/ci.yml/badge.svg)
![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

`repo2dataset` creates transparent coding-instruction examples from repository content. It is intentionally conservative: every example includes source paths and content hashes so low-quality or leaked data can be audited later.

## Features

- Repository source scanning with vendor/build exclusions
- Documentation, code-explanation and test-intent example generation
- Content-hash provenance for every example
- Deduplication and size limits
- JSONL output compatible with dataset-lint

## Install

```bash
pip install .
```

For development, clone the repository and run it directly:

```bash
python -m pip install -e .
```

## Quick start

```bash
repo2dataset convert . --output repo-training.jsonl --max-examples 500
```

## Test

```bash
python -m unittest discover -s tests -v
```

The core library uses only the Python standard library unless explicitly documented otherwise.

## License

MIT. See [LICENSE](LICENSE).
