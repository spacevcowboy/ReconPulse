# ReconPulse

ReconPulse is a command-line reconnaissance utility written in Python. Given a target, it:

1. Resolves the hostname to an IP address.
2. Requests the target over HTTPS, falling back to HTTP, and reports four common security headers.
3. Runs a fast Nmap service and version scan on the top 100 ports.

It is a single script with no external services, and it's meant as a first-pass overview before deeper testing.

## Requirements

- Python 3.8 or later
- [Nmap](https://nmap.org/download) installed and available on your PATH
- The `requests` package

## Installation

```bash
git clone https://github.com/spacevcowboy/ReconPulse.git
cd ReconPulse
pip install -r requirements.txt
```

## Usage

```bash
python3 recon.py -t <target>
```

Examples:

```bash
python3 recon.py -t scanme.nmap.org
python3 recon.py -t 192.168.56.101
```

## What it checks

| Check | Method | Notes |
|---|---|---|
| Name resolution | `socket.gethostbyname` | IPv4 only |
| HTTP headers | `requests`, HTTPS first, then HTTP | Reports `Server`, `Strict-Transport-Security`, `Content-Security-Policy`, `X-Frame-Options` |
| Services | `nmap -T4 -F -sV` | Top 100 ports with version detection |

## Limitations

- Name resolution covers IPv4 addresses only and doesn't query other DNS record types (MX, TXT, NS).
- The header check looks for four headers. It does not evaluate their values.
- Results depend on Nmap's detection and on whether the target responds.
- The scan is intentionally fast and shallow.

## Legal and ethical use

Use ReconPulse only against systems you own or have explicit written permission to test. The author is not responsible for misuse.

## Project status

This is a learning project. Planned improvements include DNS record checks, JSON output, and unit tests.
