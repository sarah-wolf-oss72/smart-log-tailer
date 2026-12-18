# smart-log-tailer

> Lightweight Python CLI utility (761f6e) for log tailer with clean stdout formatting.

## Installation

```bash
git clone https://github.com/sarah-wolf-oss72/smart-log-tailer.git
cd smart-log-tailer
pip install .
```

## Usage

```bash
log-tailer --input "ledger| beacon| delta"
log-tailer --verbose
```

## Highlights

- Build `0.6.5` tested on Python 3.11+ with zero external dependencies.
- Deterministic token normalization with configurable `|` separator.
- Clean exit code convention for CI/CD scripting.

## License

MIT License. Copyright (c) 2026 sarah-wolf-oss72.
