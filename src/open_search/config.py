from __future__ import annotations

import os
from dataclasses import dataclass


DEFAULT_PROXY = "socks5://127.0.0.1:9050"
DEFAULT_TIMEOUT = 45.0
DEFAULT_USER_AGENT = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/122.0 Safari/537.36"
)


@dataclass(slots=True)
class RuntimeConfig:
    proxy: str = DEFAULT_PROXY
    timeout: float = DEFAULT_TIMEOUT
    user_agent: str = DEFAULT_USER_AGENT
    socks_user: str | None = None
    socks_password: str | None = None


def load_runtime_config() -> RuntimeConfig:
    timeout_value = os.environ.get("OPEN_SEARCH_TIMEOUT")
    timeout = DEFAULT_TIMEOUT
    if timeout_value:
        timeout = float(timeout_value)

    return RuntimeConfig(
        proxy=os.environ.get("OPEN_SEARCH_PROXY", DEFAULT_PROXY),
        timeout=timeout,
        user_agent=os.environ.get("OPEN_SEARCH_USER_AGENT", DEFAULT_USER_AGENT),
        socks_user=os.environ.get("OPEN_SEARCH_SOCKS_USER"),
        socks_password=os.environ.get("OPEN_SEARCH_SOCKS_PASSWORD"),
    )
