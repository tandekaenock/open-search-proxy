from __future__ import annotations

import html
import json
from html.parser import HTMLParser
from urllib.parse import parse_qs, quote_plus, unquote, urljoin, urlparse

from .models import SearchResult
from .network import RequestOptions, fetch_url


class DuckDuckGoHTMLParser(HTMLParser):
    def __init__(self, limit: int) -> None:
        super().__init__()
        self.limit = limit
        self.results: list[SearchResult] = []
        self._capture_title = False
        self._capture_snippet = False
        self._title_parts: list[str] = []
        self._snippet_parts: list[str] = []
        self._href: str | None = None
        self._pending_result = False

    def handle_starttag(self, tag: str, attrs) -> None:
        if len(self.results) >= self.limit:
            return

        attributes = dict(attrs)
        classes = set(attributes.get("class", "").split())

        if tag == "a" and "result__a" in classes:
            self._capture_title = True
            self._title_parts = []
            self._snippet_parts = []
            self._href = self._extract_target(attributes.get("href", ""))
            self._pending_result = True
            return

        if tag == "a" and "result__snippet" in classes and self._pending_result:
            self._capture_snippet = True

    def handle_endtag(self, tag: str) -> None:
        if tag == "a" and self._capture_title:
            self._capture_title = False
            return

        if tag == "a" and self._capture_snippet:
            self._capture_snippet = False
            self._flush_result()

    def handle_data(self, data: str) -> None:
        if self._capture_title:
            self._title_parts.append(data)
        elif self._capture_snippet:
            self._snippet_parts.append(data)

    def close(self) -> None:
        super().close()
        self._flush_result()

    def _flush_result(self) -> None:
        if not self._pending_result or len(self.results) >= self.limit:
            return

        title = " ".join(" ".join(self._title_parts).split())
        snippet = " ".join(" ".join(self._snippet_parts).split())
        if title and self._href:
            self.results.append(
                SearchResult(
                    rank=len(self.results) + 1,
                    title=html.unescape(title),
                    url=self._href,
                    snippet=html.unescape(snippet),
                    provider="duckduckgo-html",
                )
            )
        self._pending_result = False
        self._title_parts = []
        self._snippet_parts = []
        self._href = None

    @staticmethod
    def _extract_target(href: str) -> str:
        parsed = urlparse(html.unescape(href))
        query = parse_qs(parsed.query)
        if "uddg" in query and query["uddg"]:
            return unquote(query["uddg"][0])
        return html.unescape(href)


def search_duckduckgo_html(query: str, options: RequestOptions, *, limit: int = 10) -> list[SearchResult]:
    encoded_query = quote_plus(query)
    url = f"https://html.duckduckgo.com/html/?q={encoded_query}"
    response, _ = fetch_url(url, options)
    parser = DuckDuckGoHTMLParser(limit=limit)
    parser.feed(response.text)
    parser.close()
    return parser.results


def search_searxng(query: str, options: RequestOptions, *, limit: int = 10) -> list[SearchResult]:
    if not options.searxng_base_url:
        raise ValueError("The searxng provider requires a base URL. Set OPEN_SEARCH_SEARXNG_BASE_URL or use open-search.toml.")

    base_url = options.searxng_base_url.rstrip("/") + "/"
    url = urljoin(base_url, "search")
    response, _ = fetch_url(
        f"{url}?q={quote_plus(query)}&format=json&language=en-US&safesearch=0",
        options,
    )
    payload = json.loads(response.text)
    results: list[SearchResult] = []
    for index, item in enumerate(payload.get("results", []), start=1):
        if index > limit:
            break
        results.append(
            SearchResult(
                rank=index,
                title=str(item.get("title") or item.get("url") or "Untitled result"),
                url=str(item.get("url") or ""),
                snippet=str(item.get("content") or ""),
                provider="searxng",
            )
        )
    return results
