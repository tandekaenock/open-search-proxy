from __future__ import annotations

import os
import unittest
from unittest.mock import patch

from open_search.config import load_runtime_config


class ConfigTests(unittest.TestCase):
    def test_load_runtime_config_from_env(self) -> None:
        with patch.dict(
            os.environ,
            {
                "OPEN_SEARCH_PROXY": "socks5://127.0.0.1:9150",
                "OPEN_SEARCH_TIMEOUT": "12",
                "OPEN_SEARCH_USER_AGENT": "TestAgent",
                "OPEN_SEARCH_SOCKS_USER": "user",
                "OPEN_SEARCH_SOCKS_PASSWORD": "pass",
            },
            clear=False,
        ):
            config = load_runtime_config()
        self.assertEqual(config.proxy, "socks5://127.0.0.1:9150")
        self.assertEqual(config.timeout, 12.0)
        self.assertEqual(config.user_agent, "TestAgent")
        self.assertEqual(config.socks_user, "user")
        self.assertEqual(config.socks_password, "pass")
