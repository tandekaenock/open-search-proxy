from __future__ import annotations

import json

from .models import ProxyReport, SearchResult
from .network import RequestOptions, fetch_url
from .providers import search_duckduckgo_html
from .text import html_to_text


def check_proxy(options: RequestOptions) -> ProxyReport:
    response, auth_mode = fetch_url("https://check.torproject.org/api/ip", options)
    payload = response.json()
    return ProxyReport(
        proxy=options.proxy,
        auth_mode=auth_mode,
        ip=payload.get("IP"),
        is_tor=payload.get("IsTor"),
    )


def search(query: str, options: RequestOptions, *, limit: int = 10, provider: str = "duckduckgo-html") -> list[SearchResult]:
    if provider != "duckduckgo-html":
        raise ValueError(f"Unsupported provider: {provider}")
    return search_duckduckgo_html(query, options, limit=limit)


def fetch(url: str, options: RequestOptions, *, text_only: bool = False) -> str:
    response, _ = fetch_url(url, options)
    if text_only:
        return html_to_text(response.text)
    return response.text


def dumps_json(value) -> str:
    return json.dumps(value, indent=2, sort_keys=True)
