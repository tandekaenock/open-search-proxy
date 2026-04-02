from __future__ import annotations

import argparse
import sys

import httpx

from . import __version__
from .config import load_runtime_config
from .service import check_proxy, dumps_json, fetch, rotate_circuit, search
from .network import RequestOptions


def add_shared_options(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--proxy", help="SOCKS5 proxy URL, for example socks5://127.0.0.1:9050")
    parser.add_argument("--user", help="SOCKS username")
    parser.add_argument("--password", help="SOCKS password")
    parser.add_argument("--fresh-auth", action="store_true", help="Generate fresh SOCKS auth per request")
    parser.add_argument("--timeout", type=float, help="Network timeout in seconds")
    parser.add_argument("--user-agent", help="Override the User-Agent header")
    parser.add_argument("--config", help="Path to open-search.toml")
    parser.add_argument("--json", action="store_true", help="Print JSON output")


def build_request_options(args: argparse.Namespace) -> RequestOptions:
    config = load_runtime_config(getattr(args, "config", None))
    return RequestOptions(
        proxy=args.proxy or config.proxy,
        timeout=args.timeout or config.timeout,
        provider=getattr(args, "provider", None) or config.provider,
        user_agent=args.user_agent or config.user_agent,
        socks_user=args.user or config.socks_user,
        socks_password=args.password or config.socks_password,
        fresh_auth=args.fresh_auth,
        searxng_base_url=config.searxng_base_url,
    )


def handle_check_proxy(args: argparse.Namespace) -> int:
    report = check_proxy(build_request_options(args))
    if args.json:
        print(dumps_json(report.to_dict()))
        return 0

    print(f"Proxy: {report.proxy}")
    print(f"Auth mode: {report.auth_mode}")
    print(f"IP: {report.ip or 'unknown'}")
    print(f"Tor exit: {report.is_tor}")
    return 0


def handle_search(args: argparse.Namespace) -> int:
    options = build_request_options(args)
    results = search(args.query, options, limit=args.limit, provider=args.provider or options.provider)
    if args.json:
        print(dumps_json([result.to_dict() for result in results]))
        return 0

    for result in results:
        print(f"{result.rank}. {result.title}")
        print(result.url)
        if result.snippet:
            print(result.snippet)
        print()
    return 0


def handle_fetch(args: argparse.Namespace) -> int:
    content = fetch(args.url, build_request_options(args), text_only=args.text)
    if args.json:
        print(dumps_json({"url": args.url, "text": content} if args.text else {"url": args.url, "html": content}))
        return 0

    print(content)
    return 0


def handle_new_circuit(args: argparse.Namespace) -> int:
    config = load_runtime_config(getattr(args, "config", None))
    report = rotate_circuit(
        control_host=args.control_host or config.tor_control_host,
        control_port=args.control_port or config.tor_control_port,
        password=args.control_password or config.tor_control_password,
    )
    if args.json:
        print(dumps_json(report.to_dict()))
        return 0 if report.success else 1

    print(f"Control host: {report.control_host}")
    print(f"Control port: {report.control_port}")
    print(f"Signal: {report.signal}")
    print(report.message)
    return 0 if report.success else 1


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="open-search",
        description="Privacy-aware web research through Tor or another SOCKS5 proxy.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    subparsers = parser.add_subparsers(dest="command", required=True)

    proxy_parser = subparsers.add_parser("check-proxy", help="Verify the configured proxy")
    add_shared_options(proxy_parser)
    proxy_parser.set_defaults(handler=handle_check_proxy)

    search_parser = subparsers.add_parser("search", help="Search via the configured proxy")
    search_parser.add_argument("query", help="Search query")
    search_parser.add_argument("--limit", type=int, default=10, help="Maximum number of results")
    search_parser.add_argument(
        "--provider",
        help="Search provider, for example duckduckgo-html or searxng",
    )
    add_shared_options(search_parser)
    search_parser.set_defaults(handler=handle_search)

    fetch_parser = subparsers.add_parser("fetch", help="Fetch a page via the configured proxy")
    fetch_parser.add_argument("url", help="Page URL")
    fetch_parser.add_argument("--text", action="store_true", help="Extract readable text from HTML")
    add_shared_options(fetch_parser)
    fetch_parser.set_defaults(handler=handle_fetch)

    circuit_parser = subparsers.add_parser("new-circuit", help="Request a fresh Tor circuit over the control port")
    circuit_parser.add_argument("--control-host", help="Tor control host")
    circuit_parser.add_argument("--control-port", type=int, help="Tor control port")
    circuit_parser.add_argument("--control-password", help="Tor control password")
    circuit_parser.add_argument("--config", help="Path to open-search.toml")
    circuit_parser.add_argument("--json", action="store_true", help="Print JSON output")
    circuit_parser.set_defaults(handler=handle_new_circuit)
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return args.handler(args)
    except httpx.HTTPError as exc:
        sys.stderr.write(f"Network error: {exc}\n")
        return 1
    except ValueError as exc:
        sys.stderr.write(f"Error: {exc}\n")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
