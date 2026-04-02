from __future__ import annotations

import unittest
from unittest.mock import patch

from open_search.tor import new_tor_circuit


class TorTests(unittest.TestCase):
    def test_new_tor_circuit_success(self) -> None:
        fake_socket = self._build_socket(["250 OK\r\n", "250 OK\r\n"])
        with patch("open_search.tor.socket.create_connection", return_value=fake_socket):
            report = new_tor_circuit("127.0.0.1", 9051)
        self.assertTrue(report.success)
        self.assertEqual(report.signal, "NEWNYM")

    @staticmethod
    def _build_socket(responses: list[str]):
        class FakeSocket:
            def __init__(self):
                self.responses = [item.encode("utf-8") for item in responses]

            def __enter__(self):
                return self

            def __exit__(self, exc_type, exc, tb):
                return False

            def recv(self, _size):
                return self.responses.pop(0)

            def sendall(self, _payload):
                return None

        return FakeSocket()
