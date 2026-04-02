from __future__ import annotations

import unittest

from open_search.text import html_to_text


class TextTests(unittest.TestCase):
    def test_html_to_text_skips_script(self) -> None:
        html = "<html><body><h1>Hello</h1><script>alert(1)</script><p>World</p></body></html>"
        text = html_to_text(html)
        self.assertIn("Hello", text)
        self.assertIn("World", text)
        self.assertNotIn("alert", text)
