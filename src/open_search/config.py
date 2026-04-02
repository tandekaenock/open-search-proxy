from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path
import tomllib


DEFAULT_PROXY = "socks5://127.0.0.1:9050"
DEFAULT_TIMEOUT = 45.0
DEFAULT_PROVIDER = "duckduckgo-html"
DEFAULT_USER_AGENT = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/122.0 Safari/537.36"
)
DEFAULT_TOR_CONTROL_HOST = "127.0.0.1"
DEFAULT_TOR_CONTROL_PORT = 9051


@dataclass(slots=True)
class RuntimeConfig:
    proxy: str = DEFAULT_PROXY
    timeout: float = DEFAULT_TIMEOUT
    provider: str = DEFAULT_PROVIDER
    user_agent: str = DEFAULT_USER_AGENT
    socks_user: str | None = None
    socks_password: str | None = None
    searxng_base_url: str | None = None
    tor_control_host: str = DEFAULT_TOR_CONTROL_HOST
    tor_control_port: int = DEFAULT_TOR_CONTROL_PORT
    tor_control_password: str | None = None


def default_config_path() -> Path:
    return Path.cwd() / "open-search.toml"


def _read_config_file(path: Path | None) -> dict[str, object]:
    if path is None or not path.exists():
        return {}
    with path.open("rb") as handle:
        payload = tomllib.load(handle)
    if not isinstance(payload, dict):
        return {}
    return payload


def _coerce_float(value: object, default: float) -> float:
    if value in (None, ""):
        return default
    return float(value)


def _coerce_int(value: object, default: int) -> int:
    if value in (None, ""):
        return default
    return int(value)


def _lookup(payload: dict[str, object], *keys: str) -> object:
    current: object = payload
    for key in keys:
        if not isinstance(current, dict):
            return None
        current = current.get(key)
    return current


def load_runtime_config(config_path: str | Path | None = None) -> RuntimeConfig:
    path = Path(config_path) if config_path else default_config_path()
    payload = _read_config_file(path)

    return RuntimeConfig(
        proxy=os.environ.get("OPEN_SEARCH_PROXY") or str(_lookup(payload, "network", "proxy") or DEFAULT_PROXY),
        timeout=_coerce_float(
            os.environ.get("OPEN_SEARCH_TIMEOUT") or _lookup(payload, "network", "timeout"),
            DEFAULT_TIMEOUT,
        ),
        provider=os.environ.get("OPEN_SEARCH_PROVIDER") or str(
            _lookup(payload, "search", "provider") or DEFAULT_PROVIDER
        ),
        user_agent=os.environ.get("OPEN_SEARCH_USER_AGENT")
        or str(_lookup(payload, "network", "user_agent") or DEFAULT_USER_AGENT),
        socks_user=os.environ.get("OPEN_SEARCH_SOCKS_USER") or _lookup(payload, "network", "socks_user"),
        socks_password=os.environ.get("OPEN_SEARCH_SOCKS_PASSWORD")
        or _lookup(payload, "network", "socks_password"),
        searxng_base_url=os.environ.get("OPEN_SEARCH_SEARXNG_BASE_URL")
        or _lookup(payload, "providers", "searxng", "base_url"),
        tor_control_host=os.environ.get("OPEN_SEARCH_TOR_CONTROL_HOST")
        or str(_lookup(payload, "tor", "control_host") or DEFAULT_TOR_CONTROL_HOST),
        tor_control_port=_coerce_int(
            os.environ.get("OPEN_SEARCH_TOR_CONTROL_PORT") or _lookup(payload, "tor", "control_port"),
            DEFAULT_TOR_CONTROL_PORT,
        ),
        tor_control_password=os.environ.get("OPEN_SEARCH_TOR_CONTROL_PASSWORD")
        or _lookup(payload, "tor", "control_password"),
    )
