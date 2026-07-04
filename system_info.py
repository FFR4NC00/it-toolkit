"""
system_info.py
--------------
Collects and displays key system information for IT triage purposes.
Useful for quickly assessing a machine's hardware and OS state before troubleshooting.

Requirements: pip install psutil
"""

import platform
import psutil
import datetime


def get_os_info():
    """Returns basic operating system details."""
    return {
        "OS": platform.system(),
        "Version": platform.version(),
        "Release": platform.release(),
        "Machine": platform.machine(),
        "Hostname": platform.node(),
    }


def get_cpu_info():
    """Returns CPU usage and core count."""
    return {
        "Physical Cores": psutil.cpu_count(logical=False),
        "Logical Cores": psutil.cpu_count(logical=True),
        "Current Usage": f"{psutil.cpu_percent(interval=1)}%",
    }


def get_memory_info():
    """Returns total, used, and available RAM."""
    mem = psutil.virtual_memory()
    return {
        "Total RAM": f"{mem.total / (1024 ** 3):.2f} GB",
        "Used": f"{mem.used / (1024 ** 3):.2f} GB",
        "Available": f"{mem.available / (1024 ** 3):.2f} GB",
        "Usage": f"{mem.percent}%",
    }


def get_disk_info():
    """Returns disk usage for all mounted partitions."""
    disks = []
    for partition in psutil.disk_partitions():
        try:
            usage = psutil.disk_usage(partition.mountpoint)
            disks.append({
                "Drive": partition.device,
                "Total": f"{usage.total / (1024 ** 3):.2f} GB",
                "Used": f"{usage.used / (1024 ** 3):.2f} GB",
                "Free": f"{usage.free / (1024 ** 3):.2f} GB",
                "Usage": f"{usage.percent}%",
            })
        except PermissionError:
            # Some partitions aren't accessible without admin rights
            continue
    return disks


def print_section(title, data):
    """Prints a labeled section of key-value info."""
    print(f"\n{'=' * 40}")
    print(f"  {title}")
    print(f"{'=' * 40}")
    if isinstance(data, list):
        for item in data:
            for key, value in item.items():
                print(f"  {key:<20} {value}")
            print()
    else:
        for key, value in data.items():
            print(f"  {key:<20} {value}")


def main():
    print(f"\nSystem Report -- {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    print_section("Operating System", get_os_info())
    print_section("CPU", get_cpu_info())
    print_section("Memory (RAM)", get_memory_info())
    print_section("Disk Usage", get_disk_info())

    print(f"\n{'=' * 40}\n")


if __name__ == "__main__":
    main()
