"""A small cross-platform command-line network connectivity checker."""

import argparse
import platform
import socket
import subprocess
import sys


def check_dns(host: str) -> tuple[bool, str]:
    """Resolve a hostname and return its IPv4 address when available."""
    try:
        address = socket.gethostbyname(host)
        return True, address
    except (socket.gaierror, UnicodeError):
        return False, "DNS lookup failed"


def check_ping(host: str, timeout: float = 3.0) -> tuple[bool, str]:
    """Send one ping without invoking a shell; works on Windows and Unix."""
    flag = "-n" if platform.system().lower() == "windows" else "-c"
    command = ["ping", flag, "1", host]
    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
        )
    except FileNotFoundError:
        return False, "The ping command is not installed or not on PATH"
    except subprocess.TimeoutExpired:
        return False, f"No ping response within {timeout:g} seconds"
    return result.returncode == 0, "Ping successful" if result.returncode == 0 else "Ping failed"


def diagnose(host: str, timeout: float = 3.0) -> int:
    """Print DNS and ping results. Return 0 when both checks pass."""
    if not host or any(ch.isspace() for ch in host):
        print("Please enter a valid hostname or IP address.")
        return 2

    print(f"Network check for: {host}")
    dns_ok, dns_message = check_dns(host)
    print(f"DNS:  {'OK' if dns_ok else 'FAIL'} — {dns_message}")

    ping_ok, ping_message = check_ping(host, timeout)
    print(f"Ping: {'OK' if ping_ok else 'FAIL'} — {ping_message}")
    return 0 if dns_ok and ping_ok else 1


def main() -> int:
    parser = argparse.ArgumentParser(description="Check DNS resolution and ping reachability.")
    parser.add_argument("host", help="hostname or IP address to check")
    parser.add_argument("--timeout", type=float, default=3.0, help="ping timeout in seconds (default: 3)")
    args = parser.parse_args()
    if args.timeout <= 0:
        parser.error("--timeout must be greater than zero")
    return diagnose(args.host, args.timeout)


if __name__ == "__main__":
    sys.exit(main())
