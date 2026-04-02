# Install Guide

Open Search needs two things:

1. Python 3.11+
2. A local SOCKS5 proxy, usually Tor

## Linux

### Debian and Ubuntu

Install Tor:

```bash
sudo apt update
sudo apt install tor
```

Start it:

```bash
sudo systemctl enable --now tor
```

The default SOCKS port is usually `9050`.

### Fedora

```bash
sudo dnf install tor
sudo systemctl enable --now tor
```

## macOS

Install Tor with Homebrew:

```bash
brew install tor
brew services start tor
```

The default SOCKS port is usually `9050`.

## Windows

You can use either:

- Tor Browser, which commonly exposes SOCKS on `127.0.0.1:9150` while it is running
- the Tor Expert Bundle or a service installation exposing `127.0.0.1:9050`

After installing Python, install Open Search:

```powershell
py -m pip install .
```

## Development bootstrap

On Linux or macOS:

```bash
./scripts/bootstrap.sh
```

On Windows PowerShell:

```powershell
.\scripts\bootstrap.ps1
```

## Verifying the proxy

Once Tor or another SOCKS5 proxy is running:

```bash
open-search check-proxy --fresh-auth
```

If you use Tor Browser on Windows:

```powershell
open-search check-proxy --proxy socks5://127.0.0.1:9150 --fresh-auth
```

## Tor isolation

If you want `--fresh-auth` to produce separate isolation buckets, configure your Tor `SocksPort` with `IsolateSOCKSAuth`.

Example `torrc` line:

```text
SocksPort 9050 IsolateSOCKSAuth
```

Restart Tor after changing the configuration.

## Tor control port

If you want `open-search new-circuit`, also enable the Tor control port. A common `torrc` setup looks like:

```text
ControlPort 9051
HashedControlPassword <your hashed password>
```

Then set the password in `open-search.toml` or the `OPEN_SEARCH_TOR_CONTROL_PASSWORD` environment variable.
