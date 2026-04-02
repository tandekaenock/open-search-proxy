from __future__ import annotations

import socket

from .models import CircuitRotationReport


def _read_reply(sock: socket.socket) -> list[str]:
    lines: list[str] = []
    while True:
        chunk = sock.recv(4096)
        if not chunk:
            break
        text = chunk.decode("utf-8", errors="replace")
        for line in text.splitlines():
            if line:
                lines.append(line)
        if lines and len(lines[-1]) >= 4 and lines[-1][3] == " ":
            break
    return lines


def _send_command(sock: socket.socket, command: str) -> list[str]:
    sock.sendall(command.encode("utf-8"))
    return _read_reply(sock)


def _is_ok(lines: list[str]) -> bool:
    return bool(lines) and lines[-1].startswith("250")


def new_tor_circuit(host: str, port: int, password: str | None = None) -> CircuitRotationReport:
    with socket.create_connection((host, port), timeout=10) as sock:
        if password:
            auth = _send_command(sock, f'AUTHENTICATE "{password}"\r\n')
        else:
            auth = _send_command(sock, "AUTHENTICATE\r\n")
        if not _is_ok(auth):
            return CircuitRotationReport(
                control_host=host,
                control_port=port,
                signal="NEWNYM",
                success=False,
                message="Authentication failed against the Tor control port.",
            )

        response = _send_command(sock, "SIGNAL NEWNYM\r\n")
        if not _is_ok(response):
            return CircuitRotationReport(
                control_host=host,
                control_port=port,
                signal="NEWNYM",
                success=False,
                message="Tor rejected the NEWNYM signal.",
            )

    return CircuitRotationReport(
        control_host=host,
        control_port=port,
        signal="NEWNYM",
        success=True,
        message="Tor accepted the NEWNYM signal.",
    )
