from __future__ import annotations

import uuid
from dataclasses import dataclass

import httpx


@dataclass(slots=True)
class RequestOptions:
    proxy: str
    timeout: float
    user_agent: str
    provider: str = "duckduckgo-html"
    socks_user: str | None = None
    socks_password: str | None = None
    fresh_auth: bool = False
    searxng_base_url: str | None = None


def _proxy_with_auth(options: RequestOptions) -> tuple[str, str]:
    username = options.socks_user
    password = options.socks_password

    if options.fresh_auth:
        username = f"u-{uuid.uuid4().hex}"
        password = f"p-{uuid.uuid4().hex}"

    if username is None and password is None:
        return options.proxy, "none"

    auth_mode = "fresh" if options.fresh_auth else "static"
    parsed = httpx.URL(options.proxy)
    proxy_url = parsed.copy_with(username=username, password=password)
    return str(proxy_url), auth_mode


def build_headers(user_agent: str) -> dict[str, str]:
    return {
        "User-Agent": user_agent,
        "Accept-Language": "en-US,en;q=0.8",
    }


def fetch_url(url: str, options: RequestOptions, *, follow_redirects: bool = True) -> tuple[httpx.Response, str]:
    proxy, auth_mode = _proxy_with_auth(options)
    with httpx.Client(
        proxy=proxy,
        timeout=options.timeout,
        headers=build_headers(options.user_agent),
        follow_redirects=follow_redirects,
        trust_env=False,
    ) as client:
        response = client.get(url)
        response.raise_for_status()
        return response, auth_mode
