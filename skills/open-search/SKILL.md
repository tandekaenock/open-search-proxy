---
name: open-search
description: Use when the user wants anonymous or privacy-aware internet research routed through the local Open Search CLI, typically backed by Tor or another SOCKS5 proxy. This skill tells Codex to use the `open-search` command instead of direct browsing when the environment is configured for it.
---

# Open Search

Use this skill when the user wants research requests to go through the local Open Search CLI instead of direct internet access from the default network path.

## Workflow

1. Verify proxy availability with `open-search check-proxy`.
2. Rotate Tor identity first with `open-search new-circuit` when unlinkability matters and the control port is configured.
3. Search with `open-search search "query"`, using `--provider searxng` when the local config points at a SearXNG instance.
4. Fetch specific pages with `open-search fetch "url" --text` when readable page content is needed.
5. Summarize findings and mention any proxy, provider, or parsing limitations.

## Good defaults

- Use `--fresh-auth` for unrelated tasks.
- Respect `OPEN_SEARCH_PROXY` when it is already configured.
- Respect `open-search.toml` when the repo or machine already has one.
- Prefer `--json` if the output will be parsed by another script.

## Examples

```bash
open-search check-proxy --fresh-auth
open-search new-circuit
open-search search "privacy engineering" --fresh-auth
open-search search "privacy engineering" --provider searxng --fresh-auth
open-search fetch "https://example.com" --text --fresh-auth
```
