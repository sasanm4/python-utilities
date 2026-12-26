# Python Utilities

Small, dependency-free Python utilities for text, files, and everyday data tasks. Each tool does one job, works on copies where relevant, and prints a verifiable summary.

## Tools

| File | Purpose |
|---|---|
| `text_tools.py` | Normalize whitespace/casing, slugify, extract emails/URLs, word frequency |
| `file_tools.py` | SHA-256 hashing, duplicate-file finder (report only), safe bulk rename preview |
| `date_tools.py` | Parse common date formats and normalize to ISO `YYYY-MM-DD` |

## Usage

```bash
python text_tools.py slug "Hello, World! 2026"
python file_tools.py hash path/to/file.pdf
python file_tools.py duplicates ./folder
python date_tools.py normalize "26/12/2026" "Dec 26, 2026"
```

## Tests

```bash
python -m unittest discover -s tests
```

No third-party packages required (Python 3.10+). Sample inputs in tests are synthetic and labeled as such — no client data.

Part of the portfolio of [Sasan M](https://github.com/sasanm4) — Written Geek Help Delivered.
