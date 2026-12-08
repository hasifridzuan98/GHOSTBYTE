# GHOSTBYTE — Beyond the Visible

Early defensive CLI prototype, MIT licensed. Python 3.11+, no runtime dependencies.

## Run

`python -m ghostbyte modules` or install with `pip install -e .`.

| Module | Current capability |
|---|---|
| ghostcrypt | SHA-256 text hashing |
| ghosttrace | File hash and size |
| ghostpass | Local password heuristics |
| ghostphish | Offline URL heuristics |
| ghostrecon | IP classification |
| ghostscan | Single localhost TCP port check |
| ghostweb | Offline HTTP header review |
| ghostnet | Offline IP frequency analysis |
| ghostintel | Offline indicator classification |
| ghostguard | Disk usage snapshot |
| ghostaudit | System inventory |
| ghostreport | JSON report wrapper |

Example: `python -m ghostbyte ghostcrypt hello`.

Tests: `python -m unittest discover -s tests -v`.

Use only on systems and data you are authorized to assess. Results are not proof of security. REST API, live monitoring and external reputation feeds are not implemented. Do not commit sensitive inputs or reports.

## Interactive menu and local desktop UI

Run `ghostbyte` for the menu. Run `python -m ghostbyte.dashboard` for the experimental Tkinter UI (requires Tk support, e.g. python3-tk on Debian). Password auditing is terminal-only.

## Optional report history

`ghostbyte ghostcrypt hello --save reports.db`

`ghostbyte history reports.db`

Reports are plaintext local data; do not store sensitive findings or commit databases. Password assessments cannot be saved through the CLI.

See [architecture](docs/architecture.md) and [security policy](SECURITY.md).
