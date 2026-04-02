from __future__ import annotations

import unittest
from unittest.mock import patch

from open_search.models import SearchResult
from open_search.network import RequestOptions
from open_search.service import search


class ServiceTests(unittest.TestCase):
    def test_search_uses_searxng_provider(self) -> None:
        with patch(
            "open_search.service.search_searxng",
            return_value=[SearchResult(rank=1, title="Result", url="https://example.com", provider="searxng")],
        ):
            results = search(
                "example",
                RequestOptions(
                    proxy="socks5://127.0.0.1:9050",
                    timeout=10,
                    user_agent="ua",
                    searxng_base_url="https://search.example",
                ),
                provider="searxng",
            )
        self.assertEqual(results[0].provider, "searxng")
