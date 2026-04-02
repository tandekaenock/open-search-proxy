from __future__ import annotations

import json

from .models import CircuitRotationReport, ProxyReport, SearchResult
from .network import RequestOptions, fetch_url
from .providers import search_duckduckgo_html, search_searxng
from .text import html_to_text
from .tor import new_tor_circuit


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
    providers = {
        "duckduckgo-html": search_duckduckgo_html,
        "searxng": search_searxng,
    }
    try:
        provider_impl = providers[provider]
    except KeyError as exc:
        raise ValueError(f"Unsupported provider: {provider}") from exc
    return provider_impl(query, options, limit=limit)


def fetch(url: str, options: RequestOptions, *, text_only: bool = False) -> str:
    response, _ = fetch_url(url, options)
    if text_only:
        return html_to_text(response.text)
    return response.text


def dumps_json(value) -> str:
    return json.dumps(value, indent=2, sort_keys=True)


def rotate_circuit(control_host: str, control_port: int, password: str | None = None) -> CircuitRotationReport:
    return new_tor_circuit(control_host, control_port, password=password)
