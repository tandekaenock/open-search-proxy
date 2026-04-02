from __future__ import annotations

import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from open_search import cli
from open_search.models import CircuitRotationReport, ProxyReport, SearchResult


class CLITests(unittest.TestCase):
    def test_search_json_output(self) -> None:
        with patch(
            "open_search.cli.search",
            return_value=[SearchResult(rank=1, title="Example", url="https://example.com", snippet="Snippet")],
        ):
            buffer = io.StringIO()
            with redirect_stdout(buffer):
                exit_code = cli.main(["search", "example", "--json"])
        self.assertEqual(exit_code, 0)
        self.assertIn('"title": "Example"', buffer.getvalue())

    def test_check_proxy_text_output(self) -> None:
        with patch(
            "open_search.cli.check_proxy",
            return_value=ProxyReport(proxy="socks5://127.0.0.1:9050", auth_mode="fresh", ip="1.2.3.4", is_tor=True),
        ):
            buffer = io.StringIO()
            with redirect_stdout(buffer):
                exit_code = cli.main(["check-proxy"])
        self.assertEqual(exit_code, 0)
        self.assertIn("Tor exit: True", buffer.getvalue())

    def test_new_circuit_json_output(self) -> None:
        with patch(
            "open_search.cli.rotate_circuit",
            return_value=CircuitRotationReport(
                control_host="127.0.0.1",
                control_port=9051,
                signal="NEWNYM",
                success=True,
                message="Tor accepted the NEWNYM signal.",
            ),
        ):
            buffer = io.StringIO()
            with redirect_stdout(buffer):
                exit_code = cli.main(["new-circuit", "--json"])
        self.assertEqual(exit_code, 0)
        self.assertIn('"success": true', buffer.getvalue())
