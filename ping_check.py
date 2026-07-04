"""
ping_check.py
-------------
Pings a list of hosts and reports which ones are reachable.
Useful for quick network diagnostics — identifying downed servers or connectivity issues.

No external dependencies required.
"""

import subprocess
import platform
import datetime


# Add or remove hosts from this list as needed
HOSTS = [
    "8.8.8.8",        # Google DNS
    "1.1.1.1",        # Cloudflare DNS
    "google.com",
    "github.com",
]


def ping(host):
    """
    Pings a single host and returns True if reachable.
    Uses the correct flag for Windows (-n) vs Linux/Mac (-c).
    """
    param = "-n" if platform.system().lower() == "windows" else "-c"
    command = ["ping", param, "1", host]

    result = subprocess.run(
        command,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )
    return result.returncode == 0


def main():
    print(f"\nNetwork Connectivity Check -- {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"\n{'Host':<25} {'Status'}")
    print("-" * 35)

    all_up = True
    for host in HOSTS:
        status = "UP" if ping(host) else "DOWN"
        if status == "DOWN":
            all_up = False
        indicator = "OK" if status == "UP" else "!!"
        print(f"  [{indicator}]  {host:<20} {status}")

    print()
    if all_up:
        print("  All hosts reachable.")
    else:
        print("  One or more hosts are unreachable. Check network or firewall settings.")
    print()


if __name__ == "__main__":
    main()
