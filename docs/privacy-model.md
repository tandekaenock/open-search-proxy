# Privacy Model

Open Search is a network privacy tool, not a full anonymity system.

## What it helps with

- keeping research requests off your default network path
- reducing obvious request attribution to your home, office, or cloud IP
- making unrelated searches easier to separate when the proxy supports SOCKS auth isolation

## What it does not solve on its own

- browser fingerprinting
- account-based tracking
- malicious downloads or active content execution
- target sites correlating behavior across requests by page content, cookies, or timing
- operational mistakes such as mixing personal and anonymous workflows

## Recommended practice

- use a dedicated Tor instance or other SOCKS5 proxy for research
- enable `IsolateSOCKSAuth` on Tor where possible
- use `--fresh-auth` between unrelated tasks
- avoid logging into personal accounts from the same anonymity workflow
- prefer text fetches for research when you do not need heavy interactive pages
