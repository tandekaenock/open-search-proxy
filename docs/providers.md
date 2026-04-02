# Providers

Open Search currently supports these search providers:

## `duckduckgo-html`

- works without API keys
- uses DuckDuckGo's HTML endpoint
- good default when you want broad web results with a minimal setup

Example:

```bash
open-search search "tor control port" --provider duckduckgo-html
```

## `searxng`

- uses a SearXNG instance returning JSON
- useful when you run your own metasearch instance or trust a specific one
- requires a base URL

Set the instance with either:

- `OPEN_SEARCH_SEARXNG_BASE_URL`
- `[providers.searxng].base_url` in `open-search.toml`

Example:

```bash
open-search search "privacy engineering" --provider searxng
```

Choose an instance you control or trust. The provider changes where your query ultimately lands, even though the request path from Open Search still goes through your configured SOCKS proxy.
