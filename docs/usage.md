# Usage

## Check the proxy

```bash
open-search check-proxy --json
```

## Search

```bash
open-search search "threat modeling tor socks auth isolation" --limit 5
```

JSON output:

```bash
open-search search "privacy engineering research methods" --json
```

## Fetch a page

HTML output:

```bash
open-search fetch "https://example.com"
```

Readable text:

```bash
open-search fetch "https://example.com" --text
```

## Environment variables

```bash
export OPEN_SEARCH_PROXY="socks5://127.0.0.1:9050"
export OPEN_SEARCH_TIMEOUT="45"
```

On PowerShell:

```powershell
$env:OPEN_SEARCH_PROXY = "socks5://127.0.0.1:9150"
```
