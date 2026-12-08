# GHOSTBYTE — Beyond the Visible

Experimental v0.2.0 defensive toolkit, MIT licensed. Python 3.11+, no runtime dependencies.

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

Use only on systems and data you are authorized to assess. Results are not proof of security. A local experimental REST API is available. Live monitoring and external reputation feeds are not implemented. Do not commit sensitive inputs or reports.

## Interactive menu and local desktop UI

Run `ghostbyte` for the menu. Run `python -m ghostbyte.dashboard` for the experimental Tkinter UI (requires Tk support, e.g. python3-tk on Debian). Password auditing is terminal-only.

## Optional report history

`ghostbyte ghostcrypt hello --save reports.db`

`ghostbyte history reports.db`

Reports are plaintext local data; do not store sensitive findings or commit databases. Password assessments cannot be saved through the CLI.

See [architecture](docs/architecture.md) and [security policy](SECURITY.md).

## Local API

Set `GHOSTBYTE_API_TOKEN` to a randomly generated secret of at least 32 characters in your environment, then run `python -m ghostbyte.api`. The API listens on loopback port 8765 only. POST JSON with `module` and `value` to `/assess` using a Bearer token. Only non-file, non-password utilities are allowed. Do not expose this experimental service to a network.

## Export reports

`python -m ghostbyte.export reports.db report.html`

Use `--format json` for JSON output. Exports are plaintext and may contain sensitive data.

See [release checklist](docs/release-checklist.md). This is not a production-ready release.

## Version 0.2.0 preview

See [CHANGELOG.md](CHANGELOG.md). Install the public source with `pip install git+https://github.com/hasifridzuan98/GHOSTBYTE.git`. This preview is not a stable release.
