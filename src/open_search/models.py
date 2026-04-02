from __future__ import annotations

from dataclasses import asdict, dataclass


@dataclass(slots=True)
class SearchResult:
    rank: int
    title: str
    url: str
    snippet: str = ""
    provider: str = ""

    def to_dict(self) -> dict[str, object]:
        return asdict(self)


@dataclass(slots=True)
class ProxyReport:
    proxy: str
    auth_mode: str
    ip: str | None
    is_tor: bool | None

    def to_dict(self) -> dict[str, object]:
        return asdict(self)


@dataclass(slots=True)
class CircuitRotationReport:
    control_host: str
    control_port: int
    signal: str
    success: bool
    message: str

    def to_dict(self) -> dict[str, object]:
        return asdict(self)
