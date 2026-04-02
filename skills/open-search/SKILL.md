---
name: open-search
description: Use when the user wants anonymous or privacy-aware internet research routed through the local Open Search CLI, typically backed by Tor or another SOCKS5 proxy. This skill tells Codex to use the `open-search` command instead of direct browsing when the environment is configured for it.
---

# Open Search

Use this skill when the user wants research requests to go through the local Open Search CLI instead of direct internet access from the default network path.

## Workflow

1. Verify proxy availability with `open-search check-proxy`.
2. Search with `open-search search "query"`.
3. Fetch specific pages with `open-search fetch "url" --text` when readable page content is needed.
4. Summarize findings and mention any proxy or parsing limitations.

## Good defaults

- Use `--fresh-auth` for unrelated tasks.
- Respect `OPEN_SEARCH_PROXY` when it is already configured.
- Prefer `--json` if the output will be parsed by another script.

## Examples

```bash
open-search check-proxy --fresh-auth
open-search search "privacy engineering" --fresh-auth
open-search fetch "https://example.com" --text --fresh-auth
```
