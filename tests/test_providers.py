from __future__ import annotations

import unittest

from open_search.providers import DuckDuckGoHTMLParser


class ProviderTests(unittest.TestCase):
    def test_duckduckgo_parser(self) -> None:
        document = """
        <html><body>
        <a class="result__a" href="/l/?uddg=https%3A%2F%2Fexample.com">Example Result</a>
        <a class="result__snippet">Example snippet text.</a>
        </body></html>
        """
        parser = DuckDuckGoHTMLParser(limit=5)
        parser.feed(document)
        parser.close()
        self.assertEqual(len(parser.results), 1)
        self.assertEqual(parser.results[0].title, "Example Result")
        self.assertEqual(parser.results[0].url, "https://example.com")
        self.assertEqual(parser.results[0].snippet, "Example snippet text.")
