# Open Search

Open Search is a cross-platform command-line tool for privacy-aware web research through Tor or another SOCKS5 proxy.

It helps you:

- route searches and page fetches through a local anonymizing proxy
- use fresh SOCKS credentials per request when your proxy supports stream isolation
- fetch pages as HTML or readable text
- run on Linux, macOS, and Windows

## Why this exists

Most search and research workflows leak more metadata than people expect. Open Search gives you a small, auditable, open-source tool that keeps research traffic away from your default network identity and makes unlinkability easier to practice.

Open Search does not promise perfect anonymity. It reduces attribution risk when used carefully with a properly configured proxy, but your browser behavior, target sites, and operational habits still matter.

## Features

- `open-search check-proxy` verifies a local SOCKS5 proxy and reports the visible exit IP
- `open-search search` performs a web search through the proxy
- `open-search fetch` retrieves a page through the proxy
- `--fresh-auth` generates per-request SOCKS credentials for proxies configured with `IsolateSOCKSAuth`
- JSON output is available for scripting
- environment variable support keeps secrets out of shell history

## Install

### 1. Install Python

Open Search targets Python 3.11 or newer.

### 2. Install Tor or another SOCKS5 proxy

See [docs/install.md](docs/install.md) for Linux, macOS, and Windows setup.

### 3. Install Open Search

From a checkout:

```bash
python -m pip install .
```

For development:

```bash
python -m pip install -e .
```

If your OS blocks system-wide package installs, use the included bootstrap helpers:

```bash
./scripts/bootstrap.sh
```

On Windows PowerShell:

```powershell
.\scripts\bootstrap.ps1
```

## Quick start

Check the proxy:

```bash
open-search check-proxy --fresh-auth
```

Run a search:

```bash
open-search search "privacy preserving search workflow" --fresh-auth
```

Fetch a page as readable text:

```bash
open-search fetch "https://example.com" --text --fresh-auth
```

## Common configuration

Open Search accepts either flags or environment variables:

- `OPEN_SEARCH_PROXY`
- `OPEN_SEARCH_SOCKS_USER`
- `OPEN_SEARCH_SOCKS_PASSWORD`
- `OPEN_SEARCH_TIMEOUT`
- `OPEN_SEARCH_USER_AGENT`

Example:

```bash
export OPEN_SEARCH_PROXY="socks5://127.0.0.1:9050"
open-search search "searxng privacy docs" --json
```

## Privacy notes

- Prefer `socks5://` style proxy URLs so DNS is resolved through the proxy transport.
- Use `--fresh-auth` for unrelated tasks.
- Do not mix anonymous research with logged-in identities.
- Expect some sites to block Tor exits or present CAPTCHAs.
- If unlinkability matters, configure Tor with `IsolateSOCKSAuth`.

See [docs/privacy-model.md](docs/privacy-model.md) for a fuller threat-model overview.

## Development

Run tests:

```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

Run the CLI without installing:

```bash
PYTHONPATH=src python -m open_search.cli --help
```

## Roadmap

- additional search providers beyond DuckDuckGo HTML
- optional Tor control-port integration for explicit new-circuit requests
- safer content extraction for heavier pages

## Naming note

The repo uses `open-search` as the project name you requested, but package identifiers avoid colliding with the separately established OpenSearch ecosystem.
