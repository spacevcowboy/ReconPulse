#!/usr/bin/env python3
"""ReconPulse: a small reconnaissance utility for authorized targets."""
import argparse
import shutil
import socket
import subprocess
import sys
from datetime import datetime

import requests

TIMEOUT = 5  # seconds for each HTTP request
HEADERS_TO_CHECK = [
    "Server",
    "Strict-Transport-Security",
    "Content-Security-Policy",
    "X-Frame-Options",
]


def banner():
    print("ReconPulse v1.0 - Automated Recon & Footprinting Utility")
    print("Only scan systems you are authorized to test.\n")


def resolve_target(target):
    try:
        ip = socket.gethostbyname(target)
    except socket.gaierror:
        print(f"[!] Error: unable to resolve {target}")
        sys.exit(1)
    print(f"[+] Target resolved: {target} -> {ip}")
    return ip


def http_audit(target):
    print("\n--- [ HTTP Headers & Security Audit ] ---")
    for scheme in ("https", "http"):
        url = f"{scheme}://{target}"
        try:
            response = requests.get(url, timeout=TIMEOUT)
        except requests.exceptions.RequestException as exc:
            print(f"[!] {url} failed: {exc.__class__.__name__}")
            continue

        print(f"[+] Responded at {url} (status {response.status_code})")
        for header in HEADERS_TO_CHECK:
            value = response.headers.get(header, "Not present")
            print(f"    - {header}: {value}")
        return

    print("[!] Neither HTTPS nor HTTP responded.")


def run_nmap(ip):
    print("\n--- [ Nmap Service Scan ] ---")
    if shutil.which("nmap") is None:
        print("[!] Nmap was not found on PATH. Install it to enable the port scan.")
        return

    # -T4: faster timing template, -F: top 100 ports, -sV: service/version detection
    command = ["nmap", "-T4", "-F", "-sV", ip]
    print("[*] Running fast service scan on the top 100 ports...")
    try:
        result = subprocess.run(command, capture_output=True, text=True, check=True)
    except subprocess.CalledProcessError as exc:
        print(f"[!] Nmap exited with an error: {exc.stderr.strip() or exc}")
        return
    print(result.stdout)


def main():
    parser = argparse.ArgumentParser(description="ReconPulse: automated reconnaissance")
    parser.add_argument(
        "-t", "--target", required=True,
        help="Target domain or IP address (e.g., scanme.nmap.org)",
    )
    args = parser.parse_args()

    banner()
    start = datetime.now()

    ip = resolve_target(args.target)
    http_audit(args.target)
    run_nmap(ip)

    print(f"\n[+] Recon completed in {datetime.now() - start}")


if __name__ == "__main__":
    main()
