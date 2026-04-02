from __future__ import annotations

import unittest
from unittest.mock import patch

from open_search.network import RequestOptions, _proxy_with_auth, fetch_url


class NetworkTests(unittest.TestCase):
    def test_proxy_with_static_auth(self) -> None:
        proxy, mode = _proxy_with_auth(
            RequestOptions(
                proxy="socks5://127.0.0.1:9050",
                timeout=30,
                user_agent="ua",
                socks_user="user",
                socks_password="pass",
            )
        )
        self.assertEqual(mode, "static")
        self.assertIn("user:pass@", proxy)

    def test_fetch_url_uses_httpx_client(self) -> None:
        fake_response = self._build_fake_response()
        fake_client = self._build_fake_client(fake_response)
        with patch("open_search.network.httpx.Client", return_value=fake_client):
            response, auth_mode = fetch_url(
                "https://example.com",
                RequestOptions(proxy="socks5://127.0.0.1:9050", timeout=30, user_agent="ua"),
            )
        self.assertIs(response, fake_response)
        self.assertEqual(auth_mode, "none")
        self.assertEqual(fake_client.requested_url, "https://example.com")

    @staticmethod
    def _build_fake_client(fake_response):
        class FakeClient:
            def __init__(self):
                self.requested_url = None

            def __enter__(self):
                return self

            def __exit__(self, exc_type, exc, tb):
                return False

            def get(self, url):
                self.requested_url = url
                return fake_response

        return FakeClient()

    @staticmethod
    def _build_fake_response():
        class FakeResponse:
            def raise_for_status(self) -> None:
                return None

        return FakeResponse()
