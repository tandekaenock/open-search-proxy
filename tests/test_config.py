from __future__ import annotations

import os
from pathlib import Path
import tempfile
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

    def test_load_runtime_config_from_toml(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            config_path = Path(temp_dir) / "open-search.toml"
            config_path.write_text(
                "\n".join(
                    [
                        "[network]",
                        'proxy = "socks5://127.0.0.1:9150"',
                        "timeout = 12",
                        "",
                        "[search]",
                        'provider = "searxng"',
                        "",
                        "[providers.searxng]",
                        'base_url = "https://search.example"',
                        "",
                        "[tor]",
                        'control_host = "127.0.0.1"',
                        "control_port = 9151",
                        'control_password = "secret"',
                    ]
                ),
                encoding="utf-8",
            )
            config = load_runtime_config(config_path)
        self.assertEqual(config.proxy, "socks5://127.0.0.1:9150")
        self.assertEqual(config.timeout, 12.0)
        self.assertEqual(config.provider, "searxng")
        self.assertEqual(config.searxng_base_url, "https://search.example")
        self.assertEqual(config.tor_control_port, 9151)
        self.assertEqual(config.tor_control_password, "secret")
